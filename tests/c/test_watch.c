/* test_watch.c - watch.c: one wake per arming, for output, room to write, and exit. */
#define _DEFAULT_SOURCE
#if defined(__APPLE__)
#define _DARWIN_C_SOURCE
#endif
#include "check.h"
#include "pty.h"
#include "watch.h"

#include <poll.h>
#include <signal.h>
#include <sys/wait.h>
#include <unistd.h>

/* A child that does not exit. The watch takes a pid that is not a child's, such
   as getpid(), for one that has. Call before watch_new. */
static pid_t live_child(void) {
    pid_t pid = fork();
    if (!pid)
        for (;;) pause();
    CHECK(pid > 0);
    return pid;
}

static void end_child(pid_t pid) {
    kill(pid, SIGKILL);
    waitpid(pid, NULL, 0);
}

static void count(void *user) { __atomic_fetch_add((int *)user, 1, __ATOMIC_SEQ_CST); }
static int wakes(int *n) { return __atomic_load_n(n, __ATOMIC_SEQ_CST); }

/* Up to 3 s for the first wake. */
static bool woken(int *n) {
    for (int i = 0; i < 600 && !wakes(n); i++) usleep(5000);
    return wakes(n) > 0;
}

TEST(wakes_once_per_arming) {
    int fds[2], n = 0;
    CHECK(pipe(fds) == 0);
    pid_t pid = live_child();
    watch *w = watch_new();
    CHECK(w != NULL);
    watch_arm(w, fds[0], POLLIN, pid, count, &n);
    usleep(250000); /* past an exit check, which must find the child alive */
    CHECK(wakes(&n) == 0);
    CHECK(write(fds[1], "x", 1) == 1);
    CHECK(woken(&n));
    usleep(150000); /* the byte is still unread */
    CHECK(wakes(&n) == 1);
    n = 0;
    watch_arm(w, fds[0], POLLIN, pid, count, &n);
    CHECK(woken(&n)); /* what waited before arming counts */
    watch_free(w);
    end_child(pid);
    close(fds[0]), close(fds[1]);
}

TEST(disarm_and_a_new_target_drop_the_old_one) {
    int a[2], b[2], na = 0, nb = 0;
    CHECK(pipe(a) == 0 && pipe(b) == 0);
    pid_t pid = live_child();
    watch *w = watch_new();
    watch_arm(w, a[0], POLLIN, pid, count, &na);
    watch_disarm(w);
    CHECK(write(a[1], "x", 1) == 1);
    usleep(50000);
    CHECK(wakes(&na) == 0);
    watch_arm(w, b[0], POLLIN, pid, count, &nb);
    CHECK(write(b[1], "x", 1) == 1);
    CHECK(woken(&nb));
    CHECK(wakes(&na) == 0);
    watch_arm(w, b[0], POLLOUT, pid, count, &nb);
    watch_free(w); /* armed */
    watch_free(NULL);
    end_child(pid);
    close(a[0]), close(a[1]), close(b[0]), close(b[1]);
}

TEST(exit_wakes_while_a_background_job_holds_the_pty) {
    char *argv[] = {"sh", "-c", "sleep 3 & exit 4", NULL};
    pty_proc p;
    int n = 0;
    CHECK(pty_spawn(&p, argv, NULL, NULL, 80, 24) == 0);
    watch *w = watch_new();
    watch_arm(w, p.fd, 0, p.pid, count, &n);
    CHECK(woken(&n));
    CHECK(pty_poll_exit(&p)); /* the watch left it to be reaped here */
    CHECK(pty_exit_code(&p) == 4);
    watch_free(w);
    pty_close(&p, 100);
}

int main(int argc, char **argv) { return run_tests(argc, argv); }
