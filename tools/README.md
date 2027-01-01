# Choosing a tool

| Task | Start here |
| --- | --- |
| Review a refactor | Check package edges with the [boundary scan](boundary_check/README.md) and compare paths, names and links with [source review](source_review/README.md). |
| Verify a workbench release | Run the [standalone page checks](perceptual_qa/report/check_build.omg) using the [release procedure](../apps/workbench/common/studio_bundler/README.md). |
| Reproduce a game problem | Start with the [ROM sweep](rom_sweep/build.omg) or [perceptual checks](perceptual_qa/build.omg). Record the image, input and frame count alongside the symptom. See the [NES kernel](nes/kernel/main.omg) for the NES-specific tool. |
| Measure handheld performance | Choose the [handheld benchmark](handheld_bench/README.md) for a system run or [GBA Tier 2](gba_tier2_bench/README.md) for translated blocks. |
| Investigate N64 divergence | Reproduce a game issue with the [N64 sweep](rom_sweep/n64/README.md) or [soak runner](n64_soak/README.md). Trace it with [replay](n64_replay/README.md) and [tapes](n64_tapes/build.omg). Use [hardware diagnostics](n64_torture/README.md) for test ROMs and execution profiles. |
| Isolate N64 output | Compare the [audio](n64_audio_audit/build.omg), [RDP](n64_rdp_audit/build.omg) and [WebGPU](n64_webgpu_audit/build.omg) plans. |
| Inspect physical hardware | See [N64 mechanics](n64_mechanics/README.md), [controller routing](n64_routing/README.md) and [CAD compilation](n64_cad_compile/README.md). |

Follow the [board map](../consoles/README.md) to change the emulated behavior.
