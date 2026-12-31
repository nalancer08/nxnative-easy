# Pending upstream review

Pinned head: `2b815c3acc72b2463fabd09dd6fe234f3fce6416`.

Manual conflict resolution required. No engine changes are staged in this proposal. Conflicts: .github/workflows/tests.yml, AGENTS.md, LICENSE, README.md, dm/games/040012F028BC2000/patches.py, dm/gfx/nvn/nvn_accel.inc, dm/gfx/nvn/nvn_mtl.m, dm/gfx/tests/t_cpu_tex.m, dm/gfx/tests/t_dispatch_barrier.m, dm/gfx/tests/t_feedback.m, dm/gfx/tests/t_geometry.m, dm/gfx/tests/t_gl_imports.m, dm/gfx/tests/t_pool_chunks.m, dm/gfx/tests/t_pso_prewarm.m, dm/gfx/tests/t_transform_feedback.m, dm/gfx/tests/t_vk_cmds.m, dm/host/Makefile, dm/host/hle_fs.c, dm/host/save_sync.c, dm/host/save_sync.h, dm/host/tests/Makefile, dm/host/tests/t_save_sync.c, dm/host/tests/t_save_sync_metadata.c, dm/ios/Sources/DmGamepad.m, dm/ios/tests/launcher_layout_check.swift, dm/ios/tests/launcher_storage_check.swift, dm/ios/tests/test_launcher_storage.py, dm/mac/Launcher.swift, dm/mac/launcher.c, dm/mac/pack_app.py, dm/tools/lint_c_baseline.tsv, dm/tools/tests/test_ci_toolchain.py, dm/tools/tests/test_nsp_mac_app.py, dm/tools/tests/test_tree_tar.py, dm/tools/tests/test_triage_report.py, docs/agents/symptoms.md, docs/frontends.md, docs/reference/services.md, docs/settings.md, scripts/build_ipa_from_nsp.py

```text
2b815c3ac gfx/nvn: prepare tooling and residency diagnostics for nvn_mtl.m split
648914373 games/040041601D83A000: add Drag x Drive Switch 2 profile
f89d14ef6 gfx/nvn: offload MetalFX DLSS commit and speed up NVN2 arg/prescan paths
cddd8e8ca game: Skul: The Hero Slayer profile and Mac verification
5963866fa game: RAIDEN FIGHTERS REMIX COLLECTION profile and Mac verification
efd836dfc gfx/nvn: release pool buffers after their last fence (#4764)
155bc624b games/0400322024480000: add Virtua Fighter 5 R.E.V.O. World Stage Switch 2 profile
7e2b0d48e opengl: add indexed draw-buffer blend and program binary (PR #4749)
0d28af1eb host/crash: repeat fault location and backtrace at the end of crash dumps
c44f4ffd6 nvn/tests: abort on Metal shader faults in the compressed copy test
a6d34a0d8 tools/prewarm: import inbox seed lists
02ecfc7be gfx/nvn: fold ClearTexture clears, defer unused target switches, and cut replay CPU
14aae4560 gfx/xlate: value-number raw gmem bases and share intra-region lookups
5c583ffc0 gfx/gl: add full ASTC LDR/sRGB formats and GL 3.x capability queries
28ae8bfb8 gfx/chain: preserve exact nested compute loop abort accounting
7933fa7eb host/svc: keep SDK 0 guest block unambiguous and reject 36-bit IPC collisions
0581ea2ab packing/profile_guess: detect plain-text .glsl files for GLSLC capture
4c608b1c8 nvn/texdump: stage live requests safely and clear layers= filter (#4755)
2b1e9efc6 nvn/texraw: skip unreadable textures in frame dumps (#4758)
5a9c7bf9e host/sysprof: trace GPU power controller states on Mac (#4704)
9bd7f3460 fps/dragon: add structural 60 fps mode and enable on Yakuza Kiwami 2
6adad8ef1 nvn/passdump: keep possible reads through texture arrays (#4761)
055ad008b host/hitch: include x26-x28 in guest thread samples (#4757)
ab03d7ca4 nvn/pso: reject extra alpha-to-coverage bits in prewarm rows (#4754)
1153900b3 tools/tbdr: keep stores read through texture aliases (#4759)
07649b18a nvn: use Metal format width for attachment byte counts (PR #4748)
1a1dbbffb games/04007D1024268000: add Yakuza Kiwami 2 Switch 2 profile
7973a32a1 chain/xlate: turn NVN2's inline fragment shader interlock into raster order groups (PR #4741)
a50e6130c nvn/passdump: match mip levels, layers, and planes to Metal stores (#4746)
ff0151bd9 tools/tbdr: distinguish render passes and copy reads in pass dumps (#4739)
678b7ebe1 tools/engine_patches: keep KTGL heap headroom during KIDS read-ahead
832bc7b1f gfx/nvn: snapshot pre-fragment depth self-feedback and cache trst prescans
46b5a3bb2 chain: keep the sparse storage helpers out of line past 400 calls (#4740)
530352efb host/thread: show creation and exit ages in thread dumps (#4747)
fefce0fd7 tools/tests: account for preloaded modules in interface_check test
e46fd6ed4 host/chat: hook GameChat's screen sharing disallow list (#4742)
e33325d86 host/tests: bound priority depression in t_sync_wait query-close (#4744)
ae9510146 nvn/perf: targeted pool/upgrade notes, PRMT folding, SSBO base LICM, r1d unswitch cap
6f110f3c5 games/wolfenstein-youngblood: add profile and IDCL v13 standard header support
e0193a7c5 nvn/texraw: dump the requested mip of a host texture (#4725)
ff6e7d511 nvn/present: report focus when the display link recovers (#4709)
7692974e8 nvn/tests: report a missed two-tick acquire in the latch test (#4735)
85c30fee8 games/010067E01198A000: add Biped (2.0.0) profile (#4530)
587be7bf3 tools/regress: validate local games before setup (#4736)
93cfde347 game: AIRPORT HERO HANEDA ALLSTARS profile (1.0.10)
b310f0379 nvn/texdump: keep each array layer in raw and merged pass captures (#4737)
b5eb82696 nvn/memory: count pending heaps in critical trim drain (PR #4727)
c05bbea57 nvn/passdump: log presented source serial at enqueue (#4734)
8ec84a5a6 nvn/texraw: include the first match and refresh info on each dump (#4733)
17139ee7d nvn/passdump: count replayed texture binds and joined draws once (#4738)
df21d4ea4 host/thread: gate clock-poll back-off behind profile key clock_poll (#4720)
51614d844 nvn/vertex: restore vertex stream after a padded draw (#4732)
2119e4ea1 nvn/tests: check snapshot ordering across coalesced submits (#4728)
e9a25cb05 host/haptics: defer Pro Controller vibration enable until first use (PR #4724)
4d11b5779 games/010086A022444000: declare near = 0 depth mode for BALL x PIT (#4722)
fc6265da6 game: Firewatch 1.0.0 profile
184fbe4c6 gfx/nvn: recycle gmem_map buffers, bound inner loops, hoist 1D pool reads
fa8687a39 gfx/nvn: fix mesh OMAP/ViewportMask, sparse TARGET_BUFFER unmap, and SHADER_CODE pool gmem admission (#4644)
72372c4c3 game: Chants Of Sennaar 1.0.3 profile
019aff00f game: Maestro 1.0.4 profile
a656c80b3 game: AIRPORT HERO Centrair 20TH ANNIVERSARY profile (1.0.7)
94bb0371e tools/prewarm: import inbox seed lists
e608d5d56 games/0100544020572000: shrink Atelier Yumia iOS VA reservation to 15 GiB
3ef157b4b docs/games: update 41 notes that still say their prewarm list is empty (#4700)
9404c516c gfx/mtl: enforce Metal whole writeMask on RGB9E5Float attachments
b0f82c2d9 host/input: map GameController paddles and touchpad clicks (#4705)
41167e449 docs/debugging: distinguish process footprint from Metal residency (#4707)
ae3c16db1 docs/memory: describe NVN upload idle default on smaller devices (#4672)
727dde3c3 games/010052A01E9C0000: add ASTLIBRA Revision GAIDEN profile
209da1545 nvn/mtl: elide unused/covered loads, clean color clears, and hot replay churn
999c946fb games/0100F8D01A06E000: prewarm Chapter 8 battle pipeline (#4666)
7f51c81e5 tools/tests: accept both Git UTC spellings in the triage report (PR #4703)
5e1a5d53c tools/katana: verify wake ownership/receiver and FPS table index dataflow
0d5648bd7 vulkan/pass: draw consecutive passes on the same targets in one encoder (#4698, #1026)
59eddf821 host/tests: add real-thread sync SVC test t_sync (#2301)
067a87086 docs/license: add third-party notices for the native tools (#3479)
6e58530b7 packing/progress: clear stale build estimates between updates
fd7f21648 gfx/nvn: release core on blocking waits, batch pool unreg, widen unused-load scan
ad24ae4e9 packing/progress: keep the byte total and count sibling images when unpacking (#4684)
12314df37 packing/progress: show pair and prewarm counts on Mac builds (#4694)
caad3111b host/tests: avoid busy-machine flakes in t_memstat and t_net_loopback (#4697)
b911b5861 packing/tests: change bundle modes regardless of the umask
3ae8f8d88 tools/regress: let impact run without macOS libproc (#4702)
e70d0d486 tools/usage: include NVN games in offline archive impact (#4701)
17c07de9a nvn/pso: reuse library digests across offline archive keys and batches (#4699)
ccf2b68e2 tools/prewarm: import inbox seed lists
146e99706 gfx/gl: keep texture layers and levels, order pixel buffer copies (#4692)
e090bbceb nvn/shaders: find sibling libraries below a non-ASCII app name (#4695)
0d99f4191 host/ldn: end the connection of a player who stops reading (PR #4696)
b2322aae1 host/web: open an offline page at the anchor its document path names (#4691)
a5ee95873 host/web: close the view of an offline page that failed to load (#4691)
b76e2dd22 vulkan/images: keep the buffer of a converted linear image (#4686)
350ff7494 host/haptics: stop rumble while the Mac window hold stops the game (#4690)
a1a3d1572 games/0100F8D01A06E000: add ASTLIBRA Revision 1.1.0 profile and DxLib GLSL support
5844d67b4 host/input: add HD rumble for twin and silent Switch Pro pads (#4681)
4995ccd8d nvn/tests: finish releasing textures before counting recycled heaps (#4673)
bca832b14 docs/ocarina: record M1 Ultra hardware for historical by-value subgroup run
8d9545cdc tools/lint: isolate make dry runs from ambient MAKEFLAGS (#4671)
68ddc5ac0 games/010086A022444000: add BALL x PIT smoke route to first dive (#4667)
23cbb7212 host: support SDK 0 36-bit address-space layout and HIPC descriptors
0fc1272d5 chain/xlate: traverse OptimizeFloatPatterns dominator tree iteratively (PR #4676)
8a3ad1fb6 nvn/uniforms: keep queued handle updates when partial binding is off
c4a7586f2 rewriter: prevent stale path reuse in Pokémon Sword and Shield
5716d75f8 nvn/tests: end index compaction before checking deferred writes (#4669)
d8aab47ce nvn/tests: keep reflection storage local to each shader
812bd18f5 packing: fall back to matched profile for native RomFS defaults
8be2f3998 games/010055D009F78000: restore Fire Emblem: Three Houses 60 fps default (#4665)
ae8be8fd1 nvn/mtl: coalesce across compute/syncs and trim image and PFV overhead
89b1cfaa4 gfx/nvn: keep live sblen tables on face-split draws
d1587c142 docs/shaders: record M1 Pro verification of coherent global loads (#4581)
e8d3185bf games/04001A3028890000: add Clive Barker's Hellraiser: Revival (Switch 2) profile
1c623e9c0 gfx/nvn: optimize deferred uniform tracking and elide invariant stencil stores
2a5aad5df nvn/feedback: match same-pass feedback across aliased texture serials (#4645)
c2bfd3d84 host/loader: distinguish SDK 0.x from unknown SDK major (#4647)
0705ae2b9 games/0400E5502720C000: add TRUXTON EXTREME (Switch 2) profile
62f70c778 chain/xlate: mark Ampere .STRONG.GPU/.STRONG.SYS storage buffers coherent (#4581)
197eafd65 games/01006F900BF8E000: add Everybody 1-2-Switch! 1.0.1 profile
2ee531538 tools/proc_group: propagate Exception instead of spinning in stop_all
da10a3789 games/01009B500007C000: add ARMS 5.5.1 profile
0c2e1b448 gfx/nvn: shrink sub-viewport passes, elide unused DS loads/clears, and use arena for inline updates
53a9b8175 nvn/pools: keep deferred buffer textures on the buffer pool path (#4644)
364e414de host/vi: hook CreateRecordingLayer and route it off-screen (#4646)
1775b2f32 games/0100D1B006744000: add Crash Bandicoot N. Sane Trilogy 1.0.0 and IGA v12 support
532970aab host/profile: separate profile, title, and program IDs and validate runtime profiles
c55877c6d tools/regress: share shader extraction dependency tracking and validation with packer
181b8055f host/sysprof: sample the Mac's GPU clock, power and limits into a TSV (#1041)
be00613d0 nvn/timing: clear startup counters at the first present (PR #4631)
cd908b3ba game: OCTOPATH TRAVELER 0 ASIA add the 1.0.5 profile (#933)
46ec8ce4c gfx/tests: advance the simulated fence in t_dlss_scaler (PR #4639)
34d4e7c65 nvn/replay: count read-only pool references once in --writes (#4633)
362ba1f2d nvn/sync: count only successful newest-fence waits in wake delay
7c850b08a tools/tbdr: count colour bytes using the attached Metal format (#4635)
311976702 nvn/log: flush frame timings with call counting off
7a3bbac1b nvn/mtl: mirror all layers of a standalone colour clear to guest storage
6661f7ffc chain/xlate: preserve the handle across bindless ULDC.64 loads (PR #4649)
04030c80b opengl: add glClipControl's upper-left origin (#4648)
4a2ca52f1 nvn/memory: include transient buffers in residency reports (#4641)
6a5501da7 tools/regress: keep the prewarm list counts in the prebuild report (#4638)
5c1dd516e games/04008D30269A4000: add SHINOBI: Art of Vengeance (Switch 2) profile
d8470df77 host/threads: show Darwin thread ID in DM_HITCH_DUMP host stacks (#4622)
e2c1792ec nvn/passdump: report the base instance for array draws (#4621)
d02756423 nvn/geometry: report indirect triangle lists under the right reason (#4571)
0ba3c6301 nvn/gpuprof: log submit-thread CPU times and split multi-report timelines
f8afb3176 nvn/pipelines: report the compiler after archive admission (#4623)
243a3c7d2 packing: match loaded modules as a set when reporting derived builds (#4569)
6623313eb tools/prewarm: import inbox seed lists
d46647a1b gfx/tests: use args_dirty_ssbo_reg in t_pool_chunks size=0 SBUFP check
b30f3163e host/applets: keep presses made in an applet from the game (#4592)
b08314e0a nvn/pools: clear read marks on first registration into an empty slot
6961968f2 gfx/nvn: clamp bilinear DLSS fallback samples to input subrectangle (PR #4616)
51e52dd22 packing: survey the version selected for a provisional build
b75004bc1 gfx/tests: bind both shader stages in the large multi-draw fixture (PR #4603)
24a06fb01 tools/regress: match Vulkan reflection rows to their Metal entry points
ad0923370 nvn/texdump: size DM_NVN_SNAPRAW rows from Metal pixel format (#4626)
2ea1b25b2 nvn/pv_mesh: compact sparse index buffers in mesh fallback (PR #4613)
6a924c4c4 tools/prewarm: import inbox seed lists
0c5e9cc42 nvn/shaders: clear and restore ICB and bias-clamp state in look-ahead (PR #4607)
766b3fe97 gfx/nvn: report zero wait for free present-snapshot slots (#4628)
7fa127ca8 mac/input: close the Home quit prompt when its last controller disconnects
030464809 gfx/tests: keep lean shader function in viewport mask fixture (PR #4604)
789d33f08 tools/patches: drop duplicate Unity 6000.0 FMOD OutputStream start
433a1170b nvn/log: mark packaged-texture dirty misses as not checked when DM_NVN_DIRTYCHECK is off (#4597)
d68458dd4 packing/nsp: check the heap again after a boot that stopped early (#4598)
e238f9e64 nvn/mtl: split block-row gsb_temp_dst bands and isolate transient residency set
790c51d64 host/hid: drop presses made before a player is read (PR #4593)
2e5775189 host/arm32: hold a suspended 32-bit game's threads
70faf74e9 host/movie: no late reads of a closed session, no late input after Reset
0348781c1 nvn/pso: trim pipeline archives with layer-writing vertex shaders (#4595)
d03213d2c nvn/pass: guard elided attachment loads and fix pass-end lookahead (PR #4602)
485ce3ec7 host/front: read the keyboard box's texts as UTF-8
715b5fd2e host/swkbd: keep a text cut inside an emoji valid UTF-8
8101b831a nvn/uniform: make short-UBO padding coherent with GPU writers
76d0dcd35 games/0400DBB02626E000: add HOT WHEELS INFINITE RUSH (Switch 2) and fix gsb_temp_dst residency OOM
34f0ad202 gfx/nvn: detach pending AS relocations before in-place source mutation
3c5ae357b nvn/render: preserve attachment loads across uncertain pass boundaries
a2f1deadf rewriter/engine: verify register provenance in id Tech offline BLAS locator
3f64cf7ab gfx/tests: use non-twin overlapping format in t_mem_census
53fcaf7a7 host/hid: check the Joy-Con sensor named by IsSixAxisSensorAtRest
46de73b50 nvn/gpuprof: count each compute dispatch encoded (#4572)
8a11c8722 mac/launcher: lock the Cloud saves row while Play checks the save (#4584)
ac3bd9e03 host/net: round partial milliseconds up in Select (PR #4573)
31410af68 nvn/memory: count free pages once and release the host port (#4562)
ea18e49cd host/nvn: optimize Unreal allocator CPU path and fullscreen stage-in pass load elision
f57c3813e nvn/texture: drop edge snapshots when GPU buffer allocation fails (#4570)
8106f7268 gfx/nvn: share packaged NvPkg across sRGB and linear twins
218c33e02 gfx/present: let finite acquire waits notice a silent display link (#4579)
a5ed44490 host/touch: write Idle after a changed finger count cancels a gesture (#4586)
8a117eb32 host/touch: forget taps made while docked when the mode changes (#4586)
57d777535 packing/gl: keep the capture list when a derived profile refreshes (#4563)
1a27bc2b7 vulkan/queries: size visibility buffer for in-query draws (#4587)
72e95d6d7 gui/game-page: keep what the game saved while the page was open
518ec32ce gfx/gl: end the pass when a framebuffer's attachment changes (#4588)
dc412e2a4 opengl: encode a waiting clear before an upload into its texture (#4589)
faa01801e nvn/geometry: stop dirtying all argument stages after mesh draws
6d5672de4 gfx/nvn: keep the run's count of unfit storage out of prewarm rows (#4583)
03df20a91 gfx/shaders: pack bit-cast floats as unsigned and guard non-finite values in fullscreen_tri
f4889099f host/save-sync: bring the cloud's save in before ExtendSaveData
e72d9a914 gfx/nvn: keep a replaced geometry pipeline alive for its submission
d32d3d7ed games/040010002804A000: add BRIGANDINE ABYSS (Switch 2) profile
44d9d98ce games/01004240237F6000: add Biped 2 2.0.1 profile
e586d8d42 gfx/nvn: GPU-encoded multi-draw ICB, trst prescan, and RT SBT pooling
849f15028 games/010053B0117F8000: add Biped 1.1.0 profile
6e2501af0 games/01005A901EE3E000: add Hyperdimension Neptunia Unlimited 1.03 profile
267142deb games/01006A300BA2C000: add Umineko When They Cry Saku 1.0.3 profile
2b70d1e99 host/movie: signal on release only when unblocking a full output port
e37235323 gfx/shaders: make callable pool rewriting linear in MSL size (PR #4546)
dd35881e8 games/010002401AE94000: add Tiny Thor 1.0.2 profile
839a08190 packing/nsp: key shader split by decoder and profile values (#4556)
84ea3b855 nvn: re-encode captures when binding ends their pass (PR #4559)
fa2218a06 chain/gts: verify high word before unwrapping bindless constant handles
fbb96e592 games/010052002641E000: add Neon Abyss 2 1.0.2 profile
b16caec13 games/totk: share ScreenPicker lifetime fix with Switch 2 Edition (#4558)
a4a3c2372 packing/nup: build a game from separate NUPs and changed-files updates (#4554)
0b677e4f4 packing/ipa: deflate large files in blocks on all cores (#4539)
d529c9275 host/tests: wait for audio playback before simulating a stall
93e331e59 games/0100BAB01113A000: add Neon Abyss 1.0.7 profile
fc44931d1 nvn/rt: port Indiana Jones with RT VFTs, memory fixes, and sparse IB
783a8ad20 gfx/nvn: skip OS-incompatible archives in Metal 4 admission
c29bd1516 host/net: support offline IPv4 loopback TCP and unwrap SDK 21 socket tags (#4557)
975a46b80 games/0100E2D015DEA000: add River City Girls Zero profile and GL unpack/420pack fixes
68fa3b1ce docs/memory: record confirmed 8 GB Neo retest of eeb4d2e2d (#1281)
55bd0d917 tools/prewarm: import inbox seed lists
eeb4d2e2d gfx/nvn: run 0.5 s drawn-over render-target sweep at 75% residency
6beedfd91 nvn/pso: write Mac pipeline archives without their shader bitcode (#4541)
e3e0bac65 gfx/nvn: accelerate nn::ndve movie U-Net with Winograd F(2x2,3x3) (#4545)
c5a2ab3fa ci/tests: compile unrun GPU tests at -O0, cap ccache, install unicorn, and fix flaky tests (#4429)
2e1483f3d packing/shaders: translate shaders in RomFS mod folders (PR #4443)
96aee758b nvn: report the queue usage counters and accept SetComputeEnable (#4547)
467389283 packing/survey: name the largest files of an unknown format
aa829d617 nvn/textures: share IMAGE and CPU-visible resolution families (PR #4548)
febb10b7b packing/gl: capture supplemental GLSL shaders during provisional GLSLC boot
384f7c919 host/audio: capture opt-in iOS and iPadOS microphone streams (#4424)
7dd346af7 packing/nsp: stop before extraction when the selected SDK is older than 27.0
b69bc8a69 gui/builder: add RomFS mod folders to More Options (#4416)
38849ccf4 nvn/shaders: move writable storage replay ranges off NvShader
d7e9b2c7b gfx/nvn: run sb_fits in geometry_finish and verify DMSH_SB_FITS_FC on shader load
e4a14052c nvn/pso: read prewarm rows with legacy sparse=1 as normal draws (#4540)
8422a0673 host/arm32: separate font and movie memory, reuse ended thread memory (#4537)
b5c4430d6 gfx/nvn: end off-g_cb encoders locally without mutating replay-thread state (#4543)
0af1408c5 host/hid: hook GetMouseState(MouseState*, const MouseHandle&) (#4542)
26a805041 nvn/host: fix multi-queue frame regression, add NVN2 push patching, skip unchanged gmem_map rebuilds, and gate busy-GPU pass splits
ea1c51679 nvn/owner: prune idle unheld buffer textures and batch-compact sharing cells (#4523)
8edcc3692 games/0400BB80271AE000: add Dragon's Dogma 2: Dark Arisen (Switch 2) profile
65ef5cb16 gfx/nvn: elide unread/fullscreen loads, index sparse maps, reuse NVN2 arg blocks
a3dc42f1d tools/patches: avoid Python 3.14 memoryview.index in Sword/Shield locator
3348825dc gfx/shaders: wrap discard-before-loop with convergent ops in simd_all (#4513)
76392a5ea games/040078001CCF6000: add STREET FIGHTER 6 (Switch 2) profile and RE Engine SDF layout
db0e6f287 host/hid: keep a split Joy-Con's npad when controllers come and go
b57cc4edc host/movie: end the stream's size and format at Stop, not only at Reset (PR #4521)
650aeb8f4 host/thread: keep another loop's clock wait out of the followed one
11d758e68 opengl: submit a query's open command buffer when it is polled (PR #4535)
1914a0370 host/net: settle a network request asked only by IsNetworkAvailable (PR #4526)
db126e849 nvn/fstep: number presents across windows as Metal does (PR #4522)
61d717018 ios/swkbd: keep OK disabled until text meets minimum length (PR #4519)
b901c01ad host/haptics: end an interruption when the app is active again (PR #4517)
4b23fb177 host/ldn: drop a SyncNetwork that comes after the station's stop (PR #4534)
685b7007d host/aoc: read the DLC folder once when several threads ask
b12e2e950 tests/build: decouple dmsh_chain.h and parallelize host tests
1bc744425 nvn/textures: compute NVN ZCull storage size with Tegra X1 formula
52eda669a gfx/nvn: specialize dm_sb_fits on auxiliary pipelines and hoist mesh function constants
289df28a0 host/movie: configure a decoder under the lock its threads use (PR #4536)
3eb5105d0 nvn/fill: stop keeping a buffer for every new fill value
f3476ae56 vulkan/pass: resolve depth when an interrupted pass draws no more
f88bdde34 host/codec: give an end of stream without a picture the last picture's time
a868b5c00 games/0400B3E026C64000: add SnowRunner (Switch 2) profile and Ounce SDC shader split
67b5e6d21 mac/input: derive Mac focus state and restore it when the quit prompt closes
5d0e6ab6b nvn/ubd: detect deferred-write conflicts by physical backing
f2722025e gfx/nvn: end the pass before a pre-fragment read of its own target
964e92cdc host/audio: quiesce consumer before OutputStream purge and AudioOut flush
cd3a71114 games/040062C02722A000: add Super Meat Boy 3D (Switch 2) profile
bb79c84af host/save-sync: bind sync history to destination and shared app ID
6d4bd4b32 nvn/shaders: compact shader metadata, defer c1 slices, and drop unused argument encoders
4303ffa88 gfx/nvn: unify resource ownership and residency retirement in own_res_t
d9850eefc nvn/draw: check exact backing ranges in mdx_note_update
60b79da0e host/mem: recount stale disk counts before stopping guest-file runs
3bd9d6b9c host/hid: drop unused Joy-Con latches and hold Joy-Cons behind web pages (PR #4499)
0344c4c6d host/save_sync: retire used cloud-save choice across execve and gate on conflicts
29bcd404f chain/tess: compile domain shaders that read no control point
0d283e5cb ios/swkbd: share topmost alert presenter across iOS dialogs (PR #4498)
97ea6e6f0 nvn/pools: mark a texture read through a second pool at its own ID
b4ab33eb1 nvn/pools: give several full-size texture pools their own IDs
1ff02530e nvn/texture: cut a view's layer count to the layers its texture has
386e3e315 tools/ue_malloc: recognize retab/retaa at function ends
e1b788c48 nvn/tests: order t_upload_budget's staging fill before the copy
36cdd2eaf nvn/mtl: prune dead legacy lazy-clear, geo-pack, and idle-feedback paths
64b27423d host/build: load game profiles at runtime with one universal dmhost
50e45f200 nvn/mtl: consolidate open-pass state and deferral hazard boundaries
60ee926e9 gfx/nvn: remove DM_NVN_MTLQ2 second Metal 4 command queue
6a16c02ba tests/pso_offline: default LocalScratch.on_share to --base-jobs 1
194ac8bac games/wolong: add Switch 2 profile and bound shader_split memory
6ad97d093 nvn/mtl: cut GPU/CPU overhead on serial Q2, mip chains, arg patching and wide MRTs
319ec4bdd host/thread: poll a contended lock briefly before sleeping (#4453)
18bb4dbc0 tools/check_ci: speed up pre-push checks and share worktree caches
1897afa1b docs/license: restore d2r-mobile MIT notice and generalize root LICENSE
7a2c6988c nvn/textures: hash the writable edge pages in eight lanes (#4447)
25291e835 host/mac: leave fullscreen and carry state across program execve (#4485)
a79c6b7ac gfx/pso_offline: compile groups of bases in parallel (#4440)
46ca2c91d nvn: find copies made through virtual addresses by their real pages
29f22f3d1 packing/nsp: keep shader split and VK/GL caches for copied images (#4439)
644b10950 ios/tests: keep the launcher check's files in the test's own folder (#4436)
674f126a4 host/hid: follow controller applet single mode in handheld mode (#4444)
21359d703 host/tests: wire test pages via SYS_mlock under ASan and TSan in t_svc_memory
014972749 host/tests: count only the written pages after msync in t_svc_memory (#4456)
33b4e8c9e ios/touch: take swipes that cross the picture's edge (PR #4449)
81dcae170 tools/lint_c: report all compile errors and guard baseline updates (#4442)
2d0487121 host/thread: keep a thread's priority across guest yields (#4445)
46f027ba8 nvn/replay: land deferred mid-pass copies before segment cuts
69d181239 gfx/shaders,nvn: track Ampere UniformRd in BRX and handle unmapped sparse buffer textures
8890cb566 nvn/tests: bring nine GPU tests in line with today's host (#4452)
cf0cbedcb games/unpacking: add profile and expose 4 CPU movie output indices
8d89ce496 nvn/tests: check the Metal objects that seven GPU tests pass on
db81b7bbf nvn/texture: decode only the rectangle ReadTexels asks for (#4433)
cd73c64c8 host/fpslock: search only main's file image for Frostbite
562d9388f nvn/allocator: order cross-queue allocator fallbacks and keep coalescing within pool
39e586258 games/0400CE0025D42000: add EA SPORTS FC 27 (Switch 2) profile
c341bf3aa nvn/draw: key indirect-count masks by index and support signed range strides
144280927 gfx/nvn: search only the other side for a compressed-alias pair (#4455)
2c53cfb8e nvn/replay: check SBUFU addresses against deferred updates (PR #4454)
565c8cbd7 nvn/tex: resolve a texture ID over untracked storage at every lookup
6db828e77 nvn/allocator: gate reuse on real feedback and separate Q1 pool
45c10a737 gfx/translator: fold constant-condition branches and prune unreachable blocks
3e5b0bf36 host/movie: cap CPU video output port to 2 and keep last EOS PTS
a66fe7bbd gfx/tests: update t_global_memory for unified gmem_map and align fmul_fmz_d2 GPU test
c4ad2827e gfx/tex, nvn, vk, gl: multi-layer GPU deswizzle, VK dirty tracking/arena, and GL resource batching
ab709b5b2 host/hid: log SixAxis sensor handles, setup and states under DM_IMU_LOG
b39bfa851 gfx/xlate: native half2 ops, FTZ/NaN elision, and raw STG vector coalescing
31ea80c62 gfx/nvn, dmsh: specialize dm_sb_fits per binding and recognize backed virtual buffers
44edf0918 games/04006E001823C001: add Sonic Racing: CrossWorlds (Switch 2) profile
e58a007a4 game: Hatsune Miku: Project DIVA Mega Mix profile
34d77f177 gfx/tools: optimize meshstage, vertex pull, pvm budget, and short compute loops
7c2e00bca gfx/nvn: keep live g_alias retired buffer textures out of eviction on epoch resets
9dd8ed5ca games/0100C1101EE5A000: add High On Life 1.0.5 profile
63947bbe0 gfx/nvn: pack deferred encode records into word stream with IMP cache
48c400bb7 nvn: order vertex-stage reads after earlier target stores (PR #4426)
5a8368853 nvn: cut bindless replay overhead
32ded3d2c gfx/nvn: add VA directory for dirty tracking, streamline queue submit, and fuse mdx compute
b199ddb26 gfx/nvn: vectorize prim_restart, tessellation, and fgwarp Metal kernels
b0ce0a639 host: guard gate fpcr/fpsr writes, fix now_ns init race, and hash wait buckets
82e088e95 gfx/nvn: isolate upload encoder end state and fix store, clear, and bounds bugs
94043e4b3 nvn/sync: fail SyncWait on unsubmitted CommandBufferFenceSync
413f3eaab host/tests: wire pages and isolate bss dirty checks in t_svc_memory
8de324f5f games/0400410024C4E000: add High On Life 2 (Switch 2) profile
baa6e3869 host/mac: bind modal alerts to the game window's Space via child window
3c9561b38 host/arm32: fix HLE slot publish race, float/double return ABI, and UB
638f9fa22 packing/survey: stop asking for Unreal and Unity shaders the split reads
9cdb33734 gfx/nvn: fix lazy-clear storage hazards, pending clear order, and rt_dims
aa25ab150 nvn/primitives: expand quad strips into triangle lists
3065f4422 gfx/nvn: require full texture coverage before skipping sparse segments in gmem_map
d6b14c7b2 gfx/nvn: spare active ghosts, finalized grace, and same-heap siblings on takeover
fd590c60e host/rewriter: unlock Katana 20-byte FPS table mode and fix worker wake race
a85471e5d nvn/textures: leave compressible padding out of upload tracking
39a9369e0 gfx/nvn: run Q2 segment waits on REC_CMT_SEG cuts and post-present boundary
d9d00c02a tools/prewarm: import inbox seed lists
e32a81080 games/0400617024E42000: add DYNASTY WARRIORS: ORIGINS (Switch 2) profile
a8980282b gfx/nvn: cache Q2 texture hazard keys and read generation on treg_t
7fd6c287f mac/pack_app: hide staging directories so Dock stacks see .app bundles
ab0365ed7 host/memory: skip unneeded mincore walks and chunk guest-file scans
9fdca32d9 games/sword-shield: fix 60 fps battle, text, and input timing structurally
0acd77981 ios/pack: stamp DMTitleID from the profile's title_id
7618987a2 host/mac: open applet alerts on the game's display (PR #4390)
bc9e01ffc packing/nsp: use the prewarm list of the title being packed
9d690d052 packing/jit: show the captures left out of the JIT image (PR #4392)
df72d07d8 host/jit: give each nn::jit capture session its own number
1dbb4c4ad gfx/nvn: make RED_ONCE counters atomic and resolve duplicate keys
ed7b0df85 scripts/regress: include effective DLC identity in baseline context
df68ae5ef gfx/tools: verify split Metal cache reads before publishing
11bc628b3 nvn/tests: keep dirty-index sparse tiles in disjoint 64 KiB blocks
7659b1464 tools/regress: run GL and Vulkan shader discovery in the selected revision
f9a072ab9 nvn/textures: align compressible block-linear textures to 64 KiB
1b2011533 games/01002D601ADBA000: add RAIDOU Remastered Switch profile
d5816c764 games/transistor: add profile and host clock-poll back-off
7c32194db games/sword-shield: fix 60 fps cutscene timing and material atlas flicker
31a9f7e49 nvn/hazard: keep any number of wide GPU writes as ranges
985ac89b6 nvn/queue: publish the other queue's writes a fence waited for (PR #4398)
ddc3812fe gui/tests: write the stop test's markers whole and end its game
fc6affcce games/0100A9B0187CA000: add ANONYMOUS;CODE profile
5aec7da30 nvn: bind UBOs via state_bind_ubo in t_sbw and t_htab_update
f626a0194 games/0400F65024266000: add Yakuza Kiwami Switch 2 profile
f2eca650f nvn: reset per-submission write tables in mtl_sub_commit
20dcd3413 tools/prewarm: import inbox seed lists
8e7f18784 nvn/tex: sync self-published serial notes in tex_by_id_ref
aaeb58f38 games/040097F018538001: add DAVE THE DIVER Switch 2 profile
28fb2aad9 nvn: grow gsb_hold as sorted merged ranges instead of holding all
4ceb4384a nvn: add replay fast paths for format, hmap, sparse, pools, and checks
0eb024554 gfx/nvn: clamp unsupported multisample counts to GPU max (#4370)
ea11b3856 games/04003FB022F4E000: add RAIDOU Remastered Switch 2 profile
da92e9ce1 dmsh/rewrite: extend sb_fits to helper-function storage buffer parameters (#4338)
02f811e3f gfx/nvn: bound ad_note, ad_pass, and pass setup to attached RT slot mask (#4363)
5daf248f7 games/0100E98006F22000: register Bad North 2.00
d8d30025b nvn/queue: preserve uniform-update fences across barriers under MTLQ2
0fb0fbcd0 host/save_sync: unlock save store and cloud locks before close and execve (#4367)
f731b3638 gfx/nvn: keep overhanging last 2D row of buffer textures
1ba89449b games/0400C3F0272EE000: add Starsand Island 1.0.0.15234.219951 and nvnDeviceGetFlags
8a723e70f engine/ktgl: share the Atelier Lydie & Suelle boot dialog fix (#4138)
2c7ace234 tools/engine_patches: fail closed on SMO initSystem and scene stores
fc69f7ffb games/0100F2C0115B6000: validate ScreenPicker register ownership at each load
2e11b2fa5 tools/engine_patches: match Unity 2018.1 ThreadedStreamBuffer handshake
2f0c84a9a vk/tools: share Vulkan shader-content digest with vk_shaders
42cb82cb9 gfx/nvn: keep used vertex stream mask 0 when rf is null
7a54c2f30 host/input: pin partial Switch Pro sticks and override static GC motion (#4372)
0e1eb3e63 tools/prewarm: import inbox seed lists
57c74120b gfx/nvn: bind mapped pool tail for GPU-indexed and indirect vertex streams
a18278a60 games/0100000000010000: share opening InitSystem serialization patch
913f7ca49 gfx/nvn: drain critical trims and evict live overwritten IMAGE targets
9a48cb90a gfx/nvn: preserve cross-queue sync needs and fix GPU event latch
55a33d851 games/0400000000010000: serialize InitSystem before opening scene init
39162f35c nvn: accelerate replay pool lookup, arg patching and vis scans (PR #4357)
27da19462 gfx/xlate: revert constant-mask SHFL lowering (#4366)
a04b5d0a9 gfx/tests: stabilize sustained 93% budget trim check in t_sparse_seg
f7cc232ce gfx/xlate: lower constant-mask SHFL to native subgroup shuffles (#4366)
a7d528c76 gfx/nvn, dmsh: unified 2-level gmem_map directory and loop hoisting
1ac400bca chain/early-z: keep colour-writing pixel killers late on depth-writing draws
a21b7ed2f gfx/nvn: honor view format overrides in CopyTextureToTexture
78b114e6d host/web: hook nn::web::ShowOfflineHtmlPageGen0
b51de5c66 games/010067300E024000: register Super Mega Baseball 3 1.8.0
d22f8e1bf games/0100C1800A9B6000: register GO VACATION 1.0.0
eda38e796 games/0100B04026946000: add Chained Beasts profile and POSIX socket/errno fix
71acee9c0 nvn: bound wide pend_last probes and preserve ubo_read cache (PR #4340)
92e8db3f7 nvn: lower gw_commit wide cutoff and coalesce spans (PR #4364)
5fb0457cd nvn/sparse: selectively invalidate sparse image-pool entries (PR #4337)
8968ed932 games/0400B7A02454A000: register Fallout 4 Anniversary Edition 1.11.290.0
8f31c8421 gfx/nvn: second Metal 4 command queue for async compute (DM_NVN_MTLQ2)
7ce52bbc0 host/thread: fix 20 us sleep dead-zone and 4-slot yield backoff
ce7691906 game: Tears of the Kingdom 1.5.0 frame step and Ultrahand crash fix
d2f8178c3 games/tinykin: add profile for 0100A73016576000 (1.1.1, 60 fps)
498cb0094 game: There Is No Game: Wrong Dimension 1.0.4
b3414a49b games/010013401ABDC000: register The Cosmic Wheel Sisterhood 1.1.1
98ef88f5f games/0100BC2004FF4000: register Owlboy 1.0.5 and read XNZ effects
2c959ba61 game: Enter the Gungeon 2.1.92 for Switch
b7eabb961 game: Exit the Gungeon 2.1.3
93c0013e0 games/0100DC300AC78000: register The Messenger 2.0.3
e0896d2bc nvn/tests: bind depth targets in feedback tests (PR #4344)
0c679a982 docs: require clear switch defaults and raise AGENTS.md limit
e38cf0ce6 nvn/memory: advance probe timestamp only after GPU fence completes
be6d9675e gfx/nvn: prepare lazy aliases and RT mirrors before hoisted tessellation captures
f5dbd5b7e totk/patches: verify full ScreenPicker readback layout and stride chain
44c65fab2 games/30xx: add profile for 010059B017F9E000 (1.3.6, 60 fps)
a93b3b248 gfx/nvn: record ReadTexels write fence on blit texture copies
85304c10e nvn/pass: check storage buffers and GMEM in non-bindless draws
292b50bf3 tools/patches: pass Monolith setter GOT offsets to camera stubs
6833ba601 gui/saves: reject symbolic links in save backups
641ed378f games/velocity-2x: add profile for 010002800B818000 (1.0.10, 60 fps)
1e8feb895 gfx/chain: make shader interval bounds overflow- and narrowing-safe
74cb33477 games/bustafellows: add profile for 0100A9101418C000 (1.0.3, 60 fps)
07046fe0f gfx/nvn: refuse compute hoisting during active transform feedback
7555ea309 gfx/nvn: read g_sub_open before g_fence in mtl_active_fence
e7347b97e gfx/vk: guard unsupported indirect geometry draws
bff892b41 games/bustafellows-season2: add profile for 0100F6F0207CC000 (1.0.3, 60 fps)
1db755600 games/grindstone: add profile for 0100538012496000 (1.1.35, 60 fps)
f924e9295 gfx/nvn: evict overwritten render targets under residency pressure
b3a8868f2 totk/patches: fix ScreenPicker skip_frames off-by-one and scrub readback slots
3bb518f05 host/net: require SetLocalNetworkMode for nifm availability in LAN mode
471f1a0c7 games/zenonia-1: add profile for 01006BE029808000 (1.1.1, 60 fps)
f35e4c895 games/cities-skylines: add profile for 0100D8800B87C000 (1.0.3.37670, 60 fps)
4a90cf72a tools/prewarm: import inbox seed lists
e8c93b170 gfx/nvn: per-texture ReadTexels write fences and tessellation run hoisting
0f7310dce games/katamari-damacy-reroll: add profile for 0100D7000C2C6000 (1.2, 60 fps)
dc670d354 game: add The Binding of Isaac: Afterbirth+ (010021C000B6A000) 1.7.17 profile
7b3895d03 tools/prewarm: import inbox seed lists
c115fec7c tools/prewarm: delta-compress multi-manifest pushes
03ef9bb23 tools/prewarm: import inbox seed lists
8b34749a1 docs/frame-rate: note Utility QoS clamp in background Mac runs (#3351)
b7324a23a game: Inscryption (010027F017B12000) 1.34.0 profile at 60 fps
6adacc9cc game: add Kentucky Route Zero: TV Edition profile
6002891ed packing/shader_split: scan large files in one chunked pass via mmap
dc7bcb6d6 game: OlliOlli World (0100C5D01128E000) 1.3.1b profile and note
be37e50e2 game: LEGO Horizon Adventures 1.4.0 profile at 60 fps
1fb8384b7 gfx/shaders: lower untyped static TXQ slots to per-slot descriptor metadata (#4313)
98e313f7f packing/survey: name Unity 5.5/5.6, Unity 6 and patch releases
c9529408c game: add THEATRHYTHM FINAL BAR LINE profile
9f8644a4b games/0100E0A01DD20000: add iPhone 17 Pro Max testing notes (PR #4324)
046817e32 gfx/nvn: continue render passes across depth-only transitions
e5eb05748 ios/front: add in-game Quit Game delivering MSG_EXIT while exit-locked
99e974be6 nvn/pso: compile and archive non-pulling Metal 4 render pipelines whole
2d7e4d5e3 nvn/pass: narrow bindless-buffer splits in draw_samples_rt (PR #4318)
b66379a3c gl/games: port Space Marshals 2 (0100BDA014578000)
8b62991de gfx/tests: clear has_layout on unwritten COMPRESSIBLE target in t_pool_chunks
54f7b9011 gfx/nvn: eagerly upload mapped single-level sparse bindless textures
4e4d06cd1 nvn/pass: hoist compute across shader-cache barriers (PR #4311)
8082699f8 nvn/args: patch bindless-UBO shaders and cache ubo_read bases (PR #4297)
99250a1ac games/0100E1400BA96000: port Darksiders Warmastered Edition
9bfceb43f vk/games: port Space Marshals 3 (0100FC10159EC000)
f80809f12 gfx/nvn: keep owner-held retired views out of bindless pool trans lists
622a846cf ci/tools: cover gfx .inc files in lint-c and dm/mac + C++ in host scans
916d7ed7f docs/settings: note separate users for LAN play
decb7e095 ci/docs: align GUI scope in CONTRIBUTING and run GUI tests on PRs
89395cc30 gfx/nvn: fix mdx pass splits, ghost-evict resurrection, and edge-page reuploads
fd9acd719 tools/tree-tar: lock across pack_quiet checks and prevent archive clobbering
355c6cefc gui/queue: enforce running-app guard uniformly for builder and rebuild jobs
62c68eb7e packing/progress: report render and compute pipeline batches separately (#4237)
b20286ea6 host/svc: mark unimplemented SVC placeholder log lines as [RED]
5ef05972e tools/cheat_anchor: support once = true on code entries (#2023)
59544aa22 packing/unityfs: support stripped Unity 2019.2 shaders (#4239)
311046a29 host/input: recover a Switch Pro stick that goes silent after working (#4303)
34c6f9b7f tools/build: suppress CCACHE during Make dry-run source discovery
b9c4a9a8f gfx/vk: fix OpUGreaterThanEqual and OutputLinesEXT constants in vk_geom
a8670bf74 host/save-sync: schedule sender by per-slot quiet deadline and urgent round-robin
486d4ee7a host/movie: roll back libvpx VP9 row-MT allocations on OOM
9391ced51 gfx/tests: initialize synthetic windows through nvnWindowInitialize
90b34ffce gui/runner: serialize pipe EOF drain and FIFO main-actor event delivery
85c916c35 game: Darksiders III 1.0.1 profile at 60 fps and Oodle pak shader archives
cc2f8af48 gfx/nvn: resolve combined program after geometry lookahead state restore
3721b61cc games/040023502410A000: port Cronos: The New Dawn (v655360)
14cfb0372 gfx/vk: raise g_ev.signaledValue on failed Metal command buffers
c24630706 game: Darksiders II Deathinitive Edition 1.0.0 profile at 60 fps
26f4b039f gfx/gl: retain texture, sampler, and renderbuffer objects per context binding
591afaad8 tools/prewarm: import inbox seed lists
2225ab8eb tools/bench: isolate host-owned save, temp, and PSO state under run/state
1cfd04997 tools/rewriter: add Snowdrop luminance histogram clear barrier
eb82e285f tools/pack: track C++, SPIRV-Cross, and header bytes in Mac host cache
34487b961 host/fpslock: add structural CryEngine 60 fps support for Kingdom Come: Deliverance
a290a3363 tools/usage: fix profile glob, scoped fallback suppression, and unmapped status
b8c80bf9c front/user-select: read nicknames as UTF-8 in the user picker
6e374962a tools/regress: derive rewriter cache inputs and strip ambient DM_EXEFS_PATCHES
850de42ed host/jit: preserve multi-session play captures and stamp handling
8bd608faa gfx/nvn: select oldest active swap chain image on acquire (PR #4290)
da7b330fa tools/regress: track transitive VK and GL shader helpers in chain keys
14b572014 tools/shader_cache: skip and drop corrupt stale cache generations during pruning
42245566f ios/tv: disable overscan compensation on external displays
7ccffa753 nvn/uniform: bound page filter probes and decouple guest bitmap
719050e22 host/account: auto-select eligible user in non-interactive runs
d2ea0e6bb ios/boot: accept any *.img in Documents for builds with romfs.id
f1f3af7f1 gfx/nvn: fix cross-submission GPU write, shadow writeback, and bindless COMPRESSIBLE coherence
734849b43 games/0100650018FE0000: port Kingdom Come: Deliverance - Royal Edition 1.9.6H
1edad367a nvn/sparse: index dirty physical blocks and use os_unfair_lock for shared locks
67f11afa6 host/ec: succeed ShopServiceAccessor::Initialize offline and complete lifecycle (#4280)
18c301ca8 tools/rewriter: scale BF2 simulation, SceneView, events and Tiger! Tiger! for 60 fps
8be2d719f nvn/owner: index pool-finalize tables and use os_unfair_lock for g_smu
f6a8b4f79 gfx/nvn: fix bindless sparse-write, b2b_flush, and edge-page coherence
dc860a5eb packing/shader_split: read directory-first UbiArt IPK v5 effects
38aee8ea7 host/mac: map trackpad pinch to a two-finger touch pinch
5f25304a0 tools/regress: report progress during builds, prebuilds, and runs
c22254f92 tools/regress: require Python interpreter and script boundaries for HEAVY_PY
33ba9ee64 games/totk: complete Ultrahand/Recall screen-pick finalization fix (#4232, #2155)
bd596f296 tools/prewarm: import inbox seed lists
1de6f8f48 gfx/nvn: inherit completed fence for nested deferred releases
a53289ad5 nvn: fix REACH_SPAN cache hits and mid-pass mdx invalidation
532a79456 game: port RichMan11 1.0.7 and skip H.264 EOS NAL units
51e3893a9 gfx/nvn: skip pinned retired slots in nvn_dirty_add_range and log exec lock status
0d5129fb3 gfx/nvn: check both ends of sparse index buffer ranges (#4274)
94a35a617 game: RichMan 10 profile, XOR UnityFS bundles, and Mac verification
4c651991d gfx/vin: avoid rescanning vertex shaders for each float4 input (#4267)
5df832123 gfx/nvn: cover integer formats on NVN_DPF_FLOAT lazy ShaderWrite latch and sweep g_alias
18716a722 game/vk: port Minecraft: Nintendo Switch 2 Edition and add Vulkan 1.3 support
ccf812491 game: MOUSE: P.I. For Hire Switch 2 profile and opening Mac verification
f1cc3fddc game: port Tomb Raider IV-VI Remastered 1.0.4
f0807904c game: Richman 4 Fun profile, Unity 2021.3 v2 Shader layout, and Mac verification
04e0b8fad game: register Boomerang Fu 1.4.0 and depth_mode zero
6a9167348 gfx/tests: update t_lazy_clear_order for deferred ORDER_PRIMITIVES and legacy mode
a91a340c3 host/tests: wait for asynchronous OutputStream release notifications
a0a47373d gfx/nvn: skip single-tenant alias flushes, fold bindless clears, defer gmem_map, and extend dm_sb_fits
1c28b7b41 docs/rendering: note unmirrored built-in M5 fullscreen flicker (#4262)
fade932db nvn/alias: copy into 2D array and tail levels of compressed aliases
b556ab497 host/mac: open applet alerts above a floating game window (PR #4254)
48492c502 packing/d3cpk: decode sub-block table, cut streams and XOR records
b9fda1c60 gfx/nvn: fix mdx OP_UPDATE_UB lookahead, indirect index hazards, and RO_R_MESH instancing
6a1744874 game: Back to the Dawn Switch 2 profile and opening Mac verification
35a2ca5a4 gfx/nvn: enable lazy ShaderWrite for NVN2 lossless compression
be4196e54 host/nvn/chain: cut timed yield spin, defer ORDER_PRIMITIVES, trim proven shader guards
9affe2f56 games/010023201421E000: port Atelier Firis DX 1.0.4 at 60 fps
a5e24b801 game: Atelier Sophie: The Alchemist of the Mysterious Book DX (1.0.3)
655b3eb86 ios/host: omit cross-process file locks on iOS (0xdead10cc)
dac1b3516 fpslock/katana: support native MaxFPSType enum for 60 fps
bab514f13 games/04005550254B8000,gfx/nvn: port FATAL FRAME II: Crimson Butterfly REMAKE and add NVN2 DLSS builder getters
01ad38b86 games/0100C4C00E73E000: port Moving Out 1.0.6 at 60 fps
6870c56f0 gfx/nvn,tools/fps: radix gmem_map, structural Anvil 60 fps, and submission-scoped pool floor
99188bdab games/01001C700873E000: port GOD EATER 3 2.5.1 at 60 fps
14decbdac chain/xlate: size NVN2 CS and TS/MS local memory from ctl/SPH (PR #4255)
59b9d9b51 packing/nsp: preserve colon-containing profile paths in DM_GAMES_DIR
561ce1b21 game: Life is Strange Remastered 1.0.1 profile at 60 fps
f2b414c1d packing/shader_split: read NVN stages with their lengths before the code
e2059d615 packing/shader_split: name an Unreal pak whose footer is not read (PR #4253)
50f80dc40 nvn/pools: keep BIG_MIN pools chunked on DrawElementsIndirect (#4250)
ae5904586 gfx/nvn: resolve indirect index buffers across sparse spans and big pools in pv_mesh
927aae0f6 games: add THE LAST REMNANT Remastered 1.0.1 profile
ffb899c00 host/movie: read AAC's esds and decode HE-AAC (SBR) natively
01abc0773 games/cars3: add Cars 3: Driven to Win profile, Octane shader split, and NVN command fixes
5aac12194 tools/prewarm: import inbox seed lists
43334801f games: add Fe 1.0.0 and Unity 2017.1 stripped Shader layout
0bf4474d4 games: add Moving Out 2 1.3.315 profile at 60 fps
197055037 games/04008150213A2000: port Assassin's Creed Shadows (Switch 2)
b8b5b5f32 gfx/shaders: defer post-discard output writes to one end-of-main0 discard
c9518b49d gfx/nvn: keep draw-pass barrier state across clear-only passes
0f322744c gfx/nvn: deduplicate gml_take hazards/arming and reclaim idle sparse shadow snapshots
e269d64a1 gfx/mesh: compose passthrough geometry kernels reading clip z
2d68e1774 games/totk: hold model finalization 2 frames for screen picker
ad24df9cf games: enable 60 fps display pacing for Cricket 24
a64f76d41 host/input: read Sony's DualShock 3 (054c:0268) over USB on the Mac (PR #4233)
3243fea02 host/hid: always write Joy-Con icon colours, reading a Joy-Con 2's own
73e214ac9 host/tests: account for VM compression in t_memstat res growth check
14dcdf7a3 games: add Cricket 24 1.2.0 and Big Ant Studios BLOB shader reader
2dab1b908 games: add Katana ZERO (010029600D56A000)
00c3517af tools/prewarm: import inbox seed lists
e9b39157d gfx/vk: use precise::normalize and relaxed math on Mac
06f41bcc8 nvn/pools: defer ordinary pool buffers and skip small-device heap slack
133490941 gfx/vk: lower Vulkan geometry shaders to Metal mesh pipelines
a659a7507 gfx/nvn: add pre-Apple10 single-pass mesh fallback for LDTRAM per-vertex attributes
4cf671e2d tools/rewriter: defer HAL Basil BaseSystem UiSys OnSetup until Info finishes
65df253d0 host/hid: fix Joy-Con assignment and SwapNpadAssignment (PR #4210)
dbb40bafa games: add Super Mario Galaxy 2 – Nintendo Switch 2 Edition (0400FD8022DAA000)
c301970e9 ci/gui: prune releases even when publication left no tag
e59498f38 ci/audio: serialize mock route notifications with queued checks
6efda1d72 nvn/mtl: check sb_checked directly on g_sb_flip refetch
5b699c8c5 vulkan/surface: match Switch 2 VI resolution (PR #4226)
008e79672 host/hid: add multi-player support to DM_REC and DM_KEYS
10662b461 gfx/nvn: rotate archive-backed Metal 4 pipeline caches across two generations
0db42e701 gui/mac: stop labelling NxNative.app as a game so Game Mode stays off
08d4fc706 nvn/textures: upload IMAGE textures filled by CPU before first use (PR #4221)
effa85a90 tools/regress: flag unexercised chain runs and map shared IR passes
173427ead gfx/xlate: enforce phi-merge dominance and reachability in guard matching (#4213)
6e816faa0 nvn/prewarm: deduplicate prewarm lists across warm_keys cache
88d6a09ff gfx/nvn: compact low-use pipeline archive files (#4216)
d78add2f3 nvn/pools: keep ordinary NVNbuffers out of g_vbuf (#4217)
f27bfa4fa gfx/nvn: fix ghost eviction loop, O(N) submit scans, and unheld alias growth (#4110)
529688de2 games: add Pinball FX 1.7.0.0 and decode Unreal DLC shader archives
9f59267ed host/rewriter: adapt Switch 2 RE Engine VA and GPU pool to alias_room()
77d83058b game: add Atelier Lydie & Suelle DX 1.0.3 profile and boot race cut
3e5f55df8 gfx/nvn: tag host MSL libraries and keep lookupArchives archives under 4 GiB (#4007)
d1fe73dd2 packing/shader_split: name the files a dead split worker held
4e4de321f mac/packer: fix save backups, NVN reuse, mic/HDR prefs, and notes
ddb08aca9 gfx/shaders: implement Ampere TTU inline RayQuery
2a00fe385 game: register Tetris Effect: Connected 2.0.2.2 and retire EOS stub
0c6afb0e5 host/input: fall back to report 0x30 for silent Switch Pro Controllers (#4203)
725eec08c nvn/upscaler: make one MetalFX scaler per input box
6374effa8 games/star-wars-outlaws: port Star Wars Outlaws (Switch 2) with Snowdrop v43 and NVN2 fixes
e337458e0 games: add Wreckfest 1.0.2
bde2a33eb gfx/xlate: omit immutable support_buffer render-scale and RowWrap 2D repack
08a5a9f69 game: register Clubhouse Games: 51 Worldwide Classics 2.0.1
2ce0f133d tools/prewarm: import inbox seed lists
a98616daf nvn/shaders: gate static storage-buffer bounds checks under dm_sb_fits (FC 223)
a200f4d0c games: add The Room 4: Old Sins 1.00
d3f720295 host/hid: reuse stick direction bits for cheat input
6ab294333 tools/arm32: share bridge generation and drop unused encoders
e365c135d rewriter/nso_match: share function lookup and aligned word search
809c29bd2 ios/prewarm: remove unused launcher views and gzip decoder
10baf5a74 gfx/vin: add uint/int shadow vertex inputs for bit-cast float4 attributes (#4195)
d950a918b host/input: match 0xFF/0xFF/0xFF USB Xbox One GIP pads on macOS (PR #4197)
c50ab6f86 game: The Room Three 1.00
9107d162b games/the-room: add version 1.1 and support pinch gestures on Mac
541cfdcc0 gfx/nvn: apply depth bias before depth clamp on depth-only shadow passes
e85e53395 gfx/vin: allocate shadow vertex inputs across unused attributes 0..30 (#4195)
be73e31f2 packing/nsp: decompress NSZ/XCZ on demand and clean up temporary NSPs
c573cd4c6 games: add The Room 2 1.0.0
d71790fa1 gfx/nvn: decode NVN2 push-constant image handles (img_push / NVN_RB_IMGQ)
10982ca0e games/ubiart: port the Child of Light and Valiant Hearts collection
6a22e3aa3 games: switch RE7 and DMC5 to 4.375 GiB iOS alias layout
c73c63eeb rewriter/engine: cap RE Engine startup GPU budget and switch Requiem and PRAGMATA to 4.375 GiB alias
71280998c games: add MONSTER HUNTER STORIES 3: TWISTED REFLECTION 1.1.10
ddb81c38e rewriter/engine: fit Switch 2 RE Engine into 4.375 GiB iOS alias region
526686cb2 games/valiant-hearts: add Coming Home 1.0.1
468475e97 tools/prewarm: import inbox seed lists
65972a9b7 host/ldn: handle nn::ldn::SetProtocol (#4192)
5d83b0da8 games: add Hades II – Nintendo Switch 2 Edition 1.0.132876
414b0beed gfx/xlate: normalize branch guards and filter handle banks in bindless elimination
220141257 gui/mac: link active macOS SDK and keep toolbar busy during repo unpack (#4167)
d2daccab7 games: add Eternal Palace Sakura 1.0.1
bf0e04637 games/lies-of-p: target 60 fps with the shared Unreal limiter
4130f469f tools/mods: support --romfs-overlay on Mac and nested ExeFS patches
12f7c94fa game: PowerSlave Exhumed 1.0.1624 runs on KEX's NVN renderer
08b12aeab games: add Resident Evil Village Gold Edition 1.1.0
f4f039da7 packing/cache: reuse Mac prewarm batches when an update removes a few pipelines (#4119)
ce79692b3 packing/nup: read a NUP whose table of contents comes after the data
1569b3ffb nvn/pso: prewarm and bundle steady-frame compute pool-mark variants
c0a459526 games: add Life is Strange: Before the Storm Remastered 1.0
ebc62a4af host/hid: separate console motion sensor handles from Npad motion
bab348ebc games/mewgenics: port Mewgenics 1.1.21220
32bfd410e mac/settings: offer Keep on Top in the Mac settings list
9a59a77ba games/0100B2301F4A8000: target 60 FPS in Life is Strange: Double Exposure
abedca2b5 games/0100B2301F4A8000: add Life is Strange: Double Exposure 1.0.3
62fa934c3 tools/build: raise native-tool first-start probe timeout to 300 s
66a66abf6 gfx/nvn: support integer wrapped-1D buffer pools and bound residency churn
bb77c72de gfx/nvn: scale DM_DETCLOCK_PACE by frame-step cap below 60 fps
b8938182a games/lis2: target 60 fps with the shared Unreal limiter
f0324fca6 gfx/nvn: zero new render targets via pass load-clear and main CB
6da820ac0 host/time: make Adjustable{User,Network}SystemClock::Adjust host no-ops (PR #4137)
5eb15eaae rewriter/exclusive: support store-first compare-exchange split windows
531bdddcd games/liesofp: port Lies of P: Complete Edition 1.13.0
98286e7b4 gfx/nvn: track per-range dirty generation on tex_fast lookups
94730dc58 nvn/mtl: cover pre-fragment stages in relaxed alias-scope flushes
3d6d25720 gfx/nvn: pack treg_t hot lookup fields at start of struct
ddfddc142 engine/unreal: convert movie end marker timing to structural locator
29349d135 gfx/nvn: separate program serial generation from texture g_ser_gen
3aacb2ad2 games/lis2: port Life is Strange 2 1.1.0
7d04760dc engine/redengine: convert 4.04 histogram clear barrier to structural locator
d33bc8485 nvn/pool: record and defer probe-frame marking pipelines
59439b324 tools/prewarm: import inbox seed lists
f9b5e233f docs/ocarina: add iPhone Duo A20 Pro Metal 4 archive measurements (#4156)
e9791e2fd gfx/nvn: enable dirty-page texture uploads host-wide and retire tex_dirty_upload
d217d4693 games/overcooked2: port Overcooked! 2 – Nintendo Switch 2 Edition 1.0.19
87100a3e3 nvn/mtl: invalidate depth feedback snapshots when a writing pass closes
4a82bbbba game: Travis Strikes Again: No More Heroes reaches the Mac tutorial
73190ec17 engine/unreal: keep end markers out of movie frame timing
63223c669 rewriter/sdk: match saved arguments in SDK 5 node constructors
0f72835f0 engine/anvil: convert indirect culling count barrier to structural locator
6ada2a0c5 games/nmh: port No More Heroes 1.2.0
ebc541ebd game/botw: convert VFR frame step and render scale to structural locators
efd8974da docs/witcher3: note DLSS cutscene crossfade from hardcoded historyReset=false
ccc4b3716 games/nmh2: port No More Heroes 2 Desperate Struggle 1.2.0
b5b1bf7a2 gfx/nvn: tag mtk_nop_fragment, guard unwarmed lookups off submit thread, log archive hit paths
917dc211f engine/redengine: convert VA reservation and 3.x histogram barrier to structural locators
3d184402c sdk/vamm: convert Older VammManager pair to structural locator
8694aad9e game: No More Heroes 3 1.1.1 runs through the Deathman opening
33f8743c5 engine/snowdrop: convert unused 272-byte slot pool cut to structural locator
f7e37e30a gfx/packing: enable Metal 4 pipelines by default on iOS and drop pso_mtl4/pso_gpu
d6e073767 gfx/nvn: make InvalidateMappedRange GPU wait opt-in per profile (#4146)
262aee054 engine/idtech: convert adaptive present and tick scale stubs to structural locators
44d46a07d gfx/nvn: decouple pacing and show newest frame on slow displays (#4132)
57849939b gfx/nvn: split dual-source MRT draws on validateWithDevice paths (#4148)
93b9ff3e8 engine/ktgl: convert parallel inflate batching stub to structural locator
1fc49025e games/mlb: port MLB The Show 26 1.0.20
578e9b310 docs/rendering: document Apple Silicon depth clamp before depth bias (#4121)
c56148e40 host/tests: take the shared-cache floor from the kernel, not 10 GB (#4147)
76493b24e tools/smash_arc: read launch-format archive tables
8cd1c1e91 host/patches: remove DM_VARIABLE_STEP and variable-step clock stubs
9d468015c tools/patch-classify: surface hidden fingerprint helpers on watch list
c19c4c99e games/harvest-moon: add Echoes of Teradea for Switch 2
b6840ba20 gfx/nvn: gate NQ_COMMANDS coalescing on submission boundaries (#4129)
a967c4dd3 tools/prewarm: import inbox seed lists
f50250f2e engine/hal-basil: convert BaseSystem init barrier to structural locator
fca850209 engine/monolith: convert frame interval and XC3 event completion to structural locators
44cce21c1 mac: hand termination to AppKit at the final exit unlock
b341f22b8 host/memory: fit 39-bit layouts within fragmented Mac address space
a9a74de63 engine/unity: convert renderer cleanup after culling to structural locator
1d16ea32a ci/tools: relax Metal compiler check to minimum + recommended
c04959938 host/patches: remove DM_SCREEN_ASPECT and per-game screen-shape patches
f5edd25b6 game/peace-walker: convert 60 Hz timing cut to structural locator
128bddda7 game/mina: add the Switch 2 edition and honor native 120 Hz presentation
5b285ee7d nvn/framegen: retire resized scratch textures and report g_snap_res size
34064f7ec game/fft: convert job pool wake-up stub to structural locator
c7baef6b6 game/nba-2k26: convert default frame lock patch to structural locator
1d8595d64 game/atelier-yumia: convert 60 Hz interval patch to structural locator
a1584d4c6 game/time-stranger: convert rate and PoseManager patches to structural locators
2944c8ef7 game/legends-za: convert 60 fps mode patch to structural locator
8e08d4b6d tools/docs_patches: show patch locators in Gaps table and per-game rules
a35c55fda rewriter/engine: convert gsys command-pool stub to structural locator
504cd4265 gfx/nvn: unify pipeline prepare progress across prewarm lists
bb5c4e326 game: target 60 fps in Battle for Neighborville
e80b2518f games/ocarina: convert movie-player cuts to structural locators
75505cbdf chain/discard: defer discarded early returns past implicit-LOD samples (#4115)
1e41966ab game/tomodachi-life: register update 1.0.4 and match frame step structurally (PR #3655)
13a2c683e game: Plants vs. Zombies: Battle for Neighborville offline play
b10cddf81 nvn/shaders: keep duplicate key lookups off the file lock
9085e4116 chain/maxwell: translate PIXLD.COVMASK as input sample coverage
b6191ae3d packing/frostbite: read manifests from external superbundles
a70138308 rewriter/patches: remove redundant CUTS tables beside verified MATCH_CUTS
11c9ed572 gfx/xlate: lower constant-lane quad SHFL to native quad ops (#4116)
9a4d682b2 host/fpslock: find indirect Frostbite settings for FC 26 at 60 FPS
7515700ee gfx/nvn: wait for the writing command buffer at InvalidateMappedRange (#4114)
58a6b06c5 rewriter/exclusive: support split windows across unconditional branches
6c59e207a host/hitch: log non-idle host threads in DM_HITCH_DUMP
9d6348d5d nvn/mtl: label guest Metal shader libraries by filename stem
da4f102de nvn/dirty: skip untouched shadow syncs and index sampled packaged texture checks
a9190a792 gfx/nvn: support atomic integer views on non-integer buffer textures
a09dbddde gfx/nvn: warm lookupArchives off the submit thread, probe prewarm archives, and cache warm keys (#4007)
a54b63a09 games/fc26: port EA SPORTS FC 26 for Nintendo Switch 2
40b04a945 nvn/pso: fall back to dm_sparse_off=false on Metal compiler crash
25f56896d game: Yakuza 0 Director's Cut 1.15 on Switch 2
9a1915dcb games/hitman: target 60 fps with shared NVN display pacing
437a199d4 nvn/tests: drop stale render-area switch checks
2673fc001 games/hitman: port World of Assassination – Signature Edition
505ab9536 opengl: reset buffer mapping state when replacing storage
bcc66f487 host/nvn/ios: retire 38 dead/settled DM_* switches and generate player_env.h
08f0f8b23 tools/arm32_xlate: decode rounded SMMUL/SMMLA/SMMLS variants
8d8456d3a gfx/dmsh: keep complete RT catalog on partial RT rebuilds
383aca015 gui/launcher: stop games via AppKit quit to deliver MSG_EXIT
3b4d52e9e gui/cleanup: revalidate confirmed build folder and fail closed on bad history
4fc1a4fbd game/04008BE0262BC000: port FINAL FANTASY VII REBIRTH and fix sparse TARGET_BUFFER
deba0a3af host/nvn: remove 10 retired correctness rollback switches
99aa70fe7 rewriter,ocarina: reject interior cut branches and render-scale reg clobbers
44f1d3693 rewriter: share cached Image.text view and pre-filter Ocarina movie candidates
b2365da6c games/alan-wake: target 60 fps with display pacing
7a5b7f66a games/alan-wake: add Alan Wake Remastered 1.0.1
703b16ba7 games/unravel: add Unravel TWO 1.0.1
568fa756a host/fs: raise no-NACP save fallback to 512 MB / 256 MB
c0f5b387b games/mkw,skyrim: locate frame step and default preset structurally
34c33e159 game: add Roots of Pacha 1.3.2.0
60a56b00a games/odyssey: add the Switch 2 profile for Super Mario Odyssey
78fde7f1e host/mac: limit fullscreen drawables to native display size (PR #4102)
d0d38cdd4 tools/docs: retire dead feedback_snap and keep present_snap opt-in
4a4128928 game: add DUSK 1.02 and read stripped Unity 2020.2 shaders
db8fcc90b game: add Quake 1.9
8b0888927 docs/readme: list Cartridge and clean up Switch 2 games list
4a226034a game: add Hyper Light Drifter - Special Edition 1.3.1
e1f2c6e82 host/ro: honor forced runtime lookups to boot Downwell 1.0.2
a0775e1c5 host/svc: enforce Horizon physical-pool limit by default and retire mem_map_limit
dcac54faf game: add Cave Story+ 1.3 and its opening pipeline list
2ef7b9c57 gfx/nvn: index bundled pair/compute .mtl4a archives with canonical DMPSOIX3 .keys (#4007)
9308ed8e6 front_mac: make DM_WINDOW_TOP=1 floating-only, add spaces mode and Keep on Top menu
d713f2673 host/mods: list the run's mods at start; bug_report copies them (#4104)
175e9c44f rewriter/sdk: take lowest address region that fits on small alias (#4105)
e7282de60 game: The Case of the Golden Idol 1.0.4 runs on Mac
e48091765 opengl: allow multiple attribute names per vertex location
99a651d22 opengl/gl_shaders: preserve ES helpers and explicit texture levels
4bc3c346c game: register The Rise of the Golden Idol 1.15.0
77c6b875b games/0400965017338001: port Super Mario Party Jamboree – Nintendo Switch 2 Edition + Jamboree TV
76c6ea347 game: Minecraft: Story Mode - Season Two 1.0.0 runs on Mac
53bb19026 gfx/nvn: keep .mtl4a archives mapped for lazy lookupArchives opens and parallelize prewarm bundle opens (#4007)
39ddec239 game: The Expanse defaults to 60 fps
70c57abae rewriter/botw: pace Havok deactivation and scale slow-body thresholds at high frame rates
ddd9b8458 games/snap: record the first course on the 5 GiB profile (#4079)
4e6ff0d2c host/fs: encode host file descriptors as fd + 1 so fd 0 is valid
764cb84b7 game/04007EF01F8AE000: scale cloth Verlet solver and PhysX timestep above 30 fps
203c412ae gfx/nvn: exclude compute-only bundled archives from render lookups (#4093)
efdcb231b tools/proc_group: remove a race in rewrite cancellation tests
002343bfb gfx/nvn: bias 1- and 3-byte unaligned 8-bit vertex streams
25a6dacb1 gfx/nvn: enable game draw barriers and draw-range vconv by default
5a9fa57a8 game: The Expanse 1.0.0 profile and opening prewarm list
e8d3b31ed game: The Walking Dead: The Final Season 1.0.3 runs on Mac
3100a2a0d gfx/translator: chain Ampere BRX targets like Maxwell (#4096)
615d5c9c5 game: Batman: The Enemy Within defaults to 60 fps
88e247c18 game: SHIN MEGAMI TENSEI V 1.0.2 profile and opening prewarm list
bfc6a78b8 rewriter/ue_region: recognize a separate reservation flag
53a6a869f rewriter/ue_cvar: distinguish cached lookups from registrations
82e00363b games/batman: default The Telltale Series to 60 fps
79197eb8a game: Batman: The Enemy Within 1.0.3 profile and prewarm list
103d48776 games/batman: register The Telltale Series 1.0.4
6e3975a06 games: default Black Flag and Rogue to 60 fps
47b82b104 packing/forge: read wide LZO chunks for The Rebel Collection
84d864aac host/os: always align large StandardAllocator blocks to 64 KB and retire alloc_big_align
a46d01167 game: Pokémon Pokopia registers 3.0.0 and adds 121 shaders
8e325a247 packing/nup: read control.nacp at the package root
c6c1bad5c patches: convert Batch 2 watch-list and engine rules to structural locators
a98bbe60b games/docs: record Storm Connections stage selection and battle FPS
696b723af gfx/tools: relax player MetalToolchain check to minimum + recommended
46571d171 tools/prewarm: import inbox seed lists
1d4154031 rewriter: target 60 fps in Resident Evil through MT Framework
a07e02fa5 patches: convert Unity 2018 TSB, BF2 camera, and FFCC CFlat locators
a2e949f67 gfx/chain,nvn: fold FMNMX abs idiom and guard Metal 4 direct archive lookups (#4093)
5e8a87525 patches: convert RS3, XCX DE, and AoC rules to structural locators
37060047d patches/host: generalize LUNAR, UE3, NLG, and Criterion discovery
573ed5284 game: Resident Evil Mac frame rate and texture settings
8e92abc30 tools/prewarm: import inbox seed lists
62bd85d06 games: add Touhou Danmaku Kagura Phantasia Lost
6304ee3c5 games: add Ken Follett's The Pillars of the Earth
fabe1f805 games: structurally locate NFS, FE3H, Ori WotW, and ACNH patches
7f4085377 games: add Cultist Simulator: Initiate Edition with a 60 fps target
c1359656b games: generalize first six Tier 2 build-bound patches structurally
37c5057d5 game/01008EF00C900000: port The Journey Down Trilogy
301c9476e games: generalize Tier 1 build-bound patches structurally
7d53700f4 tools/fps_target: discover RE Engine Rise frame lock structurally
76fe0d3ba game/010099F013898000: target 60 fps in World War Z
6706c9d26 rewriter/saber: order visibility clears before character tests
93342b33b gfx/nvn: a callback the system moved is not a silent link at 120 fps
57105b99f game/010099F013898000: World War Z 1.0.8 offline campaign
b2bbf8545 rewriter/saber: order visibility writes before compaction
1bb632da9 host/net: parse numeric IPv4 host entries offline
abab9f5b7 packing/shader_split: read variable-length Saber cache entries
72ab997e0 docs/0400C76024710000: point DM_ENTITLEMENTS note away from Witcher 3
a5798814e packing/ttdat: allow non-shader duplicate CC4 file hashes
febc16b15 gfx/nvn: enable flush uploads host-wide and retire tex_copy_staging
5376f6619 gui/mac: add post-build Change Icon action for built game apps
e8d79390a ios: package translated ARM32 modules
83dd2a997 game/0100A0800E9C4000: use compact 4.375 GiB iOS alias layout (#3783)
d2157b493 gui/mac: allow trashing game apps and fix library removal
79ff01023 tools/sdk_patches: locate node area and alignment structurally
a95b99fa6 tools/prewarm: import inbox seed lists
6927b4da7 tools/patches: add automatic patch classification and audit
ae43e15f9 packing/shader_split: read YCD v8 packs and support Mina the Hollower
d0ec23b80 game/cyberpunk: locate shader-cache loader structurally
342212850 tools/docs: report patch update resilience in game-patches.md
8363d10b2 game/ocarina: register 1.1.3 and locate core patches structurally
ec1ccefbf nvn/archive: keep lookups off archive files removed during the run
62b7d8fd9 docs/readme: point prewarm sharing to automatic uploads
1744c298d game/01003F800CF5C000: remove broken 60 fps patch for Naruto Storm 4
39c183536 tools/prewarm: import inbox seed lists
f8f3ba90f docs/reference: document scripted iPhone runs with DM_CTL and devicectl (PR #2076)
5a1bfc8df gfx/tools: skip unlisted Trinity packs in shader_split
b57b457cf gfx/nvn: clamp 32-bit GPU tessellation setup and decouple vbuf_gen from g_pool_gen
81263fd68 tools/nsp: show Metal cache counts in shader step summary (#1356)
0d4f33601 ios/tests: compare game frames with a tolerance in DuoHarnessTests (#4059)
cc2473141 packing/cache: reuse unchanged prewarm batches and shader translations across updates
80f970a1a chain/rt: keep a closest-hit's AS address carry as computed (PR #4055)
19527a8d6 gfx/rt: build and load one RT library per RTCore fingerprint
ea9fc522f scripts/nup: start a Switch 2 Edition in the program its profile names (#4044)
d5371c126 gfx/vk: read embedded SPIR-V from The Forge @FSL containers (PR #4072)
5df5cca1d games/mp4-s2: add Metroid Prime 4: Beyond Switch 2 Edition 1.1.0
34b334178 tools/prewarm: import inbox seed lists
2803116d0 nvn/geometry: set up indirect and indexed draws on the GPU
7b34cf9ad gfx/nvn: order compile-only prewarm tasks by longest claimed-shader chain
69ce536fe host/movie: lift a lower frame cap only when it starves playback
bdbf69fc4 gfx/nvn: run arch_sweep when prebuild is off, done, or covered by bundle
54fa3f886 nvn/feedback: invalidate color feedback snapshots when a writing pass closes
1c9512963 tools/nsp: report failed GL/Vulkan shader count in build summary
156745813 gfx/nvn: sync InvalidateMappedRange with overlapping pending GPU writes
7f2dab0ab gfx/nvn: defer replaced child views in own_rename_locked and update t_serial_owner
c0c465fae games/ff7r: add FINAL FANTASY VII REMAKE INTERGRADE (Switch 2) 1.0.1
2caf3fbbf gfx/nvn: run pressure census off the submit thread and log Mac power state
0601395e5 gfx/nvn: evict idle sparse textures, unmapped virtual targets, and duplicate spans (#4063)
72977b879 games/picross-s9: register PICROSS S9 1.0.0
5ca65209c games/picross-s8: register PICROSS S8 1.0.0
372d5d7a2 games/picross: add Picross S+ 1.0.0
2f07390a0 games/picross-s7: register PICROSS S7 1.2.0
db69ab761 games/crysis3: target 60 fps in Crysis 3 Remastered
460bc00b6 tools/prewarm: import inbox seed lists
4d686d5f6 games/crysis3: add Crysis 3 Remastered 1.3.0
b147631d6 docs: record two Fire Emblem Fortune's Weave Mac runs (PR #4053)
c12cbc9a4 games/crysis: target 60 fps in Crysis Remastered
ad0445be2 nvn/present: auto-enable present queue in Mac external fullscreen
20f78df93 games/crysis: register Crysis Remastered 1.8.0
2e75daecc games/woff: add WORLD OF FINAL FANTASY MAXIMA 1.0.1
f2ef35dd3 games/crysis2: target 60 fps with both CryEngine frame limits
2ff26768e games/crysis2: add Crysis 2 Remastered 1.3.0
2344a5099 nvn/ndve: support Metroid Prime 4's RouleauForCinematics network (PR #3931)
383cfa463 host/input: fall back to HID for silent virtual GameController pads (#3752)
0918ce1ae host/movie: propagate frame-rate to output format and add two Luca System profiles
dfd7ecad7 games: add PICROSS S4 1.4.1
88ff189fb games/picross-s2: register PICROSS S2 1.5.2
4b7f64fc5 games/picross-s6: register PICROSS S6 1.3.1
abc318bf9 games/picross-s5: register PICROSS S5 1.3.1
430998131 games/terraria: add the 4.6.0 Switch profile
2d3d01897 games/ni-no-kuni: target 60 fps with the Level-5 ARM32 frame step
0d3012b54 ios/tests: target rendered face Y in Duo keyboard menu-gear test (#3975)
9074ff935 tools/proc_group: keep the test process tree from losing its signal
60730379b tools/engine_patches: enable Monolith ml::Memory::Region mutex on Switch 2 builds
b46c4e43e game: port Pikmin 4 Switch 2 Edition 2.0.0
70058828b tools/ue: find GEngine through the adrp that uses the same slot
5c19a68ea games/picross: add Picross S GENESIS & Master System edition 1.1.0
b4176e734 games/picross: register PICROSS S 1.6.1
b9bf9a3e3 games/picross: add PICROSS S SNK CLASSICS ＆ NEOGEO edition 1.0.3
ec75bd468 games/spelunker: register Spelunker HD Deluxe 1.0.0
47c77bc99 games/ni-no-kuni: bring Wrath of the White Witch to Motorville
44a88f4c5 host/audio: expose Switch 2 built-in RawAudioIn, muted when DM_MIC is off
71f334fd5 chain/ampere: accept SURED memory orders and eviction priorities
aad0b19ea games/neo: add NEO: The World Ends with You 1.03
94cdf936a host/memory: mem_39bit keeps the guest block below 2^39
e86111427 chain/ampere: translate AL2P (opcode 0x920) (PR #3930)
4d4db1582 host/oe: answer IsTensorRtSupported with no TensorRT
46991d6af host/chat: hook local camera zoom and member audio stream calls (PR #4014)
a60bee5e1 host/input: read PowerA Core (Plus) Wired Controller in Switch wired HID layout (PR #4029)
50e6cf75d games/snap: support New Pokémon Snap 2.0.1
3802ad2c0 gui/mac: wait for the swap helper to delete the backup in its test
e1a80b656 games/Neva: support Switch update 1.3.4
8484b2bb2 shader_split: read CryEngine .pak archives and CPCK shader caches
6f69ea525 games: add Nintendo World Championships: NES Edition 1.1.1
8cf2c14e0 tools/prewarm: import inbox seed lists
d42813c33 games/mgs4: target 60 fps in Guns of the Patriots
7d6b69761 games/Luigi's Mansion 2 HD: target 60 fps through the present interval
3886f9fb1 games/Luigi's Mansion 2 HD: support the ARM32 base game
551a60fd7 host/audio: signal OutputStream event on start when queue has room
35b955388 games/0100FB700D224000: port Layton's Mystery Journey Deluxe Edition 1.0.1
f98346366 games/mgs4: support the Japanese Master Collection release 1.4.4
8b0e8c3ff games/01006B601380E000: add Kirby's Return to Dream Land Deluxe 1.0.0
d7b8ee5f0 games/lunar: port LUNAR Remastered Collection 1.0.3
5f73d51ec games/Maid of Salvation: register 1.1.3 and seed opening pipelines
cb76ee8cd nvn_mtl: query verified indexed archives via MTL4Compiler lookupArchives
24eead29c games/0100B36008F90000, gfx/tools: port INAZUMA ELEVEN: Victory Road 7.3.0
1263d565c host/net: accept SO_NO_OFFLOAD and SO_NO_DDP (PR #3996)
816afacea gfx/nvn: find a registered alias ID by its place instead of walking its cell (#4006)
31f4cd9f6 gfx/tools: read Needle shaders from PACx 402 files with a chunked root (PR #4030)
c24d35bfd chain/xlate: lower indexed fragment inputs without local array
75a4f89b9 games/Killer Queen Black: register 1.67 and seed tutorial pipelines
4b36e3e4c games/0100204021538000: register King of Tokyo 1.1.5
2e671ae9d games/Istanbul: register Digital Edition 1.2.6
db6531ecd games/0100522020894000: target 60 fps in ISLANDERS: New Shores
95b8e0d3e games/Islanders: register 1.0.1 and seed opening island pipelines
51b0be151 games/0100522020894000: add ISLANDERS: New Shores 1.0.7 profile
7cae87bee ios/input: hide virtual gamepad on physical keyboard use instead of presence
a1a4476e0 games/01009F20086A0000: add Ikaruga profile and guard Nitro NARC BOM in shader_split
4ed125099 tools/ue: follow linker b veneers in ue_region and widen ue_malloc ctor scan
aacc04b55 mac/pack_app: package translated ARM32 modules
29b9f797d tools/tests: isolate PackQuiet tests from host /tmp free space
6ccfbe927 games/010037C022390000: add Hitman: Absolution 1.4_107768 profile
a961e7760 tools/ue_region: recognize Switch 2 Sage virtual address space option
cad9385c6 nvn_mtl: check archive index in pre_pair and defer busy compile-only captures
3d40a84b5 games/010071F0143EA000: add Fire Emblem Warriors: Three Hopes profile
1ef4a7df5 games/0100755017EE0000: add FANTASY LIFE i: The Girl Who Steals Time profile
de724c76d games/0100C0E00F0AC000, host/friends: port Double Dragon & Kunio-kun: Retro Brawler Bundle
2b6a7e70e games/01009CC00C97C000, gfx/tools: port DEAD OR ALIVE Xtreme 3 Scarlet 1.0.6
49efd67a8 gfx/gl, games: add Eigengrau profile and fix legacy GLSL & desktop GL gaps
72f350091 games/01005D001AE48000: add Double Dragon Gaiden: Rise of the Dragons profile
8b9073599 game: port New Super Mario Bros. U Deluxe 1.0.2
71efc191f games: port MARVEL vs. CAPCOM Fighting Collection: Arcade Classics
fd1c065f0 host/audio: request interactive QoS for buffer release notifications
8db1a3f01 host/audio: return guest buffers with short tails at any cadence
fe45cc092 game: Taiko no Tatsujin: Rhythm Festival reaches the first song
12f891eff game: port Pikmin 3 Deluxe 1.2.0
a5995bced gfx/nvn: treat size-zero storage buffers as unbounded (Fixes #4003)
fdbc3d0d4 games/0100CEA007D08000, gfx/vk: port Crypt of the NecroDancer and fix vkMapMemory autorelease leak
967d23061 games/01003D90058FC000: add CrossCode profile and Kha/Kinc shader reader
8a44f63ae tools/ci: unify host_headers target and fix clean-checkout builds
f2121b514 game: port Cat Quest III 1.4.7
d80ee2d9e packing/nup: split flattened Switch 2 packs on System/AddressTable (#4019)
c99eacfb5 game: port Disco Elysium - The Final Cut 1.0.13
ff03bd881 tools/prewarm: import inbox seed lists
d52cce2c3 host/arm32: add AOT ARM32-to-AArch64 support and port Rune Factory 4 Special 1.0.1
23e4e6d4b game: port Barony 4.3.2
4b284bc18 host/ldn: implement nn::ldn::ConnectPrivate (#4020)
99557a266 host/ldn: handle nn::ldn::SetWirelessControllerRestriction
cd0a8c086 game: port Return to Monkey Island 1.1.1a
00d3ffaa1 game: port Atelier Ryza 3: Alchemist of the End & the Secret Key DX 1.1.0
737686a03 tools/prewarm: import inbox seed lists
bcfdc89df tools/prewarm: speed up large inbox imports
cf7a96396 game: port Super Mario Maker 2 3.0.3
1fae40cd5 tools/check_ci: put scalar flags before --run-bins
74fd85035 game: port Prince of Persia: The Lost Crown 1.4.2
5d1f7ffad nvn_mtl: compile-only Metal 4 startup prewarm without retaining pipelines
d36f4a171 host/oe: deliver MSG_EXIT on Mac quit in exit request handling section
924c55ab9 tools/check_ci: narrow local checks by changed files and speed up jobs
17ec7e55b gui/packer: fix rebuild identity, cheats alignment, history, and log loading
77cc0da9a gfx/tests: add t_wt_fallback storage-coherence test for staged WriteTexels
2e0a6ac09 host/hid: record DM_REC sticks at the controller's full resolution
fce34ab30 game: port TetherGeist 1.0.8
206a4629e game: The Rise of the Golden Idol reaches the first investigation
9d6d67e0b game: port Timespinner 1.0.2
d319060bc packing/nup: recognize WebP icons in NUP metadata
a7df3fda8 game: Ultimate Chicken Horse reaches the Treehouse on Mac
2d0ac6807 game: port Bravely Default Flying Fairy HD Remaster
e8d2567d3 gfx/nvn: snapshot read-only compute storage buffers at submit
dc7767481 gfx/nvn: respect DLSS network output resolution inside larger output textures
7c7acea63 game: default Another Code: Recollection to 60 fps
89abe9785 game: Another Code: Recollection reaches gameplay on Mac
0a87362ea game: port Animal Crossing New Horizons Switch 2 Edition
3476fc03a packing/pso: scale per-group failure cap and propagate bad shaders within a batch
3d60c907d packing: keep portable path separators in pak, shader, and Frostbite discovery (PR #3985)
2ec35923b packing/tools: avoid unnecessary symlinks and handle OSError on dead Oodle pipes (#3987)
bc740a8d1 game: TETRIS THE ABSOLUTE THE GRAND MASTER 2 PLUS runs on Mac
36c341dbb tools/game: split DM_GAMES_DIR with os.pathsep (#3986)
13a2263e7 gfx/shaders: handle Ampere GPR BMOV 0x355/0x356 and enable Oblivion Remastered 60 fps
5566510f2 host/mac: allow binding Shift, Control and Option in DM_KEYMAP
de8c1a300 nvn/mtl: keep addressed pools unwired during texture uploads until gmem_map is active
dffdfaa32 game: enable 60 fps for Alba by default
314d692b3 game: port 16 ACA NEOGEO Metal Slug and King of Fighters titles
2fa144842 game: port Alba: A Wildlife Adventure 1.2.3
56cb4558b game: port FEZ 1.0.2
37002f90a game: port The Elder Scrolls IV: Oblivion Remastered 0.1
d57e0eb98 gfx/tests: index tile_case background pipeline from g_fb_tp_n in t_feedback
4cc2c543a ios/tests: exclude x86_64 simulator slice in DuoHarness project.yml
b09ac674c ios/tests: include hle.h in DuoHarnessTests for dm_audio_muted (#3974)
c7f1b13f7 gfx/nvn: emit 16-byte counter reports for ReportValue and pre-work timestamps
2f4fb43ec game: port Mario Kart 8 Deluxe (Switch 2) 4.0.1
f83604179 game/01007E301AA90000: start Professor Layton handheld for touch input
2ddf9f2a6 game: port Lorelei and the Laser Eyes 1.1.0
f456b581b game: port A Short Hike 1.9.21.1
99b27580b gfx/nvn: keep guest storage coherent on staged WriteTexels via RW vm_remap alias
a7963b2c4 game: port Pokémon Scarlet – Nintendo Switch 2 Edition 4.0.0
f1262fc60 chain/feedback: decode packed-attribute NVN2 transform feedback tables
1f8ec1fb6 host/sf: serve offline bt and btm:u sessions for statically linked BLE
70d0d9000 rewriter/idtech: fix DOOM (2016) adaptive game clock slowdown
8331f577e game: port Neon White 1.0.2
32cbf3888 game: default Death's Door to 60 fps
6b2e79823 game: port Death's Door 1.1.6a
b6652858c host/audio: add live Mute Sound toggle with persistence (#3963)
6a9292e29 game: port Atari 50: The Anniversary Celebration 1.0.11
eb51f380a game: port The Adventures of Elliot: The Millennium Tales
0a2510eea packing/pso: speed up offline isolation and cross-batch bad-shader handling
43ff3b790 game: port DELTARUNE Switch 2 update v655360
8f68e274c chain/rt: skip unsupported RT libraries in full shader builds
98b2020c1 game: port Chicory: A Colorful Tale 1.0.4
e4c9f59c8 game: port Into The Breach 1.2.88
aa2f6ea95 game: port Pokémon Legends: Z-A – Nintendo Switch 2 Edition 2.0.2
823a861f9 chain/feedback: read NVN2 multi-buffer capture layouts
af0a0456d nvn/dlss: preserve temporal scalers across unsupported scales
90f41b7e5 tools/gui: protect build folders, anchor DM_SAVE, and scan library async
7d6e8c554 games/sonic-mania: register update 1.04
3dd40f2d8 game: port Suika Game Planet 1.0.2
0d784f024 gfx/chain: order device memory on dmsh_tg_fence
ed1830fc5 gfx/nvn: segment sparse virtual pools and bound residency on 16 GB Macs
00248bb2e game/packing: port Breath of the Wild Switch 2 Edition 1.9.0
9751ca41a nvn/mtl: allow CPU-visible targets and open queries in 8-way face-merge
deeec4026 game: port PICROSS S CAPCOM CLASSICS edition
d6731cbe0 game: port Jack Jeanne
71cb86aae nvn/prewarm: bound live same-pair grouping to per-file windows (#3561)
54a9fac63 tools/prewarm: import inbox seed lists
f1600c814 gfx/nvn: support three-component RGB8 / RGB16 / RGB32 textures
61b000a36 gfx/nvn: bypass CAMetalDisplayLink for plain 60/30 fps in ProMotion fullscreen
e9e6bac19 game: port River City: Rival Showdown
9f198fbda games: port The House in Fata Morgana
b7714b5b9 tools/ue_cvar: match UE 5.5/5.6 cvar constructors and default Layton to 60 fps
89e9a851b gfx/vk: complete empty and idle buffer-only submits on the host
5393d8f83 chain: port Unrailed 2: Back on Track
9edbcfc77 game: port Professor Layton and the New World of Steam
15e9356f2 chain/hmma: unroll HMMA_BODY's two-trip rounding loops (#3939)
b9be94f7b host/thread: inherit creator FPCR and FPSR in CreateThread
e3e5cf719 docs/unavowed: record the tutorial frame-rate investigation
cc17d58dc game: Undertale defaults to 60 fps
9ffc128ff packing/pso: run compiler scratch locally when --work is on SMB or exFAT
c0e1cb61e gfx/nvn: stage sub-region WriteTexels directly and default bounded depth snapshots on
88d12e931 game: default Xuan Yuan Sword 7 to 60 fps
d22fa9940 game: port Undertale
4050c9168 game: port Unavowed
159830b0f game: add art of rally 1.1.9
4b76460a3 game: port Xuan Yuan Sword 7
93078e206 game: port Suika Game
6390cfb0c game: add River City Girls 2 update 1.1.2
a54564762 tools/prewarm: import inbox seed lists
944ee84a4 host/chat: take local camera mode event and mode query (PR #3923)
799c0493f game: port eFootball Kick-Off!
7fa0cf6dd host/memory: size Monolith 60 GB allocator at run time
a0607bc56 host/tests: add watchdog and fail-fast checks in t_net
d273033b1 host/net: support IPPROTO_IP options on offline local UDP sockets (PR #3888)
79c22ce40 host: ignore sa_len on socket addresses and end the guest on svcExitProcess (PR #3919)
1764ad33f rewriter/idtech: allow 60 fps during DOOM's adaptive gameplay
aa0c753c5 host/switch2: clear factory shipping mode via console BLE init (PR #3917)
7756ba539 gfx/xlate: coalesce masked dynamic, sibling-guarded, and zero-carry raw loads
bb6e5fc1b chain: port DOOM (2016)
6774c8c76 nvn/mtl: log registered view levels in DM_NVN_TEXINFO and DM_NVN_TREG_ID
a0a78b9aa tools/nvdisasm_shader: disassemble one built shader with nvdisasm (PR #3480)
214c9ccbe nvn/owner: index the ghost table by object (PR #3856)
dc08ad16a gfx/metal: remove unused Metal offscreen prototype (PR #3517)
0bbbbdc8c game: port Langrisser I & II
286ff7bb6 game/rogue-legacy: prewarm list, smoke route and a longer Mac test
9215a6dda tools/engine_patches: enable recursive mutex on Monolith ml::Memory::Region
28d5c3935 game: port Xuan Yuan Sword: Mists Beyond the Mountains
d41471751 games/01001F5010DFA000: document capture demo teardown root cause and 1.0.0 match
42fe51ed3 gfx/nvn: preserve packed D24S8 texture readbacks
4558d6a95 host/net: take SOCK_NONBLOCK and SOCK_CLOEXEC in offline socket type
d6358da37 packing: cut non-square app icons to their centre square
82027d66b packing: detect native arm64 before querying hw.optional.arm64 sysctl
906da771e tools/prewarm: import inbox seed lists
b005d99b8 games/0400A58024718000: port Resident Evil Requiem and support KPKA feature 0x40
cc0b27978 games/0100BDE00862A000: keep Mario Tennis Aces at 60 fps on Adventure map
d70a4b723 gfx/nvn: anti-alias frame generation pyramid and coarsest search
6c602ce0d packing: pack RomFS mod folders into the iOS app (--romfs-overlay)
972f59a95 nvn/present: bound multi-tick display-link holds by counted ticks
d89b24ff5 game: add Mario Tennis Aces 3.1.1
0da66bdbc nvn/present: use actual display-link tick period on slower screens
5f0c79dd1 nvn/mtl: serialize present_now commits and g_snap_res updates under g_res_commit_mu
812724799 games/01002FF008C24000: add Ring Fit Adventure Mac boot profile
eb172e6ea game: add Cubic Cosmos 1.3
2f9199ff7 tools/prewarm: import inbox seed lists
5eefbfb01 nvn/present: accept 120 fps without an engine limiter in display mode (PR #3899)
cf020d782 gfx/xlate: fold float self-comparisons to isnan under Metal relaxed math
90a49f5ca game: add Touhou Mystia's Izakaya 1.0.2
f8a045a7f games/040091C0232EE000: add Persona 3 Reload (Switch 2) profile and UE4/NVN2 fixes
d0cdc7ab7 host/bigstack: mark the trampoline's fall-through labels .alt_entry (PR #3895)
0cc86fc1c games/payday2: default to 60 fps
12809b7d0 games/it-takes-two: register the Switch 1.0.5 update
1d7db133d host/input: support Switch 2 GL/GR back buttons in DM_PAD_MAP on Mac and iOS
581c73cc4 gfx/nvn: specialize dm_bz_fc and dm_rop_fc per pipeline
f2b1d20fc tools/rewriter: round gsys ModelResource command pool request to pool size
4a81ca761 games/payday2: add the Switch 1.1.0 Mac profile
e5bb1d95c nvn/mtl: coalesce rt_mirror slices and batch drain into one barrier
012d655b4 gfx/tests: update stale Metal assertions in t_cpu_tex and t_pool_chunks
f94246430 nvn/mtl: keep disjoint subresource clears queued and batch rt_mirror writes
93a963b19 chain/shaders: match gl_ViewportMask for SPIRV-Cross BuiltInViewportMaskNV
01e621b01 nvn/tex: clear GPU-written spans on explicit CPU texture writes
e47ab9002 host/fps: support 60 fps in EA SPORTS FC 25
c027dcd1e nvn/tess: resolve NVN2 hull and domain tessellation mode at draw time (#3864)
39564c6c3 game/fc25: port EA SPORTS FC 25 update 1.7e.e73a
e7946ec1f chain/shaders: fold c[1] literals and block-local temps in FirstStoreHoist
0ada6d394 tools/prewarm: import inbox seed lists
d1335ac02 host/oe: report Switch 2 TV tier as default display resolution
ebe6f91ac game/gloomhaven: default to 60 fps through Unity
e44161e5c chain/split: match Super Evil Megacorp PAK2 v1.1 header before dispatching
e284d8bb5 gfx/xlate: coalesce Ampere bindless-CB raw loads sharing an SSA handle (#3872)
a01963a93 game/gloomhaven: add Switch 1.0.7.0 profile
7f7fb66ec nvn/dlss: support output-size motion vectors in MetalFX
fdf4416bd chain/mesh: fold constant subgroup shuffles and drop mesh_subgroup_noinline
ea1391a76 host/fps: fix Unity 6 NVN single-vblank pacing and fallback vsync timer
69b12c216 game/ninjago: target 60 fps with display pacing
38d819278 game/ninjago: add Switch 1.0.2 profile
be3c24bff host/crash: symbolize return addresses with ra - 1
8468c5e86 game/rogue-legacy-2: add Switch profile
4dfac03ae game: port Rogue Legacy 1.0.1
4dd94fc54 docs/images: remove 148 unreferenced screenshots left after gallery retirement
02f11e54d game/towerfall: add Switch profile
2bdff9d7f game: port SONIC PICO PARK 1.0.1a
5fd5bffad tools/prewarm: import inbox seed lists
119423a89 gfx/tools: update SPIRV-Cross to upstream 41c2648c (#3842)
c3fb27969 gfx/nvn: avoid retired buffer-texture churn and patch TextureBuffer pools
d8927075c game/limbo: port LIMBO 1.0.3
14794eac6 gfx/nvn: coalesce multi-slice full-level clear_tex into one layered pass
c06104cf8 game: add The Stanley Parable Ultra Deluxe 1.10
2ddb9089e gfx/nvn: fix DM_NVN_GPUPROF mid-frame clipping, 2,048-encoder cap, and MIN filter
e8b5afa9c game: enable 60 fps in EA SPORTS FC 26
f4392c29f nvn/sparse: binary-search virtual pools and avoid false RT color-alias splits (#3835)
e0f51018d nvn: drop ignored return qualifiers and keep gml const (PR #3852)
a6f744216 game/040012F028BC2000: drop mismatched nspbox NUP workarounds (PR #3847)
d0037913e game: port EA SPORTS FC 26
6713c1c61 games/stellar-blade: add Mac development port
f8a2d239d host,gfx: drop six unreferenced static functions (PR #3850)
8451b7d6c game: enable 60 fps in Atelier Yumia
712ad3bba vulkan/tests: expect D24 UNORM depth readback in t_vk_cmds
1b7ed3308 vulkan/shaders: compile uncached SPIR-V shaders at runtime
945d729ba game: My Time at Sandrock defaults to 60 fps
2420659c9 games/deep-rock-survivor: add Switch port with 60 fps pacing
d4fb5c4bc game: port My Time at Sandrock
9967dc737 game: port Atelier Yumia
5930e18bf tools/prewarm: import inbox seed lists
cb2785a22 tools/prewarm: accept both v1 and v2 filtered headers in Code.gs
59d6e87a4 packing/prewarm: diff uploads against GitHub manifest and bump to v2
9cc58875f tools/prewarm: import and push manifests for unprofiled games
2ee675e7e game: default Switch 2 Skyrim to native 60 fps
c9c4ba8cc game: port OPUS: The Day We Found Earth
aaf55f166 tools/prewarm: import inbox seed lists
ce0df28a5 gui/discovery: walk duplicate top-level library roots once
12e5cb082 gui/queue: distinguish implicit Mac builds by normalized app name
c8c2bfe53 game: port Skyrim Anniversary Edition for Switch 2
7868c2d98 mac/pack_app: bundle nso.py and xlate sources in runtime shader compiler
4dce0efa9 game: port R-Type Tactics I • II Cosmos
8b9db21b1 nvn/ndve: support rouleau_resource-legacy movie network (PR #3795)
dd2f87fe8 gui/saves: parse host .users bitmask registry and decouple folder scan
dc46fb882 gui/saves: resolve active DM_SAVE and back up .size records
4c65ddee2 games/ocarina: serialize Vert+ projection LRU table across threads (#3827)
be018e408 game: port LEGO Voyagers
4fa099400 game: port MARVEL Cosmic Invasion
95afbb6ae game: port Castlevania Dominus Collection
581e6f8be tools/engine_patches: batch KTGL parallel CInflateTask dispatch (#3833)
333c29667 games: default Tony Hawk's Pro Skater 1 + 2 to 60 fps
6a9f64439 game: port Kunitsu-Gami: Path of the Goddess (Switch 2)
9e15b0cd4 game: port Tony Hawk's Pro Skater 1 + 2
ff041591a ios/audio: default AVAudioSession to stereo and request it explicitly (#3826)
a724b12da ios/input: unify 2D/3D touch layouts and match solo D-pad size to left stick
3342f9a4e rewriter/fps: support runtime 30/60 toggle for fps_60 MATCH_CUTS
72bec7ba4 game: port Dungeons of Dreadrock - The Dead King's Secret
f15d0f2b9 games: default Tony Hawk's Pro Skater 3 + 4 to 60 fps
31c4b2020 gfx/nvn: flush aliases only where a relaxed draw pass touches aliased writes
4ebc66d8b gui/cheats: show and copy the game's build ID in NxNative.app and Mac host
5c88cf9a6 game: port Tony Hawk's Pro Skater 3 + 4
2aa4c1ecc nvn/texture: share shorter mip chains of uncompressed colour textures (PR #3821)
e5bbf028f gfx/nvn: log runtime shader-map upscaler key count in DM_UPSCALER banner
08bc51d23 packing/shader_split: read loose .nvn program files (PR #2669)
7cffd9666 host/front_mac: DM_SCREEN picks the screen the window opens on (#3230)
0b88bef31 games/04009570209F8000: add Hogwarts Legacy (Switch 2) profile and general fixes
7479b1d38 tools/prewarm: import inbox seed lists
3e59c1665 tools/prewarm: import inbox seed lists
8d9be6a6f gui/mac: end update sheet before terminating for relaunch
2d953578b packing/trinity: sync Scarlet and Violet movement at 60 fps
70ff81975 gui/mac: fix top-right update button toolbar layout and startup check
c9b656d46 game: port Hollow Knight: Silksong for Switch 2
19d782eee host/audio: complete virtual output discovery and polling open
55a250568 chain/split: read Unity Switch 2 shader programs
3e15eba34 packing/nup: read LZ4B codec 2 extents
a474d884e game: Pokémon Legends: Z-A records Switch 2 Edition validation
f0c66cb18 host/lan: pair discovery peers that share a LocalCommunicationId (#3815)
be4c5dc1c tools/tests: isolate disposable regress test repo from global gitignore
e230a129a tools/unity_fps: support Unity 2022.3 offset icall tables and enable 60 fps on Dungeons 4
fbc16fb60 game: port Devil May Cry 5
b8a8382f1 gui/mac: add in-app self-update from GitHub Releases with DMG fallback
19fc0b20e games/dungeons4: add Dungeons 4 profile and allow narrow/unscaled loads in padded tail calls
f219bf758 gui/mac: share last_build.json across CLI/GUI, prompt for source on Rebuild, and add Rebuild All
12c5b2626 ios/input: add in-game Touch controls customization menu
ee1b9860c gui/mac: bundle build files in NxNative.app and update gui-release triggers
eaa6f5c32 tools/rewriter: order HAL Basil BaseSystem before Info setup
64e919d5e host/ldn: resolve AutoLocalCommunicationId from control.nacp (#3807)
ff30f4088 ci/tests: isolate OutputStream reclaim signal assertions
1d4838df8 tools/prewarm: import inbox seed lists
55890106b tools/ci: skip pre-push checks for pso_manifest.tsv.gz
1d74ab7d6 nvn/mtl: skip trimmed bases in prediction and cap GPU clock keeper
abf383b4a game/0100A7C01B792000: guard null player controller on lobby disconnect (PR #3779)
8efc673d2 game: port Resident Evil 7 Biohazard Gold Edition
da89e4388 gui/mac: give the GUI the privacy strings of the games it starts (PR #3802)
c718f7ea7 nvn/memory: tighten iOS prewarm reserve and critical-pressure eviction
3ffac5712 ci/tests: fix portable Linux tool test bucket and t_audio_device race
ba97cd07c host/input: map non-Nintendo face buttons by Xbox letters (DM_PAD_LETTERS)
c1ee242c0 game: port Xenoblade Chronicles 3 Switch 2 Edition 3.0.0
d129e2515 chain/feedback: read NVN2 single-buffer capture layouts
1285f45dc packing/probe: mount staged DLC in address-region checks
14d55c16a packing/nup: recover a program's unindexed RomFS
95029698f ci/workflows: speed up tests, lint-c, and gui-release without reducing coverage
82d2c79fb docs/readme: list Native Tactics as a community front end
d2f9ddea9 host/oodle: silence Oodle default printf plugin in tool mode
24eace2cd gfx/chain: order device memory on LDSM subgroup barriers
e5dc59d87 docs/threads: clarify #872 ArbitrateLock 0x40000000 snapshot misread
622f58fea chain/ampere: support 64-bit I2F non-register sources and unbounded shadow registers (PR #3789)
35307a05b host/fpslock: support FromSoftware CSFlipper frame-time table and enable 60 fps on Elden Ring
cc72698b0 tools/nro_collect: collect dictionary-compressed .nro.zs modules
5479748de docs/ocarina: record b0c7928b8 all-inline fail and #2909 A/B
fb830dc35 games/010062E01FE0C000: keep PoseManager mutex_A held across main_cv signal and enqueue threshold
7e6c9c2b9 packing/prewarm: export descriptors directly and cache metal-tt batches
2f40dd1a8 docs/ocarina: record #3790 M1 Air Crater hang on efdac60a0a3c
7f791a841 game: port ELDEN RING Tarnished Edition 1.0.1
a87b321e9 docs/readme: list Cartouche, nxCompile, nxLaunch and Console as community front ends
efdac60a0 gfx/chain: copy 2-entry raw cache refs to helper locals on entry (G13/G14)
b34fd0980 nvn/pso: default dm_sparse_off to true in archives and prewarm keys
e602e5cf0 tools/prewarm: import inbox seed lists
da369ef9a game/fps: default the Ezio Collection's tested programs to 60 fps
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
