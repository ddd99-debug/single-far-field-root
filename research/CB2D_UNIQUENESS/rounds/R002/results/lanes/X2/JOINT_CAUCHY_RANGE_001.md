# X2: exact joint Cauchy range and hidden-interaction form

RH_MODE=RETHLAS_ONLY. R002 X2 author. Exact reformulation and structural diagnostic; no X2 exclusion.

## 1. Geometric and source assumptions

Fix the original k,d and coefficient-one incident p. Use a nonnested pair of original smooth Jordan obstacles with the complete R001 exposed geometry: one filled Lipschitz Jordan envelope Omega, common exterior E, finitely many transverse exposed switches, and complete Lipschitz Jordan components of Q_j=Omega minus cl(D_j). Hidden intersections need not be finite.

Write A_j for the relatively open envelope arcs belonging to the other wall Gamma_(3-j), so the A_j are the envelope openings of Q_j. Let U_* be the actual exterior Dirichlet solution for Omega and p, and q_* its actual material-to-fluid conormal. Let

E_j = direct sum over components V of Q_j of
      {phi in H1_0(V;C): (Delta+k^2)phi=0 weakly}.

No eigenfunction is discarded. For phi in E_j, define T_j phi to be its outward conormal on every open arc of A_j, in H^(-1/2)_loc on the arc. Using local open-arc spaces avoids unjustified extension-by-zero assertions at a corner.

## 2. Exact equivalence and injectivity

For each j, the following are equivalent:

(a) The original actual U_j has far field F_* for the fixed p.
(b) There exists phi_j in E_j with T_j phi_j=q_* on all open arcs of A_j.

Necessity is the complete-cell restriction.

For sufficiency, extend phi_j by zero outside Q_j, obtaining a_j in H1(R2). Let W_* be the H1-local zero extension of U_* into Omega, and set U=W_*+a_j on G_j. The Dirichlet traces on the artificial A_j interfaces are zero on both sides. Their normal derivatives match by (b), so their distributional source terms cancel on every open interface arc. The finitely many switches lie on the original Gamma_j and are not interior points of G_j. Therefore L U=0 throughout G_j. Its original boundary trace is zero, including the original portions inside Omega. In the common exterior it equals U_* and has the same fixed p plus outgoing scattered part. Exterior uniqueness identifies U with the original actual U_j. This proves (a), with all hidden fields supplied by the whole phi_j, not loaded separately.

Every component V of Q_j has a nonempty open A_j boundary arc. Indeed if it had none, its Jordan boundary would consist entirely of original Gamma_j arcs, hence would be the whole Gamma_j; its bounded side would then be D_j, contradicting V subset G_j. Finiteness of the boundary graph turns any envelope contact into the requisite arc unless there is only a vertex, which is excluded by the strictly positive local cell angle and the two incident boundary arcs.

If T_j phi=0, the zero Dirichlet and Neumann data on one such smooth open arc in each V allow zero extension across that arc as a weak Helmholtz solution. Interior unique continuation makes phi zero on V. Thus T_j is injective. In particular the entire hidden-fluid field is uniquely determined once q_*|A_j belongs to the range. No arbitrary hidden field remains after simultaneous matching.

The original full nonnested branch is therefore exactly the nonmembership claim:
q_*|A_1 and q_*|A_2 cannot simultaneously belong to ran(T_1) and ran(T_2).
This equivalence is not a proof of nonmembership.

## 3. The complete mixed form

For zero-extended a,b define the Hermitian form
B(a,b)=integral_R2 (grad a dot grad conjugate(b)-k^2 a conjugate(b)).
On each individual space E_j this form vanishes identically, by the weak eigenfunction equation. Hence on E_1 plus E_2 its block matrix has the form

[ 0   C ]
[ C*  0 ],

where C(phi_1,phi_2)=B(a_1,a_2). Since the two supports overlap precisely on the hidden common-fluid set H, up to null boundary sets,

C(phi_1,phi_2)
 =integral_H (grad phi_1 dot grad conjugate(phi_2)-k^2 phi_1 conjugate(phi_2)). (1)

This is a volume integral over the actual overlap and does not require any regular hidden-boundary graph. Its nonzero spectral values, if present, occur in opposite pairs: conjugating the block form by diag(I,-I) changes its sign. Consequently it cannot be a positive definite coercive form on the whole joint cell space. If H is empty, C=0 and the form is identically zero.

For the uniquely matched actual pair, write sigma_j=q_j delta_Gammaj and sigma_*=q_* delta_boundaryOmega. Then
L a_j=sigma_j-sigma_*.
Since a_2 has zero envelope trace, integration by parts gives
C(phi_1,phi_2)=-integral_Gamma1 q_1 conjugate(W_2).
Likewise
integral_Gamma2 q_2 conjugate(W_1)
 =conjugate(integral_Gamma1 q_1 conjugate(W_2)).

Therefore the X1 compact difference h=a_1-a_2 has
B(h,h)=-2 Re C(phi_1,phi_2),
with the actual hidden cross traces retained. This is an improvement in organization of that identity, not a new sign.

## 4. Fixed-source coupling and what remains unproved

The source q_* in section 2 is not free. It is the density of the unique exterior field driven on one physical C_R(o) by all signed modes

b_m=-2i exp(ik d dot o) i^m exp(-im alpha)
    /(pi R H_m^(1)(kR)),

including its coefficient-one amplitude. Thus the decisive condition is simultaneous membership of this particular actual q_* in the two injective conormal ranges. Each range is finite-dimensional for fixed geometry, but a finite-dimensional range may contain one prescribed vector; dimension counting does not establish nonmembership.

The block indefiniteness in section 3 only rules out coercivity on arbitrary pairs in the full cell spaces. It does not refute a possible source-specific inequality for the one matched pair. Conversely, phase-rotating one cell vector changes q_* on its corresponding envelope arcs and is not an admissible perturbation of the original same-source system. No such rotation is used to construct a physical counterexample.

First unpaid implication: the full fixed-plane-wave q_* cannot satisfy both range conditions. Neither the mixed form, its symmetry, nor the exact exterior flux formulas prove this. A further estimate or analytic obstruction must involve the actual source-to-trace map, rather than only the dimensions or abstract positivity of its factors.

## 5. Reproduction and status

Verify the original R001 geometry, the zero-extension gluing on open A_j, Cauchy unique continuation for injectivity, and the distributional calculation of (1). Native theorem search raw/search_004.json had no useful matching theorem and no retrieved result was imported. No numerical calculation, independent audit, formalization or whole-target verifier is claimed.

Terminal verdict: CHECKPOINT.

