# Genesis (`MK-1601` / `MK-1650` / `MK-1600`) Solid-Kernel CAD Compiler

Pure-Omega B-Rep/CSG solid compiler built on `CathedralOS/Fabrica`'s `solid_kernel` + `parting.omg` + `finish.omg` + `solid_export.omg`.

## Compiled Watertight 2-Manifold FCAD v4 Assets (12 parts)

| Target | Asset File | Solid Description |
| --- | --- | --- |
| `console` | `gen_console_top_asset.omg` | Sculpted `MK-1601` upper shell (`278.1 x 214.6 x 57.2 mm`) w/ circular dome crown, cartridge slot, 14 cooling louvers, `VOLUME`/`POWER`/`RESET` bores, 6 upper screw bosses |
| `console` | `gen_console_bottom_asset.omg` | Undercut lower tub w/ stepped interlocking parting lip, `PHONES` & dual DE-9 cutouts, right Sega CD bay cutout, rear I/O ports, 6 M3 screw towers, 6 `VA6` standoffs, 4 corner feet |
| `trim` | `gen_exp_cover_asset.omg` | `0.000 mm` flush contour-matched right-side Sega CD expansion cover (`BOOL_INTERSECT` with master hull) |
| `trim` | `gen_rf_shield_asset.omg` | Internal stamped steel EMI shield over `VA6` mainboard w/ cart slot & heatsink openings |
| `controls` | `gen_btn_reset_asset.omg` | Textured light-gray `RESET` push button w/ captive skirt |
| `controls` | `gen_pwr_slider_asset.omg` | Black `POWER` slide switch knob w/ captive skirt |
| `controls` | `gen_vol_slider_asset.omg` | Ridged black `VOLUME` thumb slider w/ captive skirt |
| `controller` | `gen_ctrl_upper_asset.omg` | Sculpted crescent boomerang `MK-1650` upper clamshell w/ D-pad dish, gloss button well, `START` & `A`/`B`/`C` bores |
| `controller` | `gen_ctrl_lower_asset.omg` | Sculpted lower clamshell w/ 6 recessed rear Phillips screw wells & cord grommet notch |
| `controller` | `gen_ctrl_dpad_asset.omg` | Floating circular concave 8-way saucer D-pad w/ raised cross + captive flange |
| `cart` | `gen_cart_front_asset.omg` | Arched-top `MK-1600` cartridge front shell w/ side grip ribs & label recess |
| `cart` | `gen_cart_back_asset.omg` | Arched-top `MK-1600` cartridge back shell w/ twin security screw wells & bottom edge opening |

## Usage

```sh
omega build --offline --build-dir build/genesis_cad_compile tools/genesis_cad_compile/build.omg
./build/genesis_cad_compile/genesis_cad_compile all
```
