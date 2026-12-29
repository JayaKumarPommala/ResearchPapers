#!/usr/bin/env python3
"""Reconstruct the original frozen PDF from the published binary parts."""
from pathlib import Path
from hashlib import sha256
import os
import tempfile

root = Path(__file__).resolve().parent
output = root / "Kakudmi_Research_Updated.pdf"
expected = "6c44332167b246afdece558718d77e5afe4edaea1bd80ce08aac38c2947564d4"
parts = [root / "pdf_parts" / f"Kakudmi_Research_Updated.pdf.part{i:02}" for i in range(1,5)]
digest = sha256()
with tempfile.NamedTemporaryFile(dir=root, delete=False) as tmp:
    temporary = Path(tmp.name)
    try:
        for part in parts:
            data = part.read_bytes()
            digest.update(data)
            tmp.write(data)
        tmp.flush()
        if digest.hexdigest() != expected:
            raise ValueError("PDF checksum mismatch; obtain all four original parts.")
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise
os.replace(temporary, output)
print(f"Verified original PDF: {output} ({output.stat().st_size:,} bytes)")
