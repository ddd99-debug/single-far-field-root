# Round 9 initial independent derivation

Author max2; stage 20261011T061631Z. UNVERIFIED internal proof development.
No fact_submit turn is authorized this round. The only consumed mathematical
predecessor is fact 9186596065d1c965, read back with its complete proof.

## Formal block audit

Use exactly the PDE and notation of that fact, with exact walls
f_1=a_1 t^4 and f_2=a_2 t^4+epsilon cos(r theta)t^5. Let n in 3N,
m=mu(n) be integral, and mu'(x)>=r/3+delta for x>=n, delta>0.

At degree l=n+3j the canonical particular polynomial and the C_l correction
are already determined by lower degrees; call their sum W_l. Leave
V_l=W_l+A_l H_l. The degree l+1 coefficient is independent of A_l.
The dependence of degree l+2 on A_l is exactly
-(k^2+L)A_l (X^2+Y^2)H_l/[4(l+1)]. The compatibility at degree l+3
uses degrees at most l+1 in the PDE and at most l in wall substitution,
so it depends on no later undetermined amplitude. Its variation under
A_l is

  K_l T_l A_l, K_l=cos(l alpha) kappa zeta l/[8(l+1)(l+2)],
  T_l=L-8(l+1)(l+2)D/(kappa zeta).

This is obtained directly by inverting -2 kappa X (L A_l) H_l and
including both quartic wall values -l a_i A_l cos(l arg(v_i)).
The fifth wall coefficient acts on A_l only at degree l+4.
Consequently the triangular block ordering has no circular dependence.

For a term from degree n+s-3p-a, p wall displacements of which a are fifth
coefficients, the shift count is at most
floor((s-3p-a)/3)+a. Since 0<=a<=p, this is at most floor(s/3).
At compatibility degree s=3j+3 and p>=1 it is at most j:
j+1-p-ceil(a/3)+a<=j. The PDE terms there have degree at most l+1,
whose shift count is at most j. The particular W_l itself has count <=j-1.
These statements cover all powers of the exact wall graphs, not only
their linearized traces.

Thus the complete forcing for A_l has frequencies m+q r, |q|<=j.
For j>=1, mu(l)>=m+rj+3delta j, and every such frequency satisfies
|ell|<=m+rj. Hence

  kappa^2(mu(l)^2-ell^2)>=3 kappa^2 delta j mu(l)>0.

Every actual periodic kernel lies outside this set. Its forcing is zero
before its amplitude is chosen zero. This supplies a unique normalized
formal solution within the printed cone, if the initial leading amplitude
is e^(im theta). It does not classify solutions outside the cone.

## Convergence work now in progress

The spectral inverse bound is not a complete analytic majorant. In
z=X+iY,w=X-iY coefficients, the canonical transverse inverse is
z^a w^b -> z^(a+1)w^(b+1)/[4(a+1)(b+1)], of norm at most 1/[4(d-1)]
from degree d-2 to d. Tangential differentiation on the cone has norm
O((n+s)^2). Exact wall substitution has binomial(l,p) coefficients and
degree costs 3p+a. These effects must be controlled together with the
three-degree residual inversion; treating its spectral lower bound alone
as convergence would be invalid. Exploring a complete majorant and its
precise failure to yield a geometric bound.

MAIN_05 was read as an unverified proposed proof and checked independently;
MAIN_03 and round7 RESTRICTION_TEST were read as advice. No later result in
this note is a verified fact, an actual germ, or a physical source relation.
