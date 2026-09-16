"""Verify immutable mathematical inputs before importing helper code."""
from pathlib import Path
import hashlib

def verify_inputs(base: Path) -> dict:
    manifest = base / 'INPUT_FILES.sha256'
    if not manifest.is_file():
        raise FileNotFoundError('Missing frozen input manifest')
    verified = {}
    for line in manifest.read_text(encoding='utf-8').splitlines():
        expected, name = line.split('  ', 1)
        path = (base / name).resolve()
        if base.resolve() not in path.parents:
            raise ValueError('Unsafe input path')
        data = path.read_bytes()
        actual = hashlib.sha256(data).hexdigest()
        if actual != expected:
            raise ValueError(f'Input hash mismatch: {name}')
        verified[name] = {'sha256': actual, 'bytes': len(data)}
    return verified
