"""Restore the exact 19 December companion ZIP from the three byte segments."""
from pathlib import Path
import hashlib
p = Path(__file__).resolve().parent
parts = [p / f"Earth_Across_Kalpas.zip.part{i:02d}" for i in range(1, 4)]
data = b"".join(part.read_bytes() for part in parts)
assert hashlib.sha256(data).hexdigest() == "611dfc27e0499a735815f29f857ffd48187125844207a52008b44f0f2b90628b", "Archive checksum mismatch"
(p / "Earth_Across_Kalpas.zip").write_bytes(data)
print("Restored and verified Earth_Across_Kalpas.zip")
