// The save locks while the process spawns children (save_sync.h), without game files. A child holds a copy of every descriptor until its exec, so a lock that is only
// closed stays taken for that long, and one opened without O_CLOEXEC for the child's whole life.
//   (1) a released store can be taken again at once
// Easy keeps the local-store half; its immutable cloud protocol has separate native recovery tests.
#include "save_store.h"
#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <pthread.h>
#include <spawn.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/file.h>
#include <sys/wait.h>
#include <unistd.h>

static int checks, failures;
#define CHECK(c, label) do { checks++; if (!(c)) { failures++; fprintf(stderr, "FAIL: %s\n", label); } } while (0)

enum { SPAWNERS = 2, SPAWNS = 400 };
extern char **environ;
static atomic_int spawning, spawn_errors;
static void *spawn_children(void *arg) {
    (void)arg;
    char *argv[] = { "true", NULL };
    for (int i = 0; i < SPAWNS; i++) {
        pid_t child;
        if (posix_spawn(&child, "/usr/bin/true", NULL, NULL, argv, environ)) { atomic_fetch_add(&spawn_errors, 1); break; }
        while (waitpid(child, NULL, 0) < 0 && errno == EINTR) {}
    }
    atomic_fetch_sub(&spawning, 1);
    return NULL;
}

// Calls held() again and again while the spawners run; returns how many times it found the lock still taken.
static int refused_while_spawning(int (*held)(const char *), const char *arg, long *rounds) {
    pthread_t spawners[SPAWNERS];
    int refused = 0;
    atomic_store(&spawning, SPAWNERS);
    for (int i = 0; i < SPAWNERS; i++) if (pthread_create(&spawners[i], NULL, spawn_children, NULL)) exit(1);
    for (*rounds = 0; atomic_load(&spawning); ++*rounds) refused += held(arg);
    for (int i = 0; i < SPAWNERS; i++) pthread_join(spawners[i], NULL);
    return refused;
}

static int store_held(const char *save) {
    uint64_t token = 0;
    if (save_store_acquire_temp(save, &token) != SS_LOCK_OK) return 1;
    save_store_release(token);
    return 0;
}

int main(void) {
    char root[PATH_MAX], save[PATH_MAX], lock[PATH_MAX];
    const char *tmp = getenv("TMPDIR");
    snprintf(root, sizeof root, "%s/dm-save-store-locks-XXXXXX", tmp && *tmp ? tmp : "/tmp");
    if (!mkdtemp(root)) return 1;
    snprintf(save, sizeof save, "%s/save", root);
    snprintf(lock, sizeof lock, "%s.lock", save);
    long rounds = 0;
    int refused = refused_while_spawning(store_held, save, &rounds);
    if (refused) fprintf(stderr, "store refused %d of %ld\n", refused, rounds);
    CHECK(refused == 0 && rounds > 0, "a released store is free at once");
    CHECK(atomic_load(&spawn_errors) == 0, "the children were spawned");

    unlink(lock);
    rmdir(root);
    printf("save store locks: %d checks, %d failed\n", checks, failures);
    return failures != 0;
}
