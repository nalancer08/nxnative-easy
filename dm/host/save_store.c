// Store ownership extracted from seedds/nxnative save_sync.c at 2b815c3ac. MIT.
// Easy keeps its immutable cloud protocol; this unit only protects local save transactions.
#include "save_store.h"
#include <TargetConditionals.h>
#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/file.h>
#include <sys/stat.h>
#include <unistd.h>

// ---------- process-level save store ownership (nonblocking OS-released flock) ----------
// On macOS, each save store has one stable sibling lock file (<base>.lock), opened with O_CLOEXEC and never unlinked so
// concurrent openers always synchronize on the same inode. Because BSD flock is per open file description,
// same-process aliases reuse the held descriptor by (st_dev, st_ino); fork() drops inherited descriptors in the
// child so parent exit releases ownership for the child immediately.
// On iOS, one process runs per app container (the launcher is in-process) and RunningBoard terminates an app
// suspended while holding an OS file lock (0xdead10cc). Within the single iOS process, g_lock, PATH_LOCK,
// sl->mount_mu and g_mu already serialize save access, so no <base>.lock flock is taken on iOS.
#if TARGET_OS_IPHONE
int save_store_acquire(const char *base) {
    if (!base || !*base) { errno = EINVAL; return SS_LOCK_ERR; }
    return SS_LOCK_OK;
}

int save_store_acquire_temp(const char *base, uint64_t *token_out) {
    if (token_out) *token_out = 0;
    if (!base || !*base || !token_out) { errno = EINVAL; return SS_LOCK_ERR; }
    return SS_LOCK_OK;
}

void save_store_release(uint64_t token) { (void)token; }
void save_store_release_all(void) {}
#else
typedef struct {
    dev_t dev;
    ino_t ino;
    int fd;
    int persistent;
    int temp_refs;
    uint64_t id;
} store_lock_t;
static pthread_mutex_t g_store_lock_mu = PTHREAD_MUTEX_INITIALIZER;
static pthread_once_t g_store_lock_once = PTHREAD_ONCE_INIT;
static store_lock_t *g_store_locks;
static size_t g_store_lock_n, g_store_lock_cap;
static uint64_t g_store_lock_next_id;

// A child being spawned holds a copy of every descriptor until its exec, O_CLOEXEC or not, and close() alone leaves the lock with that copy: unlock first. Under
// g_store_lock_mu, so a fork() sees the descriptor in the table or not at all. Never in the atfork child: the unlock would take the parent's lock away.
static void store_lock_drop(int fd) { flock(fd, LOCK_UN); close(fd); }

static void store_lock_atfork_prepare(void) { pthread_mutex_lock(&g_store_lock_mu); }
static void store_lock_atfork_parent(void) { pthread_mutex_unlock(&g_store_lock_mu); }
static void store_lock_atfork_child(void) {
    for (size_t i = 0; i < g_store_lock_n; i++) close(g_store_locks[i].fd);
    g_store_lock_n = 0;
    pthread_mutex_unlock(&g_store_lock_mu);
}
static void store_lock_init(void) {
    pthread_atfork(store_lock_atfork_prepare, store_lock_atfork_parent, store_lock_atfork_child);
}

static int store_lock_acquire_impl(const char *base, int persistent, uint64_t *token_out) {
    if (token_out) *token_out = 0;
    if (!base || !*base) { errno = EINVAL; return SS_LOCK_ERR; }
    size_t len = strlen(base);
    while (len > 1 && base[len - 1] == '/') len--;
    char lp[PATH_MAX];
    int w = snprintf(lp, sizeof lp, "%.*s.lock", (int)len, base);
    if (w < 0 || (size_t)w >= sizeof lp) { errno = ENAMETOOLONG; return SS_LOCK_ERR; }
    pthread_once(&g_store_lock_once, store_lock_init);
    int fd = open(lp, O_RDWR | O_CREAT | O_CLOEXEC | O_NOFOLLOW, 0644);
    if (fd < 0) return SS_LOCK_ERR;
    struct stat st;
    if (fstat(fd, &st)) { int e = errno; close(fd); errno = e; return SS_LOCK_ERR; }
    if (!S_ISREG(st.st_mode)) { close(fd); errno = EINVAL; return SS_LOCK_ERR; }
    pthread_mutex_lock(&g_store_lock_mu);
    for (size_t i = 0; i < g_store_lock_n; i++) {
        if (g_store_locks[i].dev == st.st_dev && g_store_locks[i].ino == st.st_ino) {
            close(fd);
            if (persistent) g_store_locks[i].persistent = 1;
            else {
                g_store_locks[i].temp_refs++;
                if (token_out) *token_out = g_store_locks[i].id;
            }
            pthread_mutex_unlock(&g_store_lock_mu);
            return SS_LOCK_OK;
        }
    }
    while (flock(fd, LOCK_EX | LOCK_NB) < 0) {
        if (errno == EINTR) continue;
        int e = errno;
        pthread_mutex_unlock(&g_store_lock_mu);
        close(fd);
        errno = e;
        return (e == EWOULDBLOCK || e == EAGAIN) ? SS_LOCK_BUSY : SS_LOCK_ERR;
    }
    if (g_store_lock_n == g_store_lock_cap) {
        size_t ncap = g_store_lock_cap ? g_store_lock_cap * 2 : 16;
        store_lock_t *grown = realloc(g_store_locks, ncap * sizeof *grown);
        if (!grown) {
            store_lock_drop(fd);
            pthread_mutex_unlock(&g_store_lock_mu);
            errno = ENOMEM;
            return SS_LOCK_ERR;
        }
        g_store_locks = grown;
        g_store_lock_cap = ncap;
    }
    uint64_t id = ++g_store_lock_next_id;
    g_store_locks[g_store_lock_n++] = (store_lock_t){
        .dev = st.st_dev,
        .ino = st.st_ino,
        .fd = fd,
        .persistent = persistent,
        .temp_refs = persistent ? 0 : 1,
        .id = id,
    };
    if (!persistent && token_out) *token_out = id;
    pthread_mutex_unlock(&g_store_lock_mu);
    return SS_LOCK_OK;
}

void save_store_release_all(void) {
    pthread_mutex_lock(&g_store_lock_mu);
    for (size_t i = 0; i < g_store_lock_n; i++) store_lock_drop(g_store_locks[i].fd);
    g_store_lock_n = 0;
    pthread_mutex_unlock(&g_store_lock_mu);
}

int save_store_acquire(const char *base) { return store_lock_acquire_impl(base, 1, NULL); }

int save_store_acquire_temp(const char *base, uint64_t *token_out) {
    if (!token_out) { errno = EINVAL; return SS_LOCK_ERR; }
    return store_lock_acquire_impl(base, 0, token_out);
}

void save_store_release(uint64_t token) {
    if (!token) return;
    pthread_mutex_lock(&g_store_lock_mu);
    for (size_t i = 0; i < g_store_lock_n; i++) {
        if (g_store_locks[i].id != token) continue;
        if (g_store_locks[i].temp_refs > 0) g_store_locks[i].temp_refs--;
        if (!g_store_locks[i].persistent && g_store_locks[i].temp_refs == 0) {
            store_lock_drop(g_store_locks[i].fd);
            g_store_locks[i] = g_store_locks[--g_store_lock_n];
        }
        break;
    }
    pthread_mutex_unlock(&g_store_lock_mu);
}
#endif

