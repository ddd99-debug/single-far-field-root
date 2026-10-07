"""Capture independent replay logs and bind the fresh evidence, without external reads."""
from pathlib import Path
import sys,subprocess,hashlib,json,difflib
out=Path(__file__).resolve().parent
cp=subprocess.run([sys.executable,'-B',str(out/'independent_rows_and_compare.py')],cwd=out,capture_output=True)
(out/'logs/independent_comparisons.stdout.txt').write_bytes(cp.stdout)
(out/'logs/independent_comparisons.stderr.txt').write_bytes(cp.stderr)
assert cp.returncode==0,cp.stderr.decode(errors='replace')
v1=(out/'audit/kernel_helper/check_algebra_v1.py').read_text().splitlines(keepends=True)
v2=(out/'audit/kernel_helper/check_algebra.py').read_text().splitlines(keepends=True)
diff=''.join(difflib.unified_diff(v1,v2,fromfile='submitted_check_algebra_v1.py',tofile='submitted_check_algebra_v2.py'))
(out/'HELPER_COUNT_CHANGE.diff').write_text(diff)
manifest=[]
for path in sorted(out.rglob('*')):
    if path.is_file() and path.name!='CHECKSUMS.sha256':
        manifest.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.relative_to(out).as_posix())
(out/'CHECKSUMS.sha256').write_text('\n'.join(manifest)+'\n')
print(json.dumps({'independent_comparison_exit':cp.returncode,'helper_diff':diff,'hashed_files':len(manifest)},indent=2))
