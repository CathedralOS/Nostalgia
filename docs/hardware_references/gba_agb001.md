# Game Boy Advance (`AGB-001`) — Sub-Millimeter Hardware Reference Dossier

Covers the original horizontal **Nintendo Game Boy Advance (`AGB-001`)**, **`AGB-CPU-01`–`10`** motherboard, display stack, controls, perimeter I/O, and Game Pak / battery cavities.

> **Coordinate Frame (Handheld Front Facing `+Z`):** `+X` right, `+Y` up (bottom edge at `Y = 0`), `+Z` front (screen face), centered on `X = 0`. Values in `mm` (`1.0 Fabrica unit = 10.0 mm`). Provenance tags: `[OEM]`, `[CALIPER]`, `[DERIVED]`.

---

## 1. Outer Envelope & Ergonomic Silhouette (`AGB-001`)

| Feature | Dimension (mm) | Provenance | Notes / CAD Rules |
|---|---:|---|---|
| **Overall Width (`W`)** | **`144.5`** | `[OEM]` | Horizontal palm-to-palm span (`X ∈ [-72.25, +72.25]`) |
| **Overall Height (`H`)** | **`82.0`** | `[OEM]` | Bottom lip to top shoulder crest (`Y ∈ [0.0, 82.0]`) |
| **Overall Thickness (`T`)** | **`24.5`** | `[OEM]` | Measured across rear AA battery belly to front screen bezel (`~21–22 mm` at thin outer palm grips) |
| **Mass** | `140 g` (dry) / `~186 g` (2× AA) | `[OEM]` | Matte ABS housing (Indigo, Glacier, Arctic, Fuchsia, Spice Orange, etc.) |
| **Shell Wall Thickness** | `~1.5–1.8` | `[CALIPER]` | Split along central perimeter parting seam into Front Faceplate + Rear Battery Shell + separate Left/Right textured side grip inserts |
| **Side Grip Strips** | Curved light-gray elastomeric/matte-ABS perimeter inserts | `[OEM]` | Continuous smooth organic curves along left and right edges (wrapping smoothly from L/R shoulders down to bottom corners — zero sharp box corners!) |

---

## 2. Front Faceplate Layout (Display, Controls, Speaker & LED)

| Feature | Position / Size (mm) | Provenance | Exact Physical Details |
|---|---|---|---|
| **Active LCD Area** | **`61.2 × 40.8`** (`2.9"` / `74 mm` diag) | `[OEM]` | 3:2 aspect ratio, `240 × 160 px` reflective TFT LCD, horizontally centered (`X = 0`), slightly upper-biased (`Y_center ≈ 47.0 mm`) |
| **Screen Lens Outer Footprint** | **`~71.5 × 51.5`** *(range `70.5–71.5 × 46.5–52.0`)* | `[CALIPER]` | Flush-recessed rectangular plastic lens with softly rounded corners (`R ≈ 3.0 mm`), dark-gray/black printed border carrying `"GAME BOY ADVANCE"` along the lower bezel strip |
| **Power LED** | `~2.5 × 4.5` vertical light pipe | `[DERIVED]` | Upper-right of lens (`X ≈ +40.5`, `Y ≈ 64.5`), glows green (normal) / red (low battery) |
| **D-Pad (Left)** | **`24.0–24.5`** tip-to-tip cross (`~7.0` arm width) | `[CALIPER]` | Centered on left thumb zone (`X ≈ -54.0`, `Y ≈ 50.0` `[DERIVED]`), pivoting light-gray cross over conductive silicone dome |
| **`START` & `SELECT` Buttons** | Oval/pill silicone pads (`~10.0 × 4.0` each), angled `~25–30°` | `[DERIVED]` | Stacked pair on lower-left below D-pad (`X ≈ -46.0`, `Y ≈ 24.0` & `15.5` `[DERIVED]`), light-gray soft rubber, molded `"SELECT"` and `"START"` labels beside them |
| **`A` & `B` Face Buttons** | **`Ø 8.7–8.8`** each | `[CALIPER]` | Circular light-gray convex caps on right thumb zone; angled ergonomically (`B` lower-left `X ≈ +46.5, Y ≈ 47.5`; `A` upper-right `X ≈ +59.5, Y ≈ 54.0`, center-to-center pitch `~14.5 mm` `[DERIVED]`) |
| **Speaker Grille (CRITICAL CORRECTION)** | **6 parallel slots** | `[CALIPER]` | **Verified Count = 6 slots** (NOT 5!) arranged on the lower-right faceplate below the `B`/`A` cluster (`X ≈ +46 to +58`, `Y ≈ 18 to 31` `[DERIVED]`) directly over the `~23 mm` internal mono dynamic speaker |
| **`L` & `R` Shoulder Triggers** | Curved wrap-around light-gray triggers (`~32 × 11` arc) | `[DERIVED]` | Recessed cleanly into upper-left and upper-right shoulder chamfers (`Y ≈ 72–82`), pivoting on stainless steel hinge pins into right-angle tactile switches on the PCB |

---

## 3. Perimeter Edges & Rear Face

### Top Edge (`Y = 82.0 mm`)
- **Cartridge Slot (`X = 0` centered):** Recessed opening **`~60.5 × 10.5 mm`** `[DERIVED]` accommodating both flush GBA Game Paks (**`60.0 × 34.5 × 9.5 mm`** `[OEM]`/`[CALIPER]`) and taller protruding GB/GBC Game Paks (`58.0 × 65.0 × 8.0 mm`). Includes internal mechanical GB/GBA voltage-switch lever.
- **EXT Link Port:** Centered directly above/behind the front lip (`X = 0`, `Y = 82`, recessed pocket `~13.0 × 7.5 mm` `[DERIVED]`) — 6-pin proprietary Nintendo serial link port with twin alignment holes on either side for link cable retention clips.

### Bottom Edge (`Y = 0.0 mm`)
- **`VOLUME` Thumbwheel:** Left-of-center (`X ≈ -26 mm` `[DERIVED]`), knurled grey rotary potentiometer wheel protruding `~1.0 mm` from a recessed slot.
- **`3.5 mm` Headphone Jack:** Near-center (`X ≈ -4 mm` `[DERIVED]`), recessed stereo TRS audio jack.
- **`POWER` Slide Switch:** Right-of-center (`X ≈ +26 mm` `[DERIVED]`), dark-gray latching horizontal slide switch (`OFF` left / `ON` right).
- **Wrist Strap Eyelet:** Lower-right rear corner lug.

### Rear Face (`-Z`)
- **2× AA Battery Compartment:** Centered below the cartridge slot (`~56.0 × 34.0 mm` snap-tab removable battery door `[DERIVED]`), smoothly bulged rearward to reach the full **`24.5 mm`** thickness. Houses two horizontal `AA` cells (`Ø 14.5 × 50.5 mm` IEC R6 each) with dual spring/plate contacts.
- **Fasteners:** `6×` Y0 Tri-Wing perimeter screws + `1×` Phillips `#0` screw inside the battery compartment `[OEM]`.

---

## 4. Internal Teardown Stack (`AGB-CPU-01`)

Front-to-back internal stack (must stay `≥ 1.2 mm` inside outer ABS shell walls):

1. **Front ABS Shell + Flush Lens + Silicone Button Membranes** (D-pad, A/B, Start/Select) + **23 mm Mono Speaker** (seated in lower-right acoustic ring).
2. **2.9" Reflective TFT LCD Module** (`~66 × 47 × 2.8 mm` metal frame `[DERIVED]`): Bonds via double-sided foam gasket to the inner front bezel; flat flex ribbon (`32-pin` on `AGB-CPU-01`–`04`, `40-pin` on later revisions) folds upward into top-center ZIF socket on the PCB.
3. **`AGB-CPU-01` Motherboard**:
   - **Irregular Contoured Footprint:** **`131.3 × 72.4 mm`** `[CALIPER]` (HardLabs / OpenTendo-AGB verified), with curved palm-clearance cutouts at left/right lower corners and top shoulder switch tabs.
   - **PCB Thickness:** **`1.2 mm`** `[CALIPER]` (thin profile required to keep total handheld depth ≤ `24.5 mm`).
   - **Key Silicon:**
     - `U1`: **Nintendo `CPU AGB`** (`ARM7TDMI` 32-bit @ `16.78 MHz` + Sharp `SM83` 8-bit GB/GBC core + `96 KB` internal VRAM + `32 KB` IWRAM, QFP-128)
     - `U2`: **256 KB External Work RAM (`EWRAM`)** (TSOP SRAM)
     - `U3`: Audio amplifier IC + `U4` DC-DC boost power management (`3.0 V` battery rail → `3.3 V`, `5.0 V`, LCD bias rails)
     - Top-mounted 32-pin Game Pak cartridge connector + EXT link socket; bottom-mounted volume wheel, 3.5 mm jack, power slide switch.
4. **Rear ABS Shell + Battery Contacts + L/R Trigger Hinge Pins**.
