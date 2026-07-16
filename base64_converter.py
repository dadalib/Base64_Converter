#!/usr/bin/env python3
"""
Base64 Converter
- Encode PDF/CSV to Base64
- Decode Base64 back to PDF/CSV
Python 3.13+
"""

import base64
import argparse
from pathlib import Path


def encode_file(input_file: Path, output_file: Path):
    """Encode a file (PDF/CSV) to Base64"""
    with input_file.open("rb") as f:
        encoded_data = base64.b64encode(f.read())

    output_file.write_bytes(encoded_data)
    print(f"✅ Encoded {input_file} → {output_file}")


def decode_file(input_file: Path, output_file: Path):
    """Decode a Base64 file back to PDF/CSV"""
    with input_file.open("rb") as f:
        decoded_data = base64.b64decode(f.read())

    output_file.write_bytes(decoded_data)
    print(f"✅ Decoded {input_file} → {output_file}")


def main():
    parser = argparse.ArgumentParser(
        description="Convert PDF/CSV to Base64 and Base64 back to PDF/CSV"
    )

    parser.add_argument(
        "mode",
        choices=["encode", "decode"],
        help="encode: file → base64 | decode: base64 → file"
    )
    parser.add_argument("input", help="Input file path")
    parser.add_argument("output", help="Output file path")

    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        print("❌ Input file does not exist.")
        return

    if args.mode == "encode":
        encode_file(input_path, output_path)
    else:
        decode_file(input_path, output_path)


if __name__ == "__main__":
    main()