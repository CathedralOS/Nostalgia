# Apogee

An original orbital survey satellite for the [Xbox 360 probe](../../../apps/xbox360_probe/README.md).
The guest updates constants in a PM4 indirect buffer with VMX128, advances
the GPU ring and polls for completion. Vertex shaders transform the hull
and light its faces. Pixel shaders sample bilinear textures and add sky
glow. The XEX contains meshes, tiled textures, code and a repeating table
of poses. No game or console files are needed.

## Capture an orbit

Run from the Nostalgia root with a sibling Silicon checkout. Use Python
3.10+ with NumPy, the Omega SDK and optionally FFmpeg for video.

```powershell
omega build --offline --build-dir build/xbox360 apps/xbox360_probe/build.omg
python -B -m tools.xbox360.apogee.build build/xbox360/Apogee.xex --width 1280 --frames 180
./build/xbox360/omega-program.exe --replay 1 build/xbox360/Apogee.xex build/xbox360/orbit.ppm
python -B -m tools.xbox360.apogee.verify build/xbox360/omega-program.exe build/xbox360/Apogee.xex --frames 180 --movie build/xbox360/orbit.mp4
```

The [verifier](verify.py) checks every frame for uniqueness, then exact
rollover and a checkpoint after the ring wraps. Omit `--movie` to skip
FFmpeg. The clip plays at 30 fps. Software rendering is offline and may
take several minutes. For a shorter test use `--width 480 --frames 12`
when building and pass the same frame count to the verifier.

## Follow a draw

- [build.py](build.py) defines the shader programs, camera orbit, lighting and
  draw order. The [assembler](../xenos/assemble.py) emits packed Xenos
  instructions. [Guest linking](../copperwing/guest.py) provides the PPC
  loop and two video imports.
- [satellite.py](satellite.py) models the survey vehicle and its
  [material atlas](atlas.py). [world.py](world.py) builds the planet and
  curved sky strips with [procedural maps](maps.py).
- The [shader guide](../../../consoles/xbox360/xenos/shader/README.md)
  describes supported microcode and texture layouts. This homebrew uses
  a full-target viewport, one sampled texture per draw and synchronous
  presentation.

## Independent image check

```powershell
python -B -m tools.xbox360.apogee.reference build/xbox360/omega-program.exe
```

[reference.py](reference.py) checks three 480×270 frames. It shares
source geometry, texture maps and poses with the builder. It computes
projections, barycentric coordinates, nearest-depth selection, lighting
and filtering separately in NumPy, directly from those inputs. Double
precision and edge ties can differ from the device's binary32 and
top-left fill rules. The test limits the fraction of pixels with any channel
off by more than two to 0.06%, and mean absolute channel error to 0.05
on a scale of 0 through 255. The [quad check](../xenos/verify.py) tests
sampling separately with analytically derived coordinates.

## Exercise shader branches and eDRAM

```powershell
python -B -m tools.xbox360.apogee.build build/xbox360/Resolve.xex --resolve --width 1280 --frames 120
python -B -m tools.xbox360.apogee.verify build/xbox360/omega-program.exe build/xbox360/Resolve.xex --frames 120
python -B -m tools.xbox360.xenos.compare build/xbox360/omega-program.exe
```

The [guest](../xenos/resolve.py) calls MmAllocatePhysicalMemory and
MmGetPhysicalAddress and patches the indirect buffer with the result.
It draws into [eDRAM](../../../consoles/xbox360/xenos/README.md) at tile 7,
issues a rectangle copy, then compares four words of the tiled result
against the primary using PowerPC loads. A mismatch stops the guest.
Halfway through each orbit a boolean switches the pixel program to a
subroutine that exchanges red and blue. Both surfaces share the probe's
16 MiB RAM, so the largest supported preset for this variant is 1280×720.

The [comparison](../xenos/compare.py) compares every RGB byte with the
original path for four poses plus wrap, replays the alternate shader
and checks six malformed copy commands.
