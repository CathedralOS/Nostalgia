# Nostalgia multigrid

Run a 4×4 grid of emulated consoles. Start in [main.omg](main.omg) for program entry and ROM selection.

## Following a frame

1. [Configuration](startup/config.omg) parses arguments. [Cartridge loading](startup/cartridges.omg) checks files and packs directory entries. [N64 loading](startup/n64_roms.omg) handles `--n64-rom`, the legacy search paths and a built-in fallback.
2. The [driver](runtime/driver.omg) holds backing pages until the [worker pool](pool.omg) shuts down. It chooses [interactive](runtime/interactive.omg) or [smoke](runtime/smoke.omg) mode.
3. [Input and presentation](host/events.omg) connect the loop to the window. [Rendering](render.omg) composes the cells. [GPU presentation](gpu_present_host.omg) submits the surface.

Keep file access in startup, worker lifetime in the driver, and per-frame input and rendering in the loops. For a new command-line option, follow the value from configuration through main to the driver.

## Build and run

From the repository root on Linux or macOS, with the Omega SDK configured, run

```sh
omega build --offline --build-dir build/multigrid apps/multigrid/build.omg
./build/multigrid/nostalgia_multigrid --mode mixed
./build/multigrid/nostalgia_multigrid --mode gba --rom "/path/to/game.zip"
```

Click a cell to focus it. Use the arrows for the directional pad, Z and X for A and B, Enter for Start, Backspace for Select, and A and S for the shoulder buttons. Space pauses the grid and Escape quits.

## Smoke checks

```sh
./build/multigrid/nostalgia_multigrid --mode mixed --headless-smoke --smoke-frames 12
./build/multigrid/nostalgia_multigrid --mode gba --headless-smoke --smoke-frames 12
./build/multigrid/nostalgia_multigrid --mode gbc --headless-smoke --smoke-frames 12
./build/multigrid/nostalgia_multigrid --mode mixed --smoke-test 120
```

Check `smoke_ok`, `cells_crashed` and the active cell count. Compare `xor_fb_hash` for the same inputs and frame count. The composed `surface_hash` includes live timing text. The last command also exercises window presentation. For N64 checks use `--mode n64`, `--mode n64-8` or `--mode all`. These modes warm up for 240 frames before measurement.
