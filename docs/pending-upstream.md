# Pending upstream review

Pinned head: `6448b16d10b701f9d9ab9c417bda7453e44bf80c`.

Manual conflict resolution required. No engine changes are staged in this proposal. Conflicts: README.md, dm/gfx/nvn/nvn_mtl.m, dm/ios/Sources/front_ios.m, dm/ios/tests/launcher_storage_check.swift

```text
6448b16d1 tools: create save and temp folders for Mac 60 fps launchers
70f6f2b3f host/fs: report 0 / 0 save size max when control.nacp declares no max (PR #4792)
302059748 ios/nvn: exclude pipeline archives from iOS device backups (PR #4772)
563c7f260 host/input: read Hekate USB gamepad mode in Nintendo HID layout (PR #4793)
bc57d89da rewriter/patch_nso: leave an empty back patch area out of layout and fixups.tsv
d71f8819a tools/regress: reject empty NVN shader splits (#4796)
f47832cff ios/launcher: honor the saved account when DM_USER is empty (#4783)
03dcd3bcd nvn: finish detached row releases before pool promotion
0e0260966 nvn: fix layered clear absorption and feedback layer-range checks
f8e99bb9d packing/shaders: extract Layer 5 split/scan.py and thin shader_split.py
033b68e00 nvn/tex: stamp all dirty hot edges and retain protection on poll OOM
bb7c4437c packing/shaders: extract Layer 3 split/blob.py and Layer 4 split/containers.py
b6503d29e packing/shaders: extract Layer 2 split/engines.py and split/formats.py
306146b74 games/0400BD002562A000: add RIICHI MAHJONG (Switch 2) profile
06002967f packing/shaders: extract Layer 1 split/glslc.py, split/nvn.py, and MGFX reader
738fa47bf packing/shaders: extract Layer 0 split/records.py and split/compression.py
3a5b9cda0 packing/shaders: add dm/gfx/tools/split package and extract XNB/LZX decoder
9e6e34196 games/0400F9E025342000: add Bubsy 4D (Switch 2) profile
4f6f8d41e tools/tests: split test_patches.py into 4 suites and preserve focused CI selection
ea075743a tools/patches: extract 5 shared-game modules from engine_patches.py
a0ee91f5e nvn,host: cut mid-pass flushes, clear passes, edge faults, and wait syscalls
6c5fbf971 tools/patches: extract remaining 7 engine modules from engine_patches.py
7e355f4d4 tools/patches: extract common.py and engine_misc.py from engine_patches.py
1d897629d tools/patches: add dm/tools/patches package, cache tracking, and CI selection
7ee2867f5 tools/prewarm: import inbox seed lists
807d1dafa games/040047700D540000: add Clubhouse Games: 51 Worldwide Classics (Switch 2) profile
179bece3b gfx/nvn: split hot replay sections of nvn_mtl.m into focused .inc files
7241c20d5 gfx/nvn: extract Layer 4 presentation into nvn_present.{h,m}
b9df67b9e gfx/ampere: prove interlock counter provenance on all feasible paths
3156292fc nvn/layers: respect attachment view bounds in layered passes
90ec0a8b7 tests/ci: scan split nvn/*.m modules in test_dmsh_metalwa and select it in check_ci
1e33142ff gfx/nvn: extract Layer 3 pipeline compiler, archives, and prewarm into nvn_pso.{h,m}
272fec4fe gfx/nvn: extract Layer 2 texture storage, sparse, and staging into nvn_tex_mtl.{h,m}
403462238 gfx/nvn: extract Layer 2 shader loading, maps, and specialization into nvn_shader.m
b70d5eefa gfx/nvn: extract Layer 1 memory pools, snapshots, write history, and arenas into nvn_mem.m
68b727879 gfx/nvn: decouple nvn_owner reverse hooks and move deferred release to Layer 1
d2cddd60b gfx/nvn: extract Layer 0 Metal device and residency module (nvn_device)
617dbe466 gfx/nvn: extract pipeline archive file validator into nvn_arch_file.m
e6854355a host/gfx: back off empty message-queue polls, hoist across OP_RENDER_COND, and allow branch-invariant pos_expr early returns
```

Follow docs/agents/07-upstream-maintenance.md before integrating. This workflow never advances integrated_head, bumps releases, signs, installs or merges the PR.
