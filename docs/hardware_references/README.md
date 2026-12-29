# Nostalgia Verified Hardware Reference Dossiers

> **Purpose:** Sub-millimeter physical hardware specifications, teardown stacks, PCB envelopes, port/button coordinates, and CAD verification checklists for all **8 consoles** in Nostalgia. Every CAD shell, PCB, shield, and controller rebuild must be anchored strictly to these dossiers — **zero guessing from memory**.

## Measurement Provenance Legend

Every dimension across all dossiers is explicitly tagged with its verification source so there is **zero fake precision**:

| Tag | Meaning | Allowed Tolerance |
|---|---|---|
| `[OEM]` | Official manufacturer hardware specification, service manual, or instruction booklet | Exact published spec (`±0.5 mm`) |
| `[ISO]` | International physical media standard (e.g., ISO/IEC 10149 Compact Disc) | Exact standard (`±0.1 mm`) |
| `[CALIPER]` | Community physical measurement (BitBuilt, Wesk 3D scans, iFixit, OpenTendo/HardLabs, GC-Forever, Stone Age Gamer) | Caliper/mold tolerance (`±0.2–0.5 mm`) |
| `[DERIVED]` | Geometrically derived from `[OEM]`/`[ISO]`/`[CALIPER]` anchors + orthographic proportions | Clearly marked `~` (`±1.0–2.0 mm` unless tighter clearance governs) |

## Nostalgia CAD Coordinate Frame

All physical tables below are in **millimeters (`mm`)**. Nostalgia Fabrica hardware workbenches use:

- **Scale:** `1.0 Fabrica unit = 10.0 mm = 1.0 cm`
- **Axes:** `+X` = Right, `+Y` = Up, `+Z` = Front (viewer facing console front)
- **Origin:** `X = 0` centered left-to-right, `Y = 0` at the resting foot/table plane, `Z = 0` centered front-to-back (unless a component-local frame is explicitly noted).

---

## Master Index of All 8 Consoles

| Model ID | Console | Dossier | Outer Envelope `W × D × H` (mm) | Primary PCB `W × D` (mm) | Key Visual Silhouette Signature Traits |
|---|---|---|---|---|---|
| **`NUS-001`** | Nintendo 64 (+ `NUS-005` Trident Controller) | [n64_nus001.md](n64_nus001.md) | **`260.0 × 190.0 × 73.0`** `[OEM]` | `NUS-CPU-04`: **`158.0 × 127.0 × 1.5`** `[CALIPER]` | Smoothly-flared organic front corner legs (NOT stepped cylinders), recessed 4-port Joybus bay + centered badge & red LED, flush curved Expansion Pak door ahead of dual-flap cart slot, top-rear exhaust louver row + underside intake, rear flush `NUS-002` PSU brick, 3-prong controller with green `B` upper-left of equal-size blue `A`. |
| **`AGB-001`** | Game Boy Advance | [gba_agb001.md](gba_agb001.md) | **`144.5 × 24.5 × 82.0`** *(W × T × H)* `[OEM]` | `AGB-CPU-01`: **`131.3 × 72.4 × 1.2`** `[CALIPER]` | Smooth horizontal palm curves, recessed curved L/R shoulder triggers, flush `~71.5 × 51.5 mm` lens (`61.2 × 40.8 mm` active 2.9" TFT), `8.7–8.8 mm` A/B buttons, `24.0–24.5 mm` D-pad, angled pill Start/Select, **6-slot** lower-right speaker grille, rear 2× AA battery bay. |
| **`DOL-001`** | Nintendo GameCube | [gamecube_dol001.md](gamecube_dol001.md) | **`150.0 × 161.0 × 110.0`** *(~110–115 H)* `[OEM]` | `DOL-CPU-01`: **`119.0 × 126.0 × 2.0`** `[CALIPER]` | Compact Indigo/Jet/Platinum cube with integrated sculpted rear carry handle, **POWER** front-left + smaller **RESET** rear-left behind Power + **OPEN** front-right, top-front amber LED, hinged 8 cm disc lid with **`78–79 mm`** black jewel, recessed light-gray 4-port + 2-MemCard faceplate, right intake / left 50 mm exhaust fan. |
| **`SCPH-1001`** | Sony PlayStation (Launch) | [ps1_scph1001.md](ps1_scph1001.md) | **`270.0 × 188.0 × 60.0`** *(~275 × 190 × 63.5 w/ feet)* `[OEM]` | `PU-8`: **`~212 × 138 × 1.6`** `[CALIPER]` | Teiyu Goto stepped grey rectangle with **`~136–140 mm`** circular CD lid (clearing `120.0 mm` ISO CD), left-side circular POWER + green LED + smaller RESET, right-side circular OPEN, dual stacked front MemCard/Controller bays, launch-exclusive rear RCA Y/W/R jacks + Parallel/Serial I/O + Multi-Out + C8 AC inlet. |
| **`AGS-101`** | Game Boy Advance SP (Backlit) | [ags101_cgb001_nes_snes.md](ags101_cgb001_nes_snes.md) | **`82.0 × 84.6 × 24.3`** *(Closed W × D × H)* `[OEM]` | `AGS-CPU-11/30`: **`~82.0 × 82.0`** *(base contour)* `[CALIPER]` | Square folding clamshell (`~165–169 mm` open height), barrel hinge, `61.2 × 40.8 mm` backlit 2.9" LCD, low-profile tactile click D-pad (`~19 mm`) & A/B, central 16-hole (4×4) speaker matrix below brightness button, bottom-loading cart slot, no 3.5 mm jack. |
| **`CGB-001`** | Game Boy Color | [ags101_cgb001_nes_snes.md](ags101_cgb001_nes_snes.md) | **`78.0 × 27.4 × 133.5`** *(W × T × H)* `[OEM]` | `CGB-CPU-01–06`: **`~71.0 × 126.0`** `[DERIVED]` | Portrait slab tapering from `27.4 mm` rear AA battery bulge to `~21 mm` upper screen deck, `44.0 × 40.0 mm` reflective TFT, top IR transceiver window, `24.0 mm` D-pad, `8.8–9.0 mm` A/B, pill Select/Start, lower-right angled speaker slots. |
| **`NES-001`** | Nintendo Entertainment System | [ags101_cgb001_nes_snes.md](ags101_cgb001_nes_snes.md) | **`255.0 × 203.2 × 88.9`** `[OEM]` | `NES-CPU-01–11`: **`~196.0 × 119.0`** `[CALIPER]` | Two-tone boxy "toaster" with full-depth inset dark-gray right-side vent stripe, undercut dark lower base, front hinged cartridge door (`~135 mm` flap inside `142 mm` recess) for ZIF 72-pin loader, lower-left square POWER/RESET + red LED, lower-right twin 7-pin ports, right-side composite/mono RCA. |
| **`SNS-001`** | Super Nintendo (North America) | [ags101_cgb001_nes_snes.md](ags101_cgb001_nes_snes.md) | **`203.2 × 254.0 × 68.0`** *(NA)* / **`200.0 × 242.0 × 72.0`** *(SFC/PAL spec)* `[OEM]` | `SHVC/SNS-CPU`: **`~182–210 × 144–175`** `[CALIPER]` | Angular two-tone light/medium-gray body with lavender & dark-purple accents, central top-loading 62-pin cart slot (`136 × 20 mm` NA cart), left-to-right `POWER` slider / wide central `EJECT` bar / spring-return `RESET` slider, recessed dark-gray twin front controller port bezel. |

---

## Strict CAD Envelope & Zero-Bleed-Through Verification Rules

Every Nostalgia hardware CAD model MUST pass all 6 checks before sign-off:

1. **`< 0.5 mm` Outer Envelope Fidelity:** Bounding box `(max - min)` along `X`, `Y`, `Z` of the assembled closed shell (excluding optional detachable cartridges/cables) must match the `[OEM]` envelope within **`±0.5 mm`** (`±0.05` Fabrica units).
2. **Zero Internal Bleed-Through (Shell Clearance):** Every internal solid (PCB, SMD/THT components, heatsinks, RF shields, optical drive, PSU brick, battery cells) must remain strictly inside the inner shell wall cavity with **`≥ 1.2 mm`** wall/clearance margin — **except** at explicit shell cutouts (port apertures, cartridge slots, button wells, ventilation louvers, LED lenses).
3. **Physical Media Fit Sanity Check:** Every media compartment (cartridge slot, disc tray, battery bay, memory card slot) must strictly exceed the physical media outer dimension by realistic mechanical clearance (`+0.5` to `+3.0 mm` per side):
   - `SCPH-1001` CD tray well **`≥ 125 mm`** and circular lid **`~136–140 mm`** for a **`120.0 mm`** ISO CD.
   - `DOL-001` disc well **`≥ 84 mm`** and lid span **`~115–120 mm`** for an **`80.0 mm`** mini-DVD.
   - `NUS-001` cart slot **`~117–118 × 19.5–21.0 mm`** for a **`116.0 × 18.5 mm`** `NUS-006` Game Pak.
4. **Zero Coplanar Z-Fighting:** Badges, screen lenses, labels, recessed panels, dust doors, and LED diffusers must be offset by **`≥ 0.15–0.40 mm`** (or Boolean-recessed into a stepped pocket) — never coplanar with the host shell face.
5. **Retail Control Layout & Polarity Audit:** Verify left/right/front/rear handedness of every button, switch, LED, port, and fan intake/exhaust against the console's individual dossier (e.g., N64 controller green `B` upper-left of equal-size blue `A`; GameCube `POWER` front-left, smaller `RESET` rear-left, `OPEN` front-right; PS1 `POWER`/`RESET` left, `OPEN` right).
6. **Watertight & Exploded-View Integrity:** Top shell, bottom shell, shields, PCB, heatsink, and media assemblies must be cleanly separated along the vertical disassembly axis (`+Y` / `-Y`) with zero self-intersecting loft rings or inverted normals.
