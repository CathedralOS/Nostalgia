# Sony PlayStation (`SCPH-1001`) — Sub-Millimeter Hardware Reference Dossier

Covers the North American launch **Sony PlayStation (`SCPH-1001`)** (industrial design by **Teiyu Goto**), internal **`PU-8`** motherboard, **`KSM-440ACM`** optical drive assembly, and separate internal AC-DC switching power supply.

> **Coordinate Frame:** `+X` right, `+Y` up (resting feet at `Y = 0`), `+Z` front (controller/memory card bays facing viewer), centered on `X = 0`, `Z = 0`. Values in `mm` (`1.0 Fabrica unit = 10.0 mm`). Provenance tags: `[OEM]`, `[ISO]`, `[CALIPER]`, `[DERIVED]`.

---

## 1. Console Outer Envelope & Stepped Silhouette (`SCPH-1001`)

| Feature | Dimension (mm) | Provenance | Notes / CAD Rules |
|---|---:|---|---|
| **Overall Width (`X`)** | **`270.0`** *(~275.0 w/ trim tolerance)* | `[OEM]` | Sony SCPH-1000/1001 Service Manual official spec: **`270 × 188 × 60 mm`** (`X ∈ [-135.0, +135.0]`) |
| **Overall Depth (`Z`)** | **`188.0`** *(~190.0 w/ rear port shrouds)* | `[OEM]` | Front bezel to rear I/O face (`Z ∈ [-94.0, +94.0]`) |
| **Overall Height (`Y`)** | **`60.0`** *(~63.5 incl. feet & top buttons)* | `[OEM]` | Resting feet (`Y = 0`) to top surface of circular CD lid crown (`Y = 60.0`; note bare chassis box excluding rubber feet/lid crown is cited `~45–50 mm` in some secondary summaries) |
| **Mass** | `~1500 g` (`3.3 lbs`) | `[OEM]` | Light warm neutral grey matte ABS (`Pantone Cool Gray 5C/6C`) |
| **Stepped Deck Geometry** | Center raised rectangular core + recessed lower left & right side wings (`~38 mm` wide terraces each, stepped down `~6–8 mm` `[DERIVED]`) | `[OEM]` / `[DERIVED]` | Iconic Teiyu Goto stepped industrial design; left & right side walls carry parallel horizontal/vertical ventilation louver grooves |
| **Parting Seam** | Horizontal mid-height seam (`Y ≈ 24–26 mm` `[DERIVED]`) | `[DERIVED]` | Top shell secured to bottom shell by **`5×`** (early tooling up to `6×`) long Phillips `#1` underside screws `[CALIPER]` |

---

## 2. Top Deck Layout — CD Lid & Controls (CRITICAL ISO-120mm VERIFICATION)

Viewing the console from directly above (`+Y`), front controller ports at bottom (`+Z`), rear I/O at top (`-Z`):

### 2.1 Circular CD-ROM Lid (Physics & ISO/IEC 10149 Sanity Proof)
> **CRITICAL CAD WARNING:** Never model the `SCPH-1001` CD lid at `95 mm` or `115–118 mm` (a frequent hallucination in unverified web summaries!).
> - A standard PlayStation CD-ROM disc is **`120.0 mm`** in diameter (`[ISO]` ISO/IEC 10149 Red Book).
> - The recessed circular disc tray bay inside the top shell MUST clear a `120.0 mm` disc plus radial finger-clearance notches → **`~125.0–126.0 mm`** inner circular bay diameter `[DERIVED]`.
> - The hinged circular top CD lid overlaps the recessed tray perimeter rim by `~5–7 mm` radially → **`~136.0–140.0 mm`** outer circular lid diameter `[DERIVED]` (`~72–74%` of the `188.0 mm` console depth, matching orthographic top views where ~24 mm front and rear deck margins frame the circular lid!).
> - Centered inside the lid sits a subtle concentric stepped ring carrying the 4-color embossed/printed PlayStation `PS` emblem.

### 2.2 Top Control Cluster (Teiyu Goto "Sun & Orbiting Planets" Layout)

| Feature | Position `(X, Z)` (mm) | Size / Shape (mm) | Provenance | Exact Physical Details |
|---|---|---|---|---|
| **Circular CD Lid** | Center (`X = 0, Z ≈ -2`) `[DERIVED]` | **`Ø 136.0–140.0`** outer (`Ø 125.0–126.0` inner CD tray well) | `[ISO]` / `[DERIVED]` | Rear-hinged spring-loaded circular lid over `120.0 mm` CD spindle; releases via mechanical latch driven by right-side `OPEN` button |
| **`POWER` Button** | **Left terrace, front-left** (`X ≈ -102, Z ≈ +46`) `[DERIVED]` | **Circular**, `Ø ~22.0–24.0` outer plunger (inner switch travel `~14–16`) | `[OEM]` / `[DERIVED]` | Tactile latching push button on the recessed **left** deck (`I/O` power symbol / `POWER` legend); pairs visually as a symmetrical "planet" opposite the right-side `OPEN` button |
| **`POWER` LED** | Directly above-right of `POWER` (`X ≈ -92, Z ≈ +24`) `[DERIVED]` | `~3.0 × 6.0` pill / `Ø 3.0` green lens | `[OEM]` / `[DERIVED]` | Bright **green** power indicator LED recessed into the left deck beside the `POWER` button |
| **`RESET` Button** | **Left terrace**, paired below/adjacent to `POWER` (`X ≈ -102, Z ≈ +16` or adjacent rear/lower-left on left terrace) `[DERIVED]` | Smaller **oval/pill** (`~16 × 8`) or compact round tactile plunger (`~9–11`) | `[OEM]` / `[DERIVED]` | Momentary soft-reset button strictly grouped with `POWER` on the **left** side of the CD lid (clearly smaller than `POWER` and `OPEN` so it cannot be accidentally pressed) |
| **`OPEN` Button** | **Right terrace, front-right** (`X ≈ +102, Z ≈ +46`) `[DERIVED]` | **Circular**, `Ø ~22.0–24.0` matching `POWER` | `[OEM]` / `[DERIVED]` | Symmetrical circular spring-return latch button on the **right** deck with molded directional guide groove pointing toward the CD lid |

---

## 3. Front Panel & Launch-Exclusive Rear I/O (`SCPH-1001`)

### Front Panel (`Z = +94.0 mm`)
- **Dual Stacked Port Bays:** Symmetrically arranged on the lower recessed front wall (`Port 1` left `X ≈ -60`, `Port 2` right `X ≈ +60` `[DERIVED]`):
  - **Upper Slot — Memory Card (`MEMORY CARD 1 / 2`):** Horizontal spring-hinged grey dust flap (`~44.0 × 9.5 mm` opening clearing `56.0 × 42.0 × 7.0 mm` `SCPH-1020` Memory Cards `[CALIPER]`/`[DERIVED]`).
  - **Lower Port — Controller (`CONTROLLER 1 / 2`):** Recessed 9-pin triple-lobe keyed socket (`~34.0 × 11.5 mm` housing `[DERIVED]`).

### Rear Panel (`Z = -94.0 mm`, Launch `SCPH-1001` Signature Feature Set)
Viewed from the **rear** (left to right — invert `X` for front-facing CAD frame):

| Port | Rear View Order (L → R) | Front-Frame `X` Side | Provenance | Details |
|---|---|---|---|---|
| **Parallel I/O Port** | Far left (covered by snap-off plastic door) | Right (`+X`, `X ≈ +80 to +118`) | `[OEM]` | 68-pin expansion port (GameShark / GoldFinger), hidden behind removable grey snap cover |
| **Serial I/O Port** | Mid-left | Right-center (`X ≈ +48`) | `[OEM]` | 8-pin Link Cable port for 2-console system link |
| **RCA Composite + Stereo Audio (`Y / W / R`)** | Center-left | Center (`X ≈ +4 to +34`) | `[OEM]` | **Launch `SCPH-1001` exclusive!** 3 discrete color-coded phono jacks (Yellow Video, White Left Audio, Red Right Audio) — omitted on `SCPH-5501` and later! |
| **Sony AV Multi-Out** | Center-right | Left-center (`X ≈ -28`) | `[OEM]` | 12-pin Sony proprietary AV Multi-Out (Composite, S-Video, RGB SCART) |
| **AC Power Inlet (`IEC C8`)** | Far right | Left (`-X`, `X ≈ -98`) | `[OEM]` | Non-polarized Figure-8 (`IEC 60320 C8`) 120 V AC mains receptacle feeding the internal left-side PSU board |

---

## 4. Internal Teardown Stack (`PU-8` + `KSM-440ACM` + PSU)

Bottom-to-top assembly order inside the `270 × 188 × 60 mm` shell:

1. **Bottom ABS Shell (`Y = 0–25 mm`)**: Holds `5×` Phillips `#1` fastener bosses, rear I/O dividers, and insulating standoffs for the left-side mains PSU.
2. **Bottom Stamped Steel RF Shield** (sits under the `PU-8` mainboard on the right/center two-thirds of the chassis).
3. **Separate Left-Side AC-DC Switching PSU Board (`~62 × 145 mm` `[DERIVED]`)**:
   - Occupies the left third (`X ≈ -128 to -66 mm`) directly beneath the `POWER`/`RESET` switches and `IEC C8` inlet.
   - Isolated by a clear rigid polycarbonate safety insulator sheet; connects via a 5-pin/7-pin wire harness to `PU-8` (`3.5 V`, `7.5–8.0 V` motor/audio rails).
4. **`PU-8` 4-Layer Motherboard (Late-Batch `SCPH-1001` Standard)**:
   - **PCB Dimensions:** **`~210–215 × 135–140 mm`** (`W × D`), **`~1.6 mm`** thick `[CALIPER]` (community verified), occupying the center-right and front-left area behind the controller/memory card bay.
   - **Key Silicon:**
     - `IC103`: **LSI Logic `CW33300` (MIPS `R3000A` @ `33.8688 MHz` + Geometry Transformation Engine `GTE` + MDEC)**
     - `IC203`: **Sony 160-pin `GPU`** + `1 MB` dual-ported VRAM (`SGRAM` on late `PU-8`)
     - `IC308`: **Sony `SPU`** (24-channel ADPCM) + `512 KB` sound RAM
     - `2 MB` Main EDO DRAM, `512 KB` BIOS ROM, `CD-ROM` DSP/servo controller, `AK4309AVM` stereo audio DAC (famous audiophile stage feeding the rear RCA jacks).
   - Separate front `Controller / Memory Card` sub-PCB (`~160 × 32 mm` `[DERIVED]`) ribbon-linked to `PU-8` front edge.
5. **Top Stamped RF Shield**: Clamps over `PU-8` with circular cutout/clearance pads for the optical drive rubber shock mounts.
6. **`KSM-440ACM` Optical Disc Drive Assembly**:
   - Seated on 3 rubber vibration-isolation grommets in the top-right/center bay directly below the circular CD lid (`~102 × 94 × 24 mm` drive deck `[DERIVED]`), linked to `PU-8` via a wide ZIF orange FFC ribbon + 4-pin spindle motor harness.
   - Early `SCPH-1001` `KSM-440ACM` sits close to the left PSU board and uses black ABS plastic laser sled rails (prone to thermal sag — later relocated away from PSU on `PU-18` / `SCPH-5501`).
7. **Top ABS Shell + Spring-Loaded Circular CD Lid + `POWER`/`RESET`/`OPEN` Plungers**.
