# N64 WebGPU audit

Run from the Nostalgia root so the tool can read `site/nus001.html`.
The [capture driver](capture/capture.omg) uses the macOS Brave path and
`/tmp`. The [loopback server](http_server.omg) launches headless Brave
with Metal. Even `--native-only` requires the live WebGPU capture.
It selects the native RDP as the first reference and can still request
a WebGL2 confirmation for an outlier.

```sh
omega build --offline --compare-tests --build-dir target/audit tools/n64_webgpu_audit/build.omg
target/audit/nostalgia_n64_webgpu_audit --rom game.z64 --script "260:120-130:1000:0:0" --out target/check.png
```

The [synthetic tests](tests.omg) run without a browser or ROM. For a live
run, use a ROM you have locally. The example stops at frame 260 and
presses the buttons in hexadecimal mask `1000` from frame 120 through 129.
See [script parsing](script.omg) for stick positions and the burst prefix.

## Following a result

1. [main.omg](main.omg) owns the buffers and routes the [options](requests.omg).
   [Batch mode](capture/batch.omg) reads `label|rom_path|script` lines with
   `--manifest` or runs one ROM at the frames in `--rolling 120,260`.
2. [One capture](capture/capture.omg) compares WebGPU against WebGL2 or
   the [native reference](capture/reference.omg). Use `--det-passes 2`
   to compare the middle rows of two independent WebGPU runs.
3. [Image operations](pixels.omg) handle cropping, resizing and the PNG
   panels. From left to right these show the reference, live output and
   four times the absolute RGB error. [Buffer helpers](buffers.omg) keep
   byte and filename writes within the supplied slices.
4. [Metrics](metrics.omg) computes the image flags printed by the
   [report](capture/report.omg). The `fc` bit mask combines SSIM (1),
   PSNR (2), channel skew (4), white or black output (8 or 16) and
   worst-row error (32). The capture adds missing or early telemetry
   (64) and inconsistent WebGPU runs (128). Check telemetry before
   interpreting a high similarity score.
