"""Repair only the nested string delimiter in preserved preparer039."""
from pathlib import Path
P=Path(__file__).resolve().parent
s=(P/'prepare_freeze_039.py').read_text(encoding='utf8')
s=s.replace("insert=r'''",'insert=r"""').replace("\n'''\nanchor=",'\n"""\nanchor=')
compile(s,'prepare_freeze_039-delimiter-repair','exec')
exec(compile(s,'prepare_freeze_039-delimiter-repair','exec'),globals())
