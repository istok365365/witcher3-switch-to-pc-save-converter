from __future__ import annotations

import argparse
import shutil
import struct
import zlib
from pathlib import Path


NXZS_HEADER = b"NXZS"
OXZS_HEADER = b"OXZS"
PC_SAVE_HEADER = b"SNFHFZLC"


def convert_save(source_path: Path, destination_path: Path) -> tuple[str, int, int]:
    data = source_path.read_bytes()
    magic = data[:4]

    if magic == OXZS_HEADER:
        raise ValueError(
            f"{source_path.name}: OXZS auto/checkpoint save skipped; "
            "make a manual save on Switch for the supported NXZS format"
        )

    if magic != NXZS_HEADER:
        raise ValueError(f"{source_path.name}: unsupported save header {magic!r}")

    if len(data) < 12:
        raise ValueError(f"{source_path.name}: NXZS save is too small")

    expected_size, compressed_size = struct.unpack("<II", data[4:12])
    compressed = data[12:]
    if compressed_size != len(compressed):
        raise ValueError(
            f"{source_path.name}: header says compressed size {compressed_size}, "
            f"but file has {len(compressed)} bytes after the header"
        )

    try:
        decompressed = zlib.decompress(compressed)
    except zlib.error as exc:
        raise ValueError(f"{source_path.name}: zlib decompression failed: {exc}") from exc

    if expected_size != len(decompressed):
        raise ValueError(
            f"{source_path.name}: header says decompressed size {expected_size}, "
            f"but zlib produced {len(decompressed)} bytes"
        )

    if not decompressed.startswith(PC_SAVE_HEADER):
        raise ValueError(
            f"{source_path.name}: converted payload does not start with {PC_SAVE_HEADER!r}"
        )

    destination_path.write_bytes(decompressed)
    return "NXZS zlib", len(data), len(decompressed)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert The Witcher 3 Nintendo Switch JKSV saves to PC saves."
    )
    parser.add_argument(
        "--input",
        "--source",
        dest="source",
        type=Path,
        default=Path("input"),
        help="Folder containing Switch .sav/.req/.png files. Default: input",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("output"),
        help="Folder to receive PC-compatible save files. Default: output",
    )
    args = parser.parse_args()

    source = args.source
    output = args.output
    if not source.is_dir():
        raise SystemExit(f"Input folder does not exist: {source}")

    output.mkdir(parents=True, exist_ok=True)

    converted_names: set[str] = set()
    skipped: list[str] = []
    for source_path in sorted(source.iterdir()):
        if not source_path.is_file() or source_path.name.startswith("."):
            continue

        if source_path.suffix.lower() != ".sav":
            continue

        destination_path = output / source_path.name
        try:
            mode, original_size, pc_size = convert_save(source_path, destination_path)
        except ValueError as exc:
            skipped.append(str(exc))
            continue

        converted_names.add(source_path.stem)
        print(f"converted {source_path.name}: {mode}, {original_size} -> {pc_size} bytes")

    copied = 0
    for source_path in sorted(source.iterdir()):
        if (
            source_path.is_file()
            and source_path.suffix.lower() in {".req", ".png"}
            and source_path.stem in converted_names
        ):
            shutil.copy2(source_path, output / source_path.name)
            copied += 1
            print(f"copied    {source_path.name}")

    print()
    print(f"Converted saves: {len(converted_names)}")
    print(f"Copied metadata/thumbnails: {copied}")
    if skipped:
        print("Skipped saves:")
        for reason in skipped:
            print(f"  - {reason}")
    print(f"Output: {output.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
