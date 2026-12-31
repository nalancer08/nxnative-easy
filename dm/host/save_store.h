// Local store ownership from seedds/nxnative. No cloud synchronization or backup pruning.
#pragma once
#include <stdint.h>
enum { SS_LOCK_ERR = -1, SS_LOCK_OK = 0, SS_LOCK_BUSY = 1 };
int save_store_acquire(const char *base);
int save_store_acquire_temp(const char *base, uint64_t *token_out);
void save_store_release(uint64_t token);
void save_store_release_all(void);
