"""Exact finite check of the traced logarithmic residue.

The framed question is whether the explicit vector-contracted residue
has the printed P1-P2 and (Q1-P1')-(Q2-P2') coefficients.
Only polynomial identities are checked; no physical geometry is searched.
"""
import sympy as s
n,m,x,y,a,e,tau,k2,ap,ep=s.symbols('n m x y a e tau k2 ap ep',real=True)
kap,S,B,C,r=s.symbols('kap S B C r',real=True)
cn=(n+1)*r
cm=(m+1)*r
Ecoef=-k2/4-s.Rational(13,16)*(kap**2+S**2)-C**2/2+S*C+3*B**2
P=(B**2+C**2+cn*cm)/2+kap*(cn+cm)/2-s.Rational(3,4)*(S**2+B**2)-Ecoef
P1=s.expand(P.subs({kap:x,S:-y,B:-tau,C:-2*a,r:-e}))
P2=s.expand(P.subs({kap:y,S:-x,B:tau,C:2*e,r:a}))
expected=s.Rational(3,4)*(x*x-y*y)+(4-(n+1)*(m+1)/2)*(a*a-e*e)-(n+m+6)*(a*y+e*x)/2
print('P1-P2 =',s.factor(P1-P2))
assert s.simplify(P1-P2-expected)==0
rp=s.symbols('rp',real=True)
QminusPprime=(m-n)*(B*r*(4*C-S)+kap*rp)/2
Q1=QminusPprime.subs({kap:x,S:-y,B:-tau,C:-2*a,r:-e,rp:-ep})
Q2=QminusPprime.subs({kap:y,S:-x,B:tau,C:2*e,r:a,rp:ap})
expectedQ=(m-n)*(tau*(e*y-a*x-16*a*e)-x*ep-y*ap)/2
print('Q difference =',s.factor(Q1-Q2))
assert s.simplify(Q1-Q2-expectedQ)==0
print('BOTH TRACE IDENTITIES PASS')
