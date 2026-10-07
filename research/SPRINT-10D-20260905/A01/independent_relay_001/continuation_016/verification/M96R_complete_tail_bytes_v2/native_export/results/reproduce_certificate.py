"""Fresh extraction and byte-exact reproduction of supplied M02 artifacts."""
from pathlib import Path
import ast, base64, hashlib, json, re, subprocess, sys

ROOT = Path(__file__).resolve().parent
PROMPT = ROOT / 'prompt.md'
EXPECTED_SOURCE = '6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94'
EXPECTED_CERT = 'c5de86f8fd92cb81f6098a220d0b34c9ee13ebd0ea9713f9cb53aa033e55da8f'
PYTHON = 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def extract_fence(text, heading, language):
    start = text.index('# Complete accompanying file: ' + heading)
    marker = '```' + language + '\n'
    begin = text.index(marker, start) + len(marker)
    end = text.index('\n```', begin)
    return text[begin:end] + '\n'

def main():
    text = PROMPT.read_text(encoding='utf-8-sig')
    # Extract executable/evidence appendices only, never split proof items.
    b64 = extract_fence(text, 'BYTE_EXACT_SOURCE_APPENDIX.md', 'base64')
    compact = re.sub(r'[ \t\r\n\f\v]', '', b64)
    raw = base64.b64decode(compact, validate=True)
    assert base64.b64encode(raw).decode('ascii') == compact
    assert len(raw) == 8666 and sha(raw) == EXPECTED_SOURCE
    norm = extract_fence(text, 'certify_blocks.py', 'python')
    assert ast.dump(ast.parse(norm)) == ast.dump(ast.parse(raw))
    repro = ROOT / 'reproduction_02'
    assert not repro.exists(), 'Preserve all existing attempts'
    source = repro / 'results/relay001/continuation_016_tail_attack/certify_blocks.py'
    source.parent.mkdir(parents=True)
    logs = repro / 'logs/relay001/continuation_016_tail_attack'
    logs.mkdir(parents=True)
    assert source.resolve().parents[3] == repro.resolve()
    with source.open('xb') as handle:
        handle.write(raw)
    assert source.read_bytes() == raw
    cert_text = extract_fence(text, 'block_02_certificate.json', 'text')[:-1]
    # Preserve the supplied logical certificate verbatim. Physical newline
    # representation is identified by the supplied immutable SHA, not hidden.
    cert_variants = {'LF': cert_text.encode('utf-8'),
                     'CRLF': cert_text.replace('\n', '\r\n').encode('utf-8')}
    matching = [key for key, value in cert_variants.items() if sha(value) == EXPECTED_CERT]
    assert len(matching) == 1, 'Raw certificate transport must match declared SHA'
    cert_bytes = cert_variants[matching[0]]
    with (repro / 'supplied_block_02_certificate.json').open('xb') as handle:
        handle.write(cert_bytes)
    proc = subprocess.run([PYTHON, '-B', str(source), '02'], cwd=repro,
                          capture_output=True, check=False)
    (repro / 'stdout.log').write_bytes(proc.stdout)
    (repro / 'stderr.log').write_bytes(proc.stderr)
    assert proc.returncode == 0, f'certificate failed: {proc.returncode}'
    produced = logs / 'block_02_certificate.json'
    produced_bytes = produced.read_bytes()
    old = json.loads(cert_bytes)
    new = json.loads(produced_bytes)
    diffs = []
    def compare(a, b, path='$'):
        if type(a) is not type(b):
            diffs.append({'path': path, 'old': a, 'new': b}); return
        if isinstance(a, dict):
            if set(a) != set(b):
                diffs.append({'path': path, 'keys_old': sorted(a), 'keys_new': sorted(b)})
            for key in sorted(set(a) & set(b)):
                compare(a[key], b[key], path + '.' + key)
        elif isinstance(a, list):
            if len(a) != len(b):
                diffs.append({'path': path, 'length_old': len(a), 'length_new': len(b)})
            for index, (av, bv) in enumerate(zip(a, b)):
                compare(av, bv, path + f'[{index}]')
        elif a != b:
            diffs.append({'path': path, 'old': a, 'new': b})
    compare(old, new)
    result = {'prompt_sha256': sha(PROMPT.read_bytes()),
              'source_bytes': len(raw), 'source_sha256': sha(raw),
              'source_CRLF_count': raw.count(b'\r\n'),
              'source_bare_LF_count': raw.count(b'\n') - raw.count(b'\r\n'),
              'normalized_source_AST_equal': True,
              'supplied_certificate_newline_representation': matching[0],
              'supplied_certificate_bytes': len(cert_bytes),
              'supplied_certificate_sha256': sha(cert_bytes),
              'produced_certificate_bytes': len(produced_bytes),
              'produced_certificate_sha256': sha(produced_bytes),
              'full_raw_byte_equality': cert_bytes == produced_bytes,
              'all_certificate_fields_equal': not diffs, 'differences': diffs,
              'interpreter': PYTHON, 'reported_python': new['python'],
              'command_argument': '02', 'exit_code': proc.returncode,
              'computed_inverse_bound_numerator': new['computed_inverse_bound_numerator'],
              'arithmetic_scale': new['arithmetic_scale']}
    (ROOT / 'certificate_comparison.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    main()
