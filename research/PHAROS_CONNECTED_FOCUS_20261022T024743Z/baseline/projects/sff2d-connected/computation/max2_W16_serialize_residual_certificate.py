"""Serialize the exact written W16 residual certificate and endpoint inequalities.

This is a bounded exact-arithmetic evidence calculation. Every proof input
is printed as a rational identity/table; no floating arithmetic is used.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json

root=Path(__file__).parent
raw=json.loads((root/'max2_W16_endpoint_certificate_v2.json').read_text())
P=raw['plus']; M=raw['minus']
def rat(x):return str(x.numerator) if x.denominator==1 else str(x.numerator)+'/'+str(x.denominator)
lines=[]
lines.append('### Exact polynomial data for the endpoint-residual certificate')
lines.append('')
lines.append('All coefficient arrays below are in increasing degree; all integers are exact.')
lines.append('RUNIT=10^30. The polynomials q_j and a_j are in monomials z^n.')
lines.append('Q_j=q_j/(beta_j (1+z^2)^7), A_j=a_j/(alpha_j (1+z^2)^10).')
lines.append('(beta_+,alpha_+)=(2000,1000); (beta_-,alpha_-)=(15625,3125).')
lines.append('')
for j,d,beta,alpha in [('+',P,2000,1000),('-',M,15625,3125)]:
    q=[F(x)*beta for x in d['Q_num']]
    a=[F(x)*alpha for x in d['A_num']]
    assert all(x.denominator==1 for x in q+a)
    lines.append('q_'+j+' = ['+', '.join(str(int(x)) for x in q)+']')
    lines.append('')
    lines.append('a_'+j+' = ['+', '.join(str(int(x)) for x in a)+']')
    lines.append('')
lines.append('The exact polynomial is R_j=RUNIT^(-1) sum_(n=0)^160 r_(j,n) T_n(z).')
lines.append('')
lines.append('| n | r_(+,n) | r_(-,n) |')
lines.append('|---:|---:|---:|')
for n,(a,b) in enumerate(zip(P['R'],M['R'])):lines.append(f'| {n} | {a} | {b} |')
lines.append('')
lines.append('The exact residual numerator is')
lines.append('S_j=A_j*(1+z^2)^10-(1+z^2)^10 R_j\'-')
lines.append('    (1+z^2)^2[ (1+z^2)q_j\'-14z q_j ]R_j/beta_j.')
lines.append('It has S_j=U_j^(-1) sum_(n=0)^179 s_(j,n) T_n(z), where')
lines.append('U_+='+str(P['residual_den'])+' and U_-='+str(M['residual_den'])+'.')
lines.append('')
lines.append('| n | s_(+,n) | s_(-,n) |')
lines.append('|---:|---:|---:|')
for n,(a,b) in enumerate(zip(P['residual'],M['residual'])):lines.append(f'| {n} | {a} | {b} |')
lines.append('')
lines.append('The following intermediate sums group sixteen successive indices, with the last group shortened.')
lines.append('')
lines.append('| indices | sum abs(s_+) | sum abs(s_-) |')
lines.append('|---|---:|---:|')
for lo in range(0,180,16):
    hi=min(lo+16,180)
    lines.append(f'| {lo}--{hi-1} | {sum(abs(x) for x in P["residual"][lo:hi])} | {sum(abs(x) for x in M["residual"][lo:hi])} |')
lines.append('')
for j,d in [('+',P),('-',M)]:
    assert d['residual_abs_sum']*10**18<d['residual_den']
    lines.append('sum abs(s_'+j+')='+str(d['residual_abs_sum'])+' < U_'+j+'/10^18.')
lines.append('')
lines.append('| indices | sum r_+ | sum (-1)^n r_+ | sum r_- | sum (-1)^n r_- |')
lines.append('|---|---:|---:|---:|---:|')
for lo in range(0,161,16):
    hi=min(lo+16,161)
    vals=[]
    for d in [P,M]:
        vals += [sum(d['R'][lo:hi]),sum((-1)**n*d['R'][n] for n in range(lo,hi))]
    lines.append(f'| {lo}--{hi-1} | '+' | '.join(str(x) for x in vals)+' |')
lines.append('')
for j,d in [('+',P),('-',M)]:
    lines.append('R_'+j+'(1)='+str(d['R_at_plus_num'])+'/10^30; R_'+j+'(-1)='+str(d['R_at_minus_num'])+'/10^30.')
lines.append('')
lines.append('### Rational exponential and endpoint arithmetic')
lines.append('')
lines.append('In the next table f_(x,n)=floor(10^16 x^n/n!) for x=1001/500 or x=2.')
lines.append('Each row means f_(x,n) <= 10^16 x^n/n! < f_(x,n)+1, except that')
lines.append('equality on the left is permitted. These are integer cross-multiplication inequalities.')
lines.append('')
lines.append('| n | f_(1001/500,n) | f_(2,n) |')
lines.append('|---:|---:|---:|')
fs=[[],[]]
for n in range(21):
    for j,x in enumerate([F(1001,500),F(2)]):
        term=10**16*x**n/factorial(n)
        fs[j].append(term.numerator//term.denominator)
    lines.append(f'| {n} | {fs[0][-1]} | {fs[1][-1]} |')
lines.append('')
intervals=[]
for x,f in zip([F(1001,500),F(2)],fs):
    sm=sum(f)
    lo=sm//10**6
    hi=lo+1
    assert lo*10**6<=sm and sm+1021<hi*10**6
    intervals.append((F(lo,10**10),F(hi,10**10)))
    lines.append('For x='+rat(x)+': sum f='+str(sm)+', and')
    lines.append(str(lo)+'*10^6 <= '+str(sm)+' < '+str(sm+1021)+' < '+str(hi)+'*10^6.')
    lines.append('Hence '+str(lo)+'/10^10 < exp(x) < '+str(hi)+'/10^10.')
    lines.append('')
Xlo,Xhi=intervals[0]; Ylo,Yhi=intervals[1]
Ap=-P['R_at_plus_num']; Bp=P['R_at_minus_num']
Am=-M['R_at_plus_num']; Bm=M['R_at_minus_num']
Elo=(-F(Ap)/Xlo-F(Bp)*Xhi+F(Am)/Yhi+F(Bm)*Ylo)/10**30
Ehi=(-F(Ap)/Xhi-F(Bp)*Xlo+F(Am)/Ylo+F(Bm)*Yhi)/10**30
assert Elo>F(-57300605,10**14)
assert Ehi<F(-57300595,10**14)
lines.append('Write A_+='+str(Ap)+', B_+='+str(Bp)+', A_-='+str(Am)+', B_-='+str(Bm)+'.')
lines.append('The endpoint difference E is (-A_+/X-B_+X+A_-/Y+B_-Y)/10^30.')
lines.append('The rational lower and upper bounds are')
lines.append('E_lo=(-A_+/X_lo-B_+X_hi+A_-/Y_hi+B_-Y_lo)/10^30 = '+rat(Elo)+',')
lines.append('E_hi=(-A_+/X_hi-B_+X_lo+A_-/Y_lo+B_-Y_hi)/10^30 = '+rat(Ehi)+'.')
lines.append('Their exact positive margins are')
lines.append('E_lo+57300605/10^14 = '+rat(Elo+F(57300605,10**14))+',')
lines.append('-57300595/10^14-E_hi = '+rat(F(-57300595,10**14)-Ehi)+'.')
lines.append('')
out=root/'max2_W16_written_residual_tables.md'
out.write_text('\n'.join(lines)+'\n')
print('WRITTEN',out)
print('lines',len(lines),'characters',len(out.read_text()))
print('residual bounds',rat(F(P['residual_abs_sum'],P['residual_den'])),
      rat(F(M['residual_abs_sum'],M['residual_den'])))
print('endpoint_bounds',rat(Elo),rat(Ehi))
print('exp intervals',[(rat(a),rat(b)) for a,b in intervals])
