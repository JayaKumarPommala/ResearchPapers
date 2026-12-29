#!/usr/bin/env python3
"""Reassemble the byte-identical archived witness GZIP from the committed parts."""
from pathlib import Path
import hashlib
import json
import os
import tempfile

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / "engine/archive_parts/manifest.json").read_text())
target = ROOT / manifest["target"]
def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()
if target.exists():
    if target.stat().st_size == manifest["size"] and digest(target) == manifest["sha256"]:
        print(f"Archive already verified: {target.relative_to(ROOT)}")
        raise SystemExit(0)
    raise SystemExit("Existing witness archive differs. Preserve it elsewhere before restoring.")
with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as output:
    tmp = Path(output.name)
    try:
        for entry in manifest["parts"]:
            part = ROOT / entry["path"]
            if part.stat().st_size != entry["size"] or digest(part) != entry["sha256"]:
                raise ValueError(f"Part checksum failure: {part.name}")
            with part.open("rb") as inp:
                while block := inp.read(1024 * 1024):
                    output.write(block)
        output.flush()
        if tmp.stat().st_size != manifest["size"] or digest(tmp) != manifest["sha256"]:
            raise ValueError("Reconstructed archive checksum failure")
        os.replace(tmp, target)
    finally:
        tmp.unlink(missing_ok=True)
print(f"Restored and verified: {target.relative_to(ROOT)} ({manifest['size']:,} bytes)")
