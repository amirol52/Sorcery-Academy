"""Package Sorcery Academy with the Android SDK command-line tools."""
from pathlib import Path
import argparse
import os
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--sdk', default=os.getenv('ANDROID_HOME') or os.getenv('ANDROID_SDK_ROOT'))
parser.add_argument('--build-tools', default='34.0.0')
parser.add_argument('--ecj', type=Path, help='Path to Eclipse compiler jar. Defaults to javac.')
parser.add_argument('--keystore', type=Path, help='Optional signing key stored outside this repository.')
args = parser.parse_args()
if not args.sdk:
    parser.error('Set ANDROID_HOME or provide --sdk.')
sdk = Path(args.sdk).resolve()
tools = sdk / 'build-tools' / args.build_tools
android = sdk / 'platforms' / 'android-36' / 'android.jar'
if not android.is_file() or not tools.is_dir():
    parser.error('Missing SDK platform android-36 or build-tools ' + args.build_tools)

def run(name, *params):
    exe = name
    if name not in ('java', 'javac'):
        ext = ''
        if os.name == 'nt':
            ext = '.bat' if name in ('d8', 'apksigner') else '.exe'
        exe = tools / (name + ext)
    print('Running', name, flush=True)
    subprocess.run([str(exe), *map(str, params)], check=True)

out = ROOT / 'build'
out.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=out) as folder:
    work = Path(folder)
    classes = work / 'classes'
    classes.mkdir()
    java_files = sorted(Path('src').rglob('*.java'))
    opts = ['-g:lines,source', '-proc:none', '-d', classes, *java_files]
    if args.ecj:
        run('java', '-jar', args.ecj, '-1.8', '-classpath', android, *opts)
    else:
        run('javac', '-source', '8', '-target', '8', '-bootclasspath', android, *opts)
    run('d8', '--min-api', 26, '--lib', android, '--output', work, *sorted(classes.rglob('*.class')))
    resources = work / 'resources.zip'
    raw = work / 'raw.apk'
    run('aapt2', 'compile', '--dir', 'res', '-o', resources)
    run('aapt2', 'link', '-I', android, '--manifest', 'AndroidManifest.xml', '-o', raw, resources)
    with zipfile.ZipFile(raw, 'a', compression=zipfile.ZIP_STORED) as apk:
        apk.write(work / 'classes.dex', 'classes.dex')
        for f in sorted(Path('assets').rglob('*')):
            if f.is_file() and not any(part.startswith('.') for part in f.parts):
                apk.write(f, f.as_posix())
    result = out / 'Sorcery-Academy-1.9.8-unsigned.apk'
    run('zipalign', '-f', '4', raw, result)
    if args.keystore:
        signed = out / 'Sorcery-Academy-1.9.8.apk'
        run('apksigner', 'sign', '--ks', args.keystore, '--v4-signing-enabled', 'false',
            '--out', signed, result)
        run('apksigner', 'verify', '--verbose', signed)
        result = signed
    run('zipalign', '-c', '4', result)
    print('Built', result)
