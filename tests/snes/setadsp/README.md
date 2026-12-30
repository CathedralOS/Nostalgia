# SETA DSP replay checks

[ST010 and ST011](../../../consoles/snes/core/chips/setadsp/README.md) both use a 52 KiB image. Match the SHA-256 values below before testing. The [research archive](https://www.caitsith2.com/snes/dsp/) describes the firmware dumps. The [loader](../../../apps/snes/host/firmware.omg) checks the option and size. It cannot distinguish two same-sized files by content. Game and firmware images stay outside the repository.

| Input | SHA-256 |
| --- | --- |
| F1 ROC II (U) | `405c33f64701faf40963a4e6a2d0d69420e6751caf436387ddd3e145b25ed46c` |
| Exhaust Heat II (J) | `1c78d8208a05cbfe88ee019edbc3a0c9cdabfd2b62089ca119215bbc7e581611` |
| ST010 | `fa9bced838fedea11c6f6ace33d1878024bdd0d02cc9485899d0bdd4015ec24c` |
| Hayazashi Nidan Morita Shougi (J) | `85825a75ef662b28d0111c0462ec3c34234da1d78d10472b8022fcba3b9eaed5` |
| ST011 | `8b2b3f3f3e6e29f4d21d8bc736b400bc988b7d2214ebee15643f01c1fee2f364` |

## Reviewed positions

Start from empty save RAM. The racing tapes use the same menu and name entry inputs through field 2,400. [Throttle](throttle.sgc) then holds B and [coast](coast.sgc) holds A. The car leaves the track without steering. The [shogi tape](center.sgc) advances the center pawn twice. Both opposing moves come from the computer.

| Game | Tape | Field | Observation | PPM SHA-256 prefix |
| --- | --- | ---: | --- | --- |
| Morita Shougi | Center | 1,460 | Initial board, human to move | `a3ff32942f1d8ccb` |
| Morita Shougi | Center | 2,200 | 5g–5f and 3c–3d, center pawn selected | `706ae34e4f7d8938` |
| Morita Shougi | Center | 2,870 | 5f–5e and bishop 2b–3c, human to move | `7f44175d5c89d9a2` |
| F1 ROC II | Throttle | 2,130 | Qualifying banner | `3cc13307d561b09a` |
| F1 ROC II | Throttle | 3,400 | 149 km/h beyond the starting line | `7032dd4188cebfd7` |
| F1 ROC II | Coast | 3,400 | Stationary at the starting line | `4674523117d1b009` |
| Exhaust Heat II | Throttle | 3,400 | 148 km/h beyond the starting line | `ffab49a37704194f` |

On the earlier build at `edaef4d` the same inputs left Morita Shougi with an empty board and F1 ROC II with a corrupted track. Both had shown menu animation during a short scan. The new results establish two computer replies and input-dependent motion in qualifying. They leave full matches, complete races and hardware accuracy open.

## Reproduce

Use the [catalog](../catalog/README.md) and [player builds](../../../docs/snes/README.md#play). The catalog digests below cover the native pixel values before conversion to PPM. Specify the exact archive member to distinguish the two racing releases.

```sh
catalog=build/catalog/omega-program
games="$HOME/Games/SNES"
race="$games/F1 ROC II - Race of Champions.7z"
shogi="$games/Hayazashi Nidan Morita Shougi.7z"
usa="F1 ROC II - Race of Champions (U).smc"
japan="Exhaust Heat II - F-1 Driver no Kiseki (J).smc"
st010=build/nec/st010.rom
st011=build/nec/st011.rom
"$catalog" --check tests/snes/setadsp/center.sgc 3aa6b212f96c6b41 --st011 "$st011" "$shogi" 1460
"$catalog" --check tests/snes/setadsp/center.sgc ee69a1efa86a4c8d --st011 "$st011" "$shogi" 2200
"$catalog" --check tests/snes/setadsp/center.sgc 4abc0296b5f68c16 --st011 "$st011" "$shogi" 2870
"$catalog" --check tests/snes/setadsp/throttle.sgc 6e193018803c4e51 --st010 "$st010" "$race" 2130 "" "$usa"
"$catalog" --check tests/snes/setadsp/throttle.sgc f2cf4a4f223a9975 --st010 "$st010" "$race" 3400 "" "$usa"
"$catalog" --check tests/snes/setadsp/coast.sgc 208180089a998266 --st010 "$st010" "$race" 3400 "" "$usa"
"$catalog" --check tests/snes/setadsp/throttle.sgc 0d4d0981417f6dac --st010 "$st010" "$race" 3400 "" "$japan"
7zz x -so "$race" "$usa" | build/engine/omega-program 3400 --st010 "$st010" --verify tests/snes/setadsp/throttle.sgc >build/qualifying.ppm
7zz x -so "$shogi" | build/engine/omega-program 2870 --st011 "$st011" --verify tests/snes/setadsp/center.sgc >build/center.ppm
```

All seven positions passed checkpoint replay. For a control run, I built a separate copy of Silicon at `8220ee0` with `run` dispatching directly to `execute` in [cpu.omg](https://github.com/CathedralOS/Silicon/blob/8220ee0/processors/upd96050/cpu.omg). This steps every DSP cycle. The 3,400-field US throttle run and the 2,870-field shogi run matched their optimized counterparts byte for byte in the final PPM and headless verification log. Those logs include PCM digests `e180ec4e6c389526` and `9455f5d5510f5f27` respectively, DSP PC and cycles, port counts and shared RAM access counts.

## Timing

On macOS ARM64 I timed the native headless player with appended firmware and the same tapes, without checkpoint verification or tracing. The two builds ran in the order optimized, direct, direct, optimized. Each pass ran F1 ROC II then shogi. All eight final PPM files matched the corresponding verified pictures. The table uses user CPU seconds from `/usr/bin/time -p`. Percentages compare the two-run means for the entire player.

| Game | Fields | Direct (s) | Optimized (s) | CPU time saved |
| --- | ---: | --- | --- | ---: |
| F1 ROC II | 3,400 | 10.81, 11.30 | 7.79, 8.05 | 28% |
| Morita Shougi | 2,870 | 8.14, 8.50 | 5.49, 5.64 | 33% |

These runs include menus and firmware waits. Desktop frame pacing, sustained racing and longer computer searches require separate measurements.
