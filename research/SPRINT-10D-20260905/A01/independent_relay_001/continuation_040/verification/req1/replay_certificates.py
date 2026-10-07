from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TEXT = (ROOT / 'prompt.md').read_text(encoding='utf-8')
BLOCKS = re.findall(r'```python\r?\n(.*?)\r?\n```', TEXT, re.S)
EXPECTED = [json.loads(x) for x in re.findall(r'```json\r?\n(.*?)\r?\n```', TEXT, re.S)]

def main():
    which = sys.argv[1]
    if which == 'radial':
        directory = ROOT / 'replay_radial'
        directory.mkdir(exist_ok=True)
        source = directory / 'cert.py'
        suffix = '''
ja,ya=jy(a,6);jb,yb=jy(b,6)
vals={}
for l in [1,2,4,5,6]:
    z=jb[l]*ya[l]-yb[l]*ja[l]
    assert not z.lo<=0<=z.hi
    vals[str(l)]=z.out()
assert UP.multiply(b.hi,b.hi)<D(49)
out={'phi_l_b':vals,'b_squared_upper':str(UP.multiply(b.hi,b.hi))}
Path(__file__).with_name('radial.json').write_text(json.dumps(out,indent=2)+'\\n',encoding='utf-8')
print(json.dumps(out),flush=True)
'''
        source.write_text(BLOCKS[2] + '\n' + suffix, encoding='utf-8')
        with (directory / 'stdout.log').open('w', encoding='utf-8') as out, (directory / 'stderr.log').open('w', encoding='utf-8') as err:
            run = subprocess.run([sys.executable, str(source)], cwd=directory, stdout=out, stderr=err, check=False)
        report = {'certificate': which, 'exit_code': run.returncode, 'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest()}
        if run.returncode == 0:
            actual=json.loads((directory/'radial.json').read_text(encoding='utf-8'))
            expected=next(x for x in EXPECTED if 'phi_l_b' in x)
            report['mathematical_fields_equal_supplied_json']=all(actual[k]==expected[k] for k in actual)
        (directory/'replay_report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
        print(json.dumps(report),flush=True)
        return
    index, output_name, selector = {
        'base': (0, 'CERT.json', lambda x: 'endpoint_certificates' in x),
        'odd': (3, 'ODD2.json', lambda x: 'C00_enclosure' in x),
    }[which]
    directory = ROOT / ('replay_' + which)
    directory.mkdir(exist_ok=True)
    source = directory / 'cert.py'
    source.write_text(BLOCKS[index] + '\n', encoding='utf-8')
    with (directory / 'stdout.log').open('w', encoding='utf-8') as out, (directory / 'stderr.log').open('w', encoding='utf-8') as err:
        run = subprocess.run([sys.executable, str(source)], cwd=directory, stdout=out, stderr=err, check=False)
    report = {'certificate': which, 'exit_code': run.returncode,
              'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
              'interpreter': sys.executable}
    if run.returncode == 0:
        actual = json.loads((directory / output_name).read_text(encoding='utf-8'))
        expected = next(x for x in EXPECTED if selector(x))
        report['output_equals_supplied_json'] = actual == expected
        report['different_top_level_fields'] = [k for k in set(actual) | set(expected) if actual.get(k) != expected.get(k)]
        report['output_sha256'] = hashlib.sha256((directory / output_name).read_bytes()).hexdigest()
    (directory / 'replay_report.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report), flush=True)

if __name__ == '__main__':
    main()
