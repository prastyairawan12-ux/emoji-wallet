#!/usr/bin/env python3
"""Write exactly one emoji (MELTING FACE, U+1FAE0) to /output/entry.txt."""
import hashlib
import os
import sys
from pathlib import Path

EMOJI = "\U0001FAE0"  # MELTING FACE
EMOJI_NAME = "MELTING FACE"
EXPECTED_CODEPOINT = 0x1FAE0
EXPECTED_BYTES = b"\xf0\x9f\xab\xa0"
EXPECTED_SHA256 = "7468d9d4e6b1266d4e9c557bb75f4ce817bb162addd946bdebfb8ba6c3851be5"

def main() -> None:
    # --check mode: verify the existing output file without rewriting it.
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        out_path = Path("/output") / "entry.txt"
        if not out_path.is_file():
            print(f"FAIL: {out_path} does not exist", file=sys.stderr)
            sys.exit(1)
        data = out_path.read_bytes()
        if data != EXPECTED_BYTES or hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
            print(f"FAIL: {out_path} does not match expected {EMOJI_NAME} output", file=sys.stderr)
            sys.exit(1)
        print(f"OK: {out_path} ({len(data)} bytes, sha256 {EXPECTED_SHA256})")
        return
    # Guard: exactly one code point, and it must be U+1FAE0 MELTING FACE.
    if len(EMOJI) != 1:
        print(f"FAIL: expected exactly 1 code point, got {len(EMOJI)}", file=sys.stderr)
        sys.exit(1)
    if ord(EMOJI) != EXPECTED_CODEPOINT:
        print(f"FAIL: expected U+1FAE0 {EMOJI_NAME}, got U+{ord(EMOJI):04X}", file=sys.stderr)
        sys.exit(1)
    # Guard: the UTF-8 encoding must be exactly the 4 expected bytes.
    encoded = EMOJI.encode("utf-8")
    if encoded != EXPECTED_BYTES:
        print(f"FAIL: UTF-8 bytes {encoded!r} != {EXPECTED_BYTES!r}", file=sys.stderr)
        sys.exit(1)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    if not out_dir.is_dir() or not os.access(out_dir, os.W_OK):
        print(f"FAIL: output directory {out_dir} is not writable", file=sys.stderr)
        sys.exit(1)
    out_path = out_dir / "entry.txt"
    # Write exactly the single emoji as raw bytes, no trailing newline.
    out_path.write_bytes(encoded)
    # Verify after write: byte-for-byte and sha256 self-check.
    data = out_path.read_bytes()
    if data != EXPECTED_BYTES:
        print(f"FAIL: verify-after-write mismatch: got {data!r}, expected {EXPECTED_BYTES!r}", file=sys.stderr)
        sys.exit(1)
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"FAIL: sha256 mismatch: got {digest}, expected {EXPECTED_SHA256}", file=sys.stderr)
        sys.exit(1)
    print(f"Wrote {out_path} ({len(data)} bytes, sha256 {digest})")

if __name__ == "__main__":
    main()
