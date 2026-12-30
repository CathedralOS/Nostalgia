# Cx4 verification

## Constant table

[main.omg](main.omg) serializes the same [generated table](../../../consoles/snes/core/chips/cx4/constants.omg) the processor reads, low byte first. All 3,072 bytes matched the [ares Cx4 reference](https://github.com/ares-emulator/ares/blob/master/mia/Firmware/Super%20Famicom/cx4.rom), SHA-256 `ae8d4d1961b93421ff00b3caa1d0f0ce7783e749772a3369c36b3dbf0d37ef18`. Run these commands from the repository root. The last command expects a local reference copy.

```sh
omega build --offline --build-dir build/cx4 tests/snes/cx4/build.omg
build/cx4/omega-program >build/cx4/table.bin
shasum -a 256 build/cx4/table.bin
cmp build/cx4/table.bin build/cx4/reference.rom
```

## Gameplay tapes

At `a34a492` both US cartridges had the same field-320 digest, `faf7ff38f5ae08b0`, and the same black field-900 picture with [one Start press](../start.sgc). The neutral scan counted both as changing. With the [Cx4 board](../../../consoles/snes/core/chips/cx4/README.md) they reach distinct introductions. At field 900 X2 had completed 86 DSP launches and 1,024 table reads. X3 had completed 62 launches and 1,144 table reads.

[Start](start.sgc) presses Start at fields 520, 850, 1,030 and 1,230. Its second press changes the timing of the introduction. Both field-900 pictures with those extra inputs are black during a transition. The two introduction checks below use only the first press.

* [X2 advance](advance2.sgc) branches from Start at field 2,200. It fires, moves right and jumps into the building. With no further input, the player stays outside under fire.
* [X3 dialogue](dialogue.sgc) advances the early dialogue and leaves the player standing. [X3 advance](advance3.sgc) adds movement, firing and jumping from field 3,850.

All 14 positions passed headless checkpoint replay. The table gives the first 16 hex digits of each PPM SHA-256. The catalog checks below use the native pixel digest.

| Release | Tape | Field | Visible result | PPM |
| --- | --- | ---: | --- | --- |
| X2 US | One Start | 900 | Riders with introduction text | `7d732cf214eabf0d` |
| X3 US | One Start | 900 | City skyline with introduction text | `621384f9577989de` |
| X2 US | Start | 2,200 | READY outside the gate | `cf4f490bceec73f8` |
| X2 US | Start | 2,470 | Explosions outside the gate, low health | `7159ce9c40bb7ed6` |
| X2 US | Advance | 2,270 | Shot and explosion on the cannon | `ae05657d64394b35` |
| X2 US, Europe, Japan | Advance | 2,470 | Running inside, full health | `7b275132806e3228` |
| X3 US | Start | 2,470 | Helicopter over the city | `899fb751c25d503a` |
| X3 US | Dialogue | 3,908 | Standing outside | `590fff012b835734` |
| X3 US | Advance | 3,908 | Airborne in front of the tower | `a9831b9af1843573` |
| X3 Europe | Advance | 3,908 | Airborne, different health and background | `fe21399163a3ecc5` |
| X3 Japan | Advance | 3,908 | Airborne, further along the wall | `2fe76974acf200f5` |
| X3 US | Advance | 4,060 | Inside beside a gun turret | `80fff2678f0ebb66` |

The [checkpoint test](../../../consoles/snes/lab/tests.omg) saves during the seventh byte of a page fill, detects a changed cache byte and replays through halt. These are reproducibility and input checks. Complete stages, all cartridge programs and console-equivalent timing remain unverified.

## Inputs

| Image | SHA-256 |
| --- | --- |
| Mega Man X 2 (U) [!] | `f3246755f608a1e1dc9c848b61da3b824c7853b29b3be40df6fc7f2793a887ed` |
| Mega Man X 2 (E) [!] | `77f9ac4a2fb008129e7785a9955ce17e5b7d8de8d09f921c5da09619a0d7a73f` |
| Rockman X 2 (J) | `bdf02761180720ab88deeb5ad0de162019fdbf54d87dfdaef569337b9cbd415a` |
| Mega Man X 3 (U) [!] | `65b03268afac296330e8ff8d60dd0825879e13ed658b37713c034a3bd074f1d7` |
| Mega Man X 3 (E) [!] | `be634a0dd55bacb7f608d4db01362d6e87f35a9e4ef63cfe7bc49c725d2b2c65` |
| Rockman X 3 (J) | `c477282947b4de4e23afaa99fbf3ca7613ec6b31c1755e616d6dce7aeeeb66d6` |

## Reproduce

Build the [catalog](../catalog/README.md) and [headless player](../../../docs/snes/README.md#verify-or-capture-a-field). The default archive selection picks the US releases in this set.

```sh
catalog=build/catalog/omega-program
games="$HOME/Games/SNES"
x2="$games/Mega Man X 2.7z"
x3="$games/Mega Man X 3.7z"
"$catalog" --check tests/snes/start.sgc 6455617b5a85eb50 "$x2" 900
"$catalog" --check tests/snes/start.sgc b9859c44e465ada7 "$x3" 900
"$catalog" --check tests/snes/cx4/start.sgc c4673a150fac6daa "$x2" 2200
"$catalog" --check tests/snes/cx4/start.sgc c30e591a51b52fa9 "$x2" 2470
"$catalog" --check tests/snes/cx4/advance2.sgc 38f2eea0756190bf "$x2" 2270
"$catalog" --check tests/snes/cx4/advance2.sgc b729dc9089d1de5c "$x2" 2470
"$catalog" --check tests/snes/cx4/start.sgc 1f9ae6b5731bb115 "$x3" 2470
"$catalog" --check tests/snes/cx4/dialogue.sgc 741e182f802fce7e "$x3" 3908
"$catalog" --check tests/snes/cx4/advance3.sgc a4632d9b7affd6a6 "$x3" 3908
"$catalog" --check tests/snes/cx4/advance3.sgc 97ec4469a2d7252f "$x3" 4060
"$catalog" --check tests/snes/cx4/advance2.sgc b729dc9089d1de5c "$x2" 2470 "" "Mega Man X 2 (E) [!].smc"
"$catalog" --check tests/snes/cx4/advance2.sgc b729dc9089d1de5c "$x2" 2470 "" "Rockman X 2 (J).smc"
"$catalog" --check tests/snes/cx4/advance3.sgc 8700cf1b5739c713 "$x3" 3908 "" "Mega Man X 3 (E) [!].smc"
"$catalog" --check tests/snes/cx4/advance3.sgc 09c5d123fbb3f9a1 "$x3" 3908 "" "Rockman X 3 (J).smc"
7zz x -so "$x2" "Mega Man X 2 (U) [!].smc" | build/engine/omega-program 2470 --verify tests/snes/cx4/advance2.sgc >build/x2.ppm
7zz x -so "$x3" "Mega Man X 3 (U) [!].smc" | build/engine/omega-program 4060 --verify tests/snes/cx4/advance3.sgc >build/x3.ppm
```

## Throughput

I timed one native macOS ARM64 headless run of each US advance tape with `/usr/bin/time -p`, without tracing or checkpoint replay. X2 took 5.47 seconds for 2,470 fields and X3 took 9.83 seconds for 4,060 fields. Both final PPM files matched the verified runs byte for byte. These averages include the introductions. They do not measure worst-case gameplay, display pacing or latency.
