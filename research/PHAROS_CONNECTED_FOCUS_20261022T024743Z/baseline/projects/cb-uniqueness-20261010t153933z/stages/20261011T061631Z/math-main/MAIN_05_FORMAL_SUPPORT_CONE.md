# Main derivation05 — a formal support cone for the analytic diagnostic

2026-10-11T07:37UTC. UNVERIFIED MAIN DERIVATION. This uses the explicitly written circular recurrence, not a native accepted predecessor. It constructs only formal local coefficients in a specified analytic-wall diagnostic. It constructs no global obstacle, physical mode, matching pair or additional source. No convergence is claimed. The general CB target is unchanged.

## Proposed exact formal statement

Use the notation and circular PDE of max2 round7. Take EXACT local wall functions
  f_1(theta,t)=a_1 t^4,
  f_2(theta,t)=a_2 t^4+epsilon cos(r theta)t^5,
with r a positive integer, real epsilon, D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0. Let
  mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0.
Fix n in3N such that m=mu(n) is a positive integer and
  inf_(x>=n) mu'(x)>r/3.                                      (C1)
Since mu'(x) tends to sqrt(b), sufficiently large n satisfy the derivative condition if sqrt(b)>r/3; arithmetic admissibility is a separate condition.

The proposed claim is that the COMPLETE formal wall/PDE system has a formal solution with V_n=e^(im theta)H_n, no smaller nonzero term, and
  supp Fourier(V_(n+s)) subset {m+qr: q integer, |q|<=floor(s/3)}.
All later homogeneous resonant amplitudes outside this cone are chosen zero. The corresponding negative-leading-frequency claim follows by complex conjugation, because every equation has real coefficients.

The displayed cone refers to every scalar coefficient of the homogeneous polynomial V_(n+s). It is not a fixed angular space and supplies no short-arc bound uniform in s.

## Triangular construction and the wall-support count

The nonresonant polynomial equation at normal degree l is solved from lower transverse coefficients by the exact recurrence (9)–(11) in round7/PROOF. Its transverse inversions and fixed ray evaluations do not change theta frequency. Every periodic derivative also preserves frequency support.

A term in the Taylor substitution of a degree-l coefficient using p normal displacements raises normal degree by3p+a, where a of these p factors come from the fifth coefficient and the rest from the quartic coefficient. It shifts frequency by at most a r. Here0<=a<=p. If the final degree increment is s, the induction bound for the lower coefficient gives a shift count at most
  floor((s-3p-a)/3)+a
   =floor((s-a)/3)-p+a <=floor(s/3).
Thus every nonlinear wall-substitution term, not only the first fifth-jet term, respects the claimed cone at nonresonant degrees. All substitutions at a fixed degree are finite.

At a resonant degree l=n+3j, the new H_l amplitude A_l is determined only by the compatibility at degree l+3. Varying A_l with lower coefficients fixed gives exactly the homogeneous periodic operator
  T_l=L-c_l D,
as established by the direct variation calculation in RESTRICTION_TEST section3. That calculation must be reproduced in any future formal proof rather than cited as an accepted fact. The quartic constants give this operator; fifth and higher terms enter its forcing from lower coefficients.

For that compatibility degree s=3j+3, every wall-substitution term with p>=1 has shift count at most
  j+1-p-ceil(a/3)+a <= j.
For a=0 this follows from p>=1. For a>=1 use p>=a and ceil(a/3)>=1. The PDE forcing uses coefficients of degree at most l+1, whose bound is likewise j. The A_l-dependent part is precisely T_l A_l; every other term is already determined when this block is solved. Consequently its complete forcing lies in {m+qr:|q|<=j}. This is the decisive support count that a worker should check against the full block construction.

## No resonant frequency lies inside this forcing cone

For j>=1, (C1) gives
  mu(n+3j)-m > rj.
Therefore both possible periodic zero modes +mu(l) and -mu(l), when integral, lie outside [m-rj,m+rj]. The multiplier of T_l is
  kappa²[mu(l)²-ell²].
It is strictly nonzero on every retained frequency. Set all outside-cone Fourier coefficients of A_l to zero, including every outside-cone homogeneous kernel mode. This solves the complete forcing equation without dropping a nonzero kernel forcing: there is no forcing at those outside frequencies by the proved support count.

There is also a quantitative lower bound if mu'(x)>=r/3+delta on x>=n for some delta>0. Then
  mu(l)-(m+rj)>=3delta j,
  mu(l)+|ell|>=mu(l),
so for |ell-m|<=rj,
  |kappa²(mu(l)²-ell²)|
    >=3kappa² delta j mu(l).
The first inequality uses |ell|<=m+rj and positivity of m. Since mu(l) is comparable to n+j on this fixed parameter range, this has the expected j(n+j) scale. No denominator-zero coefficient has been divided.

The initial compatibility at degree n+3 is paid by m²=1/4+b(n+1)(n+2); it leaves A_(n+3) to the next block. Inductively complete each nonresonant block and then solve the next amplitude by the cone inverse. This supplies the proposed formal coefficients, subject to the worker checking the triangular block ordering and homogeneous-operator identification carefully.

## What this would and would not pay

If independently infinitely many admissible n satisfy(C1), the formal existence hypothesis in round7's compact-space limitation could be paid in this analytic diagnostic. That is a formal statement only. It does not give actual smooth/analytic germs, an open-fluid relation, one fixed synthesized M, or the original plane-wave source. Even finitely many realized n would not give the infinite-family conclusion. The illustrative round7 n=3,b=3/80,r=1 does NOT satisfy the asymptotic condition sqrt(b)>r/3; this cone argument is not claimed to settle that example.

The next unpaid issue is convergence. The displayed inverse bound is only one factor in a majorant: wall composition, tangential derivatives, polynomial inversions and growth of all forcing coefficients must be controlled together. A formal solution cannot be reported as a physical germ. A radius depending on n would also not produce a uniform restriction space. This note is a concrete possible continuation task after current native verification, not a claimed accepted result or a standalone spectral-lemma project.
