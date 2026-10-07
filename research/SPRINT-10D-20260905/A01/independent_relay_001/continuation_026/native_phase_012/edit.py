from pathlib import Path
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
q=p/'RESEARCH_MAP.md';s=q.read_text()
s=s.replace('tau=|t|(|lambda|+|lambda|^-1)','tau=abs(t)(abs(lambda)+abs(lambda)^-1)')
s=s.replace('N Lemma3','N2 Lemma3').replace('Phase012 N/S/P:','Phase012 N2/S2/P2:')
s=s.replace('disconnected quadratic continuation branches','distinct quadratic continuation branches without an established connection')
q.write_bytes(s.encode())
q=p/'RESULT.md';s=q.read_text().replace("the quadratic wall's far branch is not connected to the known zero-trace branch by the proved domain","the quadratic wall's far branch has not been connected to the known zero-trace branch within the proved domain")
q.write_bytes(s.encode())
print('clarified continuation scope and repaired table rendering')
