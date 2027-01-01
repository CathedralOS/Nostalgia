# NUS-001 memory bay

`assembly.omg` places the Expansion Pak and Jumper Pak modules in the same card-edge socket. The renderer selects one at a time. The shared board datum controls tongue depth and registration.

## Lid removal

[The release assembly](release.omg) defines the lid pivot, rocker axis and torsion load in millimetres. The renderer applies [joint transforms](assembly.omg) in centimetres. The rocker is joint 72 under lid 12, which follows the upper shell. A cylindrical spring wire remains on the lid. Its cylindrical envelope is invariant during elastic twist.

| Explode factor | Motion relative to the upper shell |
| --- | --- |
| 0 to 0.10 | Press the rocker to withdraw the rear toe |
| 0.10 to 0.20 | Tip the lid 0.095 rad to clear both front hooks |
| 0.20 to 0.55 | Lift 15.3125 mm |
| 0.55 to 0.75 | Release the rocker and level the lid as it rises |
| 0.75 to 1 | Finish the lift to 35 mm |

The display factor also moves the shell and internal parts. The table describes service of the lid relative to its seat. Reinstall in reverse. Run [MemoryBayTests](../../../../../../tools/n64_mechanics/README.md) to exercise the actual pose matrices. See the [tooling](../../../../../../tools/n64_cad_compile/console/expansion/README.md) for stock, assembly and physical limitations.
