from pathlib import Path
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
s=(p/'jet.py').read_text(encoding='utf-8')
changes={
 "def run(n,k2):":"def run(n,k2=1):",
 "(i,j,z,z),c/F(factorial(z))":"(i,j,z,(z,0)),c/F(factorial(z))",
 "(i+h,j+l,z+w,a),-v*q":"(i+h,j+l,z+w,(a[0],a[1]+1)),-v*q",
 "{str(a):str(v) for (z,a),v in sorted(row.items()) if z==0 and v}":"{str(a):str(v) for (z,a),v in sorted(row.items()) if z==0 and v}",
 "'k_squared':k2":"'k_squared':'K, a formal indeterminate'",
 "'A_derivative_convention':'a_j=A^(j)(0); full Z jets retained with margin12'":"'A_derivative_convention':'key (j,h) means A^(j)(0)*K^h; full Z jets retained with margin12'",
 "out=[run(n,k2) for n in (3,6,9,12) for k2 in (1,2)]":"out=[run(n) for n in (3,6,9,12)]",
 "p/'jet.json'":"p/'jet2.json'"
}
for a,b in changes.items():
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
(p/'jet2.py').write_bytes(s.encode())
