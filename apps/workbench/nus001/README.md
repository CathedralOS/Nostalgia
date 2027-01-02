# NUS-001 workbench

The [workbench](workbench.omg) connects the [N64 hardware model](../../../consoles/n64/hardware/README.md) to the studio. Start with [rig and downloads](workbench_rig.omg), [state](workbench_state.omg), [views](workbench_views.omg) or [studio controls](studio_adapter.omg).

## Clear the current selection

In the [browser](wasm/wasm_main.omg) or [desktop host](desktop.omg), press Escape to remove the part highlight and clear the outliner row. Escape first goes to the active editor, rebinding prompt, picker, dialog, input HUD or fullscreen view. Press again after releasing the key to clear the part. Holding the key dismisses only one level. An empty selection stays empty. Use the window's close control to exit the desktop app.

The [input handler](workbench/events.omg) updates the mesh and outliner together. The [native check](view_review.omg) opens the HUD over a selection and exercises a press, repeat, release and second press. The Wasm host forwards those events to the same handler.

## Park the browser frame loop

The [browser adapter](../common/studio_bundler/README.md#let-an-idle-page-sleep) uses the following protocol. Call [`needs_tick(session)`](wasm/wasm_main.omg) after polling input, delivering any timed steps, painting and handling GPU work. A zero result means the workbench can wait for input. Keep processing host tasks and detecting gamepad changes. On wake, resume with a normal frame interval. Elapsed idle time does not represent emulated time.

Bit 0 requests another frame. Bit 1 also requests a GPU presentation even with a zero paint mask. Fast boot can skip UI paints while the RDP has work. After attaching an asynchronous WebGPU dispatcher, wake the host and query the mask again so it consumes any waiting canary commands. A missing dispatcher cannot keep a static page busy.

Keep using `plan_frame_steps` and `tick_dt`. At high refresh rates a paint can precede the next timed step. The request persists across zero-step frames and through the final settled spring pose. A running cartridge, a cold boot, reset and insertion travel, a pending export and changing shell UI all request work. A paused cartridge, a powered-off display and the unloaded colour bars can settle. The [shared studio clock](../common/studio_shell/studio_shell.omg) skips the selection animation when the outliner is hidden. The [boot test](view_review.omg) verifies idle colour bars, cartridge and reset travel, pause, export, power and dispatch.

## Browser draw ranges

The [closed view](workbench/scene.omg) omits a group of enclosed controller packages from the opaque colour pass when the camera is at home and all controls are neutral. See [qualification and fallbacks](workbench/README.md#qualify-the-closed-view) for the selected geometry, the full shadow pass and how to check changes.

## Native desktop

[Build the desktop host](desktop_build.omg) with a sibling [Gpu](https://github.com/CathedralOS/Gpu) checkout. The macOS executable accepts an optional `--rom FILE`. For an Apple Silicon build use `omega build --offline --target macos_arm64 --build-dir build/nus001/desktop apps/workbench/nus001/desktop_build.omg`.

The [shared staging buffer](workbench/buffers.omg) holds the largest of a full CPU presentation frame, all packed mesh vertices or all draw indices. The [Metal pass](desktop.omg) uses that storage for uploads before drawing. CPU fallback repacks the whole frame before presentation. The PCB atlas has a separate generation so a change in controller activity can update its existing texture without uploading the geometry again.

## Mechanical review

Follow the [pinned Omega and CAD regeneration guide](../../../tools/n64_cad_compile/README.md) before rebuilding a changed part. The workbench consumes [compiled FCAD assets](../../../consoles/n64/hardware/enclosure/assets/README.md). To export the current prototypes, run from the Nostalgia root.

```sh
omega build --offline --build-dir build/nus001/export apps/workbench/nus001/export_build.omg
build/nus001/export/nus001_export build/nus001/prototypes
```

The [export CLI](export_cli.omg) writes individual STL files, a `parts.json` manifest and a two-object `nus001_print_plate.3mf` containing the console halves. Check bed size before slicing. Print the halves separately on a 300 mm square bed. The STL set includes four enclosure halves, a pair of front shoes (one local part with two translations in the manifest), the controller D-pad, L/R shoulders, stick, pivot, upper and lower bearing parts, two switch caps and separate SW1 and SW2 links under the deck. The two KiCad outputs are copper-free [mechanical gauges](../../../tools/n64_cad_compile/README.md#kicad-902-verification). The prototypes still need physical verification.

The keyed Game Pak uses [front artwork and a rear safety label](../../../tools/n64_cad_compile/cartridge/README.md#fit-the-cartridge-labels). Keep `trial_front.svg` and `trial_rear.svg` registered with their matching `_die.svg` files. Each sheet is 64 × 56 mm including trim space. Never connect to a retail console or apply power.

The underside carries a 70 × 23 mm prototype tag and a 41 × 14.4 mm model tag. [Identification stock](../../../consoles/n64/hardware/manufacturing/identification.omg) supplies both the printable `nus001_prototype.svg` and `nus001_model.svg` and the assembled faces. Print at actual size. The model identifier is basic Code 39 with X = 0.24 mm, 3∶1 bars and 3.34 mm clear margins. It is shared by every unit. No serial or electrical rating is assigned.

The proposed laminate with adhesive totals 0.20 mm. The coded piece sits on the Y = 5.60 mm floor at (X, Z) = (−39.5, 64.5) mm. The rear piece sits on the Y = 1.60 mm plinth at (5, −65.5) mm. The [shell audit](../../../consoles/n64/hardware/tests_audit.omg) sections the delivered mesh at both centres, both front rubber seats and both integral rear feet. Positive Z points to the top of the artwork. Verify adhesion, placement tolerances, overprint contrast and scanner readback on the chosen material.

**Simulation Gerbers** include the [routed controller prototype](../../../tools/n64_routing/README.md) and simplified console and cartridge circuits. Keep all such CAM out of fabrication orders. For a controller fit trial, use the separate [unpowered gauge and KiCad instructions](../../../consoles/n64/hardware/board/controller_reference.md).

## Scene and plate capacity

Read `SCENE_PEAK`, `BOOT_DIAG`, `SCENE_FREE` and `BROWSER_3MF` from [the native check](view_check.omg) after regenerating shells. The [live pool](../../../consoles/n64/hardware/enclosure/n64_primitives.omg) must fit split vertices **before** each compaction. `SCENE_FREE` describes the completed packet. Opaque and X-ray index ranges fill independently while [the offline tracer](https://github.com/CathedralOS/Fabrica/tree/main/source/rendering/studio) indexes their visible triangles together. The GPU backends upload only used ranges.

Use `SCENE_PEAK free_v` when budgeting new parts. The native check marks the pool with 7.0 in the normal X component before boot. Every appended vertex overwrites the marker. In-place compaction leaves the discarded tail intact, so the last written slot reveals the high-water count `v` and its most recent part `last_pid`. On overflow, this reports how many slots were filled. It cannot measure the size of the missing geometry. Keep the probe before all placements and revisit it if a writer starts clearing discarded vertices. The browser does no extra work.

The [controller adapter](../../../consoles/n64/hardware/enclosure/controller/n64_controller_loft.omg) streams each shell and control into the packet in canonical centimetres. It preserves the same f32 rounding as the measurement tools. Only the lower shell positions enter the [pitch calculation](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/mechanics/enclosure/pitch_support.omg). Keep the solved pose with the mesh and update the shadow bounds on placement. Hardware and [contact studies](../../../tools/n64_mechanics/inspect.omg) reuse the single temporary loft. Its contents expire at the next placement.

The [plate exporter](../../../consoles/n64/hardware/manufacturing/nus_cad.omg) welds the lower console shell before appending the upper. Budget for welded lower plus split upper vertices and both index streams. [Index staging](../../../consoles/n64/hardware/enclosure/n64_primitives.omg) serves local tessellation and compaction before the final partition. On a synchronous plate request the browser borrows its first 200,704 words, then [rebuilds the host order](workbench/scene.omg) from the unchanged source indices on either outcome. Keep these steps within one call. The 65,536 weld slots and 36,864 remap entries are local to export. The [native check](view_review.omg) compares the live words, part ranges, interior counts and mesh generation across the request. Look for `PLATE_PACKET` and `BROWSER_3MF` after changing the [capacities](../../../consoles/n64/hardware/enclosure/mesh_capacity.omg).

On [the #1063 assembly](https://github.com/CathedralOS/Nostalgia/tree/6180434f) the Wasm session shrank from 149,461,032 to 147,282,088 bytes. Removing a 28,672-vertex loft and two index arrays of 200,704 and 114,688 words saved 2,179,072 bytes. The stored pose uses 128. The 257,446 packed vertices and 836,151 live indices were byte-identical, as were the 33,446,040 expanded triangle bytes. Nine alternating Wasm instances per build after warm-up measured median user CPU of 429.2 and 417.7 ms for boot plus GPU activation. This excludes compilation. The shared Linux host showed enough variability to warrant repeating the timing on target hardware.

On [the #986 assembly](https://github.com/CathedralOS/Nostalgia/commit/210e72cd), the two shells already needed 151,278 indices, exceeding the previous browser scratch of 131,072. The revised browser and CLI emitted identical 3,318,097-byte plates. The WASM session grew by 2,048,000 bytes to 149,481,928. The packed vertices and indices were byte-identical before and after the change.

## Render packet reuse

The [board laminate](../../../consoles/n64/hardware/board/layout/controller/laminate.omg) maps both outer layers of the motherboard and controller from their CAM objects. Each bake and [activity index](workbench/activity.omg) uses a pair of disjoint top and bottom tiles for one board. Each call validates the current drill layout once across the pair. The boot DRC still runs independently. U1 and switch pads retain their separate geometric thickness. Tented routing vias use the covered copper finish. Colours are nominal. The 1024 × 1152 atlas costs 4.5 MiB per resident RGBA8 copy, an increase of 4 MiB. The workbench prepares it with the assembly and leaves live signal highlighting in the 2D views.

The tabletop and wire solvers share the Y = 0 support plane. [view_review.support](view_review.omg) checks transformed stock before any explosion or section. First measure the minimum height of each complete part, then check the vertices in a ±0.005 mm band against the tabletop footprint. This lets a monitor neck overhang without accepting a floating foot. The rear power and video cords must clear the surface. The coiled lead may show up to 0.10 mm of sampling error at the tangency. The former slab ended at −1 mm and the controller jacket was routed down to that elevation. On the inclined Pak model the corrected coil passes within 0.003 mm and the free length is bounded by 1799.973 and 1800.118 mm. See [harness export](../../../tools/n64_cad_compile/joybus/README.md#export-the-controller-lead).

The AV and AC cable jackets use [Fabrica's tube sweep](https://github.com/CathedralOS/Fabrica/blob/main/source/rendering/parts/tube_sweep.omg). They retain all 94 centreline samples and both ends. A 0.015 mm radial error and 12° turn limit require 32 sides for both. The old emitter used 48 despite its name. The 195 controller lead sections match the solid export independently.

The [scene builder](../../../consoles/n64/hardware/enclosure/n64_mesh.omg) compacts finished groups before their temporary vertices can exhaust the pool. Finish the console and bench, then the controller, then the plugs and rear cables. Each pass remaps only the new group. Add the long controller cord last. Preserve the full vertex record and finish any offset-based edits to each stage before compacting it. The [WebAssembly host](wasm/wasm_main.omg) exposes `mesh_valid` to check for overflow after boot. The [RDP and VI frame descriptor](wasm/rdp_frame.omg) is independent of the assembly mesh.

On the populated controller and recessed cartridge scene, expanding 729,678 indices before and after the second-stage optimization gave byte-identical triangle streams. The build used 224,574 vertices. Check active counts again after each model revision.

In a pinned wasm32 comparison on the [four-block scene](https://github.com/CathedralOS/Nostalgia/commit/993a3a54), active vertices dropped from 226,888 to 207,783, saving 764,200 bytes in the live packet. Expanding all 683,862 indices produced identical 27,354,480-byte streams. The fixed session allocation stayed at 141,134,960 bytes. The module grew by 2,480 bytes. Nine alternating Node instances per variant after warm-up measured median user CPU for boot plus GPU activation at 335 ms before and 362 ms after on a shared Linux worker. This measures startup and excludes module compilation. Do not infer frame rate from it. Repeat measurements after changing geometry or the renderer.

## Following an input on the boards

In the 3D view open the workbench and expose the boards with the exploded view, cutaway or X-ray. Hold A, move one stick axis, or operate RESET. Cyan marks the relevant outer copper. Look at both faces. A route can pass behind a component, change layers at a via or end at a contact. The [native audit](view_review.omg) saves separate board views with A held under `/tmp/n64_active_ctrl.png` and `/tmp/n64_active_mb.png`.

The [input paths](workbench/activity.omg) use the same merged button and stick state as the controls. Both the 2D and 3D views now use separate XA/XB and YA/YB groups. A deflected axis selects a pair. Neither phase nor stick velocity is inferred. A powered input selects its local contacts, the data net to F3, the cable-side data net to J2, P1 and the PIF serial bus. This assumes a conducting F3. An open supply or ground clears the handset. A broken data contact or contact bounce suppresses the link. RESET selects the active-low line while asserted. These are associations with user input, including during a paused session. They do not represent a measured current, logic level or the timing of a guest PIF transaction. Verify the physical switch path and the [board assumptions](../../../consoles/n64/hardware/board/controller_reference.md) separately.

Fabrica indexes each side of the finished atlas once. This build uses 21,234 controller and 1,299 console coverage records. It publishes a new texture generation when the selected nets change and preserves the original metallic response. Idle frames and held inputs reuse the texture. The mesh packet stays fixed and manufacturing exports use the underlying board. The joint and cable stages may require more temporary vertices than the published scene. At 229,376 slots the wired scene overflowed during boot. The pool now allows 245,760 slots and publishes 226,366 vertices with 243,214 triangles.

## Browser bundle

Use the pinned compiler and [bundler](../common/studio_bundler/) from the Nostalgia root. For the packaged release use [Gui 7204510](https://github.com/CathedralOS/Gui/commit/7204510afa675f8de8073b138add5bb5a26c5432) for the browser host and its generated shaders during bundling. The bundler reads its sibling Gui checkout at runtime. Gui dcf8920 has a reserved WGSL field named `meta`. Dawn rejects it before drawing the first frame. The application itself also builds against dcf8920. The last command writes the local HTML bundle.

```sh
omega build --offline --target wasm32_freestanding --build-dir build/nus001/wasm apps/workbench/nus001/wasm/build.omg
wasm-opt build/nus001/wasm/nus001_workbench.wasm -O3 --enable-bulk-memory --enable-nontrapping-float-to-int --enable-sign-ext --enable-multivalue --enable-tail-call --enable-mutable-globals -o build/nus001/wasm/nus001_release.wasm
omega build --offline --build-dir build/studio_bundler apps/workbench/common/studio_bundler/build.omg
build/studio_bundler/nostalgia_studio_bundler nus001 build/nus001/wasm/nus001_release.wasm site/nus001.html
```

The published build uses [Binaryen version 134.a](https://github.com/WebAssembly/binaryen/releases/tag/version_134.a) for the final Wasm optimization pass. It reduces dispatch overhead in the VR4300 and RSP loops after Omega lowers them to WebAssembly. Keep the original module for profiling with machine names. Leave fast math and trap assumptions disabled.

For playback timings, load a ROM with the normal animation loop and sample the completed VI count in [the rig profiler](workbench_rig.omg) against elapsed browser time. Measure a busy scene separately from startup. The `audit` query parameter drives extra frames for deterministic captures and overrides normal pacing.

## Moving J1 contacts

The [eight-leaf connector](../../../consoles/n64/hardware/enclosure/console/edge/README.md) follows cartridge withdrawal and workbench explosion. [Scene refresh](workbench/scene.omg) runs only for packets that contain J1. Equal relative height skips the solve. Equal deflection skips geometry and GPU updates. The initial mesh upload and unit changes still use `mesh_generation`. A changed load replaces one span of 1,792 vertices without replacing indices or the rest of the mesh. [Wasm](wasm/wasm_main.omg) publishes `mesh_vertex_first`, `mesh_vertex_count` and `mesh_vertex_revision` together. Metal orders the previous draw before writing shared vertices.

The native [view check](view_check.omg) prints `J1_MOTION` after passing the [indexed contact audit](workbench/contact_test.omg). For browser verification, open Workbench, collapse the explosion and advance the cartridge slider through 0%, 4%, 5%, 6%, 7%, then return to zero. Capture vertex writes through WebGPU `queue.writeBuffer` or WebGL2 `bufferSubData`. Compare the changed range with the corresponding `mesh_verts_ptr` bytes before drawing. Each distinct revision needs 71,680 bytes on this assembly. Stationary holds should upload no contact bytes. Check the settled page separately for idle frame scheduling. Instrumented host checks can verify byte ranges and scheduling, but provide no device timing.

## Browser PCB uploads

The [Wasm export](wasm/wasm_main.omg) accepts the last uploaded texture generation. Adjacent generations can update only changed copper. [Input activity](workbench/activity.omg) keeps two changed-net masks. Fabrica indexes their hits into 18 horizontal bands, then packs the enclosing RGBA8 rectangles in the final 256 KiB of the Wasm session. Neither idle frames nor unchanged activity trigger packing.

To check the browser upload path, compare the changed rectangles with `mesh_pcb_tex_ptr` after A, held A, B and release. A pressed after idle transferred 163,052 pixel bytes in seven rectangles in the test build. Holding A transferred none. Startup, a missed generation or insufficient packet space requires the full 4,718,592-byte image. WebGPU and WebGL 2 use the same optional [Fabrica packet](https://github.com/CathedralOS/Fabrica/blob/main/source/rendering/artwork/README.md#send-an-incremental-atlas-update).

## Verification and performance

### R34 idle and startup measurements

Compared with [R32a](https://github.com/CathedralOS/Nostalgia/tree/6355b86d), R34 keeps the same expanded triangle stream and board image through 20 texture generations. It uses the [shared studio atlas](../common/studio_shell/README.md#choose-the-glyph-atlas) and the [Fabrica partitioner](https://github.com/CathedralOS/Fabrica/pull/359). The [studio builder](../../../consoles/n64/hardware/enclosure/n64_mesh.omg) leaves its source indices available until the workbench chooses interior ranges and packs the GPU buffer once.

| Measurement | R32a | R34 |
| --- | ---: | ---: |
| Single HTML file, bytes | 9,379,159 | 8,473,893 |
| Session, bytes | 149,482,488 | 149,460,960 |
| Median boot plus GPU activation, ms | 551 | 359 |
| Observed range, ms | 511–599 | 353–457 |
| Boot samples under 400 ms | 0/13 | 11/13 |
| Idle WebGPU submissions per second at 60 Hz | 60 | 0 |
| CPU startup frames at 640 × 480 | 13 | 1 |

The boot measurements alternate 13 pairs of fresh Node processes using the embedded modules. Each process allocates the session before timing `boot` and `gpu_set_active`. Download, compilation, first paint and GPU setup are outside the timer. R34 includes the Binaryen pass above. The strict startup target remains open.

The idle measurement ran the bundled host and Wasm against a virtual refresh clock with instrumented canvas, GPU and audio endpoints. Over ten quiet seconds after settling, the new page requested no callbacks at 60, 120 or 144 Hz with no pad connected. A drag submitted every offered frame. The 640 × 480 software frames matched across all 1,228,800 bytes. These probes count scheduled work. Measure actual GPU time, power use and game speed on the target device separately.

### R35 shell and idle replay

[The new shell build](https://github.com/CathedralOS/Nostalgia/tree/5d447280) packs 255,929 vertices and 277,001 triangles with 2,119 vertex slots and 264 opaque triangle slots to spare. Its 8,475,757-byte page keeps the same 149,460,960-byte session as R34. See [scene and plate capacity](#scene-and-plate-capacity) before adding more geometry.

Repeat the paired cold runs above on R34 and R35. In this replay the two medians were 396 and 383 ms. R35 ranged from 365 to 472 ms and 8 of 13 starts met 400 ms. The ranges overlap. The updated scene still has one startup frame in the software test, zero idle callbacks or draws in the no-pad 10 s interval and 15, 30 and 36 submissions during the 250 ms drag at 60, 120 and 144 Hz. Test with real drivers separately.

The native scene reports 23,839 depth candidates, including 50 with partial projected overlap, and 29,688 unclassified edge turns. The full scene check still exits with failure. It reports zero pinched triangles and zero clearance violations. The rear, underside, controller visibility, socket depth, seated parts and all 1,664 board supports pass their own screens. The three unpowered board archives match the preceding native exports byte for byte.

### R47 spring motion and arch lips

[The R47 assembly](https://github.com/CathedralOS/Nostalgia/tree/40eb8373) uses [Fabrica 44478da](https://github.com/CathedralOS/Fabrica/tree/44478da), Silicon 0eedb87 and the [browser inputs above](#browser-bundle). Inspect [J1 in motion](#moving-j1-contacts), [the door limits](../../../consoles/n64/hardware/enclosure/console/README.md#bearing-clearances-at-assembly-limits) and [remaining arch stock](../../../tools/n64_cad_compile/controller/deck/registration.md#refining-the-split-outline). All 59 packed assets matched regeneration. The three unpowered PCB downloads match their native archives.

The page is 8,849,213 bytes including 6,385,433 bytes of Wasm. Session storage is 147,086,008 bytes. The scene has 265,431 vertices and 292,067 triangles. The plate round trip restored all 876,201 indices. The browser 3MF is 4,065,975 bytes. Native checks still report 23,972 near and 38,340 far depth candidates and 31,280 unclassified edges. There were zero reported pinches, clearance flags or PCB hits on the tested closed views. The lower arch silhouette and process margin need further work.

In two alternating runs with 26 starts per version, R46 and R47 median wall times were 416 and 389 ms. Median calling thread times were 384 and 372 ms. Only 14 R47 starts finished within 400 ms. The slowest was 1,186 ms under concurrent builds. The instrumented browser hosts submitted no frames during ten idle seconds with no gamepad, then 15, 30 and 36 frames during 250 ms of dragging at 60, 120 and 144 Hz. Audio resumed after long pauses on both tested adapters. Real GPU timing and the Metal wait during contact movement remain unmeasured.

### R46 cartridge and guide seating

[The R46 assembly](https://github.com/CathedralOS/Nostalgia/tree/27dc527d) uses [Fabrica c4b73d7](https://github.com/CathedralOS/Fabrica/tree/c4b73d7) and Silicon 0eedb87. [Seat measurements](../../../tools/n64_cad_compile/cartridge/seating.md#installed-trial) place the mouth 8.50 mm above the CPU board. The guide and A/V housing now share clearance. All 59 assets matched both complete regenerations, and all three unpowered board archives matched the native exports.

The page has 8,835,055 bytes including 6,376,170 bytes of Wasm. Session storage stayed at 147,085,976 bytes for 265,364 vertices and 291,989 triangles. Plate restoration matched all 875,967 indices. The 3MF packet had 4,065,975 bytes. The native view check still fails with 23,932 near and 38,503 far depth candidates, plus 31,294 unexpected edge turns. No projected depth pairs crossed the band on both sides. The closed scene had zero pinched triangles, clearance flags or exposed board hits on the tested rays.

Each of two rounds alternated 13 starts of each page. R45 and R46 median wall times were 988 and 986 ms during parallel builds, then 423 and 409 ms under lighter load. Median calling thread times were 412 and 396 ms, then 373 and 364 ms. Only 3 of 26 R46 starts finished within 400 ms. The instrumented hosts submitted no frames over ten seconds of idle with no gamepad. Dragging for a quarter second submitted 15, 30 and 36 frames at 60, 120 and 144 Hz. Both audio hosts resumed after extended pauses. Device GPU time remains unmeasured.

### R45 socket seating and the controller arch

[The R45 workbench](https://github.com/CathedralOS/Nostalgia/tree/596b1f91) uses [Fabrica 62e8c8b](https://github.com/CathedralOS/Fabrica/tree/62e8c8b) and [Silicon 0eedb87](https://github.com/CathedralOS/Silicon/tree/0eedb87). See the [port fits](../../../tools/n64_cad_compile/joybus/README.md), [indicator stack](../../../tools/n64_cad_compile/console/apron/README.md) and [grip survey](../../../tools/n64_cad_compile/controller/deck/README.md#follow-the-turn-into-each-wing). All 59 generated assets matched the installation. The CPU board download changed with the sockets. All three unpowered downloads match their native exports.

The page is 8,829,584 bytes with 6,372,118 bytes of Wasm. The session remains at 147,085,976 bytes. The scene has 265,252 vertices and 291,899 triangles. Restoring the plate returned all 875,697 indices. The browser 3MF packet held 4,065,975 bytes. The native scene failed the raw depth and edge checks with 23,916 near and 38,489 far candidates and 31,296 unexpected edge turns. The same run found zero pinched triangles, clearance flags and exposed PCB hits on the closed-scene rays. Controller qualification still reports 26 failures and 88 unknowns.

Two rounds each alternated 13 fresh starts of each version during other builds. R44 and R45 wall medians were 534 and 487 ms in the first round, then 768 and 674 ms. Calling thread CPU medians were 408 and 386 ms, then 385 and 386 ms. Only 2 of 26 R45 starts finished within 400 ms. Treat this as a shared-machine observation. Ten quiet seconds with no gamepad gave zero draws in the instrumented host. A quarter second of dragging submitted 15, 30 and 36 frames at 60, 120 and 144 Hz. Both audio hosts resumed after extended pauses. Real device GPU time remains unmeasured.

### R43 grip joints and roof openings

[The R43 page](https://github.com/CathedralOS/Nostalgia/tree/5c77bc7f) uses [Fabrica e666731c](https://github.com/CathedralOS/Fabrica/tree/e666731c) and [Silicon 0eedb87](https://github.com/CathedralOS/Silicon/tree/0eedb87). The [registered grip study](../../../tools/n64_cad_compile/controller/deck/registration.md) checks the two hands separately. The two shells hold 0.180 mm at 1,742 grip joint points. The [shoulder replay](../../../tools/n64_cad_compile/controller/shoulder/README.md) found no exposed J6 board across 2,012 distinct views. A crease inside the grip bend and a 1.68 mm reverse step below the Pak housing remain under investigation. The controller still has 26 failed checks and 88 unknowns. The [grille](../../../tools/n64_cad_compile/console/grille.omg) carries all 19 outlets through the curved roof. The two outermost ends remain poorly constrained by the reference.

The single 8,784,904-byte page carries 6,339,043 bytes of Wasm. The session is unchanged at 147,085,976 bytes. The bench holds 264,027 vertices and 289,967 triangles. Plate restoration reproduced all 869,901 indices. The browser 3MF is 3,969,866 bytes. Three board downloads matched the unpowered archives byte for byte. The native scene check still fails. It flags 23,973 near and 38,369 distant depth candidates, including 52 and 54 partial overlaps. No duplicates or crossings were identified. The edge check lists 31,586 unexpected turns. Pinched triangles, clearance violations and floating board parts were zero.

The instrumented host submitted zero frames in ten idle seconds without a pad and 15, 30 and 36 drag frames in 250 ms at 60, 120 and 144 Hz. All 16 input probes were quiet on hold. Escape cleared the selection. The timing replay ran alongside CPU-intensive builds. In two sets of 13 alternating fresh starts per version, median elapsed times for R42 and R43 were 1,548 and 1,764 ms, then 2747 and 3051 ms. The respective calling-thread CPU medians were 420 and 448 ms, then 473 and 480 ms. R43 met the 400 ms elapsed target in 0 of 26 runs. These numbers include boot and GPU activation but omit compilation, page load and the physical GPU.

### R42 shoulder returns and board exposure

[The installed controller](https://github.com/CathedralOS/Nostalgia/tree/7e230b9c) uses [Fabrica 207c792](https://github.com/CathedralOS/Fabrica/tree/207c792) and [Silicon 0eedb87](https://github.com/CathedralOS/Silicon/tree/0eedb87). The [shoulder returns](../../../tools/n64_cad_compile/controller/shoulder/README.md) close around the guides with separate roof and sill relief. The J6 board shares a selection ID with the keeper. [Inspection by source triangle](../../../tools/n64_mechanics/view/shoulders.omg) found 56 exposed samples in seven of 116 views of the previous controller. The rebuilt model had zero in the same views and zero in a broader survey of 2,012 distinct views at rest and full stroke. These tests leave intermediate angles and travel unverified.

The page is 8,753,577 bytes with 6,315,853 bytes of Wasm. Session storage grew by 8 bytes to 147,085,976. The scene uses 263,235 vertices and 289,169 triangles. Plate restoration reproduced all 867,507 indices. The 3MF packet was 3,912,833 bytes. Three board downloads matched the checked unpowered archives. Native checks found no pinched triangles or clearance flags in the scene screen. There are still 24,050 near and 38,444 far depth candidates and 31,531 unexpected edge turns. Controller qualification has 26 failed and 88 unknown checks. Keep these prototypes unpowered.

Instrumented host replay gave no frame submissions in ten idle seconds with no gamepad, all 15, 30 and 36 drag frames at 60, 120 and 144 Hz, and no repeat paints on the 16 input probes. Both audio implementations slept through extended pauses. Across 13 alternating starts per version, the R41 and R42 medians were 401 and 399 ms. Only seven of the R42 starts met the 400 ms target. These tests exclude real GPU and network latency.

### R41 controller fit and vent shoulder

[This build](https://github.com/CathedralOS/Nostalgia/tree/6c498fe8) uses [Fabrica 97a1eb6](https://github.com/CathedralOS/Fabrica/tree/97a1eb6) and [Silicon 0eedb87](https://github.com/CathedralOS/Silicon/tree/0eedb87). The [pitched controller assembly](../../../tools/n64_cad_compile/controller/deck/registration.md) includes both switch cards and wiring, the directional pad land and a revised grip joint. The [vent sections](../../../consoles/n64/hardware/enclosure/console/README.md) measure the strongest bend separately from its rise. All 20 switch cuts close. Controller qualification has 597 checks with 26 failures and 88 unknowns. Keep the designs unpowered. A narrow view through the gap at L can expose the stick board even when the main board test passes.

The page is 8,753,054 bytes including a 6,315,467-byte Wasm module. Session storage fell by 196,608 bytes to 147,085,968. The native scene has 263,217 vertices and 289,185 triangles with 7,119 free vertex slots. Restoring the plate reproduced all 867,555 indices. The 3MF packet was 3,912,833 bytes. Native inspection counted zero pinched triangles and zero clearance flags in this screen. Scene review still fails with 24,034 near and 38,434 far depth candidates and 31,501 unexpected edge turns. The three board downloads matched fresh or previously verified unpowered simulation archives, including the controller legend after removing three header sites.

In host replay with instrumented display and audio endpoints, ten seconds idle without a connected gamepad submitted zero frames. Drag submitted all 15, 30 and 36 frames at 60, 120 and 144 Hz. Both audio paths slept through the long pause tests. The 16 input probes returned to rest without repeated paints. Across 13 alternating starts per build on the same host, R40 and R41 medians were 391 and 389 ms. These measurements exclude real GPU and network latency.

### R40 controller grip roots

[This build](https://github.com/CathedralOS/Nostalgia/tree/e4f28224) fits the [upright walls above the joint](../../../tools/n64_cad_compile/controller/deck/README.md) to paired sections. Peak depth error on the new bend checks fell from 0.852 to 0.175 mm. The wall blends into the grip with a softer highlight, while straight segments remain on the seam. Individual archive sides still differ locally by over 1 mm. Qualification has 512 checks including four new sampled results. The existing 26 failed and 88 unknown checks remain.

Geometry counts, page size, module size and session bytes match R39. The plate restored all 841,041 indices and the three board downloads matched the unpowered archives. The closed assembly has zero pinched triangles and no clearance flags on this screen. Native inspection flagged 23,601 near and 38,023 far depth pairs. The controller added 51 unexpected edge turns, bringing the total to 30,120. The largest common-surface rise on part 23 fell from 0.859 to 0.769 mm.

Without a gamepad the host replay recorded no callbacks or draws during ten idle seconds. It submitted all 15, 30 and 36 drag frames at 60, 120 and 144 Hz. Across 13 alternating launches during other builds R39's median was 445 ms and R40's was 476 ms. Four R40 runs came in under 400 ms. These timings include load variation.

### R39 vent and curved surfaces

[This build](https://github.com/CathedralOS/Nostalgia/tree/c88075f7) uses [connected normal fans](https://github.com/CathedralOS/Fabrica/pull/378) along freeform surfaces. This removes artificial creases across the grip roots. The physical controller contours still have angular spans. The [console grille](../../../consoles/n64/hardware/enclosure/console/README.md) now uses measured returns. A [span limit on new panel edges](https://github.com/CathedralOS/Fabrica/pull/383) and intermediate actuator stations cleared 26 pinched triangles found in the first export.

The page is 8,529,061 bytes with a 6,149,653-byte module. The session stayed at 147,282,576 bytes. The full bench uses 256,989 vertices and 280,347 triangles. All 841,041 plate indices were restored exactly. The three unpowered board exports matched. Native scene inspection still flags 23,603 near and 38,025 far depth pairs and 30,069 unexpected edge turns. It finds no pinched faces or clearance violations. X-ray has just 159 triangles free.

The host replay again recorded zero callbacks and draws during ten idle seconds without a connected gamepad. It submitted 15/15, 30/30 and 36/36 drag frames at 60, 120 and 144 Hz. With simultaneous CAD jobs the medians in 13 alternating startup pairs were 892 ms for R38 and 686 ms for R39. Neither met 400 ms under that load. Use the idle replay to assess scheduling. Browser startup and GPU time need separate measurements on the target device.

### R38 isolated assembly work

[This build](https://github.com/CathedralOS/Nostalgia/tree/c93b7c52) uses [Fabrica's in-place exchange](https://github.com/CathedralOS/Fabrica/tree/bb51c0d6/source/rendering/studio) to select a unit. Switching units rearranges mesh ranges and triggers an upload. The inactive geometry stays in the same buffer. Returning to the full bench restores the assembled packet, including the order of hidden board packages. Re-selecting the active unit leaves the mesh generation alone. The 8,526,622-byte page carries a 6,147,848-byte module. The session uses 147,282,576 bytes with Silicon 5c1bf3e. Counts and full geometry hash match R37. The 3MF export restored 836,379 indices. All three board exports matched the unpowered checks.

The host replay produced no callbacks or draws over ten idle seconds without a gamepad. It submitted 15/15, 30/30 and 36/36 drag frames at 60, 120 and 144 Hz. Connected controllers still need polling. In 13 alternating startup pairs R37's median was 375 ms and R38's was 392 ms. R38 varied from 356 to 531 ms with seven runs below 400 ms. The load varied across runs. This is not evidence of a startup speedup. The native depth and turn failures match R37.

### R37 plate export and idle replay

[This build](https://github.com/CathedralOS/Nostalgia/tree/f53c120e) shares mesh staging space and reconstructs the render packet after plate export. The 8,518,950-byte page carries a 6,142,170-byte module. Session storage fell from 149,461,032 to 147,282,088 bytes. The full assembly uses 257,421 vertices and 278,793 triangles, with only 627 vertices left. Plate export restored all 836,379 indices in order. The optimized and original modules agreed on expanded triangles, 20 texture generations and all three simulation board downloads.

Ten quiet seconds without a gamepad produced zero callbacks and draws in the host replay. Drag submitted all 15, 30 and 36 frames at simulated 60, 120 and 144 Hz. The replay includes fallback, pause, resume and both audio paths. These are scheduler checks. They do not measure power or GPU cost. In 13 alternating startup pairs the R36 and R37 medians were 445 and 436 ms. R37 ranged from 354 to 539 ms and only 5 runs finished below 400 ms. Shared CPU load limits the comparison.

The native scene check still fails on 23,602 near and 38,024 far depth candidates and 30,006 unclassified turns. The board visibility, rear travel, support and plate checks passed.

### R36 controls, shoes and idle replay

[This assembly](https://github.com/CathedralOS/Nostalgia/tree/1cff1228) uses the profiled shoulder tool, the J6 continuity trial, the moved front receiver and two exported shoes. It reaches 256,991 vertices and 278,133 triangles. At peak there are 1,057 spare vertices. The revised index split leaves room for 2,141 opaque triangles and 2,373 X-ray triangles. The closed comparison omits 37,008 interior indices with identical pixels. The 8,498,812-byte page reserves 149,461,032 bytes of session storage.

In 13 alternating pairs under shared CPU load the R35 median was 405 ms and the R36 median was 388 ms. R36 varied from 352 to 812 ms with 9 of 13 below 400 ms. Treat the difference as inconclusive. At 60, 120 and 144 Hz the bundled host replay again scheduled zero callbacks during ten quiet seconds without a gamepad. Drag submitted all 15, 30 and 36 frames. Late compilation, software, WebGL2, pause, resume, controller disconnect and both audio paths passed their respective replays. The optimized module agreed with the original on the expanded mesh, 20 texture generations and three PCB exports.

The native scene check still exits with failure. It reports 23,915 depth candidates, 50 partial projections and 29,800 unclassified turns. The board visibility probes, rear travel, plate readback and support checks passed. See the [shoulder measurements](../../../tools/n64_cad_compile/controller/shoulder/README.md) for the unresolved opening heights.

### Historical measurements

The [revision 25 source](https://github.com/CathedralOS/Nostalgia/commit/e6534fde) includes a 6,426,886 byte WASM module. Its browser bundle was checked by parsing all three WGSL blocks and running the embedded WASM. Across 70 idle ticks the mesh remained at generation 1 with 237,189 vertices and 254,160 triangles. No game was running during this measurement. The CPU, Game Pak and controller simulation downloads contain 11, 9 and 9 bare-board files. The controller archive must match the [headless route tool](../../../tools/n64_routing/README.md) byte for byte.

The [inspection views](view_review.omg) show the formed lead feet and the thermal stack. The [board study](../../../consoles/n64/hardware/board/motherboard_reference.md) lists the differences between these packages and the measured board. The sampled closed views pass, but finer GPU samples on the preceding crown showed the controller PCB past the D-pad. Check those sightlines before excluding internals from a draw. The raw G13 and G14 checks also remain open.

The revised workbench uses the same FCAD files as the export CLI. In the r5 baseline before separate shoulder keys, the nine mechanical assets total 94,962 triangles. The NUS-005.r5 module contains 4,019,338 WASM bytes. The native full scene has 189,590 vertices and 189,364 triangles. The [bench pose](../../../consoles/n64/hardware/enclosure/controller/README.md#bench-placement) uses every lower vertex at assembly time. The [STL review](../../../tools/n64_cad_compile/review/README.md) checks the same coordinates independently of the viewer. The [qualification compiler](../../../tools/n64_cad_compile/qualification/README.md) runs separately from the viewer. The full bench also includes internals, attached peripherals, controls and furniture.

The earlier NUS-005.r2 bundle contained 3,983,461 WASM bytes, an increase of 1,869 over f61e05a0. Its native full scene had 188,152 vertices and 187,182 triangles, an increase of 38 triangles. The timing measurements below cover the two earlier builds only.

| Cold Node 24.22.3 run | Previously bundled at 7a0afa0b | Prototype at f61e05a0 |
| --- | ---: | ---: |
| WASM bytes | 3,101,951 | 3,981,592 |
| Session memory requested in bytes | 135,219,752 | 141,237,672 |
| Vertices | 172,829 | 188,102 |
| Triangles | 147,502 | 187,144 |
| Median boot time, ms | 370 | 362 |
| Observed boot range, ms | 352–442 | 331–482 |

Eleven alternating pairs of new Node processes instantiated the modules, allocated memory and timed boot plus GPU activation separately from module compilation. Each process ran 70 idle tick and paint calls. Mesh generation stayed constant. The ranges overlap. Under CPU contention boot can also exceed these observations. There is no demonstrated bound on startup, no GPU draw timing and no game benchmark in these results.

## Investigate a failed scene check

The [native view check](view_check.omg) emits review PNGs before reporting the final verdict. Compare `/tmp/n64_step3_ctrl_front.png` with `/tmp/n64_step3_ctrl_top.png` to review where the step turns on each side. Use `/tmp/n64_step3_ctrl_explode.png` to inspect the assembled order. A failed scene review returns status 1 after releasing the buffers. Use the printed part numbers with the [assembly map](../../../consoles/n64/hardware/enclosure/n64_mesh.omg). The assembly index buffer contains opaque parts, shells that support X-ray mode and translucent parts, in that order. Earlier checks omitted the shell stream from Gates 13 and 14.

- `depth_separated` counts close pairs distinguished by the diagnostic depth model at the specified camera range. It is a subset of the raw warnings. Check the actual camera and depth format before drawing conclusions. `max_section_rise_mm` reports the largest chord deviation at a flagged joint and identifies the part. Inspect that section to distinguish a designed corner from an undersampled curve.
- Gate 13 prints a breakdown of every near and far overlap candidate. Check storage overflow and truncated queries before comparing counts. The old 64-entry search limit missed candidates in dense buckets. Part pair 4 and 8 includes motherboard and screw contacts. Pair 38 and 38 includes layers within the controller assembly. Opposed faces can indicate contact or interference. No overlap class passes automatically.
- Read the [patch measurements](view_review.omg) on `ZF_SUMMARY` and `ZF_PARTS` alongside the raw counts. `band_aligned` and `band_opposed` count entire common footprints within 0.001 mm. `crossing` means the surfaces exchange order beyond both limits. `partial` reaches only one side of the band. `separated` and `disjoint` distinguish positive clearance along the common normal from absent orthogonal overlap. Check `invalid` and `unlisted` first. Rank part pairs by total `band_mm2` and visit `at_mm` on their largest in-band triangle pair. Review the assembled parts and the mounting design before deciding whether any area represents unintended contact. These measurements include hidden geometry and stacked layers.
- `FACET_REPORT_INVALID` means the review could not reconcile every raw finding. When `edge_table_overflow=1`, the [scene linter](https://github.com/CathedralOS/Fabrica/blob/main/source/design/lint/scene_lint.omg) exhausted its bounded search for edge slots. Increase `SC_EDGE_CAP` in the offline check and compare the same scene with a larger table. Even a partly empty table can exhaust a probe sequence. In this state zero matched or unexpected edges has no geometric meaning.
- When `pinch_tris` is positive, the [native diagnostic](view_report.omg) reports the worst aspect ratio's part and original triangle number, longest edge, shortest altitude in millimetres and the minimum dot product of the three corner normals. Use `/tmp/n64_ctrl_arch.png` to inspect the outer grip transition under the D-pad at a repeatable angle.
- Gate 14 keeps the raw faceted-edge count. Read `COVERAGE` to verify that all five clearance and four closed-state rules ran. `SHELL_FACETS` separates the four shell parts for inspection. `FACET_PART` lists every affected part with the raw edge count, total flagged length, count over 0.10 mm of section rise, and endpoints of its highest rise in assembled millimetres. The second pair of endpoints marks the largest rise within both triangles in a single plane normal to their common edge. Compare `common_mm` and `common_above_100um` with the projected figures to find long, skewed triangles. On the #955 assembly, the slider projected 3.638 mm but its largest common section was 0.990 mm. The upper shell’s 1.024 mm section at (110.84, 40.33, −80.62) pointed to a bend in the rear corner. See the [measurement limits](https://github.com/CathedralOS/Fabrica/blob/main/source/design/README.md#compare-a-projection-with-a-physical-section). A designed bend can outrank a visible ripple. Use the rise to select sections for review, never to excuse an edge. The [board review](view_review.omg) compares each flagged edge with the [KiCad-derived profile](../../../consoles/n64/hardware/board/controller_profile.omg) in its assembled pose. Each declared shoulder junction must appear exactly once with the correct part number, endpoints and turn. Missing, ambiguous or unexpected edges fail. The eight source corners on the original controller are deliberate changes in direction, including line-to-arc joints.
  - Reproduce the bend with the two `common_tri` triangle numbers in the exact `gpu_indices` stream from the boot packet, starting at zero. The draw order is opaque, X-ray capable, then translucent. A triangle begins at three times its number. The `mixed` count covers edges joining different ranges. An X-ray capable shell is visible in a closed assembly. Draw categories alone cannot establish visibility.
  - `opaque_mm` and `opaque_tri` isolate the largest common section shared by two opaque triangles. `opaque_above_100um` counts common sections above 0.10 mm in that range. Use `FACET_MATERIAL` to split a part by the sorted pair of [material flags](https://github.com/CathedralOS/Fabrica/blob/main/source/rendering/mesh/primitives.omg) on the leading vertices of the two triangles. `tri` identifies the largest common section in that row.
  - Inspect `periodic` for turns close to repeated radial spacing. `peak_n` is the most common subdivision count whose 360°/N step is within 0.05° of a flagged turn. `peak_count` counts matches. Confirm the primitive in source before editing it. Sharp bends can have the same angle, and short arcs need not follow uniform spacing.
- Gate 15 aims 1,144 exterior rays at each protected part in the closed scene. Check `targets` and `missing` as well as hits. `GATE_15_CONTROLLER` repeats the scan on the isolated controller. The desk can block views from below.
- `GATE_15_REAR` aims directly at the two sloping edges of the [registered board](../../../consoles/n64/hardware/board/controller_profile.omg) in the isolated controller. The [view adapter](view_review.omg) supplies two 28 × 4 grids from the board outline and thickness. [Fabrica](https://github.com/CathedralOS/Fabrica/blob/main/source/design/metrology/README.md#sightlines-to-a-protected-face) checks the first surface along +Z at each cell centre. A shell or cap has to intercept the ray before the target. Check validity, both PCB counts, misses and total coverage.
- `GATE_15_UNDERSIDE` targets the eight-millimetre band beside each straight and sloping edge on the solder side. Cast one 8 × 4 grid per edge from each of two directions, displaced (±22, −32, −44) mm from the sample in controller coordinates. Only the two shells and the two shoulder keys qualify as cover. The old shells in `832e24b7` exposed six PCB samples per side even when all 224 horizontal rays were blocked. `GATE_15_REAR_TRAVEL` repeats both sets at half and full stroke.

On the NUS-005.r2 assets, the earlier partial scene scan counted 1,844 near and 4,366 far candidates. After correcting the bucket search and hash collisions, that same partial stream produced 2,017 near and 5,187 far candidates. The first 16 hits alone cannot characterize the scene. These results still require inspection of visibility, board artwork, component stacks and mating geometry.

On r5, Gate 13 examined 168,653 eligible triangles in the assembled scene and found 9,948 near and 16,304 far candidate pairs. Neither scan reported lost storage, truncated queries, duplicate triangles or aligned coplanar pairs. The candidates include opposing contacts, close nonzero gaps and, in the far profile, depth-biased artwork. Keep the scene verdict blocked pending review. Pair counts alone cannot establish a count of physical intersections.

All five clearance and four closed-state rules ran. Gate 14 recorded 7,456 raw edge warnings. Eight matched explicit board corners. Of the 7,448 outstanding, 2,456 belong to the controller upper and 1,157 to the lower. The smoothness screen includes designed edges and requires review of the actual face roles. The original Gate 15 found no hits in 1,144 rays aimed at the combined bounds of the motherboard and controller board.

### Visibility on r5

Run from the Nostalgia root with the [compiler setup](../../../tools/n64_cad_compile/README.md#toolchain). The program writes into `site` in its current working directory and saves additional views under `/tmp`. Use a separate output directory when preserving an earlier overview.

```sh
omega build --offline --build-dir build/view-check apps/workbench/nus001/view_check_build.omg
mkdir -p build/view-review/site
(cd build/view-review && ../view-check/nus001_view_check)
```

Expect exit 1 and `scene_checks=0` on the r5 assets. The revised bench scan returns six hits in 2,288 rays. Four hit part 38 on the controller. The two part 4 hits pass through the second cooling slot from the rear on each side. They land on the AV and power connector housings at Y = 21.95 mm, Z = −65.65 mm. Those housings share the motherboard ID. Keep the raw observations until the scene distinguishes those components.

In r5 the isolated controller gave six part 38 hits in 1,144 rays, including two views hidden by the desk on the bench. The dedicated rear check reached the PCB directly at 106 of 112 left samples and 104 of 112 right samples. Fourteen samples hit cover and none missed. Compare `/tmp/n64_profile_ctrl_left.png` with [the shoulder dimensions](../../../tools/n64_cad_compile/controller/README.md#rear-openings). The new [shoulder keys](../../../tools/n64_cad_compile/controller/shoulder/README.md) use separate IDs. `GATE_15_REAR_TRAVEL` checks motion and the same sightlines at half and full stroke.
