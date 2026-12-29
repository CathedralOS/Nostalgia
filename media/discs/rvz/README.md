# `disc/rvz` — RVZ / WIA PRNG, Packing & Digest Helpers

Supporting cryptographic and junk-reconstruction kernels behind [`../rvz.omg`](../rvz.omg).

| File | Responsibility |
| --- | --- |
| [`lfg.omg`](lfg.omg) | Pure-Omega FIPS 180-4 SHA-1 digest, GameCube/Wii Lagged Fibonacci PRNG (`k=521, j=32, f=xor` with exact `>> 18` byte-1 quirk), RVZ chunk unpacking (`rvz_packed_size != 0`), and WIA Purge stream decoder. |
