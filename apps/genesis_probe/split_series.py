"""Extract numbered pictures from the Genesis probe's --series P6 stream."""

import argparse
from pathlib import Path


def pictures(stream):
    """Read the fixed 15-byte headers emitted by picture.omg."""
    while header := stream.read(15):
        if (header[:3] != b"P6\n" or header[3:6] not in (b"256", b"320")
                or header[6:7] != b" " or header[7:10] not in (b"224", b"240")
                or header[10:] != b"\n255\n"):
            raise ValueError("invalid or incomplete probe header")
        size = int(header[3:6]) * int(header[7:10]) * 3
        pixels = stream.read(size)
        if len(pixels) != size:
            raise ValueError("incomplete probe picture")
        yield header + pixels


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stream", type=Path)
    parser.add_argument("directory", type=Path, help="new directory for numbered pictures")
    options = parser.parse_args()
    try:
        with options.stream.open("rb") as stream:
            options.directory.mkdir(parents=True)
            count = 0
            for count, picture in enumerate(pictures(stream), start=1):
                with (options.directory / f"{count:05}.ppm").open("xb") as output:
                    output.write(picture)
            if count == 0:
                raise ValueError("empty probe stream")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
