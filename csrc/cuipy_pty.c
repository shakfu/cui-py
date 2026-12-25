/* cuipy_pty.c - cuipy_pty.h over csrc/term's session and term_view. */
#include "cuipy_pty.h"

#include "session.h"
#include "term_view.h"

#include <errno.h>
#include <pthread.h>
#include <stdlib.h>

struct cuipy_pty {
    session s;
    term_view v;
    cuipy_waker *waker; /* the app that last showed it */
};

struct cuipy_waker {
    pthread_mutex_t lock;
    cui_app *app; /* NULL once closed */
    int refs;
};

const bool cuipy_pty_available = true;

cuipy_waker *cuipy_waker_new(cui_app *app) {
    cuipy_waker *k = calloc(1, sizeof *k);
    if (!k) return NULL;
    pthread_mutex_init(&k->lock, NULL);
    k->app = app, k->refs = 1;
    return k;
}

static void unref(cuipy_waker *k) {
    pthread_mutex_lock(&k->lock);
    int left = --k->refs;
    pthread_mutex_unlock(&k->lock);
    if (left) return;
    pthread_mutex_destroy(&k->lock);
    free(k);
}

void cuipy_waker_close(cuipy_waker *k) {
    if (!k) return;
    pthread_mutex_lock(&k->lock);
    k->app = NULL;
    pthread_mutex_unlock(&k->lock);
    unref(k);
}

/* On the watch thread. The lock keeps the app alive for the call. */
static void wake_app(void *user) {
    cuipy_waker *k = user;
    pthread_mutex_lock(&k->lock);
    cui_app_wake(k->app); /* ignores NULL */
    pthread_mutex_unlock(&k->lock);
}

static void set_waker(cuipy_pty *p, cuipy_waker *k) {
    if (p->waker == k) return;
    term_view_set_wake(&p->v, k ? wake_app : NULL, k); /* the old waker is out of use now */
    if (p->waker) unref(p->waker);
    if (k) {
        pthread_mutex_lock(&k->lock);
        k->refs++;
        pthread_mutex_unlock(&k->lock);
    }
    p->waker = k;
}

cuipy_pty *cuipy_pty_open(char *const argv[], const char *cwd, float font_size) {
    cuipy_pty *p = calloc(1, sizeof *p);
    if (!p) return NULL;
    if (session_open(&p->s, argv, cwd, 80, 24) < 0) {
        int e = errno;
        session_close(&p->s);
        free(p);
        errno = e;
        return NULL;
    }
    if (term_view_init(&p->v, &p->s, font_size) < 0) {
        session_close(&p->s);
        free(p);
        errno = ENOMEM;
        return NULL;
    }
    return p;
}

void cuipy_pty_frame(cui_ctx *ui, cuipy_pty *p, const char *id, cuipy_waker *k) {
    set_waker(p, k);
    term_view_frame(ui, &p->v, id);
}

void cuipy_pty_send(cuipy_pty *p, const char *data, size_t n) {
    session_send(&p->s, data, n);
    term_view_watch(&p->v);
}

char *cuipy_pty_screen(cuipy_pty *p, bool selection) { return session_format(&p->s, selection); }
const char *cuipy_pty_title(cuipy_pty *p) { return p->s.title; }
bool cuipy_pty_exited(cuipy_pty *p) { return p->s.exited; }
int cuipy_pty_exit_code(cuipy_pty *p) { return session_exit_code(&p->s); }

void cuipy_pty_close(cuipy_pty *p) {
    term_view_free(&p->v);
    if (p->waker) unref(p->waker);
    session_close(&p->s);
    free(p);
}
