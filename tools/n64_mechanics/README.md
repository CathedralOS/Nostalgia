# Console mechanics tests

Run from the Nostalgia root with Fabrica checked out beside it. Use the project Omega revision.

```sh
omega build --offline --build-dir build/n64-mechanics --compare-tests \
  --group ConsoleMechanicsTests::run --psi-work-budget 1000000000 \
  tools/n64_mechanics/build.omg
```

This plan isolates the [console model](../../consoles/n64/hardware/enclosure/console/README.md) from emulator execution. The tests compare crown and shoulder slopes across transitions, triangulate the drilled substrate, check its dimensions, texture and four socket axes, and check six connector envelopes. The [Joybus tests](../../consoles/n64/hardware/enclosure/peripherals/joybus.md) also check the bored carrier, shroud, pin and split sleeve at their seated positions. Moving all four Joybus footprints by 0.20 mm must trip four clearance violations. The interpreter can take several minutes to triangulate the board.

The hardware audit in `consoles/n64/hardware/tests_audit.omg` covers DRC, connectivity, assembly exports and decoded mesh bounds. The CAD compiler checks the post and screw cross-sections on the generated solids.
