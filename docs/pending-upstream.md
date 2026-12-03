# Pending upstream review

Pinned head: `2589dfc532216fec05c87fef06540e4f92bd4ff4`.

Manual conflict resolution required. No engine changes are staged in this proposal. Conflicts: .github/workflows/tests.yml, README.md, dm/games/0400C3F00006E000/pso_manifest.tsv, dm/gfx/nvn/nvn_geometry.inc, dm/gfx/nvn/nvn_mtl.m, dm/gfx/tests/t_pfv.m, dm/gfx/tests/t_pso_archive.m, dm/gfx/tests/t_pso_bundle.m, dm/gfx/tests/t_pso_stall.m, dm/gfx/tests/t_res_commit.m, dm/gfx/tests/t_sparse_copy.m, dm/gfx/tests/t_upload_src.m, dm/gfx/tests/t_vk_swapchain_life.m, dm/gfx/tests/t_wline.m, dm/gfx/tests/t_zero_depth.m, dm/host/Makefile, dm/host/hle_audio.c, dm/host/hle_fs.c, dm/host/save_sync.c, dm/host/save_sync.h, dm/host/tests/Makefile, dm/host/tests/t_audio_device.c, dm/host/tests/t_fs.c, dm/host/tests/t_pollwait.c, dm/host/tests/t_save_sync.c, dm/host/tests/t_save_sync_metadata.c, dm/ios/Sources/CloudSaves.h, dm/ios/Sources/CloudSaves.m, dm/ios/Sources/DmGamepad.m, dm/ios/Sources/DmIOS-Bridging-Header.h, dm/ios/Sources/Launcher.swift, dm/ios/Sources/SaveSyncReport.swift, dm/ios/Sources/front_ios.m, dm/ios/Sources/main.m, dm/ios/project.yml, dm/ios/tests/launcher_layout_check.swift, dm/ios/tests/launcher_storage_check.swift, dm/ios/tests/test_launcher_storage.py, dm/ios/tools/build_smoke.py, dm/mac/Launcher.swift, dm/mac/launcher.c, dm/mac/pack_app.py, dm/tools/impact_map.tsv, dm/tools/lint_c_baseline.tsv, dm/tools/nx_extract/Program.cs, dm/tools/nx_extract_bin/nx_extract, dm/tools/tests/test_nsp_mac.py, dm/tools/tests/test_nsp_mac_app.py, docs/agents/symptoms.md, docs/env_switches.tsv, docs/frontends.md, docs/reference/frame-rate.md, docs/reference/packing.md, docs/reference/services.md, docs/settings.md, scripts/build_ipa_from_nsp.py, scripts/pack_dump.py

```text
2589dfc5 host/account: preselected DM_USER, nicknames, per-user cloud sync, and launcher user picker
3f600127 host/net: guest nn::ssl TLS in DM_NETWORK=online (PR #3533)
a9a797fb ios/input: make the in-game menu button movable and optional (PR #3377)
c2350dae gfx/nvn: report unbound uniform slots once per shader, stage, slot and reason (PR #2517)
5210eb71 chain/ampere: translate 8-bit integer IMMA (PR #2056)
4754bbb1 tools/tests: move __main__ guard to end of test_game_profile.py (PR #2110)
6130cc01 host/err: use 2162-0102 for upgrade add-on errors and control.nacp category for application errors
cdbefc99 chain/ampere: translate HMNMX2.NAN and HMNMX2.BF16_V2 (PR #2060)
e1512c45 host/err: show native blocking dialogs for nn::err error applets (PR #2457)
12623879 host/haptics: let Rumble strength go up to 16 (PR #3628)
39319967 rewriter: run The Great Ace Attorney Chronicles at 60 fps
6e416dc7 ios/layout: add custom landscape viewport (PR #3508)
5a16b150 game: Pokémon Shield selects the native 60 Hz scheduler
7c4e297c game: ROMANCE OF THE THREE KINGDOMS 8 REMAKE at 60 fps
e2ee917d gfx/gl: zero-initialize EGL window surfaces at creation
47ffe938 chain/ampere: translate PLOP3 on register sign bits (PR #2057)
767036e9 nvn/primitives: compact restart-separated direct triangle lists (PR #2665)
bc517ec9 packing/shaders: read NVN graphics records from VPAK archives (PR #2665)
efb19fa9 opengl/shaders: omit rectangle overloads from Vulkan GLSL
70351ede nvn/present: require a state page for elapsed frame steps
8b45c672 chain: compute discard insertion only for a final return
ba42f408 mac/pack_app: report bad or empty icons and fail before build (PR #2449)
bf971bde host: read embedded sections from the image holding the host (#3605)
d11185cc games/risk-of-rain-2: register the Switch 1.4.1 port
ed5e0402 game: add Risk of Rain Returns 1.0.5
568b780c games/risk-of-rain: add the Switch 1.0.3 profile
56a1cdc1 games/ocarina: fit more HUD and menu parts to taller screens
999bfbb7 game: Pokémon Legends: Z-A enables native 60 fps
f18909f7 games/violet: select Trinity’s native 60 fps mode
5a4e444f gfx/nvn: split late-depth probe draws so pool read marks preserve depth
2b703d4c games/pokemon-sword: select the native 60 Hz scheduler
abc92036 gfx/shaders: unify multi-discard early returns into one branch for Metal 4
50348b19 tools/tests: fix four main CI failures and run tool tests in parallel
7427dca2 nvn/prewarm: make startup shader limit an unbounded-by-default setting
6e4d6546 tools/prewarm: import inbox seed lists
9a38e264 packing/nup: fall back to Switch 1 add-on base for NACP-less Switch 2 containers
8b185af3 games/orbitals: target 60 fps through Unreal
d0f04989 packing/romfs: supply Persona 5 Royal's native 60 fps setting
2dfb881f docs: record Arceus frame generation measurements
db1f0560 packing/shaders: read Red Dead Redemption Switch 2 shaders
59d0bf69 packing/dump: select the Switch 2 program from a complete update
f0183b60 host/svc: report six application cores on Switch 2
1db5fca3 docs/ocarina: record #2777 M1 Max final-boss and fork follow-ups
3cfdd438 rewriter/exclusive: lower atomic-exchange stack spills to swpal
78ddb213 nvn/mtl: read loop cap hits in post_run and check SBUFQ/SBUFU deferred updates
894c4c7d rewriter: run Paper Mario: The Origami King at 60 fps
7f5020fb games/okami: select native 60 Hz timing
97bdc2c1 nvn/vi: add host-bound Switch 2 VRR presentation pacing behind DM_VRR
8c435e22 tools/prewarm: import inbox seed lists
4c43035f rewriter/botw: match frame timing across compatible builds
65f07195 rewriter/totk: apply elapsed time to actor clocks and fades
1596a6d9 nvn/frame-step: add elapsed-time pacing for Breath of the Wild
4d207f33 nvn/present: distinguish untimed drawables from dropped frames
d80f3d75 chain/metal: type captured compiler diagnostics as bytes
eac92f34 chain/spirv: emit the sparse page comparison before its merge
336d3fee ci/lint-c: check GL manifest I/O and framegen allocation
b47406d4 ci/lint-python: fix RomFS test bindings and ExeFS typing
9b4a502b mac/launcher: adopt Switch-style redesign with shared UI and Advanced page (PR #2480)
442acc37 chain/build: use locked posix_spawn and resolve iOS Metal tools once
a863179c gfx/shaders: round per-thread HMMA.16816 f16 accumulators per block of 8 (PR #2067)
1f3cd98d chain/split: read shaders from loose Monolith DMXM model containers (PR #371)
b5a399f2 game/crystal-chronicles: default to 60 fps
60795286 chain/ampere: translate I2I.SAT integer narrowing (PR #2054)
b74876cf gfx: normalize line endings in GL and Vulkan shader manifests
4c00dc58 game: port Tomb Raider I-III Remastered 1.1.4
b5ef57be tools/prewarm: import inbox seed lists
f1affd24 host/fs: virtualize Monolith ARH1 archive members from mod folders
a841a80c packing/ios: add --default-gpu / DM_PSO_DEFAULT_GPU for pso_mtl4 on profiles (#3599)
5e05125b game: port Library of Ruina 1.03 and fix its intro stall
04308104 gfx/nvn: preserve alias-backed and retired pool bounds and BC render-target writeback
e95d1fcd game: FINAL FANTASY XII THE ZODIAC AGE defaults to 60 fps
591127af chain: refresh version after Windows RomFS shader scan changes
319a9903 game/yokai-watch-4: default to 60 fps through the engine startup interval
0da979e9 host/fs: add mod overlay folders for add-on content (DM_AOC_OVERLAY_<n>)
bbf0c93c tools/romfs: support RomFS image readers and shader labels on Windows (PR #591)
c85b1f5a game/engage: lower stdalloc_cap to 1.5 GB for Somniel (#658)
33ac4f73 game: add Yo-kai Watch 4 PuraPura 2.2.0
82890e3a front/settings: remove Picture Fit/Fill option and Fill code
05e9a1c0 game: add Monster Boy and the Cursed Kingdom 1.0.5
dec836a3 game: Kirby and the Forgotten Land defaults to 60 fps
e0b4fa5e game/lanoire: default to 60 fps
e381c5b6 chain/rounding: narrow deferred FMUL.RZ on IPA divides and trig pre-multiplies (PR #3612)
0ce16c1f game: add Mini Motorways 1.22
4eeef21f game/kakarot: default to 60 fps
cb021c91 game/dave: target 60 fps through Unity frame pacing
d6f26500 docs/witcher3: record 4.04d histogram barrier confirmation
a7c714a9 gfx/nvn: normalize sRGB present snapshots for frame generation
8805195c games/bioshock-infinite: default to 60 fps
7163009a docs/ocarina: record 25b9d2fe7 pass, M2 Air/Max reports and 39-buffer AIR check
3aa26e46 packing/shader-split: port BioShock Infinite
7177eaf6 game: run BioShock Remastered at 60 fps
9b842ef8 game/bioshock-2: default BioShock 2 Remastered to 60 fps
5edba6ba packing/shader-split: port Ni no Kuni II with VFS3 support
24dca52c tools/docs_games: refresh the games table frame rates
71480507 tools/prewarm: import inbox seed lists
0587672c host/ldn: fix AP advertise/policy preservation, auto LCID, and iOS LAN routing
91390794 game/yo-kai: run Yo-kai Gakuen Y at 60 fps
599e680f game: run Batman: Arkham City at 60 fps
8f2046bc games/0100CF5010FEC000: default Bayonetta Origins to 60 fps
dbdd313b shaders/ue3: support Batman: Arkham City
ec4b28dc game: Sifu defaults to 60 fps
76d2d9c9 rewriter/fs: bake ExeFS code patches before rewriting and add SD card mounts
3d3f4c5b host/movie: read VideoToolbox H.264 planes directly in nn::codec
e707fe35 chain/f2i: lower 64-bit F2I from float bits (PR #2059)
28ce9f7f game/yo-kai: port Yo-kai Gakuen Y 4.0.0
731e30f6 game: add Sifu Mac profile
a4167f00 chain/ampere: translate PRMT byte-select modes (PR #2055)
14c5075e chain/ampere: translate MUFU.TANH (PR #2058)
f9755b23 game: Batman: Arkham Asylum defaults to 60 fps
a9682660 anvil/graphics: order terrain count clear before culling
615bc7f6 ci/checks: fix lint findings and reject oversized Unreal pak entries
e70198d7 game: Batman: Arkham Knight defaults to 60 fps
42177a49 nvn/timing: measure elapsed acquire pacing wait in @wait_ms
58394982 nvn/shaders: reach later pages in sized sparse storage bindings
5478086e nvn/sampler: defer-release replaced sampler states and skip no-op re-registrations
606b8eda nvn/fstep: guard post-step snapshot lag and clamp failed probes
9810700b game: Atelier Ryza 2 DX defaults to 60 fps
6a3c8632 games/atelier-ryza-dx: default to 60 fps
304df4d6 gfx/nvn: handle pool table allocation failure in pool_walk and img_pool_gpu
473690c1 tools/regress: decode each base shader reflection once in nvn_manifest
d6c6c13a gfx/nvn: scan prewarm manifests in one pass from raw UTF-8 bytes
cd6fa78e ios/packing: add an opt-in 60 fps build for Animal Crossing
68956542 games/kirby-dream-buffet: use the native 60 fps scene timing
45c10e29 game: add Vampire Survivors 1.14.111 profile
6bff8abe packing/gl: port Unrailed!
c2ff0758 game: Tomb Raider defaults to 60 fps
9fc98342 packing/tiger: port Tomb Raider Definitive Edition
599ad45d tools/romfs: remove partial image on failed or cancelled folder pack
795758eb tools/prewarm: import inbox seed lists
9962a294 game: Animal Crossing: New Horizons gets an opt-in 60 fps Mac launcher
388d4f16 nvn/geometry: track buffer image writes before CPU indirect reads
75747dcd tools/regress: lock and atomically mark worktree snapshot publication
b26102cf host/fs: notify front end when final save publication fails
17af146f nvn/uniform: snapshot small CPU-written uniform ranges at submit
49fd2894 tools/nup: validate child names during NUP reader construction
f3093a03 game: port Vampire Crawlers v1.5.1
b3a95835 game: port Voice of Cards: The Isle Dragon Roars 1.0.3
b4c6942d game: Valkyria Chronicles 4 targets 60 fps
aaea3096 game: port Voice of Cards: The Forsaken Maiden 1.0.3
584db5a3 game: target 60 fps in Minecraft Dungeons
0ab30995 game: port Minecraft Dungeons 1.17.0.0
6065bdf4 game: register Valkyria Chronicles 4 base build
037c9f69 host/front_mac: clean async screenshots from Capture button and Window menu
50666f86 games/manual-samuel: register the base Switch build
dc9d8284 host/front_ios: add clean HDR-correct in-game screenshots to Photos
55d32282 gfx/nvn: add opt-in host frame generation for 30 fps NVN
fee1fdb3 host/ro: load registered online SDK NROs offline
005ab128 tools/bench: synchronize synthetic host startup in tests
77eda754 host/tests: stop the LDN test when the scan finds no room
b9f48bd3 tools/prewarm: import inbox seed lists
7e316621 game: register Immortals Fenyx Rising 1.3.4
2b42f47c host/ldn: add AP/Station local wireless and pctl/friends opt-in under DM_NETWORK=lan
90e43476 game: port Voice of Cards: The Beasts of Burden 1.0.1
600196d1 game/starlink: default to 60 fps with display pacing
6e0c4e43 game: port Monument Valley 3 1.5.20461
e333418d gfx/nvn: use Metal 3 acceleration structures on pre-Apple9 GPUs
946d1d0a game: port Monument Valley 2 1.0.385
948dbcc7 game: port Starlink: Battle for Atlas 1.0.6
41f9c100 game: port Monument Valley 1.0.643
10792499 nvn/tests: assert mdx_run count in t_mdx_prescan after indirect barrier
fff9406c tools/prewarm: import inbox seed lists
20498f7a nvn/indirect: order draw-written indirect caches on barriers (PR #1888)
db0c6fec game: port Kirby and the Forgotten Land Switch 2 Edition
e237dca7 tools/prewarm: import inbox seed lists
ca164b60 docs: list the native Yaz0 decoder switch
3e5d9aa8 tools/tests: isolate NSO registry checks from timing setup
9cd5cc56 tools/tests: check the Unreal Pak offset type
2c147a6a host/net: make descriptor and receive checks explicit
17fe7069 game: run Wolfenstein II at 60 fps
2da152b2 game: port Wargroove 2 v1.2.12
cbb5993d host/movie: detect Halley's AAC buffer capacity
ad3ce0bf host/net: cancellable IPv4 DNS resolution in DM_NETWORK=online
c14e5337 nvn/replay: default encode thread on Mac and count queued pass splits
d83d77fd game: port WITCH ON THE HOLY NIGHT 1.0.3
1947b1f1 game: What Remains of Edith Finch targets 60 fps
1c57515f host/net: wire LAN peer discovery, launcher UI, and plists
c2ba5cb4 game: port Wargroove 2.1.7 with Double Trouble
8f33ecac nvn/pools: keep live descriptor ranges disjoint
bc832068 host/movie: report decoded MIME and SDK AAC capacity
b2c9cee4 chain/halley: split Switch shaders from asset packs
3c5f8103 game: port Wolfenstein II: The New Colossus 1.2
b256b06d nvn/pools: refresh sampled textures after CPU writes
689a4a81 packing/uepak: read version 5 paks and port Edith Finch
1d0d6c29 game: run Uncharted Waters IV HD at 60 fps
2faee591 game: target 60 fps in Green Hell
9c781242 host/net: split DM_NETWORK lan/online modes, decouple LAN hooks, preserve broadcast, fix OOB poll
5d7afcaf game: port Green Hell 1.0
dcecd27d game: port Wingspan 1.7.723
5b6180e0 game: add Uncharted Waters IV HD profile
f53f80cb host/net: nifm reports the interface the default route leaves by
2863bbd9 host/net: store EventFd in network mode's socket table
df390bbc host/net: RecvMsg and SendMsg in network mode
bce6c4cc game/sonic-racing: select native 60 fps for one-player races
e227582a nvn/present: lift the GPU clock when a lowered clock holds 30 fps (PR #3586)
f0b07053 nvn/sampler: keep game anisotropy for single-level textures (PR #3592)
5b5877b0 host/net: share nn::socket errno with the game's C library in network mode
5a855a5d nvn/fstep: isolate CPU-failed probes and bound GPU ratio suppression
5ea09495 game: target 60 fps in Subnautica: Below Zero
13f6e12e game: port Sonic Racing: CrossWorlds 1.41
26e7a282 game: target 60 fps in Subnautica
aa6431a4 game: target 60 fps in Frostpunk
3a9cfbde tools/prewarm: import inbox seed lists
aeb71e14 game: target 60 fps in Rune Factory: Guardians of Azuma
c01f2964 game: port Frostpunk 1.0.1
ef9ca1e7 game: target 60 fps in GRIME
bbf8e435 game: port Rune Factory: Guardians of Azuma 1.1.4
580b1751 game: target 60 fps in Core Keeper
67be198d game: port DOOM + DOOM II 1.0.6
2b67b381 game: port GRIME 1.3.9
c317d8ab host/fps: pace GRIME II at a 60 fps target
ffd304ee game: port Core Keeper 1.3.0.5
0f65c9d0 host/vi: add Switch 2 docked TV resolution setting (DM_DISPLAY_RES)
f669c82a game: port GRIME II 1.3.19000
80ed4710 game: target 60 fps in Grand Theft Auto Vice City
0d0f4b12 game: port Rune Factory 3 Special 1.0.4
f58dee3a host/net: opt-in nn::socket network mode on the host's own IPv4 sockets
b35f4eb7 docs/ocarina: record M2 Pro raw_noinline A/B results for #2909
e99010f4 host/audio: add opt-in legacy AudioIn capture over the Mac microphone core
af1e5159 game: port Grand Theft Auto Vice City 1.0.8
f82adf92 game: port The World Ends with You -Final Remix-
10ad9df3 game: The Sokoban 1.0.0 boots and plays
584b1539 game: target 60 fps in Grand Theft Auto San Andreas
05eab4bb host/tests: remove save-sync fixtures without a shell
3ea5059d nvn/keysnap: read the header before the snapshot bytes
569b5e48 tools/yaz0: fix lint for dynamic test state
de4b832c game: port Ticket to Ride 1.10.0
98852cc6 nvn/replay: reuse args across program switches and unify serial notes on SER_LOG
03649162 game: port Grand Theft Auto San Andreas 1.0.8
58cc78fc tools/prewarm: import inbox seed lists
3d2cc32c game: port Tetris Forever 1.0.7
beb6fa38 game: port Tetris Effect: Connected 1.0.0
771b1c07 tools/prewarm: import inbox seed lists
5727e09b game: target 60 fps in Grand Theft Auto III
b1f95bdb ios/prewarm: scope upload receipts and skip repeated filtering
b51e9cb4 gfx/shaders: keep NDSR HMMA operands out of scratch and shuffles (PR #3553)
fcfb3303 game: port Grand Theft Auto III 1.0.8
7d6b20c2 game: port Avatar Legends: The Fighting Game 1.0.5
4448a49e rewriter/totk: locate 1.4.x frame-step sites structurally and clear empty state pages
145a51ae host/hid: fix sideways Joy-Con controls for Super Mario Party
80f4450b tools/nup: check image reuse before enumerating folder entries
50207da7 game: port Tactics Ogre: Reborn 1.0.6
f316f3a2 packing/shader_split: decode Yaz0 in C with pre-pool warmup and ASan/lint coverage (PR #3295)
45763072 tools/romfs: avoid buffered over-reads in RomFS header scans
fef587af gfx/tools: stream shader package writes per source group
669fce93 game: port Spelunky 2 1.28.0
ceeb11de game: port Super Mario Bros. 35 for offline practice
d7cb8636 game: target 60 fps in PARANORMASIGHT: The Seven Mysteries of Honjo
2649ebf8 tools/build: stamp RomFS format checks with full file identity atomically
bde2e1a5 gfx/nvn: bind typed zero 2D array for 3D descriptors and split tex_fit_view (PR #2311)
bf4c0261 game: port Shovel Knight: Treasure Trove 4.2
08b2819f gfx/nvn: wait for in-flight deferred drains and fix sparse tile test race
0e782417 tools/build: retire cached aoc outputs when source DLC is removed
fa180acb tools/rewrite: require complete module outputs on cache reuse and publish
4ad8e52d ios/pack_ipa: close old IPA before replace and skip index without APFS
2c9db250 game: port PARANORMASIGHT: The Seven Mysteries of Honjo
21d49e2d game: port Shovel Knight Dig 2.0.3
f9488bfb game: port Pokémon LeafGreen Version
ed044282 tools/bench: lock output folder and clear stale run artifacts
d8e3fe6a gfx/nvn: capture large chunked pools whole and stream large regions sparsely (PR #1574)
9aed82d3 gfx/vk: clear all depth planes of 3D images
a8950fca game: port SHINOBI: Art of Vengeance 1.21
28a6459a gfx/vk: convert D24 depth in buffer-image transfers
e35b3cf2 game: port Pokémon FireRed Version
8f776047 game: port SUPER BOMBERMAN R 2
a167b5ec chain/translator: apply Maxwell FMUL / FFMA .FMZ
f0eea779 host/mac: add opt-in DM_PAD_BACKGROUND for out-of-focus controllers
4bc15625 tools/bench: exclude runs whose host exits before the route ends
9a2717d3 gfx/gl: validate framebuffer completeness
14b496e5 tools/prewarm: import inbox seed lists
63ee2b6b game: port Curious Expedition 2
8bb6e0b0 gfx/gl: retain framebuffer texture and renderbuffer attachments
1cbaec1a gfx/gl: flush deferred clear before deleting framebuffer
25322e11 packing/unityfs: read prefixed UnityFS shader bundles
faa911ca host/fs: publish one atomic committed save snapshot
7426ef14 nvn/present: preserve queued present texture lifetime through GPU completion
df39b4b8 game: port Curious Expedition
26d1d9fd host/fs: prevent competing save writers with OS store lock
b1c87155 chain/translator: keep conditional branches whose target phis differ
acc79240 chain/discard: drop dead output writes and blend guards on discarded returns
38f913d4 game: Capcom Arcade Stadium port
7a2fe550 games: port Capcom Arcade 2nd Stadium
d882075e tools/prewarm: import inbox seed lists
1ca449bc games: port CAPCOM FIGHTING COLLECTION
c4d9f4cb games: port Cadence of Hyrule
46cb1d3a games: port CAPCOM BEAT 'EM UP BUNDLE
91cddb42 nvn/diag: add DM_NVN_KEYSNAP for shader- and format-filtered draw snapshots
5ee3f6d3 games: port Opus Magnum: Complete Edition
07ff8090 games: target 60 fps in SONIC X SHADOW GENERATIONS
f720fd83 tools/profile_guess: detect dynamic Vulkan alongside an EGL fallback
6802c293 host/swkbd: decode work-buffer offset from SDK and fail closed
e1b77dda gfx/nvn: size large-target render area to the pass's scissor union
cb58c93e tools/regress: count route seconds from the first presented frame
a7fc6434 games: port SONIC X SHADOW GENERATIONS
3561022c game: LEGO MARVEL Super Heroes at 60 fps
729bf943 host/nfc: put the series and figure type where ModelInfo has them
aac1c76b tools/prewarm: import inbox seed lists
2bd902bf game: LEGO MARVEL Super Heroes 1.0.1 port
b1813293 nvn/tests: reset the shader library mode in prewarm checks
c9e2b11e game: port Pokémon Friends 1.1.5
8b4b5726 tools/prewarm: import inbox seed lists
2a8ad346 host/fs: cap repeated read-only mount write logs
3d105865 rewriter: enable the native 60 fps target in Sonic Frontiers
45ff1209 nvn/uniform: close completion and copy-thread races in uniform shadows
65edb5af nvn/memory: sweep idle uploaded textures under sustained OS pressure
99fb309c games/phoenix-wright: port Ace Attorney Trilogy 1.1.0
29a6e9e0 game: port Sonic Frontiers 1.4.1
efb6a1ad game: add SEGA Genesis – Nintendo Switch Online
8fc54dc1 tools/prewarm: import inbox seed lists
7e9333ff game: register the second SONIC FORCES release
26c4514e nvn/shaders: map packed shader library image once and slice it
bb18e347 game: port Ace Combat 7 cartridge release
704baa81 tools/prewarm: import inbox seed lists
a41e3d56 games/witcher3: record full macOS and iOS builds
f0af6c80 host/movie: support AVC adaptive marking and keep POC order (#3547)
2727c6f4 ci/tests: restore the host, shader and lint checks
236f12c8 tools/prewarm: import inbox seed lists
1dae211a host/audio: make AudioOutputUnitStop asynchronous on a worker
936e6554 game: port Nintendo Switch Sports 1.5.0 with 60 fps support
c3ff3e79 nvn/prewarm: bound iOS startup prewarm and copy-mode prefetch
2c70d9d3 packing/nro: default nro_optional to empty in capture_nro
b2dbe1d4 tools/prewarm: import inbox seed lists
abb1163f game: NBA 2K26 native 60 fps for Quick Play
e4183086 game: port NBA 2K26 Switch update 1.10
34ade7c7 packing: extract Visual Concepts NVN shader records
499ae2e3 host/svc: preserve the output register for invalid GetInfo types
0ac71d12 host/ro: initialize the runtime linker lookup callback
e01a142e game: enable native 60 fps for WRC Generations
97f5ba3d game: port Danganronpa S: Ultimate Summer Camp
a4efa1af game: port WRC Generations
40cb5847 host/frontends: add opt-in DM_EVENTS session lifecycle stream
5dbc6f04 chain: read PAK2 shader resources for Splintered Fate
9c575ed1 game: add provisional Mac profile for Splatoon 3 12.0.0 (PR #3140)
7a2f79bc tools/engine_patches: add REDengine 3 histogram clear barrier
776d44be tools/prewarm: import inbox seed lists
c2f2afdd game: port Bluey's Quest For The Gold Pen
61f149ee game: port NINJA GAIDEN Ragebound
ab4e4104 nvn/dirty: track and protect contiguous runs spanning adjacent pools
be801512 game/bluey: default Happy Snaps to 60 fps
243056fa games/danganronpa-v3: default to 60 fps
e3d6dcf4 tools/prewarm: import inbox seed lists
79dc246b nvn: keep presentation and shader depth on their devices
125321d8 chain/renderdragon: read NVN materials for Minecraft Legends
4d256070 gfx/nvn: use placement sparse for small GPU-written sparse textures
d0358220 game: port Bluey's Happy Snaps
4f4e737c rewriter: preserve Unreal allocator constructor stores
dfe9d2e2 gfx/tests: load dmsh_build imports in test_dmsh_logic fixture
272abe3c tools/prewarm: import inbox seed lists
bdff9165 nvn/vertex: use native Metal stage-in fetch for 8/16-bit i2f attributes (PR #1005)
cf015f60 game: port Danganronpa 2: Goodbye Despair Anniversary Edition
275568b6 game/skyrim: default to 60 fps
10fc6ef2 gfx/nvn: gate depth writes in depthless MTLDevice passes; XC2 S2 iOS
a12f590c game: port Danganronpa: Trigger Happy Havoc Anniversary Edition
d4ee9b49 game/skyrim: match the Havok startup guard across builds
edae8faf game/sonic-forces: render gameplay at 60 fps
600547ee host/haptics: drive Amazon Luna controllers through erm_hid off-queue (PR #980)
085c5388 game: port SONIC FORCES 1.1.0
87a7e8d2 nvn: invalidate packaged texture views on usage upgrades
e8c62b9c chain: read Needle NVN1 control spans with trailing data
e7c853fd game/skyrim: port The Elder Scrolls V: Skyrim
5f65dd92 ci/lint-c: drop the stale loader array bounds finding
19e8b9bb packing: narrow the extracted build target before path lookup
79325a4b nvn/alias: preserve write barrier epoch across deferred alias flushes
39c54059 games/totk: record Sifumim Shrine tile-read verification (#807)
82d07955 host/crash: read stack dump safely with vm_read_overwrite
fde1272e tools/prewarm: import inbox seed lists
8c31ce97 game: port Clubhouse Games: 51 Worldwide Classics
36bc4312 nvn/pso: return an error for a missing compute function (PR #3519)
03f8efbd games/04007EF01F8AE000: drop unused 4.75 GiB heap from mem_reserve
748ba15f mac/launcher: stop refitting the settings window on external height resizes (PR #3505)
79347aa9 packing: rebuild from an existing build folder
e440f954 gfx/gl: add eglGetConfigs, DSA buffers, PBOs, BGRA swap and renames (PR #236)
7744f742 host: search subsdk modules when sdk is absent (PR #236)
f765fbbd game: run Overcooked! Special Edition at 60 fps
87a3c02f game: Age of Imprisonment reaches its first battle on Mac
96207727 rewriter/jump_solver: end the block at a call that never returns
9c253de7 game/torna: keep patch helpers private (PR #3534)
e163ee12 docs/frame-rate: record #2362 cfdb5e3b A/B latency and direct-scanout findings
b6a14e20 gfx/gl: implement eglQuerySurface over tracked EGL surfaces
0032e5ca game: port Trails in the Sky 1st Chapter
07419001 packing: accept alias cuts in iOS embed metadata
b5ed4016 game: port Overcooked! Special Edition
0efbf272 host/tests: stop save snapshot reads at a short block
f2fc8855 tools/prewarm: import inbox seed lists
1a4d647b game: port Shantae: Half-Genie Hero
c96b0174 games/game: delete unused read_text_maybe_gz helper
8b2783e5 tools/pack_nup: use io.BytesIO in Nup.read
81fc90be game: port Bluey: The Videogame
08cee7fa game: default Overcooked! 2 to 60 fps
93c964da game: Romancing SaGa 3 adds an experimental 60 fps mode
3fa4e26e gfx/nvn: align buffer-texture copy offsets and strides on GPU
cf43fe45 host/audio: create release notify worker only when guest event exists
faadc688 game: add Overcooked! 2 support
83e0abbe tools/prewarm: import inbox seed lists
9f347a22 tools/pack_nup: bound zstd decode chunks to 1 MiB and validate before write
25e67a97 docs/ocarina: classify M4 graveyard #2909 report under fixed #3274 window
155c6bd6 tools/shader_lib: short-circuit packed shader-library detection
8074fbe6 docs/ocarina: record 43e816d81 bisect, stage A/B and offline AIR analysis for #2909
2a5b9d56 tools/pack: prune obsolete cross-format sidecars on successful version pack
5ab1a5b4 game: port Shantae Advance: Risky Revolution
423b3585 gfx/gl: order dynamic immutable glBufferSubData against GPU draws
05e74316 host/nfc: clear the two clang-tidy findings in t_nfc
623adeb5 tools/pack: invalidate NSP extract.key in dump and NUP writers
f98b6703 tools/prewarm: import inbox seed lists
a484868c game: add Romancing SaGa 3 support
6499442b host/hid: handle absent external controller bus devices
cb08cd2d host/audio: bound AudioOut admission by unreclaimed in-flight buffers
064329b9 host/save_sync: reject foreign-title cloud bundles on send
d9200e9e game/torna: default to 60 fps with matched camera timing
4d6f4a85 game: ACE COMBAT 7 targets 60 fps
6436a0d3 tools/prewarm: import inbox seed lists
0d32e762 game: ACE COMBAT 7 adds a provisional Mac profile
8d868755 chain/unreal: read standalone GLSLC outputs in paks
1b5c7105 chain/unreal: probe zlib shader headers before full inflation
9332258a game: port Xenoblade Chronicles 2 Torna 2.0.1
e693bb89 game: port LEGO Harry Potter Collection 1.0.1
613bc92e tools/prewarm: import inbox seed lists
ac06047e host/thread: store thread handle at ThreadLocalRegion+0x110
9e689c5b tools/prewarm: import inbox seed lists
32a223bc nvn/pso: suppress prebuild timer flushes, capture C/M directly, and bound tool waits (PR #3491)
35346bb5 host/switch2: request low-latency BLE interval and adapt clock/rest rate (PR #2422)
a57c76cf packing/jit: play a profile route during boot captures
49daedc8 vulkan/blit: handle nearest scaled depth-only image blits
3986b54d game: port Sega Mega Drive Classics 1.0.2
c6b805a9 game: port Nintendo 64 – Nintendo Classics 4.2.0
5ddd359f host/movie: match AVC input capacity and port Shantae
17cd080f host/fs: name packed RomFS image reads in DM_FSLOG (PR #3438)
58845328 tools/bug_report: collect Metal compiler crash reports of the host (PR #3414)
c5bf612a opengl: support Shantae 1.0.1
43180179 ci/tests: provide the ray tracing program recorder in the CPU fixture
c93492cb host/haptics: drive Stadia controllers through shared dual-ERM HID report 0x05 (PR #1819)
5c8e97be host/nfc: scan an amiibo dump onto the host's virtual NFC reader (PR #2151)
c307fdfb gfx/nvn: capture ASTC textures and Switch 2 sdk_ounce state (PR #1236)
42323eaf tools/regress: fail list with exit 2 when --games-dir has no Mac builds
9164462f nvn: keep render passes open across indexed geometry uploads
7033be25 nvn/alias: skip compressible-to-compressible alias copies and empty post-clear passes
710d1da1 game: port Game Boy Advance – Nintendo Classics 3.2.0
3e0d89df ci/lint: compare PR ratchets against HEAD^1 instead of moving base branch
6a80c969 tools/prewarm: import inbox seed lists
f0b49e69 game: port NEEDY STREAMER OVERLOAD 1.4.0
a5061c52 game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
60ef50c3 game: port Game Boy – Nintendo Classics 3.1.0
bb865c46 game: Mario Kart World adds prewarm seeds
e3b9445a docs/games: mark Mario Tennis Fever 3032440e5027bbe5 resolved
942c1453 tools/regions: treat gated Unreal engine region as host-sized (PR #1863)
fc77e255 tools/regress: omit symlinked patches.py from derived profile copies (#3492)
dbe98b76 game: port Graveyard Keeper 1.0.0.4633
5cd94346 nvn/queue: preserve program identity in recorded binds (PR #3487)
9e2d31c2 tools/prewarm: import shader-map-validated rows from legacy inbox
97418290 game: default Romancing SaGa 2 to 60 fps
1926d7c6 tools/prewarm: allow filtered inbox imports without local shader maps
02c836dc nvn/prewarm: handle an absent bundled manifest path
5c15546d tools/prewarm: accept sequences of game directories
424b8f5b game: port Romancing SaGa 2: Revenge of the Seven 1.1.0
f4476ea2 tools/prewarm: require shader-map filtering and prune manifests
7128b4d1 rewriter/sdk: match Switch 1 SDK 21.4 node-area constructor
99f66ede host/threads: answer no-owner lock words as Horizon does (PR #3486)
3865eb21 gfx/tools: read TT Games .DATNX archives with self-contained LZHAM
68e2c10c tools/prewarm: import inbox seed lists
4bf46677 nvn/pass: blit zero clear_tex rects and tighten barrier invalidation
165e4db9 nvn/texture: a view without a target reads as the texture's target
35487cea packing/extract: read an update's manual patch over the base of its type
5ffc5907 launcher/prewarm: add button to update prewarm list from GitHub
b3bd6a16 nvn/upload: stop spurious sparse re-uploads and anonymous file-wire scans
600fefed games/hogwarts: default to 60 fps
8a40b968 game: Tomodachi Life targets 60 fps with host pacing
5c8bee96 nvn/prewarm: guard gzip manifest buffer allocation
9da1c9bf host/tests: handle failures when reading memory diagnostics
17d36033 tools/lint: resolve the Python ratchet failures
63a282dc nvn/tests: resolve sibling imports in the cubemap test
47dcfcd8 ci/tests: install glslang for OpenGL shader tests
cec5ff24 packing/shader_split: port Tomodachi Life 1.0.2
e5b4feb4 game: WarioWare: Move It! register 1.0.0
2fba9fe4 tools/proc_group: share parallel rewrite cancellation and cleanup
995c76b2 scripts/nsp: narrow GL and Vulkan shader build fingerprints
c7e3d5c6 nvn/pass: allow barrier-free bindless continuation and lazy-clear adoption
389d43a9 tools/nso_fnmap: use shared nso_code unwind reader
2c3702e9 tools/prewarm: import inbox seed lists
fb7c1a30 games/hogwarts: port Hogwarts Legacy 1.0.5
52471c9c launcher: render out-of-range and nonfinite locked ranges safely
8ba6fbc9 games/0100C6F01C4F8000: add Japanese Peace Walker profiles with shared sync fix
fd64dd0a host/memstat: fix dyld submap classification and DM_MEMSTAT_DUMP trigger
f9237289 gfx/vk: return ordered GPU timestamps for individual Vulkan markers
0b02a811 gfx/nvn: support gzip-compressed pso_manifest.tsv.gz
9647b57b gfx/vk: use single-aspect depth/stencil pitch in buffer-to-image copies
6feb1d3f tools/pack_dump: preserve edition program IDs and resolve NACP add-on base
cab873fa tools/prewarm: import inbox seed lists
3ea0dd13 gfx/gl: eliminate overlapping translation jobs for untyped and typed sources
8797ab6d game: Battlefront Classic Collection 60 fps verification
40b4cbdb host/fs: release save mount names on unmount
d43daff9 game: Battlefront Classic Collection 1.0.4 profile
a4898141 vulkan/upload: advertise a tight buffer copy pitch hint
c03d17aa packing/vulkan: read REI shaders from UCFB archives
8bb1d07a tools/nsp: invalidate GL/Vulkan shader libraries on base image or capture edits
3fcdf18f nvn/gpuarchiver: extract Metal compiler cache cleanup
7ce79665 packing/shader_split: extract the RE Engine archive reader
8cd6f865 host/tests: require a valid save-sync bundle snapshot
d58ddb4f host/save_sync: preserve conflicting cloud saves on local read errors
6c402c40 nvn/pool: close pool-teardown races and check live pool tables
53b6e312 tools/prewarm: import inbox seed lists
8283d634 nvn/upload: suballocate sparse page tables from shared upload block
2caac44f host/fps: recognize Unity NVN vblank timing
6b2111f3 games/010006E0230AC000: add Tales of Eternia Remastered 2.0.0 and 2.1.0 profile (#2985)
4f0693fd games/01000B20117B8000: add Re:ZERO - The Prophecy of the Throne 1.0.0 profile (#1687)
76da975e ci/lint-python: drop resolved patch_nso findings
72948402 nvn/tests: pass the color attachment flag in t_pfv
6f8acd18 host/fs: validate directory paths before lookup
3facc519 games/0100005027A18000: add Graveyard Keeper 2 1.0.5 profile
7801ddc3 games/010049901D704000: add Shin chan: Shiro and the Coal Town 1.0.2 profile (#624)
f59463bc tools/prewarm: import inbox seed lists
108ce101 games/0100A0902789A000: add SpongeBob SquarePants: Titans of the Tide 1.4.0 profile (#719)
e539d8a6 games/0100990011866000: add Aokana - Four Rhythms Across the Blue 1.01 profile (#1372)
46493b0d scripts/build_ipa_from_nsp: reuse package and RomFS sizes in build and survey
1a759cef games/0100C07018CA6000: add Baten Kaitos I & II HD Remaster 1.0.3 profiles (#1948)
b7c47939 host/fs: stream image children in overlay directory handles
f3d215e7 games/0100DCD01525A000: add Persona 3 Portable 1.0.2 profile (#3050)
25440963 games/010069C00401A000: add RIVE: Ultimate Edition 1.22 profile (#3326)
5a6b46e9 game: add Cyberpunk 2077 Switch 2 profile and prewarm list
42cb2855 game: port Night in the Woods 1.0.2
8d938915 games/0100CD4012DCA000: add ROMANCE OF THE THREE KINGDOMS XIV with Power-Up Kit (Asia) 1.1.1 profile (#3451)
54463ed8 host/fs: normalize overlay directory suffix once
689ef7b6 gfx/gl: synchronize ordinary write buffer maps with pending draws
cfdb5e3b game: WarioWare: Get It Together! adds base 1.0.0 profile
8d2f6b57 gfx/nvn,chain: split 4 GiB gmem_map ranges, single-pool 2 MiB hints, and 2-entry raw global cache
c3c786ff host/front: label SDR sRGB and HDR extended linear sRGB (#3454)
92dea66c nvn/pso: reject non-color-renderable colour attachments and drop bad Ocarina seed row (#3462)
24f21771 host/save_sync: honor offline save sync choice
a325ae21 tools/prewarm: import inbox seed lists
c8cb821e game: run Naruto Storm 4 at 60 fps
49998bfe game/minecraft: add Nintendo Switch Edition 1.0.17
ae7a6921 ci/lint-c: remove resolved NVN findings from the baseline
1179da4a nvn/tests: check stderr capture in the depth mode test
b43124a0 nvn/texture: check handle-table lead storage before copying
fff2edee nvn/profiling: distinguish the geometry setup phase
0e1683c0 nvn/pso: build legacy key fixtures from field offsets
6d7682b1 tools/tests: scope the ktgl_zl scanner mock
eeee07a3 tools/jump_solver: type the callee state for pyright
3ec05262 tools/prewarm: import inbox seed lists
3b9eb19b game: port Naruto Storm 4 Road to Boruto to Mac
df26b3b5 packing: keep OpenGL capture lists in shader-only profiles
4d1e1eb5 nvn: validate a sync when installing a new queue fence
5f2147dc game: target 60 fps in Demon Slayer and prewarm the opening fight
92239217 tools/prewarm: import inbox seed lists
5cf95dde gfx/chain: fold exact FPMinMax signed-zero, unordered FP compare, and FTZ checks
ab2712df tools/prewarm: import inbox seed lists
670ac2eb gfx/chain: recover aura buffer-texture fetches through c1 literals
5a81a103 game: STORY OF SEASONS: Grand Bazaar targets 60 fps
5e388b57 game: port STORY OF SEASONS: Grand Bazaar
7c5ad2c4 nvn/texture: track backed sparse mips and reuse uploads
ecc1ecbc host/ngc: report a valid offline content version
b2e803f2 game: port Demon Slayer The Hinokami Chronicles 2
3142c2ac tools/engine_patches, games: cut REDengine 3 48 GiB VA reserve, add US Witcher 3
83493e94 gfx/chain: coalesce same-base raw global loads with 2-page zero-call lookup
d379ceda tools/prewarm: import inbox seed lists
c52ab2d0 nvn/feedback: read tile after ORDER_FRAGMENTS_TILED barriers (#3375)
8f95f178 nvn/present: enable standing-frame drain on the 120 Hz display link
7bc66e5a tools/prewarm: import inbox seed lists
a9fef455 game: port DRAGON BALL FighterZ
25c5566a mac/front: keep variable refresh at 60 and 30 fps on the 120 Hz link (PR #3448)
496b8e6c game: Stray defaults to 60 fps
8955c6bd gfx/nvn: allocate uniform-buffer handle tables in the frame arena (#3446)
e03edbd7 packing/shader_split: read Vector Unit APF packages (#3223)
94318b01 game: port Stray
e68ccb49 tools/prewarm: import inbox seed lists
4041b082 games/0100E870163CA000: add Batman: Arkham Asylum profile (#3338)
249b003d nvn/fstep: probe the hold between when kmin does not fit (#3388)
91da6b21 vulkan/formats: add VK_EXT_4444_formats and GPU conv copies (PR #3443)
7669f465 game: port Love Is All Around 2
c6a187a5 packing/ue3: read compact shader records without stored NVN controls (#3337)
ebf356dc nvn/present: add opt-in dedicated Metal 4 present queue (DM_PRESENT_QUEUE)
dd07f6a3 nvn/present: add queue-wait probes @gpu_q_ms and @pres_q_ms
31cbdf1f host/hid: rejoin a game-split Joy-Con pair via merge, LR mode, or hold (#3425)
c4c5143b gfx/vk: implement all twelve VK_EXT_extended_dynamic_state states
2e0c2b05 gfx/chain: ignore non-element device references in constant_reads
e500dfc3 packing/shader_split: inflate Team Ninja's sized chunked zlib .ZL_ files (#3437)
ec22116a nvn/shaders: reset depth state on device init and key cache by depth
3a177d45 tools/prewarm: import inbox seed lists
25346cb0 nvn/replay: cache per-draw state, pipelines, streams, and arg patches
6cba6201 gfx/nvn: back large sparse 3D textures with 16 KB placement sparse tiles (#3456)
41b4ed95 nvn/alias: flush open pass before choosing uncompressed alias sync source
fe76f31d rewriter/jump_solver: summarize bounded non-escaping callees for stack slots
e26d42ae host/fs: resolve ApplicationId 0 to calling application in save calls
63611f3e nvn/replay: cache per-draw feedback and deferred-update scans
39fdbff9 tools/prewarm: import inbox seed lists
5c841a85 nvn/replay: trim hot-path ARC, lookup, and diagnostic overhead
7ba14f79 gfx/nvn: eliminate bindless pool and view-cache churn across submissions
6ccaca8e nvn/queue: bulk-copy flatten, pool buffers, and trim record overhead
c0fdbda5 gfx/shaders,nvn: specialize out steady-state pool read marks and defer active-RT alias syncs
893f4841 tools/prewarm: import inbox seed lists
b78f3da0 nvn/present: add HDR output (BT.2446 inverse tone map, game's own HDR) (#3216)
ada6bba0 tools/prewarm: import inbox seed lists
9ef8c65e nvn/prewarm: accept _bgv geometry reader pipelines
5cbfbfea tools/prewarm: import inbox seed lists
b635080f packing/nup: add --verify to check every file without writing (PR #1649)
43173db5 gfx/tests: update t_rt_recycle for placed-texture residency
066d2fad gfx/nvn: report double-held textures by pool type in mem_census (#1281)
089c1e5b game/0100DCA0064A6000: guard billboard skeleton lookup in RenderManager::RenderFrame
18a2480a tools/prewarm: import inbox seed lists
d4d5c88b tools/prewarm: commit each inbox import as one batch
b78767c6 game: Hollow Knight: Silksong adds prewarm seeds
b7956986 game: It Takes Two adds prewarm seeds
1c3724f1 game: Assassin's Creed® Ⅲ Remastered adds prewarm seeds
2509b0b8 game: DRAGON BALL XENOVERSE 2 FOR NINTENDO SWITCH adds prewarm seeds
dd6ba39e game: FINAL FANTASY X/X-2 HD Remaster adds prewarm seeds
3612ec07 game: Mario Kart 8 Deluxe adds prewarm seeds
424583b7 game: The Legend of Zelda: Echoes of Wisdom adds prewarm seeds
7071a5ef game/040015100B514001: add prewarm seeds
033501bf game: Minecraft Dungeons II adds prewarm seeds
d73df415 game/0100D2D0190A4000: add prewarm seeds
d184d1e6 game: OCTOPATH TRAVELER II adds prewarm seeds
4c8f7efc game: DARK SOULS: REMASTERED adds prewarm seeds
8ed199c7 game: PRAGMATA adds prewarm seeds
4d89f250 game: Pokémon: Let's Go, Pikachu! adds prewarm seeds
a67695c0 game: Super Smash Bros. Ultimate adds prewarm seeds
4a7a373f game: Donkey Kong Bananza adds prewarm seeds
65043e64 game: Pokémon Legends: Z-A adds prewarm seeds
16a1ccfb game: Donkey Kong Country: Tropical Freeze adds prewarm seeds
6d4be5e4 game: Pokemon Pokopia adds prewarm seeds
bd23a1c5 game: Rhythm Heaven Groove adds prewarm seeds
b0511b41 game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
418d9518 game: Red Dead Redemption adds prewarm seeds
585dd907 game: Orbitals adds prewarm seeds
e9f0e94e game: Nintendo Switch Sports Resort adds prewarm seeds
1670fd26 game: Animal Crossing: New Horizons adds prewarm seeds
69721307 game/0400453019AA8001: add prewarm seeds
a1e04fc6 game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
7358330f game: Super Mario Odyssey adds prewarm seeds
045c179f game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
717e51f0 game: Mario Kart World adds prewarm seeds
82bada1b game: Mario Tennis Fever adds prewarm seeds
de958597 host/switch2: fall back to the console command channel for Joy-Con 2 replacements
03c90315 ci/tests: restore checks after host and shader profile changes
e32e556c tools/tbdr: export budgets without a generated shader map
02d58773 nvn/sparse: preserve boundary fragments when cutting shadows
f36fa59b game: Captain Toad: Treasure Tracker adds prewarm seeds
eaa89abc game/0400453019AA8001: add prewarm seeds
85a76536 game: DARK SOULS: REMASTERED adds prewarm seeds
b020ebe5 game/0100FE701475A000: add prewarm seeds
8222e182 game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
c3a3739e game: Metroid Dread adds prewarm seeds
f437fe7e game: Mario Kart World adds prewarm seeds
150a18c6 game: Donkey Kong Bananza adds prewarm seeds
5b4f2c97 game: The Binding of Isaac: Rebirth adds prewarm seeds
b366830b game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
d377dc9b game: Pokémon Violet adds prewarm seeds
4031aa56 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
89da762c game: Mario Tennis Fever adds prewarm seeds
4666610e gfx/gl: list named block members as active uniforms, add glGetActiveUniformsiv
7d398f7a game: Mario Kart World adds prewarm seeds
c4c63f58 gfx/shaders: cache raw global memory range and delta in shared registers
a8389542 opengl/shaders: drop empty file-scope declarations in GLSL (PR #3415)
fee52827 game: Super Mario 3D World + Bowser's Fury adds prewarm seeds
db159973 game: Super Mario Bros. Wonder adds prewarm seeds
64bf8185 game: OCTOPATH TRAVELER II adds prewarm seeds
93ffd8af game: Super Smash Bros. Ultimate adds prewarm seeds
ed07c3d6 game: Castlevania: Belmont's Curse adds prewarm seeds
be422808 game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
16b2da9b game: Mario Kart World adds prewarm seeds
019ca692 game: Pokemon Pokopia adds prewarm seeds
183c4563 game: Splatoon 2 adds prewarm seeds
fa07c09f games/profiles: generate shader split tables at build time instead of committing them
9657b82c game: Pokémon Scarlet adds prewarm seeds
7a5c0c93 game: The Legend of Zelda: Echoes of Wisdom adds prewarm seeds
cdf8a135 game: DARK SOULS: REMASTERED adds prewarm seeds
dcc90857 game: Kirby and the Forgotten Land adds prewarm seeds
99796d09 game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
44b2912f game: Mario Tennis Fever adds prewarm seeds
a181de9b game: Nintendo Switch Sports Resort adds prewarm seeds
33167173 game: Mario Kart 8 Deluxe adds prewarm seeds
10c5d44c game: Super Mario Odyssey adds prewarm seeds
3c384760 game: Orbitals adds prewarm seeds
e168b5e1 game: Donkey Kong Bananza adds prewarm seeds
3d6b4975 game: Mario Kart World adds prewarm seeds
a29058b6 game: PRAGMATA adds prewarm seeds
564e3194 game: FINAL FANTASY RESONANCE adds prewarm seeds
c79fb4d1 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
9067f3ba game: Pokémon Legends: Arceus adds prewarm seeds
eb3a5732 game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
40df4d9a game: Super Mario Bros. Wonder adds prewarm seeds
a6f301d5 game: Pokémon Legends: Z-A adds prewarm seeds
28d41fc9 nvn/prewarm: stop recording and prewarming standalone S rows
1a54371c gfx/nvn: bring Cyberpunk 2077 to Mac gameplay
46ba619a game: Cuphead adds prewarm seeds
4fbe83b0 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
0431a0e5 game: Outer Wilds adds prewarm seeds
6b0295f0 game: Outer Wilds adds prewarm seeds
04be4be6 game: Donkey Kong Bananza adds prewarm seeds
ebd64498 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
7ba2b149 game: Splatoon 2 adds prewarm seeds
a4e520da tools/prewarm: select shader maps by capture version
21b16f59 tools/prewarm: keep inbox captures with missing shaders
d83dfa64 game: Splatoon 2 boots and renders the Mac aiming tutorial
fab073b1 packing/shaders: read SARC byte order and agl fallback archives
a383253a host/oe: handle the SDK gameplay recording work buffer
4b6150a7 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
7dc4e93b game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
6401094c game: Nintendo Switch Sports Resort adds prewarm seeds
61ba3350 game: Splatoon Raiders adds prewarm seeds
18b8e4a9 game: FINAL FANTASY RESONANCE adds prewarm seeds
b22cac7a game: Mario Kart World adds prewarm seeds
67e108e6 game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
004fce5b game: Assassin's Creed® Ⅲ Remastered adds prewarm seeds
9fd5bbef nvn/tests: widen the depth-plane coordinate before adding
00ef88cd game: Splatoon Raiders adds prewarm seeds
6d5bb921 game: Super Mario Bros. Wonder adds prewarm seeds
66bd371b game: Hyrule Warriors: Age of Calamity adds prewarm seeds
7d1a744e game: Cuphead adds prewarm seeds
0af81b4c game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
b4aa8c1a game: FINAL FANTASY RESONANCE adds prewarm seeds
c5cb0d88 game: Hades II adds prewarm seeds
1c99c126 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
f3efb375 tools/prewarm: import geometry pairs
cdeda510 game: FINAL FANTASY RESONANCE adds prewarm seeds
e9cbda1d game: Hades II adds prewarm seeds
57383897 game: Cuphead adds prewarm seeds
bd1195b5 game: Mario Kart World adds prewarm seeds
d5b3c2d9 game: Orbitals adds prewarm seeds
883bdf0f game: Splatoon Raiders adds prewarm seeds
38bf6f58 game: Super Mario Bros. Wonder adds prewarm seeds
35c3c597 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
946213b3 game: Mario Kart World adds prewarm seeds
b7d6c5bd opengl: add 11 OpenGL 4.5 direct state access entry points
d0ae53a4 packing/shaders: read uncompressed .pkdswitch members (stored == 0)
1a636be9 host/hid: answer six-axis unaltered passthrough
21d90a86 game: Hollow Knight adds prewarm seeds
4ac27258 game: Nintendo Switch Sports Resort adds prewarm seeds
5b39c840 game: Nintendo Switch Sports Resort adds prewarm seeds
305ae18e game: Mario Kart World adds prewarm seeds
6633c785 game: Baba Is You adds prewarm seeds
ca4b4939 game: Hollow Knight: Silksong adds prewarm seeds
732f5019 game: 13 Sentinels: Aegis Rim (Asia) adds prewarm seeds
d59373df game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
9f2b4a28 game: It Takes Two adds prewarm seeds
76f8d312 game: The Legend of Zelda: Echoes of Wisdom adds prewarm seeds
b910e3a9 game: Super Mario Bros. Wonder adds prewarm seeds
aa8658fc game: Assassin's Creed® Ⅲ Remastered adds prewarm seeds
7894f0e2 game: Kirby and the Forgotten Land adds prewarm seeds
9a763d97 game: FINAL FANTASY RESONANCE (Asian release) adds prewarm seeds
7b2344db game: Hades II adds prewarm seeds
e0869bff game: OCTOPATH TRAVELER II adds prewarm seeds
8d212ca7 game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
409d1dd0 game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
89d717a2 game: Mario Kart World adds prewarm seeds
442c4409 game: Pokémon Legends: Z-A adds prewarm seeds
68a8ac49 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
d0122edf game: Thronebreaker: The Witcher Tales adds prewarm seeds
6bc9a5f5 game: Donkey Kong Bananza adds prewarm seeds
84731b37 game: default Thronebreaker to 60 fps
ffe0d357 game: add provisional Thronebreaker 1.0.2 support
b66ac34d game: Nintendo Switch Sports Resort adds prewarm seeds
504a7c62 game: Yoshi and the Mysterious Book adds prewarm seeds
34155e30 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
704ffe5f game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
e644d15e game: Pokémon Legends: Z-A adds prewarm seeds
01e8d3cd tests/nvn: allow 1 or more adopted files in t_pso_stall prebuild check
34a7b06a game: Paper Mario: The Thousand-Year Door adds prewarm seeds
7620c7b9 game: Pokemon Pokopia adds prewarm seeds
99856a4e game: L.A. Noire adds prewarm seeds
624a78a7 game: EA SPORTS FC 27 adds prewarm seeds
87a4f82f game: The Legend of Zelda: Tears of the Kingdom adds prewarm seeds
0a57ea23 game: The Legend of Zelda: Breath of the Wild adds prewarm seeds
e864b1e9 game: Kirby and the Forgotten Land adds prewarm seeds
95a9510c game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
729a1b11 game: Pokémon Legends: Z-A adds prewarm seeds
2bc609e0 game: Mario Kart World adds prewarm seeds
8e38d3e0 game: Star Fox adds prewarm seeds
94d8a054 game: DRAGON BALL XENOVERSE 2 FOR NINTENDO SWITCH adds prewarm seeds
af89c248 game: Fire Emblem: Three Houses adds prewarm seeds
93133c06 game: Yoshi and the Mysterious Book adds prewarm seeds
0e587d88 game: Unicorn Overlord (Asia) adds prewarm seeds
39b27cb2 game: The Legend of Zelda: Link's Awakening adds prewarm seeds
04480507 game: Mario Kart World adds prewarm seeds
263ada68 game: Super Mario Party Jamboree adds prewarm seeds
0735f800 game/0100D2D0190A4000: add prewarm seeds
f5f82f96 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
b1ef1be1 game: Donkey Kong Bananza adds prewarm seeds
9f2282d4 game: Dragon Ball Xenoverse 2 uses native 60 fps timing
5fa41f31 packing/shader_cache: compress compile-cache blobs inline with Zstandard
8eeaf99c game: Minecraft Dungeons II adds prewarm seeds
da83e335 game: FINAL FANTASY XII THE ZODIAC AGE adds prewarm seeds
4d62497c nvn/archive: batch and parallelize pipeline archive writes during prebuild and prepare
8386a7b3 game: Unicorn Overlord adds prewarm seeds
3a515a78 game: The Legend of Zelda: Link's Awakening adds prewarm seeds
c4e3ef3a game: Mario Kart World adds prewarm seeds
ce02afbf game: Donkey Kong Bananza adds prewarm seeds
d67a69af game: port Dragon Ball Xenoverse 2
0adf5bbc gfx/nvn: extend slice merging to MRT/3D targets and add level-grouped replay (PR #3374)
b84f3eb5 game: FINAL FANTASY RESONANCE adds prewarm seeds
9458c06f game: TRIANGLE STRATEGY adds prewarm seeds
fc2a15d0 game: Mario Kart World adds prewarm seeds
8bd55038 game: Donkey Kong Bananza adds prewarm seeds
0eca5ad4 game: Need For Speed™ Hot Pursuit Remastered adds prewarm seeds
389738fa game: ULTRA STREET FIGHTER II: The Final Challengers adds prewarm seeds
291ecbcc game: Nintendo Switch Sports Resort adds prewarm seeds
a2412f2a game/0400453019AA8001: add prewarm seeds
a5c8dc25 game: Unicorn Overlord adds prewarm seeds
6f054c88 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
d3ef1873 game: Super Mario Odyssey adds prewarm seeds
dc9c2374 gfx/nvn: keep render passes across vertex-only barriers and leading-target subsets (PR #3374)
2d0773f4 ci/audio: make the device watchdog test deterministic
def4aca6 nvn/upscaler: draw same-encoding NDSR variants with MetalFX and add DM_UPSCALER=ab (PR #2340, #3399)
fed937db packing/shader_split: decode Yaz0 in batches of whole groups (PR #3295)
a0207da5 game: default Pokémon Shining Pearl to 60 fps
b1c8a98d game: Hyrule Warriors: Definitive Edition adds prewarm seeds
bf3a10ab game: OCTOPATH TRAVELER 0 adds prewarm seeds
b8a4fe2f game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
7e6df4db game: Pokémon Legends: Z-A adds prewarm seeds
80f27491 tools/prewarm: clean up captures with no importable rows
05a37034 game: Pokémon Shining Pearl adds prewarm seeds
77ad2cc7 game: add Pokémon Shining Pearl 1.3.0
72eae304 game: Diablo II: Resurrected adds prewarm seeds
4fd1560b game: Need For Speed™ Hot Pursuit Remastered adds prewarm seeds
41c5c832 game: The Legend of Zelda: Ocarina of Time adds prewarm seeds
a8e2a97e game: Persona 5 Royal adds prewarm seeds
b89fa803 tools/prewarm: delete fully imported inbox captures
c6cfe86b packing/progress: keep shader stage open through tail and report PSO batches (PR #1691)
8b80c5d5 ios/launcher: present cloud-save folder picker directly with fileImporter
7127e74b tools/prewarm: import inbox seed lists
56d34009 game: Ocarina of Time adds more prewarm seeds
91f737e1 game: Pokémon Legends: Z-A adds prewarm seeds
36ae90d7 tools/ue_cvar: find UTF-8 Unreal console-variable names (PR #1200)
cfdae4aa host/input: set GameController player lights on Mac and iOS (#2747)
ab308c96 ci: use the Mac packer source list in the launcher test
715a9403 packing/cra: validate CRA member sizes and bounds before decoding
847f634b packing/extract: fail on an unpatched sparse base HtmlDocument NCA (PR #1769)
c48caaea game: Donkey Kong Bananza adds more prewarm seeds
dc8710ec game: Ocarina of Time adds more prewarm pipelines
5185f824 game: Paper Mario adds more prewarm seeds
42be93bf game: EA SPORTS FC 27 adds prewarm seeds
cfe002da game: Captain Toad adds compatible prewarm seeds
a58c10bb game: Kirby Star Allies adds more prewarm seeds
2dbd223c game: Advance Wars 1+2 adds prewarm seeds
2904b61e docs/env: list DM_PREWARM_UPLOAD_URL in env_switches.tsv
9a211312 host/input: read hidpad_full buttons in controller prompt
1947c0df host/input: open each Mac raw HID pad independently
d2a2a43d game: Mario Kart World adds prewarm seeds from 1.8.0
8cc3a8a3 game: Tears of the Kingdom adds prewarm seeds
074d3f64 game: Paper Mario: The Thousand-Year Door adds prewarm seeds
1a1cab4f game: Kirby Star Allies adds prewarm seeds
748d63f3 game: Pokémon: Let's Go, Eevee! adds prewarm seeds
3659656c game: Pokémon: Let's Go, Pikachu! adds prewarm seeds
50b9b661 games/0400486024DEC000: frame step and dynamic resolution on 1.0.0 (PR #3319)
6896c0c5 gfx/nvn: track dirty writes on cached sparse texture IDs
01134c23 rewriter/jump_solver: track provably local fixed stack slots
dbc26c7f games/0100052004384000: add Axiom Verge 1.0.3 profile (PR #1214)
432a8bd4 packing/mac-app: unify prebake into pso_offline and guard empty PSO dirs
ab8ba46f packing/prewarm: upload changed prewarm lists automatically
c543d65a games/0100EA300DE6E000: add Réussir : Code de la route profile (PR #1000)
38088bd2 game: Pokémon: Let's Go, Eevee! targets 60 fps
afd401e2 games/010055700CEA8000: add SD GUNDAM G GENERATION CROSS RAYS profile (PR #1052)
a7df99f8 chain/spirv: preserve per-location interpolation on indexed fragment inputs (PR #3408)
15f1f15f games/0100CCF012E9A000: add ENDER LILIES profile (PR #1054)
7cf637e1 host/launcher: share defaults resolution across windowed and direct launch paths
a7aea546 games/010065301A2E0000: add Star Ocean: The Second Story R profile (PR #3078)
92ad9996 game: Pokémon: Let's Go, Eevee! runs on the shared host
46a83712 games: migrate 21 Unity profiles from reduced app_pool to stdalloc_cap
ba367c10 games/0100F9600E746000: add ESP Ra.De. Ψ profile (PR #1950)
923ba571 games/010036F01AE9E000: add Pentiment profile (PR #2028)
f7f128a4 gfx/shaders: keep dm_mwa_ballot always_inline and default KK3 off (#3405)
2001c1bf games/010081A00EE62000: add Boomerang Fu profile (PR #2154)
3dbc8295 game/pikachu: target 60 fps with matched timing functions
0fc0fc65 games/010095E018944000: add Atelier Ryza 3 profile (PR #3367)
2b5b41f8 games/0400FF500E34A001: add Xenoblade Chronicles: Definitive Edition Switch 2 profile (PR #3137)
649c6d76 games/0100CF5010FEC000: add Bayonetta Origins profile (PR #2338)
e1fbe474 games/0100354017668000: add A Little to the Left profile (PR #2661)
45cb9ddb games/010025801CEA8000: add stitch. profile (PR #3393)
27f765ad games/01009A9012022000: add Atelier Ryza 2 profile (PR #3366)
ab52234f games/010023301E41C000: add Fate/stay night REMASTERED profile (PR #3161)
1b51e53a games/01002620102C6000: add BioShock 2 Remastered profile (PR #3261)
ab44edab gfx/nvn: invalidate pool tables when registered views retire
e4ac9984 games/010016E004796000: add Bridge Constructor Portal profile (PR #2662)
a56b77d9 game: bring up Pokémon: Let’s Go, Pikachu! 1.0.2
58c30cd3 packing/shaders: preserve commas in source paths
816889e5 gfx/nvn: skip empty direct draws and zero-byte buffer copies before pool lookup (PR #3407)
327f4bcd host/motion: learn and subtract resting gyro bias in passive HID decoders (#3364)
31a528b3 tools/tests: add pool-table STG cases and bind sblen in test_global_memory (PR #3015)
186374d9 host/input: make passive Pro stick probe lazy and drop all-zero IMU blocks (#3364)
e1bcd58c docs/ocarina: record post-8ecae8c41 M1/M2 #2909 follow-ups and bisect plan
c264119c tools/rewriter: track masked ranges on jump-solver roots (PR #3406)
30ffe58b gfx/nvn: avoid recursive g_rmu lock in fam_set_valid
8c7660df games/0400486024DEC000: merge 7,058 prewarm rows from discussion #3291
5cf87e30 gfx/nvn: rate-limit present interval change logs and summarize per 300 frames (PR #2126)
479e440b ios/input: wire Switch 2 Bluetooth controllers on iPhone and iPad (PR #1900)
2daf825b host/time: report the host IANA time zone as device location name (PR #1989)
b2743d11 ci/checks: restore the lint ratchets and tool tests
6c3f27a1 gfx/nvn: reject missing texture-copy objects before pass-dump logging (PR #2158)
2f959ede host/audio: write DM_AUDIO_DUMP per output and unpack DeviceSink PCM
dbfe1d81 host/threads: validate DM_YIELD_BACKOFF and normalize backoff sleep timespec (PR #2231)
e8f9c838 packing/shaders: fingerprint DLC roots separately and require shader tables in cache
85219dd1 tools/regress: cover supplemental GL shaders on mixed NVN+GL builds
fbee0945 opengl: retain bound buffers across deletion and track EGL surfaces
92cc26f0 game/alien-isolation: default to 60 fps
401c7b09 gfx/nvn: scan only addressable texels in stale-float init check
60f0fe50 host/fs: preserve save capacity records in sync and enforce fallback limit
96f1f076 game/alien-isolation: register Switch update 1.1.5
35fea5c2 packing/multi-program: discover and pack sibling programs provisionally
96b0cc32 host/hid: let the right stick drive motion controls on Mac (PR #2968)
6234610c host/offline: answer BLE GATT notification-path and disconnect calls offline (PR #2363)
d3e951d6 packing/dump: read extracted Control NCA metadata and Ounce Acd_1 identity (PR #1562)
5572329f packing/mac: include checkout provenance in Mac app reuse key (PR #2232)
b4d40635 tools/bug_report: read provenance from runtime logs and sibling NSP apps (PR #2453)
396441a9 gfx/nvn: round present viewport size before centring (PR #2295)
e8ac733c ios/build_ipa: fail when sips writes no icon PNG (PR #2448)
e9bcc5f3 gfx/nvn: build MetalFX DLSS scalers synchronously, cache per size, and retire on finalize (PR #3373)
6fd6bba6 packing: honor allow-damaged on matching shader tables (PR #3369)
e257bade games/naruto-storm3: enable native 60 fps
473c90de gfx/nvn: cache last mesh pipeline and run-twin lookup (PR #1847)
10d53249 docs: list DM_NVN_ROP_F16 and DM_SAVE_BACKUPS in env_switches.tsv
45ff56c7 games/naruto-storm3: add Full Burst support
f90ba1de packing/shaders: read Fenrir NSGZ shader records (PR #3236)
1999cbd1 gfx/nvn: wait for successor present on window acquire sync (PR #3372)
1c672bac game: run Naruto Storm Connections at 60 fps
b9d0f832 host/save_sync: keep atomic start-of-session save backups (PR #2455)
1abb838a tools/regress: Make-driven host staging and fixed-function GL mode
bfa8c070 ios/build_ipa: overwrite existing Info.plist stamps with plutil -replace
40767172 ios/tests: share packing fixture setting GFXAPI and GD (PR #3370)
617bb33a tools/packer: target-specific shader stamps, packed GL roots, streamed fingerprints
e65c3577 host/cheats: deliver enabled cheats once per presented guest frame
392f98a1 gfx/vk: honor partial renderArea for clears, discards, and resolves
fa4df544 gfx/nvn: snapshot uncompressed alias writer entries across sync
9a4a3c5f host/fs: reject stale save handles after rollback and scan read-only save mounts live
cea11c7d gfx/nvn: make uncompressed alias bookkeeping incremental (PR #3363)
f56fddeb docs/ocarina: record #2777 M1 Max GPU hang follow-up
d75a2157 gfx/nvn: zero CPU_NO_ACCESS float textures with non-finite initial storage (PR #3140)
de4ca24d packing/unity: support stripped Unity 2017.2 shaders (#2649)
c6842143 tools/romfs: filter NRR and recursive basename globs before building paths
2ffed890 tools/nup: scope memoryviews in Nup.copy to preserve write and decode errors
73d19ea8 tools/ue: stamp complete Unreal decode inputs and verify before publish
d65c0af0 gfx/vk: respect swapchain image ownership and acquire timeouts
7c02b857 host/sf: give duplicate service handles and in-flight requests shared ownership
caa1ab48 docs/ocarina: record #2909 M1/M2 and M5/M6 GPU hang follow-ups
0c932bc9 host/save_sync: propagate getxattr failures when scanning or packing saves
7886d303 host/save_sync: publish conflict cloud backup before rotating
6a02debe host/input: filter mouse collections, unwrap -1..0 axes and read AC Back (PR #3352)
f15dfe46 tools/bug_report: collect macOS GPU fault reports of the host
ff6b20db opengl/shaders: lower variable texel offsets via overloaded GLSL helpers
59fc8445 nvn/shaders: store float colours into 16-bit float targets toward zero (PR #3348)
0834cb6a game: port Xenoblade Chronicles X Switch 2 Edition to Mac
0a554d79 host/nvn: honour fps_hold at 120 fps (PR #3339)
67495b45 game: port Xenoblade Chronicles 2 Switch 2 Edition to Mac
9016bbe5 host/threads: keep wait polls out of clock_wait and include wait target in zero-timeout signature
eed6ffc9 gfx/shaders: match bounded int(cond) word-1 indices in first_store and float_add_msl
5ac4f7ed gfx/nvn: key prebuild and mesh prewarm dedup sets by string/dict instead of NSArray
62bcfd20 packing/shaders: preserve shared cache blobs in library images
5bdc85b1 game: port Naruto Storm Connections to the Mac
b0c7928b host/audio: implement AudioOut flush and port Devil May Cry 3
ef0b5be3 host/input: read unclaimed wired Xbox 360 (XUSB) pads over USB on macOS (PR #2436)
99ae7c6f gfx/nvn: reject invalid GPU completion times (PR #1759)
b680dbb9 host/aoc: deduplicate add-on content entries while scanning (PR #1990)
00904635 nvn/pso: guard Metal cache cleanup by directory identity (PR #2691)
87260183 host/input: read PDP Wired Fight Pad Pro in Switch wired HID layout (PR #3307)
01ee10db host/mii: EditAndUpdateMii answered as the editor closed with no change (PR #3298)
6b352934 packing/shaders: decode nested zstd archive members (PR #1764)
c698ab83 docs/env: add missing DM_MAC_COMPOSITED switch
6cefd10e packing/extract: read the base RomFS when an update's data patch changes nothing (PR #3335)
04fca5c1 host/account: preserve open users across oe::ExecuteProgram (PR #3124)
ea016897 games/dsr: floor 60 fps FXR emitter intervals to 30 Hz
1c83bb5d gfx/nvn: drop finalized pool textures from CPU-write tracking
8ddd5c3f gfx/nvn: sync uncompressed 2D storage aliases on demand (PR #3318)
b89b2fee gfx/shaders: work around Apple Metal divergent ballot and loop-break bugs (PR #2397)
8172902d host/mac: use non-opaque Metal layer in mirrored fullscreen (#1821)
d85b9cb4 gfx/nvn: keep a texture registered when a copy is finalized (PR #3305)
1cfb717b game: port Volcano Princess to Mac and iOS
1e06abd9 gfx/nvn: convert GPU feedback timestamps in integer nanoseconds (PR #1978)
5dcd1f19 gfx/nvn: prune unregistered family serials in fam_set_valid
cde54c16 gfx/nvn: cache compressed resolution-family metadata on treg_t
325b9973 host/fs: read save data sizes from control.nacp and ExtendSaveData (PR #3334)
cfbda8fb host/threads: back off repeated zero-timeout waits as polls (PR #3333)
168e9e78 game: port Iconoclasts to Mac and iOS
3778104b docs/readme: lead Games section with compatibility list
930aa597 gfx/nvn: prune unregistered serials from resolution-family lists (PR #3331)
889ffd6c gfx/nvn: read the pool tables' counts under g_rmu (PR #3330)
5b5504ab host/fs: answer path not found for DeleteFile on a directory (PR #3329)
f9306791 game: target 60 fps in Outer Wilds
7cc6f19f docs/readme: link the community Game Compatibility List
1d6bc765 host/nvn: back GameChat virtual camera with an off-screen NVN window (PR #1323)
2b202936 gfx/nvn: fold pso_pend_kick_budget into pso_pend_kick
3736ce6a game: port Outer Wilds to Mac and iOS
5285c89b tools/regress: remove unused pid_alive and own_tree helpers
fcccbfa7 host/fs: forward IsSaveDataExisting(Uid) to explicit overload
3426bd1f host/save-sync: skip pre-launch save sync report when cloud sync is off
5e55efad host/fs: stream RomFS image directories by cursor instead of snapshotting
1334c97f gfx/nvn: remove obsolete Metal 3 DM_NVN_PASSGPU profiler
a5b00ba1 vulkan/images: track first upload of converted linear images
8a8dfcf6 tools/proc_group: reap sibling process groups on parallel rewrite failure
d1421700 host/save-sync: make cloud replacement conditional under per-title coordination
f529885c tools/npdm: read ACI0 via one bounds-checked section reader
b8e2645a tools/regress: key rewritten module cache on actual inputs and verify products
23cf1ec5 gfx/nvn: report DM_NVN_CPUPROF from replay thread at mtl_sub_commit (PR #1999)
fd5ae4b9 packing/work: honor caller WORK in task-owned scratch folders (PR #1476)
41cf6091 game: target 60 fps in Apollo Justice: Ace Attorney Trilogy
9ae4907a docs: update pipeline look-ahead limits to match 960d203e (PR #1344)
faf91a9d gfx/nvn: skip synthetic # cover padding pairs in prebuild and offline archive
5491ae39 gfx/nvn: specialize shader entry function constants before noting g_fn4
8ecae8c4 gfx/nvn: build Metal 4 mesh pipelines whole to avoid GPU hangs
48c1154d gfx/xlate: write UIMAD.WIDE carry out to uniform predicate (PR #1548)
636218f6 tools/bench: stop host and release lock on SIGTERM and SIGINT (PR #2447)
d144e6e8 games/0100606026F12000: set depth_mode zero and add prewarm seed list (PR #1344)
d24d9206 host/vi: bind frame history entries to nq_worker physical present tickets
95940778 nvn/present: pace covered Mac windows by the host clock (PR #1302)
bb593d1c host/vi: use pacer vsync grid for missing frame-history timestamps (#2339)
4fdfd479 gfx/nvn: raise fence event from post_complete on unsignaled feedback (PR #1409)
5dfc86ae game: port Apollo Justice: Ace Attorney Trilogy to Mac
288803ae packing/regions: make address region verdicts target-aware for Mac-only builds
d83c32ec opengl/shaders: add missing es profile on #version 310/320 (#3292)
551228c9 gfx/nvn, tools: honor acquire sync deadlines, fix movie texture handoff/aliases, zxnb reader table, nx_extract literal opens, and provisional marker reuse
fb3ca11a nvn/present: filter minified presents with a separable tent kernel
a0d1b2f6 nvn/tests: check pool-residency kernel lookup
953e8927 nvn/tests: check movie readback buffer allocation
2746806f packing/profile: type decoder archive scan results
c07a3cc5 chain/split: report invalid PACx LZ4 chunks
4be2de4a chain/split: share the zlib header check across archive readers
ba15f55d game: port XCOM 2 Collection to the Mac
9b2ee6c7 tools/packing: discover decoder-backed archives in DLC for Oodle host (PR #1403)
9e889a86 game: Captain Tsubasa 2 World Fighters defaults to 60 fps
bd3fc779 game: BioShock Remastered plays on the Mac + shadercache.nx reader (PR #3247)
69b618b3 host/threads: enforce Horizon SetThreadActivity and GetThreadContext3 rules
f5c5a823 host/web: end an offline HTML page that calls window.close() (PR #3262)
fb0a0d3b gl/sync: treat a GLsync as a name, not a pointer to read (PR #3282)
557f1954 host/threads: initialize yield and spin settings in svc_thread_main_init (PR #2031)
48bc8536 nvn/shaders: keep missing shader keys for the next partial build (PR #3288)
9f0aa547 nvn: resolve registered textures at pool slot zero (PR #3256)
b6336876 gfx/nvn: copy-on-write pool updates and cross-submission residency checks
2cc4cda2 packing/nup: scope provisional romfs_marker to the packed program
ffb06d60 nvn/textures: stage native-texture movie frames linearly for GPU blit
dcba0ba1 game: Captain Tsubasa 2 World Fighters on Mac
7972b110 packing/extract: preserve literal RomFS archive paths
af9b70ea host/uemalloc: preserve Unreal allocator RTTI
7e7e55fd nvn/rt: retire stalled acquire threads to standard policy (PR #3285)
be38b7da nvn/upscaler: retire evicted MetalFX scalers at their fence and evict LRU
4561f442 host/nvn: borrow shader library file mappings on macOS
e41e8a96 game: port Mortal Kombat 11
ed1cf496 packing/shaders: keep partial builds in the shared cache directory
be172acd nvn/sparse: track buffer-backed textures across run replacements
73150dd9 chain/atomic: keep float atomic adds out of the constant program
01439b0f gfx/nvn: recover interrupted archive captures during offline packaging
549324da host/input: read 8BitDo Ultimate 2 Wireless Bluetooth motion (#2997)
f708540f packing/mac-app: keep existing app icon on in-place rebuild (PR #3148)
2fcf7e8c opengl/shaders: strip legacy precision statements after preprocessing (PR #3269)
1cd57e6a gfx/nvn: add opt-in DM_NVN_ANISO surface-sampler anisotropy floor
2c0682e7 gfx/present: support DM_PICTURE_FIT=fill on Mac
900e11ca host/uemalloc: keep each thread's recently freed small blocks intact (PR #3265)
37512993 host/hid: route JoyDual vibration handles to FullKey and Handheld pads
8e0a772b host/mem: place thread stacks deterministically in the stack region
3f6b304d docs/readme: link the prewarm lists discussion
1f64cee7 game: port Story of Seasons: Friends of Mineral Town
67e67146 host/audren: clear renderer event on Update and remove catch-up queue (PR #3272)
002724b8 game: default Assassin's Creed III Remastered to 60 fps
e148dca9 host/audio: choose surround from the Mac device's speaker layout (PR #3264)
3b882993 nvn/vertex: declare slot 30 stride 32 for absent attributes (PR #3258)
110868ee nvn/queue: a wait on an in-flight write carries the writer's fence (PR #3276)
49aee453 game: add It Takes Two 1.0.3 profile (PR #3101)
fd4d1134 docs: refresh translator line links in the patch index
c2badd9f game: Assassin's Creed III Remastered reaches its Mac opening
5e907fb8 packing/forge: read Scimitar v27 shader archives
12e0a177 nvn/device: read older NVN minor versions from the SDK
f856c78d chain/tools: include vendored Ryujinx sources in xlate_source_sha
ca4ffed4 packing: read Unity shaders in CRI CPK archives
2f0210db chain/spirv: keep nested Else/If blocks for SPIR-V (PR #3253)
3e3e18fd games/010013C00E930000: offer 120 fps for Hollow Knight: Silksong (PR #2479)
7f015ff8 nvn/residency: release committed queue objects under g_res_commit_mu
208b699c ci/lint: fix NVN table growth and test diagnostics
44c5500c host/tests: supply the SDK probe in memory fixtures
c7e74a1f nvn/replay: cache view type and pixel format on treg_t, add bench.py submit metrics
4015ce2c gfx/nvn: keep resolution families compressed with valid-geometry tracking
39123f79 games/0100633007D48000: offer 120 fps for Hollow Knight (PR #2478)
c56ec4d7 host/memstat: add DM_MEMSTAT_WALK=<N> to throttle region walks
0293739d game: Guacamelee! 2 1.0.4 reaches its opening on Mac
2398cf78 gfx/tests: update pso_get callers and dual-source main0_u assertion
973f2d73 nvn/mtl: add opt-in bounded depth-write snapshot copies (DM_NVN_FB_DEPTH_RECT)
685d2aec gfx/nvn: Metal 4 mesh pipeline bases, mesh_pairs.tsv prebuild, and prefetch
61e97458 nvn/latch: gate on GPU deadline and exit on late GPU or skipped ticks
df20cc25 packing/shader_split: parse DrinkBox SHADERS containers (PR #2810)
4f4d23a8 gfx/nvn: read texture serials lock-free in passdump bind logging (PR #3245)
f3cbbd72 game: Shredder's Revenge 1.0.9 runs offline
fe138ad5 game: Oceanhorn 2 defaults to 60 fps
3bcf8213 gfx/tools: read MGFX v10 effects and raw-DEFLATE .zxnb assets (PR #2546)
d58f8a79 packing/uepak: read shared v8 shaders and port Oceanhorn 2
d18b4bc5 ios/tests: define DM_GAME_MEM_ALIAS in DuoHarness fixture
90edd532 ios/menu: accept localized labels for the in-game menu (PR #3057)
6724d64d host/audio_input: select and unmute matched DualSense USB mic
e22fe575 game: record Baba Is You IPA and Mac verification
d2939c1e packing/shaders: report post-compile phases through DMSH_PROGRESS (PR #2684)
410f0c9e gfx/tools: drop clock stamps from c1_full and cb_extent headers (PR #3172)
811091e7 packing/ue3: read wide chunks, small-window zlib, and control-first records (PR #2808)
62f65f70 host/audio: default Mac microphone gain to 1x and guard AUHAL render buffers
3f37dd3d host/album: save nn::album::SaveScreenshot buffers as local PNGs
a694f179 host/memory: default Switch 2 to 128 GB Mac alias and pool limit (PR #3188)
1ac47a87 host/loader: validate linked swforce table at build time (PR #2702)
de5b17e8 game: port Oceanhorn 1.0.1
63bfc863 game: Mario + Rabbids Kingdom Battle defaults to 60 fps
ba82ccb9 nvn, packing/shader_split: validate WriteTexels bounds and parse VFS2 archives (PR #2906)
bf8d4ade host/friends: open the notification queue offline (PR #3224)
bb576f18 game: Mario + Rabbids Sparks of Hope defaults to 60 fps
00f98d5d nvn/images: avoid relocking the registry for buffer writes
90fc507d ios/packing: use the selected Python via DM_PYTHON (PR #3219)
c58270ff tools/tests: type exec namespace in test_nso_match.py
b9a3364d host/nvn: guard edge-snapshot OOM and add crash/VA diagnostics
5205e2bb chain/build: narrow fu before concatenation in finish()
40d4091e mac/launcher: open Advanced settings with a button, not an empty DisclosureGroup (PR #3228)
65b1523b rewriter/spin, host/fpslock: clear decode cache per head; discover Frostbite frame regulator (PR #3234)
7d38c8e0 host/loader: restore iOS-only alias cuts on Mac (PR #3218)
cdd91f0a tools/regress: ignore Metal InstalledDir mount path in toolchain fingerprints (PR #3232)
ef8b25d2 nvn/vertex: supply default W=1.0 for absent attributes (PR #3237)
82cad791 host/fs: release cache storage mount names at Unmount (PR #3217)
0b09b66d nvn/replay: tighten fb_view serial check, pso_get_ return type and docs
019a1f69 game: Donkey Kong Bananza waits for translation on Layer 1400
5ccb82ad nvn/replay: drop per-draw retain/release in the draw helpers
a7821cfe nvn/geometry: set the mesh argument table only for a lone mesh draw
3a7e53d3 nvn/replay: cache same-pass feedback views
e49e4814 nvn/replay: walk only a shader's texture and buffer bindings per draw
c1bd080a nvn/replay: bind only the vertex streams the shader reads
a359f9e6 nvn/replay: look up pool addresses by 64 KB region first
c22289c0 packing/shader_split: unify Ubisoft Anvil and Scimitar forge readers (PR #3238)
15a67252 host/settings: preserve the legacy 15-language list (PR #3235)
38507975 gfx/tests: update t_missing_src1 and test_dmsh_logic for recent blend and build changes
c17a5498 gfx/nvn: defer acquire pacing and present-ticket wait to nvnSyncWait
c25a8670 chain/dual-source: move dual-source blending into main0_u and drop dual_want.tsv (PR #2736)
bd28b4c4 tools/docs_patches: scan game.header_one profile switches
b78d7e8e host/input: read unclaimed USB Xbox One (GIP) controllers on macOS (PR #2666)
ee63b843 packing/profiles: fix registered-update shader coverage and status; register Mario Kart World 1.8.0
e575e812 tools: document DM_NVN_SPARSE_COPY and fix pyright checks
9ad1670b game/010063100B2C2000: add Cytus α profile in handheld Normal mode (PR #2811)
cac1293b host: load exlaunch mod code plugins (PR #3178)
4add5fbb gfx/nvn: adopt newly prebuilt p*.mtl4a archives before frame 0
3e8f1ce5 host/haptics: drive 8BitDo Ultimate 2 Wireless through HID report 0x05 (PR #2763)
be3b8bf8 host/mac: automatic passive HID stick fallback for Switch Pro Controllers
2fc4e70a chain/nvn: pool runtime-selected NVN2 storage images
7153c4fe game/0400A3A01EE4C000: add 14 later-session Pokopia shaders to shader_seen.tsv (PR #1892)
48781edc nvn/chain: sparse misaligned shadows, bounded c[0] storage buffers, and Anvil shader split (PR #3126)
4066c402 game/0400A3A01EE4C000: add 5 Pokopia Pokedex and world shaders to shader_seen.tsv (PR #3171)
85b222bb games/010099801C4FA000: add Peace Walker Master Collection profiles and render-thread sync fix
e8460ebc tools/cheat_anchor: bound .bss by the module's end, not the loaded image
7130d4db host/oe: pick default language from control.nacp when DM_LANG is unset
d9a70339 chain/split: read the shaders of Monolith's DMPA model packages and NDSR packs (PR #3135)
5fc927d5 nvn/fstep: 40 fps in ticks of 1/120 s (Ocarina of Time)
24346dac games/01008CB0156BC000: target 60 fps in Trails into Reverie
3a2a62f7 gfx/nvn: clear relaxed draw-pass barrier state on NVN queue switch
3cf75061 gfx/dmsh: specialize the blend fix-up away when both blend words are 0 (PR #3176)
dc75d1fc host/hid: fix handle metadata and bring up Trails into Reverie
3d186f2b nvn/present: put a retried display link on probation
dbefe889 games/0400486024DEC000: update sead::PerspectiveProjection in place for Vert+ screen shape
610baa4d gfx/shaders: build mesh libraries for every shader variation's geometry pair (PR #3191)
54c602f2 game: BRAVELY DEFAULT II defaults to 60 fps
033793f0 chain/vertex: share dm_vs_body_o with capture entry main0_gs (PR #3186)
1ed3e12a chain/atomics: translate RED.ADD.F16x2, the half-pair atomic add (PR #3200)
184847c5 host/gates: grow the dispatch index during module preload (PR #3121)
8d888054 host/nvn: freeze guest clock and park clock reads during prepare and archive open
12c98ed0 ci/tests: supply Xcode fixture capture-table paths
fbee62f1 ci/tests: account for Ocarina render-scale hooks
9c2ad512 ci/opengl: size uniform readback buffers for matrices
8cc63cc9 packing/shaders: accept mutable NXSH input
65dfeb33 rewriter/layout: preserve read-only jump table offsets
b2d41ac5 host/audren: leave explicit CPU/manual renderers to the game (issue #3212)
1a1d5124 game: port BRAVELY DEFAULT II 1.0.0
388befdf ios/rotation: add Rotation setting (DM_ROTATION) to launcher and in-game menu
f75a85aa opengl/shaders: promote desktop GLSL 1.10-1.30, honor layout(binding) and swizzle, and recover GL capture
3f852b8c ci/coverage: install SPIRV-Tools for Vulkan tests
36c09285 host/haptics: drive Switch Pro Controllers through their HD rumble report (PR #2607)
7ff0aef4 gfx/nvn: publish coherent presentation-time and display-link history snapshots (PR #2194)
acbb26c3 chain/meshstage: spill task payloads past Metal's 16 KB through a device buffer (PR #2264)
58272b4a ci/lint: fix FFT replay and matcher test typing
d08d7da6 gfx/nvn: trim on memory pressure and evict idle spares and uploaded textures
c36551c3 host/front_mac: guard fullscreen mode switches against re-entry and bounces, and settle before display link
ef393b7e games/pragmata: reserve a 40 GiB iOS alias region and note the entitlement on failure
6ef18a1f nvn/fstep: ignore pauses and window switches for hold steps and payback (PR #3174)
3dd1f7a6 gfx/nvn: keep CPU_NO_ACCESS texture pools out of gmem_map and chunk from 256 MB
e3f2d21f chain/shader_lib: clean up partial outputs and stop cleanly on a full drive (PR #2610)
b3d287fe games/0400486024DEC000: support launcher Render scale (DM_RENDER_SCALE)
38a787a0 host/save-sync: ask before sending over a missing cloud save (PR #3197)
e531be81 tools/regress: run each revision's pso_offline.py in its own process (PR #3190)
3c4e06aa game: port Ultra Street Fighter II 1.1.1
9143b6ff nvn: keep shader-code pools out of gmem_map, pre-wire guest files, and pace late 30 fps frames (PR #1971)
5e098c8c rewriter/fft: match job-pool wake-up stub across updates
a95c91f4 game/digimon: select 60 fps in Time Stranger startup
977f5cab host/friends: hook blocked-user availability, no-Uid forms, and cut-object methods
b3e0d8c5 packing/uepak: use raw size for single-block Unreal pak entries
a3d58526 gfx/nvn: verify kernel writability before claiming PG_NONE faults
c12000da games/ocarina: scale dynamic-resolution threshold to target fps (PR #1954)
930e9195 packing/shader_split: read Falcom .pkg/.pka archives and Phyre RYHP GLSLC shaders
b768913f host/streamplay: serve the supported HID feature query (PR #3162)
c5d9c7eb ci/lint: restore the C and Objective-C lint ratchet
fa59a0a7 gfx/nvn: resolve mismatched-size MSAA Downsample and add Time Stranger profile
131bd013 packing/shader_split: read wide MVGL archives and NXVS/NXFS/NXCS containers
22222648 packing/unreal: decode Zstandard pak blocks directly
602ad87d game: FINAL FANTASY VIII Remastered runs on Mac (PR #3139)
17454fc3 rewriter/layout: give module data a 16 KB page of its own (PR #3138)
0cf3a702 nvn/geometry: order deferred updates before mesh-stage buffer use (PR #3120)
da242230 nvn/textures: partition packaged-texture and CPU-written tables by pool
194da5fb nvn/submit: track segment commits with shared event and encode-thread gating
a67583a4 nvn/gw: make running-write tables set-associative and grow sbw
b4588a53 nvn/vconv: index cached index ranges by page for GPU write invalidation
ae7c1023 host/mac: revert fullscreen hard-hide of the menu bar (PR #2850)
a41f0270 host/codec: queue registered video decoder buffers until filled
d294f3a5 rewriter: fix Pikmin 4 cutscene fade timing
cb126758 docs/pragmata: record the iPhone startup and memory results
15f8f6fb docs/ocarina: document the Xcode install fallback
983a9ab2 docs/frame-rate: record fixed-rate fullscreen stutter
74c9fd7c docs/playing: explain Xbox button remapping on Mac
73f23d41 docs: clarify game build and reporting instructions
584b10a9 docs/games: list frame-rate targets and modes
0c39549c docs/nba-2k26: record the player lighting prototype
90dab9b8 docs/rendering: record an iPhone residency commit freeze
6e12b9f8 docs/ocarina: record Saria cutscene GPU hang tests
32ff5eef docs/ocarina: document save fields and live game data
22d84b12 docs: record Ocarina of Time peak-memory diagnosis
f41613f7 packing/shaders: keep registered sources across RomFS files
c8d312c0 docs/ocarina: record base M4 and M1 Max benchmarks
692c8047 docs/games: record Mario Kart World and base M4 Ocarina results
5b315037 docs: list nxnative Easy and record an iPhone archive rejection
6dc27632 chain/mesh: pass subgroup inputs by value (PR #3169)
4cc27d10 ci/tests: update SDK patch and NVN opcode checks
a706ddef docs/ocarina: record debugging and save findings
d0556e77 docs/guides: correct CI Xcode and Pro Controller gyro guidance
930fbff2 nvn/mem: keep sparse memory reports in long sessions
74c9b1fd opengl/framebuffer: honor sRGB conversion on the window
6c50d74e host/svc: release unmapped stack pages (PR #2720)
54569e82 nvn/present: honor an explicit display link at 30 fps (PR #2730)
de348580 nvn/pso: drain autoreleases after each background build (PR #2714)
f76fe0c1 game/factorio: port Factorio 2.0.76
a6c4f687 game: default Hitman Absolution to 60 fps
25ef427e host/gl: implement glGetShaderSource, exact NACP display version, and Fate/hollow ataraxia profile
d69a37c5 opengl/shaders: expose only active default uniforms
806fabe1 host/svc: make native SDK module enumeration work (PR #3023)
656f8844 host/offline: register friend-ID and network Result hooks (PR #3119)
75a588f5 opengl/framebuffer: honor sRGB conversion state (PR #3117)
3e1ada5b nvn/texture: check dimensions before making linear views (PR #2908)
1364b89a host/prepo: report idle transmission offline (PR #2908)
a63ca651 packing/shader_split: read NXSD shader containers (PR #2706)
47578ded game: Ocarina of Time renders taller screens natively (PR #3037)
6b5c177d docs: update the NxNative Launcher links (PR #2994)
ded77fda docs: sort the depth bounds environment switch
5b7dad03 gfx/nvn: depth bounds test on Apple10+ GPUs, for NVN and Vulkan
cddba4e9 game: default South Park to 60 fps
79555b67 nvn/vertex: bind the mapped bytes of indexed draws
e74c3fa7 game: South Park: The Fractured But Whole runs on Mac (PR #843)
c96c45e9 nvn/vertex: bind the mapped bytes a draw reads
294572de docs: list two packing environment switches
9a3eb02e host/audio: make callback bounds and test timing explicit
fdfbaf9d packing/romfs: keep resource staging compatible with Python 3.9
953c5a90 chain/build: make shader output modes explicit
67736c99 game: South Park: The Stick of Truth runs at 60 fps
1487bca8 game: Star Fox prewarms the tutorial ring course
fc09c9bc game: South Park: The Stick of Truth runs on Mac
072cb3fd packing/nup: accept explicit DLC image directories (PR #2905)
f7ae8a3a game: Ocarina of Time increases the alias region to 8 GiB
16608f83 docs: record Kakarot's iPhone playtest
88360118 game: EA SPORTS FC 27 PRMT shaders build without warnings
8b966e2a game: Persona 5 Royal uses near-zero archive depth (PR #2880)
098f76ab game: Star Fox builds its archive for near-zero depth (PR #2882)
246b4b08 game: Donkey Kong Bananza document M4 iPad signing
ae5d8f51 packing/shaders: recover shaders compiled during play (PR #2869)
ff18e88a nvn/texture: retain CPU upload data when it is recorded
33b0cf51 chain/maxwell: implement PRMT byte permutations (PR #3072)
ad0115fa packing/uepak: read untagged Unreal shader archives (PR #3022)
2e6f6fd0 chain/vertex: lower draw-uniform viewport masks (PR #3074)
4381b10c host/hid: expose whole pads as single Joy-Cons (PR #3086)
d7191d83 game: DRAGON BALL Z: KAKAROT support for update 1.70
f9e00f44 mac: start the game activity once
e8ab5f35 host/input: use the Taiko Drum's HID button map (PR #3061)
da63a9ee rewriter/engine: repair Unity 2018 stream buffer wakeups
67ba927a nvn/ctl: retire bufsnap buffers after writing the file (PR #2865)
1f03e2fd nvn/owner: log texture sharing allocation failure (PR #2883)
b061578e nvn/mem: handle vertex cache edge allocation failure (PR #2883)
71a9a829 host/svc: start guest-file watcher after memory setup (PR #2870)
d1d126e3 host/movie: fence deferred video output across Flush (PR #3073)
6d0ee04a nvn/sparse: honor descriptor lifetime in mapping scans (PR #3091)
9b03dee5 game: Nintendo Switch Sports Resort refreshes its shader map
db970cc0 game: Splatoon Raiders refreshes its BAHS shader map
c9b12271 packing/shaders: preserve verified registered duplicate sources
4c278799 vulkan: clarify descriptor generation cache checks
f539b2dc nvn/pso: defer timed archive writes during play (PR #3060)
7d3d893b ios/cloud-saves: balance the selected folder security scope
6aaf73ba packing/shader_split: decode zstd frames in process (PR #3002)
588a5d72 packing/shader_split: share archive probes (PR #3002)
caccf926 chain: compile the Mac shaders in Metal's relaxed math mode
3ec5b785 chain/ampere: preserve runtime per-texel gather offsets (PR #2831)
e30aca5e host/audio: recover from stalls after an output route change
dd19334e opengl: silence unsupported fixed-function disables (PR #2995)
a1a81f7e packing/nup: normalize shifted metadata and validate NACP size
d2fd78b4 gfx/tests: supply shader functions to the pending PSO fixture
18a96b32 mac: keep the menu bar off fullscreen games (PR #2850)
c4f12d24 nvn/residency: retire upload staging off Metal feedback (PR #2868)
6df16dbe nvn/suspend: bound the graphics wait on backgrounding (PR #2864)
8e06d235 nvn/sampler: model the reserved pool slot zero (#3049)
8997e195 ci/checks: fix lint and test failures on main
742e959e packing/nup: prefer the selected build's display version
78bd42b9 host/vi: share Switch 2 display resolution tiers
9df3c09f nvn/compute: keep NDVE running after compiler death (#2920)
f3f73320 packing/nup: preserve selected package display versions
2e86b714 host/audio: stage short AudioOut tails for large callbacks (PR #2989)
040c3ae4 packing/nup: inherit missing update icons from the base game
8c94bd1e host/nvn: release shader library file mappings after loading
75863bdd host/time: avoid false clock changes across restarts (PR #3065)
5588e99d nvn/queue: replay completed submission nodes while copying
99224562 textures: reuse the row copier for sparse tile uploads (PR #3052)
d0824312 nvn/pipeline: reject missing required render functions
fdbb359d host/hid: keep stick diagonals within the Switch radius (PR #3053)
72e81a32 packing/tables: avoid redundant shader scans (PR #3001)
32fe34ef chain/mesh: keep subgroup helpers out of line (PR #3069)
6fc64d8a games/witcher3: add opt-in histogram ordering repair
e59c910a nvn/bind: keep vertex stage when binding non-vertex graphics programs with 0x1f (PR #3055)
2edad182 host/audren: give the audio producer a real-time deadline
ff2d3efe game: add FIFA 23 Legacy Edition profile (PR #1696)
a3e25ed4 nvn/dispatch: skip empty direct grids (PR #1696)
bbacc45c nvn/residency: retain placed texture parents (PR #1696)
81e22cca nvn/views: compose nested view offsets (PR #1696)
c9aceb29 nvn/copy: store compressed IMAGE copies in guest storage
4508f894 host/oe: handle crash-report switches (PR #1696)
cb6eb28b packing/easf: read EA shader archives (PR #1696)
acd6bd02 host/loader: run module initializers dependencies first
fa549e08 nvn/present: complete startup display-link rescue (PR #3004)
74abcae5 games/vanillaware: refresh checked shader representatives
981161a3 game: Pokémon Legends: Arceus refreshes its shader map
34fa4691 host/movie: re-arm deferred video output events
c9ef5e74 game: Sonic Frontiers Definitive Edition refreshes its shader map
c43a1f7a game: FINAL FANTASY XII refreshes its shader map (PR #3016)
3b7580bc game: Pikmin 4 refreshes its shader map (PR #2992)
82367f3f game: Persona 5 Strikers keeps patch labels private (PR #3054)
c075ab26 game: Ocarina of Time refreshes its BAHS shader map (PR #3010)
7ebb76ed game: run Skywalker Saga at 60 fps by default
733ecb83 vulkan/clears: honor partial attachment rectangles
d43d4355 game: Skywalker Saga 1.10.0 plays on the Mac
ce41059a nvn/blend: write source-only float blends directly
d43a3790 nvn/image: bind integer buffer storage through float views
5cd38d39 packing/ttdat: decode DFLT add-on shader members
8a06d255 game: correct Minecraft graphics mode reachability
57174ec5 game: Minecraft records the ForwardPBR capability gate
7b9c59b9 vulkan/shaders: load complete resource tables
f3950c50 packing/sharc: read GIANTS shader archives (PR #1962)
220bbc0e game: Twelve Minutes fits its uncapped allocator (PR #2947)
aae41c11 opengl: compile missing shaders during capture
b526a50b vulkan/shaders: repair RenderDragon bone inputs before translation
ee998ae6 game/sam-max: seed validated opening pipelines
04e3a49b opengl: support legacy GLSL and FNA rendering (PR #1864)
5c198742 rewriter: preserve 32-bit bounds across guard refinement (PR #1864)
c714bb92 engine/telltale: read archives and add provisional Sam & Max profile
66f51684 vulkan: lower passthrough geometry viewport selection
905de42a vulkan: support Minecraft 1.26.62 RenderDragon on Mac
81f8e8ce rewriter: distribute branch hops between reachable patch areas
14f54e4c vulkan: implement ordered replay and compute for Re:ZERO
130ef293 game: L.A. Noire 1.2 runs on the Mac
b95a6b24 nvn/present: wait for the frame producer before screenshots (PR #2805)
80075911 vulkan/tools: detect loader-only games and translate DXC shaders
2149d856 host/irs: match disconnected processor control replies
46c67335 opengl: draw with the legacy fixed pipeline (PR #2805)
92a61243 game: Bloodstained: Ritual of the Night defaults to 60 fps
0ec204f5 game: add the TSUKIHIME 1.0.2 profile
79868f86 host/irs: accept valid processor starts with a disconnected camera
950212b9 nvn/texture: track CPU writes to sparse-layout textures
087faba9 host/irs: validate the clustering camera handle and gain
a018d6a7 game/persona5strikers: select native 60 Hz timing
6c24c65c docs/shaders: record the Bloodstained full split
19c5379d packing/shader_split: read RAGE WAD shader arrays (PR #2861)
2cc128ac host/irs: serve disconnected IR cameras to direct clients
6c554b56 game: add the Persona 5 Strikers 1.0.0 profile
9f4c3c57 game: add Bloodstained: Curse of the Moon 2 1.3.2
cd0cf744 game: add Bloodstained: Curse of the Moon 1.1.1
637f1dfe packing/uepak: read short v8 paks and v1 shader archives
34ace8cc game: default Persona 5 Tactica to 60 fps
8fa1b0c1 game: add the Persona 5 Tactica 1.1.0 profile
e689cb71 game: add the SNES Classics 6.0.0 profile (PR #2165)
09af1a6b ci: make the mock audio route channel count atomic
58e709bc ci: reuse the compiled launcher in Mac app tests
57ecdf85 ci: account for launch QoS clamps in the task-role test
760c7fe8 packing/shaders: validate PACx 403 root table bounds
c70c242d ci: repair host and tool test failures on main
56371f8b game: Resident Evil plays on the Mac (PR #2894)
c931e584 packing/shader_split: read MT Framework ARC v9 / headed SPK (PR #2894)
9f834e41 packing/shader_split: extract TT Games DAT and executable shaders (PR #2785)
f35ebba7 game: add Wonder Switch 2 Edition Program 1 (PR #2957)
d5e6a529 game: run Borderlands at 60 fps by default
8d44bd6a rewriter/catherine: enable the game's 60 fps mode
02614c26 chain: read padded UE3 packages and paired vertex constants
a6aaf66d opengl: implement active attribute queries after linking (PR #2322)
f07b1dba packing/gl: discover managed loaders and standalone shaders (PR #2322)
a67c884f docs/mkw: record v0 duplicate shader control checks
c311523c chain/rewrite: skip impossible guard scan positions (PR #2970)
a4c82979 game: add The Witcher 3 and its REDengine shader cache readers
e0c30043 packing/shader_split: read UbiArt IPK v5 archives (PR #2976)
54e57a7c packing/shaders: refresh Mario Kart World v0 map
b989137a chain/vertex: compile shader variants together (PR #2951)
31fdefeb nvn/upload: bound zero-copy sources per batch on opt-in
1d1c5b4a nvn/clears: fit zero fills in the shared buffer
943a6111 nvn/heaps: cap render-target recycle slack at 4 MiB
93c76c1c nvn/upload: trim completed idle staging on opt-in (PR #1491)
538da5d9 host/threads: keep replay clock out of relative waits (PR #2027)
4815cbbf ios/staging: clone changed resource images on rebuild (PR #2949)
18617ba3 packing/shaders: refresh the Smash Ultimate 13.0.5 map
4b92e232 host/hid: read Npad style under the bind lock (PR #2878)
3d8fc824 ios: apply the saved Metal HUD choice before UIKit (PR #1966)
398fc046 packing/survey: skip AppleDouble NRO sidecars (PR #1667)
ac3fc4d7 packing/mac: preserve shader image names (PR #1790)
51d804cd opengl/tests: compare RGBA32F upload values directly
e22744db tools/fonts: accept TrueType collections as sources (PR #2845)
74d17535 nvn/geometry: check live mesh argument addresses (PR #2938)
ce152fd2 docs/mkw: record driver and vehicle pipeline prewarm
79ac8c89 host/settings: support Polish and Thai (PR #1508)
7dacea9c opengl/textures: unpack 32-bit packed pixels by word (PR #1224)
99074948 docs/mkw: trace the Grand Prix race-entry hitch
985ea6cf ios/input: route lone Joy-Cons through GameController live input
0b5fd602 rewriter: avoid guest stack spills for x18 conditional selects
7493ce8c packing/shaders: refresh Fortune's Weave and Z-A maps (PR #2948)
831b22bb docs/mkw: record cold pipeline rerun on main
c84297cf host/movie: report NV12 keys for the loaded movie SDK (PR #2955)
501df0e2 opengl/textures: expand RED and RG uploads (PR #2955)
5df3dbe8 packing/shaders: reject stray BAHS descriptors (PR #2943)
e7dc2d9a host/account: return cancellation for offline network accounts
8da8081e game: Orbitals packs with the checked first-copy shader map
79f28b06 host/audren: pace burst refills and preserve PCM order (PR #2983)
48f6bd3b nvn/tests: stop swizzle image case when texture setup fails
b83913bc host/codec: forward C Opus calls on C++ decoder objects (PR #2974)
8da15b21 lint/c: clear geometry and haptics ratchet failures
cf4ff071 docs/mkw: record cold pipeline benchmark
736a2ecb chain/gmem: shorten raw load pool checks (PR #1833)
c48a98d5 host/input: select the Steam Link Xbox 360 HID layout (PR #2958)
5012821e nvn/pso: keep texture resolution out of pipeline lookahead
313f226c nvn/tests: use the wait counter in geometry replay
42d02fa8 packing/shaders: refresh Wonder and Mario Tennis Fever maps
5d101030 nvn/mdx: invalidate indirect masks after primitive barriers (PR #2945)
66cd8d8c host/input: restore left in the raw HID hat table (PR #2933)
a3663659 chain/ampere: translate VABSDIFF (PR #2053)
31b537f1 packing/uepak: read version 9 frozen pak indices (PR #2476)
2dacca8d chain/ampere: translate IDP dot products (PR #2052)
3984f5aa nvn/present: clamp early acquire lateness to zero (PR #1041)
c25d4011 host/audio: capture opt-in Mac microphone streams (PR #1822)
c379a903 chain/f2fp: honor packing modifiers (PR #2046)
64a1b8f6 nvn/present: hold queued frames by display link ticks (PR #1045)
6a4e3215 chain/i2f: round 64-bit inputs once (PR #2045)
c22f30a3 chain/rounding: honor directed f32 arithmetic (PR #2051)
3443d482 nvn/mtl: attach only existing residency sets
50bdfe87 chain/minmax: preserve NVIDIA signed-zero ordering
cd8c97e4 nvn/render: track color stores with the draw write mask (PR #2771)
4f4bfb6a nvn/mtl: serialize shared Metal initialization
4df29405 nvn/textures: borrow replay lookup results (PR #1473)
be4c103c chain/ampere: round packed HFMA2 once to half
50bb4ba1 mac: set the default task role for windowless games (PR #2876)
efd1bddd nvn/textures: cache Metal texture conformance per thread (PR #1467)
461a5f9f chain/rewrite: skip source scans that cannot match
a3e5ec1e nvn/texture: use the owning device's GOB order (PR #1257)
083c5e4f chain: promote read-only fragment storage buffers (PR #2889)
391c68f9 chain/ampere: translate HFMA2.MMA and preserve RELU NaNs (PR #2049)
a739027a nvn: continue render passes across independent depth and stencil use
631ceb39 host/threads: notify same-core handoffs when peers block
6212f018 chain/spirv: compare proven uniform bounds by row
eaf327a7 nvn/compute: honor guest barriers for unknown ranges
30d89215 nvn/mtl: merge face-split draws with independent accesses
2a67900b nvn/queue: grow command buffers geometrically
5ca161f2 nvn/pso: normalize NVN2 mesh stages during prewarm
2ddea510 nvn/queue: read replay timing through the pthread port
5916c3b5 nvn/mtl: scan compact binds when merging render slices
e4b0d9b7 packing/extract: reject truncated PFS0 payloads (PR #2122)
f15d6585 nvn: discover raw pointer pools at binding time
376adca5 packing: tolerate optional base lookup failures (PR #2701)
7124b0ad host/movie: recover invalid VideoToolbox sessions (PR #2877)
e27effd5 packing/ipa: resolve entitlement paths from the caller (PR #2698)
0bd40f9f chain/ampere: flush half subnormals for FTZ (PR #2048)
bd072733 chain/spirv-cross: preserve ordered not-equal in MSL (PR #2042)
44661163 mac/input: threshold controller triggers (PR #2504)
fb18e83a chain: mask register SHFL lanes (PR #2044)
e953b5b8 host/haptics: preserve Joy-Con actuator routing (PR #2472)
0afeb5b8 vulkan/clear: interpret values by attachment format (PR #2450)
6dbccfc9 nvn: treat an empty DM_NVN_TSV as off (PR #2733)
3f54c610 host/sf: serve mnpp:app offline (PR #2164)
8f51289d nvn: retain viewport recording origin (PR #1763)
fa2ed14d nvn: publish buffer flushes and preserve API contracts (PR #1285)
1af88aad host/audio: preserve surround across output route changes
607a5329 packing/heap-check: preserve the pool while capping StandardAllocator
a2c731e3 nvn/dirty: preserve first-match range lookups (PR #1227)
c4c1ffda gfx/shaders: keep raw searches inline in final mesh stages
cc7a9df5 host/friends: hook play history key without a Uid (PR #2162)
2925d7af games/dream-buffet: order dependent module initialization
bf93977b nvn: accept small guest command-memory grants (PR #826)
fbf08e7b rewriter: accept NOP padding after pointer tail calls
760ef393 game/ocarina: record GPU hang regression isolation
db07cbde game: Tropical Freeze refreshes stale SNVN shader tables
82c354b0 gfx/shaders: verify representatives and refresh two profiles
23427a7b nvn: order texture uploads after buffer copies (PR #2919)
3fe574df nvn/arena: share submission tails and retire idle blocks (PR #2862)
015fed3a nvn/pipelines: persist demand before background compilation
1db4bcb2 nvn/dlss: preserve alpha through MetalFX (PR #2898)
9bd8bb38 nvn/archive: discard periods after compiler death (PR #2901)
b04c42b0 host/fs: propagate child failures before parent cleanup
42c91e1c host/tests: drive HID timers with synthetic deadlines
2a3c453a ci/opengl: separate hardware rendering from CPU checks
87d3a47a chain/control-flow: preserve constant jump-entry conditions
97a19f21 nvn: express the fill pattern buffer size in KiB
a710f08d tools/abi: include the ray-tracing reflection writer
3f7fd466 nvn/tests: pass pool ownership metadata in feedback fixtures
20b59b6e nvn: bind logic state for typed-output shaders (issue #928)
e99583c9 gfx/shaders: refresh duplicate maps and bound NVN2 stage reads
60896b35 host/friends: accept offline presence (PR #2903)
bb574c70 chain/compute: contain runaway loops and report capped kernels
233e68b8 game: Cozy Land profile with matching pipeline depth (PR #2167)
b3fe7770 nvn: preserve live BUFFER source ordering (issue #2247)
a2b819fd game: track Minecraft Dungeons II account validation (PR #2846)
9e6acda6 host/account: persist users and offer explicit selection (PR #2846)
48808752 host/movie: order AVC output by codec buffer occupancy (PR #2166)
1467219c host/motion: qualify controller gyro reports (PR #1877)
e3230cc1 host/hid: keep vibration capabilities valid before routing (PR #2859)
1073e98b nvn/args: an arena allocation returns its own addresses
f3e53afe game: Donkey Kong Bananza record submission-copy measurement limits
b2e52b37 host/input: verify GameController delivery for virtual pads
0c134641 packing/ios: allow profiles without prewarm seeds (PR #1706)
f67a9e88 nvn: guard private buffer CPU-access fallbacks (PR #2230)
47c210f1 tools/bug_report: preserve redaction across log cuts (PR #2325)
d6585a2d nvn/pool: a patched pool table takes a finished spare of its own and the logged entries, not a whole copy (PR #2663)
19d159c0 chain/rewrite: preserve float-add loop retry flags
854a5967 nvn/tests: fix fixtures rejected by C lint
422ec240 packing/pso: bundle prewarm pipelines in IPAs (PR #2674)
d6bb5894 nvn/timestamps: NVN2 counter reports record nanoseconds
4cda80ea docs/rendering: the cached-view entry's check names DM_NVN_RT_RECLAIM as never on main
1015aedf nvn/latch: keep the drain's early-present rule inside the latch's wait (PR #2757 review)
b7e4b982 docs/env_switches: rows for DM_GL_RENDERPROGS and DM_NVN_UNBIND_DEFER
1b3ff73e docs: measure corrected prediction against current main (PR #2677)
d664d317 nvn/textures: inspect each overlapping alias once (PR #2677)
c3efaa90 host/gs: answer the application GPU scheduling time query
8d62601f nvn/raytracing: run Welcome Tour's native ray modules on Metal
24e007be nvn/pso: admit archives within the task's address space
edc7eff9 nvn/pipelines: wait for archive lookup completion (PR #2770)
9d3a5836 nvn/pipelines: look up predicted bases in background (PR #2677)
44d67fbe nvn/args: preserve GPU addresses across arena rollover (PR #2847)
60284e79 gfx/nvn: the display-link callback latches the present of the acquire it woke (#2648, PR #2757)
be46dc4c host/registration: declare contiguous linker tables (PR #2856)
9d316360 ci/tests: document the CPU graphics target list (PR #2856)
7f62966a host/tests: pass complete SVC register frames (PR #2856)
913fe496 gfx/tests: run t_refl's real-shader cases from inline fixtures
87422462 nvn: decouple handle checks from unbind deferral
6c079578 docs/rendering: document the EGL single-context limit
9537d92f opengl: bind shader resources through argument buffers
d6b5fc1b nvn: continue passes across redundant target unbinds (#2806)
5d54b885 opengl: preserve validation, context ownership and clear semantics
2d601a4d packing: reuse unchanged build inputs safely (PR #2820)
02789106 tools/tests: the solver bounds 1- and 2-entry tables masked before a bit test (#2562)
aca80c31 host/input: read DualShock 4 Bluetooth motion (PR #2087)
b396df3a host/input: handle Nintendo HID protocol and fallback (PR #989)
ba9ce212 gl/shaders: a GLSL ES 1.00 name that later GLSL takes is renamed for the compile and given back in the table rows (#2818, PR #2819)
58ab54a5 gl/loader: extension names by the registry's aliases, EGL's current binding per thread, and the GL calls Fate/hollow ataraxia REMASTERED makes (#2818, PR #2819)
bf1e4edd nvn/blend: bind the blend words under the draw's map (PR #2463, #2329)
d92b54da nvn/tests: validate storage-pair readbacks and compare sample values
5cb0806b host/time: run the SDK's UTC localtime and mktime, not host local time
25cb950e host/nsd: answer the server environment type without the nsd service (PR #1199)
27ae7736 games/typed-outputs: the six profiles' hand-written integer output rows go; main0_u serves those shaders
80ad3e7a nvn/tests: check census capture I/O and close failed captures
9423f7db nvn/tests: check the lazy-clear readback allocation
4619a14d nvn/owner: document the pool index's retained set for clang-tidy
17ab7888 opengl/uniforms: require a buffer before returning its Metal storage
c75f0126 chain/typed-outputs: every pixel shader gets main0_u, typed per target with the alpha test and logic operation in it (#2760, PR #2807)
d1b58260 games/metro-2033-redux: add Metro 2033 Redux's profile and note (PR #2743)
89e00cda nvn/alias: clears, CPU uploads and late-made sides reach a compressed-alias pair's other side
c8744e4f ios: report the game screen's frame rate, so 120 fps can run on ProMotion (PR #2792)
2acc593b nvn/pend: index large queued writes by granule, with no limit on their count (PR #2801)
3d795fec nvn/alias: a compressed texture and its uncompressed alias stay equal through every GPU write (PR #2802)
d941a6dc host/movie: the SDK's own graphics allocator setter runs, native textures need no byte capacity, Flush resets audio history (PR #2798)
c25315f5 nvn/textures: a 4-sample target and the single-sample image over its pool bytes share one heap, whichever is made first (PR #2789)
2da2c145 chain/ldc: a lone LDC immediate is the address; beside a register it stays signed (PR #2800)
3ce43e2a games/ocarina-of-time: held submissions do not raise memory at an area load on the iPhone 17
d8cfcf27 nvn/census: a census with no texture of its own says so, and t_rt_recycle runs the census
fa20b6a1 games/mmlc: add Mega Man Legacy Collection's profile and note, with the audio, GL and shader fixes it needs
8b830abb nvn/census: mem_census retains the textures it reads
13c35e90 nvn/owner: a memory pool's Finalize ends every texture made on its storage, so a texture object finalized after its pool no longer keeps the pool's memory
8950f2ea tools/rewriter: prove jump tables by dataflow over each function (#2562)
84e63860 host/account: GetUserId copies the Uid of any handle, as the SDK does
e6a358f5 gl/textures: GL_TEXTURE_LOD_BIAS is the sampler's lodBias
6dad3406 chain: MSL 3.2 for every shader, so a BAR.SYNC after a MEMBAR is kept
85897523 games/doom3: add DOOM 3's profile and note, with the GL calls and the run-time shader capture it needs
c3afe786 nvn/clears: every pass takes the waiting lazy clears, not only a draw's (PR #2780)
0de2ac2e nvn/vis: draws count for occlusion queries only while a later report can see them (PR #2574)
a0cad7e0 tools/env_switches: enum constants are no switches either
52ca101d packing/nup: pack one program of a Switch 2 Edition NUP, with the others' RomFS beside it (PR #2692)
33c734f6 lint/c: the clang-tidy ratchet passes again: seven new findings fixed, the baseline shrunk to 188
cb994686 gl/textures: upload compressed 2D arrays (PR #2704)
b4b1c8d7 packing/shader_split: read Phyre shaders from split KIT archives (PR #1939)
c8c58e6c chain/pull: pulling libraries read NVN2's attributes 16-31
e5e6b9cb gfx/tests: t_vk_desc watches a plain object for the pipeline's depth-stencil release
4b50e432 games/burnout: add Burnout Paradise Remastered's profile and note
9cc20e64 ci/tests: the CPU-only gfx tests no longer name t_rt_depth_ro
43e816d8 chain: build the raw global lookup's search once per shader (PR #2769)
25b9d2fe packing/shaders: read Bundle 2 version 2's three-block layout (PR #1883)
69e7b11b nvn/vertex: layouts the vertex fetch cannot read draw with their pulling pipeline (PR #1129)
7b586ac6 gfx/tests: t_dlss_scaler passes the bias mask argument, and checks the mask in the scaler's key
d20e9e7e chain: Maxwell ATOM.CAS, and signed displacements of 40-bit global addresses
12778f80 docs/env: DM_OBSOLETE gets its row
83a74d7d nvn/residency: every command buffer names the residency sets, none is attached to a queue (PR #2715)
063fd073 games/ocarina: movie update takes up to three pictures a frame
af286190 games/ocarina: movie player takes two pictures a frame, its frame counts pictures (PR #2456)
6f7e196f chain: retain compute uniform origins for texture handles
75758b94 host/nvn: no two archive captures of one vertex-stage function at once; prebuild puts such pairs back (PR #2758)
74181da8 nvn/stand-in: textures in a sparse pool get stand-ins read through the page table (PR #2477)
89ea16e3 host/os: the guest object map deletes by backward shift, so a key put again keeps one entry (PR #2711)
23790f8d nvn/dlss: pass the game's bias mask to MetalFX as its reactive mask (PR #1904)
7b67bfe0 game: Sid Meier's Civilization VI reaches the Mac map
bc36ee25 packing: read NVBC-wrapped CIVBSF shader records
4e1d7394 nvn: resolve descriptor handles against the execution pools
44b8ab17 chain: preserve both words of buffer texture handles
6229bbd1 packing: another edition's files keep a RomFS marker they hold (PR #1882)
94a09447 gfx/nvn: return stored sampler builder state from five getters (PR #2115)
c91dc47a nvn/fault: name every GPU address below 1 MB the host hands Metal (issue #1289)
f21855e3 packing: one obsolete/ folder for unused build and pipeline archive files
7c8dc0e6 packing: one compile cache file per shader chain version
eb2e27f8 host/audren: serve audren:u for SDK 1, whose renderer is only its client; Rayman Legends: Definitive Edition plays with sound (PR #1540)
40270c08 rewriter/jump: guarded runs proved over control flow; Tied Together's masked tables rewrite (PR #1937)
fb26adfc host/svc: count the host's memory beside the pool when choosing guest files
addbe8d6 host/memstat: start DM_MEMSTAT and DM_THRCPU after the iOS env files
730738e7 packing: key Mac prewarm pipelines on packed shader inputs
b6baa5d2 packing: port Civilization VII on the Mac with CIVBSF shaders
7b5d6310 rewriter/jump: one recognizer for guarded dispatch tails; ULTRA STREET FIGHTER II's main rewrites (PR #2108)
edc07d34 nvn/fstep: one stall is not a rate: the 30-frame average leaves out its longest frame
48ec04dd vulkan/draw: triangle fans drawn as lists, indexed ones converted before each stretch of a pass (PR #2708)
2da518bc game: TUNIC record iOS build and Mac validation
5c3f9052 host/codec: hardware Opus class members bind to the software class's by guest alias (PR #2746)
5facb9cb host/sf: serve notif:a, the reminder alarms, with an empty answer (PR #1974)
5e62b189 game/warhammer-survivors: profile, and oe::SetPerformanceConfiguration(int) hooked (PR #2318)
6336a359 host/oe: EnableStartupLogoDisappearedMessage queues message 95 (PR #1973)
a68978a7 packing: a build that allows damaged files reuses its split and shaders (PR #2683)
0ace41d4 host/hid: touch samples on a 4 ms grid, with a history of 16 (PR #2766)
d7877c50 chain/meshstage: mesh stage memory of 6 KB and more in a leased device slice (PR #2308)
b827a3b9 gfx/tools: tex_census.py counts the TEX LOD clamps and residency predicates the translator drops (issue #2350)
409be941 host/thread: guest thread wakes are signalled after G is released (PR #1466)
fb4da077 nvn/owner: the memory line gives the size and idle age of textures only the sharing table keeps
293b1d4d nvn/fstep: a scene that fits hold 1 is tried there up to 0.95 vsyncs
ad1ee5bf nvn: remove the TBDR mode and other dead switches
aa9e0ff7 game/xcx: run at 60 fps with native engine timing
b32d0bf3 packing: support Xenoblade Chronicles X: Definitive Edition
ae3f1699 nvn/pso: ask Metal whether a run can capture before leaving Metal 4 (PR #2688)
1d8e5feb game/kirby-air-riders: depth_mode zero, so the Mac app's pipeline archive is built for main0_z (PR #2287)
f91979ba packing: free-space checks count what APFS frees on demand (PR #2257)
bac9f821 host/font: shared-font stand-ins sized for the games' font engines
04ba572d chain/nvn: a vertex shader with z = w is drawn with a depth bias past the far value and depth clamping (PR #2199)
0def324d nvn: a feedback draw gets the levels its sampler's clamp reads (PR #1004)
03039baa nvn/resolve: implement tiled downsample commands (PR #2703)
1b24f3d6 nvn: check resource setup and fix analyzer findings in fixtures
815a4980 host/tests: observe polling sleeps without waiting on a frozen clock
049f8e0e packing/shaders: reject malformed NARC layouts with their diagnosis
c365e59f host/font: track and release enlarged engine work buffers (PR #2707)
a44ca5e7 host/pad: original Joy-Cons are read wholly from their HID reports on the Mac
960d203e nvn: the look-ahead admits every later draw's pipeline (PR #1344)
3fabafc8 host/nvn: an ID marked gone releases all its cached views (PR #923)
b2e2fdbf game: run Overcooked at 60 fps
a3b5230f host/pad: original Joy-Cons drive the Mac host as motion input (PR #2594)
b12d2977 game: Overcooked! All You Can Eat runs on Mac
34d86291 host/movie: nn::codec's VP8 and VP9 decoders are made as the movie path makes its own (PR #2198)
e251e168 host/audio: the AudioOutBuffer is the SDK's own 40-byte object, and its descriptor functions run in the sdk (PR #2739)
f8fce3fb game: Divinity: Original Sin 2 defaults to 60 fps
b1ba6570 nvn/fstep: a GPU-slowed probe needs the scene to fit hold 1 (PR #2611)
0e409ed8 gfx/nvn: a record that does not fit claims its position, and a lent segment hangs off the recording's bytes in the block it ran short in
73f6cbbb host/fs: a host error in a save path change refuses the save's next commit (PR #2690)
2e9a7bde game: port FINAL FANTASY VI
b2ae958f gfx/nvn: submissions that end behind running work go to the queue together, each in its own command buffer (PR #2645)
ddcc0f62 game: port FINAL FANTASY V
1fc17bbc nvn/submit: every commit of the submission's command buffer ends through cb_commit
```

Follow docs/agents/07-upstream-maintenance.md before integrating. This workflow never advances integrated_head, bumps releases, signs, installs or merges the PR.
