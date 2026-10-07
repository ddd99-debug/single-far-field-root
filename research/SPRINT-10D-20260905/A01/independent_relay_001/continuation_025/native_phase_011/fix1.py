from pathlib import Path
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
s=(p/'n.py').read_bytes().decode().replace("G'''(0)","G^(3)(0)")
(p/'n1.py').write_bytes(s.encode())
(p/'fail1.json').write_bytes(b'{"script":"n.py","exit_code":1,"error":"SyntaxError: third-derivative notation closed a triple-single-quoted proof string. No S/P/request written.","repair":"n1.py changes derivative notation only; failed n.py preserved."}')
exec(compile(s,str(p/'n1.py'),'exec'),{'__file__':str(p/'n1.py'),'__name__':'__main__'})
