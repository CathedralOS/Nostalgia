"""Verify an Apogee XEX through one ring-driven orbit, optionally encode the capture."""

import argparse
from contextlib import ExitStack
import hashlib
from pathlib import Path
import subprocess
import tempfile


def record(probe, guest, frames, still, movie):
    hashes = set()
    first = None
    checkpoint = None
    with ExitStack() as stack:
        emulator = stack.enter_context(
            subprocess.Popen([probe, "--stream", str(frames + 1), guest], stdout=subprocess.PIPE)
        )
        encoder = None
        if movie:
            encoder = stack.enter_context(
                subprocess.Popen(
                    [
                        "ffmpeg",
                        "-v",
                        "error",
                        "-y",
                        "-f",
                        "image2pipe",
                        "-framerate",
                        "30",
                        "-vcodec",
                        "ppm",
                        "-i",
                        "-",
                        "-an",
                        "-c:v",
                        "libx264",
                        "-threads",
                        "4",
                        "-pix_fmt",
                        "yuv420p",
                        "-crf",
                        "14",
                        "-movflags",
                        "+faststart",
                        movie,
                    ],
                    stdin=subprocess.PIPE,
                )
            )
        try:
            stream = emulator.stdout
            for index in range(frames + 1):
                header = stream.readline() + stream.readline() + stream.readline()
                fields = header.split()
                if len(fields) != 4 or fields[0] != b"P6" or fields[3] != b"255":
                    raise ValueError(f"Invalid PPM at frame {index + 1}")
                width, height = map(int, fields[1:3])
                if not 1 <= width <= 2048 or not 1 <= height <= 2048:
                    raise ValueError("Capture dimensions out of range")
                data = stream.read(width * height * 3)
                if len(data) != width * height * 3:
                    raise ValueError(f"Truncated frame {index + 1}")
                image = header + data
                digest = hashlib.sha256(image).digest()
                if index == frames:
                    if digest != first:
                        raise ValueError("Loop did not return to the starting frame")
                    break
                if digest in hashes:
                    raise ValueError(f"Duplicate image at frame {index + 1}")
                hashes.add(digest)
                if index == 0:
                    first = digest
                    if still:
                        still.write_bytes(image)
                if index == 8:
                    checkpoint = digest
                if encoder:
                    encoder.stdin.write(image)
                if (index + 1) % 30 == 0:
                    print(f"{index + 1} unique frames at {width}x{height}", flush=True)
            if stream.read(1) or emulator.wait(timeout=60):
                raise ValueError("Unexpected end of stream")
            if encoder:
                encoder.stdin.close()
                if encoder.wait(timeout=90):
                    raise ValueError("FFmpeg failed")
        finally:
            for child in (emulator, encoder):
                if child and child.poll() is None:
                    child.kill()
    with tempfile.TemporaryDirectory() as directory:
        restored = Path(directory) / "checkpoint.ppm"
        subprocess.run([probe, "--replay", "9", guest, restored], check=True)
        if hashlib.sha256(restored.read_bytes()).digest() != checkpoint:
            raise ValueError("Checkpoint mismatch after ring wrap")
    print(f"{frames} unique frames, exact rollover and replay. First frame SHA-256 {first.hex()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("guest", type=Path)
    parser.add_argument("--frames", type=int, choices=range(9, 361), metavar="9..360", default=120)
    parser.add_argument("--still", type=Path, help="save the first frame as PPM")
    parser.add_argument("--movie", type=Path, help="encode a 30 fps MP4 with FFmpeg")
    args = parser.parse_args()
    record(args.probe.resolve(), args.guest, args.frames, args.still, args.movie)
