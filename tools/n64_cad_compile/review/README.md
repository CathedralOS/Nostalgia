# Controller deck review

[CAD compiler](../README.md) · [Qualification](../qualification/README.md) · [Shared inspection path](../qualification/deck_trace.omg) · [Standalone driver](trace.omg)

The [review program](../trace_build.omg) reads the finished upper shell in binary STL millimetres. Use the controller's local coordinate system with Y up and +Z toward the player. Its inspection inputs are the triangle coordinates in their original file order. It needs no face labels, images, board or feature manifest.

## Run the regression

Run from the Nostalgia root with the [project toolchain](../README.md#toolchain). Use the original `n64_ctrl_upper.stl` from the NUS-005.r2 package or reproduce the historical file as follows. These commands isolate both historical source trees in a fresh temporary directory.

```sh
base=$(mktemp -d)
mkdir "$base/Nostalgia" "$base/Fabrica"
git archive 56ea6663 -- tools/n64_cad_compile consoles/n64/core consoles/n64/hardware | tar -x -C "$base/Nostalgia"
git -C ../Fabrica archive fe6e231 -- source | tar -x -C "$base/Fabrica"
ln -s "$PWD/../Silicon" "$base/Silicon"
(
  cd "$base/Nostalgia" &&
  omega build --offline --build-dir build/compiler tools/n64_cad_compile/build.omg &&
  build/compiler/n64_cad_compile controller
)
old="$base/Nostalgia/build/n64_ctrl_upper.stl"
```

Build the [current controller](../README.md#regenerate-and-inspect) into `build/n64_ctrl_upper.stl`, or supply an existing candidate. The review tool is independent of the generator.

```sh
omega build --offline --build-dir build/trace tools/n64_cad_compile/trace_build.omg
build/trace/n64_deck_trace "$old" build/n64_ctrl_upper.stl
```

Two files select regression mode. The first must match SHA-256 `097d8102787d27d37c5b156ff50652f4d00dc37cf6074acaf1192df6398cf9c7`. The program requires that its ledge pass 60 mm on each side, then fail before reaching the rim. The second must pass on both sides. With only one argument the program checks that file as a candidate. Consequently the historical file alone must exit 1. A malformed input, a different control digest or an invalid evaluation exits 2. The capacity is 65,536 triangles.

## Measurement

The [Fabrica inspector](https://github.com/CathedralOS/Fabrica/blob/main/source/design/metrology/README.md#continuous-step-reach) measures the continuous vertical drop between two rails 4 mm apart in Z, from |X| = 36 to 74.25 mm. Both follow the bend, with the deck toward the cord and foot toward the player. The minimum drop tapers from 3.00 to 0.11 mm as the deck turns. At Z = −24 mm the outermost side can lie at most 4.00 mm beyond the uninterrupted reach. These engineering limits allow a corner radius. They require independent physical validation.

[Report](../qualification/README.md) check 6300 records the least margin's actual and required drop, with deck and foot faces. Check 6301 measures the longest interruption along |X|. Check 6302 measures the remaining distance to the rim and identifies its supporting triangle. All three apply to left and right features 22 and 23. Values below are rounded after evaluation.

| NUS-005.r2 | Uninterrupted | Rim | Shortfall | Interruption | Terminal drop |
| --- | ---: | ---: | ---: | ---: | ---: |
| Left | 67.022 | 77.990 | 10.968 | 7.228 | −0.266 |
| Right | 66.923 | 77.991 | 11.068 | 7.327 | −0.266 |

The historical solid satisfied the local height checks at 36, 48 and 60 mm. Its outer drop reverses sign before the end. Keep the [geometry checks](../controller/README.md) and full qualification alongside this review. The rail test alone cannot establish a connected sharp edge or physical fidelity.
