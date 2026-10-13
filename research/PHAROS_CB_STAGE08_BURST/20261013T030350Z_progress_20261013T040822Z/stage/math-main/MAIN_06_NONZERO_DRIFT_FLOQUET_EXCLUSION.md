# A complete nonzero-drift periodic-energy exclusion

Main derivation 2026-10-13T04:03UTC. UNVERIFIED. Fact search before this
proof returned f240adcc527d81d1, whose carried planar source criterion
uses zero drift I=0. The criterion here concerns I!=0. No novelty claim.
The ODE argument below is independent and elementary; its general curved
physical entrance is the still-unverified B1 continuation01 formula.

## 1. Exact scalar setup and nonperiodic gauge

Let P,F,C,H be real smooth L-periodic functions, with P nowhere zero,
and zeta>0. For n in {3,6,9,...} put

  nu_n=n+3/2,  g_n=(n+1)(n+2)/(3zeta).

Suppose a nonzero L-periodic complex A solves the FULL equation

 P A''+[P'+2nu_n F]A'+[C+nu_n F'+g_n H]A=0.             (M6.1)

Define

 I=int_0^L F/P,
 Q=C/P-F^2/(4P^2)-P''/(2P)+P'^2/(4P^2),
 W=H/P-3zeta F^2/P^2,
 phi(s)=int_0^s F/P,
 y=sqrt(|P|)exp(nu_n phi)A.

Direct differentiation, using nu_n^2=3zeta g_n+1/4, gives

       y''+V_n y=0,  V_n=Q+g_n W,                      (M6.2)
       (y,y')(L)=exp(nu_n I)(y,y')(0).                 (M6.3)

The gauge is NOT periodic when I!=0. Condition (M6.3), rather than a
periodic condition on y, is essential. It follows for y' as well because
P'/P and F/P are periodic. The real fundamental matrix for (M6.2) has
determinant one by the Wronskian identity; consequently its discriminant
must equal 2cosh(nu_n I). No independent monodromy condition is assumed.

## 2. A uniform energy bound for all admissible degrees

Set g_*=g_3=20/(3zeta). Assume the following explicit degree-independent
strict positivity condition:

       D(s)=W(s)-Q_-(s)/g_*>0 for all s,
       Q_-=max(-Q,0).                                  (M6.4)

This implies W>0 and V_n>0 for every n>=3. Define the finite geometric
variation constant

       V_*=int_0^L (|W'|+|Q'|/g_*)/D.                 (M6.5)

For complex y let E_n=|y'|^2+V_n|y|^2. It is strictly positive for a
nonzero solution: zero at a point would force both Cauchy data to vanish.
Differentiating and using (M6.2) cancels the mixed terms exactly:

       E_n'=V_n'|y|^2,  |(log E_n)'|<=|V_n'|/V_n.

The complete Floquet condition and periodic V_n give
E_n(L)=exp(2nu_n I)E_n(0). Therefore

  2nu_n |I| <= int_0^L |Q'+g_n W'|/(Q+g_n W)
               <= V_*.                                (M6.6)

For the last inequality divide by g_n. The numerator is bounded by
|W'|+|Q'|/g_*, and W+Q/g_n>=W-Q_-/g_*=D. No high-n limit, derivative
loss, sign of Q, or hidden endpoint term is involved.

Thus any admissible leading degree satisfies the explicit bound

       n <= V_*/(2|I|)-3/2, if I!=0.                  (M6.7)

In particular the strict, entirely coefficient-level condition

                         9|I|>V_*                    (M6.8)

excludes EVERY nonzero periodic solution of (M6.1) for EVERY n in3N.
This is an all-degree result, not a finite table. Equality in the
threshold is deliberately not treated as exclusion.

## 3. Conditional original-wall use and exact unpaid entrance

B1 continuation01 gives proposed explicit P,F,C,H in the two original
walls' complete second/third/fourth jets, curvature components and
wall-frame twist at a general curved third-angle exposed closed curve.
If that whole necessary equation withstands its independent audit,
then (M6.4),(M6.8), checked on those ORIGINAL coefficients, forbid the
least nonzero physical transverse amplitude. The actual one-sided
finite-boundary-order entrance supplies such a least n; no actual field
or zero wall is constructed. This would exclude that explicit geometric
subclass under the unchanged unit plane and full original domains.

For the already accepted planar equation f240adcc527d81d1, the same ODE
argument applies directly to its printed necessary equation after the
exact coefficient identification. Its previously accepted sufficient
criterion was I=0 with a different sign of the effective potential.
The present nonzero-drift positive-potential criterion is not obtained
by silently replacing its periodic gauge assumption.

Neither D>0 nor9|I|>V_* follows for arbitrary CB geometry, and P may
vanish in the general problem. Such points cannot be divided out. If
(M6.7) merely leaves finitely many possible degrees, each entire
remaining periodic kernel still needs analysis; finiteness is not
source exclusion or phase rank one. No native submission is requested
for this small separate lemma: integrate it only into a complete useful
general-geometric source object after full entrance scrutiny.
