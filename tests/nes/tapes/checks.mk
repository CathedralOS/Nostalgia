# Replay each tape through Studio and compare the exported bytes.
# The matching oracle targets additionally require libretro Mesen.
.PHONY: legacy-dumps
legacy-dumps: desktop $(CHECKS)
	$(CHECKS) legacy-dump "$(GAMES)/USA/Fire Hawk (U) [a1].nes"
	$(CHECKS) legacy-dump "$(GAMES)/USA/Adventures in the Magic Kingdom (U) [a1].nes"
	@set -e; for suffix in "" " [a1]"; do \
		$(STUDIO) "$(GAMES)/USA/Fire Hawk (U)$$suffix.nes" --boards "$(VS_DB)" --frames 720 --expect 0b1b600d41562def966159ba9374ad2950d5451903190fd949557799e429b422; \
		$(STUDIO) "$(GAMES)/USA/Adventures in the Magic Kingdom (U)$$suffix.nes" --boards "$(VS_DB)" --frames 720 --expect 96096de04928ac731c9f00f837578cac37b4d82e3cd133ba3e14319f41f0d941; \
	done

.PHONY: zapper-replay
DUCK_ROM = $(GAMES)/World/Duck Hunt (JUE).nes
DUCK_DIGEST = f7efac32f2cf5e60b458edeef8d115d7cac59a65a167bcdd67dd29fa740e1afc
zapper-replay: desktop optical
	$(STUDIO) "$(DUCK_ROM)" --frames 576 --replay build/duck.fm2 --record build/duck.gcm --expect $(DUCK_DIGEST)
	cmp tests/nes/tapes/duck.gcm build/duck.gcm
	$(STUDIO) "$(DUCK_ROM)" --frames 576 --replay tests/nes/tapes/duck.gcm --record build/duck-back.fm2 --expect $(DUCK_DIGEST)
	cmp build/duck.fm2 build/duck-back.fm2

.PHONY: chip-sizes
CHIP_DIGEST = 421a65550190b0e969dc42c6aab36aea6965b8cfba24802a4bdd21afdd5102ce
chip-sizes: desktop $(CHECKS)
	$(CHECKS) surplus "$(GAMES)/World/Dr Mario (JU) [a2].nes"
	$(STUDIO) "$(GAMES)/World/Dr Mario (JU) [a2].nes" --boards "$(VS_DB)" --frames 720 --expect $(CHIP_DIGEST)
	$(STUDIO) "$(GAMES)/World/Dr Mario (JU).nes" --boards "$(VS_DB)" --frames 720 --expect $(CHIP_DIGEST)

.PHONY: pc10-order
PC10_DIGEST = 0b6958c3a3b81db6ff8d902f4cec959aa68cfcdb8eb02d9aa6e6d7fc0942b428
pc10-order: desktop $(CHECKS)
	$(CHECKS) chip-order "$(GAMES)/PC10/Dr Mario (PC10) [a1].nes"
	$(STUDIO) "$(GAMES)/PC10/Dr Mario (PC10) [a1].nes" --boards "$(VS_DB)" --frames 720 --expect $(PC10_DIGEST)
	$(STUDIO) "$(GAMES)/PC10/Dr Mario (PC10).nes" --boards "$(VS_DB)" --frames 720 --expect $(PC10_DIGEST)

.PHONY: vs
VS_ROM ?= $(GAMES)/Versus/VS Super Mario Bros (VS).nes
VS_DB ?= build/MesenDB.txt
vs: desktop
	$(STUDIO) "$(VS_ROM)" --boards "$(VS_DB)" --frames 600 --replay tests/nes/tapes/coin.gcm --record build/coin.gcm --expect b558023d7f26090e710d1f1503396bce9924058204b08bb91de4e79bbc1004b1
	cmp tests/nes/tapes/coin.gcm build/coin.gcm

.PHONY: vrc6-replay vrc6-oracle
VRC6_ROM ?= $(GAMES)/Translated/Akumajou Densetsu (J) [T-Eng1.0].nes
vrc6-replay: desktop
	$(STUDIO) "$(VRC6_ROM)" --frames 2312 --replay tests/nes/tapes/vrc6.gcm --record build/vrc6.gcm --expect dd1c534f4e450c60cef4b093bf49db8b91d31eedafa6c3e83c9cadbb81b029b6
	cmp tests/nes/tapes/vrc6.gcm build/vrc6.gcm

vrc6-oracle: build/oracle/omega-program
	build/oracle/omega-program "$(REFERENCE)" "$(VRC6_ROM)" tests/nes/tapes/vrc6.gcm --details

.PHONY: latch-replay latch-oracle
PUNCH_ROM ?= $(GAMES)/USA/Punch-Out!! (U).nes
GAIDEN_ROM ?= $(GAMES)/Translated/Fire Emblem Gaiden (J) [T-Eng97b2].nes
latch-replay: desktop
	$(STUDIO) "$(PUNCH_ROM)" --frames 1800 --replay tests/nes/tapes/punch.gcm --record build/punch.gcm --expect a0ded734246e12fca370b15d0ecd40879f80530ec3a420aad69ef9b1c06f2966
	cmp tests/nes/tapes/punch.gcm build/punch.gcm
	$(STUDIO) "$(GAIDEN_ROM)" --frames 1800 --replay tests/nes/tapes/gaiden.gcm --record build/gaiden.gcm --expect 90578cef186cb96daba9a3f64e0e06595f69eddced133822cca2a7253fd500ad
	cmp tests/nes/tapes/gaiden.gcm build/gaiden.gcm

latch-oracle: build/oracle/omega-program
	build/oracle/omega-program "$(REFERENCE)" "$(PUNCH_ROM)" tests/nes/tapes/punch.gcm --details
	build/oracle/omega-program "$(REFERENCE)" "$(GAIDEN_ROM)" tests/nes/tapes/gaiden.gcm --details

.PHONY: vs-oracle
vs-oracle: build/oracle/omega-program
	build/oracle/omega-program "$(REFERENCE)" "$(VS_ROM)" tests/nes/tapes/coin.gcm --details --vs
	build/oracle/omega-program "$(REFERENCE)" "$(GAMES)/Versus/Platoon (VS).nes" tests/nes/tapes/platoon.gcm --details --vs
	build/oracle/omega-program "$(REFERENCE)" "$(GAMES)/Versus/Gradius (VS).nes" tests/nes/tapes/gradius.gcm --details --vs

.PHONY: namco-replay namco-oracle
NAMCO_ROM ?= $(GAMES)/Translated/Splatter House - Wanpaku Graffiti (J) [T-Eng2.0].nes
NAMCO_DB ?= build/MesenDB.txt
namco-replay: desktop
	$(STUDIO) "$(NAMCO_ROM)" --boards "$(NAMCO_DB)" --frames 1800 --replay tests/nes/tapes/namco.gcm --record build/namco.gcm --expect 3f0b7a3ea333988e92434d00ddad03d140d68478eecc2744cc0ce5a06e74e261
	cmp tests/nes/tapes/namco.gcm build/namco.gcm

namco-oracle: build/oracle/omega-program
	build/oracle/omega-program "$(REFERENCE)" "$(NAMCO_ROM)" tests/nes/tapes/namco.gcm --db --details
.PHONY: n163-replay n163-oracle
N163_ROM ?= $(GAMES)/Translated/Splatter House - Wanpaku Graffiti (J) [T-Eng1.0].nes
n163-replay: desktop
	$(STUDIO) "$(N163_ROM)" --boards "$(NAMCO_DB)" --frames 1800 --replay tests/nes/tapes/n163.gcm --record build/n163.gcm --expect 667a35b1f76d8b55ef30cf11b68031fb85500d5e56a415f468e5d17f894f1408
	cmp tests/nes/tapes/n163.gcm build/n163.gcm

n163-oracle: build/oracle/omega-program
	build/oracle/omega-program "$(REFERENCE)" "$(N163_ROM)" tests/nes/tapes/n163.gcm --db --details

.PHONY: magic-replay
MAGIC_ROM ?= $(GAMES)/Hacks/Air Fortress (J) [hFFE].nes
MAGIC_DB ?= build/MesenDB.txt
magic-replay: desktop
	$(STUDIO) "$(MAGIC_ROM)" --boards "$(MAGIC_DB)" --frames 720 --replay tests/nes/tapes/magic.gcm --record build/magic.gcm --expect f98304359d08941eb01b4f8fd07332944c211a7c40146124057b21e9c7cb6d74
	cmp tests/nes/tapes/magic.gcm build/magic.gcm

.PHONY: super-replay
SUPER_ROM ?= $(GAMES)/Hacks/Doki! Doki! Yuuenchi (J) [hFFE].nes
super-replay: desktop
	$(STUDIO) "$(SUPER_ROM)" --boards "$(MAGIC_DB)" --frames 720 --replay tests/nes/tapes/super.gcm --record build/super.gcm --expect 8c10f32007d71c3d02423cc087efabbc854d673f8e7ea46299c337933e139337
	cmp tests/nes/tapes/super.gcm build/super.gcm

.PHONY: bandai-replay
BANDAI_ROM ?= $(GAMES)/Translated/Dragon Ball Z - Kyoushuu! Saiya Jin (J) [T-Eng1.1].nes
BANDAI_DB ?= build/MesenDB.txt
bandai-replay: desktop
	$(STUDIO) "$(BANDAI_ROM)" --boards "$(BANDAI_DB)" --frames 1800 --replay tests/nes/tapes/bandai.gcm --record build/bandai.gcm --expect b8bdc1626b93f3899f746fb1362db80a2e9938843841637df0913efd7162b864
	cmp tests/nes/tapes/bandai.gcm build/bandai.gcm

.PHONY: event-replay
EVENT_ROM ?= $(GAMES)/USA/Nintendo World Championships 1990 (U) [!].nes
EVENT_DB ?= build/MesenDB.txt
event-replay: desktop
	$(STUDIO) "$(EVENT_ROM)" --boards "$(EVENT_DB)" --frames 1800 --replay tests/nes/tapes/event.gcm --record build/event.gcm --expect aaab9be36b2e815383bdf27561383ac55581d355aa6889d9d70358b698afe97e
	cmp tests/nes/tapes/event.gcm build/event.gcm

.PHONY: power-pad-replay track-oracle short-oracle
TRACK_ROM ?= $(GAMES)/USA/World Class Track Meet (U).nes
SHORT_ROM ?= $(GAMES)/USA/Short Order - Eggsplode (U).nes
MAT_DB ?= build/MesenDB.txt
power-pad-replay: desktop
	$(STUDIO) "$(TRACK_ROM)" --boards "$(MAT_DB)" --frames 1200 --replay tests/nes/tapes/track.gcm --record build/track.gcm --expect 7aafb9bf176643000d1168d162b564fa28c8c5b49411892278e15e54863914fb
	cmp tests/nes/tapes/track.gcm build/track.gcm

track-oracle: build/oracle/omega-program
	build/oracle/omega-program "$(REFERENCE)" "$(TRACK_ROM)" tests/nes/tapes/track.gcm --db --details

short-oracle: build/oracle/omega-program
	build/oracle/omega-program "$(REFERENCE)" "$(SHORT_ROM)" tests/nes/tapes/short.gcm --db --details
