/* watch.h - a thread that waits for a pty while the UI thread sleeps. It only
   polls: the UI thread does all reading, so a session stays single-threaded and
   a pty no view reads still stalls its child. */
#ifndef CUIPY_TERM_WATCH_H
#define CUIPY_TERM_WATCH_H

#include <sys/types.h>

typedef struct watch watch;

/* Starts the thread. NULL with errno set on failure. */
watch *watch_new(void);

/* Calls wake(user) once, on the watch thread, when fd has one of events (POLLIN,
   POLLOUT) or hangs up, or when the child pid exits. Then it waits to be armed
   again. Arming replaces what was armed. wake must not call back into w. */
void watch_arm(watch *w, int fd, short events, pid_t pid, void (*wake)(void *user), void *user);

/* No wake runs once this returns, until the next watch_arm. */
void watch_disarm(watch *w);

/* Ends the thread. Call before closing fd. NULL is ignored. */
void watch_free(watch *w);

#endif
