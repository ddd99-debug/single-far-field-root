from pathlib import Path
A=Path(__file__).resolve().parents[1]
s=(A/'runtime/native_recovery_probe_002.py').read_text(encoding='utf8').replace("controller_recovery_probe'","controller_recovery_probe_003'")
p=A/'runtime/native_recovery_probe_003.py';assert not p.exists();p.write_text(s,encoding='utf8')

