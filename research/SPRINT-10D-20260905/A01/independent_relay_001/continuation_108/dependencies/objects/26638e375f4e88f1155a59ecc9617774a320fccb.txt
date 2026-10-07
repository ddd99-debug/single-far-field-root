# Bounded actual-centered-geometry tail test

AUTHOR_RESEARCH. No new state tube, source interval, or full normalized
tail estimate beyond C095 has been obtained. This closes the bounded test.

## Actual state origin and genuine deformation

Take the exact compatible fixed-first-field augmented germ described in
SOURCE_MULTIPLIER_TEST.md section 3, using the complete C095 construction
and all its hypotheses. Its actual fields, walls and controls have O(t^2)
remainders after the prescribed first field; this gives the derivative
at zero without selecting a differentiable lambda root. The first-order
controls vanish. No arbitrary point outside that old set is assumed.

Let z(t) be the actual axial barycenter of A_t. Define
 A_t^c=A_t-z(t)e3, B_t^c=B_t-z(t)e3,
 U_t^c(x)=exp(-iz(t))U_t(x+z(t)e3).
The incidence is exactly
 (1-t)[q_(z(t))(lambda)+c1(t)Q1,z(t)+c2(t)Q2,z(t)]+t p,
with the real coefficients inherited from the augmented solution divided
by (1-t). Near zero c_j(t)=O(t^2). Every t state is a genuine centered,
strictly nested ball-like pair with the SAME full outgoing field and all
angular modes. It is still an auxiliary small-t state.

At the seed,
 ell(h)=|B_a|^(-1) integral_boundaryBa x3 h dS=h_1
in the Legendre P_l convention. Put s=h_1. Then
 hA^c=h-s P1, hB^c=hB-s P1, z'(0)=s.
The complete source derivative is
 p-q0+s R_lambda, R_lambda=(partial_3-i)q0.
The spatial recurrence shows R_lambda has degrees <=4, with its exact
coefficients fixed by differentiation of the original source.
It is NOT an independently chosen control.

All h_n with n>=2 survive centering. Formula (3.1) in
SOURCE_MULTIPLIER_TEST.md supplies nonzero h_n on an infinite residue
class. Choosing any one nonzero n>=5, its radial graph coefficient is
t h_n+O(t^2), hence nonzero for sufficiently small positive t.
This is actual changed centered geometry, not a sphere or a translated
sphere. It is not a state beyond the old local section.

## Source-specific normal factors after centering

In physical radial graph coordinates at the seed, with a0,b0 and the
complete spherical outgoing DtN Ta,Tb as before,
 ca_dot^c=exp(-i chi)D_a p-a0+s exp(-i chi)D_a R_lambda
                         -(Ta+2/a)[a0(h-sP1)],
 cb_dot^c=exp(-i chi)D_b p-b0+s exp(-i chi)D_b R_lambda
                         -(Tb+2/b)[b0(hB-sP1)].                 (C1)
The difference from the corresponding uncentered derivatives is a finite
angular function of degree <=4, since R_lambda is finite regular and
a0,b0 have degrees 0,3. In particular the high-degree inner normal
asymptotic (3.3) is unchanged for n>=5 in these coordinates.
This is a specific actual response to the true plane forcing, retaining
the source-center cost s and the inner normal source. It cannot be
absorbed into only D_n(Q).

The common-meridian recentering Phi_t^c=Phi_t-z(t) leaves M_1,M_Q,Q and
K unchanged at each t and multiplies BOTH normals by exp(-iz(t)).
Therefore the UNDIVIDED reflected operator is the same before and after
centering, under the transported coordinates. The genuine shape change
from t=0 is retained. The translation countertest in PROOF.md section 5
itself is outside a fixed zero-barycenter gauge and is not used to refute
a centered physical estimate.

## The bounded test and its first failed arrow

We tested whether the two new inputs
 (i) the explicit actual-source L2 phase Gram lower bound, and
 (ii) exact accounting of the plane-forced normal derivatives (C1)
give a new same-width high-tail bound on this centered physical family.

For full clarity the relevant operator is
 Q^(-N) Im(c_b# E(c_a h))
 =Q^(1/2)/(2i)[
 C_Q(c_b# M_1^(-1/2)) K M_(M_Q^(1/2)c_a)
 -C_Q(c_b M_1^(-1/2)) K# M_(M_Q^(1/2)c_a#)]h.                    (C2)
The old projection further multiplies this by its actual b_R reciprocal;
a repaired phase chart replaces that multiplier and the deleted flux row.
It also changes all finite/tail block coordinates. None can be omitted.

Outcome inside the old neighborhood: C095 already bounds all these
operators in the critical angular spaces, with full high-row inverse,
two low controls and a scale iteration. Its known local perturbation
bound can be restricted to the shifted tail and gives a local tail
bound after choosing a sufficiently late tail. This is old coverage.

Outcome beyond that neighborhood: no new estimate follows from (i)-(ii).
The FIRST FAILED ARROW is precisely
    actual L2 phase-rank / real geometry / source bounds
    -> a uniform bound, or source-specific solvability estimate, for
       the complete reflected product (C2) on A_sigma^(1/4),
       with output width sigma+log(1/Q), after centering and chart changes.
No such implication is proved here.

The actual terms not bounded by (i) are the transported COMPLEX
multipliers C_Q(c_b# M_1^(-1/2)), M_(M_Q^(1/2)c_a) and their reflected
partners, together with K and the conformal tangential/gauge changes.
Equation (C1) identifies the genuine plane-driven infinite normal
variation, rather than a worst-case arbitrary forcing. Inserting that
variation into (C2) also requires K_dot, M_dot, Q_dot and the complete
tangential pullbacks. The new physical Gram bound gives no norm estimate
for them and no noncancellation estimate for the DIFFERENCE of products.

This is missing evidence, not evidence that (C2) becomes nonelliptic.
There is no actual centered off-chart sequence in this lane on which
high-row ellipticity has been proved to fail. Conversely there is no
protected new complex tube or nonlinear Psi here. Finite compatibility
still requires the complete source-tail feedback and centered row, even
if a tail inverse is eventually established. The seed u=.08 countertest
shows scalar chart positivity is not full range.

The concrete test is exhausted: adding a generic Schur identity, tail IFT,
new seed calibration or another source search would not supply this
missing physical estimate. Stop this lane at this researched boundary.

