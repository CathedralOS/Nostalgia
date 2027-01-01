# Resolving a mapper

Follow [the cartridge](../cartridge.omg) into [driver.omg](driver.omg)
for board limits, power-up and register writes. Check [iNES metadata](../ines.omg)
first if the wrong family is selected.

For a bad register write, find the matching family in the driver's imports.
Compare the resulting [bank map](../banks.omg) before changing the shared
read path. For example, [MMC1](mmc/mmc1.omg) and [MMC3](mmc/mmc3.omg)
share the map but decode different sequences of writes.
