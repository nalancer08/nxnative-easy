# Pending upstream review

Pinned head: `4a1d375608548f2ddabd899421af0c559f5044f9`.

Manual conflict resolution required. No engine changes are staged in this proposal. Conflicts: README.md, dm/games/040012F028BC2000/patches.py, dm/host/tests/t_save_sync.c, dm/mac/pack_app.py, dm/tools/tests/test_nsp_mac_app.py

```text
4a1d37560 game: port Assassin's Creed The Ezio Collection 1.3
4f360a5ee tools/tests: disable MSBuild build servers in parallel test runs
aeabaa757 game: Dicevaders defaults to 60 fps
b4e003303 tools/decomp: share zstd and lz4 block decompression helpers
ca2bfd1ef game: Dicevaders 1.0.1 profile
fc1f242ea game: default StarVaders to 60 fps
05bdd9ef3 game: The Wolf Among Us Remastered 1.0.1 port
5ea7fdd9d game: port StarVaders 1.0.3
e9a107d7c game: port Sayonara Wild Hearts 1.3.3
c6523f335 game/shaders: port Tears of the Kingdom Switch 2 Edition 1.4.3 and read bare roulibr networks
9ad6b1e9c host/cheats: follow a front end's toggles while the game runs (#3732)
f2c233c1b tools/tbdr: share pass-dump parsing across tbdr scripts (PR #3518)
19db5937b game: record Tales of Eternia Remastered Mac verification
272ebd991 game: default DREDGE to 60 fps
c90e6483c game: port DREDGE 1.5.3
d15dcbfa6 gfx/tests: guard stencil shader lookup before pipeline creation
32c222791 host/tests: isolate save sync launcher calls before forking
83ab6824c gfx/tests: compare uniform uploads with their staging bytes
e1296b069 chain/compute: outline the loop guard's atomic abort read
7c00eae1f games/ocarina: keep Vert+ per view with LRU and shade menus to edges (PR #3769)
514388849 nvn/textures: restore stencil on every selected component
8c7df14ba tools: recover from poisoned xcrun_db Metal toolchain cache
a7d0850fb host/memory: back giant module .bss with guest files
c146b8edd game: keep JUMP FORCE combat at normal speed at 60 FPS
a43533b04 tools/prewarm: import inbox seed lists
3aa687c23 game: default JUMP FORCE to 60 FPS
1005f7ef3 host/nfc: auto-lift virtual amiibo taps and enforce Horizon Mount state
fdb99ccd9 game: port JUMP FORCE Deluxe Edition 1.08
e110976e7 nvn: order vertex-stage writes after earlier draws in a pass (PR #3758)
cde91746e gfx/tests: update pso_pad references after sparse_off addition
0dd4ba257 gfx/shaders: fail closed on mid-build cache reset and harden network FS
625606ffe mac/gui: update prewarm list and set upload from GUI (#3756)
9e426a379 packing: read 64-bit free space via statfs64 on macOS
d589b0f25 mac/pack_app: read signed data bundles directly without Resources symlinks (PR #3765)
82bf71f7a nvn/shaders: fix bindless family flicker and optimize tessellation, sparse storage, and mid-pass copies
b2961806a host/uemalloc: separate delayed-free rings by size class (PR #3761)
32f246a63 host/audio: re-signal AudioOut event while buffers remain (PR #3760)
100a5f2fe mac/gui: queue builds and rebuilds
3d7cb5c09 game/040012F028BC2000: rename MAIN_501 helper in patches.py
a886c5a19 packing/work: keep shader scratch and in-flight staging off exFAT drives
```

Follow docs/agents/07-upstream-maintenance.md before integrating. This workflow never advances integrated_head, bumps releases, signs, installs or merges the PR.
