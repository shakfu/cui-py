/* watch.c - see watch.h. */
#if defined(__APPLE__)
#define _DARWIN_C_SOURCE
#else
#define _GNU_SOURCE
#endif
#include "watch.h"

#include <errno.h>
#include <fcntl.h>
#include <poll.h>
#include <pthread.h>
#include <signal.h>
#include <stdbool.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

/* A background job can hold the pty open after the child exits, so the fd alone
   does not show the exit. */
#define EXIT_CHECK_MS 100

typedef struct {
    int fd;
    short events;
    pid_t pid;
    void (*wake)(void *user);
    void *user;
} target;

struct watch {
    pthread_t thread;
    int ctl[2];           /* a byte here interrupts the thread's poll */
    pthread_mutex_t lock; /* guards the rest; held while wake runs */
    target t;
    unsigned gen;         /* changes with t, so a stale poll result is dropped */
    bool armed, stop;
};

/* Leaves the child to pty_poll_exit, which reaps it. */
static bool child_exited(pid_t pid) {
    siginfo_t si = {0};
    int r = waitid(P_PID, (id_t)pid, &si, WEXITED | WNOHANG | WNOWAIT);
    return r < 0 ? errno == ECHILD : si.si_pid == pid;
}

static void *run(void *arg) {
    watch *w = arg;
    for (;;) {
        pthread_mutex_lock(&w->lock);
        bool armed = w->armed, stop = w->stop;
        unsigned gen = w->gen;
        target t = w->t;
        pthread_mutex_unlock(&w->lock);
        if (stop) return NULL;
        struct pollfd p[2] = {{.fd = w->ctl[0], .events = POLLIN}, {.fd = t.fd, .events = t.events}};
        int n = poll(p, armed ? 2 : 1, armed ? EXIT_CHECK_MS : -1);
        if (n > 0 && p[0].revents) {
            char buf[64];
            while (read(w->ctl[0], buf, sizeof buf) > 0) {}
            continue;
        }
        if (!armed || !((n > 0 && p[1].revents) || child_exited(t.pid))) continue;
        pthread_mutex_lock(&w->lock);
        if (w->armed && w->gen == gen) {
            w->armed = false;
            t.wake(t.user);
        }
        pthread_mutex_unlock(&w->lock);
    }
}

static void interrupt(watch *w) {
    while (write(w->ctl[1], "", 1) < 0 && errno == EINTR) {} /* full: a byte already waits */
}

watch *watch_new(void) {
    watch *w = calloc(1, sizeof *w);
    if (!w) return NULL;
    if (pipe(w->ctl) < 0) {
        free(w);
        return NULL;
    }
    for (int i = 0; i < 2; i++) {
        fcntl(w->ctl[i], F_SETFL, O_NONBLOCK);
        fcntl(w->ctl[i], F_SETFD, FD_CLOEXEC);
    }
    pthread_mutex_init(&w->lock, NULL);
    /* signals go to the app's threads: Ctrl+C must interrupt the main one */
    sigset_t all, old;
    sigfillset(&all);
    pthread_sigmask(SIG_SETMASK, &all, &old);
    int e = pthread_create(&w->thread, NULL, run, w);
    pthread_sigmask(SIG_SETMASK, &old, NULL);
    if (e) {
        close(w->ctl[0]), close(w->ctl[1]);
        pthread_mutex_destroy(&w->lock);
        free(w);
        errno = e;
        return NULL;
    }
    return w;
}

void watch_arm(watch *w, int fd, short events, pid_t pid, void (*wake)(void *user), void *user) {
    pthread_mutex_lock(&w->lock);
    const target *t = &w->t;
    bool same = w->armed && t->fd == fd && t->events == events && t->pid == pid && t->wake == wake && t->user == user;
    if (!same) {
        w->t = (target){fd, events, pid, wake, user};
        w->gen++;
        w->armed = true;
    }
    pthread_mutex_unlock(&w->lock);
    if (!same) interrupt(w);
}

void watch_disarm(watch *w) {
    pthread_mutex_lock(&w->lock);
    w->armed = false; /* the thread's poll may still end; it then finds this */
    pthread_mutex_unlock(&w->lock);
}

void watch_free(watch *w) {
    if (!w) return;
    pthread_mutex_lock(&w->lock);
    w->armed = false, w->stop = true;
    pthread_mutex_unlock(&w->lock);
    interrupt(w);
    pthread_join(w->thread, NULL);
    close(w->ctl[0]), close(w->ctl[1]);
    pthread_mutex_destroy(&w->lock);
    free(w);
}
