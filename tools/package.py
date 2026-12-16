"""Build the portable skill archive and a checksum. Run tests before packaging."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import re
import sys

root = Path(__file__).resolve().parents[1]
version=(root/"VERSION").read_text().strip()
if not re.fullmatch(r"\d+\.\d+\.\d+",version):
    sys.exit("Expected a numeric major.minor.patch in VERSION")
skill=root/"skills"/"spec-helper"
files=["LICENSE","SKILL.md","agents/openai.yaml","references/playbook.md","references/tracking.md",
       "scripts/inspect_project.py","scripts/track.py"]
out=root/"dist"
out.mkdir(exist_ok=True)
archive=out/f"spec-helper-v{version}.zip"
with ZipFile(archive,"w") as z:
    for name in files:
        src=skill/name
        if src.is_symlink() or not src.is_file():
            sys.exit(f"Missing regular file: {name}")
        info=ZipInfo("spec-helper/"+name, (2026,1,1,0,0,0))
        info.external_attr=0o100644 << 16
        info.create_system=3
        z.writestr(info,src.read_bytes(),compress_type=ZIP_DEFLATED)
with ZipFile(archive) as z:
    if z.testzip() is not None or len(z.namelist())!=len(files):
        sys.exit("Invalid release archive")
checksum=sha256(archive.read_bytes()).hexdigest()+"  "+archive.name+"\n"
(out/"SHA256SUMS").write_text(checksum,encoding="ascii")
print(checksum,end="")
