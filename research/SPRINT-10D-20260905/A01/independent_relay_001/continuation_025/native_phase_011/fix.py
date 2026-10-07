from pathlib import Path
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
s=(p/'b.py').read_bytes().decode('utf-8').replace("B=-G'''(0)","B=-G^(3)(0)")
(p/'b1.py').write_bytes(s.encode('utf-8'))
(p/'fail0.json').write_bytes(b'{"script":"b.py","exit_code":1,"error":"SyntaxError: G third derivative notation closed Python triple-single-quoted string. No intended output written.","repair":"b1.py changes derivative notation only; b.py preserved."}')
exec(compile(s,str(p/'b1.py'),'exec'),{'__file__':str(p/'b1.py'),'__name__':'__main__'})
