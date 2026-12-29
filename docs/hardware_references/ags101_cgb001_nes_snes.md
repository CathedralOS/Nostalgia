# Compact Reference Dossier: `AGS-101`, `CGB-001`, `NES-001`, and `SNS-001`

Verified sub-millimeter envelopes, PCB footprints, control coordinates, media bays, and CAD signature checklists for the remaining four consoles in Nostalgia.

> **Coordinate Frame:** `+X` right, `+Y` up, `+Z` front (console front or handheld screen face). Units in `mm` (`1.0 Fabrica unit = 10.0 mm`). Provenance tags: `[OEM]`, `[CALIPER]`, `[DERIVED]`.

---

## Quick Comparison Summary

| Model | Console | Outer Envelope (mm) | Mass | Primary PCB (mm) | Media Physical Size (mm) |
|---|---|---|---:|---|---|
| **`AGS-101`** | Game Boy Advance SP (Backlit) | **`82.0 × 84.6 × 24.3`** *(Closed W × D × H)* `[OEM]`<br>`~165–169` *(Open H)* `[CALIPER]` | `143 g` `[OEM]` | `AGS-CPU-11/30`: **`~82.0 × 82.0`** *(base shell contour)* `[CALIPER]` | GBA Game Pak: `60.0 × 34.5 × 9.5` `[OEM]` |
| **`CGB-001`** | Game Boy Color | **`78.0 × 27.4 × 133.5`** *(W × T × H)* `[OEM]` | `138 g` `[OEM]` | `CGB-CPU-01–06`: **`~71.0 × 126.0`** `[DERIVED]` | GB/GBC Game Pak: `58.0 × 65.0 × 8.0` `[CALIPER]` |
| **`NES-001`** | Nintendo Entertainment System | **`255.0 × 203.2 × 88.9`** *(W × D × H)* `[OEM]` | `2270 g` `[OEM]` | `NES-CPU-01–11`: **`~196.0 × 119.0`** `[CALIPER]` | NES Game Pak: **`120.0 × 133.0 × 20.0`** `[OEM]` |
| **`SNS-001`** | Super Nintendo (North America) | **`203.2 × 254.0 × 68.0`** *(NA `SNS-001`)* `[OEM]`<br>**`200.0 × 242.0 × 72.0`** *(SFC/PAL spec)* `[OEM]` | `960 g` `[OEM]` | `SHVC/SNS-CPU`: **`~182–210 × 144–175`** `[CALIPER]` | NA SNES Game Pak: **`136.0 × 88.0 × 20.0`** `[OEM]` |

---

## 1. Game Boy Advance SP (`AGS-101` — Backlit Clamshell)

### Envelope & Hinge Kinematics
- **Closed Dimensions (`[OEM]` Verified):** **`82.0 mm` width × `84.6 mm` depth × `24.3 mm` closed thickness** (note: `24.3 mm` is the exact OEM closed clamshell thickness — base half `~16.0 mm` + lid half `~8.3 mm` `[DERIVED]`).
- **Open Height:** **`~165–169 mm`** `[CALIPER]` across the twin-barrel friction hinge (locks at ergonomic **`~155°–160°`** viewing angle `[DERIVED]`).
- **Outer Lid Accent:** Subtle recessed square/rounded-rectangle outer lid center panel with embossed silver `"Nintendo"` oval badge.

### Display & Faceplate Layout (Open Orientation)
- **Active LCD Area (`[OEM]`):** **`61.2 × 40.8 mm`** (`2.9"` diagonal, `240 × 160 px` **transmissive backlit** TFT with 2 brightness steps — exact same active window size as `AGB-001`).
- **Lens Outer Footprint (`[DERIVED]`):** `~72.0 × 52.0 mm` black border bezel (`"GAME BOY ADVANCE SP"` on bottom border), `4×` rubber screw covers at lid corners + `2×` upper cushion bumpers.
- **Lower Control Deck (Tactile Metal-Dome Switches — NOT Tall Membrane Rockers):**
  - **D-Pad (Left):** Low-profile circular-base cross rocker **`~18.0–20.0 mm`** tip-to-tip `[CALIPER]` over `4×` SMD tactile click domes (`4.5–5.0 mm` square).
  - **`A` & `B` Buttons (Right):** Shallow circular caps **`Ø ~8.5 mm`** `[DERIVED]`, angled (`B` lower-left, `A` upper-right).
  - **Brightness Button (`☼`):** Small circular button (`Ø ~6.0 mm` `[DERIVED]`) centered below hinge (`X = 0`).
  - **Center Speaker Grille:** Signature **`4 × 4` circular-hole matrix (16 perforations)** centered directly beneath the brightness button (`~14 × 14 mm` grid `[DERIVED]`).
  - **`SELECT` & `START`:** Twin small **circular** concave buttons (`Ø ~7.0 mm` `[DERIVED]`) centered near the bottom-front edge (`SELECT` left, `START` right).
- **Perimeter & Rear:**
  - **Top/Rear Edge (Hinge Spine):** Recessed **`L`/`R`** shoulder triggers at corners + central **proprietary 6-pin charging / audio-dongle port** & **EXT link port** (**NO `3.5 mm` headphone jack**!).
  - **Front/Bottom Edge:** Bottom-loading **`~60.5 × 10.5 mm`** cartridge slot (GBA carts sit flush; GB/GBC carts protrude downward).
  - **Right Side:** Sliding `POWER` switch + twin status LEDs (green/red power, orange charging).
  - **Left Side:** Sliding analog `VOLUME` slider.
  - **Underside Battery Bay:** Single Phillips screw securing the **`AGS-003` `600–700 mAh` Li-ion** battery pack (`~53 × 34 × 5.5 mm` `[DERIVED]`).
- **Internal `AGS-CPU-11` / `AGS-CPU-30` PCB:** Contoured square board filling the **`~82 × 82 mm`** lower clamshell base `[CALIPER]`, flex ribbon routed cleanly through the right barrel hinge into the backlit LCD lid.

---

## 2. Game Boy Color (`CGB-001`)

### Envelope & Portrait Contour
- **Outer Envelope (`[OEM]` Verified):** **`78.0 mm` width × `133.5 mm` height × `27.4 mm` max thickness** (at the gently curved rear `2× AA` battery belly; tapers smoothly upward to `~21.0–22.0 mm` thickness behind the display deck `[DERIVED]`).
- **Bottom-Right Corner:** Softly rounded corner matching the curved lower-left grip (symmetric rounded bottom corners, subtle rear palm contour).

### Display, Controls & Perimeter I/O
- **Active LCD Area (`[OEM]`):** **`44.0 × 40.0 mm`** (`160 × 144 px`, `~58 mm` / `2.3"` diagonal reflective TFT LCD).
- **Screen Lens (`[DERIVED]`):** `~64.0 × 56.0 mm` flush-recessed rectangular bezel with `"GAME BOY COLOR"` rainbow wordmark along bottom border and `"COMM. / BATTERY"` red LED (`Ø ~2.5 mm`) on left bezel strip.
- **Controls:**
  - **D-Pad (Mid-Left):** Classic cross rocker **`~24.0 mm`** tip-to-tip `[CALIPER]` (`9.4 mm` full molded depth with pivot nub).
  - **`A` & `B` Buttons (Mid-Right):** Circular convex dark-gray caps **`Ø 8.8–9.0 mm`** `[CALIPER]`, angled (`B` lower-left, `A` upper-right).
  - **`SELECT` & `START` (Lower-Center):** Twin horizontal oval dark-gray rubber pills (`~10.0 × 4.0 mm` each `[DERIVED]`).
  - **Speaker Grille (Lower-Right):** Angled grid of slotted/perforated sound holes over the `23 mm` mono speaker.
- **Perimeter:**
  - **Top Edge:** Left-of-center translucent dark-red **Infrared (`IR`) transceiver window** (`~16 × 6 mm` `[DERIVED]`) + top-loading **`~58.5 × 9.0 mm`** GB/GBC cartridge slot (`58.0 × 65.0 × 8.0 mm` cart).
  - **Right Edge:** Spring-return sliding `POWER` switch (with cartridge-lock pawl) + 6-pin `EXT` link port.
  - **Left Edge:** Recessed `VOLUME` thumbwheel.
  - **Bottom Edge:** `3.5 mm` TRS stereo headphone jack + `3V DC` center-negative barrel power jack.
  - **Rear:** `2× AA` vertical battery compartment (`~34 × 56 mm` snap door) + `6×` Y0 Tri-Wing perimeter screws.
- **Internal `CGB-CPU-01`–`06` PCB:** Single vertical contoured board (`~71.0 × 126.0 × 1.2 mm` `[DERIVED]`) carrying `CPU CGB` (Sharp `SM83` dual-speed `4.2 / 8.4 MHz`), `32 KB` WRAM, `16 KB` VRAM, IR LED/photodiode, and DC-DC regulator daughterboard.

---

## 3. Nintendo Entertainment System (`NES-001` — Front-Loader "Toaster")

### Envelope & Signature Two-Tone Architecture
- **Outer Envelope (`[OEM]` Verified):** **`255.0 mm` width × `203.2 mm` depth × `88.9 mm` height** (`10.1" × 8.0" × 3.5"`; community tolerances `255–256 × 203 × 89 mm`).
- **Two-Tone Stepped Slab:**
  - Upper light-gray rectangular hood (`Y ≈ 32–88.9 mm` `[DERIVED]`) bisected near the right third (`X ≈ +50 to +88 mm`) by a full-depth inset **black/charcoal ribbed cooling louver stripe** (`~38 mm` wide, running continuously from the top deck down the rear face).
  - Lower undercut dark-gray base skirt (`Y ≈ 0–32 mm` `[DERIVED]`, recessed inward along the front and sides).

### Front, Side & Rear Features
- **Front Hinged Cartridge Door (`Z = +101.6 mm`, Upper-Left/Center):**
  - Door recess frame width **`~142.0 mm`**, hinged light-gray flap **`~132.0–135.0 mm`** wide with a **`~30.0 mm`** central underside finger-pull notch `[CALIPER]`, printed red `"Nintendo ENTERTAINMENT SYSTEM"` along lower-left lip.
  - Opens upward to expose the **72-pin ZIF spring-loaded push-down tray** accommodating **`120.0 × 133.0 × 20.0 mm`** NES Game Paks `[OEM]`.
- **Front Lower-Left Controls (On Undercut Dark Face, `Y ≈ 10–26 mm` `[DERIVED]`):**
  - Square red power LED lens (`~4 × 4 mm`) to the left of `POWER`.
  - Square grey latching **`POWER`** push-button (`~18 × 18 mm`) + square grey momentary **`RESET`** push-button (`~18 × 18 mm`).
- **Front Lower-Right Controller Ports:**
  - Twin recessed 7-pin asymmetrical D-shaped sockets (`Port 1` left, `Port 2` right; **`~19.5 mm`** socket spacing `[CALIPER]`).
- **Right Side Panel (`+X = +127.5 mm`):** Recessed dual RCA jacks — **Yellow Composite Video** + **Red Mono Audio** (`Y ≈ 18 mm`).
- **Rear Panel (`-Z = -101.6 mm`):** `9V AC` barrel power jack, `RF Out` RCA jack, and `CH 3 / CH 4` slide switch (mounted on the internal shielded RF/power box).
- **Underside:** Recessed snap-out **Expansion Port** cover + `6×` deep Phillips `#2` shell screws.

### Internal Teardown (`NES-CPU-01`–`11`)
- **`NES-CPU` Motherboard:** **`~196.0 × 119.0 × 1.6 mm`** `[CALIPER]` (OpenTendo-NES / OEM verified), 2-layer FR-4 carrying Ricoh `RP2A03` CPU (`1.79 MHz`), Ricoh `RP2C02` PPU, `2 KB` WRAM, `2 KB` VRAM, `10NES` lockout CIC, and soldered corner metal RF/power modulator box.
- **Full-Coverage Stamped Steel RF Shield Box** (top + bottom halves) + hinged black ABS **ZIF cartridge loader sled** bolted directly over the front half of the PCB.

---

## 4. Super Nintendo Entertainment System (`SNS-001` — North American Model)

### Envelope & Regional Distinction (CRITICAL CHECK)
> **Model Clarity:** Always check whether a CAD build targets the **North American angular two-tone purple/gray `SNS-001`** or the **Super Famicom / PAL rounded `SHVC-001` / `SNSP-001`**:
> - **North American `SNS-001` (`[OEM]` / Dimensions.com):** **`203.2 mm` width × `254.0 mm` depth × `68.0 mm` height** (`8.0" × 10.0" × 2.68"`).
> - **Official Nintendo SFC/PAL-Family Spec (`SHVC-001`/`SNSP-001`, also commonly cited alongside `SNS-001`):** **`200.0 mm` width × `242.0 mm` depth × `72.0 mm` height**.
> - Both share the same core internal PCB bay; Nostalgia's `sns001` workbench models the **North American angular two-tone lavender/purple-accented `SNS-001`**.

### Top Deck, Front & Rear Layout (`SNS-001` NA)
- **Stepped Angular Silhouette:** Light-gray front/rear lower decks stepping up to a central medium-gray raised cartridge terrace (`~72 mm` max crown), framed by twin vertical purple-accented bevel cheeks.
- **Cartridge Slot (Centered Mid-Deck):**
  - Top-loading 62-pin slot opening **`~138.0 × 22.0 mm`** `[DERIVED]` with spring-hinged grey dust flap, accepting **`136.0 × 88.0 × 20.0 mm`** North American SNES Game Paks `[OEM]` (includes mechanical cartridge-locking bar linked to the `POWER` slider so carts cannot be pulled while ON).
- **Top Control Dash (Directly in Front of Cartridge Slot, Left-to-Right `[OEM]`):**
  1. **Far Left — `POWER` Slider:** Lavender/purple locking slide switch (`OFF` rear / `ON` front) with a small square **red power LED** embedded in the front-left angled bevel directly ahead of it.
  2. **Center — `EJECT` Button:** Wide rectangular medium-gray mechanical lever push-button (`~54 × 18 mm` `[DERIVED]`) centered directly below the cartridge slot; pivots an internal rocker arm to lift cartridges vertically out of the 62-pin socket.
  3. **Right — `RESET` Slider:** Lavender/purple spring-return sliding momentary switch matching the `POWER` slider form factor.
- **Front Lower Panel (`+Z`):** Recessed dark-gray bezel housing **twin 7-pin rounded-D controller ports** (`Port 1` left, `Port 2` right, connected via ribbon cable to mainboard).
- **Rear Panel (`-Z`):** Proprietary **`10V DC`** recessed barrel jack (thick center pin), **Nintendo 12-pin Multi-Out A/V** port (Composite / S-Video / RGB), `RF Out` RCA jack, and `CH 3 / CH 4` switch.
- **Underside:** Recessed `28-pin` **EXT Expansion Port** cover + `6× 4.5 mm` Gamebit underside security screws `[OEM]`.

### Internal Teardown (`SHVC-CPU-01` / `SNS-CPU-GPM/RGB/1CHIP`)
- **Motherboard Envelope:** **`~182.0 × 144.0 mm`** (compact later `SNS-CPU` / OpenSFC layouts) up to **`~210.0 × 175.0 mm`** (early full-size `SHVC-CPU-01`) `[CALIPER]`, `1.6 mm` FR-4.
- **Key Silicon:** Ricoh `5A22` (`65C816` @ `3.58 MHz`), dual `S-PPU1` + `S-PPU2` (or unified `S-CPUN` on `1CHIP`), `128 KB` WRAM, `64 KB` VRAM, Sony `SPC700` + `S-DSP` audio subsystem (`SHVC-CPU-01` mounts the Sony audio subsystem on a separate shielded plug-in metal-can daughterboard; `SNS-CPU-GPM-01+` integrates it directly onto the mainboard), and `7805` 5V regulator bolted to the central stamped aluminum RF/heatsink plate.
