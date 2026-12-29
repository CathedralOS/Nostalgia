# Nintendo GameCube (`DOL-001`) — Sub-Millimeter Hardware Reference Dossier

Covers the launch-model **Nintendo GameCube (`DOL-001`)** with Digital AV Out and removable top jewel, internal **`DOL-CPU-01`** motherboard + monolithic heatsink + `DOL-CTRL-01` front sub-board + 8 cm optical disc drive, and cross-flow 50 mm cooling stack.

> **Coordinate Frame:** `+X` right, `+Y` up (resting feet at `Y = 0`), `+Z` front (controller faceplate facing viewer), centered on `X = 0`, `Z = 0`. Values in `mm` (`1.0 Fabrica unit = 10.0 mm`). Provenance tags: `[OEM]`, `[CALIPER]`, `[DERIVED]`.

---

## 1. Console Outer Envelope & Silhouette (`DOL-001`)

| Feature | Dimension (mm) | Provenance | Notes / CAD Rules |
|---|---:|---|---|
| **Overall Width (`X`)** | **`150.0`** | `[OEM]` | Cubic main body (`X ∈ [-75.0, +75.0]`) |
| **Overall Depth (`Z`)** | **`161.0`** | `[OEM]` | Front faceplate bezel to rear port face, **excluding** rear sculpted carry handle loop (`Z ∈ [-80.5, +80.5]`; rear handle extends an additional `~18–22 mm` rearward `[DERIVED]`) |
| **Overall Height (`Y`)** | **`110.0–115.0`** | `[OEM]` | `110.0 mm` main cube body (`114–115 mm` inclusive of resting feet and subtle crowned disc lid dome) |
| **Mass** | `~1400–1450 g` | `[OEM]` | Compact dense cube (Indigo, Jet Black, Platinum, Spice Orange) |
| **Shell Wall Thickness** | `~2.2–2.5` | `[CALIPER]` | Vertical split: tall upper shell hood drops straight down over bottom expansion tray (`4× 4.5 mm` Gamebit underside screws) |
| **Rear Sculpted Carry Handle** | Width `~96`, loop protrusion `~20`, bar cross-section `~12 × 16` | `[DERIVED]` | Integrated C-shaped ergonomic grab loop molded seamlessly into the upper-rear face (`Y ≈ 60–102`), flush-integrated with the top rear chamfer |

---

## 2. Top Deck Layout (CRITICAL VERIFIED BUTTON & JEWEL GEOMETRY)

Viewing the console from directly above (`+Y`), front faceplate at bottom (`+Z`), rear handle at top (`-Z`):

| Feature | Position `(X, Z)` (mm) | Size (mm) | Provenance | Exact Physical Details & Verified Corrections |
|---|---|---|---|---|
| **`POWER` Button** | **Front-left** (`X ≈ -56, Z ≈ +46`) `[DERIVED]` | **`Ø ~24.0`** circular | `[OEM]` / `[DERIVED]` | **Verified Retail Position:** Large latching circular push button on the **front-left** corner of the top deck (`POWER` text printed on top rim). |
| **`RESET` Button** | **Rear-left (behind Power)** (`X ≈ -56, Z ≈ +14`) `[DERIVED]` | **`Ø ~15.0–16.0`** circular | `[OEM]` / `[DERIVED]` | **CRITICAL VERIFIED CORRECTION:** Smaller momentary circular button tucked **behind `POWER` on the left side** (closer to rear-left than `POWER`, NOT on the top-right and NOT in front of `POWER`!). |
| **`OPEN` Button** | **Front-right** (`X ≈ +56, Z ≈ +46`) `[DERIVED]` | **`Ø ~24.0`** circular | `[OEM]` / `[DERIVED]` | **Verified Retail Position:** Large circular disc-lid release button on the **front-right** corner, symmetrically mirroring `POWER`. |
| **Power LED Diffuser** | **Top-front center** (`X = 0, Z ≈ +68`) `[DERIVED]` | `~10.0 × 3.5` rectangular | `[OEM]` / `[DERIVED]` | Signature **amber/orange** translucent light pipe strip centered directly in front of the hinged disc lid edge. |
| **Hinged Disc Lid** | Centered (`X = 0, Z ≈ -4`) `[DERIVED]` | Span **`~115–120`** across rounded-square lid | `[CALIPER]` / `[DERIVED]` | Spring-loaded rear-hinged top lid covering the **`80.0 mm`** mini-DVD well (`~86–90 mm` recessed circular well clears finger removal of an 80 mm disc + central push-button spindle hub). Lid perimeter sweeps neatly around semicircular cutouts for `POWER`, `RESET`, and `OPEN`. |
| **Black Logo "Jewel" Badge** | Centered on disc lid (`X = 0, Z ≈ -2`) `[DERIVED]` | **`Ø 78.0–79.0`** (`~3.1 in`) | `[CALIPER]` | **CRITICAL VERIFIED CORRECTION:** The removable glossy black acrylic circular emblem on `DOL-001` (held by 2 underside snap clips) is **`78.0–79.0 mm`** in diameter — virtually matching the **`80.0 mm`** GameCube mini-DVD diameter (NOT `~54 mm`!). Scale CAD insert `~78.5 mm` inside a `79.0 mm` circular recess. |

---

## 3. Front Faceplate, Side Cooling Grilles, Rear I/O & Underside

### Front Faceplate (`Z = +80.5 mm`)
- **Recessed Light-Gray Faceplate Insert:** Slightly inset rectangular light-gray ABS panel (`~134 × 76 mm` `[DERIVED]`, centered on front face, separated by a crisp dark perimeter reveal line).
- **2× Memory Card Slots (Upper Row, `Y ≈ 64 mm` `[DERIVED]`):** `Slot A` (left, `X ≈ -34`) and `Slot B` (right, `X ≈ +34`), horizontal rectangular spring-flap dust doors (`~38.0 × 9.5 mm` opening clearing `35.0 × 45.0 × 7.0 mm` `DOL-008` Memory Cards).
- **4× Controller Ports (Lower Row, `Y ≈ 30 mm` `[DERIVED]`):** 4 circular-keyed 6-pin ports (`1–4` left to right, `Ø ~16.5 mm` socket bezel, even pitch `~30.5 mm`, `X ≈ ±45.75, ±15.25 mm` `[DERIVED]`) with small embossed dots (`•`, `••`, `•••`, `••••`) above each port.

### Left & Right Side Cooling Grilles (CRITICAL AIRFLOW POLARITY)
- **Right Side (`+X = +75.0 mm`) — PASSIVE INTAKE `[OEM]`:** Large recessed circular/rounded-square perforated honeycomb/grid intake vent (`~64 × 64 mm` vent bay `[DERIVED]`) drawing cool room air across the monolithic heatsink.
- **Left Side (`-X = -75.0 mm`) — ACTIVE EXHAUST `[OEM]`:** Matching recessed exhaust grille backed directly by the **`50.0 × 50.0 × 10.0 mm`** axial cooling fan (stock Nidec `D05U-12TS1` `[CALIPER]`) mounted inside a snap-in plastic shroud pushing hot air out the left side.

### Rear Panel (`Z = -80.5 mm`, Viewed from Front: `-X` Left, `+X` Right)
| Port | Position (Front View) | Provenance | Details |
|---|---|---|---|
| **Digital AV Out** | Rear-left / center-left | `[OEM]` | **Signature `DOL-001` launch feature** (removed on `DOL-101`); 22-pin proprietary YPbPr Component / D-Terminal digital output |
| **Analog AV Multi-Out** | Rear-center | `[OEM]` | Standard 12-pin Nintendo trapezoidal Multi-Out (Composite / S-Video / RGB-SCART PAL) |
| **`12V DC` Power Jack** | Rear-right | `[OEM]` | Proprietary 2-pin recessed circular-keyed DC input (`DOL-002` external brick, `12 V / 3.25 A`) |

### Underside Expansion Bays (`Y = 0.0 mm`)
- `4×` corner recessed screw wells holding **`4× 4.5 mm` Gamebit security screws** `[OEM]`.
- `3×` removable snap-in rectangular port covers on early `DOL-001` (`DOL-CPU-01`–`20`): **Hi-Speed Port** (Game Boy Player), **Serial Port 1** (Broadband / Modem Adapter), and **Serial Port 2** (omitted on later `DOL-CPU-30+` boards).

---

## 4. Internal Teardown Stack (`DOL-CPU-01`)

Bottom-to-top vertical assembly inside the `150 × 161 × 110 mm` cube:

1. **Bottom ABS Base Tray + Expansion Bay Covers + Lower Shield Pan**.
2. **`DC-DC` Power Regulator Sub-Board**: Small horizontal board tucked beneath the mainboard converting `12 V` input into `1.9 V` (Gekko/Flipper core), `3.3 V`, `5.0 V`, and `12 V` optical-drive rails.
3. **`DOL-CPU-01` 4-Layer Motherboard**:
   - **PCB Dimensions:** **`119.0 × 126.0 mm`** (`W × D`), **`~2.0 mm`** thick (4-layer FR-4) `[CALIPER]` (GC-Forever verified).
   - **Key Silicon:** IBM PowerPC **`Gekko`** (`486 MHz`, BGA), ArtX/ATI **`Flipper`** (`162 MHz` GPU/DSP/Audio + `3 MB` 1T-SRAM), `24 MB` MoSys 1T-SRAM main memory, `16 MB` ARAM, Macronix IPL ROM.
4. **Monolithic Cast/Extruded Aluminum Heatsink**: Heavy single-block finned heatsink spanning both `Gekko` and `Flipper` (bonded via silicone thermal pads), oriented with fins running **left-to-right (`X`)** to channel cross-flow air from the right intake to the left `50 mm` exhaust fan.
5. **`DOL-CTRL-01` Front Controller Sub-PCB**: Vertical/angled daughterboard clipped behind the front faceplate carrying the 4 controller ports, 2 Memory Card slots, and orange power LED (connected via flat flex ribbon to `DOL-CPU-01`).
6. **Optical Disc Drive Assembly (`80 mm` Mini-DVD)**: Heavy steel-shielded top deck assembly (`~124 × 132 × 32 mm` `[DERIVED]`) docking vertically onto the `DOL-CPU-01` mezzanine connector via 6 perimeter screws, holding the central push-ball spindle hub, laser sled, and lid-interlock switch.
7. **Top ABS Shell Hood + Hinged Lid + `78–79 mm` Jewel + Rear Handle**.
