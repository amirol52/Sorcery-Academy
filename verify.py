"""Compare an APK with the published v1.9.8 application payload."""
import hashlib
import json
import sys
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent
expected = json.loads((root / 'payload-sha256.json').read_text('utf-8'))
target = Path(sys.argv[1]) if len(sys.argv) > 1 else root / 'build/Sorcery-Academy-1.9.8-unsigned.apk'
with zipfile.ZipFile(target) as z:
    names = [p for p in z.namelist() if not p.startswith('META-INF/') and not p.endswith('/')]
    if len(names) != len(set(names)):
        sys.exit('Duplicate paths in APK')
    actual = {p: hashlib.sha256(z.read(p)).hexdigest() for p in names}
diff = sorted(p for p in expected.keys() | actual.keys() if expected.get(p) != actual.get(p))
if diff:
    print('Entries that differ from the reference APK:', len(diff))
    print(*diff[:25], sep='\n')
    sys.exit(1)
print('All', len(actual), 'payload entries match the reference APK. Signing identity is checked separately.')
