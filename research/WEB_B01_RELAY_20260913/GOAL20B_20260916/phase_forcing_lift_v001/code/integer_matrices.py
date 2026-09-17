"""Directed dyadic matrix arithmetic. NumPy object products use Python integers only.
No floating value is used by these verification operations.
"""
from __future__ import annotations
from pathlib import Path
from fractions import Fraction
import hashlib, json, math
import numpy as np
P=192
UNIT=1<<P

def sha(p: Path)->str: return hashlib.sha256(p.read_bytes()).hexdigest()
def rational(o):
    if isinstance(o,dict):
        if 'numerator' in o:return Fraction(int(o['numerator']),int(o['denominator']))
        if 'hi_integer' in o:return Fraction(int(o['hi_integer']),1<<int(o['binary_scale']))
    return Fraction(o)
def pack(q):
    from decimal import Decimal,localcontext
    if not isinstance(q,Fraction): q=Fraction(q)
    with localcontext() as c:
        c.prec=52; d=str(Decimal(q.numerator)/Decimal(q.denominator))
    return {'numerator':str(q.numerator),'denominator':str(q.denominator),'decimal_display':d}
def sqrt_up(q: Fraction,bits=256)->Fraction:
    if q<0:raise ValueError('negative radicand')
    a=(q.numerator<<(2*bits))//q.denominator
    t=math.isqrt(a)
    if t*t*q.denominator < q.numerator<<(2*bits):t+=1
    return Fraction(t,1<<bits)
def read_decimal(path:Path):
    lines=path.read_text().splitlines(); shape=tuple(map(int,lines[0].split()))
    if len(shape)!=2:raise ValueError(f'malformed shape {path}')
    rows=[[Fraction(x) for x in line.split()] for line in lines[1:] if line.strip()]
    if len(rows)!=shape[0] or any(len(r)!=shape[1] for r in rows):raise ValueError(f'malformed entries {path}')
    return rows

def from_fractions(rows):
    a=np.empty((len(rows),len(rows[0])),dtype=object)
    for i,row in enumerate(rows):
        for j,q in enumerate(row):
            # A common radius of one unit contains exact rational input.
            a[i,j]=(q.numerator*UNIT)//q.denominator
    return a,1

def read_exact_dyadic(path:Path):
    with path.open() as f:
        tag,r,c,b=f.readline().split();r,c,b=int(r),int(c),int(b)
        if tag!='DYADIC_MATRIX_V1' or b>P:raise ValueError('invalid dyadic matrix')
        rows=[[int(x)<<(P-b) for x in line.split()] for line in f if line.strip()]
    if len(rows)!=r or any(len(row)!=c for row in rows):raise ValueError('dyadic dimensions')
    return np.array(rows,dtype=object),0

def max_row_sum(a):return max((sum(abs(int(x)) for x in row) for row in a),default=0)
def max_col_sum(a):return max_row_sum(a.T)
def mul(a,b):
    x,rx=a;y,ry=b
    if x.shape[1]!=y.shape[0]:raise ValueError('product dimensions')
    raw=x@y
    k=x.shape[1]
    bound=rx*max_col_sum(y)+ry*max_row_sum(x)+k*rx*ry
    radius=(bound+UNIT-1)//UNIT+1
    m=np.empty(raw.shape,dtype=object)
    for idx in np.ndindex(raw.shape):m[idx]=int(raw[idx])>>P
    return m,radius

def sub(a,b):
    if a[0].shape!=b[0].shape:raise ValueError('difference dimensions')
    return a[0]-b[0],a[1]+b[1]

def eye(n):return np.array([[UNIT if i==j else 0 for j in range(n)]for i in range(n)],dtype=object),0

def inf_bound(a):
    x,r=a;return Fraction(max_row_sum(x)+x.shape[1]*r,UNIT)

def save_interval(path:Path,a):
    x,r=a
    with path.open('w') as f:
        f.write(f'DYADIC_INTERVAL_MATRIX_V1 {x.shape[0]} {x.shape[1]} {P} {r}\n')
        for row in x:f.write(' '.join(str(int(v)) for v in row)+'\n')

def load_interval(path:Path):
    with path.open() as f:
        tag,n,m,b,r=f.readline().split();n,m,b,r=int(n),int(m),int(b),int(r)
        if tag!='DYADIC_INTERVAL_MATRIX_V1' or b!=P:raise ValueError('bad interval encoding')
        rows=[[int(x)for x in line.split()]for line in f if line.strip()]
    if len(rows)!=n or any(len(row)!=m for row in rows):raise ValueError('bad interval shape')
    return np.array(rows,dtype=object),r

def refuse(path):
    if path.exists() and any(path.iterdir()):raise FileExistsError(path)
    path.mkdir(parents=True,exist_ok=True)
