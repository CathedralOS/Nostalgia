# Copperwing

A six-second flight over a sunset bay for the [Xbox 360 probe](../../../apps/xbox360_probe/README.md).
The original test XEX runs entirely in the emulator's homebrew profile.

## Run from the Nostalgia root

```powershell
omega build --offline --build-dir build/xbox360 apps/xbox360_probe/build.omg
python -B tools/xbox360/copperwing/build.py build/xbox360/plane.xex --width 1280
./build/xbox360/omega-program.exe --replay 8 build/xbox360/plane.xex build/xbox360/flight.ppm
python -B tools/xbox360/copperwing/verify.py build/xbox360/omega-program.exe
```

Use Python 3.10 or newer. The builder needs only the standard library. Widths
640, 960, 1280 and 1920 produce 16:9 output. The default loop is 180 frames.
The verifier compares every frame of the ring and direct paths at 960×540,
checks that all 180 frames differ, checks rollover and compares a replayed
frame with the uninterrupted stream.

For video, send the stream to FFmpeg using a binary-safe pipe in cmd.exe
or PowerShell 7.4 or later.

```powershell
./build/xbox360/omega-program.exe --stream 180 build/xbox360/plane.xex | ffmpeg -f image2pipe -framerate 30 -vcodec ppm -i - -c:v libx264 -crf 16 -pix_fmt yuv420p build/xbox360/flight.mp4
```

## Follow the guest

- [build.py](build.py) assembles meshes, projection matrices and layer offsets.
  [aircraft.py](aircraft.py) models the plane, [bay.py](bay.py) supplies the
  coastal scenery and [mesh.py](mesh.py) indexes colored vertices.
- [guest.py](guest.py) places code at 0x82001000, PM4 at physical 0x2000 and
  scanout at physical 0x800000. It links an original instruction loop and data
  with the [XEX builder](../xex.py). The file contains no rendered frames.
- On each iteration the PPC guest translates background vertices using
  vaddfp128 and computes three vmsum4fp128 dot products per aircraft vertex.
  It performs perspective division in scalar floating point, writes the
  resulting screen vertices, then submits indexed draws.
- By default the guest calls two [video imports](../../../consoles/xbox360/core/video.omg)
  to configure a 32-dword ring and readback. Each frame it queues an
  indirect buffer, writes CP_RB_WPTR and checks completion in RAM. The
  ring wraps every eight frames. Pass `--direct` to build.py to submit
  the same draws with the homebrew system call instead.
- [Xenos](../../../consoles/xbox360/xenos/README.md) fetches the guest buffers,
  rasterizes the triangles and depth-tests the aircraft. The host only reads
  resolved pixels for capture. The scene uses precomputed transformation
  tables and a fixed vertex layout, without game data or a commercial kernel.
