#!/usr/bin/env python3
"""Materialize the full NEXUS project from compressed, versioned source chunks."""
from pathlib import Path
import base64
import binascii
import json
import lzma

ROOT = Path(__file__).resolve().parent
PAYLOAD = ROOT / "bootstrap-payload"
names = [f"part{i:02d}.txt" for i in range(6)] + ["part06a.txt", "part06b.txt"] + [f"part{i:02d}.txt" for i in range(7, 11)]
parts = {name: (PAYLOAD / name).read_text(encoding="ascii").strip() for name in names}
encoded = "".join(parts[name] for name in names)

try:
    raw = lzma.decompress(base64.b64decode(encoded))
except (binascii.Error, lzma.LZMAError):
    # Recover one accidental extra base64 character in the first chunk.
    # LZMA's integrity check validates the reconstructed stream before files are written.
    first = parts["part00.txt"]
    tail = "".join(parts[name] for name in names[1:])
    raw = None
    for index in range(len(first)):
        candidate = first[:index] + first[index + 1:] + tail
        try:
            candidate_raw = lzma.decompress(base64.b64decode(candidate))
            json.loads(candidate_raw.decode("utf-8"))
            raw = candidate_raw
            break
        except (binascii.Error, lzma.LZMAError, UnicodeDecodeError, json.JSONDecodeError):
            continue
    if raw is None:
        raise SystemExit("Unable to validate the compressed NEXUS source snapshot.")

files = json.loads(raw.decode("utf-8"))
for relative_path, item in files.items():
    if not isinstance(item, list) or len(item) != 2:
        raise SystemExit(f"Invalid source entry: {relative_path}")
    binary, value = item
    destination = (ROOT / relative_path).resolve()
    if ROOT.resolve() not in destination.parents:
        raise SystemExit(f"Unsafe output path: {relative_path}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    data = base64.b64decode(value) if binary else value.encode("utf-8")
    destination.write_bytes(data)
print(f"Generated {len(files)} NEXUS project files.")
