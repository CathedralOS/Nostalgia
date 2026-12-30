# Hardware Physical-Model Deficiencies Backlog (Post-Phase 2B Audit)

This backlog records every physical-CAD, silhouette, port, seam, and manufacturing deficiency identified during direct user visual review across the 11 non-N64 consoles in `CathedralOS/Nostalgia`.

**Policy**: All consoles below are intentionally parked while we build Fabrica's unified guaranteed-2-manifold `Solid` CAD kernel (`Sketch -> Extrude/Revolve/Loft/Sweep -> Fillet/Chamfer -> Shell -> Boolean Union/Subtract -> Parting Split`) and prove it end-to-end on **N64 (`NUS-001` + `NUS-005`)** first. Once N64 is genuinely 3D-printable within sub-millimeter OEM accuracy, we will systematically revisit these consoles one at a time using the new `Solid` kernel (zero slab-stacking, zero fake painted vents/ports, zero 64-vertex SubD balloons).

---

## 1. GBA SP (`AGS-101`)
- **L/R Shoulder Triggers Wrong**: Current triggers protrude as rounded nubs attached to exterior bosses; real OEM `AGS-101` L/R triggers are recessed flush into sculpted rear-corner pockets integrated smoothly into the clamshell silhouette.
- **Rear Screw Tunnels Too Shallow**: The 6 rear Y0 Tri-Wing screws sit in shallow dimples instead of deep (`~5–7 mm`) molded cylindrical screw tunnels matching OEM `AGS-101` lower-shell tooling.
- **Action**: Rebuild upper/lower shells from real OEM CAD cross-sections using Fabrica `Solid` hollowing + boolean-subtracted deep screw tunnels + recessed L/R corner trigger pockets + true recessed triggers.

## 2. NES (`NES-001` + `NES-004`)
- **Sub-mm See-Through Gaps Throughout Shell**: Shell is assembled from disconnected wall slabs/frustums separated by `0.3–0.5 mm` air gaps (added to dodge z-fight checks), creating visible hairline slits into the interior when panning around.
- **Holes Around Side A/V Cables & Plate**: Gaps remain around the side yellow/red RCA cables and recessed A/V plate perimeter.
- **Action**: Replace disconnected slab walls with ONE hollowed, boolean-split watertight `Solid` upper shell + lower shell with real boolean-subtracted A/V, RF, power, and controller port openings (zero slab gaps).

## 3. SNES (`SNS-001` + `SNS-005`)
- **Floating Silkscreen Text**: `"SNS-005 DUAL-CD4021"` text floats in mid-air detached from the controller PCB / shell surface.
- **Slab-Stitched Shell**: Verify upper/lower shell halves are unified watertight boolean solids rather than stitched separate slabs.
- **Action**: Fix `SNS-005` silkscreen transform/parenting and rebuild shell halves cleanly on the `Solid` kernel.

## 4. PlayStation 1 (`SCPH-1001` + `SCPH-1010`)
- **Top Deck Geometry Wrong**: The top contour/step geometry and lid transition do not match a real `SCPH-1001`.
- **Controller (`SCPH-1010`) Not Grounded in Real OEM Surfaces**: Similar to N64's blobby controller — elevated flat discs glued onto an approximated organic body instead of real continuous OEM industrial surfaces transitioning between flat button zones and sculpted grips.
- **Memory Card & Controller Plug Sizing Guessed / Wrong**: Plug and Memory Card dimensions/fitment inside the front bay are guessed rather than matched to OEM mechanical specs.
- **Action**: Rebuild from Wesk's `ps1` + `ps1_ctrl` scans and OEM port/card calipers using piecewise-smooth `Solid` CAD + exact boolean-subtracted front port pockets.

## 5. Dreamcast (`HKT-3020` + `HKT-7700`)
- **Console & Controller Invented / Not Matching OEM**: Both `HKT-3020` console (lid, sloped flanks, rear/side details) and `HKT-7700` controller (currently a flat 2D pancake extrusion with a box glued on the rear) do not match real OEM Dreamcast photos/scans.
- **Action**: Rebuild both console and controller from real multi-station OEM CAD derived directly from Wesk's `dreamcast` & `dreamcast_ctrl` scans + studio reference photography using the `Solid` kernel.

## 6. PlayStation 2 (`SCPH-30001` + `SCPH-10010`)
- **Top `NS2` Emblem Placement Wrong**: Real emblem spans across the stepped/ribbed design line properly rather than sitting offset on a single slab.
- **Missing Functional Front Markings & Icons**: Missing `RESET` text + power/standby icon, `EJECT` icon, and proper `MEMORY CARD` slot markings/numbering.
- **Faked USB / i.LINK Ports**: Ports are stacked flat rectangles pasted onto a solid face instead of real boolean-recessed hollow metal shields with recessed tongues and pins.
- **Faked Front Intake Vents**: Front lower grille is dark flat boxes pasted onto a solid slab instead of real boolean-cut open louvered channels into the dark interior.
- **Rear Bulkhead Full Audit Needed**: Verify every rear port (`EXPANSION BAY`, 60mm fan, Optical, AV Multi-Out, AC IN, rocker switch) is genuinely recessed/boolean-cut rather than pasted onto a solid block.
- **Action**: Rebuild `SCPH-30001` as real hollow boolean-cut `Solid` halves with true recessed vents, hollow USB-A & i.LINK S400 shields, and accurate front/top/rear OEM markings.

## 7. GameCube (`DOL-001` + `DOL-003`)
- **Controller (`DOL-003`) Shrink-Wrapped / Deflated Balloon Look**: Coarse 64-vertex SubD fitting destroyed all crisp OEM industrial features (flat button zones, sharp horn-to-grip transitions, clean octagonal gate bezels, trigger housings), producing a lumpy deflated-balloon surface.
- **Top Console Buttons See Through to PCB**: `POWER`, `RESET`, and `OPEN` button openings expose the internal PCB directly instead of seating inside molded internal button barrels/skirts and switch housings.
- **Faked Rear Vent & Rear Ports**: Rear exhaust vent and rear `DIGITAL AV OUT`, `ANALOG AV OUT`, `DC IN 12V` ports need real boolean-subtracted hollow shells + recessed connector shrouds, not pasted boxes.
- **Action**: Rebuild `DOL-003` with piecewise-smooth `Solid` CAD + controlled edge fillets (zero SubD shrink-wrap) and rebuild `DOL-001` top button barrels & boolean-cut rear vents/ports.

## 8. Original Xbox (`X00805` + `The Duke`) — Full Audit Pending
- Not yet visually audited in detail after Phase 2B; requires full OEM caliper/scan audit for real boolean-cut X-shell cooling louvers, real hollow front controller/rear AVIP/Ethernet/AC ports, real deep screw tunnels, and piecewise-smooth `The Duke` shell (eliminating any coarse SubD ballooning).

## 9. Nintendo Wii (`RVL-001` + `RVL-003`) — Full Audit Pending
- Not yet visually audited in detail after Phase 2B; requires full OEM caliper/scan audit for real boolean-cut front disc slot, SD flap/bay, top GameCube port/memcard doors, rear USB/AV/Sensor/DC/fan openings, and true OEM `RVL-003` Wiimote curvature, B-trigger contour, speaker holes, and battery bay.

## 10. GBA (`AGB-001`) & GBC (`CGB-001`) — Printability Audit Pending
- Once Fabrica's `Solid` kernel is proven on N64, audit both handhelds for true single-component 2-manifold `.3mf` printability (`0` slab seams, real wall thickness, exact PCB boss alignment with `AGB_template.kicad_pcb` and OEM `CGB-CPU-01`, deep screw tunnels).
