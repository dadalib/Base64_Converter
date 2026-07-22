#!/usr/bin/env python3
"""
Base64 Tool
===========

This tool allows you to:
✔ Encode any file (PDF, CSV, etc.) into Base64 format
✔ Decode a Base64 file back to its original format

💡 What is Base64?
Base64 is a way to convert binary files (like PDFs or images) into text.
This is useful when sending files via APIs, JSON, or email systems.

💡 Typical IT use cases:
- Sending files via REST APIs (e.g., Microsoft Graph, Defender APIs)
- Storing files inside JSON payloads
- Debugging encoded data in logs
"""

import base64
import argparse
from pathlib import Path
import logging
import sys


# -----------------------------------------------------------------------------
# CONFIGURE LOGGING
# -----------------------------------------------------------------------------
# Logging is preferred over "print" because:
# ✔ It provides timestamps
# ✔ It helps troubleshooting in enterprise environments
# ✔ It can be redirected to files later if needed
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# -----------------------------------------------------------------------------
# FUNCTION: ENCODE FILE TO BASE64
# -----------------------------------------------------------------------------
def encode_file(input_file: Path, output_file: Path):
    """
    Convert a file into Base64 format.

    Steps:
    1. Open the input file in binary mode (rb = read binary)
    2. Read all bytes from the file
    3. Encode those bytes into Base64
    4. Convert the result into readable text (UTF-8)
    5. Save the result into the output file

    Args:
        input_file (Path): Path to the file to encode
        output_file (Path): Path where the Base64 result will be saved
    """

    try:
        logging.info("Encoding file...")

        # Step 1 + 2: Read the original file as binary
        with input_file.open("rb") as f:
            file_bytes = f.read()

        # Step 3: Encode to Base64
        base64_bytes = base64.b64encode(file_bytes)

        # Step 4: Convert bytes to string (human-readable text)
        base64_text = base64_bytes.decode("utf-8")

        # Step 5: Write Base64 text to output file
        output_file.write_text(base64_text)

        logging.info(f"✅ Encoded {input_file} → {output_file}")

    except Exception as e:
        logging.error(f"❌ Encoding failed: {e}")
        sys.exit(1)


# -----------------------------------------------------------------------------
# FUNCTION: DECODE BASE64 TO FILE
# -----------------------------------------------------------------------------
def decode_file(input_file: Path, output_file: Path):
    """
    Convert a Base64 file back to its original binary format.

    Steps:
    1. Open the Base64 file in text mode
    2. Read the Base64 string
    3. Decode it into binary data
    4. Save the binary data into a file

    Args:
        input_file (Path): Path to the Base64 file
        output_file (Path): Path where the decoded file will be saved
    """

    try:
        logging.info("Decoding file...")

        # Step 1 + 2: Read Base64 text
        with input_file.open("r") as f:
            base64_text = f.read()

        # Step 3: Convert Base64 text back to binary
        file_bytes = base64.b64decode(base64_text)

        # Step 4: Save decoded file
        output_file.write_bytes(file_bytes)

        logging.info(f"✅ Decoded {input_file} → {output_file}")

    except base64.binascii.Error:
        logging.error("❌ Invalid Base64 input file.")
        sys.exit(1)
    except Exception as e:
        logging.error(f"❌ Decoding failed: {e}")
        sys.exit(1)


# -----------------------------------------------------------------------------
# MAIN PROGRAM ENTRY POINT
# -----------------------------------------------------------------------------
def main():
    """
    Main function that handles:
    ✔ Command-line arguments (CLI mode)
    ✔ Drag & drop usage (Windows users)

    There are two ways to use this tool:

    1. CLI mode:
       Base64Tool encode file.pdf file.b64
       Base64Tool decode file.b64 file.pdf

    2. Drag & Drop:
       - Drag a file onto the .exe
       - Tool will automatically detect encode/decode
    """

    # -------------------------------------------------------------------------
    # DRAG & DROP SUPPORT
    # -------------------------------------------------------------------------
    # If user drags a file onto the executable, only 1 argument is passed
    if len(sys.argv) == 2:
        input_path = Path(sys.argv[1])

        # Check if file exists
        if not input_path.exists():
            logging.error("❌ Input file does not exist.")
            sys.exit(1)

        # If it's a .b64 file → decode
        if input_path.suffix.lower() == ".b64":
            #output_path = input_path.with_suffix(".decoded")
            output_path = Path(str(input_path)[:-4])
            decode_file(input_path, output_path)

        # Otherwise → encode
        else:
            #output_path = input_path.with_suffix(".b64")
            output_path = Path(str(input_path) + ".b64")
            encode_file(input_path, output_path)

        sys.exit(0)

    # -------------------------------------------------------------------------
    # COMMAND LINE ARGUMENTS (CLI MODE)
    # -------------------------------------------------------------------------
    parser = argparse.ArgumentParser(
        description="Convert any file to Base64 and back",
        epilog="""
Examples:
  Encode a file:
    Base64Tool encode file.pdf file.b64

  Decode a file:
    Base64Tool decode file.b64 file.pdf
"""
    )

    # Mode argument: encode or decode
    parser.add_argument(
        "mode",
        choices=["encode", "decode"],
        help="encode: file → base64 | decode: base64 → file"
    )

    # Input file path
    parser.add_argument("input", help="Input file path")

    # Output file path
    parser.add_argument("output", help="Output file path")

    # Version display
    parser.add_argument(
        "--version",
        action="version",
        version="Base64 Tool v1.0"
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    # -------------------------------------------------------------------------
    # VALIDATION
    # -------------------------------------------------------------------------
    if not input_path.exists():
        logging.error("❌ Input file does not exist.")
        sys.exit(1)

    if output_path.exists():
        logging.error("⚠️ Output file already exists.")
        sys.exit(1)

    # -------------------------------------------------------------------------
    # EXECUTION
    # -------------------------------------------------------------------------
    if args.mode == "encode":
        encode_file(input_path, output_path)
    else:
        decode_file(input_path, output_path)

    sys.exit(0)


# -----------------------------------------------------------------------------
# SCRIPT ENTRY POINT
# -----------------------------------------------------------------------------
# This ensures the script runs only when executed directly
# (not when imported as a module)
if __name__ == "__main__":
    main()