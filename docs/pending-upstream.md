# Pending upstream review

Pinned head: `39f77b6966eb7d2b64378e62f1dd4b678d720dbf`.

Manual conflict resolution required. No engine changes are staged in this proposal. Conflicts: .github/workflows/tests.yml, README.md, dm/games/0400C3F00006E000/pso_manifest.tsv, dm/gfx/nvn/nvn_geometry.inc, dm/gfx/nvn/nvn_mtl.m, dm/gfx/tests/t_pfv.m, dm/gfx/tests/t_pso_archive.m, dm/gfx/tests/t_pso_bundle.m, dm/gfx/tests/t_pso_stall.m, dm/gfx/tests/t_res_commit.m, dm/gfx/tests/t_sparse_copy.m, dm/gfx/tests/t_upload_src.m, dm/gfx/tests/t_vk_swapchain_life.m, dm/gfx/tests/t_wline.m, dm/gfx/tests/t_zero_depth.m, dm/host/Makefile, dm/host/hle_audio.c, dm/host/hle_fs.c, dm/host/save_sync.c, dm/host/save_sync.h, dm/host/tests/Makefile, dm/host/tests/t_audio_device.c, dm/host/tests/t_fs.c, dm/host/tests/t_pollwait.c, dm/host/tests/t_save_sync.c, dm/host/tests/t_save_sync_metadata.c, dm/ios/Sources/CloudSaves.h, dm/ios/Sources/CloudSaves.m, dm/ios/Sources/DmGamepad.m, dm/ios/Sources/DmIOS-Bridging-Header.h, dm/ios/Sources/Launcher.swift, dm/ios/Sources/SaveSyncReport.swift, dm/ios/Sources/front_ios.m, dm/ios/Sources/main.m, dm/ios/project.yml, dm/ios/tests/launcher_layout_check.swift, dm/ios/tests/launcher_storage_check.swift, dm/ios/tests/test_launcher_storage.py, dm/ios/tools/build_smoke.py, dm/mac/Launcher.swift, dm/mac/launcher.c, dm/mac/pack_app.py, dm/tools/impact_map.tsv, dm/tools/lint_c_baseline.tsv, dm/tools/nx_extract/Program.cs, dm/tools/nx_extract_bin/nx_extract, dm/tools/tests/test_nsp_mac.py, dm/tools/tests/test_nsp_mac_app.py, docs/agents/symptoms.md, docs/env_switches.tsv, docs/frontends.md, docs/reference/frame-rate.md, docs/reference/packing.md, docs/reference/services.md, docs/settings.md, scripts/build_ipa_from_nsp.py, scripts/pack_dump.py

```text
39f77b696 game: port Little Nightmares II 1.4
53e7109e3 game: run JoJo's Bizarre Adventure at 60 fps
6a3fe5bd1 nvn/pso: validate pso_skey padding, clear blend_st pad, and clean manifests
3b1e68201 game: port JoJo's Bizarre Adventure All-Star Battle R 2.3.3
5ffafcc0e tools/prewarm: import inbox seed lists
987972fea game: default Darkest Dungeon II to 60 fps
77502dc6e game: port Darkest Dungeon 1.3.0
0e997af41 gui/mac: use nxnative wordmark on app icon instead of NX
9b551912f host/tests: expect RES_MOUNT_NAME_EXISTS on duplicate save mount in t_account_save
603eeb0ff game: port Little Nightmares 1.0.4
d62b08ef5 game: register Darkest Dungeon II 1.1.0
c224b61b6 game: run BLUE REFLECTION Quartet Second Light at 60 fps
f3ae22648 game: default Crash Team Racing Nitro-Fueled to 60 fps
f1d0d4a70 chain/split: port Chrono Cross: The Radical Dreamers Edition 1.0.3
8bc5b057b game: port BLUE REFLECTION Quartet
1ecba679c packing/shader-split: port Crash Team Racing Nitro-Fueled 1.0.15
60ea395db tools/engine_patches: generalize Snowdrop unused slot-pool cut
43daa6c74 gfx/nvn: reuse live depth snapshots for read-only same-pass draws
e4effbdbb host/svc: give Mac and large-VA iOS Horizon's 2 GiB stack region
d3e1807f3 nvn/replay: cut mesh draw overhead for DOOM Eternal at 60 fps
5c614f26c host/fs: refuse duplicate writable save mount names
cbb889fe3 tools/prewarm: import inbox seed lists
86077cd35 host/hid: serve hid HIPC commands for statically linked JCMS
22dd3354e packing/idcl: port DOOM Eternal 1.15
13d3962e7 ios/launcher: size info popover to wrapped text (PR #3726)
d11487401 tools/check_ci: pass GAME env to iOS compile_check and build_smoke
77ed75207 gfx/tests: advance fence via a real submission in t_feedback reuse_tables_case
9f9598f67 gfx/nvn: report only GPU profiler frames over a threshold (DM_NVN_GPUPROF_MIN, PR #3681)
d432e8042 game: run Yakuza Kiwami gameplay at 60 fps
2a0dddc7c host/mac: pause guest, audio, and graphics when unfocused
d025c31d1 tools/check_ci: add diff-aware local CI runner and pre-push hook
83bfe40d3 nvn/present: keep the GPU clock up at the shortest hold after a relapse (PR #3613)
bc569425a gfx/shaders: chain same-predicate phis and inspect nested phi handles
3c2793edc chain/dmsh_fetch: treat divisions by varying-derived values as screen-space reads
98b805617 ci: fix Bash 3.2 empty SWIFT_ARGS expansion in gui/build_app.sh and t_stall_log ASan timing race
5a47ad7e9 game: port Yakuza Kiwami 1.01
7de3a8420 nvn/present: expose Metal 4 frames to the Steam overlay
8684313e2 gfx/pso_offline: pass iOS f16 ROP rounding override to prewarm host (PR #3674)
81b7c05cd ci/gui: use UTC datetime build numbers and cancel superseded releases
49cc3e8e4 gui/mac: add minimal SwiftUI macOS GUI and DMG auto-release
d44c608a6 nvn/sampler: use unnormalized Metal samplers for rectangle textures
6b215103c ci: document DM_NVN_B2T_SNAP and fix B023 in capture_nro
e2d61942a game: run INSIDE at 60 fps by default
5180ebe00 nvn/owner: pack alias seen timestamps and sync treg_ep in pool_walk
a94107477 game: port INSIDE 1.0.3
395dcdae1 nvn/owner: idle sharing takeovers by frames and drop evicted ghosts
89db2fb59 host/time: anchor steady clock to a fixed epoch across launches (PR #3713)
d47fc6a31 nvn/texture: snapshot CPU-written buffer-to-texture uploads at submit
5d486fa18 packing/nro: run heap check before NRO capture and pass DM_NVN_SHMAP
49406fa83 gfx/chain: order Slot B before Slot A and skip task/mesh raw coalescing
0dfd81e44 game: port Plants vs. Zombies: Replanted 1.5.1
9c250d407 game: target 60 fps in GRID Autosport's Graphics preset
d7a32c04b game: port GRID Autosport 1.10.1_70328
b8b4eefdf ci/lint: fix pyright narrowing in shader_split and CF_RETURNS_RETAINED in t_kbd_hid_mac
e537f112b game: MIYAMOTO 1.0.0 port
5b42b6d36 host/mac: add Reassign Players (⌘⇧P) to Controls menu (#3702)
67682b9f5 game: enable native 60 fps in Beyond Good & Evil
efd78be71 game: port SANABI 1.0.11
ca492dba8 game: port Beyond Good & Evil - 20th Anniversary Edition 1.0.1
dcd75fdb0 tools: prepare FINAL FANTASY VII at 60 fps on Mac
571ad9cea rewriter: narrow the FINAL FANTASY VII path case patch
3bc9ab14c game: port Fitness Boxing 2: Rhythm & Exercise 1.2.0
fb00bee1f gfx/shader_split: pair MVGL _vp/_fp shaders by archive stem
bb86c4b6f game: port Yoku's Island Express 1.0.2
fd4d438ac opengl: honor shader clip-distance enables
19d41a765 opengl: preserve explicit uniform block bindings
6cb79b295 game: port FINAL FANTASY VII 1.0.3_5
f7176ceb1 game: default MIO: Memories in Orbit to 60 fps
05855df14 gfx/shaders: prove c2-only dynamic buffer-texture slot arrays per shader
8c00c4511 game: target 60 fps in Horizon Chase 2
babca361b game: port MIO: Memories in Orbit 1.2.0.0
def52fb6a game: port Horizon Chase 2 1.6.9
91e6b3da3 host/mac: add separate and per-keyboard player modes (DM_KBD_PLAYER) (#3699)
3af95f598 nvn/pools: accept a full-size texture pool and guard refused pools
4cc8560db gfx/vk: fix pyright errors in vk_shaders.py and test_vk_shaders.py
d9aa68715 game: port Super Monkey Ball Banana Mania 1.0.4
8996f2297 game: default Another Crab's Treasure to 60 fps
b8604e3ce nvn/pool: retire superseded chunks on promotion and split MTL_LEN_UNKNOWN (#3693)
db26e777d game: port Trails from Zero 1.5.8 on Mac
1603397c0 game: port Another Crab's Treasure 2.0.001.6
90d577afa chain/ampere: translate 64-bit float ALU instructions (#3696)
ac96dd6fd tools/prewarm: import inbox seed lists
42d571a97 game: port Untitled Goose Game 1.1.2
200a6b654 gfx/gl: answer blend, depth and stencil state queries (#3688)
319eac32d game: default Shadowrun Dragonfall to 60 fps
9b1d34a80 game: port ENDER MAGNOLIA 1.1.1
7413c4bf1 game: port Dispatch 1.0.19657
a291c99df game: port Shadowrun Dragonfall 1.3.0
bff6a92ed chain/split: port Pokkén Tournament DX 1.3.3
22b576068 nvn/memory: bound macOS startup prewarm and small-RAM GPU caches (#3689)
d144e89d5 game: default Shadowrun Hong Kong to 60 fps
a84a5a733 nvn/pso: size constant streams and use dynamic stride for overflowing vertex attributes (#3690)
d75d5dce4 game: default Shadowrun Returns to 60 fps
5730d7da2 game: port Shadowrun Hong Kong 1.3.0
44d99efba game: port Shadowrun Returns 1.3.0
463c765b1 chain/split: pair single-stage BNSH shaders with a pixel-input cover
e981a7911 game: default Two Point Hospital to 60 fps
aa79f9d1a tools/prewarm: import inbox seed lists
6c97e16fa nvn/mtl: publish counter reports with release ordering on timestamp (#1309)
e63be028e host/account: default Mac user picker to Add user when all users are open
bf638df25 game: port Brotato 1.1.15.4
d62f0d439 nvn/memory: log per-pool residency use on memory pressure and restop (#2814)
edac5b281 game: port Hand of Fate 2 1.0.5
5086a35f7 gfx/tools: read only adjacent IoStore TOCs in inline_in_containers (PR #3673)
a536739f4 docs/memory: update Fire Emblem iOS VA entitlement notes and 60-min retest
4a6f850bd game: default Two Point Campus to 60 fps
61f335ee7 game: The Game of Life for Nintendo Switch defaults to 60 fps
4fa7b516a game: The Game of Life for Nintendo Switch 1.1.1 port
48d0f0770 game: port Two Point Hospital 1.0.14
a0188ca7f game: port Two Point Campus
1d51e8a72 ci/build: fix recent tests, lint-c, and lint-python failures
ec92cbacb game: raise The Talos Principle menu cap to 60 fps
06ae23e6c host/input: add radial stick deadzone at controller decoders (PR #2101)
0a6586643 host/hid: map sideways buttons and SL/SR in horizontal single-Joy-Con fallback
62999dad7 host/input: read Valve's Steam Controller (2015) on the Mac (PR #3386)
fdeb84af8 games/settings: add Mac Controllers in the background setting for DM_PAD_BACKGROUND (PR #3588)
6128cfae4 game: port The Talos Principle 1.0.2
9d1b9753b game: port Kingdom Hearts HD 1.5 + 2.5 ReMIX 1.0.0
48ae46685 game: target 60 fps in DRAGON QUEST MONSTERS: The Dark Prince
d9bc478fb tools/tests: pass typed keyword args to sora_words in test_patches
d2ab6da98 tools/prewarm: import inbox seed lists
e9f473dae game: port DRAGON QUEST MONSTERS: The Dark Prince 1.0.6
d9ae7471a game: Mario Strikers: Battle League 1.3.2 profile
e99012d29 nvn/mtl: let level-grouped runs regroup while an occlusion query is open (PR #3640)
d099b6b0c nvn/memory: exclude buffer-backed textures and deduplicate heaps in residency breakdowns
ec8ce2adc game: default The Withered World to 60 fps
461381c8f game/star-ocean: select 60 Hz updates and presents together
5272afa21 host/mac: add DM_KEYMAP and DM_PAD_MAP remapping with saved launcher choices
230a4668a ios/input: add physical keyboard support via GCKeyboard (PR #179)
7c21310b3 games/profiles: drop re-committed shader split tables and guard against regressions
e370d7097 tools/shaders: close dead Oodle server host immediately (PR #3652)
e4f79bc51 host/fs: resolve sibling RomFS and NVN shader libraries via DM_PROGRAMS
e3f735258 nvn/dirty: protect overlapping ranges together and rescan racing releases
4ffeb040f game: default LEGO CITY UNDERCOVER to 60 fps
0d9d84b03 game: port Dragon Quest Monsters The Withered World 1.0.1
178e21c71 game: port The Game of Life 2
7220f305d chain/spirv: skip unused Int64 type in EmitSparseStorageHelpers
9a1243970 host/svc: probe-expand iOS alias region to 16 GiB when VA headroom allows
5864f5f50 host/codec: back hwopus on vendored host libopus
a4d0469ce game: port LEGO CITY UNDERCOVER 1.0.2
3aa445087 nvn/prewarm: keep memory guard and user-list priority active at DM_PSO_WARM_MAX=0
f37d8552c rewriter/sora: anchor allocator cut on import and add Asian 1st Chapter profile
70eeb9afd chain/rounding: expand every 1/(2π) FMUL.RZ consistently across shaders (PR #3672)
62a7d10a8 game: default Romancing SaGa 3 to 60 fps
ba0e9631c tools/prewarm: import inbox seed lists
041c0d837 game: default SnowRunner to 60 fps
d4d452c76 game: port SnowRunner 1.0.42
04ead3fd8 game: port STAR OCEAN First Departure R 1.0.0
45e374c53 docs/ocarina: record 43e816d81 all-inline pass and M1 Pro #2909 reports
bb2600836 chain/shaders: hoist first-invocation compute stores in StructuredIr
6c02b3cd1 host/audio: add SDK 20+ input notifications and event-based InputStream
aa1996f41 host/crash: add focus-aware freeze observer (DM_STALL_LOG)
bacfe5239 rewriter/taiko: use function matching for both 60 fps cuts
883f724c4 docs/games: list only frame-rate patches in the games table
c52515b1d mac/launcher: make settings window resizable and unclip Advanced bar
de89aa137 game: port Borderlands 3 1.0.3
fed17fe75 chain/shaders: move sparse storage fallbacks into plain-static helpers
0655a35d7 nvn/mtl: selective persistent lazy clears and pass-split tail lookahead
b2e357f6f gfx/nvn: switch active owner on duplicate colour render-target slots
b0f7262ae ci/checks: repair host test fixtures
bc376498e tools/prewarm: import inbox seed lists
242f11eec game: port NINJA GAIDEN 3 Razor's Edge 1.0.1
f4bb09b18 game: port NINJA GAIDEN Σ2 1.0.2
b91914352 game: port NINJA GAIDEN Σ 1.0.4
abf9a0cad game/peace-walker: select native 60 Hz gameplay timing
8a67dc3dd game: Team Sonic Racing defaults to 60 fps
91cf3d0a1 game/dungeons2: preserve offline hero skins and default Mac user picker to closed user
80a24e3f1 game/advance-wars: render the battle map at 60 fps
dbc6a34d6 game/digimon: select 60 fps for Cyber Sleuth scripts
b57da2319 game/xc3: default to 60 fps with native Monolith timing
f944546b6 game/xcde: run at 60 fps with native engine timing
d5f7a8532 game/xenoblade-2: run at 60 fps with native timing
0fbc0cc9d tools/prewarm: import inbox seed lists
baf5ce438 mac/input: keep guest focus during scripted play
199324c74 host/mac: keep DM_WINDOW_TOP floating window drawn across Spaces (PR #3624)
1930891e1 chain/build: shader cache keys ignore the build Mac's macOS
2b624d7c5 game: Run Star Ocean: The Second Story R at 60 fps
6d395be06 game/romance-xiv: enable 60 fps and preserve map cursor speed
2589dfc53 host/account: preselected DM_USER, nicknames, per-user cloud sync, and launcher user picker
3f6001275 host/net: guest nn::ssl TLS in DM_NETWORK=online (PR #3533)
a9a797fbc ios/input: make the in-game menu button movable and optional (PR #3377)
c2350daeb gfx/nvn: report unbound uniform slots once per shader, stage, slot and reason (PR #2517)
5210eb71b chain/ampere: translate 8-bit integer IMMA (PR #2056)
4754bbb18 tools/tests: move __main__ guard to end of test_game_profile.py (PR #2110)
6130cc01d host/err: use 2162-0102 for upgrade add-on errors and control.nacp category for application errors
cdbefc99c chain/ampere: translate HMNMX2.NAN and HMNMX2.BF16_V2 (PR #2060)
e1512c455 host/err: show native blocking dialogs for nn::err error applets (PR #2457)
126238798 host/haptics: let Rumble strength go up to 16 (PR #3628)
393199671 rewriter: run The Great Ace Attorney Chronicles at 60 fps
6e416dc75 ios/layout: add custom landscape viewport (PR #3508)
5a16b1500 game: Pokémon Shield selects the native 60 Hz scheduler
7c4e297cd game: ROMANCE OF THE THREE KINGDOMS 8 REMAKE at 60 fps
e2ee917dc gfx/gl: zero-initialize EGL window surfaces at creation
47ffe938f chain/ampere: translate PLOP3 on register sign bits (PR #2057)
767036e95 nvn/primitives: compact restart-separated direct triangle lists (PR #2665)
bc517ec91 packing/shaders: read NVN graphics records from VPAK archives (PR #2665)
efb19fa9e opengl/shaders: omit rectangle overloads from Vulkan GLSL
70351ede7 nvn/present: require a state page for elapsed frame steps
8b45c672b chain: compute discard insertion only for a final return
ba42f4084 mac/pack_app: report bad or empty icons and fail before build (PR #2449)
bf971bde3 host: read embedded sections from the image holding the host (#3605)
d11185cc3 games/risk-of-rain-2: register the Switch 1.4.1 port
ed5e04028 game: add Risk of Rain Returns 1.0.5
568b780cc games/risk-of-rain: add the Switch 1.0.3 profile
56a1cdc15 games/ocarina: fit more HUD and menu parts to taller screens
999bfbb78 game: Pokémon Legends: Z-A enables native 60 fps
f18909f7b games/violet: select Trinity’s native 60 fps mode
5a4e444f3 gfx/nvn: split late-depth probe draws so pool read marks preserve depth
2b703d4cc games/pokemon-sword: select the native 60 Hz scheduler
abc920367 gfx/shaders: unify multi-discard early returns into one branch for Metal 4
50348b199 tools/tests: fix four main CI failures and run tool tests in parallel
7427dca25 nvn/prewarm: make startup shader limit an unbounded-by-default setting
6e4d6546e tools/prewarm: import inbox seed lists
9a38e2643 packing/nup: fall back to Switch 1 add-on base for NACP-less Switch 2 containers
8b185af37 games/orbitals: target 60 fps through Unreal
d0f04989d packing/romfs: supply Persona 5 Royal's native 60 fps setting
2dfb881ff docs: record Arceus frame generation measurements
db1f0560d packing/shaders: read Red Dead Redemption Switch 2 shaders
59d0bf695 packing/dump: select the Switch 2 program from a complete update
f0183b60a host/svc: report six application cores on Switch 2
1db5fca33 docs/ocarina: record #2777 M1 Max final-boss and fork follow-ups
3cfdd4382 rewriter/exclusive: lower atomic-exchange stack spills to swpal
78ddb2136 nvn/mtl: read loop cap hits in post_run and check SBUFQ/SBUFU deferred updates
894c4c7d9 rewriter: run Paper Mario: The Origami King at 60 fps
7f5020fba games/okami: select native 60 Hz timing
97bdc2c1a nvn/vi: add host-bound Switch 2 VRR presentation pacing behind DM_VRR
8c435e224 tools/prewarm: import inbox seed lists
4c43035fa rewriter/botw: match frame timing across compatible builds
65f071958 rewriter/totk: apply elapsed time to actor clocks and fades
1596a6d93 nvn/frame-step: add elapsed-time pacing for Breath of the Wild
4d207f338 nvn/present: distinguish untimed drawables from dropped frames
d80f3d758 chain/metal: type captured compiler diagnostics as bytes
eac92f34f chain/spirv: emit the sparse page comparison before its merge
336d3feeb ci/lint-c: check GL manifest I/O and framegen allocation
b47406d44 ci/lint-python: fix RomFS test bindings and ExeFS typing
9b4a502b3 mac/launcher: adopt Switch-style redesign with shared UI and Advanced page (PR #2480)
442acc377 chain/build: use locked posix_spawn and resolve iOS Metal tools once
a863179c4 gfx/shaders: round per-thread HMMA.16816 f16 accumulators per block of 8 (PR #2067)
1f3cd98d6 chain/split: read shaders from loose Monolith DMXM model containers (PR #371)
b5a399f26 game/crystal-chronicles: default to 60 fps
607952860 chain/ampere: translate I2I.SAT integer narrowing (PR #2054)
b74876cf2 gfx: normalize line endings in GL and Vulkan shader manifests
4c00dc58a game: port Tomb Raider I-III Remastered 1.1.4
b5ef57be5 tools/prewarm: import inbox seed lists
f1affd24a host/fs: virtualize Monolith ARH1 archive members from mod folders
a841a80c6 packing/ios: add --default-gpu / DM_PSO_DEFAULT_GPU for pso_mtl4 on profiles (#3599)
5e05125be game: port Library of Ruina 1.03 and fix its intro stall
04308104d gfx/nvn: preserve alias-backed and retired pool bounds and BC render-target writeback
e95d1fcdf game: FINAL FANTASY XII THE ZODIAC AGE defaults to 60 fps
591127af2 chain: refresh version after Windows RomFS shader scan changes
319a99038 game/yokai-watch-4: default to 60 fps through the engine startup interval
0da979e92 host/fs: add mod overlay folders for add-on content (DM_AOC_OVERLAY_<n>)
bbf0c93c2 tools/romfs: support RomFS image readers and shader labels on Windows (PR #591)
c85b1f5a2 game/engage: lower stdalloc_cap to 1.5 GB for Somniel (#658)
33ac4f73a game: add Yo-kai Watch 4 PuraPura 2.2.0
82890e3a6 front/settings: remove Picture Fit/Fill option and Fill code
05e9a1c02 game: add Monster Boy and the Cursed Kingdom 1.0.5
dec836a37 game: Kirby and the Forgotten Land defaults to 60 fps
e0b4fa5e5 game/lanoire: default to 60 fps
e381c5b6d chain/rounding: narrow deferred FMUL.RZ on IPA divides and trig pre-multiplies (PR #3612)
0ce16c1fc game: add Mini Motorways 1.22
4eeef21f3 game/kakarot: default to 60 fps
cb021c91d game/dave: target 60 fps through Unity frame pacing
d6f265001 docs/witcher3: record 4.04d histogram barrier confirmation
a7c714a9e gfx/nvn: normalize sRGB present snapshots for frame generation
8805195c8 games/bioshock-infinite: default to 60 fps
7163009a5 docs/ocarina: record 25b9d2fe7 pass, M2 Air/Max reports and 39-buffer AIR check
3aa26e46d packing/shader-split: port BioShock Infinite
7177eaf6b game: run BioShock Remastered at 60 fps
9b842ef85 game/bioshock-2: default BioShock 2 Remastered to 60 fps
5edba6ba2 packing/shader-split: port Ni no Kuni II with VFS3 support
24dca52c9 tools/docs_games: refresh the games table frame rates
71480507b tools/prewarm: import inbox seed lists
0587672c7 host/ldn: fix AP advertise/policy preservation, auto LCID, and iOS LAN routing
913907944 game/yo-kai: run Yo-kai Gakuen Y at 60 fps
599e680f9 game: run Batman: Arkham City at 60 fps
8f2046bca games/0100CF5010FEC000: default Bayonetta Origins to 60 fps
dbdd313bd shaders/ue3: support Batman: Arkham City
ec4b28dc9 game: Sifu defaults to 60 fps
76d2d9c96 rewriter/fs: bake ExeFS code patches before rewriting and add SD card mounts
3d3f4c5bb host/movie: read VideoToolbox H.264 planes directly in nn::codec
e707fe35c chain/f2i: lower 64-bit F2I from float bits (PR #2059)
28ce9f7fb game/yo-kai: port Yo-kai Gakuen Y 4.0.0
731e30f69 game: add Sifu Mac profile
a4167f002 chain/ampere: translate PRMT byte-select modes (PR #2055)
14c5075e8 chain/ampere: translate MUFU.TANH (PR #2058)
f9755b237 game: Batman: Arkham Asylum defaults to 60 fps
a96826609 anvil/graphics: order terrain count clear before culling
615bc7f63 ci/checks: fix lint findings and reject oversized Unreal pak entries
e70198d7c game: Batman: Arkham Knight defaults to 60 fps
42177a499 nvn/timing: measure elapsed acquire pacing wait in @wait_ms
583949827 nvn/shaders: reach later pages in sized sparse storage bindings
5478086ee nvn/sampler: defer-release replaced sampler states and skip no-op re-registrations
606b8eda4 nvn/fstep: guard post-step snapshot lag and clamp failed probes
9810700bf game: Atelier Ryza 2 DX defaults to 60 fps
6a3c8632f games/atelier-ryza-dx: default to 60 fps
304df4d65 gfx/nvn: handle pool table allocation failure in pool_walk and img_pool_gpu
473690c1f tools/regress: decode each base shader reflection once in nvn_manifest
d6c6c13a2 gfx/nvn: scan prewarm manifests in one pass from raw UTF-8 bytes
cd6fa78e8 ios/packing: add an opt-in 60 fps build for Animal Crossing
68956542b games/kirby-dream-buffet: use the native 60 fps scene timing
45c10e29c game: add Vampire Survivors 1.14.111 profile
6bff8abe6 packing/gl: port Unrailed!
c2ff0758d game: Tomb Raider defaults to 60 fps
9fc98342d packing/tiger: port Tomb Raider Definitive Edition
599ad45d6 tools/romfs: remove partial image on failed or cancelled folder pack
795758eb2 tools/prewarm: import inbox seed lists
9962a2949 game: Animal Crossing: New Horizons gets an opt-in 60 fps Mac launcher
388d4f163 nvn/geometry: track buffer image writes before CPU indirect reads
75747dcdd tools/regress: lock and atomically mark worktree snapshot publication
b26102cf1 host/fs: notify front end when final save publication fails
17af146f1 nvn/uniform: snapshot small CPU-written uniform ranges at submit
49fd2894e tools/nup: validate child names during NUP reader construction
f3093a03e game: port Vampire Crawlers v1.5.1
b3a958359 game: port Voice of Cards: The Isle Dragon Roars 1.0.3
b4c6942dc game: Valkyria Chronicles 4 targets 60 fps
aaea3096a game: port Voice of Cards: The Forsaken Maiden 1.0.3
584db5a37 game: target 60 fps in Minecraft Dungeons
0ab309956 game: port Minecraft Dungeons 1.17.0.0
6065bdf42 game: register Valkyria Chronicles 4 base build
037c9f69e host/front_mac: clean async screenshots from Capture button and Window menu
50666f86c games/manual-samuel: register the base Switch build
dc9d82841 host/front_ios: add clean HDR-correct in-game screenshots to Photos
55d32282b gfx/nvn: add opt-in host frame generation for 30 fps NVN
fee1fdb38 host/ro: load registered online SDK NROs offline
005ab1286 tools/bench: synchronize synthetic host startup in tests
77eda7541 host/tests: stop the LDN test when the scan finds no room
b9f48bd3c tools/prewarm: import inbox seed lists
7e3166210 game: register Immortals Fenyx Rising 1.3.4
2b42f47cf host/ldn: add AP/Station local wireless and pctl/friends opt-in under DM_NETWORK=lan
90e43476e game: port Voice of Cards: The Beasts of Burden 1.0.1
600196d14 game/starlink: default to 60 fps with display pacing
6e0c4e43e game: port Monument Valley 3 1.5.20461
e333418dc gfx/nvn: use Metal 3 acceleration structures on pre-Apple9 GPUs
946d1d0a2 game: port Monument Valley 2 1.0.385
948dbcc7a game: port Starlink: Battle for Atlas 1.0.6
41f9c100b game: port Monument Valley 1.0.643
107924999 nvn/tests: assert mdx_run count in t_mdx_prescan after indirect barrier
fff9406c2 tools/prewarm: import inbox seed lists
20498f7a6 nvn/indirect: order draw-written indirect caches on barriers (PR #1888)
db0c6fec1 game: port Kirby and the Forgotten Land Switch 2 Edition
e237dca70 tools/prewarm: import inbox seed lists
ca164b60f docs: list the native Yaz0 decoder switch
3e5d9aa84 tools/tests: isolate NSO registry checks from timing setup
9cd5cc563 tools/tests: check the Unreal Pak offset type
2c147a6a6 host/net: make descriptor and receive checks explicit
17fe70698 game: run Wolfenstein II at 60 fps
2da152b29 game: port Wargroove 2 v1.2.12
cbb5993d5 host/movie: detect Halley's AAC buffer capacity
ad3ce0bf0 host/net: cancellable IPv4 DNS resolution in DM_NETWORK=online
c14e5337b nvn/replay: default encode thread on Mac and count queued pass splits
d83d77fda game: port WITCH ON THE HOLY NIGHT 1.0.3
1947b1f1b game: What Remains of Edith Finch targets 60 fps
1c57515f7 host/net: wire LAN peer discovery, launcher UI, and plists
c2ba5cb4f game: port Wargroove 2.1.7 with Double Trouble
8f33ecac5 nvn/pools: keep live descriptor ranges disjoint
bc832068e host/movie: report decoded MIME and SDK AAC capacity
b2c9cee44 chain/halley: split Switch shaders from asset packs
3c5f81037 game: port Wolfenstein II: The New Colossus 1.2
b256b06dc nvn/pools: refresh sampled textures after CPU writes
689a4a81c packing/uepak: read version 5 paks and port Edith Finch
1d0d6c29d game: run Uncharted Waters IV HD at 60 fps
2faee5917 game: target 60 fps in Green Hell
9c7812420 host/net: split DM_NETWORK lan/online modes, decouple LAN hooks, preserve broadcast, fix OOB poll
5d7afcaf2 game: port Green Hell 1.0
dcecd27d6 game: port Wingspan 1.7.723
5b6180e05 game: add Uncharted Waters IV HD profile
f53f80cb3 host/net: nifm reports the interface the default route leaves by
2863bbd9d host/net: store EventFd in network mode's socket table
df390bbcb host/net: RecvMsg and SendMsg in network mode
bce6c4cc7 game/sonic-racing: select native 60 fps for one-player races
e227582a5 nvn/present: lift the GPU clock when a lowered clock holds 30 fps (PR #3586)
f0b07053e nvn/sampler: keep game anisotropy for single-level textures (PR #3592)
5b5877b03 host/net: share nn::socket errno with the game's C library in network mode
5a855a5d5 nvn/fstep: isolate CPU-failed probes and bound GPU ratio suppression
5ea094954 game: target 60 fps in Subnautica: Below Zero
13f6e12e8 game: port Sonic Racing: CrossWorlds 1.41
26e7a282e game: target 60 fps in Subnautica
aa6431a46 game: target 60 fps in Frostpunk
3a9cfbde9 tools/prewarm: import inbox seed lists
aeb71e146 game: target 60 fps in Rune Factory: Guardians of Azuma
c01f2964e game: port Frostpunk 1.0.1
ef9ca1e7e game: target 60 fps in GRIME
bbf8e4353 game: port Rune Factory: Guardians of Azuma 1.1.4
580b17518 game: target 60 fps in Core Keeper
67be198d1 game: port DOOM + DOOM II 1.0.6
2b67b3819 game: port GRIME 1.3.9
c317d8ab8 host/fps: pace GRIME II at a 60 fps target
ffd304ee3 game: port Core Keeper 1.3.0.5
0f65c9d07 host/vi: add Switch 2 docked TV resolution setting (DM_DISPLAY_RES)
f669c82a8 game: port GRIME II 1.3.19000
80ed47109 game: target 60 fps in Grand Theft Auto Vice City
0d0f4b12c game: port Rune Factory 3 Special 1.0.4
f58dee3aa host/net: opt-in nn::socket network mode on the host's own IPv4 sockets
b35f4eb72 docs/ocarina: record M2 Pro raw_noinline A/B results for #2909
e99010f45 host/audio: add opt-in legacy AudioIn capture over the Mac microphone core
af1e51593 game: port Grand Theft Auto Vice City 1.0.8
f82adf92f game: port The World Ends with You -Final Remix-
10ad9df3b game: The Sokoban 1.0.0 boots and plays
584b15391 game: target 60 fps in Grand Theft Auto San Andreas
05eab4bb9 host/tests: remove save-sync fixtures without a shell
3ea5059d6 nvn/keysnap: read the header before the snapshot bytes
569b5e48d tools/yaz0: fix lint for dynamic test state
de4b832c3 game: port Ticket to Ride 1.10.0
98852cc6f nvn/replay: reuse args across program switches and unify serial notes on SER_LOG
036491622 game: port Grand Theft Auto San Andreas 1.0.8
58cc78fcd tools/prewarm: import inbox seed lists
3d2cc32c1 game: port Tetris Forever 1.0.7
beb6fa387 game: port Tetris Effect: Connected 1.0.0
771b1c07d tools/prewarm: import inbox seed lists
5727e09bc game: target 60 fps in Grand Theft Auto III
b1f95bdb9 ios/prewarm: scope upload receipts and skip repeated filtering
b51e9cb42 gfx/shaders: keep NDSR HMMA operands out of scratch and shuffles (PR #3553)
fcfb33034 game: port Grand Theft Auto III 1.0.8
7d6b20c2a game: port Avatar Legends: The Fighting Game 1.0.5
4448a49e1 rewriter/totk: locate 1.4.x frame-step sites structurally and clear empty state pages
145a51ae5 host/hid: fix sideways Joy-Con controls for Super Mario Party
80f4450bf tools/nup: check image reuse before enumerating folder entries
50207da7b game: port Tactics Ogre: Reborn 1.0.6
f316f3a2b packing/shader_split: decode Yaz0 in C with pre-pool warmup and ASan/lint coverage (PR #3295)
457630720 tools/romfs: avoid buffered over-reads in RomFS header scans
fef587afb gfx/tools: stream shader package writes per source group
669fce93b game: port Spelunky 2 1.28.0
ceeb11de4 game: port Super Mario Bros. 35 for offline practice
d7cb86367 game: target 60 fps in PARANORMASIGHT: The Seven Mysteries of Honjo
2649ebf8a tools/build: stamp RomFS format checks with full file identity atomically
bde2e1a5c gfx/nvn: bind typed zero 2D array for 3D descriptors and split tex_fit_view (PR #2311)
bf4c02612 game: port Shovel Knight: Treasure Trove 4.2
08b2819f8 gfx/nvn: wait for in-flight deferred drains and fix sparse tile test race
0e7824173 tools/build: retire cached aoc outputs when source DLC is removed
fa180acb0 tools/rewrite: require complete module outputs on cache reuse and publish
4ad8e52dd ios/pack_ipa: close old IPA before replace and skip index without APFS
2c9db2507 game: port PARANORMASIGHT: The Seven Mysteries of Honjo
21d49e2df game: port Shovel Knight Dig 2.0.3
f9488bfb8 game: port Pokémon LeafGreen Version
ed044282c tools/bench: lock output folder and clear stale run artifacts
d8e3fe6ae gfx/nvn: capture large chunked pools whole and stream large regions sparsely (PR #1574)
9aed82d33 gfx/vk: clear all depth planes of 3D images
a8950fca0 game: port SHINOBI: Art of Vengeance 1.21
28a6459a8 gfx/vk: convert D24 depth in buffer-image transfers
e35b3cf2e game: port Pokémon FireRed Version
8f776047f game: port SUPER BOMBERMAN R 2
a167b5ecb chain/translator: apply Maxwell FMUL / FFMA .FMZ
f0eea7793 host/mac: add opt-in DM_PAD_BACKGROUND for out-of-focus controllers
4bc156259 tools/bench: exclude runs whose host exits before the route ends
9a2717d3e gfx/gl: validate framebuffer completeness
14b496e5e tools/prewarm: import inbox seed lists
63ee2b6b7 game: port Curious Expedition 2
8bb6e0b0a gfx/gl: retain framebuffer texture and renderbuffer attachments
1cbaec1a1 gfx/gl: flush deferred clear before deleting framebuffer
25322e115 packing/unityfs: read prefixed UnityFS shader bundles
faa911ca6 host/fs: publish one atomic committed save snapshot
7426ef149 nvn/present: preserve queued present texture lifetime through GPU completion
df39b4b85 game: port Curious Expedition
26d1d9fd4 host/fs: prevent competing save writers with OS store lock
b1c871552 chain/translator: keep conditional branches whose target phis differ
acc79240e chain/discard: drop dead output writes and blend guards on discarded returns
38f913d44 game: Capcom Arcade Stadium port
7a2fe5508 games: port Capcom Arcade 2nd Stadium
d882075e9 tools/prewarm: import inbox seed lists
1ca449bc9 games: port CAPCOM FIGHTING COLLECTION
c4d9f4cb8 games: port Cadence of Hyrule
46cb1d3ae games: port CAPCOM BEAT 'EM UP BUNDLE
91cddb42c nvn/diag: add DM_NVN_KEYSNAP for shader- and format-filtered draw snapshots
5ee3f6d36 games: port Opus Magnum: Complete Edition
07ff80907 games: target 60 fps in SONIC X SHADOW GENERATIONS
f720fd833 tools/profile_guess: detect dynamic Vulkan alongside an EGL fallback
6802c2935 host/swkbd: decode work-buffer offset from SDK and fail closed
e1b77dda7 gfx/nvn: size large-target render area to the pass's scissor union
cb58c93e5 tools/regress: count route seconds from the first presented frame
a7fc64340 games: port SONIC X SHADOW GENERATIONS
3561022cc game: LEGO MARVEL Super Heroes at 60 fps
729bf9435 host/nfc: put the series and figure type where ModelInfo has them
aac1c76b0 tools/prewarm: import inbox seed lists
2bd902bfa game: LEGO MARVEL Super Heroes 1.0.1 port
b18132933 nvn/tests: reset the shader library mode in prewarm checks
c9e2b11e4 game: port Pokémon Friends 1.1.5
8b4b57263 tools/prewarm: import inbox seed lists
2a8ad3469 host/fs: cap repeated read-only mount write logs
3d1058655 rewriter: enable the native 60 fps target in Sonic Frontiers
45ff1209c nvn/uniform: close completion and copy-thread races in uniform shadows
65edb5af7 nvn/memory: sweep idle uploaded textures under sustained OS pressure
99fb309ce games/phoenix-wright: port Ace Attorney Trilogy 1.1.0
29a6e9e07 game: port Sonic Frontiers 1.4.1
efb6a1ada game: add SEGA Genesis – Nintendo Switch Online
8fc54dc1e tools/prewarm: import inbox seed lists
7e9333ff4 game: register the second SONIC FORCES release
26c4514e2 nvn/shaders: map packed shader library image once and slice it
bb18e3473 game: port Ace Combat 7 cartridge release
704baa81b tools/prewarm: import inbox seed lists
a41e3d56e games/witcher3: record full macOS and iOS builds
f0af6c80b host/movie: support AVC adaptive marking and keep POC order (#3547)
2727c6f40 ci/tests: restore the host, shader and lint checks
236f12c83 tools/prewarm: import inbox seed lists
1dae211a9 host/audio: make AudioOutputUnitStop asynchronous on a worker
936e65547 game: port Nintendo Switch Sports 1.5.0 with 60 fps support
c3ff3e79a nvn/prewarm: bound iOS startup prewarm and copy-mode prefetch
2c70d9d38 packing/nro: default nro_optional to empty in capture_nro
b2dbe1d42 tools/prewarm: import inbox seed lists
abb1163f4 game: NBA 2K26 native 60 fps for Quick Play
e41830866 game: port NBA 2K26 Switch update 1.10
34ade7c70 packing: extract Visual Concepts NVN shader records
499ae2e3b host/svc: preserve the output register for invalid GetInfo types
0ac71d129 host/ro: initialize the runtime linker lookup callback
e01a142e3 game: enable native 60 fps for WRC Generations
97f5ba3d7 game: port Danganronpa S: Ultimate Summer Camp
a4efa1af6 game: port WRC Generations
40cb58477 host/frontends: add opt-in DM_EVENTS session lifecycle stream
5dbc6f045 chain: read PAK2 shader resources for Splintered Fate
9c575ed1c game: add provisional Mac profile for Splatoon 3 12.0.0 (PR #3140)
7a2f79bc4 tools/engine_patches: add REDengine 3 histogram clear barrier
776d44be6 tools/prewarm: import inbox seed lists
c2f2afddf game: port Bluey's Quest For The Gold Pen
61f149ee6 game: port NINJA GAIDEN Ragebound
ab4e41046 nvn/dirty: track and protect contiguous runs spanning adjacent pools
be8015128 game/bluey: default Happy Snaps to 60 fps
243056fab games/danganronpa-v3: default to 60 fps
e3d6dcf41 tools/prewarm: import inbox seed lists
79dc246bf nvn: keep presentation and shader depth on their devices
125321d87 chain/renderdragon: read NVN materials for Minecraft Legends
4d256070b gfx/nvn: use placement sparse for small GPU-written sparse textures
d03582206 game: port Bluey's Happy Snaps
4f4e737c4 rewriter: preserve Unreal allocator constructor stores
dfe9d2e20 gfx/tests: load dmsh_build imports in test_dmsh_logic fixture
272abe3c9 tools/prewarm: import inbox seed lists
bdff9165d nvn/vertex: use native Metal stage-in fetch for 8/16-bit i2f attributes (PR #1005)
cf015f60b game: port Danganronpa 2: Goodbye Despair Anniversary Edition
275568b6b game/skyrim: default to 60 fps
10fc6ef2a gfx/nvn: gate depth writes in depthless MTLDevice passes; XC2 S2 iOS
a12f590c5 game: port Danganronpa: Trigger Happy Havoc Anniversary Edition
d4ee9b491 game/skyrim: match the Havok startup guard across builds
edae8fafb game/sonic-forces: render gameplay at 60 fps
600547ee5 host/haptics: drive Amazon Luna controllers through erm_hid off-queue (PR #980)
085c53887 game: port SONIC FORCES 1.1.0
87a7e8d2b nvn: invalidate packaged texture views on usage upgrades
e8c62b9c1 chain: read Needle NVN1 control spans with trailing data
e7c853fd5 game/skyrim: port The Elder Scrolls V: Skyrim
5f65dd929 ci/lint-c: drop the stale loader array bounds finding
19e8b9bb3 packing: narrow the extracted build target before path lookup
79325a4b9 nvn/alias: preserve write barrier epoch across deferred alias flushes
39c54059e games/totk: record Sifumim Shrine tile-read verification (#807)
82d07955d host/crash: read stack dump safely with vm_read_overwrite
fde1272ee tools/prewarm: import inbox seed lists
8c31ce97e game: port Clubhouse Games: 51 Worldwide Classics
36bc4312f nvn/pso: return an error for a missing compute function (PR #3519)
03f8efbd1 games/04007EF01F8AE000: drop unused 4.75 GiB heap from mem_reserve
748ba15fd mac/launcher: stop refitting the settings window on external height resizes (PR #3505)
79347aa9b packing: rebuild from an existing build folder
e440f9543 gfx/gl: add eglGetConfigs, DSA buffers, PBOs, BGRA swap and renames (PR #236)
7744f7429 host: search subsdk modules when sdk is absent (PR #236)
f765fbbd8 game: run Overcooked! Special Edition at 60 fps
87a3c02fc game: Age of Imprisonment reaches its first battle on Mac
962077272 rewriter/jump_solver: end the block at a call that never returns
9c253de7e game/torna: keep patch helpers private (PR #3534)
e163ee12b docs/frame-rate: record #2362 cfdb5e3b A/B latency and direct-scanout findings
b6a14e203 gfx/gl: implement eglQuerySurface over tracked EGL surfaces
0032e5ca1 game: port Trails in the Sky 1st Chapter
074190010 packing: accept alias cuts in iOS embed metadata
b5ed40160 game: port Overcooked! Special Edition
0efbf2720 host/tests: stop save snapshot reads at a short block
f2fc8855c tools/prewarm: import inbox seed lists
1a4d647b8 game: port Shantae: Half-Genie Hero
c96b01742 games/game: delete unused read_text_maybe_gz helper
8b2783e52 tools/pack_nup: use io.BytesIO in Nup.read
81fc90be3 game: port Bluey: The Videogame
08cee7fad game: default Overcooked! 2 to 60 fps
93c964da2 game: Romancing SaGa 3 adds an experimental 60 fps mode
3fa4e26e0 gfx/nvn: align buffer-texture copy offsets and strides on GPU
cf43fe450 host/audio: create release notify worker only when guest event exists
faadc6886 game: add Overcooked! 2 support
83e0abbe9 tools/prewarm: import inbox seed lists
9f347a221 tools/pack_nup: bound zstd decode chunks to 1 MiB and validate before write
25e67a970 docs/ocarina: classify M4 graveyard #2909 report under fixed #3274 window
155c6bd6c tools/shader_lib: short-circuit packed shader-library detection
8074fbe61 docs/ocarina: record 43e816d81 bisect, stage A/B and offline AIR analysis for #2909
2a5b9d566 tools/pack: prune obsolete cross-format sidecars on successful version pack
5ab1a5b46 game: port Shantae Advance: Risky Revolution
423b35853 gfx/gl: order dynamic immutable glBufferSubData against GPU draws
05e743164 host/nfc: clear the two clang-tidy findings in t_nfc
623adeb59 tools/pack: invalidate NSP extract.key in dump and NUP writers
f98b67038 tools/prewarm: import inbox seed lists
a484868c3 game: add Romancing SaGa 3 support
6499442b4 host/hid: handle absent external controller bus devices
cb08cd2dd host/audio: bound AudioOut admission by unreclaimed in-flight buffers
064329b91 host/save_sync: reject foreign-title cloud bundles on send
d9200e9e9 game/torna: default to 60 fps with matched camera timing
4d6f4a856 game: ACE COMBAT 7 targets 60 fps
6436a0d3e tools/prewarm: import inbox seed lists
0d32e762b game: ACE COMBAT 7 adds a provisional Mac profile
8d868755f chain/unreal: read standalone GLSLC outputs in paks
1b5c7105f chain/unreal: probe zlib shader headers before full inflation
9332258a7 game: port Xenoblade Chronicles 2 Torna 2.0.1
e693bb899 game: port LEGO Harry Potter Collection 1.0.1
613bc92eb tools/prewarm: import inbox seed lists
ac06047e6 host/thread: store thread handle at ThreadLocalRegion+0x110
9e689c5ba tools/prewarm: import inbox seed lists
32a223bc6 nvn/pso: suppress prebuild timer flushes, capture C/M directly, and bound tool waits (PR #3491)
35346bb52 host/switch2: request low-latency BLE interval and adapt clock/rest rate (PR #2422)
a57c76cff packing/jit: play a profile route during boot captures
49daedc8b vulkan/blit: handle nearest scaled depth-only image blits
3986b54d3 game: port Sega Mega Drive Classics 1.0.2
c6b805a97 game: port Nintendo 64 – Nintendo Classics 4.2.0
5ddd359fe host/movie: match AVC input capacity and port Shantae
17cd080f4 host/fs: name packed RomFS image reads in DM_FSLOG (PR #3438)
588453287 tools/bug_report: collect Metal compiler crash reports of the host (PR #3414)
c5bf612ab opengl: support Shantae 1.0.1
43180179b ci/tests: provide the ray tracing program recorder in the CPU fixture
c93492cbb host/haptics: drive Stadia controllers through shared dual-ERM HID report 0x05 (PR #1819)
5c8e97bee host/nfc: scan an amiibo dump onto the host's virtual NFC reader (PR #2151)
c307fdfbd gfx/nvn: capture ASTC textures and Switch 2 sdk_ounce state (PR #1236)
42323eaf7 tools/regress: fail list with exit 2 when --games-dir has no Mac builds
9164462f1 nvn: keep render passes open across indexed geometry uploads
7033be25c nvn/alias: skip compressible-to-compressible alias copies and empty post-clear passes
710d1da1f game: port Game Boy Advance – Nintendo Classics 3.2.0
3e0d89dfa ci/lint: compare PR ratchets against HEAD^1 instead of moving base branch
6a80c9699 tools/prewarm: import inbox seed lists
f0b49e693 game: port NEEDY STREAMER OVERLOAD 1.4.0
a5061c52d game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
60ef50c36 game: port Game Boy – Nintendo Classics 3.1.0
bb865c46e game: Mario Kart World adds prewarm seeds
e3b9445ab docs/games: mark Mario Tennis Fever 3032440e5027bbe5 resolved
942c1453a tools/regions: treat gated Unreal engine region as host-sized (PR #1863)
fc77e2555 tools/regress: omit symlinked patches.py from derived profile copies (#3492)
dbe98b76b game: port Graveyard Keeper 1.0.0.4633
5cd943469 nvn/queue: preserve program identity in recorded binds (PR #3487)
9e2d31c2a tools/prewarm: import shader-map-validated rows from legacy inbox
974182909 game: default Romancing SaGa 2 to 60 fps
1926d7c69 tools/prewarm: allow filtered inbox imports without local shader maps
02c836dc0 nvn/prewarm: handle an absent bundled manifest path
5c15546d5 tools/prewarm: accept sequences of game directories
424b8f5bc game: port Romancing SaGa 2: Revenge of the Seven 1.1.0
f4476ea23 tools/prewarm: require shader-map filtering and prune manifests
7128b4d1a rewriter/sdk: match Switch 1 SDK 21.4 node-area constructor
99f66edee host/threads: answer no-owner lock words as Horizon does (PR #3486)
3865eb214 gfx/tools: read TT Games .DATNX archives with self-contained LZHAM
68e2c10c3 tools/prewarm: import inbox seed lists
4bf466774 nvn/pass: blit zero clear_tex rects and tighten barrier invalidation
165e4db93 nvn/texture: a view without a target reads as the texture's target
35487cea4 packing/extract: read an update's manual patch over the base of its type
5ffc59073 launcher/prewarm: add button to update prewarm list from GitHub
b3bd6a16c nvn/upload: stop spurious sparse re-uploads and anonymous file-wire scans
600fefedf games/hogwarts: default to 60 fps
8a40b9685 game: Tomodachi Life targets 60 fps with host pacing
5c8bee96a nvn/prewarm: guard gzip manifest buffer allocation
9da1c9bf6 host/tests: handle failures when reading memory diagnostics
17d360337 tools/lint: resolve the Python ratchet failures
63a282dc7 nvn/tests: resolve sibling imports in the cubemap test
47dcfcd8a ci/tests: install glslang for OpenGL shader tests
cec5ff248 packing/shader_split: port Tomodachi Life 1.0.2
e5b4feb4d game: WarioWare: Move It! register 1.0.0
2fba9fe49 tools/proc_group: share parallel rewrite cancellation and cleanup
995c76b2c scripts/nsp: narrow GL and Vulkan shader build fingerprints
c7e3d5c64 nvn/pass: allow barrier-free bindless continuation and lazy-clear adoption
389d43a98 tools/nso_fnmap: use shared nso_code unwind reader
2c3702e91 tools/prewarm: import inbox seed lists
fb7c1a308 games/hogwarts: port Hogwarts Legacy 1.0.5
52471c9c4 launcher: render out-of-range and nonfinite locked ranges safely
8ba6fbc98 games/0100C6F01C4F8000: add Japanese Peace Walker profiles with shared sync fix
fd64dd0a5 host/memstat: fix dyld submap classification and DM_MEMSTAT_DUMP trigger
f92372890 gfx/vk: return ordered GPU timestamps for individual Vulkan markers
0b02a8113 gfx/nvn: support gzip-compressed pso_manifest.tsv.gz
9647b57bc gfx/vk: use single-aspect depth/stencil pitch in buffer-to-image copies
6feb1d3f0 tools/pack_dump: preserve edition program IDs and resolve NACP add-on base
cab873fa6 tools/prewarm: import inbox seed lists
3ea0dd137 gfx/gl: eliminate overlapping translation jobs for untyped and typed sources
8797ab6dd game: Battlefront Classic Collection 60 fps verification
40b4cbdb0 host/fs: release save mount names on unmount
d43daff9d game: Battlefront Classic Collection 1.0.4 profile
a48981410 vulkan/upload: advertise a tight buffer copy pitch hint
c03d17aab packing/vulkan: read REI shaders from UCFB archives
8bb1d07aa tools/nsp: invalidate GL/Vulkan shader libraries on base image or capture edits
3fcdf18f6 nvn/gpuarchiver: extract Metal compiler cache cleanup
7ce79665f packing/shader_split: extract the RE Engine archive reader
8cd6f8655 host/tests: require a valid save-sync bundle snapshot
d58ddb4f2 host/save_sync: preserve conflicting cloud saves on local read errors
6c402c401 nvn/pool: close pool-teardown races and check live pool tables
53b6e312f tools/prewarm: import inbox seed lists
8283d634c nvn/upload: suballocate sparse page tables from shared upload block
2caac44f4 host/fps: recognize Unity NVN vblank timing
6b2111f3e games/010006E0230AC000: add Tales of Eternia Remastered 2.0.0 and 2.1.0 profile (#2985)
4f0693fdd games/01000B20117B8000: add Re:ZERO - The Prophecy of the Throne 1.0.0 profile (#1687)
76da975ef ci/lint-python: drop resolved patch_nso findings
729484021 nvn/tests: pass the color attachment flag in t_pfv
6f8acd18c host/fs: validate directory paths before lookup
3facc519d games/0100005027A18000: add Graveyard Keeper 2 1.0.5 profile
7801ddc3b games/010049901D704000: add Shin chan: Shiro and the Coal Town 1.0.2 profile (#624)
f59463bc1 tools/prewarm: import inbox seed lists
108ce101a games/0100A0902789A000: add SpongeBob SquarePants: Titans of the Tide 1.4.0 profile (#719)
e539d8a6f games/0100990011866000: add Aokana - Four Rhythms Across the Blue 1.01 profile (#1372)
46493b0d7 scripts/build_ipa_from_nsp: reuse package and RomFS sizes in build and survey
1a759cef1 games/0100C07018CA6000: add Baten Kaitos I & II HD Remaster 1.0.3 profiles (#1948)
b7c479391 host/fs: stream image children in overlay directory handles
f3d215e72 games/0100DCD01525A000: add Persona 3 Portable 1.0.2 profile (#3050)
254409635 games/010069C00401A000: add RIVE: Ultimate Edition 1.22 profile (#3326)
5a6b46e9d game: add Cyberpunk 2077 Switch 2 profile and prewarm list
42cb28551 game: port Night in the Woods 1.0.2
8d9389156 games/0100CD4012DCA000: add ROMANCE OF THE THREE KINGDOMS XIV with Power-Up Kit (Asia) 1.1.1 profile (#3451)
54463ed83 host/fs: normalize overlay directory suffix once
689ef7b67 gfx/gl: synchronize ordinary write buffer maps with pending draws
cfdb5e3bb game: WarioWare: Get It Together! adds base 1.0.0 profile
8d2f6b576 gfx/nvn,chain: split 4 GiB gmem_map ranges, single-pool 2 MiB hints, and 2-entry raw global cache
c3c786ffd host/front: label SDR sRGB and HDR extended linear sRGB (#3454)
92dea66c4 nvn/pso: reject non-color-renderable colour attachments and drop bad Ocarina seed row (#3462)
24f217717 host/save_sync: honor offline save sync choice
a325ae21c tools/prewarm: import inbox seed lists
c8cb821e5 game: run Naruto Storm 4 at 60 fps
49998bfe2 game/minecraft: add Nintendo Switch Edition 1.0.17
ae7a69215 ci/lint-c: remove resolved NVN findings from the baseline
1179da4a4 nvn/tests: check stderr capture in the depth mode test
b43124a02 nvn/texture: check handle-table lead storage before copying
fff2edee9 nvn/profiling: distinguish the geometry setup phase
0e1683c05 nvn/pso: build legacy key fixtures from field offsets
6d7682b1d tools/tests: scope the ktgl_zl scanner mock
eeee07a3a tools/jump_solver: type the callee state for pyright
3ec05262e tools/prewarm: import inbox seed lists
3b9eb19bb game: port Naruto Storm 4 Road to Boruto to Mac
df26b3b59 packing: keep OpenGL capture lists in shader-only profiles
4d1e1eb58 nvn: validate a sync when installing a new queue fence
5f2147dca game: target 60 fps in Demon Slayer and prewarm the opening fight
92239217d tools/prewarm: import inbox seed lists
5cf95ddee gfx/chain: fold exact FPMinMax signed-zero, unordered FP compare, and FTZ checks
ab2712dfc tools/prewarm: import inbox seed lists
670ac2ebb gfx/chain: recover aura buffer-texture fetches through c1 literals
5a81a1031 game: STORY OF SEASONS: Grand Bazaar targets 60 fps
5e388b57f game: port STORY OF SEASONS: Grand Bazaar
7c5ad2c4b nvn/texture: track backed sparse mips and reuse uploads
ecc1ecbcc host/ngc: report a valid offline content version
b2e803f2e game: port Demon Slayer The Hinokami Chronicles 2
3142c2ac7 tools/engine_patches, games: cut REDengine 3 48 GiB VA reserve, add US Witcher 3
83493e948 gfx/chain: coalesce same-base raw global loads with 2-page zero-call lookup
d379ceda3 tools/prewarm: import inbox seed lists
c52ab2d0f nvn/feedback: read tile after ORDER_FRAGMENTS_TILED barriers (#3375)
8f95f178b nvn/present: enable standing-frame drain on the 120 Hz display link
7bc66e5a3 tools/prewarm: import inbox seed lists
a9fef4553 game: port DRAGON BALL FighterZ
25c5566ae mac/front: keep variable refresh at 60 and 30 fps on the 120 Hz link (PR #3448)
496b8e6c4 game: Stray defaults to 60 fps
8955c6bde gfx/nvn: allocate uniform-buffer handle tables in the frame arena (#3446)
e03edbd77 packing/shader_split: read Vector Unit APF packages (#3223)
94318b010 game: port Stray
e68ccb49a tools/prewarm: import inbox seed lists
4041b0822 games/0100E870163CA000: add Batman: Arkham Asylum profile (#3338)
249b003da nvn/fstep: probe the hold between when kmin does not fit (#3388)
91da6b21e vulkan/formats: add VK_EXT_4444_formats and GPU conv copies (PR #3443)
7669f465f game: port Love Is All Around 2
c6a187a50 packing/ue3: read compact shader records without stored NVN controls (#3337)
ebf356dc1 nvn/present: add opt-in dedicated Metal 4 present queue (DM_PRESENT_QUEUE)
dd07f6a3e nvn/present: add queue-wait probes @gpu_q_ms and @pres_q_ms
31cbdf1f1 host/hid: rejoin a game-split Joy-Con pair via merge, LR mode, or hold (#3425)
c4c5143bf gfx/vk: implement all twelve VK_EXT_extended_dynamic_state states
2e0c2b059 gfx/chain: ignore non-element device references in constant_reads
e500dfc3f packing/shader_split: inflate Team Ninja's sized chunked zlib .ZL_ files (#3437)
ec22116a8 nvn/shaders: reset depth state on device init and key cache by depth
3a177d45e tools/prewarm: import inbox seed lists
25346cb0b nvn/replay: cache per-draw state, pipelines, streams, and arg patches
6cba6201b gfx/nvn: back large sparse 3D textures with 16 KB placement sparse tiles (#3456)
41b4ed95e nvn/alias: flush open pass before choosing uncompressed alias sync source
fe76f31d0 rewriter/jump_solver: summarize bounded non-escaping callees for stack slots
e26d42aec host/fs: resolve ApplicationId 0 to calling application in save calls
63611f3e4 nvn/replay: cache per-draw feedback and deferred-update scans
39fdbff96 tools/prewarm: import inbox seed lists
5c841a856 nvn/replay: trim hot-path ARC, lookup, and diagnostic overhead
7ba14f791 gfx/nvn: eliminate bindless pool and view-cache churn across submissions
6ccaca8e2 nvn/queue: bulk-copy flatten, pool buffers, and trim record overhead
c0fdbda57 gfx/shaders,nvn: specialize out steady-state pool read marks and defer active-RT alias syncs
893f48410 tools/prewarm: import inbox seed lists
b78f3da07 nvn/present: add HDR output (BT.2446 inverse tone map, game's own HDR) (#3216)
ada6bba01 tools/prewarm: import inbox seed lists
9ef8c65ef nvn/prewarm: accept _bgv geometry reader pipelines
5cbfbfea7 tools/prewarm: import inbox seed lists
b635080fd packing/nup: add --verify to check every file without writing (PR #1649)
43173db57 gfx/tests: update t_rt_recycle for placed-texture residency
066d2fadd gfx/nvn: report double-held textures by pool type in mem_census (#1281)
089c1e5b1 game/0100DCA0064A6000: guard billboard skeleton lookup in RenderManager::RenderFrame
18a2480ac tools/prewarm: import inbox seed lists
d4d5c88b2 tools/prewarm: commit each inbox import as one batch
b78767c6e game: Hollow Knight: Silksong adds prewarm seeds
b79569869 game: It Takes Two adds prewarm seeds
1c3724f10 game: Assassin's Creed® Ⅲ Remastered adds prewarm seeds
2509b0b85 game: DRAGON BALL XENOVERSE 2 FOR NINTENDO SWITCH adds prewarm seeds
dd6ba39e7 game: FINAL FANTASY X/X-2 HD Remaster adds prewarm seeds
3612ec074 game: Mario Kart 8 Deluxe adds prewarm seeds
424583b73 game: The Legend of Zelda: Echoes of Wisdom adds prewarm seeds
7071a5ef2 game/040015100B514001: add prewarm seeds
033501bf5 game: Minecraft Dungeons II adds prewarm seeds
d73df4155 game/0100D2D0190A4000: add prewarm seeds
d184d1e6a game: OCTOPATH TRAVELER II adds prewarm seeds
4c8f7efce game: DARK SOULS: REMASTERED adds prewarm seeds
8ed199c78 game: PRAGMATA adds prewarm seeds
4d89f250a game: Pokémon: Let's Go, Pikachu! adds prewarm seeds
a67695c02 game: Super Smash Bros. Ultimate adds prewarm seeds
4a7a373f2 game: Donkey Kong Bananza adds prewarm seeds
65043e64e game: Pokémon Legends: Z-A adds prewarm seeds
16a1ccfbc game: Donkey Kong Country: Tropical Freeze adds prewarm seeds
6d4be5e4c game: Pokemon Pokopia adds prewarm seeds
bd23a1c59 game: Rhythm Heaven Groove adds prewarm seeds
b0511b41c game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
418d95180 game: Red Dead Redemption adds prewarm seeds
585dd907a game: Orbitals adds prewarm seeds
e9f0e94e5 game: Nintendo Switch Sports Resort adds prewarm seeds
1670fd26d game: Animal Crossing: New Horizons adds prewarm seeds
69721307a game/0400453019AA8001: add prewarm seeds
a1e04fc65 game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
7358330fa game: Super Mario Odyssey adds prewarm seeds
045c179f1 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
717e51f07 game: Mario Kart World adds prewarm seeds
82bada1b7 game: Mario Tennis Fever adds prewarm seeds
de9585970 host/switch2: fall back to the console command channel for Joy-Con 2 replacements
03c90315f ci/tests: restore checks after host and shader profile changes
e32e556ce tools/tbdr: export budgets without a generated shader map
02d587737 nvn/sparse: preserve boundary fragments when cutting shadows
f36fa59be game: Captain Toad: Treasure Tracker adds prewarm seeds
eaa89abcf game/0400453019AA8001: add prewarm seeds
85a76536a game: DARK SOULS: REMASTERED adds prewarm seeds
b020ebe5e game/0100FE701475A000: add prewarm seeds
8222e1825 game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
c3a3739eb game: Metroid Dread adds prewarm seeds
f437fe7e4 game: Mario Kart World adds prewarm seeds
150a18c66 game: Donkey Kong Bananza adds prewarm seeds
5b4f2c97b game: The Binding of Isaac: Rebirth adds prewarm seeds
b366830b5 game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
d377dc9b3 game: Pokémon Violet adds prewarm seeds
4031aa56d game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
89da762cc game: Mario Tennis Fever adds prewarm seeds
4666610e0 gfx/gl: list named block members as active uniforms, add glGetActiveUniformsiv
7d398f7a9 game: Mario Kart World adds prewarm seeds
c4c63f588 gfx/shaders: cache raw global memory range and delta in shared registers
a83895425 opengl/shaders: drop empty file-scope declarations in GLSL (PR #3415)
fee528277 game: Super Mario 3D World + Bowser's Fury adds prewarm seeds
db1599731 game: Super Mario Bros. Wonder adds prewarm seeds
64bf81854 game: OCTOPATH TRAVELER II adds prewarm seeds
93ffd8af0 game: Super Smash Bros. Ultimate adds prewarm seeds
ed07c3d6e game: Castlevania: Belmont's Curse adds prewarm seeds
be4228081 game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
16b2da9b1 game: Mario Kart World adds prewarm seeds
019ca6922 game: Pokemon Pokopia adds prewarm seeds
183c4563d game: Splatoon 2 adds prewarm seeds
fa07c09f1 games/profiles: generate shader split tables at build time instead of committing them
9657b82c7 game: Pokémon Scarlet adds prewarm seeds
7a5c0c93a game: The Legend of Zelda: Echoes of Wisdom adds prewarm seeds
cdf8a1352 game: DARK SOULS: REMASTERED adds prewarm seeds
dcc908579 game: Kirby and the Forgotten Land adds prewarm seeds
99796d09f game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
44b2912f5 game: Mario Tennis Fever adds prewarm seeds
a181de9bb game: Nintendo Switch Sports Resort adds prewarm seeds
331671739 game: Mario Kart 8 Deluxe adds prewarm seeds
10c5d44ce game: Super Mario Odyssey adds prewarm seeds
3c3847608 game: Orbitals adds prewarm seeds
e168b5e1b game: Donkey Kong Bananza adds prewarm seeds
3d6b4975b game: Mario Kart World adds prewarm seeds
a29058b61 game: PRAGMATA adds prewarm seeds
564e31941 game: FINAL FANTASY RESONANCE adds prewarm seeds
c79fb4d17 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
9067f3ba1 game: Pokémon Legends: Arceus adds prewarm seeds
eb3a5732e game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
40df4d9a1 game: Super Mario Bros. Wonder adds prewarm seeds
a6f301d5b game: Pokémon Legends: Z-A adds prewarm seeds
28d41fc9d nvn/prewarm: stop recording and prewarming standalone S rows
1a54371cf gfx/nvn: bring Cyberpunk 2077 to Mac gameplay
46ba619a5 game: Cuphead adds prewarm seeds
4fbe83b09 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
0431a0e55 game: Outer Wilds adds prewarm seeds
6b0295f04 game: Outer Wilds adds prewarm seeds
04be4be64 game: Donkey Kong Bananza adds prewarm seeds
ebd644984 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
7ba2b149e game: Splatoon 2 adds prewarm seeds
a4e520da6 tools/prewarm: select shader maps by capture version
21b16f590 tools/prewarm: keep inbox captures with missing shaders
d83dfa646 game: Splatoon 2 boots and renders the Mac aiming tutorial
fab073b14 packing/shaders: read SARC byte order and agl fallback archives
a383253ae host/oe: handle the SDK gameplay recording work buffer
4b6150a76 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
7dc4e93b4 game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
6401094cb game: Nintendo Switch Sports Resort adds prewarm seeds
61ba3350d game: Splatoon Raiders adds prewarm seeds
18b8e4a99 game: FINAL FANTASY RESONANCE adds prewarm seeds
b22cac7a6 game: Mario Kart World adds prewarm seeds
67e108e69 game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
004fce5b6 game: Assassin's Creed® Ⅲ Remastered adds prewarm seeds
9fd5bbef9 nvn/tests: widen the depth-plane coordinate before adding
00ef88cd0 game: Splatoon Raiders adds prewarm seeds
6d5bb9217 game: Super Mario Bros. Wonder adds prewarm seeds
66bd371b5 game: Hyrule Warriors: Age of Calamity adds prewarm seeds
7d1a744e1 game: Cuphead adds prewarm seeds
0af81b4cf game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
b4aa8c1a4 game: FINAL FANTASY RESONANCE adds prewarm seeds
c5cb0d883 game: Hades II adds prewarm seeds
1c99c126f game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
f3efb3754 tools/prewarm: import geometry pairs
cdeda5102 game: FINAL FANTASY RESONANCE adds prewarm seeds
e9cbda1d4 game: Hades II adds prewarm seeds
573838976 game: Cuphead adds prewarm seeds
bd1195b58 game: Mario Kart World adds prewarm seeds
d5b3c2d9e game: Orbitals adds prewarm seeds
883bdf0fd game: Splatoon Raiders adds prewarm seeds
38bf6f583 game: Super Mario Bros. Wonder adds prewarm seeds
35c3c5973 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
946213b3c game: Mario Kart World adds prewarm seeds
b7d6c5bdc opengl: add 11 OpenGL 4.5 direct state access entry points
d0ae53a47 packing/shaders: read uncompressed .pkdswitch members (stored == 0)
1a636be90 host/hid: answer six-axis unaltered passthrough
21d90a869 game: Hollow Knight adds prewarm seeds
4ac272587 game: Nintendo Switch Sports Resort adds prewarm seeds
5b39c840b game: Nintendo Switch Sports Resort adds prewarm seeds
305ae18ed game: Mario Kart World adds prewarm seeds
6633c7851 game: Baba Is You adds prewarm seeds
ca4b49393 game: Hollow Knight: Silksong adds prewarm seeds
732f50193 game: 13 Sentinels: Aegis Rim (Asia) adds prewarm seeds
d59373df9 game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
9f2b4a282 game: It Takes Two adds prewarm seeds
76f8d3128 game: The Legend of Zelda: Echoes of Wisdom adds prewarm seeds
b910e3a99 game: Super Mario Bros. Wonder adds prewarm seeds
aa8658fcf game: Assassin's Creed® Ⅲ Remastered adds prewarm seeds
7894f0e24 game: Kirby and the Forgotten Land adds prewarm seeds
9a763d973 game: FINAL FANTASY RESONANCE (Asian release) adds prewarm seeds
7b2344db1 game: Hades II adds prewarm seeds
e0869bffb game: OCTOPATH TRAVELER II adds prewarm seeds
8d212ca7f game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
409d1dd01 game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
89d717a2d game: Mario Kart World adds prewarm seeds
442c4409f game: Pokémon Legends: Z-A adds prewarm seeds
68a8ac492 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
d0122edf4 game: Thronebreaker: The Witcher Tales adds prewarm seeds
6bc9a5f5f game: Donkey Kong Bananza adds prewarm seeds
84731b379 game: default Thronebreaker to 60 fps
ffe0d357b game: add provisional Thronebreaker 1.0.2 support
b66ac34de game: Nintendo Switch Sports Resort adds prewarm seeds
504a7c627 game: Yoshi and the Mysterious Book adds prewarm seeds
34155e308 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
704ffe5ff game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
e644d15ee game: Pokémon Legends: Z-A adds prewarm seeds
01e8d3cda tests/nvn: allow 1 or more adopted files in t_pso_stall prebuild check
34a7b06a9 game: Paper Mario: The Thousand-Year Door adds prewarm seeds
7620c7b94 game: Pokemon Pokopia adds prewarm seeds
99856a4ee game: L.A. Noire adds prewarm seeds
624a78a78 game: EA SPORTS FC 27 adds prewarm seeds
87a4f82f3 game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
0a57ea236 game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
e864b1e9e game: Kirby and the Forgotten Land adds prewarm seeds
95a9510c6 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
729a1b11f game: Pokémon Legends: Z-A adds prewarm seeds
2bc609e00 game: Mario Kart World adds prewarm seeds
8e38d3e03 game: Star Fox adds prewarm seeds
94d8a054c game: DRAGON BALL XENOVERSE 2 FOR NINTENDO SWITCH adds prewarm seeds
af89c2480 game: Fire Emblem: Three Houses adds prewarm seeds
93133c069 game: Yoshi and the Mysterious Book adds prewarm seeds
0e587d880 game: Unicorn Overlord (Asia) adds prewarm seeds
39b27cb21 game: The Legend of Zelda: Link's Awakening adds prewarm seeds
044805078 game: Mario Kart World adds prewarm seeds
263ada685 game: Super Mario Party Jamboree adds prewarm seeds
0735f800c game/0100D2D0190A4000: add prewarm seeds
f5f82f965 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
b1ef1be1c game: Donkey Kong Bananza adds prewarm seeds
9f2282d41 game: Dragon Ball Xenoverse 2 uses native 60 fps timing
5fa41f315 packing/shader_cache: compress compile-cache blobs inline with Zstandard
8eeaf99ca game: Minecraft Dungeons II adds prewarm seeds
da83e3353 game: FINAL FANTASY XII THE ZODIAC AGE adds prewarm seeds
4d62497cb nvn/archive: batch and parallelize pipeline archive writes during prebuild and prepare
8386a7b32 game: Unicorn Overlord adds prewarm seeds
3a515a78e game: The Legend of Zelda: Link's Awakening adds prewarm seeds
c4e3ef3a1 game: Mario Kart World adds prewarm seeds
ce02afbf2 game: Donkey Kong Bananza adds prewarm seeds
d67a69af1 game: port Dragon Ball Xenoverse 2
0adf5bbc6 gfx/nvn: extend slice merging to MRT/3D targets and add level-grouped replay (PR #3374)
b84f3eb59 game: FINAL FANTASY RESONANCE adds prewarm seeds
9458c06f1 game: TRIANGLE STRATEGY adds prewarm seeds
fc2a15d03 game: Mario Kart World adds prewarm seeds
8bd55038c game: Donkey Kong Bananza adds prewarm seeds
0eca5ad4b game: Need For Speed™ Hot Pursuit Remastered adds prewarm seeds
389738fa6 game: ULTRA STREET FIGHTER II: The Final Challengers adds prewarm seeds
291ecbccb game: Nintendo Switch Sports Resort adds prewarm seeds
a2412f2a8 game/0400453019AA8001: add prewarm seeds
a5c8dc250 game: Unicorn Overlord adds prewarm seeds
6f054c88f game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
d3ef1873d game: Super Mario Odyssey adds prewarm seeds
dc9c2374b gfx/nvn: keep render passes across vertex-only barriers and leading-target subsets (PR #3374)
2d0773f41 ci/audio: make the device watchdog test deterministic
def4aca69 nvn/upscaler: draw same-encoding NDSR variants with MetalFX and add DM_UPSCALER=ab (PR #2340, #3399)
fed937db8 packing/shader_split: decode Yaz0 in batches of whole groups (PR #3295)
a0207da5a game: default Pokémon Shining Pearl to 60 fps
b1c8a98d9 game: Hyrule Warriors: Definitive Edition adds prewarm seeds
bf3a10abf game: OCTOPATH TRAVELER 0 adds prewarm seeds
b8a4fe2f0 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
7e6df4dbc game: Pokémon Legends: Z-A adds prewarm seeds
80f274914 tools/prewarm: clean up captures with no importable rows
05a370349 game: Pokémon Shining Pearl adds prewarm seeds
77ad2cc70 game: add Pokémon Shining Pearl 1.3.0
72eae3040 game: Diablo II: Resurrected adds prewarm seeds
4fd1560b9 game: Need For Speed™ Hot Pursuit Remastered adds prewarm seeds
41c5c8328 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
a8e2a97e8 game: Persona 5 Royal adds prewarm seeds
b89fa803f tools/prewarm: delete fully imported inbox captures
c6cfe86b3 packing/progress: keep shader stage open through tail and report PSO batches (PR #1691)
8b80c5d58 ios/launcher: present cloud-save folder picker directly with fileImporter
7127e74bc tools/prewarm: import inbox seed lists
56d340099 game: Ocarina of Time adds more prewarm seeds
91f737e11 game: Pokémon Legends: Z-A adds prewarm seeds
36ae90d7e tools/ue_cvar: find UTF-8 Unreal console-variable names (PR #1200)
cfdae4aa4 host/input: set GameController player lights on Mac and iOS (#2747)
ab308c96c ci: use the Mac packer source list in the launcher test
715a9403b packing/cra: validate CRA member sizes and bounds before decoding
847f634b3 packing/extract: fail on an unpatched sparse base HtmlDocument NCA (PR #1769)
c48caaea6 game: Donkey Kong Bananza adds more prewarm seeds
dc8710ec5 game: Ocarina of Time adds more prewarm pipelines
5185f8247 game: Paper Mario adds more prewarm seeds
42be93bf4 game: EA SPORTS FC 27 adds prewarm seeds
cfe002da8 game: Captain Toad adds compatible prewarm seeds
a58c10bbd game: Kirby Star Allies adds more prewarm seeds
2dbd223c4 game: Advance Wars 1+2 adds prewarm seeds
2904b61e8 docs/env: list DM_PREWARM_UPLOAD_URL in env_switches.tsv
9a2113121 host/input: read hidpad_full buttons in controller prompt
1947c0df1 host/input: open each Mac raw HID pad independently
d2a2a43d7 game: Mario Kart World adds prewarm seeds from 1.8.0
8cc3a8a34 game: Tears of the Kingdom adds prewarm seeds
074d3f643 game: Paper Mario: The Thousand-Year Door adds prewarm seeds
1a1cab4fc game: Kirby Star Allies adds prewarm seeds
748d63f34 game: Pokémon: Let's Go, Eevee! adds prewarm seeds
3659656c9 game: Pokémon: Let's Go, Pikachu! adds prewarm seeds
50b9b6615 games/0400486024DEC000: frame step and dynamic resolution on 1.0.0 (PR #3319)
6896c0c50 gfx/nvn: track dirty writes on cached sparse texture IDs
01134c233 rewriter/jump_solver: track provably local fixed stack slots
dbc26c7f7 games/0100052004384000: add Axiom Verge 1.0.3 profile (PR #1214)
432a8bd48 packing/mac-app: unify prebake into pso_offline and guard empty PSO dirs
ab8ba46ff packing/prewarm: upload changed prewarm lists automatically
c543d65ae games/0100EA300DE6E000: add Réussir : Code de la route profile (PR #1000)
38088bd2c game: Pokémon: Let's Go, Eevee! targets 60 fps
afd401e26 games/010055700CEA8000: add SD GUNDAM G GENERATION CROSS RAYS profile (PR #1052)
a7df99f84 chain/spirv: preserve per-location interpolation on indexed fragment inputs (PR #3408)
15f1f15ff games/0100CCF012E9A000: add ENDER LILIES profile (PR #1054)
7cf637e1f host/launcher: share defaults resolution across windowed and direct launch paths
a7aea546a games/010065301A2E0000: add Star Ocean: The Second Story R profile (PR #3078)
92ad99960 game: Pokémon: Let's Go, Eevee! runs on the shared host
46a837120 games: migrate 21 Unity profiles from reduced app_pool to stdalloc_cap
ba367c101 games/0100F9600E746000: add ESP Ra.De. Ψ profile (PR #1950)
923ba5713 games/010036F01AE9E000: add Pentiment profile (PR #2028)
f7f128a42 gfx/shaders: keep dm_mwa_ballot always_inline and default KK3 off (#3405)
2001c1bff games/010081A00EE62000: add Boomerang Fu profile (PR #2154)
3dbc8295c game/pikachu: target 60 fps with matched timing functions
0fc0fc65b games/010095E018944000: add Atelier Ryza 3 profile (PR #3367)
2b5b41f82 games/0400FF500E34A001: add Xenoblade Chronicles: Definitive Edition Switch 2 profile (PR #3137)
649c6d765 games/0100CF5010FEC000: add Bayonetta Origins profile (PR #2338)
e1fbe4747 games/0100354017668000: add A Little to the Left profile (PR #2661)
45cb9ddb3 games/010025801CEA8000: add stitch. profile (PR #3393)
27f765ad3 games/01009A9012022000: add Atelier Ryza 2 profile (PR #3366)
ab52234f6 games/010023301E41C000: add Fate/stay night REMASTERED profile (PR #3161)
1b51e53aa games/01002620102C6000: add BioShock 2 Remastered profile (PR #3261)
ab44edaba gfx/nvn: invalidate pool tables when registered views retire
e4ac99842 games/010016E004796000: add Bridge Constructor Portal profile (PR #2662)
a56b77d96 game: bring up Pokémon: Let’s Go, Pikachu! 1.0.2
58c30cd37 packing/shaders: preserve commas in source paths
816889e5d gfx/nvn: skip empty direct draws and zero-byte buffer copies before pool lookup (PR #3407)
327f4bcd4 host/motion: learn and subtract resting gyro bias in passive HID decoders (#3364)
31a528b35 tools/tests: add pool-table STG cases and bind sblen in test_global_memory (PR #3015)
186374d9c host/input: make passive Pro stick probe lazy and drop all-zero IMU blocks (#3364)
e1bcd58c9 docs/ocarina: record post-8ecae8c41 M1/M2 #2909 follow-ups and bisect plan
c264119cf tools/rewriter: track masked ranges on jump-solver roots (PR #3406)
30ffe58b2 gfx/nvn: avoid recursive g_rmu lock in fam_set_valid
8c7660dfe games/0400486024DEC000: merge 7,058 prewarm rows from discussion #3291
5cf87e305 gfx/nvn: rate-limit present interval change logs and summarize per 300 frames (PR #2126)
479e440b3 ios/input: wire Switch 2 Bluetooth controllers on iPhone and iPad (PR #1900)
2daf825bc host/time: report the host IANA time zone as device location name (PR #1989)
b2743d11b ci/checks: restore the lint ratchets and tool tests
6c3f27a1d gfx/nvn: reject missing texture-copy objects before pass-dump logging (PR #2158)
2f959ede5 host/audio: write DM_AUDIO_DUMP per output and unpack DeviceSink PCM
dbfe1d814 host/threads: validate DM_YIELD_BACKOFF and normalize backoff sleep timespec (PR #2231)
e8f9c8381 packing/shaders: fingerprint DLC roots separately and require shader tables in cache
85219dd1d tools/regress: cover supplemental GL shaders on mixed NVN+GL builds
fbee09455 opengl: retain bound buffers across deletion and track EGL surfaces
92cc26f0a game/alien-isolation: default to 60 fps
401c7b09c gfx/nvn: scan only addressable texels in stale-float init check
60f0fe506 host/fs: preserve save capacity records in sync and enforce fallback limit
96f1f0766 game/alien-isolation: register Switch update 1.1.5
35fea5c2e packing/multi-program: discover and pack sibling programs provisionally
96b0cc329 host/hid: let the right stick drive motion controls on Mac (PR #2968)
6234610ce host/offline: answer BLE GATT notification-path and disconnect calls offline (PR #2363)
d3e951d67 packing/dump: read extracted Control NCA metadata and Ounce Acd_1 identity (PR #1562)
5572329f3 packing/mac: include checkout provenance in Mac app reuse key (PR #2232)
b4d406352 tools/bug_report: read provenance from runtime logs and sibling NSP apps (PR #2453)
396441a92 gfx/nvn: round present viewport size before centring (PR #2295)
e8ac733c4 ios/build_ipa: fail when sips writes no icon PNG (PR #2448)
e9bcc5f35 gfx/nvn: build MetalFX DLSS scalers synchronously, cache per size, and retire on finalize (PR #3373)
6fd6bba61 packing: honor allow-damaged on matching shader tables (PR #3369)
e257bade5 games/naruto-storm3: enable native 60 fps
473c90dea gfx/nvn: cache last mesh pipeline and run-twin lookup (PR #1847)
10d532498 docs: list DM_NVN_ROP_F16 and DM_SAVE_BACKUPS in env_switches.tsv
45ff56c77 games/naruto-storm3: add Full Burst support
f90ba1de2 packing/shaders: read Fenrir NSGZ shader records (PR #3236)
1999cbd1f gfx/nvn: wait for successor present on window acquire sync (PR #3372)
1c672bac8 game: run Naruto Storm Connections at 60 fps
b9d0f8320 host/save_sync: keep atomic start-of-session save backups (PR #2455)
1abb838a2 tools/regress: Make-driven host staging and fixed-function GL mode
bfa8c0708 ios/build_ipa: overwrite existing Info.plist stamps with plutil -replace
407671726 ios/tests: share packing fixture setting GFXAPI and GD (PR #3370)
617bb33ab tools/packer: target-specific shader stamps, packed GL roots, streamed fingerprints
e65c35773 host/cheats: deliver enabled cheats once per presented guest frame
392f98a13 gfx/vk: honor partial renderArea for clears, discards, and resolves
fa4df544c gfx/nvn: snapshot uncompressed alias writer entries across sync
9a4a3c5f8 host/fs: reject stale save handles after rollback and scan read-only save mounts live
cea11c7d6 gfx/nvn: make uncompressed alias bookkeeping incremental (PR #3363)
f56fddeb9 docs/ocarina: record #2777 M1 Max GPU hang follow-up
d75a2157a gfx/nvn: zero CPU_NO_ACCESS float textures with non-finite initial storage (PR #3140)
de4ca24d5 packing/unity: support stripped Unity 2017.2 shaders (#2649)
c68421432 tools/romfs: filter NRR and recursive basename globs before building paths
2ffed890c tools/nup: scope memoryviews in Nup.copy to preserve write and decode errors
73d19ea84 tools/ue: stamp complete Unreal decode inputs and verify before publish
d65c0af0a gfx/vk: respect swapchain image ownership and acquire timeouts
7c02b857c host/sf: give duplicate service handles and in-flight requests shared ownership
caa1ab48f docs/ocarina: record #2909 M1/M2 and M5/M6 GPU hang follow-ups
0c932bc95 host/save_sync: propagate getxattr failures when scanning or packing saves
7886d3038 host/save_sync: publish conflict cloud backup before rotating
6a02debec host/input: filter mouse collections, unwrap -1..0 axes and read AC Back (PR #3352)
f15dfe462 tools/bug_report: collect macOS GPU fault reports of the host
ff6b20dbf opengl/shaders: lower variable texel offsets via overloaded GLSL helpers
59fc8445a nvn/shaders: store float colours into 16-bit float targets toward zero (PR #3348)
0834cb6ae game: port Xenoblade Chronicles X Switch 2 Edition to Mac
0a554d79f host/nvn: honour fps_hold at 120 fps (PR #3339)
67495b458 game: port Xenoblade Chronicles 2 Switch 2 Edition to Mac
9016bbe52 host/threads: keep wait polls out of clock_wait and include wait target in zero-timeout signature
eed6ffc95 gfx/shaders: match bounded int(cond) word-1 indices in first_store and float_add_msl
5ac4f7edb gfx/nvn: key prebuild and mesh prewarm dedup sets by string/dict instead of NSArray
62bcfd204 packing/shaders: preserve shared cache blobs in library images
5bdc85b1e game: port Naruto Storm Connections to the Mac
b0c7928b8 host/audio: implement AudioOut flush and port Devil May Cry 3
ef0b5be32 host/input: read unclaimed wired Xbox 360 (XUSB) pads over USB on macOS (PR #2436)
99ae7c6fc gfx/nvn: reject invalid GPU completion times (PR #1759)
b680dbb9e host/aoc: deduplicate add-on content entries while scanning (PR #1990)
00904635e nvn/pso: guard Metal cache cleanup by directory identity (PR #2691)
872601836 host/input: read PDP Wired Fight Pad Pro in Switch wired HID layout (PR #3307)
01ee10dbb host/mii: EditAndUpdateMii answered as the editor closed with no change (PR #3298)
6b3529346 packing/shaders: decode nested zstd archive members (PR #1764)
c698ab830 docs/env: add missing DM_MAC_COMPOSITED switch
6cefd10ef packing/extract: read the base RomFS when an update's data patch changes nothing (PR #3335)
04fca5c13 host/account: preserve open users across oe::ExecuteProgram (PR #3124)
ea016897c games/dsr: floor 60 fps FXR emitter intervals to 30 Hz
1c83bb5dd gfx/nvn: drop finalized pool textures from CPU-write tracking
8ddd5c3fd gfx/nvn: sync uncompressed 2D storage aliases on demand (PR #3318)
b89b2feed gfx/shaders: work around Apple Metal divergent ballot and loop-break bugs (PR #2397)
8172902d1 host/mac: use non-opaque Metal layer in mirrored fullscreen (#1821)
d85b9cb4f gfx/nvn: keep a texture registered when a copy is finalized (PR #3305)
1cfb717b6 game: port Volcano Princess to Mac and iOS
1e06abd9d gfx/nvn: convert GPU feedback timestamps in integer nanoseconds (PR #1978)
5dcd1f193 gfx/nvn: prune unregistered family serials in fam_set_valid
cde54c161 gfx/nvn: cache compressed resolution-family metadata on treg_t
325b9973a host/fs: read save data sizes from control.nacp and ExtendSaveData (PR #3334)
cfbda8fbd host/threads: back off repeated zero-timeout waits as polls (PR #3333)
168e9e780 game: port Iconoclasts to Mac and iOS
3778104bf docs/readme: lead Games section with compatibility list
930aa5971 gfx/nvn: prune unregistered serials from resolution-family lists (PR #3331)
889ffd6c7 gfx/nvn: read the pool tables' counts under g_rmu (PR #3330)
5b5504ab4 host/fs: answer path not found for DeleteFile on a directory (PR #3329)
f93067911 game: target 60 fps in Outer Wilds
7cc6f19fe docs/readme: link the community Game Compatibility List
1d6bc765f host/nvn: back GameChat virtual camera with an off-screen NVN window (PR #1323)
2b202936b gfx/nvn: fold pso_pend_kick_budget into pso_pend_kick
3736ce6ac game: port Outer Wilds to Mac and iOS
5285c89b2 tools/regress: remove unused pid_alive and own_tree helpers
fcccbfa70 host/fs: forward IsSaveDataExisting(Uid) to explicit overload
3426bd1fb host/save-sync: skip pre-launch save sync report when cloud sync is off
5e55efad8 host/fs: stream RomFS image directories by cursor instead of snapshotting
1334c97f1 gfx/nvn: remove obsolete Metal 3 DM_NVN_PASSGPU profiler
a5b00ba16 vulkan/images: track first upload of converted linear images
8a8dfcf6a tools/proc_group: reap sibling process groups on parallel rewrite failure
d14217007 host/save-sync: make cloud replacement conditional under per-title coordination
f529885c3 tools/npdm: read ACI0 via one bounds-checked section reader
b8e2645ab tools/regress: key rewritten module cache on actual inputs and verify products
23cf1ec50 gfx/nvn: report DM_NVN_CPUPROF from replay thread at mtl_sub_commit (PR #1999)
fd5ae4b9f packing/work: honor caller WORK in task-owned scratch folders (PR #1476)
41cf6091f game: target 60 fps in Apollo Justice: Ace Attorney Trilogy
9ae4907a4 docs: update pipeline look-ahead limits to match 960d203e (PR #1344)
faf91a9df gfx/nvn: skip synthetic # cover padding pairs in prebuild and offline archive
5491ae39e gfx/nvn: specialize shader entry function constants before noting g_fn4
8ecae8c41 gfx/nvn: build Metal 4 mesh pipelines whole to avoid GPU hangs
48c1154d9 gfx/xlate: write UIMAD.WIDE carry out to uniform predicate (PR #1548)
636218f6f tools/bench: stop host and release lock on SIGTERM and SIGINT (PR #2447)
d144e6e8b games/0100606026F12000: set depth_mode zero and add prewarm seed list (PR #1344)
d24d92068 host/vi: bind frame history entries to nq_worker physical present tickets
95940778a nvn/present: pace covered Mac windows by the host clock (PR #1302)
bb593d1ce host/vi: use pacer vsync grid for missing frame-history timestamps (#2339)
4fdfd4793 gfx/nvn: raise fence event from post_complete on unsignaled feedback (PR #1409)
5dfc86ae8 game: port Apollo Justice: Ace Attorney Trilogy to Mac
288803ae3 packing/regions: make address region verdicts target-aware for Mac-only builds
d83c32ec0 opengl/shaders: add missing es profile on #version 310/320 (#3292)
551228c9b gfx/nvn, tools: honor acquire sync deadlines, fix movie texture handoff/aliases, zxnb reader table, nx_extract literal opens, and provisional marker reuse
fb3ca11af nvn/present: filter minified presents with a separable tent kernel
a0d1b2f69 nvn/tests: check pool-residency kernel lookup
953e89270 nvn/tests: check movie readback buffer allocation
2746806f7 packing/profile: type decoder archive scan results
c07a3cc5b chain/split: report invalid PACx LZ4 chunks
4be2de4a4 chain/split: share the zlib header check across archive readers
ba15f55de game: port XCOM 2 Collection to the Mac
9b2ee6c7c tools/packing: discover decoder-backed archives in DLC for Oodle host (PR #1403)
9e889a862 game: Captain Tsubasa 2 World Fighters defaults to 60 fps
bd3fc7791 game: BioShock Remastered plays on the Mac + shadercache.nx reader (PR #3247)
69b618b31 host/threads: enforce Horizon SetThreadActivity and GetThreadContext3 rules
f5c5a8230 host/web: end an offline HTML page that calls window.close() (PR #3262)
fb0a0d3b5 gl/sync: treat a GLsync as a name, not a pointer to read (PR #3282)
557f19547 host/threads: initialize yield and spin settings in svc_thread_main_init (PR #2031)
48bc85368 nvn/shaders: keep missing shader keys for the next partial build (PR #3288)
9f0aa5475 nvn: resolve registered textures at pool slot zero (PR #3256)
b63368763 gfx/nvn: copy-on-write pool updates and cross-submission residency checks
2cc4cda2b packing/nup: scope provisional romfs_marker to the packed program
ffb06d603 nvn/textures: stage native-texture movie frames linearly for GPU blit
dcba0ba10 game: Captain Tsubasa 2 World Fighters on Mac
7972b110e packing/extract: preserve literal RomFS archive paths
af9b70ea8 host/uemalloc: preserve Unreal allocator RTTI
7e7e55fde nvn/rt: retire stalled acquire threads to standard policy (PR #3285)
be38b7dad nvn/upscaler: retire evicted MetalFX scalers at their fence and evict LRU
4561f442c host/nvn: borrow shader library file mappings on macOS
e41e8a967 game: port Mortal Kombat 11
ed1cf496c packing/shaders: keep partial builds in the shared cache directory
be172acd9 nvn/sparse: track buffer-backed textures across run replacements
73150dd93 chain/atomic: keep float atomic adds out of the constant program
01439b0fe gfx/nvn: recover interrupted archive captures during offline packaging
549324dab host/input: read 8BitDo Ultimate 2 Wireless Bluetooth motion (#2997)
f708540f7 packing/mac-app: keep existing app icon on in-place rebuild (PR #3148)
2fcf7e8cc opengl/shaders: strip legacy precision statements after preprocessing (PR #3269)
1cd57e6a1 gfx/nvn: add opt-in DM_NVN_ANISO surface-sampler anisotropy floor
2c0682e77 gfx/present: support DM_PICTURE_FIT=fill on Mac
900e11ca2 host/uemalloc: keep each thread's recently freed small blocks intact (PR #3265)
375129930 host/hid: route JoyDual vibration handles to FullKey and Handheld pads
8e0a772b3 host/mem: place thread stacks deterministically in the stack region
3f6b304dc docs/readme: link the prewarm lists discussion
1f64cee74 game: port Story of Seasons: Friends of Mineral Town
67e671465 host/audren: clear renderer event on Update and remove catch-up queue (PR #3272)
002724b8e game: default Assassin's Creed III Remastered to 60 fps
e148dca98 host/audio: choose surround from the Mac device's speaker layout (PR #3264)
3b882993a nvn/vertex: declare slot 30 stride 32 for absent attributes (PR #3258)
110868eec nvn/queue: a wait on an in-flight write carries the writer's fence (PR #3276)
49aee4538 game: add It Takes Two 1.0.3 profile (PR #3101)
fd4d11342 docs: refresh translator line links in the patch index
c2badd9fc game: Assassin's Creed III Remastered reaches its Mac opening
5e907fb80 packing/forge: read Scimitar v27 shader archives
12e0a1770 nvn/device: read older NVN minor versions from the SDK
f856c78d5 chain/tools: include vendored Ryujinx sources in xlate_source_sha
ca4ffed40 packing: read Unity shaders in CRI CPK archives
2f0210dba chain/spirv: keep nested Else/If blocks for SPIR-V (PR #3253)
3e3e18fd3 games/010013C00E930000: offer 120 fps for Hollow Knight: Silksong (PR #2479)
7f015ff87 nvn/residency: release committed queue objects under g_res_commit_mu
208b699c9 ci/lint: fix NVN table growth and test diagnostics
44c5500c2 host/tests: supply the SDK probe in memory fixtures
c7e74a1f5 nvn/replay: cache view type and pixel format on treg_t, add bench.py submit metrics
4015ce2c0 gfx/nvn: keep resolution families compressed with valid-geometry tracking
39123f799 games/0100633007D48000: offer 120 fps for Hollow Knight (PR #2478)
c56ec4d7e host/memstat: add DM_MEMSTAT_WALK=<N> to throttle region walks
0293739df game: Guacamelee! 2 1.0.4 reaches its opening on Mac
2398cf78a gfx/tests: update pso_get callers and dual-source main0_u assertion
973f2d73b nvn/mtl: add opt-in bounded depth-write snapshot copies (DM_NVN_FB_DEPTH_RECT)
685d2aecf gfx/nvn: Metal 4 mesh pipeline bases, mesh_pairs.tsv prebuild, and prefetch
61e97458d nvn/latch: gate on GPU deadline and exit on late GPU or skipped ticks
df20cc252 packing/shader_split: parse DrinkBox SHADERS containers (PR #2810)
4f4d23a81 gfx/nvn: read texture serials lock-free in passdump bind logging (PR #3245)
f3cbbd726 game: Shredder's Revenge 1.0.9 runs offline
fe138ad5c game: Oceanhorn 2 defaults to 60 fps
3bcf82136 gfx/tools: read MGFX v10 effects and raw-DEFLATE .zxnb assets (PR #2546)
d58f8a795 packing/uepak: read shared v8 shaders and port Oceanhorn 2
d18b4bc57 ios/tests: define DM_GAME_MEM_ALIAS in DuoHarness fixture
90edd532b ios/menu: accept localized labels for the in-game menu (PR #3057)
6724d64d4 host/audio_input: select and unmute matched DualSense USB mic
e22fe5751 game: record Baba Is You IPA and Mac verification
d2939c1eb packing/shaders: report post-compile phases through DMSH_PROGRESS (PR #2684)
410f0c9e2 gfx/tools: drop clock stamps from c1_full and cb_extent headers (PR #3172)
811091e72 packing/ue3: read wide chunks, small-window zlib, and control-first records (PR #2808)
62f65f70a host/audio: default Mac microphone gain to 1x and guard AUHAL render buffers
3f37dd3dc host/album: save nn::album::SaveScreenshot buffers as local PNGs
a694f1799 host/memory: default Switch 2 to 128 GB Mac alias and pool limit (PR #3188)
1ac47a87b host/loader: validate linked swforce table at build time (PR #2702)
de5b17e8a game: port Oceanhorn 1.0.1
63bfc8634 game: Mario + Rabbids Kingdom Battle defaults to 60 fps
ba82ccb91 nvn, packing/shader_split: validate WriteTexels bounds and parse VFS2 archives (PR #2906)
bf8d4aded host/friends: open the notification queue offline (PR #3224)
bb576f18a game: Mario + Rabbids Sparks of Hope defaults to 60 fps
00f98d5db nvn/images: avoid relocking the registry for buffer writes
90fc507da ios/packing: use the selected Python via DM_PYTHON (PR #3219)
c58270fff tools/tests: type exec namespace in test_nso_match.py
b9a3364d5 host/nvn: guard edge-snapshot OOM and add crash/VA diagnostics
5205e2bb6 chain/build: narrow fu before concatenation in finish()
40d4091ea mac/launcher: open Advanced settings with a button, not an empty DisclosureGroup (PR #3228)
65b1523b7 rewriter/spin, host/fpslock: clear decode cache per head; discover Frostbite frame regulator (PR #3234)
7d38c8e0a host/loader: restore iOS-only alias cuts on Mac (PR #3218)
cdd91f0af tools/regress: ignore Metal InstalledDir mount path in toolchain fingerprints (PR #3232)
ef8b25d2c nvn/vertex: supply default W=1.0 for absent attributes (PR #3237)
82cad791c host/fs: release cache storage mount names at Unmount (PR #3217)
0b09b66d7 nvn/replay: tighten fb_view serial check, pso_get_ return type and docs
019a1f69c game: Donkey Kong Bananza waits for translation on Layer 1400
5ccb82adf nvn/replay: drop per-draw retain/release in the draw helpers
a7821cfe0 nvn/geometry: set the mesh argument table only for a lone mesh draw
3a7e53d3c nvn/replay: cache same-pass feedback views
e49e48145 nvn/replay: walk only a shader's texture and buffer bindings per draw
c1bd080ae nvn/replay: bind only the vertex streams the shader reads
a359f9e65 nvn/replay: look up pool addresses by 64 KB region first
c22289c05 packing/shader_split: unify Ubisoft Anvil and Scimitar forge readers (PR #3238)
15a672528 host/settings: preserve the legacy 15-language list (PR #3235)
385079757 gfx/tests: update t_missing_src1 and test_dmsh_logic for recent blend and build changes
c17a54984 gfx/nvn: defer acquire pacing and present-ticket wait to nvnSyncWait
c25a8670a chain/dual-source: move dual-source blending into main0_u and drop dual_want.tsv (PR #2736)
bd28b4c41 tools/docs_patches: scan game.header_one profile switches
b78d7e8e5 host/input: read unclaimed USB Xbox One (GIP) controllers on macOS (PR #2666)
ee63b843d packing/profiles: fix registered-update shader coverage and status; register Mario Kart World 1.8.0
e575e8122 tools: document DM_NVN_SPARSE_COPY and fix pyright checks
9ad1670b0 game/010063100B2C2000: add Cytus α profile in handheld Normal mode (PR #2811)
cac1293b4 host: load exlaunch mod code plugins (PR #3178)
4add5fbb4 gfx/nvn: adopt newly prebuilt p*.mtl4a archives before frame 0
3e8f1ce57 host/haptics: drive 8BitDo Ultimate 2 Wireless through HID report 0x05 (PR #2763)
be3b8bf86 host/mac: automatic passive HID stick fallback for Switch Pro Controllers
2fc4e70ab chain/nvn: pool runtime-selected NVN2 storage images
7153c4fe9 game/0400A3A01EE4C000: add 14 later-session Pokopia shaders to shader_seen.tsv (PR #1892)
48781edc1 nvn/chain: sparse misaligned shadows, bounded c[0] storage buffers, and Anvil shader split (PR #3126)
4066c4021 game/0400A3A01EE4C000: add 5 Pokopia Pokedex and world shaders to shader_seen.tsv (PR #3171)
85b222bb8 games/010099801C4FA000: add Peace Walker Master Collection profiles and render-thread sync fix
e8460ebc4 tools/cheat_anchor: bound .bss by the module's end, not the loaded image
7130d4db4 host/oe: pick default language from control.nacp when DM_LANG is unset
d9a70339a chain/split: read the shaders of Monolith's DMPA model packages and NDSR packs (PR #3135)
5fc927d5e nvn/fstep: 40 fps in ticks of 1/120 s (Ocarina of Time)
24346dac3 games/01008CB0156BC000: target 60 fps in Trails into Reverie
3a2a62f70 gfx/nvn: clear relaxed draw-pass barrier state on NVN queue switch
3cf75061c gfx/dmsh: specialize the blend fix-up away when both blend words are 0 (PR #3176)
dc75d1fc8 host/hid: fix handle metadata and bring up Trails into Reverie
3d186f2b8 nvn/present: put a retried display link on probation
dbefe889c games/0400486024DEC000: update sead::PerspectiveProjection in place for Vert+ screen shape
610baa4dc gfx/shaders: build mesh libraries for every shader variation's geometry pair (PR #3191)
54c602f25 game: BRAVELY DEFAULT II defaults to 60 fps
033793f0b chain/vertex: share dm_vs_body_o with capture entry main0_gs (PR #3186)
1ed3e12a6 chain/atomics: translate RED.ADD.F16x2, the half-pair atomic add (PR #3200)
184847c51 host/gates: grow the dispatch index during module preload (PR #3121)
8d888054f host/nvn: freeze guest clock and park clock reads during prepare and archive open
12c98ed06 ci/tests: supply Xcode fixture capture-table paths
fbee62f11 ci/tests: account for Ocarina render-scale hooks
9c2ad5121 ci/opengl: size uniform readback buffers for matrices
8cc63cc9a packing/shaders: accept mutable NXSH input
65dfeb337 rewriter/layout: preserve read-only jump table offsets
b2d41ac57 host/audren: leave explicit CPU/manual renderers to the game (issue #3212)
1a1d51247 game: port BRAVELY DEFAULT II 1.0.0
388befdf6 ios/rotation: add Rotation setting (DM_ROTATION) to launcher and in-game menu
f75a85aac opengl/shaders: promote desktop GLSL 1.10-1.30, honor layout(binding) and swizzle, and recover GL capture
3f852b8cb ci/coverage: install SPIRV-Tools for Vulkan tests
36c092856 host/haptics: drive Switch Pro Controllers through their HD rumble report (PR #2607)
7ff0aef4e gfx/nvn: publish coherent presentation-time and display-link history snapshots (PR #2194)
acbb26c37 chain/meshstage: spill task payloads past Metal's 16 KB through a device buffer (PR #2264)
58272b4a1 ci/lint: fix FFT replay and matcher test typing
d08d7da62 gfx/nvn: trim on memory pressure and evict idle spares and uploaded textures
c36551c39 host/front_mac: guard fullscreen mode switches against re-entry and bounces, and settle before display link
ef393b7ea games/pragmata: reserve a 40 GiB iOS alias region and note the entitlement on failure
6ef18a1fd nvn/fstep: ignore pauses and window switches for hold steps and payback (PR #3174)
3dd1f7a65 gfx/nvn: keep CPU_NO_ACCESS texture pools out of gmem_map and chunk from 256 MB
e3f2d21fd chain/shader_lib: clean up partial outputs and stop cleanly on a full drive (PR #2610)
b3d287fec games/0400486024DEC000: support launcher Render scale (DM_RENDER_SCALE)
38a787a07 host/save-sync: ask before sending over a missing cloud save (PR #3197)
e531be818 tools/regress: run each revision's pso_offline.py in its own process (PR #3190)
3c4e06aa2 game: port Ultra Street Fighter II 1.1.1
9143b6ff6 nvn: keep shader-code pools out of gmem_map, pre-wire guest files, and pace late 30 fps frames (PR #1971)
5e098c8c2 rewriter/fft: match job-pool wake-up stub across updates
a95c91f4e game/digimon: select 60 fps in Time Stranger startup
977f5cab3 host/friends: hook blocked-user availability, no-Uid forms, and cut-object methods
b3e0d8c52 packing/uepak: use raw size for single-block Unreal pak entries
a3d58526b gfx/nvn: verify kernel writability before claiming PG_NONE faults
c12000da2 games/ocarina: scale dynamic-resolution threshold to target fps (PR #1954)
930e91958 packing/shader_split: read Falcom .pkg/.pka archives and Phyre RYHP GLSLC shaders
b768913fd host/streamplay: serve the supported HID feature query (PR #3162)
c5d9c7ebb ci/lint: restore the C and Objective-C lint ratchet
fa59a0a79 gfx/nvn: resolve mismatched-size MSAA Downsample and add Time Stranger profile
131bd0132 packing/shader_split: read wide MVGL archives and NXVS/NXFS/NXCS containers
22222648b packing/unreal: decode Zstandard pak blocks directly
602ad87df game: FINAL FANTASY VIII Remastered runs on Mac (PR #3139)
17454fc31 rewriter/layout: give module data a 16 KB page of its own (PR #3138)
0cf3a7029 nvn/geometry: order deferred updates before mesh-stage buffer use (PR #3120)
da242230e nvn/textures: partition packaged-texture and CPU-written tables by pool
194da5fb0 nvn/submit: track segment commits with shared event and encode-thread gating
a67583a4f nvn/gw: make running-write tables set-associative and grow sbw
b4588a539 nvn/vconv: index cached index ranges by page for GPU write invalidation
ae7c10239 host/mac: revert fullscreen hard-hide of the menu bar (PR #2850)
a41f02706 host/codec: queue registered video decoder buffers until filled
d294f3a58 rewriter: fix Pikmin 4 cutscene fade timing
cb1267584 docs/pragmata: record the iPhone startup and memory results
15f8f6fb5 docs/ocarina: document the Xcode install fallback
983a9ab2b docs/frame-rate: record fixed-rate fullscreen stutter
74c9fd7cf docs/playing: explain Xbox button remapping on Mac
73f23d411 docs: clarify game build and reporting instructions
584b10a9c docs/games: list frame-rate targets and modes
0c39549c1 docs/nba-2k26: record the player lighting prototype
90dab9b82 docs/rendering: record an iPhone residency commit freeze
6e12b9f84 docs/ocarina: record Saria cutscene GPU hang tests
32ff5eef7 docs/ocarina: document save fields and live game data
22d84b123 docs: record Ocarina of Time peak-memory diagnosis
f41613f78 packing/shaders: keep registered sources across RomFS files
c8d312c00 docs/ocarina: record base M4 and M1 Max benchmarks
692c8047a docs/games: record Mario Kart World and base M4 Ocarina results
5b3150370 docs: list nxnative Easy and record an iPhone archive rejection
6dc276325 chain/mesh: pass subgroup inputs by value (PR #3169)
4cc27d101 ci/tests: update SDK patch and NVN opcode checks
a706ddef7 docs/ocarina: record debugging and save findings
d0556e77a docs/guides: correct CI Xcode and Pro Controller gyro guidance
930fbff2b nvn/mem: keep sparse memory reports in long sessions
74c9b1fd3 opengl/framebuffer: honor sRGB conversion on the window
6c50d74e5 host/svc: release unmapped stack pages (PR #2720)
54569e82b nvn/present: honor an explicit display link at 30 fps (PR #2730)
de3485804 nvn/pso: drain autoreleases after each background build (PR #2714)
f76fe0c16 game/factorio: port Factorio 2.0.76
a6c4f687c game: default Hitman Absolution to 60 fps
25ef427e4 host/gl: implement glGetShaderSource, exact NACP display version, and Fate/hollow ataraxia profile
d69a37c55 opengl/shaders: expose only active default uniforms
806fabe19 host/svc: make native SDK module enumeration work (PR #3023)
656f88440 host/offline: register friend-ID and network Result hooks (PR #3119)
75a588f50 opengl/framebuffer: honor sRGB conversion state (PR #3117)
3e1ada5b9 nvn/texture: check dimensions before making linear views (PR #2908)
1364b89a4 host/prepo: report idle transmission offline (PR #2908)
a63ca6511 packing/shader_split: read NXSD shader containers (PR #2706)
47578ded0 game: Ocarina of Time renders taller screens natively (PR #3037)
6b5c177d8 docs: update the NxNative Launcher links (PR #2994)
ded77fda0 docs: sort the depth bounds environment switch
5b7dad03b gfx/nvn: depth bounds test on Apple10+ GPUs, for NVN and Vulkan
cddba4e96 game: default South Park to 60 fps
79555b676 nvn/vertex: bind the mapped bytes of indexed draws
e74c3fa7a game: South Park: The Fractured But Whole runs on Mac (PR #843)
c96c45e9b nvn/vertex: bind the mapped bytes a draw reads
294572dea docs: list two packing environment switches
9a3eb02e9 host/audio: make callback bounds and test timing explicit
fdfbaf9db packing/romfs: keep resource staging compatible with Python 3.9
953c5a90e chain/build: make shader output modes explicit
67736c995 game: South Park: The Stick of Truth runs at 60 fps
1487bca8e game: Star Fox prewarms the tutorial ring course
fc09c9bca game: South Park: The Stick of Truth runs on Mac
072cb3fd1 packing/nup: accept explicit DLC image directories (PR #2905)
f7ae8a3a4 game: Ocarina of Time increases the alias region to 8 GiB
16608f835 docs: record Kakarot's iPhone playtest
883601182 game: EA SPORTS FC 27 PRMT shaders build without warnings
8b966e2a6 game: Persona 5 Royal uses near-zero archive depth (PR #2880)
098f76ab2 game: Star Fox builds its archive for near-zero depth (PR #2882)
246b4b08d game: Donkey Kong Bananza document M4 iPad signing
ae5d8f51e packing/shaders: recover shaders compiled during play (PR #2869)
ff18e88a4 nvn/texture: retain CPU upload data when it is recorded
33b0cf51e chain/maxwell: implement PRMT byte permutations (PR #3072)
ad0115fad packing/uepak: read untagged Unreal shader archives (PR #3022)
2e6f6fd0c chain/vertex: lower draw-uniform viewport masks (PR #3074)
4381b10ca host/hid: expose whole pads as single Joy-Cons (PR #3086)
d7191d83f game: DRAGON BALL Z: KAKAROT support for update 1.70
f9e00f448 mac: start the game activity once
e8ab5f352 host/input: use the Taiko Drum's HID button map (PR #3061)
da63a9ee2 rewriter/engine: repair Unity 2018 stream buffer wakeups
67ba927a6 nvn/ctl: retire bufsnap buffers after writing the file (PR #2865)
1f03e2fde nvn/owner: log texture sharing allocation failure (PR #2883)
b061578e3 nvn/mem: handle vertex cache edge allocation failure (PR #2883)
71a9a829d host/svc: start guest-file watcher after memory setup (PR #2870)
d1d126e3c host/movie: fence deferred video output across Flush (PR #3073)
6d0ee04ac nvn/sparse: honor descriptor lifetime in mapping scans (PR #3091)
9b03dee5d game: Nintendo Switch Sports Resort refreshes its shader map
db970cc09 game: Splatoon Raiders refreshes its BAHS shader map
c9b122713 packing/shaders: preserve verified registered duplicate sources
4c278799a vulkan: clarify descriptor generation cache checks
f539b2dcd nvn/pso: defer timed archive writes during play (PR #3060)
7d3d893b0 ios/cloud-saves: balance the selected folder security scope
6aaf73ba3 packing/shader_split: decode zstd frames in process (PR #3002)
588a5d72e packing/shader_split: share archive probes (PR #3002)
caccf926c chain: compile the Mac shaders in Metal's relaxed math mode
3ec5b785f chain/ampere: preserve runtime per-texel gather offsets (PR #2831)
e30aca5ef host/audio: recover from stalls after an output route change
dd19334e1 opengl: silence unsupported fixed-function disables (PR #2995)
a1a81f7e6 packing/nup: normalize shifted metadata and validate NACP size
d2fd78b40 gfx/tests: supply shader functions to the pending PSO fixture
18a96b32b mac: keep the menu bar off fullscreen games (PR #2850)
c4f12d24a nvn/residency: retire upload staging off Metal feedback (PR #2868)
6df16dbe8 nvn/suspend: bound the graphics wait on backgrounding (PR #2864)
8e06d235f nvn/sampler: model the reserved pool slot zero (#3049)
8997e1954 ci/checks: fix lint and test failures on main
742e959e5 packing/nup: prefer the selected build's display version
78bd42b9e host/vi: share Switch 2 display resolution tiers
9df3c09fc nvn/compute: keep NDVE running after compiler death (#2920)
f3f733203 packing/nup: preserve selected package display versions
2e86b714a host/audio: stage short AudioOut tails for large callbacks (PR #2989)
040c3ae44 packing/nup: inherit missing update icons from the base game
8c94bd1e5 host/nvn: release shader library file mappings after loading
75863bdd0 host/time: avoid false clock changes across restarts (PR #3065)
5588e99da nvn/queue: replay completed submission nodes while copying
992245621 textures: reuse the row copier for sparse tile uploads (PR #3052)
d08243122 nvn/pipeline: reject missing required render functions
fdbb359db host/hid: keep stick diagonals within the Switch radius (PR #3053)
72e81a328 packing/tables: avoid redundant shader scans (PR #3001)
32fe34ef2 chain/mesh: keep subgroup helpers out of line (PR #3069)
6fc64d8a0 games/witcher3: add opt-in histogram ordering repair
e59c910ad nvn/bind: keep vertex stage when binding non-vertex graphics programs with 0x1f (PR #3055)
2edad1828 host/audren: give the audio producer a real-time deadline
ff2d3efea game: add FIFA 23 Legacy Edition profile (PR #1696)
a3e25ed40 nvn/dispatch: skip empty direct grids (PR #1696)
bbacc45c4 nvn/residency: retain placed texture parents (PR #1696)
81e22cca1 nvn/views: compose nested view offsets (PR #1696)
c9aceb291 nvn/copy: store compressed IMAGE copies in guest storage
4508f894e host/oe: handle crash-report switches (PR #1696)
cb6eb28b9 packing/easf: read EA shader archives (PR #1696)
acd6bd022 host/loader: run module initializers dependencies first
fa549e08c nvn/present: complete startup display-link rescue (PR #3004)
74abcae5a games/vanillaware: refresh checked shader representatives
981161a35 game: Pokémon Legends: Arceus refreshes its shader map
34fa4691a host/movie: re-arm deferred video output events
c9ef5e74e game: Sonic Frontiers Definitive Edition refreshes its shader map
c43a1f7aa game: FINAL FANTASY XII refreshes its shader map (PR #3016)
3b7580bcc game: Pikmin 4 refreshes its shader map (PR #2992)
82367f3f7 game: Persona 5 Strikers keeps patch labels private (PR #3054)
c075ab26d game: Ocarina of Time refreshes its BAHS shader map (PR #3010)
7ebb76eda game: run Skywalker Saga at 60 fps by default
733ecb836 vulkan/clears: honor partial attachment rectangles
d43d43558 game: Skywalker Saga 1.10.0 plays on the Mac
ce41059a4 nvn/blend: write source-only float blends directly
d43a37905 nvn/image: bind integer buffer storage through float views
5cd38d39a packing/ttdat: decode DFLT add-on shader members
8a06d2550 game: correct Minecraft graphics mode reachability
57174ec57 game: Minecraft records the ForwardPBR capability gate
7b9c59b9e vulkan/shaders: load complete resource tables
f3950c500 packing/sharc: read GIANTS shader archives (PR #1962)
220bbc0e4 game: Twelve Minutes fits its uncapped allocator (PR #2947)
aae41c11c opengl: compile missing shaders during capture
b526a50b8 vulkan/shaders: repair RenderDragon bone inputs before translation
ee998ae6d game/sam-max: seed validated opening pipelines
04e3a49b8 opengl: support legacy GLSL and FNA rendering (PR #1864)
5c198742a rewriter: preserve 32-bit bounds across guard refinement (PR #1864)
c714bb925 engine/telltale: read archives and add provisional Sam & Max profile
66f51684d vulkan: lower passthrough geometry viewport selection
905de42a7 vulkan: support Minecraft 1.26.62 RenderDragon on Mac
81f8e8ce9 rewriter: distribute branch hops between reachable patch areas
14f54e4c1 vulkan: implement ordered replay and compute for Re:ZERO
130ef2936 game: L.A. Noire 1.2 runs on the Mac
b95a6b247 nvn/present: wait for the frame producer before screenshots (PR #2805)
800759119 vulkan/tools: detect loader-only games and translate DXC shaders
2149d856d host/irs: match disconnected processor control replies
46c67335e opengl: draw with the legacy fixed pipeline (PR #2805)
92a61243e game: Bloodstained: Ritual of the Night defaults to 60 fps
0ec204f51 game: add the TSUKIHIME 1.0.2 profile
79868f863 host/irs: accept valid processor starts with a disconnected camera
950212b9f nvn/texture: track CPU writes to sparse-layout textures
087faba98 host/irs: validate the clustering camera handle and gain
a018d6a7a game/persona5strikers: select native 60 Hz timing
6c24c65ca docs/shaders: record the Bloodstained full split
19c5379da packing/shader_split: read RAGE WAD shader arrays (PR #2861)
2cc128ac1 host/irs: serve disconnected IR cameras to direct clients
6c554b563 game: add the Persona 5 Strikers 1.0.0 profile
9f4c3c574 game: add Bloodstained: Curse of the Moon 2 1.3.2
cd0cf744d game: add Bloodstained: Curse of the Moon 1.1.1
637f1dfec packing/uepak: read short v8 paks and v1 shader archives
34ace8cc6 game: default Persona 5 Tactica to 60 fps
8fa1b0c10 game: add the Persona 5 Tactica 1.1.0 profile
e689cb71c game: add the SNES Classics 6.0.0 profile (PR #2165)
09af1a6bb ci: make the mock audio route channel count atomic
58e709bc8 ci: reuse the compiled launcher in Mac app tests
57ecdf858 ci: account for launch QoS clamps in the task-role test
760c7fe80 packing/shaders: validate PACx 403 root table bounds
c70c242da ci: repair host and tool test failures on main
56371f8b1 game: Resident Evil plays on the Mac (PR #2894)
c931e5843 packing/shader_split: read MT Framework ARC v9 / headed SPK (PR #2894)
9f834e41e packing/shader_split: extract TT Games DAT and executable shaders (PR #2785)
f35ebba74 game: add Wonder Switch 2 Edition Program 1 (PR #2957)
d5e6a5299 game: run Borderlands at 60 fps by default
8d44bd6ac rewriter/catherine: enable the game's 60 fps mode
02614c264 chain: read padded UE3 packages and paired vertex constants
a6aaf66d9 opengl: implement active attribute queries after linking (PR #2322)
f07b1dba2 packing/gl: discover managed loaders and standalone shaders (PR #2322)
a67c884ff docs/mkw: record v0 duplicate shader control checks
c311523c6 chain/rewrite: skip impossible guard scan positions (PR #2970)
a4c829793 game: add The Witcher 3 and its REDengine shader cache readers
e0c300433 packing/shader_split: read UbiArt IPK v5 archives (PR #2976)
54e57a7c8 packing/shaders: refresh Mario Kart World v0 map
b989137a5 chain/vertex: compile shader variants together (PR #2951)
31fdefeb4 nvn/upload: bound zero-copy sources per batch on opt-in
1d1c5b4af nvn/clears: fit zero fills in the shared buffer
943a61115 nvn/heaps: cap render-target recycle slack at 4 MiB
93c76c1cb nvn/upload: trim completed idle staging on opt-in (PR #1491)
538da5d91 host/threads: keep replay clock out of relative waits (PR #2027)
4815cbbf8 ios/staging: clone changed resource images on rebuild (PR #2949)
18617ba3d packing/shaders: refresh the Smash Ultimate 13.0.5 map
4b92e2322 host/hid: read Npad style under the bind lock (PR #2878)
3d8fc824c ios: apply the saved Metal HUD choice before UIKit (PR #1966)
398fc0469 packing/survey: skip AppleDouble NRO sidecars (PR #1667)
ac3fc4d7f packing/mac: preserve shader image names (PR #1790)
51d804cd4 opengl/tests: compare RGBA32F upload values directly
e22744dbd tools/fonts: accept TrueType collections as sources (PR #2845)
74d175353 nvn/geometry: check live mesh argument addresses (PR #2938)
ce152fd28 docs/mkw: record driver and vehicle pipeline prewarm
79ac8c897 host/settings: support Polish and Thai (PR #1508)
7dacea9c9 opengl/textures: unpack 32-bit packed pixels by word (PR #1224)
99074948e docs/mkw: trace the Grand Prix race-entry hitch
985ea6cf6 ios/input: route lone Joy-Cons through GameController live input
0b5fd6020 rewriter: avoid guest stack spills for x18 conditional selects
7493ce8c8 packing/shaders: refresh Fortune's Weave and Z-A maps (PR #2948)
831b22bbb docs/mkw: record cold pipeline rerun on main
c84297cf3 host/movie: report NV12 keys for the loaded movie SDK (PR #2955)
501df0e23 opengl/textures: expand RED and RG uploads (PR #2955)
5df3dbe88 packing/shaders: reject stray BAHS descriptors (PR #2943)
e7dc2d9af host/account: return cancellation for offline network accounts
8da8081e8 game: Orbitals packs with the checked first-copy shader map
79f28b067 host/audren: pace burst refills and preserve PCM order (PR #2983)
48f6bd3b2 nvn/tests: stop swizzle image case when texture setup fails
b83913bc0 host/codec: forward C Opus calls on C++ decoder objects (PR #2974)
8da15b21a lint/c: clear geometry and haptics ratchet failures
cf4ff071f docs/mkw: record cold pipeline benchmark
736a2ecbb chain/gmem: shorten raw load pool checks (PR #1833)
c48a98d58 host/input: select the Steam Link Xbox 360 HID layout (PR #2958)
5012821ef nvn/pso: keep texture resolution out of pipeline lookahead
313f226ca nvn/tests: use the wait counter in geometry replay
42d02fa88 packing/shaders: refresh Wonder and Mario Tennis Fever maps
5d1010307 nvn/mdx: invalidate indirect masks after primitive barriers (PR #2945)
66cd8d8c8 host/input: restore left in the raw HID hat table (PR #2933)
a36636593 chain/ampere: translate VABSDIFF (PR #2053)
31b537f1c packing/uepak: read version 9 frozen pak indices (PR #2476)
2dacca8d0 chain/ampere: translate IDP dot products (PR #2052)
3984f5aa3 nvn/present: clamp early acquire lateness to zero (PR #1041)
c25d4011a host/audio: capture opt-in Mac microphone streams (PR #1822)
c379a903f chain/f2fp: honor packing modifiers (PR #2046)
64a1b8f6d nvn/present: hold queued frames by display link ticks (PR #1045)
6a4e3215b chain/i2f: round 64-bit inputs once (PR #2045)
c22f30a3f chain/rounding: honor directed f32 arithmetic (PR #2051)
3443d482e nvn/mtl: attach only existing residency sets
50bdfe879 chain/minmax: preserve NVIDIA signed-zero ordering
cd8c97e46 nvn/render: track color stores with the draw write mask (PR #2771)
4f4bfb6a7 nvn/mtl: serialize shared Metal initialization
4df294051 nvn/textures: borrow replay lookup results (PR #1473)
be4c103c0 chain/ampere: round packed HFMA2 once to half
50bb4ba19 mac: set the default task role for windowless games (PR #2876)
efd1bddd8 nvn/textures: cache Metal texture conformance per thread (PR #1467)
461a5f9f9 chain/rewrite: skip source scans that cannot match
a3e5ec1e3 nvn/texture: use the owning device's GOB order (PR #1257)
083c5e4f3 chain: promote read-only fragment storage buffers (PR #2889)
391c68f9e chain/ampere: translate HFMA2.MMA and preserve RELU NaNs (PR #2049)
a739027a6 nvn: continue render passes across independent depth and stencil use
631ceb39c host/threads: notify same-core handoffs when peers block
6212f018f chain/spirv: compare proven uniform bounds by row
eaf327a7d nvn/compute: honor guest barriers for unknown ranges
30d892158 nvn/mtl: merge face-split draws with independent accesses
2a67900bf nvn/queue: grow command buffers geometrically
5ca161f26 nvn/pso: normalize NVN2 mesh stages during prewarm
2ddea5107 nvn/queue: read replay timing through the pthread port
5916c3b5e nvn/mtl: scan compact binds when merging render slices
e4b0d9b75 packing/extract: reject truncated PFS0 payloads (PR #2122)
f15d65850 nvn: discover raw pointer pools at binding time
376adca5f packing: tolerate optional base lookup failures (PR #2701)
7124b0ad2 host/movie: recover invalid VideoToolbox sessions (PR #2877)
e27effd57 packing/ipa: resolve entitlement paths from the caller (PR #2698)
0bd40f9fe chain/ampere: flush half subnormals for FTZ (PR #2048)
bd0727334 chain/spirv-cross: preserve ordered not-equal in MSL (PR #2042)
446611632 mac/input: threshold controller triggers (PR #2504)
fb18e83ac chain: mask register SHFL lanes (PR #2044)
e953b5b82 host/haptics: preserve Joy-Con actuator routing (PR #2472)
0afeb5b81 vulkan/clear: interpret values by attachment format (PR #2450)
6dbccfc97 nvn: treat an empty DM_NVN_TSV as off (PR #2733)
3f54c6100 host/sf: serve mnpp:app offline (PR #2164)
8f51289db nvn: retain viewport recording origin (PR #1763)
fa2ed14d7 nvn: publish buffer flushes and preserve API contracts (PR #1285)
1af88aad6 host/audio: preserve surround across output route changes
607a53299 packing/heap-check: preserve the pool while capping StandardAllocator
a2c731e32 nvn/dirty: preserve first-match range lookups (PR #1227)
c4c1ffdab gfx/shaders: keep raw searches inline in final mesh stages
cc7a9df51 host/friends: hook play history key without a Uid (PR #2162)
2925d7afe games/dream-buffet: order dependent module initialization
bf93977b8 nvn: accept small guest command-memory grants (PR #826)
fbf08e7bc rewriter: accept NOP padding after pointer tail calls
760ef3935 game/ocarina: record GPU hang regression isolation
db07cbde2 game: Tropical Freeze refreshes stale SNVN shader tables
82c354b0d gfx/shaders: verify representatives and refresh two profiles
23427a7be nvn: order texture uploads after buffer copies (PR #2919)
3fe574dfe nvn/arena: share submission tails and retire idle blocks (PR #2862)
015fed3a1 nvn/pipelines: persist demand before background compilation
1db4bcb28 nvn/dlss: preserve alpha through MetalFX (PR #2898)
9bd8bb386 nvn/archive: discard periods after compiler death (PR #2901)
b04c42b0d host/fs: propagate child failures before parent cleanup
42c91e1c8 host/tests: drive HID timers with synthetic deadlines
2a3c453af ci/opengl: separate hardware rendering from CPU checks
87d3a47aa chain/control-flow: preserve constant jump-entry conditions
97a19f21f nvn: express the fill pattern buffer size in KiB
a710f08d1 tools/abi: include the ray-tracing reflection writer
3f7fd4663 nvn/tests: pass pool ownership metadata in feedback fixtures
20b59b6e5 nvn: bind logic state for typed-output shaders (issue #928)
e99583c98 gfx/shaders: refresh duplicate maps and bound NVN2 stage reads
60896b357 host/friends: accept offline presence (PR #2903)
bb574c70f chain/compute: contain runaway loops and report capped kernels
233e68b86 game: Cozy Land profile with matching pipeline depth (PR #2167)
b3fe77702 nvn: preserve live BUFFER source ordering (issue #2247)
a2b819fd7 game: track Minecraft Dungeons II account validation (PR #2846)
9e6acda68 host/account: persist users and offer explicit selection (PR #2846)
488087529 host/movie: order AVC output by codec buffer occupancy (PR #2166)
1467219c0 host/motion: qualify controller gyro reports (PR #1877)
e3230cc1b host/hid: keep vibration capabilities valid before routing (PR #2859)
1073e98b2 nvn/args: an arena allocation returns its own addresses
f3e53afe4 game: Donkey Kong Bananza record submission-copy measurement limits
b2e52b37e host/input: verify GameController delivery for virtual pads
0c1346416 packing/ios: allow profiles without prewarm seeds (PR #1706)
f67a9e88d nvn: guard private buffer CPU-access fallbacks (PR #2230)
47c210f1f tools/bug_report: preserve redaction across log cuts (PR #2325)
d6585a2de nvn/pool: a patched pool table takes a finished spare of its own and the logged entries, not a whole copy (PR #2663)
19d159c0b chain/rewrite: preserve float-add loop retry flags
854a59671 nvn/tests: fix fixtures rejected by C lint
422ec2409 packing/pso: bundle prewarm pipelines in IPAs (PR #2674)
d6bb5894c nvn/timestamps: NVN2 counter reports record nanoseconds
4cda80ea6 docs/rendering: the cached-view entry's check names DM_NVN_RT_RECLAIM as never on main
1015aedf8 nvn/latch: keep the drain's early-present rule inside the latch's wait (PR #2757 review)
b7e4b9821 docs/env_switches: rows for DM_GL_RENDERPROGS and DM_NVN_UNBIND_DEFER
1b3ff73e0 docs: measure corrected prediction against current main (PR #2677)
d664d3172 nvn/textures: inspect each overlapping alias once (PR #2677)
c3efaa900 host/gs: answer the application GPU scheduling time query
8d62601f3 nvn/raytracing: run Welcome Tour's native ray modules on Metal
24e007bed nvn/pso: admit archives within the task's address space
edc7eff9c nvn/pipelines: wait for archive lookup completion (PR #2770)
9d3a58364 nvn/pipelines: look up predicted bases in background (PR #2677)
44d67fbeb nvn/args: preserve GPU addresses across arena rollover (PR #2847)
60284e790 gfx/nvn: the display-link callback latches the present of the acquire it woke (#2648, PR #2757)
be46dc4ce host/registration: declare contiguous linker tables (PR #2856)
9d316360c ci/tests: document the CPU graphics target list (PR #2856)
7f62966a5 host/tests: pass complete SVC register frames (PR #2856)
913fe496d gfx/tests: run t_refl's real-shader cases from inline fixtures
87422462a nvn: decouple handle checks from unbind deferral
6c079578f docs/rendering: document the EGL single-context limit
9537d92fb opengl: bind shader resources through argument buffers
d6b5fc1b0 nvn: continue passes across redundant target unbinds (#2806)
5d54b885e opengl: preserve validation, context ownership and clear semantics
2d601a4db packing: reuse unchanged build inputs safely (PR #2820)
02789106a tools/tests: the solver bounds 1- and 2-entry tables masked before a bit test (#2562)
aca80c315 host/input: read DualShock 4 Bluetooth motion (PR #2087)
b396df3a9 host/input: handle Nintendo HID protocol and fallback (PR #989)
ba9ce2125 gl/shaders: a GLSL ES 1.00 name that later GLSL takes is renamed for the compile and given back in the table rows (#2818, PR #2819)
58ab54a5b gl/loader: extension names by the registry's aliases, EGL's current binding per thread, and the GL calls Fate/hollow ataraxia REMASTERED makes (#2818, PR #2819)
bf1e4edd4 nvn/blend: bind the blend words under the draw's map (PR #2463, #2329)
d92b54da8 nvn/tests: validate storage-pair readbacks and compare sample values
5cb0806bf host/time: run the SDK's UTC localtime and mktime, not host local time
25cb950ed host/nsd: answer the server environment type without the nsd service (PR #1199)
27ae77367 games/typed-outputs: the six profiles' hand-written integer output rows go; main0_u serves those shaders
80ad3e7a1 nvn/tests: check census capture I/O and close failed captures
9423f7dbb nvn/tests: check the lazy-clear readback allocation
4619a14dd nvn/owner: document the pool index's retained set for clang-tidy
17ab7888c opengl/uniforms: require a buffer before returning its Metal storage
c75f01266 chain/typed-outputs: every pixel shader gets main0_u, typed per target with the alpha test and logic operation in it (#2760, PR #2807)
d1b582608 games/metro-2033-redux: add Metro 2033 Redux's profile and note (PR #2743)
89e00cda3 nvn/alias: clears, CPU uploads and late-made sides reach a compressed-alias pair's other side
c8744e4fd ios: report the game screen's frame rate, so 120 fps can run on ProMotion (PR #2792)
2acc593b5 nvn/pend: index large queued writes by granule, with no limit on their count (PR #2801)
3d795fecb nvn/alias: a compressed texture and its uncompressed alias stay equal through every GPU write (PR #2802)
d941a6dce host/movie: the SDK's own graphics allocator setter runs, native textures need no byte capacity, Flush resets audio history (PR #2798)
c25315f5e nvn/textures: a 4-sample target and the single-sample image over its pool bytes share one heap, whichever is made first (PR #2789)
2da2c1456 chain/ldc: a lone LDC immediate is the address; beside a register it stays signed (PR #2800)
3ce43e2ae games/ocarina-of-time: held submissions do not raise memory at an area load on the iPhone 17
d8cfcf278 nvn/census: a census with no texture of its own says so, and t_rt_recycle runs the census
fa20b6a1a games/mmlc: add Mega Man Legacy Collection's profile and note, with the audio, GL and shader fixes it needs
8b830abb1 nvn/census: mem_census retains the textures it reads
13c35e90a nvn/owner: a memory pool's Finalize ends every texture made on its storage, so a texture object finalized after its pool no longer keeps the pool's memory
8950f2ea0 tools/rewriter: prove jump tables by dataflow over each function (#2562)
84e63860a host/account: GetUserId copies the Uid of any handle, as the SDK does
e6a358f5c gl/textures: GL_TEXTURE_LOD_BIAS is the sampler's lodBias
6dad34067 chain: MSL 3.2 for every shader, so a BAR.SYNC after a MEMBAR is kept
85897523d games/doom3: add DOOM 3's profile and note, with the GL calls and the run-time shader capture it needs
c3afe7866 nvn/clears: every pass takes the waiting lazy clears, not only a draw's (PR #2780)
0de2ac2e1 nvn/vis: draws count for occlusion queries only while a later report can see them (PR #2574)
a0cad7e06 tools/env_switches: enum constants are no switches either
52ca101d0 packing/nup: pack one program of a Switch 2 Edition NUP, with the others' RomFS beside it (PR #2692)
33c734f61 lint/c: the clang-tidy ratchet passes again: seven new findings fixed, the baseline shrunk to 188
cb9946869 gl/textures: upload compressed 2D arrays (PR #2704)
b4b1c8d73 packing/shader_split: read Phyre shaders from split KIT archives (PR #1939)
c8c58e6c5 chain/pull: pulling libraries read NVN2's attributes 16-31
e5e6b9cbe gfx/tests: t_vk_desc watches a plain object for the pipeline's depth-stencil release
4b50e4325 games/burnout: add Burnout Paradise Remastered's profile and note
9cc20e646 ci/tests: the CPU-only gfx tests no longer name t_rt_depth_ro
43e816d81 chain: build the raw global lookup's search once per shader (PR #2769)
25b9d2fe7 packing/shaders: read Bundle 2 version 2's three-block layout (PR #1883)
69e7b11b3 nvn/vertex: layouts the vertex fetch cannot read draw with their pulling pipeline (PR #1129)
7b586ac6c gfx/tests: t_dlss_scaler passes the bias mask argument, and checks the mask in the scaler's key
d20e9e7eb chain: Maxwell ATOM.CAS, and signed displacements of 40-bit global addresses
12778f803 docs/env: DM_OBSOLETE gets its row
83a74d7dd nvn/residency: every command buffer names the residency sets, none is attached to a queue (PR #2715)
063fd073c games/ocarina: movie update takes up to three pictures a frame
af2861904 games/ocarina: movie player takes two pictures a frame, its frame counts pictures (PR #2456)
6f7e196f3 chain: retain compute uniform origins for texture handles
75758b940 host/nvn: no two archive captures of one vertex-stage function at once; prebuild puts such pairs back (PR #2758)
74181da84 nvn/stand-in: textures in a sparse pool get stand-ins read through the page table (PR #2477)
89ea16e32 host/os: the guest object map deletes by backward shift, so a key put again keeps one entry (PR #2711)
23790f8dc nvn/dlss: pass the game's bias mask to MetalFX as its reactive mask (PR #1904)
7b67bfe0a game: Sid Meier's Civilization VI reaches the Mac map
bc36ee253 packing: read NVBC-wrapped CIVBSF shader records
4e1d7394c nvn: resolve descriptor handles against the execution pools
44b8ab17b chain: preserve both words of buffer texture handles
6229bbd11 packing: another edition's files keep a RomFS marker they hold (PR #1882)
94a094475 gfx/nvn: return stored sampler builder state from five getters (PR #2115)
c91dc47af nvn/fault: name every GPU address below 1 MB the host hands Metal (issue #1289)
f21855e3c packing: one obsolete/ folder for unused build and pipeline archive files
7c8dc0e6e packing: one compile cache file per shader chain version
eb2e27f8f host/audren: serve audren:u for SDK 1, whose renderer is only its client; Rayman Legends: Definitive Edition plays with sound (PR #1540)
40270c089 rewriter/jump: guarded runs proved over control flow; Tied Together's masked tables rewrite (PR #1937)
fb26adfc9 host/svc: count the host's memory beside the pool when choosing guest files
addbe8d62 host/memstat: start DM_MEMSTAT and DM_THRCPU after the iOS env files
730738e7c packing: key Mac prewarm pipelines on packed shader inputs
b6baa5d21 packing: port Civilization VII on the Mac with CIVBSF shaders
7b5d63104 rewriter/jump: one recognizer for guarded dispatch tails; ULTRA STREET FIGHTER II's main rewrites (PR #2108)
edc07d34b nvn/fstep: one stall is not a rate: the 30-frame average leaves out its longest frame
48ec04ddc vulkan/draw: triangle fans drawn as lists, indexed ones converted before each stretch of a pass (PR #2708)
2da518bc4 game: TUNIC record iOS build and Mac validation
5c3f90524 host/codec: hardware Opus class members bind to the software class's by guest alias (PR #2746)
5facb9cb5 host/sf: serve notif:a, the reminder alarms, with an empty answer (PR #1974)
5e62b189d game/warhammer-survivors: profile, and oe::SetPerformanceConfiguration(int) hooked (PR #2318)
6336a359a host/oe: EnableStartupLogoDisappearedMessage queues message 95 (PR #1973)
a68978a72 packing: a build that allows damaged files reuses its split and shaders (PR #2683)
0ace41d42 host/hid: touch samples on a 4 ms grid, with a history of 16 (PR #2766)
d7877c500 chain/meshstage: mesh stage memory of 6 KB and more in a leased device slice (PR #2308)
b827a3b97 gfx/tools: tex_census.py counts the TEX LOD clamps and residency predicates the translator drops (issue #2350)
409be9416 host/thread: guest thread wakes are signalled after G is released (PR #1466)
fb4da077a nvn/owner: the memory line gives the size and idle age of textures only the sharing table keeps
293b1d4db nvn/fstep: a scene that fits hold 1 is tried there up to 0.95 vsyncs
ad1ee5bfa nvn: remove the TBDR mode and other dead switches
aa9e0ff71 game/xcx: run at 60 fps with native engine timing
b32d0bf3b packing: support Xenoblade Chronicles X: Definitive Edition
ae3f16990 nvn/pso: ask Metal whether a run can capture before leaving Metal 4 (PR #2688)
1d8e5feb0 game/kirby-air-riders: depth_mode zero, so the Mac app's pipeline archive is built for main0_z (PR #2287)
f91979ba4 packing: free-space checks count what APFS frees on demand (PR #2257)
bac9f821f host/font: shared-font stand-ins sized for the games' font engines
04ba572dc chain/nvn: a vertex shader with z = w is drawn with a depth bias past the far value and depth clamping (PR #2199)
0def324d5 nvn: a feedback draw gets the levels its sampler's clamp reads (PR #1004)
03039baaa nvn/resolve: implement tiled downsample commands (PR #2703)
1b24f3d6f nvn: check resource setup and fix analyzer findings in fixtures
815a4980d host/tests: observe polling sleeps without waiting on a frozen clock
049f8e0e9 packing/shaders: reject malformed NARC layouts with their diagnosis
c365e59f6 host/font: track and release enlarged engine work buffers (PR #2707)
a44ca5e76 host/pad: original Joy-Cons are read wholly from their HID reports on the Mac
960d203ec nvn: the look-ahead admits every later draw's pipeline (PR #1344)
3fabafc80 host/nvn: an ID marked gone releases all its cached views (PR #923)
b2e2fdbf9 game: run Overcooked at 60 fps
a3b5230f2 host/pad: original Joy-Cons drive the Mac host as motion input (PR #2594)
b12d29771 game: Overcooked! All You Can Eat runs on Mac
34d862912 host/movie: nn::codec's VP8 and VP9 decoders are made as the movie path makes its own (PR #2198)
e251e168e host/audio: the AudioOutBuffer is the SDK's own 40-byte object, and its descriptor functions run in the sdk (PR #2739)
f8fce3fb1 game: Divinity: Original Sin 2 defaults to 60 fps
b1ba6570f nvn/fstep: a GPU-slowed probe needs the scene to fit hold 1 (PR #2611)
0e409ed8a gfx/nvn: a record that does not fit claims its position, and a lent segment hangs off the recording's bytes in the block it ran short in
73f6cbbbd host/fs: a host error in a save path change refuses the save's next commit (PR #2690)
2e9a7bde6 game: port FINAL FANTASY VI
b2ae958f2 gfx/nvn: submissions that end behind running work go to the queue together, each in its own command buffer (PR #2645)
ddcc0f625 game: port FINAL FANTASY V
1fc17bbcf nvn/submit: every commit of the submission's command buffer ends through cb_commit
```

Follow docs/agents/07-upstream-maintenance.md before integrating. This workflow never advances integrated_head, bumps releases, signs, installs or merges the PR.
