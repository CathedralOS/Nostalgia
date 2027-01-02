# Compiled PlayStation 1 Mechanical Parts (`FCAD` v4)

Regenerate these assets with [`tools/ps1_cad_compile`](../../../../../tools/ps1_cad_compile/README.md). Edit physical dimensions in [`scph1001_datums.omg`](../console/scph1001_datums.omg), [`scph1010_datums.omg`](../controller/scph1010_datums.omg), and [`scph1020_datums.omg`](../peripherals/scph1020_datums.omg).

Each module embeds a compact binary FCAD v4 mesh (float32 millimetres, encoded crease-aware shading normals, and dual-plane local + assembled ambient occlusion visibility) matching its exported binary STL and faceted STEP solid.

| Assembly | Parts |
| --- | --- |
| `SCPH-1001` Console | [Upper](ps1_console_top_asset.omg), [Lower](ps1_console_bottom_asset.omg), [CD-ROM Lid](ps1_cd_lid_asset.omg), [RF Shield](ps1_rf_shield_asset.omg) |
| Top-Deck Captive Plungers | [Power](ps1_btn_power_asset.omg), [Reset](ps1_btn_reset_asset.omg), [Open](ps1_btn_open_asset.omg) |
| `SCPH-1010` Digital Controller | [Upper Clamshell](ps1_ctrl_upper_asset.omg), [Lower Clamshell](ps1_ctrl_lower_asset.omg), [Segmented D-Pad](ps1_ctrl_dpad_asset.omg) |
| `SCPH-1020` Memory Card | [Top Shell](ps1_memcard_top_asset.omg), [Bottom Shell](ps1_memcard_bot_asset.omg) |
