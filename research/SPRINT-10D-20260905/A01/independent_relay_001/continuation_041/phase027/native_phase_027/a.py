from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import json,cmath
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def put(n,s):(p/n).write_bytes(s.encode('utf-8'))
def Wtest(R,a=complex(2,1),b=complex(-1,3),h=1.25):
 s=R;t=2*R;A=a/s;Ab=a.conjugate()/s;B=b/t;Bb=b.conjugate()/t
 C=1+A*Ab-B*Bb;D=C*C-4*A*Ab
 X0=-2*Ab/(C+cmath.sqrt(D));X1=(Ab/A)/X0
 out=[]
 for j,X in enumerate([X0,X1]):
  As=-A/s;Abs=-Ab/s;Bt=-B/t;Bbt=-Bb/t
  Cs=-2*A*Ab/s;Ct=2*B*Bb/t
  Xs=-(As*X*X+Cs*X+Abs)/(2*A*X+C)
  Xt=-(Ct*X)/(2*A*X+C)
  lx=[Xs/X,Xt/X]
  if j==0:
   Y=-(1+A*X)/B
   ly=[(As*X+A*Xs)/(1+A*X),(A*Xt)/(1+A*X)-Bt/B]
  else:
   Z=Ab/X;Y=-Bb/(1+Z)
   ly=[-(Abs/X-Ab*Xs/X**2)/(1+Z),Bbt/Bb+(Ab*Xt/X**2)/(1+Z)]
  f1=[1+s/(2*h),-t/(2*h)];f2=[s/(2*h),1-t/(2*h)]
  o1=[lx[v]-1j*f1[v] for v in range(2)];o2=[ly[v]-1j*f2[v] for v in range(2)]
  w=o1[0]*o2[1]-o1[1]*o2[0]
  out.append({'sheet':j,'W_over_R':[w.real/R,w.imag/R],'expected_real_limit':1/(2*h)})
 return {'R':R,'sheets':out}
W0=[[Q(-1 if i==j else 0)+Q(2,3) for j in range(3)] for i in range(3)]
def det(M):
 if len(M)==1:return M[0][0]
 return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)))
mins=[]
for n in [1,2,3]:
 for I in combinations(range(3),n):mins.append({'indices':I,'determinant':str(det([[W0[i][j] for j in I] for i in I]))})
put('test2.json',json.dumps({'scope':'floating two-source sheet stress test; not a certificate or proof; exact three-source limiting-matrix minors only','two_source':[Wtest(r) for r in [20,100,1000,10000]],'three_source_W0_principal_minors':mins},indent=2))
put('ATTACK.md',r'''# Executed repairs and first unsupported extensions

AUTHOR-ONLY downstream research. This file is not in req1 or req2. Statements in P and P2 have their separate actual verification status. No new original success is claimed here.

## 1. Initial time-reversal proposal and bounded comparison

The full phase010 P and phase020 END were read, not just verdicts. The latter already contains the actual conjugation construction and the local restricted two-dimensional shell argument. In a real harmonic basis, if s=sum a_lm h_l^(1)Y_lm, then the total conjugate has split
 q#=bar q+2 sum bar a_lm j_l Y_lm,
 s#=-sum bar a_lm h_l^(1)Y_lm.
The full factorial bounds on a_lm from a fixed enclosing trace make the correction an entire smooth-density Herglotz wave. Applying this operation again gives q##=q and s##=s: the two regular corrections cancel EXACTLY. Thus repeatedly conjugating the common physical total does not by itself generate an unlimited common-incidence orbit. For a single plane its atom moves from d to -d, with a smooth correction, and is moved back on the next conjugation. No equality for the opposite plane alone follows. Re-emitting the scattered far field is a different operation and its new responses on two obstacles are not given equal by the original datum. The primary focusing paper treats each obstacle's operator, not this missing equality.

This is a deduplication and an executed algebra check, not a new theorem. We did not import an uninspected scattering-operator normality theorem or replay the old non-L2 counterexample as new evidence.

## 2. Finite one-center attempt and actual infinite-tail repair

P proves an exact fixed-plane obstruction for every finite outgoing degree, using a nonzero polynomial modulus equation. The actual ball series in the SAME P escapes it. Its finite partial sums converge with all derivatives on a fixed whole wall, but no partial sum has a two-dimensional zero patch. Therefore absence of such a patch is not closed under this convergence. Uniform residual convergence, even with derivatives, cannot make the algebraic obstruction survive the limit. The all-mode ball comparison is physically realized, not an arbitrary load or auxiliary incidence.

The single ball is not an original counterpair. No second whole zero wall has been obtained for that field. The argument supplies no classification of the old canonical outgoing tails and does not turn their earlier sufficient source domains into maximal ones.

## 3. Splitting the center: exact two-source repair

A2/P2 actually carries this repair through both geometries. The quadratic phase equation and both root sheets are retained. The source-axis/incident-axis collinear case requires the differential determinant W; the independent-large-radius test proves it is a nonzero algebraic function and does NOT identify a physical continuation branch by a path to that ray. The strict real triangle inequality is only used at the final actual meridian arc. test2.json tests the signed complex formulas numerically on both sheets; the all-radius/algebraic argument is the proof, not these numbers.

No artificial symmetry or connected-boundary restriction is imposed on an obstacle in that statement. It excludes two monopoles, not two arbitrary multipole clusters.

## 4. Three actual monopoles: full remaining equations

Test the genuine next source ansatz
 U=exp(iz)+sum_(j=1)^3 a_j exp(ir_j)/r_j,
 r_j=|x-c_j|, z=d dot x, A_j=a_j/r_j,
 X_j=exp(i(r_j-z)), n_j=(x-c_j)/r_j.
At an actual whole zero wall, without deleting critical zeros,
 F=1+sum A_j X_j=0,
 G=1+sum A_j#/X_j=0,                              (T1)
 L=sum A_j X_j[(i-1/r_j)n_j-i d],
 M=sum A_j#/X_j[(-i-1/r_j)n_j+i d],
 L cross M=0.                                    (T2)
These follow by differentiating F and its real conjugate G along both tangent vectors of the wall. They are exact normalized trace and gradient conditions for the displayed physical Helmholtz field. They also include L=M=0. No division by a physical normal derivative has occurred.

Unlike the two-source case, T1 alone leaves a free complex phase variable. For example, after X3 is fixed, eliminating X2 gives a quadratic whose coefficients depend on X3. Treating the solutions as finitely many algebraic functions of the real radial coordinates is therefore an unsupported step. The distance-phase relations X_j=exp(i(r_j-z)) still have to hold; arbitrary torus solutions of T1 are NOT physical examples.

A more substantial attempted repair retains T2. Put Y_j=A_j X_j, Z_j=A_j#/X_j, q_j=|a_j|^2/r_j^2, and let V have columns v_j=(i-1/r_j)n_j-i d. At real points M=bar V Z and L=VY. Where V is invertible, a physical zero wall would have M=lambda L, with lambda nonzero: if L=0 then Y=0, contradicting sum Y=-1. Hence
 Z=lambda W Y, W=(bar V)^(-1)V,
 lambda=-1/(1^T W Y),
 sum Y_j=-1,
 Y_j(WY)_j+q_j(1^T W Y)=0, j=1,2,3.              (T3)
All these coefficients are algebraic in the actual positions and radial covers. This is a candidate finite elimination problem, not a solved global geometry theorem.

An exact useful test of T3 uses actual centers (1,0,0),(-1/2,sqrt(3)/2,0),(-1/2,-sqrt(3)/2,0), d=e3, and x=R e3. Multiplying V by R and taking R to infinity gives columns (-i c_j, -1) in transverse/axial coordinates, so
 W -> W0=-I+(2/3)11^T.
Every principal minor of W0 is nonzero: the size-one and size-two minors are -1/3 and its full determinant is1. These exact rational minors are recorded in test2.json. For q=0 the homogenized equations y_j(W0 y)_j=0, sum y_j+w=0 have no projective solution: for the support I of y, the principal submatrix (W0)_II would annihilate y_I, which is impossible; then y=0 and w=0. Compactness of complex projective space shows the same absence for sufficiently small q and W close to W0. This tests the actual far-ray coefficients and keeps the signed complex matrices.

First unsupported line of the attempted THREE-source theorem: a complete elimination over all actual rank/denominator/critical strata, together with a proof that any surviving two-dimensional physical zero component has the algebraic phase restrictions needed for the exponential argument, has not been obtained. The far-ray coefficient test does not by itself classify those components. No resultant completeness, algebraic-wall theorem, global source nonexistence or physical pair is claimed. The V=0-rank strata cannot be discarded.

## 5. Research boundary and original implication

The finite one-center ansatz was refuted and the two-monopole repair has a complete new candidate. The actual infinite-tail ball repair succeeds at one wall and defeats extension of the finite algebraic argument. The three-source coupled phase/rank system is derived and tested, but not solved. There is no justified passage from these source-specific exclusions to arbitrary physical outgoing fields.

This phase therefore does not close the original distinct-pair alternative. The previous physical local continua and the original endpoint-approaching-sequence obligation remain unchanged. A useful future action would need either an exact full-source two-wall construction or a pair exclusion that retains such full sources; merely increasing a multipole cutoff or using T3 as if its eliminated components were classified is not that action.
''')
put('LIT.md',r'''# Primary-source retrieval and exact use

Native theorem search was used for the scattering-operator proposal, finite outgoing poles, and the possible algebraic phase extension. Exact outputs are in search.json and search2.json. They returned unrelated theorems. None is a proof premise.

Hazard and Ramdani, Selective Acoustic Focusing Using Time-Harmonic Reversal Mirrors, SIAM J. Applied Mathematics64(3),1057--1076(2004), DOI10.1137/S0036139903428732, paper_id=HR2004, no arXiv id supplied. The actual author-hosted PDF was downloaded to HR.pdf and extracted to HR.txt with exit0; dl.json records URL and hashes. Section2 definitions and Propositions2.1--2.3 with their proofs were read. The incoming waves there are L2 Herglotz superpositions, the far field uses exp(ikr)/r, and the reversal includes angular reflection and complex conjugation (some bars disappear in text extraction). The formula S=I+(ik/2pi)F and normality in Proposition2.2 delegate to earlier references. No proof from those unread references is imported. The theorem about focusing small separated obstacles uses additional hypotheses and concerns an individual far-field operator, not equality of two newly emitted responses. It does not supply same-wall source recurrence for the present problem.

NIST DLMF sections10.49 and10.53, URLs https://dlmf.nist.gov/10.49 and https://dlmf.nist.gov/10.53, saved as exact HTML D49.html/D53.html. Equations10.49.1,10.49.6 and10.53.1 were read in full, including their normalization and derivation notes. They concern integer-degree spherical Bessel/Hankel functions at complex nonzero z, with regular removable values for j_l. P reproduces the complete specialized formulas and proves them by the radial equation/recurrence. Its all-degree estimates are derived directly rather than imported from DLMF's cited asymptotic error theorems. These are normalization grounding, not a black-box obstacle theorem.

No primary-source theorem concerning algebraic exponential independence was imported: Lemmas1 and6 prove the specific elementary facts used. No whole-history comparison or outside-workspace source inspection occurred.
''')
print(json.dumps({'written':['test2.json','ATTACK.md','LIT.md'],'checks_scope':'diagnostic_only'}))
