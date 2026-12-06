// Local ownership only: extract no cloud replacement/pruning policy from save_sync.c.
#include "../save_store.h"
#include <assert.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <unistd.h>
static int child_lock(const char *base) {
    pid_t child = fork(); assert(child >= 0);
    if (!child) _exit(save_store_acquire(base) + 1);
    int status; assert(waitpid(child, &status, 0) == child && WIFEXITED(status));
    return WEXITSTATUS(status) - 1;
}
int main(void) {
    char root[] = "/tmp/nxe-save-store.XXXXXX"; assert(mkdtemp(root));
    char base[PATH_MAX], aliasdir[PATH_MAX], alias[PATH_MAX], other[PATH_MAX], bad[PATH_MAX], lock[PATH_MAX];
    snprintf(base,sizeof base,"%s/save",root); snprintf(other,sizeof other,"%s/save_user2",root);
    snprintf(aliasdir,sizeof aliasdir,"%s/alias",root); assert(!symlink(root,aliasdir));
    snprintf(alias,sizeof alias,"%s/save",aliasdir);
    uint64_t a=0,b=0; assert(save_store_acquire_temp(base,&a)==SS_LOCK_OK && a);
    assert(save_store_acquire_temp(alias,&b)==SS_LOCK_OK && a==b);
    assert(child_lock(base)==SS_LOCK_BUSY && child_lock(other)==SS_LOCK_OK);
    save_store_release(a); assert(child_lock(base)==SS_LOCK_BUSY);
    save_store_release(b); assert(child_lock(base)==SS_LOCK_OK);
    // Child exit releases its lock; persistent ownership survives temporary borrowers.
    assert(save_store_acquire(base)==SS_LOCK_OK);
    assert(save_store_acquire_temp(base,&a)==SS_LOCK_OK); save_store_release(a);
    assert(child_lock(base)==SS_LOCK_BUSY);
    snprintf(bad,sizeof bad,"%s/bad",root); snprintf(lock,sizeof lock,"%s.lock",bad);
    assert(!symlink(base,lock)); assert(save_store_acquire(bad)==SS_LOCK_ERR);
    assert(!unlink(lock)); assert(!unlink(aliasdir));
    snprintf(lock,sizeof lock,"%s.lock",base); assert(!unlink(lock));
    snprintf(lock,sizeof lock,"%s.lock",other); assert(!unlink(lock));
    assert(!rmdir(root)); puts("t_save_store: aliases, process exclusion, independent users, crash release and symlink refusal passed");
}
