"""Strict binary recovery of the complete M97 V3 sources; never executes them."""
from pathlib import Path,PurePosixPath
import argparse,base64,hashlib,json
EXPECTED={'results/relay001/continuation_016_actual_source/certify_blocks.py': {'bytes': 8670, 'sha256': '417fee98d818877f0c29f28317ec2c8a7371141d87c72cf4ff8c592fd870a5b1', 'kind': 'executable_source'}, 'results/relay001/continuation_016_actual_source/matched_source.py': {'bytes': 6721, 'sha256': '21e0ffa74e38bb83b52cd2bb703f5f778f1352553dd978e5574a7af69783c52e', 'kind': 'executable_source'}, 'results/relay001/continuation_016_actual_source/quadratic_base.py': {'bytes': 9179, 'sha256': '356bdb22c5fe642296754a433d07d9f3fd53338b4316cf41446a7fecad4eb853', 'kind': 'executable_source'}, 'results/relay001/continuation_016_actual_source/algebra_checks.py': {'bytes': 2384, 'sha256': '1bf4432a8264617248d49d5648e0f428e24ea513df7ff676d5cdf55aafbdb354', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/certify_blocks.py': {'bytes': 8673, 'sha256': '1e610f184a32b7c0f21cd182fd8f328497c191baa6f9c24cc68e56e9b208ee35', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/matched_source.py': {'bytes': 6724, 'sha256': '331e9ac8b35348929201ddbf823c6679b8d93bd995e4697b9b9d989c03adcf64', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/quadratic_base.py': {'bytes': 9182, 'sha256': '3fca0829018ee351e4a3636bea9e76d3194be02d445f0a49f55a66135082342a', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/algebra_checks.py': {'bytes': 2387, 'sha256': 'b0129564e53a026c9da234cdd8a708203b23ddfc63f06c602ed4dd264a143510', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/radial_head_check.py': {'bytes': 1282, 'sha256': 'cb0c9b775cc838263da8c16e697ba326edf0b84e7ce73c93499919988aae4285', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/transform_checks.py': {'bytes': 4015, 'sha256': '6811c482f5281afcb57fa08a521fc703dc3719d2a7c8bbdc0a848479d68d7fd8', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/reduction_checks.py': {'bytes': 2573, 'sha256': 'cc9d1d5467622f2357d79e4bfa67d30853f077c56d356b833f194fc89d6000cb', 'kind': 'executable_source'}, 'root_multiplier/continuation_016/root_multiplier_crosscheck/exact_check.py': {'bytes': 5604, 'sha256': '18d43a9d392761c537060022dd81bb4aeea0263c01d715f0d363c9f713e91aa7', 'kind': 'executable_source'}, 'root_multiplier/continuation_016/root_multiplier_crosscheck/decay_check.py': {'bytes': 2644, 'sha256': '63bae6462c8c0ff5e7cbe9586d28f65393a13f8e14fff2f844a824555d397ed3', 'kind': 'executable_source'}, 'root_multiplier/continuation_016/ROOT_MULTIPLIER_CONTINUITY_CANDIDATE.md': {'bytes': 4967, 'sha256': 'a3a480d5ffa9fd82f09a7bc24f6b5f5bdb109d19165a0a6586dd848ddbebb94c', 'kind': 'documentary_input'}, 'root_multiplier/continuation_016/inputs/ORIGINAL_PROBLEM.md': {'bytes': 3562, 'sha256': 'a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3', 'kind': 'documentary_input'}, 'root_multiplier/continuation_016/native_actual_source/research/PROOF.md': {'bytes': 24593, 'sha256': 'c213a94074a8c093dc21e8229d01bb2daa114e74a19a9b88906651c4f26c3a50', 'kind': 'documentary_input'}}
def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out:raise ValueError('Duplicate JSON key: '+k)
        out[k]=v
    return out
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--bundle',type=Path,required=True);p.add_argument('--new-root',type=Path,required=True)
a=p.parse_args();v=json.loads(a.bundle.read_bytes().decode('utf-8-sig'),object_pairs_hook=unique)
assert v['format']=='M97_COMPLETE_BINARY_REPRODUCTION_V3'
assert len(v['files'])==len(EXPECTED) and {x['path'] for x in v['files']}==set(EXPECTED)
raws={}
for x in v['files']:
    path=PurePosixPath(x['path']);assert not path.is_absolute() and '..' not in path.parts and ':' not in str(path)
    assert {k:x[k] for k in ('bytes','sha256','kind')}==EXPECTED[x['path']]
    raw=base64.b64decode(x['base64'],validate=True)
    assert base64.b64encode(raw).decode('ascii')==x['base64']
    assert len(raw)==x['bytes'] and hashlib.sha256(raw).hexdigest()==x['sha256']
    raws[x['path']]=raw
root=a.new_root.resolve();assert not root.exists(),'Never reuse or overwrite any original/reproduction root'
root.mkdir(parents=True)
for name,raw in raws.items():
    dest=(root/name).resolve();assert dest.is_relative_to(root)
    dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('xb') as f:f.write(raw)
    assert dest.read_bytes()==raw
for lane in ('continuation_016_actual_source','continuation_016_signed_transform'):
    (root/'logs/relay001'/lane).mkdir(parents=True,exist_ok=True)
print(json.dumps({'status':'COMPLETE_BINARY_RECOVERY_ONLY','decoded':[{'path':name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()} for name,raw in raws.items()],'source_executed':False,'root':str(root)},indent=2))

