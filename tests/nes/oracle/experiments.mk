# Keep experimental libraries out of the normal reference and its checkout.
TIMING_REV := db07fcfce64cb09e95b4c61bff39d94c457eeddb
TIMING_LIB := build/timing-$(TIMING_REV).dylib
TIMING_ROM ?= $(GAMES)/USA/Race America (U).nes

OAM_LIB := build/oam-$(TIMING_REV).dylib
OAM_ROM ?= $(GAMES)/USA/Arch Rivals (U).nes

$(TIMING_LIB): tests/nes/oracle/cpu-timing.patch
$(OAM_LIB): tests/nes/oracle/oam-option.patch

$(TIMING_LIB) $(OAM_LIB): tests/nes/oracle/experiments.mk
	@echo "Building separate reference with $(filter %.patch,$^)"
	@set -e; dir=$$(mktemp -d "$(CURDIR)/build/mesen-trial.XXXXXX"); \
	git -C "$(MESEN)" archive "$(TIMING_REV)" >"$$dir/source.tar"; \
	tar -xf "$$dir/source.tar" -C "$$dir"; \
	patch -d "$$dir" -p1 -f <"$(filter %.patch,$^)"; \
	$(MAKE) -C "$$dir/Libretro" platform=osx ARCHFLAGS="-arch arm64"; \
	cp "$$dir/Libretro/mesen_libretro.dylib" "$@"

.PHONY: oam-experiment
oam-experiment: build/oracle/omega-program $(OAM_LIB)
	@echo "Mesen with the optional OAM row corruption setting enabled"
	build/oracle/omega-program "$(abspath $(OAM_LIB))" "$(OAM_ROM)" --db --details

POLL_ROM ?= $(GAMES)/USA/Gotcha! (U).nes
.PHONY: poll-experiment
poll-experiment: build/oracle/omega-program
	build/oracle/omega-program "$(REFERENCE)" "$(POLL_ROM)" --poll-241 --db --details

.PHONY: timing-experiment
timing-experiment: build/oracle/omega-program $(TIMING_LIB)
	@echo "Experimental Mesen with branch and JSR timing changes"
	build/oracle/omega-program "$(abspath $(TIMING_LIB))" "$(TIMING_ROM)" --db --details
