"""Bind the exact fresh packet002 request and actual native return, without resubmission."""
from pathlib import Path
source=(Path(__file__).resolve().parent/'bind_verifier_001.py').read_text(encoding='utf-8')
assert "results/c138/review_001" in source
source=source.replace('results/c138/review_001','results/c138/review_002')
exec(compile(source,__file__,'exec'))
