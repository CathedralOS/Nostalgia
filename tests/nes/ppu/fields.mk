# Full-field PPUSim regression cases. The working directory holds
# each build's PLA cache. Movie and database paths must be absolute.
# USA cartridge checks share the same database and half-clock delay.
DISCRETE_DB ?= build/MesenDB.txt
comma := ,
define retail_field
cd $(PPU_OUT) && ./omega-program "$(GAMES)/USA/$(1)" $(2) all $(3) 1 "$(call probe_path,$(DISCRETE_DB))"
endef

# Keep the first-pixel discrepancies in the strict probe. The second
# target changes only the decoder in a separately linked PPUSim.
define check_boundary
cd $(1) && ./omega-program "$(GAMES)/USA/$(2)" $(3) all 1 1 "$(call probe_path,$(DISCRETE_DB))"
endef

.PHONY: boundary-fields boundary-north boundary-racer boundary-noid boundary-settling
boundary-fields: boundary-north boundary-racer boundary-noid

boundary-north: $(PPU_OUT)/omega-program
	$(call check_boundary,$(PPU_OUT),North & South (U).nes,296)

boundary-racer: $(PPU_OUT)/omega-program
	$(call check_boundary,$(PPU_OUT),Rad Racer 2 (U) [!].nes,443)

boundary-noid: $(PPU_OUT)/omega-program
	$(call check_boundary,$(PPU_OUT),Yo! Noid (U).nes,429)

boundary-settling: ppu-settling
	$(call check_boundary,$(SETTLE)/run,North & South (U).nes,296)
	$(call check_boundary,$(SETTLE)/run,Rad Racer 2 (U) [!].nes,443)
	$(call check_boundary,$(SETTLE)/run,Yo! Noid (U).nes,429)

# Same strobes and comparison as stock, with an isolated model
# of the pre-render transition inside the simulated row decoder.
.PHONY: precharge-fields
precharge-fields: ppu-precharge
	$(call check_boundary,$(PRECHARGE)/run,Rolling Thunder (U).nes,59)
	$(call check_boundary,$(PRECHARGE)/run,Rolling Thunder (U).nes,62)
	$(call check_boundary,$(PRECHARGE)/run,Jungle Book$(comma) The (U).nes,447)
	cd $(PRECHARGE)/run && ./omega-program "$(GAMES)/World/Fantastic Adventures of Dizzy, The (Aladdin) (UE).nes" 449 all 1 1 "$(call probe_path,$(DISCRETE_DB))"

# Start before the rendering interruptions and follow subsequent
# fields without reseeding OAM. Stock and experimental probes share inputs.
.PHONY: evaluation-fields evaluation-stock evaluation-combined
evaluation-fields: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/World/Baseball (UE) [!].nes" 3 all 2 1 "$(call probe_path,$(DISCRETE_DB))"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/World/Baseball (UE) [!].nes" 202 all 2 1 "$(call probe_path,$(DISCRETE_DB))"

define evaluation_replay
cd $(1) && ./omega-program "$(GAMES)/$(2)" $(3) all $(4) 1 "$(call probe_path,$(DISCRETE_DB))"
endef

# Each stock failure is visible even when an earlier field disagrees.
.PHONY: baseball-204 baseball-205 paperboy-405
evaluation-stock: baseball-204 baseball-205 paperboy-405
baseball-204: $(PPU_OUT)/omega-program
	$(call evaluation_replay,$(PPU_OUT),World/Baseball (UE) [!].nes,204,3)
baseball-205: $(PPU_OUT)/omega-program
	$(call evaluation_replay,$(PPU_OUT),World/Baseball (UE) [!].nes,205,4)
paperboy-405: $(PPU_OUT)/omega-program
	$(call evaluation_replay,$(PPU_OUT),USA/Paperboy (U).nes,405,2)

evaluation-combined: ppu-combined
	$(call evaluation_replay,$(COMBINED)/run,World/Baseball (UE) [!].nes,204,3)
	$(call evaluation_replay,$(COMBINED)/run,World/Baseball (UE) [!].nes,205,4)
	$(call evaluation_replay,$(COMBINED)/run,USA/Paperboy (U).nes,405,2)

# A lead equal to frame - 1 starts the gate run at reset.
.PHONY: first-fields
first-fields: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program --first-line
	$(call retail_field,American Gladiators (U).nes,1,0)
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Europe/Kick Off (E).nes" 1 all 0 1 "$(call probe_path,$(DISCRETE_DB))"
	$(call retail_field,Lode Runner (U).nes,2,1)

# A mapper write starts just before the NTSC field boundary.
# Frame 673 also transfers sprite data across dot 320.
.PHONY: divider-fields
divider-fields: $(PPU_OUT)/omega-program
	@test -s "$(DISCRETE_DB)"
	$(call retail_field,Fantasy Zone (U).nes,312,1)
	$(call retail_field,Fantasy Zone (U).nes,673,1)
	$(call retail_field,Fantasy Zone (U).nes,673,2)

.PHONY: emphasis-fields
emphasis-fields: $(PPU_OUT)/omega-program
	@test -s "$(DISCRETE_DB)"
	$(call retail_field,Wayne Gretzky Hockey (U).nes,622,1)
	$(call retail_field,Wayne Gretzky Hockey (U).nes,630,1)
	$(call retail_field,Wayne Gretzky Hockey (U).nes,717,1)

.PHONY: upload-fields
upload-fields: $(PPU_OUT)/omega-program
	@test -s "$(DISCRETE_DB)"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Europe/Super Sports Challenge (Aladdin) (E).nes" 499 all 1 1 "$(call probe_path,$(DISCRETE_DB))"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Translated/Ganbare Goemon! - Karakuri Douchuu (J) [hFFE][T-Eng].nes" 180 all 1 1 "$(call probe_path,$(DISCRETE_DB))"

# The requested lead begins with an unfinished PPUDATA transfer.
# The gate driver must back up one more field to observe the strobe.
.PHONY: pending-fields
pending-fields: $(PPU_OUT)/omega-program
	@test -s "$(DISCRETE_DB)"
	$(call retail_field,Indiana Jones and the Temple of Doom (Tengen) (U).nes,5,1)
	$(call retail_field,Indiana Jones and the Temple of Doom (U).nes,5,1)
	$(call retail_field,Amagon (U).nes,206,1)
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Europe/Mega Man (E) [!].nes" 332 all 1 1 "$(call probe_path,$(DISCRETE_DB))"

.PHONY: outer-fields
outer-fields: $(PPU_OUT)/omega-program
	@test -s "$(DISCRETE_DB)"
	$(call retail_field,Deathbots (U).nes,238,1)
	$(call retail_field,Caltron 6-in-1 (U).nes,203,1)
	$(call retail_field,Adventures of Captain Comic$(comma) The (U).nes,4,1)
	$(call retail_field,Double Strike (U) (V1.0).nes,2,1)

.PHONY: discrete-fields banked-fields retail-scroll-fields
discrete-fields: $(PPU_OUT)/omega-program
	@test -s "$(DISCRETE_DB)"
	$(call retail_field,Gotcha! (U).nes,523,1)
	$(call retail_field,Dragon Power (U).nes,481,1)
	$(call retail_field,Battletoads Double Dragon (U).nes,202,1)
	$(call retail_field,Battletoads Double Dragon (U).nes,720,1)

banked-fields: $(PPU_OUT)/omega-program
	@test -s "$(DISCRETE_DB)"
	$(call retail_field,Pinbot (U).nes,4,2)
	$(call retail_field,Pinbot (U).nes,202,1)
	$(call retail_field,Pro Sport Hockey (U).nes,720,1)
	$(call retail_field,Fantasy Zone (U).nes,21,1)

retail-scroll-fields: $(PPU_OUT)/omega-program
	@test -s "$(DISCRETE_DB)"
	$(call retail_field,Kid Kool (U).nes,40,1)
	$(call retail_field,Arkanoid (U).nes,213,1)
	$(call retail_field,Toxic Crusaders (U).nes,406,1)
	$(call retail_field,Little Ninja Brothers (U).nes,253,1)
	$(call retail_field,Adventures of Bayou Billy$(comma) The (U).nes,15,1)

# All differing frames in the 1,800-frame Namcot 340 oracle run.
.PHONY: namco-fields
NAMCO_FIELDS ?= 1675 1680 1682 1698 1701 1702 1703 1704 1706 1715 1716 1717 1719 1724 1732 1736 1739 1764 1767 1768 1769 1771 1772 1796
define check_namco
	@test -s "$(NAMCO_DB)"
	cd $(PPU_OUT) && { failed=0; for frame in $(NAMCO_FIELDS); do \
		echo "$(1) frame $$frame"; \
		./omega-program "$(call probe_path,$(2))" "$$frame" all 1 1 "$(call probe_path,$(NAMCO_DB))" "$(CURDIR)/tests/tapes/$(3).gcm" || failed=1; \
	done; exit $$failed; }
endef
namco-fields: $(PPU_OUT)/omega-program
	$(call check_namco,Namcot 340,$(NAMCO_ROM),namco)

.PHONY: n163-fields
n163-fields: $(PPU_OUT)/omega-program
	$(call check_namco,Mapper 19,$(N163_ROM),n163)

.PHONY: scroll-fields
G101_ROM ?= $(GAMES)/Translated/Kaiketsu Yanchamaru 2 - Karakuri Land (J) [T-Eng1.01].nes
scroll-fields: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && { failed=0; for frame in 212 213 720; do \
		./omega-program "$(call probe_path,$(G101_ROM))" "$$frame" all 1 1 || failed=1; \
	done; exit $$failed; }

.PHONY: mmc1-fields
MMC1_ROM ?= $(GAMES)/USA/Demon Sword (U).nes
mmc1-fields: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && { failed=0; for frame in 214 268 378; do \
		./omega-program "$(call probe_path,$(MMC1_ROM))" "$$frame" all 1 1 || failed=1; \
	done; exit $$failed; }

.PHONY: sxrom-fields
sxrom-fields: $(PPU_OUT)/omega-program
	@test -s "$(DISCRETE_DB)"
	$(call retail_field,Genghis Khan (U).nes,250,1)
	$(call retail_field,Genghis Khan (U).nes,254,1)
	$(call retail_field,Genghis Khan (U).nes,451,1)
	$(call retail_field,Dragon Warrior 3 (U).nes,720,1)
	$(call retail_field,Dragon Warrior 4 (U).nes,720,1)
	$(call retail_field,Nobunaga's Ambition (U).nes,720,1)
	$(call retail_field,Romance of the Three Kingdoms (U).nes,720,1)

VRC_ROM ?= $(GAMES)/Translated/TwinBee 3 - Poko Poko Dai Maou (J) [T-Eng1.02].nes
define check_vrc
	cd $(1) && { failed=0; for frame in 342 409 685 720; do \
		./omega-program "$(VRC_ROM)" "$$frame" all 0 1 || failed=1; \
	done; exit $$failed; }
endef
vrc-fields: $(PPU_OUT)/omega-program
	$(call check_vrc,$(PPU_OUT))

.PHONY: camerica-fields
CAMERICA_DB ?= build/MesenDB.txt
camerica-fields: $(PPU_OUT)/omega-program
	@test -s "$(CAMERICA_DB)"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/USA/Ultimate Stuntman (U).nes" 47 all 4 1 "$(call probe_path,$(CAMERICA_DB))"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/USA/Ultimate Stuntman (U).nes" 337 all 1 1 "$(call probe_path,$(CAMERICA_DB))"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/USA/Fantastic Adventures of Dizzy, The (U).nes" 11 all 4 1 "$(call probe_path,$(CAMERICA_DB))"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/USA/Fantastic Adventures of Dizzy, The (U).nes" 280 all 4 1 "$(call probe_path,$(CAMERICA_DB))"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/USA/Fire Hawk (U).nes" 397 all 1 1 "$(call probe_path,$(CAMERICA_DB))"

.PHONY: vrc6-fields
vrc6-fields: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && { failed=0; for frame in 777 2253 2254 2256; do \
		./omega-program "$(VRC6_ROM)" "$$frame" all 1 1 "" "$(CURDIR)/tests/tapes/vrc6.gcm" || failed=1; \
	done; exit $$failed; }

.PHONY: vrc-settling
vrc-settling: ppu-settling
	$(call check_vrc,$(SETTLE)/run)

# Selected fields that expose register races or differ from the reference.
# Run from the build directory so the simulator's PLA cache stays local.
ppu-fields: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/USA/Super Mario Bros 3 (U) (PRG 0).nes" 11 all 0 1
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/USA/Super Mario Bros 3 (U) (PRG 0).nes" 202 all 0 1
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Europe/Super Mario Bros 3 (E).nes" 202 all 0 6
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Europe/Super Mario Bros 3 (E).nes" 24 all 0 6
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Europe/Super Mario Bros 3 (E).nes" 9 all 0 6
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Europe/Super Mario Bros 2 (E) [!].nes" 5 all 2 6
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/USA/Metroid (U).nes" 412 all 10 1

.PHONY: vs-fields vs-rgb
vs-rgb: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program --rgb

vs-fields: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Versus/Soccer (VS).nes" 180 all 1 1 "$(abspath $(VS_DB))"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Versus/Gradius (VS).nes" 404 all 4 1 "$(abspath $(VS_DB))"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Versus/Gradius (VS).nes" 601 all 0 1 "$(abspath $(VS_DB))"

define check_latches
	cd $(1) && { failed=0; \
		./omega-program "$(PUNCH_ROM)" 1381 all 1 1 "" "$(CURDIR)/tests/tapes/punch.gcm" || failed=1; \
		./omega-program "$(GAIDEN_ROM)" 611 all 1 1 "" "$(CURDIR)/tests/tapes/gaiden.gcm" || failed=1; \
		exit $$failed; }
endef

.PHONY: movie-fields latch-fields latch-settling
movie-fields: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program "$(PUNCH_ROM)" 1379 all 1 1 "" "$(CURDIR)/tests/tapes/punch.gcm"
	cd $(PPU_OUT) && ./omega-program "$(GAIDEN_ROM)" 610 all 1 1 "" "$(CURDIR)/tests/tapes/gaiden.gcm"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Versus/Platoon (VS).nes" 1561 all 1 1 "$(call probe_path,$(VS_DB))" "$(CURDIR)/tests/tapes/platoon.gcm"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Versus/Gradius (VS).nes" 1561 all 1 1 "$(call probe_path,$(VS_DB))" "$(CURDIR)/tests/tapes/gradius.gcm"

latch-fields: $(PPU_OUT)/omega-program
	$(call check_latches,$(PPU_OUT))

latch-settling: ppu-settling
	$(call check_latches,$(SETTLE)/run)

.PHONY: ppu-render-port
ppu-render-port: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program --render-port

.PHONY: ppu-refresh dma-fields
ppu-refresh: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program --refresh

dma-fields: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && { for rom in "$(GAMES)/USA/Digger - The Legend of the Lost City (U).nes" \
		"$(GAMES)/Europe/Digger T. Rock - The Legend of the Lost City (E).nes"; do \
		for frame in 4 5 6; do \
			./omega-program "$$rom" "$$frame" all 1 1 "$(call probe_path,$(DISCRETE_DB))" || exit 1; \
		done; \
	done; }

.PHONY: magic-fields
magic-fields: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && { for frame in 180 202 720; do \
		./omega-program "$(call probe_path,$(MAGIC_ROM))" "$$frame" all 1 1 "$(call probe_path,$(MAGIC_DB))" \
			"$(CURDIR)/tests/tapes/magic.gcm" || exit 1; \
	done; }

# Each game leaves OAMADDR live across PAL blanking before DMA.
.PHONY: refresh-fields
refresh-fields: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Europe/Adventures of Rad Gravity, The (E).nes" 418 all 1 1 "$(call probe_path,$(DISCRETE_DB))"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Europe/Mario & Yoshi (E) [!].nes" 19 all 1 1 "$(call probe_path,$(DISCRETE_DB))"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Europe/Teenage Mutant Hero Turtles (E).nes" 539 all 1 1 "$(call probe_path,$(DISCRETE_DB))"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Europe/Legend of Prince Valiant, The (E).nes" 52 all 1 1 "$(call probe_path,$(DISCRETE_DB))"
	cd $(PPU_OUT) && ./omega-program "$(GAMES)/Europe/Legend of Prince Valiant, The (E).nes" 445 all 2 1 "$(call probe_path,$(DISCRETE_DB))"

.PHONY: ppu-clear
ppu-clear: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program --clear

.PHONY: super-fields
SUPER_FRAMES ?= 180 202 452
super-fields: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && { for frame in $(SUPER_FRAMES); do \
		./omega-program "$(call probe_path,$(SUPER_ROM))" "$$frame" all 1 1 "$(call probe_path,$(MAGIC_DB))" \
			"$(CURDIR)/tests/tapes/super.gcm" || exit 1; \
	done; }

# All 33 disputed fields of the Bandai tape. Preserve the original
# simulator's nonzero status on a mismatch, including the first dot.
BANDAI_FRAMES ?= 1078 1079 1084 1086 1087 1088 1094 1099 1106 1107 1108 1110 1111 1112 1115 1120 1124 1126 1127 1128 1130 1131 1132 1134 1136 1159 1163 1164 1166 1167 1172 1175 1176
# Arguments are the runner directory, frames, cartridge, DB and input tape.
define tape_fields
cd $(1) && { status=0; for frame in $(2); do \
	echo "Frame $$frame"; \
	./omega-program "$(call probe_path,$(3))" "$$frame" all 1 1 "$(call probe_path,$(4))" \
		"$(CURDIR)/tests/tapes/$(5).gcm" || status=1; \
done; exit $$status; }
endef
.PHONY: bandai-fields bandai-settling
bandai-fields: $(PPU_OUT)/omega-program
	$(call tape_fields,$(PPU_OUT),$(BANDAI_FRAMES),$(BANDAI_ROM),$(BANDAI_DB),bandai)

bandai-settling: ppu-settling
	$(call tape_fields,$(SETTLE)/run,$(BANDAI_FRAMES),$(BANDAI_ROM),$(BANDAI_DB),bandai)

.PHONY: event-fields
event-fields: $(PPU_OUT)/omega-program
	$(call tape_fields,$(PPU_OUT),16 184 802 1800,$(EVENT_ROM),$(EVENT_DB),event)

TRACK_FRAMES ?= 855 863 867 883 897 913 975 983 991 1041 1049 1095 1099 1145 1187 1191 1195
.PHONY: track-fields track-settling short-fields
track-fields: $(PPU_OUT)/omega-program
	$(call tape_fields,$(PPU_OUT),$(TRACK_FRAMES),$(TRACK_ROM),$(MAT_DB),track)

track-settling: ppu-settling
	$(call tape_fields,$(SETTLE)/run,$(TRACK_FRAMES),$(TRACK_ROM),$(MAT_DB),track)

short-fields: $(PPU_OUT)/omega-program
	$(call tape_fields,$(PPU_OUT),282 283 284 300,$(SHORT_ROM),$(MAT_DB),short)
