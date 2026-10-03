# Centered norm lower bound with the recovered center rate retained

AUTHOR_RESEARCH / CONDITIONAL COMPLETE PROOF. This is a separate additive
repair, explicitly prompted by the lead's degree-eight reconstruction.
PROOF.md and EARLY_COUPLED_DATA.md remain unchanged. Their warning that
centered projection alone does not control its deleted center rate is
correct. This proof resolves that warning for the SPECIFIC monopole.
It is not independent nonauthor review or a service verdict.

## Statement and exact hypotheses

Use the attained old centered zero set, whole-wall pullbacks and complete
source/geometry budgets stated in PROOF.md sections 1-3. Retain all old
high-inverse and weighted-flux premises necessary to define the full
high solution and two-row compatibility. In particular v=1/10; no new
source range, selected differentiable curve or free complex load is used.

At each such state let

    H=q_z=exp(i chi)(h0,z+zeta h3,z), epsilon=1-t,
    f=exp(i chi)h0,z/zeta,
    X(f)=(X_A(f),X_B(f)), C(f)=(C1(f),C2(f)),
    Zsmall(f)=(X_A(f),X_B(f),C1(f),C2(f)).

Here X is BOTH high-solved walls after actual centering, and C is the
remaining real two-row compatibility after the ENTIRE high solve.
The actual recovered source-center rate gamma=ell(hhat_A) is kept in
the reconstruction, but is NOT included in Zsmall's norm. Set

    ||Zsmall(f)||=||X_A||_L2+||X_B||_L2+|C1|+|C2|,    (R1)

using fixed radial pullback norms on both complete walls. There exist
uniform existential c>0 and t0>0 such that

    ||Zsmall(f)|| >= c t, 0<t<t0.                    (R2)

The same conclusion holds for any fixed old analytic response norm
uniformly dominating (R1). It is not a claim about the two core rows
alone. All constants remain within unchanged old budgets.

## 1. Exact full reconstruction and the O(t) center-rate conclusion

Let L(h_A,h_B)=-E(a h_A)+b h_B, with a,b the ACTUAL g-field conormals
on the respective material-outward normals. These are fixed by the
actual state, not free shell coefficients. Let tau_i=e3.nu_i. The
corrected physical identity is L tau=epsilon M_S D H, D=partial_3-i.
With X=hhat-gamma tau, the complete high/core residual equation is

    M_S f=V_C-LX-gamma epsilon M_S D H,              (R3)
    V_C=-exp(i chi)zeta/c0 sum_(j=1,2) Cj(Pj-omega_j P0).

The omega_j are the ACTUAL full area/normal weighted constant-row
coefficients. Every source tail, tail-to-core contribution, both wall
velocities and the source-center term are retained. The old forward
bounds give ||LX||_2<=C(||X_A||_2+||X_B||_2) and ||V_C||_2<=C|C|.
This is an L2 forward estimate for the separated complete response,
not a full matching inverse estimate.

The complete physical Taylor estimate and the old O(t) geometry/center
bounds give ||M_S f||_2<=C t, because M0 h0=0 and |zeta| is bounded
away from zero. We also need a uniform NONZERO source-center column:

    ||epsilon M_S D H||_2 >= c_D>0                 (R4)

for all sufficiently small old states. This is an actual source fact.
At the seed use the exact regular-mode derivative identity

 partial_3[j_l(r)P_l(mu)]
    =l/(2l+1) j_(l-1)P_(l-1)
          -(l+1)/(2l+1) j_(l+1)P_(l+1).

It follows either by the radial Bessel recurrence plus the Legendre
derivative recurrence or directly by differentiating the regular solid
series. At l=0 the first term is zero. The term -i in D preserves degree.
Consequently the degree-four coefficient of M0 D q0 is exactly

    -(4/7)exp(i chi)zeta H3(a) phi4(b)/H4(a).        (R5)

Here M0(j_l P_l)=i phi_l(b)P_l/H_l(a). H3(a),H4(a) are nonzero by
the Wronskian; phi4(b) is nonzero by the exact C103 Q4 polynomial,
Q4=-4725-3150ab-600(ab)^2-32(ab)^3. The compact old zeta range has a
positive lower modulus, while exp(i chi) has unit modulus. Thus this
ONE bounded coefficient functional gives a uniform seed lower bound
on the whole L2 column. Uniform complete forward continuity, z=O(t),
rho=O(t) and epsilon->1 preserve it and prove (R4).

Now suppose (R2) fails. Along actual states t_n->0 we have
X_n/t_n->0 in both wall L2 spaces and C_n/t_n->0. Equations (R3)-(R4)
imply |gamma_n|<=C t_n. They do NOT imply gamma_n/t_n->0. Pass to
a subsequence gamma_n/t_n->A, with A real and finite. This precisely
retains the term deleted by centered projection.

## 2. Phase-correct normalized monopole equation

By the proven old compactness, along another subsequence

    rho_n/t_n->h in C2 (or C^{2,alpha}),
    z_n/t_n->Z, zeta_n->zeta_*, exp(i chi_n)->exp(i chi_*).

PROOF.md supplies the complete Taylor mapping and true center formula.
Divide (R3) by t_n and use its full physical limits. The result is

 exp(i chi_*)/zeta_* [M'_0[h]h0+Z M0D h0]
       =-A exp(i chi_*)[M0D h0+zeta_* M0D h3].       (R6)

Equivalently,

 M'_0[h]h0=-(Z+A zeta_*)M0D h0
                            -A zeta_*^2 M0D h3.    (R7)

This records BOTH powers of zeta and the actual phase; replacing A by
zero or dropping either factor would be unjustified. The right side has
angular support at most four. No claim of real-valuedness of that side
is made. The actual limiting wall velocities h_A,h_B are real.

The monopole physical derivative on every degree l is

    (M'_0[h]h0)_l=a^-2 E_l h_A,l-(ab)^-1 h_B,l,
    Im E_l=-phi_l(b)/|H_l(a)|^2.

For EVERY l>=5 the right side of (R7) has coefficient zero and Im E_l
is nonzero by the COMPLETE seed exclusion. Taking imaginary and then
real parts therefore gives h_A,l=h_B,l=0. Thus BOTH limiting wall
velocities have support at most four. This finite support follows from
all the infinitely many equations; no actual state wall was restricted
to finite support. In contrast with the raw-trace proof, Z need not be
zero and degree-one outer motion need not vanish. Actual centering still
gives h_A,1=0, which is consistent with and retained in this conclusion.

## 3. All spectral constraints remain present

The actual positive-t state still has the COMPLETE axial rank-two
cluster H=I2. Hence its normalized limiting h satisfies D(h)=0 with
the full mass/energy and true-normal convention in PROOF.md. To make
explicit that no row is dropped, write h_A=sum_(l=0)^4 a_l P_l and
h_B=sum_(l=0)^4 b_l P_l. Then the three rows are

 D00=4pi(a0-b0)/a^2=0,
 D03=(4pi/7)[a3/a^2-b3/(ab E3)]=0,
 D33=4pi{[a0/a^2-b0/(b^2 E3^2)]/7
        +(4/105)[a2/a^2-b2/(b^2 E3^2)]
        +(2/77)[a4/a^2-b4/(b^2 E3^2)]}=0.           (R8)

These follow from P3^2=P0/7+(4/21)P2+(18/77)P4+(100/231)P6 and
Legendre orthogonality, with true spherical area factors. The center
row is a1=0. The contradiction below holds even without using these
extra necessary restrictions, so leaving their solution set nontrivial
cannot create a gap or an omitted compensator.

The full three-dimensional seed remains dimension eight. Only its
complete axial rank-two block must persist at these axisymmetric
positive-t states. General even components of h may split nonaxial
degree-three modes, and this proof does not falsely impose D=0 on that
entire eight-dimensional space. The special paired-P3 seed8 check in
PROOF.md remains valid at precisely its stated special direction.

## 4. Full affine equation and nonzero degree eight

Do not replace the physical zero equation by its core. At every member
of the sequence it is exactly

 (1-t_n)exp(i chi_n)M_n(h0,z_n+zeta_n h3,z_n)+t_n M_n p=0.

Use the complete Taylor expansion, divide by t_n exp(i chi_n), and pass
to the limit without any assumption on parameter convergence rates:

 M'_0[h](h0+zeta_* h3)
       +Z M0D(h0+zeta_* h3)+exp(-i chi_*)M0p=0.    (R9)

The first term uses real wall velocities of degree <=4 multiplying
the exact seed conormals of degrees zero and three. The complete round
outgoing transfer preserves degree. Its support is therefore <=7.
The second term has support <=4 by the regular-mode derivative formula.
Every non-plane term in the entire equation (R9) has degree-eight
coefficient zero. The genuine physical plane term has coefficient

    (M0p)_8=17 i^9 phi8(b)/H8(a) !=0.               (R10)

Indeed H8(a)!=0 by the Wronskian, and phi8'(a)=-a^-2. If phi8(b)=0,
the exact radial energy identity would give

 0=integral_a^b [r^2|phi8'|^2+(72-r^2)|phi8|^2]dr>0,

since b^2<49<72. Applying the bounded full-L2 degree-eight coefficient
functional to (R9) is a contradiction. This proves (R2), including all
actual higher modes, source derivatives and complete forward remainder.
No norm is inferred from a finite-mode scattering approximation.

## 5. What this changes for the actual legal large-rate trial

A's explicitly allowed fixed-v rates are
u_dot=(u^2+v^2)/(epsilon t u), chi_dot=v/(epsilon t u).
Their exact complete centered response, after retaining all legal source
terms, is

    Z_total=-(u^2+v^2)/(t u) Zsmall(f).              (R11)

Equation (R2) now proves ||Z_total||>=c_*>0 in the weak whole-wall-plus-
core norm, uniformly at sufficiently small old selected states. Thus
this particular large-rate cancellation does not make BOTH centered
walls and full core small. If its two core rows vanish, its centered
wall response has a positive order-one lower cost. It is not proved
that those rows vanish or that either component alone has a lower bound.

This is a new scoped nonvanishing conclusion for the actual residual
left by that specified legal trial. It creates no additional physical
load, gives no general source-column coercivity, does not exclude other
rate combinations, and supplies no nonlinear upper correction or
finite-target continuation. Old inverse/certificate premises are retained
unchanged and are not reaccepted by this author calculation.

## Reproduction, exposure and first open arrow

The lead explicitly proposed the center-retaining degree-eight repair.
Author C independently reconstructed (R3)-(R10), including the degree-four
nonzero source column, both zeta powers, exact weighted constant, all
three spectral rows and full8-versus-axial2 distinction. This is dependent
author work and cannot serve as independent nonauthor review.

Reproduce from the exact local proofs named in PROOF.md; the only extra
algebra is the regular-mode derivative and Legendre product displayed
here. No executable math, numerics, reviewer, service or descendant was
used. Root may decide whether to adopt the conditional candidate; no
acceptance is inherited by this file.

The main first open arrow remains complete source-specific nonlinear
joint correction or a nonautomatic obstruction beyond old SECTION with
all equations and positive cumulative analytic/geometric margins. The
smaller-vector implication previously open in PROOF.md section 7 is
resolved here for the actual monopole, by preserving A rather than
assuming it vanishes.
