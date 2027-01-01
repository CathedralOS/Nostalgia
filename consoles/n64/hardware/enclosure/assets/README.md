# `enclosure/assets/` — Compiled Guaranteed-2-Manifold `solid_kernel` `FCAD` v1 Assets (`NUS-001` & `NUS-005`)

Every shell in this folder is a compact welded `FCAD` v1 binary/Base64 pure-Omega asset compiled offline by `Nostalgia/tools/n64_cad_compile` directly from Fabrica's guaranteed-2-manifold `solid_kernel` CSG pipeline (calibrated offline against 1:1 OEM scans & STEP geometry — ZERO decimated laser-scan triangle soup, ZERO open edges, ZERO OEM trademarks):

| File | Function | Pipeline | Geometry |
|---|---|---|---|
| `n64_console_top_asset.omg` | `n64_console_top_b64()` | `solid_kernel` zero-pole Coons `MasterSolid` -> parting split -> cavity hollow (`2.2 mm`) -> exact CSG cutouts | `23,494` tris, `0` open edges, `chi=-42`, 17 crescent vents, tapered cart chute, stepped Exp Pak bay, canted POWER/RESET, 4 Joybus arches |
| `n64_console_bottom_asset.omg` | `n64_console_bottom_b64()` | `solid_kernel` shared `MasterSolid` -> parting split (`0.15 mm` shadow seam) -> cavity hollow -> exact CSG cutouts | `13,104` tris, `0` open edges, `chi=-68`, 4 Joybus arches, 28 side louvers, rear PSU/AV bays, 64DD EXT bay, 6 Gamebit wells |
| `n64_ctrl_upper_asset.omg` | `n64_ctrl_upper_b64()` | PIA-fitted 250-vert closed `SubdCage` -> f64 Level-2 Catmull-Clark `MasterSolid` -> 3D parting split -> cavity hollow (`1.8 mm`) -> CSG | `13,398` tris, `0` open edges, `chi=-16`, surface-aligned D-pad dish + cross, etched C-groove, smooth bores, curved L/R pockets |
| `n64_ctrl_lower_asset.omg` | `n64_ctrl_lower_b64()` | Shared closed `MasterSolid` -> 3D parting split (`0.16 mm` seam) -> cavity hollow -> `UNION` hollow U-notched Pak chimney -> CSG | `12,374` tris, `0` open edges, `chi=-2`, U-notched Pak chimney + 32-pin slot, matching L/R pockets, Z-slot, 7 countersunk screw wells |
| `n64_port_female_asset.omg` | `n64_port_female_b64()` | `loopj/N64_ControllerPort_Female.step` (`38/38` B-Rep faces) | `1,320` analytic B-Rep tris |
