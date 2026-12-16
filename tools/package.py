"""Build deterministic per-skill ZIPs, a complete collection and a checksum manifest."""
import hashlib
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from catalog import CATALOG, ROOT, files_for


def build(out):
    version = (ROOT / "VERSION").read_text(encoding="ascii").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("Expected major.minor.patch in VERSION")
    sources = {key: files_for(key) for key in CATALOG}
    groups = {key: [key] for key in CATALOG} if len(sources) > 1 else {}
    groups["BeyondPrompt"] = list(CATALOG)
    out = Path(out)
    out.mkdir(exist_ok=True, parents=True)
    sums = []
    for label, keys in groups.items():
        archive = out / f"{label}-v{version}.zip"
        entries = {f"{key}/{rel}": src for key in keys for rel, src in sources[key].items()}
        with ZipFile(archive, "w") as z:
            for name, src in entries.items():
                info = ZipInfo(name, (2026, 1, 1, 0, 0, 0))
                info.external_attr = 0o100644 << 16
                info.create_system = 3
                z.writestr(info, src.read_bytes(), compress_type=ZIP_DEFLATED)
        with ZipFile(archive) as z:
            if z.testzip() is not None or z.namelist() != list(entries):
                raise ValueError(f"Invalid release archive: {archive.name}")
        sums.append(hashlib.sha256(archive.read_bytes()).hexdigest() + "  " + archive.name)
    manifest = "\n".join(sums) + "\n"
    (out / "SHA256SUMS").write_bytes(manifest.encode("ascii"))
    return manifest


if __name__ == "__main__":
    print(build(ROOT / "dist"), end="")
