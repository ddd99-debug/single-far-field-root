from pathlib import Path
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
for src,dst in [('S.md','S0.md'),('N.md','N0.md'),('P.md','P0.md'),('req1.json','req0.json')]:
 (p/dst).write_bytes((p/src).read_bytes())
s=(p/'n1.py').read_bytes().decode().replace('Run n.py to materialize','Run n2.py to materialize')
(p/'n2.py').write_bytes(s.encode())
exec(compile(s,str(p/'n2.py'),'exec'),{'__file__':str(p/'n2.py'),'__name__':'__main__'})
