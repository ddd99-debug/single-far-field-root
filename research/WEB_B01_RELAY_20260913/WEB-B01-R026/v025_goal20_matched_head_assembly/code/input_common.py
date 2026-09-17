"""Frozen direct inputs only; no solver or control process is executed."""
from pathlib import Path
import hashlib, json
BASE = Path(__file__).resolve().parents[1]

def verify_inputs():
    data = json.loads((BASE/'INPUT_FILES.json').read_text())
    for rel, expected in data.items():
        p = BASE/rel
        actual = hashlib.sha256(p.read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f'Input hash mismatch: {rel}')
    return data

def read(name):
    return json.loads((BASE/'inputs'/name).read_text())
