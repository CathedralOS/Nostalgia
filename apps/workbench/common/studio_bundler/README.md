# Publish the offline workbenches

[Pages](../../../../.github/workflows/pages.yml) serves the checked-in [site](../../../../site) without compiling it. A source correction takes effect there only when the corresponding pages are rebuilt.

## Inputs

Use the [Linux Omega setup](../../../../tools/n64_cad_compile/README.md#toolchain) at `1b28fc30fa50a30b9b752e21bd0f390475aaca51`. Use sibling checkouts of Nostalgia, Fabrica, Silicon, Gui, Scribe and Vector. The bare-board refresh of the eleven companions to NUS-001 used these revisions.

| Input | Revision |
| --- | --- |
| Fabrica | `70103359aca968824b30e29f6a73108f2d814364` with [the placement review change](https://github.com/CathedralOS/Fabrica/commit/f9f150081ba405816e8bc838aa6881724820beeb), tree `c53fdfe06e8c4a7e8e4113c1a8e9728d54734f5d` |
| Silicon for SCPH-1001 | `c3f6087c32984c0a515e5ffdb78ecf09c4138653` includes the COP2 GTE |
| Silicon for the other ten | `c6d6c5d191b3751e9e7febacefe024c3d22c2b12` |
| Scribe | `70bbe960afb662e89ed0af85a891064327514ce4` |
| Vector | `0ff3b90986743a7820c89980793a7142c13097db` |
| Gui for the Wasm modules | `dcf892086f1863183790d786ff73ea4dc6776231` |
| Gui for building **and running** the bundler | `7204510afa675f8de8073b138add5bb5a26c5432` |

The [bundler](studio_bundler.omg) compiles shaders from the sibling modules and reads their matching web host files at runtime. Gui `25ecf62` reintroduced the reserved WGSL field name `meta`. The shader in Gui `dcf8920` fails Dawn validation at five locations. Keep the bundler on the listed web revision until a replacement has passed shader compilation. Use separate checkout directories for the module build and the bundler, each with its own sibling Gui.

The bundler checks the embedded GUI shader with [the same field check](../../../../host/web/web.omg) as the [page verifier](../../../../tools/perceptual_qa/report/web_bundle_check.omg). It exits before writing a page when a reserved `meta` field is present. Rebuild the bundler with the shader revision above. Replacing the JavaScript alone leaves the compiled shader unchanged. Inspect the actual output with the page verifier and a shader compiler too.

## Rebuild

From the module tree's Nostalgia root, select the target's [build plan](../../README.md). For example, DOL-001 uses a separate Wasm directory. AGB-001, AGS-101, CGB-001 and SCPH-1001 use `wasm_build.omg` directly in the model directory.

```sh
omega build --offline --target wasm32_freestanding --build-dir build/dol001/wasm apps/workbench/dol001/wasm/build.omg
```

From the bundler tree's Nostalgia root, use the same sources and an absolute path to the module. In this example `MODULE_ROOT` is the other Nostalgia checkout.

```sh
omega build --offline --build-dir build/studio_bundler apps/workbench/common/studio_bundler/build.omg
build/studio_bundler/nostalgia_studio_bundler dol001 "$MODULE_ROOT/build/dol001/wasm/dol001_workbench.wasm" site/dol001.html
```

## Let an idle page sleep

The [bundler](studio_bundler.omg) looks for a function named `needs_tick` in the [Wasm export table](../../../../host/web/exports.omg). Only a module that exports it receives the [scheduling hooks](host_template.omg) and [browser adapter](frame_demand.js). Keep device-specific decisions in Omega. The [NUS-001 clock](../../nus001/README.md#park-the-browser-frame-loop) is the first implementation.

| Result from `needs_tick(session)` | Host action |
| --- | --- |
| 0 | Stop scheduling until an input or host operation wakes the page. |
| 1 | Request the next frame. Present changes reported by `paint`. |
| 3 | A GPU dispatcher also has work. Let the GPU consume a timed step even with a clean paint mask. |

Keep host calls that can deliver input or complete asynchronous work in the adapter's wake list. Check the clock again after GPU submission. A connected pad still needs polling because browsers only send connection events. A hidden tab cancels even that poll. Parking flushes and suspends the audio sink. New PCM resumes it. The browser owns these operations and the refresh timestamps. Omega owns the simulation step count and the decision to sleep.

To verify, record an unloaded workbench in the browser performance panel. After the first frame settles, expect no recurring animation frame callbacks, GPU submissions or audio processing with no pad attached. Drag, release, resize and change tabs. Verify one redraw on return, then silence. With a pad attached, verify a stationary pad adds no paint calls. Try media load, pause, delayed graphics initialization and audio resume after a long pause. Check the graphics fallback canvas size after losing a device.

## Check the candidate

From the root containing the refreshed pages, run the standalone [release check](../../../../tools/perceptual_qa/report/check_build.omg). This target needs Omega and the local web host only. It shares the [bundle suite](../../../../tools/perceptual_qa/report/bundle_suite.omg) with [perceptual QA](../../../../tools/perceptual_qa/build.omg).

```sh
omega build --offline --compare-tests --group PageTests::run --psi-work-budget 15000000 --build-dir build/pages tools/perceptual_qa/report/check_build.omg
build/pages/nostalgia_check_pages
```

* The [reader](../../../../tools/perceptual_qa/report/web_bundle_check.omg) decodes each Wasm payload and checks its export table and known legacy order strings. It inspects shader framing, both observed forms of the reserved field and the embedded SCPH-1001 BIOS. These are static regression checks. Compile the shaders in a WebGPU implementation and test the WebGL 2 and CPU paths as well.
* Open each rebuilt workbench and verify the initial scene, controls and PCB tab. Exercise each available Gerber action, including accessories. Inspect the actual downloads. A two-layer board has nine files and a four-layer board eleven. Both contain separate plated and unplated drill files. Reject any automatic BOM, pick-and-place or paste file.
* These board exports support simulation and layout review. Use the separate [NUS-005 route and readback procedure](../../../../tools/n64_routing/README.md) for its unpowered prototype.
