from fractions import Fraction as F
from pathlib import Path
import platform, sys
import numpy
x=F(9,14)
r=F(7,25)*x
T=F(5,3)*x*x/(1-r)
L2=1/(1+x*x)
delta=F(1,1000)
margin=L2-(T+delta)**2
assert 0<r<1
assert T==F(3375,4018)
assert L2==F(196,277)
assert margin==F(391812880563,1117994437000000)
assert margin>0
print('EXACT_RATIONAL_CHECK_PASS')
print('x endpoint =',x)
print('tail ratio bound =',r)
print('infinite tail bound T =',T)
print('squared leading lower bound =',L2)
print('delta =',delta)
print('L^2-(T+delta)^2 =',margin,'> 0')
print('Conclusion, with analytic inequalities in PROOF.md: |q_a(mu)| > 1/(1000 a) for all 0<ka<=9/14, -1<=mu<=1.')
print('This is exact scalar arithmetic supporting the proof, not an independent mathematical verifier or Lean certification.')
print('Python:',sys.version)
print('NumPy:',numpy.__version__)
