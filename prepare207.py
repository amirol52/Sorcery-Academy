"""Assemble the v2.0.7 Apktool project alongside the legacy source."""
from pathlib import Path
from shutil import copytree
from zipfile import ZipFile
import hashlib
root=Path(__file__).resolve().parent
dest=root/'build207'
if dest.exists():
    raise SystemExit('Move the existing build207 directory before assembling a fresh copy.')
with ZipFile(root/'academy-207-changes.zip') as archive:
    archive.extractall(dest)
copytree(root/'assets/web',dest/'app/assets/web',dirs_exist_ok=True)
print('Apktool project ready in',dest/'app')
