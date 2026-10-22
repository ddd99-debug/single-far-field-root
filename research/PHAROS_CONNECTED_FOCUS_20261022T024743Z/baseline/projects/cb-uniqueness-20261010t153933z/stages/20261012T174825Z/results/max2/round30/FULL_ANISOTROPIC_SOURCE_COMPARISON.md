# A30 — full anisotropic load and the resonant cost of a geometric adjoint

AUTHOR / UNVERIFIED. One continuing mathematical body, max2, Stage07.
The immutable hard stop is 2026-10-12T21:48:25.925401Z; this author round
has no fact_submit or helper authority. A29 is preserved unchanged.
Accepted inputs are fact 8648267cb5989c98 at its entire printed collar
scope and the newly retrieved fact edce6d1507222d53 at its full physical
source scope. The finite joint-space argument is reconstructed internally
below; the A29 manuscript is not treated as a verified predecessor.
The accepted actual entrance 24e75b775030b033 and exact leading row of
652aba28e912217b are used in Sections 14 and 16 at their printed scopes.

The attempted conclusion is an independent inequality

    L_j(s) >= -C(s)-E_D/k,       0<E_D/k<Fwd,                 (0.1)

on the SAME source-selected coefficients. It is not proved here. The
concrete new calculation is a non-scalar geometric test whose full
Dirichlet-resonant forcing is nonzero and quantitatively bounded below by
the actual wall pressure. Its opposite fluid-side contribution is kept.
This is a limitation of a specified adjoint cancellation, not an original
pair counterexample or a claim that all source estimates are impossible.

## 1. Fixed domains, source and precise verified interfaces

Fix k>0 and d in S^2 and the coefficient-one plane p(x)=exp(ik d.x).
The original distinct obstacles D_1,D_2 have the complete smooth
one-sided embedded boundaries Gamma_j and connected own exteriors
G_j=R^3\\closure(D_j); retain the connected materials and complete
boundaries in the original CB assumptions. Write nu_j for the
material-outward normal. The actual fields U_j=p+s_j solve
L U_j=0, L=Delta+k^2, vanish on all Gamma_j, and have outgoing s_j
with the same full FF4 far field F. They agree only in the unbounded
common component E. Set q_j=partial_nu_j U_j.

Retain EVERY hypothesis and definition of fact 8648267cb5989c98: its
exact cosine circle walls, actual material sides, alpha in
{pi/3,2pi/3}, D_geo=a_2-cos(3alpha)a_1<0, nonzero epsilon,
strict slope, actual lower jet n>=3, full-circle sector in E and absence
of any other original wall. In particular, its conformal coordinates
(theta,rho,phi), metric lambda^2(d rho^2+rho^2 d phi^2)+H^2d theta^2,
selected sigma,tau, local V=-sigma rho partial_rho and
a_sigma=1 (sigma=+1), 4 (sigma=-1) are unchanged. Its cap, pressure and
full gradient energy are C(s), P_s, E_s. Its normal on wall 2 is
n_2=-nu_2, and

    V.nu_2=-V.n_2 >= (3|D_geo|/8)rho^4,
    C(s)=P_s+integral_Omega_s B >= P_s+E_s/2>0.             (1.1)

Fact edce6d1507222d53 was obtained by actual fact_get during this round.
Its complete force/current and finite-load statements apply here:

    Fwd=k^2/(8pi^2) integral_S2(1-d.omega)|F|^2>0,
    E_D=k^3/(16pi^2) integral_S2(1-d.omega)^2|F|^2,
    0<E_D/k<Fwd,
    integral_Gamma_j(d.nu_j)|q_j|^2=-Fwd,
    (1/k) integral_Gamma_j(d.nu_j)
          Im(conjugate(q_j)d_(T,j).grad_Gamma_j q_j)
       =-Fwd+E_D/k<0.                                    (1.2)

For any real smooth extension (V_ext,a_ext) which agrees with
(V,a_sigma) near the fixed collar and (d,0) outside a ball, define

    M=2sym DV_ext+(a_ext-div V_ext)I,
    W=k^2(div V_ext-a_ext)-Delta a_ext/2,
    B(U)=M:Re(grad U tensor grad conjugate(U))+W|U|^2.

Here W denotes the scalar potential, not a field or a wall. The full
finite load is

    L_j(s)=integral_(G_j\\closure(Omega_s)) B(U_j)
       +integral_Gamma_j(V_ext.nu_j)|q_j|^2-P_s.           (1.3)

All integrands with nonzero coefficients have bounded support. The
accepted exact identity is C(s)+L_j(s)=-Fwd, with L_1=L_2 and extension
invariance. Neither choice of j nor changing a cutoff optimizes its
value. No source equality in hidden common fluid is assumed below.

## 2. The same finite source-selected space, reconstructed internally

Fix S_R enclosing both materials with a free annular margin. Let H be
the complex space of pairs (Psi_1,Psi_2) solving Helmholtz in the two
own truncations B_R\\closure(D_j), zero on their complete inner walls,
and with the same outer Dirichlet AND radial Neumann traces (u,t), with
t+i eta u in L^2(S_R) for one fixed eta>0.
All its elements are smooth on compact subsets away from S_R and up to
each own smooth wall. There is no outgoing condition on these free
joint fields. H is conjugation invariant.

For j such that the other material has an open piece in G_j, put

    O_j=G_j\\closure(E).                                  (2.1)

This is bounded, nonempty and includes the entire hidden common fluid
on that side. Its boundary lies in Gamma_1 union Gamma_2, which has
three-dimensional measure zero. It need not be Lipschitz or have
finitely many components. Equality of joint fields on E follows from
their common Cauchy data through the free annulus and continuation.
The restriction e=Psi_j|O_j is zero on its complete boundary: on the
own wall by its Dirichlet condition, and on boundary(E) inside G_j by
the opposite original Dirichlet condition and common E field.

Zero extension across the own zero wall is locally Lipschitz near
closure(O_j), so |e(x)|<=C dist(x,boundary O_j). Cutting e off in a
boundary strip of thickness epsilon gives H^1 error tending to zero:
the cutoff derivative 1/epsilon is canceled by this distance bound,
and the strip volume tends to zero. Subsequent interior mollification
proves e in H_0^1(O_j). It solves Helmholtz weakly.

The full Dirichlet eigenspace

    E_j^fill=ker(-Delta_D,O_j-k^2)                         (2.2)

is finite dimensional. Indeed zero extension into a fixed ball makes
the embedding H_0^1(O_j)->L^2(O_j) compact; the coercive gradient form
has compact positive inverse. No eigenmode is removed. Restriction
H->E_j^fill is injective: vanishing on the nonempty open O_j implies
vanishing on the connected own truncation, so both outer traces vanish
and continuation also kills the other field. Thus H is finite
dimensional. This paragraph is an internal derivation, not an accepted
new fact, and it invokes no equality on hidden fluid.

Choose a real field basis Psi_a=(Psi_(1,a),Psi_(2,a)), a=1,...,m.
Set u_a=Psi_a|S_R, t_a=partial_R Psi_a and zeta_a=t_a+i eta u_a,
where eta>0 is fixed. The zeta_a are linearly independent: a zero
impedance combination has zero outer Dirichlet trace by the imaginary
own-domain Green identity, then zero normal trace and hence zero
field by continuation. Their
field realness does NOT mean zeta_a are real functions.

On these admissible data write Ucal_j zeta_a=t_a-i eta u_a; this is
the Cayley output of the complete real DtN relation. All
zero-outer-Dirichlet eigenfunctions remain in H and in this relation.
The construction needs no inverse of a singular real Dirichlet
problem. Let Lambda be the outgoing sphere DtN map and set

    Rcal=(Lambda-i eta)(Lambda+i eta)^(-1),
    b_p=(partial_R-Lambda)p,
    f_p=2i eta(Lambda+i eta)^(-1)b_p,
    b_a=(Ucal_1-Rcal)zeta_a=(Ucal_2-Rcal)zeta_a,
    G_ab=<b_a,b_b>,        g_a=<b_a,f_p>.                   (2.3)

Equivalently, directly from the Cauchy traces and without invoking
any free-data Cayley inversion,

    b_a=t_a-i eta u_a-Rcal(t_a+i eta u_a)
       =2i eta(Lambda+i eta)^(-1)(t_a-Lambda u_a).

The identities 1-Rcal=2i eta(Lambda+i eta)^(-1) and
1+Rcal=2Lambda(Lambda+i eta)^(-1) prove this formula. These are
interpreted in their natural sphere trace spaces before applying them
to the smooth physical data. Thus the source equation is exactly
t-Lambda u=b_p, including every original source term.

Inner products are conjugate-linear in the first entry. The b_a are
independent: a zero combination glues to an outgoing zero-Dirichlet
solution on either connected own exterior, which is zero; its outer
Cauchy data and joint coefficients vanish. Consequently G is positive
definite. The original plane is compatible exactly when

    Delta_p=||f_p||^2-g^*G^(-1)g=0,
    c_p=G^(-1)g,       U_j=sum_a(c_p)_a Psi_(j,a).          (2.4)

The actual hypothesis supplies this zero residual. Every expression
below is evaluated at THIS c_p; it is never optimized over a replacement
state. Changing from the impedance-orthonormal A29 basis to a real
field basis merely changes all coordinates together in (2.3)--(2.4).
It does not choose another candidate field or delete a resonant mode.

## 3. Complete matrices and a justified collar subspace

Write r_(j,a)=partial_nu_j Psi_(j,a). Define the matrices

    P_ab=integral_Gamma2^s(V.nu_2)r_(2,a)r_(2,b),
    L_(j,ab)=integral_(G_j\\closure(Omega_s))
       [M:grad Psi_(j,a) tensor grad Psi_(j,b)+W Psi_(j,a)Psi_(j,b)]
       +integral_Gamma_j(V_ext.nu_j)r_(j,a)r_(j,b)-P_ab.    (3.1)

The coefficient supports lie strictly inside S_R, so the basis fields
are needed only there in these integrals. Both full original walls,
every part of each own fluid and every cutoff
derivative in M,W occur. In particular W is not replaced by -k^2 and
M is not replaced by I. These are real symmetric matrices.

On the cap, with n=e_rho, define the full real symmetric matrix

    C_ab=integral_Sigma_s {
       -sigma lambda s[(partial_n Psi_a)(partial_n Psi_b)
            -grad_C Psi_a.grad_C Psi_b+k^2 Psi_a Psi_b]
       +(a_sigma/2)[Psi_a partial_n Psi_b+Psi_b partial_n Psi_a]}.
                                                               (3.2)

Let H_n be the subspace of H whose entire transverse jets below n of
(1-kappa X)^(1/2)Psi vanish along the circle. This is a real invariant
linear constraint on the SAME coefficient space. The actual c_p
satisfies it. No theorem about arbitrary free fields is borrowed from
the physical collar fact.

Here is the needed proof on H_n. Smoothness and those jets give
Psi=O(rho^n), grad Psi=O(rho^(n-1)); the inner-cap current is
O(rho^(2n)) and tends to zero. On each interval I(theta,rho), both
endpoint values are zero. The one-dimensional Dirichlet Poincare
inequality, integrated with lambda^2 H rho and the geometric extrema,
gives integral_Omega_s |Psi|^2<=C_P s^2 integral_Omega_s|grad Psi|^2.
The exact coefficients in fact 8648's formula (1) follow by differentiating
the printed metric and V, irrespective of the choice of this field.
They have gradient coefficients at least 3/4 and scalar coefficient at
least -(15/4)k^2 under its printed bounds. Hence k^2 C_P s^2<=1/15
gives integral B(Psi)>= (1/2)integral|grad Psi|^2. Integrating the
current with the two original zero walls and the vanishing inner cap
proves

    c^*C c=c^*P c+integral_Omega_s B(Psi_c)
       >=c^*P c+(1/2)integral_Omega_s|grad Psi_c|^2,
       c corresponding to H_n.                            (3.3)

The full angular derivative and cap normal derivative remain in (3.2).
Polarization of the complete own-exterior stress identity gives

    C+L_j=F_j,
    (F_j)_ab=integral_Gamma_j(d.nu_j)r_(j,a)r_(j,b),
    F_1=F_2                                                (3.4)

as forms on H_n. Equality of the last matrices follows by integrating
constant-translation stress up to an intermediate sphere strictly
inside S_R, enclosing all coefficient supports. All joint fields are
smooth near that sphere and have the same Cauchy data there. At c_p,
c_p^*F_j c_p=-Fwd by the accepted fact. Formula (3.4) is a scope
reconstruction, not the opposite estimate being sought.

## 4. Full negative-part comparison actually attempted

Let M_-(x) be the positive semidefinite negative part of the real
symmetric matrix M(x), W_-=max(-W,0), and h_j^-=max(-V_ext.nu_j,0).
For the actual U_j define, with no omission of its filled pieces,

    N_j=integral_(G_j\\closure(Omega_s))
             [grad conjugate(U_j).M_- grad U_j+W_-|U_j|^2]
          +integral_Gamma_j h_j^-|q_j|^2.                 (4.1)

Pointwise matrix order M>=-M_- and the corresponding scalar and wall
orders yield, using the independently reconstructed collar bound,

    L_j(s)+C(s)>=E_s/2-N_j.                               (4.2)

This compares the actual full anisotropic form, not the scalar DtN
energy. In source coordinates every U_j and q_j in (4.1) is explicitly
sum_a (G^(-1)g)_a Psi_(j,a) and sum_a (G^(-1)g)_a r_(j,a).
All cross terms remain. A sufficient *next* estimate for this particular
comparison would be

    N_j<=E_s/2+E_D/k.                                     (4.3)

No such estimate has been obtained. Merely declaring the largest
eigenvalue of this negative matrix, or using A29's scalar Q bound,
does not prove (4.3). The accepted actual source instead implies the
necessary lower demand N_j>=E_s/2+Fwd. Thus (4.3) is precisely a
source contradiction if proved geometrically, not a conclusion inferred
from (4.2). The adjoint calculation below attempts to control the
geometric forcing behind this load without deleting its resonance.

## 5. Complete filled-domain derivative Green calculation

For two real joint fields define v_(j,a)=d.grad Psi_(j,a). These solve
Helmholtz and have the original wall traces

    v_(j,a)=delta_j r_(j,a),
    partial_nu_j v_(j,a)=d_(T,j).grad r_(j,a)-H_j delta_j r_(j,a),
    delta_j=d.nu_j, H_j=div_Gamma_j nu_j.

The divergence-free vector current
J_j^(ab)=v_(j,a)grad v_(j,b)-v_(j,b)grad v_(j,a) therefore has wall flux

    J_j^(ab).nu_j=delta_j[r_(j,a)d_(T,j).grad r_(j,b)
                              -r_(j,b)d_(T,j).grad r_(j,a)].

One may integrate each own smooth truncation. Alternatively, extend
1_(G_1)J_1^(ab)-1_(G_2)J_2^(ab) by zero beyond a sphere in the common
free annulus. It already vanishes on E, so it is compactly supported
and includes ALL filled differences and hidden-fluid terms. Its
distributional divergence is

    (J_1^(ab).nu_1)delta_Gamma1-(J_2^(ab).nu_2)delta_Gamma2.

This follows separately on the two smooth original domains; it requires
no regularity or deletion of their intersecting interface. Pairing with
a test equal to one on its compact support gives exactly

    A_1=A_2,
    2(A_j)_ab=integral_Gamma_j delta_j
       [r_(j,a)d_(T,j).grad r_(j,b)-r_(j,b)d_(T,j).grad r_(j,a)].
                                                               (5.1)

The equivalent outer flux is integral_S_R(v_a partial_R v_b-v_b
partial_R v_a). Neither form is zero separately. The calculation
overlaps MAIN01 Section8, GM21221259a689c419, and is not new evidence
for annihilation. A_j is real antisymmetric and

    c_p^*(-i A_j)c_p=k(-Fwd+E_D/k)<0.                     (5.2)

Conjugating all field coefficients reverses this sign but changes the
prescribed source condition. Directional derivatives have nonzero
original wall traces and have not been placed back in H.

## 6. A non-scalar geometric collar test with compact support

Fix a nonnegative smooth chi supported in (1/2,1), positive on a
nonempty interval. For a sufficiently small fixed s>0, the selected
wall annulus {s/2<rho<s} in Gamma_2^s is a compact subset of G_1,
disjoint from Gamma_1. Its E-facing side is common fluid and its other
side lies in D_2 intersect G_1, hence in O_1. There is a tubular
neighborhood T_s of this annulus whose closure lies in G_1, meets no
other original wall, and meets G_2 only in E. This uses s>0 and the
transverse separation of the two actual local sheets. No extension
of U_2 into its material is made.

Choose a real smooth field Z_s supported in T_s whose boundary value on
Gamma_2 is

    Z_s=chi(rho/s)V.

For example multiply the smooth local V by chi(rho/s) and a normal
tubular cutoff equal to one on that wall annulus. All derivatives of
these cutoffs remain in the formulas below. This is a genuinely
geometric vector field, not the already settled scalar chi d test.
Put h_s=Z_s.nu_2, so

    h_s=chi(rho/s)(-V.n_2)>=0,
    P_chi(s)=integral_Gamma2 h_s|q_2|^2>0.                (6.1)

Strict positivity follows either from the accepted leading nonzero jet
or from Cauchy uniqueness on any open wall subpatch where h_s>0.

Let P_l=partial_l-ik d_l, and define, on each original own domain,

    w_(j,s)=D_Z U_j=Z_s.grad U_j-ik(Z_s.d)U_j,
    f_(j,s)=Lw_(j,s)=[L,D_Z]U_j
       =2(partial_i Z_s^l)partial_i partial_l U_j
          +(Delta Z_s^l)partial_l U_j
          -2ik partial_i(Z_s.d)partial_i U_j
          -ik Delta(Z_s.d)U_j
       =2(partial_i Z_s^l)partial_i(P_l U_j)
          +(Delta Z_s^l)P_l U_j.                         (6.2)

Repeated Cartesian indices are summed. D_Z p=0 exactly; all forcing
is generated by the SAME actual scattered field. Both w_(j,s) are
compactly supported in their own closed exteriors. The first has zero
trace on Gamma_1 because its support avoids that wall; the second has
complete boundary trace

    w_(2,s)|Gamma2=h_s q_2.                               (6.3)

It is zero elsewhere on Gamma_2. Its complete own normal trace is

    partial_nu_2 w_(2,s)=Z_(s,T).grad_Gamma2 q_2
       +[nu_2.DZ_s.nu_2-H_2h_s-ik Z_s.d]q_2.             (6.4)

The normal derivative of Z_s, curvature, gauge and tangential terms
have all been retained. The fields in (6.2) agree across the E part of
T_s. The first field continues into D_2 only because that region is
actual fluid of obstacle 1.

## 7. Exact full-resonance pressure forcing and its quantitative cost

Let E_1^fill be the ENTIRE eigenspace (2.2) on O_1, of dimension N,
and choose a real L^2(O_1)-orthonormal basis e_1,...,e_N. On the smooth
patch of Gamma_2 meeting T_s, put r_l^fill=partial_nu_2 e_l; nu_2 is
the OUTWARD normal of O_1 there. These traces are smooth locally.
Every mode is retained, including modes with zero trace on this patch.

For each real joint field Psi_a, construct f_(1,s,a) by (6.2) with
Psi_(1,a). Local Green across that smooth patch, with zero support
near every other part of the possibly nonsmooth boundary of O_1,
gives

    <e_l,f_(1,s,a)>_(O_1)
       =-integral_Gamma2 h_s r_l^fill r_(2,a)
       =:-B_(l,a).                                      (7.1)

Indeed e_l=0 on the patch, so the boundary Wronskian is
-w_(1,s,a) partial_nu_2 e_l, and the two joint fields have the same
normal trace there from E. This proof can be implemented by a local
cutoff partition and weak Green; no smooth global boundary for O_1
is assumed. The imaginary gauge term in D_Z vanishes in its boundary
trace, but remains in the volume forcing (6.2).

At the SAME c_p the complete orthogonal eigenprojection is therefore

    Pi_fill f_(1,s)=-sum_l(Bc_p)_l e_l,
    ||Pi_fill f_(1,s)||_L2(O1)^2=||Bc_p||_C^N^2.          (7.2)

This matrix is not being substituted for a paid bound. There is an
independent strict estimate. Since U_1|O_1 is in E_1^fill, Green with
this actual eigenfunction gives

    <U_1,f_(1,s)>_(O_1)=-P_chi(s),
    ||Pi_fill f_(1,s)||_L2(O1)
       >=P_chi(s)/||U_1||_L2(O1)>0.                     (7.3)

The denominator is the whole filled-domain mass, including hidden
common fluid. It is positive by continuation; it has not been replaced
by the collar mass or bounded by an unproved radiation estimate.

There is a corresponding full-rank result on H. Set

    (P_chi)_(ab)=integral_Gamma2 h_s r_(2,a)r_(2,b).

This matrix is positive definite on the joint field space. If its
quadratic form vanishes at a coefficient vector c, then r_(2,c)=0 on
an open annulus where h_s>0. There Psi_(1,c) is an actual Helmholtz
field on both sides of the smooth wall, with zero Dirichlet and
Neumann Cauchy data. Extension/continuation forces it to vanish in its
connected own truncation; the joint field is zero. If
Psi_(1,a)|O_1=sum_l T_(l,a)e_l, (7.1) gives

    T^T B=P_chi>0,                                      (7.4)

so B has full column rank. This does not assert that all modes of
E_1^fill are restrictions of joint fields. The modes outside that
restriction and every zero component are still in (7.2).

Consequently the attempted zero-Dirichlet adjoint correction

    L z=f_(1,s) on O_1,        z in H_0^1(O_1),           (7.5)

has no weak solution for the actual nonzero field. Testing any such
solution against U_1|O_1 would give zero, contrary to (7.3). More
generally its resonant obstruction has full rank on the entire joint
space, by (7.4). This is a precise failure of removing this forcing by
the Dirichlet pseudoinverse; it is not a reason to discard the kernel.

For the actual least order q>=n in accepted fact 8648, write its
nonzero leading coefficient A_0(theta). Its exact pressure expansion
gives the quantitative same-source cost

    P_chi(s)=3|D_geo|R_c q^2||A_0||_L2(Theta)^2
            [integral_(1/2)^1 chi(t)t^(2q+2)dt]s^(2q+3)
              +O(s^(2q+4)).                             (7.6)

Every factor in the leading coefficient is positive. Equations
(7.3) and (7.6) give an explicit positive lower bound for the complete
resonant forcing norm for all sufficiently small s. They do not give
an upper bound relative to Fwd or E_D.

## 8. The opposite interface and full strain are paid exactly

The pressure in (7.3) cannot be kept while its other interface is
deleted. The support of w_(1,s) is compactly contained in G_1, so
Green on the WHOLE own exterior gives

    integral_G1 conjugate(U_1)f_(1,s)=0.                 (8.1)

On G_2, (6.3) and the fluid integration normal -nu_2 instead give

    integral_G2 conjugate(U_2)f_(2,s)=P_chi(s).           (8.2)

Within T_s the common-fluid part is E, the other side is O_1, and all
remaining pieces have zero forcing. Thus (8.1) is exactly

    (-P_chi(s))_(filled O1)+(P_chi(s))_(common E)=0.       (8.3)

Neither integral has been discarded by assuming a common field in
hidden fluid. Hidden fluid lies in O_1 and remains in the eigenfunction
and norm in (7.3), although this particular compact forcing vanishes
there. These identities also show why testing only the full exterior
may hide a nonzero filled-domain resonant projection.

For this SAME geometric vector field, the complete stress increment is

    B_Z(U)=[2sym DZ_s-(div Z_s)I]
                  :Re(grad U tensor grad conjugate(U))
                   +k^2 div Z_s |U|^2.                 (8.4)

Direct divergence of T(U)Z_s, with all cutoff derivatives in (8.4),
gives

    integral_O1 B_Z(U_1)=P_chi(s),
    integral_E B_Z(U)=-P_chi(s),
    integral_G1 B_Z(U_1)=0,
    integral_G2 B_Z(U_2)+integral_Gamma2 h_s|q_2|^2=0.    (8.5)

Only the support of Z_s occurs in the displayed E and O_1 integrals.
The potential term in (8.4) is essential. Hence adding this geometric
increment to a permissible extension cannot change the complete load.
More specifically it moves the positive pressure into an equal
negative common-fluid strain contribution. This is an actual evaluated
anisotropic comparison, not a scalar-DtN surrogate or an assumption
that the compact source has zero cost.

## 9. Status before the mixed-source comparison

The full form has been assembled in (3.1), reconstructed on the exact
lower-jet subspace, and tested by the negative-part inequality (4.2).
Filled-domain Green gives only A_1=A_2. The non-scalar test (6.2)
supplies a full-rank resonant forcing map, the explicit pressure lower
bound (7.3), and the complete compensating interface (8.3)--(8.5).

The first unpaid step for the direct anisotropic comparison is (4.3).
For an adjoint comparison it is a bound on the FULL original-source
pairing after the nonzero projection (7.2) and the common-fluid term
are retained. Setting Pi_fill f to zero, using only its pseudoinverse,
or paying the local pressure twice is not a valid continuation.
The exact lower bound in (7.3) alone is not the upper estimate needed
for (0.1). All assertions new to this body are author-unverified.
General uniqueness and the exact-collar original-pair exclusion remain
open; no fact submission has been made.

## 10. Full source-matched test: the mixed cost cannot be dropped

The self-pairing of the compact correction w is NOT its full cost when
it is added to the source-matched derivative. Put

    v=(d.grad-ik)U,          Y_s=d+Z_s,
    v_Y=(Y_s.grad-ikY_s.d)U=v+w_s,
    Lv_Y=f_s.                                            (10.1)

At infinity v_Y=v and has the unchanged derivative radiation energy
E_D. In the following wall integrals all symbols refer to Gamma_2:
delta=d.nu_2, d_T=d-delta nu_2, h=h_s, Z_T=Z_s-h nu_2,
c_Z=Z_s.d, and J_q=Im(conjugate(q_2)grad_Gamma2 q_2).

The complete normal trace of v is

    v|Gamma2=delta q_2,
    partial_nu2 v=d_T.grad q_2-H_2 delta q_2-ikq_2.       (10.2)

Combining (10.2) with (6.3)--(6.4), keeping all real curvature and
normal-DZ terms until taking the imaginary part, gives

    Im[conjugate(v)partial_nu2 w-w partial_nu2 conjugate(v)]
       =delta J_q.Z_T+h J_q.d_T-k(delta c_Z+h)|q_2|^2,

    Im[conjugate(w)partial_nu2 w]
       =h[J_q.Z_T-kc_Z|q_2|^2].                          (10.3)

Define the full, signed boundary increment

    H_mix(s)=integral_Gamma2 {
        (delta+h)J_q.Z_T+h J_q.d_T
                -k(delta c_Z+h+h c_Z)|q_2|^2}.           (10.4)

This is exactly the difference between the boundary phase forms for
Y_s and d, because h_Y=delta+h, (Y_s)_T=d_T+Z_T and Y_s.d=1+c_Z.
It includes the cross term with the original derivative v. The
complete forcing pairings, evaluated on the same c_p, are

    Im integral_O1 conjugate(v_Y,1)f_(1,s)= H_mix(s),
    Im integral_G2 conjugate(v_Y,2)f_(2,s)=-H_mix(s),
    Im integral_G1 conjugate(v_Y,1)f_(1,s)=0.             (10.5)

For the first line apply Green to v and w on the support in O_1:
Lv=0 gives the first boundary Wronskian in (10.3), and the w self
pairing gives the second. The O_1 outward normal there is nu_2. On
G_2 the integration normal is -nu_2. On G_1, w is compactly supported
away from Gamma_1, so integral conjugate(v)Lw=0 and integral
conjugate(w)Lw is real. These facts prove the third line directly.
The common-fluid and filled costs in (10.5) cancel; a change of j has
not created a better value of L.

The exact full own-wall radiation identity is

    E_D=integral_Gamma_j (Y_s.nu_j)
          [J_(q_j).(Y_s)_T-k(Y_s.d)|q_j|^2]
             +Im integral_Gj conjugate(v_Y,j)f_(j,s).    (10.6)

For j=1 both changes are zero. For j=2 the wall phase increment is
H_mix and the forcing increment is -H_mix. Formula (10.6) therefore
retains the complete variable-vector commutator instead of silently
applying a homogeneous outgoing estimate to v_Y.

## 11. One more actual jet and the leading mixed forcing

The following local derivation does not postulate arbitrary analytic
fields. It uses the SAME actual germ and the accepted least order q.
Let f=H^(1/2)U in the exact conformal coordinates. A direct expression
for the Euclidean Laplacian in the printed metric gives

    f_rhorho+rho^(-1)f_rho+rho^(-2)f_phiphi
       +(lambda^2/H^2)f_thetatheta
       +lambda^2[k^2+1/(4H^2)]f=0.                       (11.1)

To check the gauge term, H is harmonic in the flat transverse xi plane,
and |grad_flat H|^2=lambda^2. Substituting U=H^(-1/2)f in
Delta_flat U+H^(-1)grad_flat H.grad_flat U cancels the first derivatives
of f and leaves (lambda^2/(4H^2))f. H and lambda are independent of
theta. This proves (11.1), including every angular derivative.

Since lambda=1+O(rho^3), H=R_c-rho cos(phi)+O(rho^4), and the second
wall angle differs from beta_0=alpha+(1-tau)pi/2 only by O(rho^3),
the coefficient B_1(theta,phi) of rho^(q+1) in f solves the homogeneous
angular equation partial_phi^2 B_1+(q+1)^2 B_1=0 with zero values on
the two limiting rays.
The terms involving k and theta in (11.1) first contribute two degrees
later in the transverse recurrence. The opening is ell_0 in
{pi/3,2pi/3}, q is a multiple of 3, and sin((q+1)ell_0)!=0.
Therefore this entire coefficient is zero, for every theta. It follows
that, uniformly with the derivatives used below,

    U=rho^q A_0(theta)sin(qphi)
         [1+rho cos(phi)/(2R_c)]+O(rho^(q+2)).             (11.2)

No later resonant coefficient is deleted by (11.2). From the exact
wall normal in fact 8648, with N_tau=rho^(-1)(1+O(rho^3)), obtain

    q_2=rho^(q-1)Q(theta)[1+a_0 rho]+O(rho^(q+1)),
    Q=-sigma tau q cos(q beta_0)A_0,
    a_0=cos(beta_0)/(2R_c),                               (11.3)

where a_0 is REAL. In particular

    Im(conjugate(q_2)partial_rho q_2)=O(rho^(2q-1)),
    Im(conjugate(q_2)partial_theta q_2)=O(rho^(2q-2)).      (11.4)

These statements do not divide by Q and remain uniform through its
zeros. The absence of a first radial phase change in (11.3), rather
than an assumed constant phase, is the fact needed for the next cost.

Write d_r(theta)=d.e_r(theta), d_a=d.a_axis and

    n_d(theta)=sin(alpha)d_r(theta)+cos(alpha)d_a,
    t_d(theta)=-cos(alpha)d_r(theta)+sin(alpha)d_a.

On the selected wall,

    delta=-sigma n_d+O(rho^3),
    c_Z=-sigma tau chi(rho/s)rho t_d+O(rho^4),
    h=3|D_geo|chi(rho/s)rho^4+O(rho^5),
    dS_2=R_c(1+O(rho))d rho d theta.                     (11.5)

The first error can be weakened to O(rho) without affecting any result.
For completeness, V has only the coordinate-radial component;
projecting it tangentially to the wall changes its radial component
from -sigma rho by O(rho^7) and creates a theta component O(rho^9).
Indeed the induced wall metric has g_rhorho=1+O(rho^3),
g_rhotheta=O(rho^8), and the exact beta_rho=O(rho^2),
beta_theta=O(rho^4). Thus (11.4) gives

    J_q.Z_T=O(rho^(2q)),       J_q.d_T=O(rho^(2q-2)).      (11.6)

Cutoffs chi are uniformly bounded, and their derivatives do not occur
in (11.5)--(11.6): those formulas evaluate wall values and tangential
components. Their derivatives ARE present in the volume forcing (6.2).

Put I_chi(q)=integral_(1/2)^1 chi(t)t^(2q-1)dt>0. In (10.4), all
terms except -k delta c_Z|q_2|^2 have strictly higher integrated order
than s^(2q), by (11.3)--(11.6). Therefore the complete source forcing
on the second own exterior has the explicit leading value

    Im integral_G2 conjugate(v_Y,2)f_(2,s)
       =k tau R_c I_chi(q)
           [integral_Theta n_d(theta)t_d(theta)|Q(theta)|^2 dtheta]
               s^(2q)+O(s^(2q+1)).                     (11.7)

This includes the entire commutator, not just a selected strain term.
The leading coefficient can vanish for some nonaxial directions and
fields. No nonvanishing assertion is made in that case.

For the original AXIAL case d=+a_axis or -a_axis, it is nonzero:

    Im integral_G2 conjugate(v_Y,2)f_(2,s)
       =k tau R_c cos(alpha)sin(alpha)||Q||_2^2 I_chi(q)
               s^(2q)+O(s^(2q+1)).                     (11.8)

Both allowed angles have cos(alpha)sin(alpha)!=0. The sign is fixed
by the actual tau and angle; it is not chosen after the field. The
self term alone is much smaller:

    Im integral_G2 conjugate(w_(2,s))f_(2,s)=O(s^(2q+4)), (11.9)

as follows from the second line of (10.3), h=O(rho^4),
J_q.Z_T=O(rho^(2q)), and c_Z=O(rho). Thus replacing the full pair
conjugate(v+w)f by conjugate(w)f loses its leading actual source cost.

## 12. A genuine scale comparison with the actual cap and pressure

For axial incidence the full mixed cost in (11.8) is of CAP order,
not wall-pressure order. Denote it by I_full(s), and set
J_chi(q)=integral_(1/2)^1 chi(t)t^(2q+2)dt. The accepted actual cap
asymptotic and (7.6), with ||Q||^2=q^2||A_0||^2, imply

    I_full(s)/(k C(s))
       -> [2 tau q cos(alpha)sin(alpha)/(a_sigma ell_0)] I_chi(q),

    s^3 |I_full(s)|/P_chi(s)
       -> [k|cos(alpha)sin(alpha)|/(3|D_geo|)]
                                      I_chi(q)/J_chi(q)>0. (12.1)

In particular neither an O(P_chi) nor an O(s P_chi) estimate of this
full mixed forcing follows from the collar data: under the matching
hypothesis its exact asymptotic has the larger order s^(2q). The
small self term (11.9), or the accepted small rotational cap torque,
does not pay (11.8). The distinction uses the ORIGINAL source-matched
derivative and its -ik term. It would disappear incorrectly if that
term or the cross term were suppressed.

This is a substantive evaluated limitation of this specified geometric
adjoint. It is not an example of an existing nonunique physical pair,
and it does not refute every source-dependent anisotropic estimate.
The nonzero full resonant projection in (7.2) and the equal-and-opposite
common-fluid pairing in (10.5) remain in force. For the full finite
deformation load, (4.3) is still the first independent bound needed.
No inequality with a proved factor theta<1 has been produced.

## 13. Angular localization makes the full cost nonzero for every fixed d

The possible zero leading coefficient in (11.7) is removable by a
different geometric test, without changing the field or its coefficients.
This does not optimize the value of L. Let

    z_d(theta)=n_d(theta)t_d(theta).

Neither n_d nor t_d is the zero trigonometric polynomial: because both
sin(alpha) and cos(alpha) are nonzero, such an identity would force
both the axial and transverse components of the unit vector d to
vanish. Thus z_d is a nonzero real trigonometric polynomial and has
only finitely many zeros on Theta. The nonzero smooth function Q has
an open set on which |Q|>0. Choose a compact interval inside that set
on which z_d has one nonzero sign, and choose a nonnegative smooth
psi supported there, not identically zero. This choice concerns only
a test applied to the already fixed source-selected field. Equivalently
one can try angular patches of the two geometric sign sets and retain
one which meets the actual nonzero leading trace.

Now choose the compact field Z_(s,psi) with wall value

    Z_(s,psi)|Gamma2=psi(theta)chi(rho/s)V.                (13.1)

Its angular cutoff derivatives occur in the full commutator (6.2).
There are no artificial angular boundary faces: the test is smooth,
and all Green integrals still run over complete original domains and
walls. Equations (7.1)--(10.6) hold with this Z, its normal velocity,
and its actual pressure. In particular the resonant map is still full
column rank, since the strictly positive pressure weight contains an
open original-wall patch. No free input is substituted for c_p.

Define

    Q_psi=integral_Theta psi|Q|^2>0,
    Z_psi=integral_Theta psi z_d|Q|^2 !=0,
    I_full,psi(s)=Im integral_G2 conjugate(D_(d+Z_(s,psi))U_2)
                                           [L,D_Z_(s,psi)]U_2.

Multiplication by psi does not create a leading theta component of
Z itself. The exact boundary calculation and (11.3)--(11.6) yield

    I_full,psi(s)=k tau R_c I_chi(q) Z_psi s^(2q)
                                          +O(s^(2q+1)),
    P_chi,psi(s)=3|D_geo|R_c J_chi(q) Q_psi s^(2q+3)
                                          +O(s^(2q+4)). (13.2)

Both leading coefficients in absolute value are strictly positive.
Consequently, for EVERY original d, this particular source-preserving
geometric test has the genuine full-cost comparison

    s^3 |I_full,psi(s)|/P_chi,psi(s)
       -> [k/(3|D_geo|)] [I_chi(q)/J_chi(q)]
                                             |Z_psi|/Q_psi >0. (13.3)

Its ratio to the ORIGINAL complete cap has the nonzero limit

    I_full,psi(s)/(k C(s))
       -> [2 tau I_chi(q) Z_psi]
                      /[a_sigma q ell_0||A_0||_2^2].     (13.4)

These are signed and absolute evaluations on c_p. All remaining walls
are unchanged by the supported test; their original phase current is
still present in (10.6). The O_1 cost is the negative of this full G_2
cost and the complete G_1 cost is zero, as in (10.5). No equality of
the original fields in hidden fluid is needed for that support-local
statement, and the full hidden-fluid mass remains in (7.3).

This extends the axial diagnostic to every fixed incidence. It gives
no global sign improvement: the tested deformation precisely transfers
this cap-scale cost between the wall expression and its commutator.
In particular smallness of the self correction (11.9) does not imply
smallness of the actual source-paired correction. An adjoint construction
which aims at (0.1) must absorb this cross term along with every filled
resonant component, or establish a different independent full-load
comparison. The desired estimate (4.3) remains unproved.

## 14. A different anisotropic test removes the large gauge term

The preceding cap-order cost is not an impossibility theorem for
non-scalar vectors. Here is a second concrete realization which removes
that term and pays its remaining full load explicitly. It introduces
no extra incidence or geometry hypothesis.

On the same whole-circle wall annulus put

    h_0=chi(rho/s)(V.nu_2)>=0,
    Z_perp|Gamma2=h_0[nu_2-(d.nu_2)d].                   (14.1)

Extend nu_2 to a smooth unit normal field in T_s, extend h_0 with a
normal cutoff, and use the same formula there. This gives a real
compactly supported Z_perp with Z_perp.d=0 EVERYWHERE. Thus

    w_perp=Z_perp.grad U,
    f_perp=Lw_perp
       =2(partial_i Z_perp^l)partial_i partial_l U
                                     +(Delta Z_perp^l)partial_l U,
    D_(d+Z_perp)p=0.                                    (14.2)

The absence of the two gauge-forcing terms here is derived from
Z_perp.d=0, not assumed. The full strain and Laplacian cutoffs in
(14.2) remain. On Gamma_2, with delta=d.nu_2,

    h_perp=Z_perp.nu_2=h_0(1-delta^2)>=0,
    (Z_perp)_T=-h_0 delta d_T,
    P_perp(s)=integral_Gamma2 h_0(1-delta^2)|q_2|^2>0.    (14.3)

There is no division by 1-delta^2. Its possible zeros and all zero
normal modes are retained. The leading coefficient of this pressure
is positive, because 1-n_d(theta)^2 is not identically zero and has
only finitely many zeros unless it is a positive constant. It cannot
vanish on the nonempty open set where Q is nonzero.

The exact geometric-forcing formulas in Sections 7--10 apply with
this new h and Z. In particular its full resonant moment is
-integral h_perp r_l^fill r_(2,a), and the lower norm bound is
P_perp/||U_1||_L2(O1). For the FULL source pairing, direct substitution
in (10.4)--(10.5) now gives

    I_perp(s):=Im integral_G2 conjugate(v+w_perp)f_perp
      =k P_perp(s)
        -integral_Gamma2 h_0(1-2delta^2) J_q.d_T
        +integral_Gamma2 h_0^2 delta(1-delta^2)J_q.d_T.    (14.4)

This is the complete forcing on the actual source, with the original
-ikU in v retained. Even though the added operator has no gauge term,
the mixed original-source contribution k P_perp is still present.

The leading angular current needed to estimate the two remaining
integrals has an accepted justification. Fact 24e75b775030b033 places
the actual analytic germ in the full two-wall kernel with its real
physical lower jets. At the least degree q there are no older
amplitudes or older forcing. Thus the exact leading row in fact
652aba28e912217b, equation (11), gives

    A_0''+mu(q)^2 A_0=0,
    Q''+mu(q)^2 Q=0,
    Im(conjugate(Q)Q')=j_0, a real constant.              (14.5)

All hypotheses of that exact first-wall/second-wall reduction are
those already printed in Section 1: no new analytic germ, angle,
origin or independent seed is assumed. Its lower-triangular old
source is zero at the actual LEAST occupied degree; later kernels
are unaffected. Multiplying the leading coefficient by the fixed
real factor relating Q to A_0 preserves this real ODE. The last
assertion in (14.5) also follows directly by differentiating the
imaginary Wronskian and using the real coefficient mu(q)^2.

Write d_theta(theta)=d.e_theta(theta)=d_r'(theta). The full surface
metric and (11.3)--(11.4) give

    J_q.d_T=(d_theta/R_c)j_0 rho^(2q-2)+O(rho^(2q-1)).    (14.6)

Indeed the contravariant theta component of d_T is d_theta/H plus
O(rho^5), and its radial component is bounded; the radial imaginary
current has the better order in (11.4). The leading coefficient of
the first current integral in (14.4) is therefore proportional to

    j_0 integral_Theta [1-2n_d(theta)^2]d_r'(theta)dtheta=0. (14.7)

The integrand is the theta derivative of a polynomial in d_r, since
n_d=sin(alpha)d_r+cos(alpha)d_a. This is a COMPLETE-circle cancellation,
not a short-arc estimate or an assumed zero phase current. The actual
j_0 may be nonzero. Expanding one more remainder order in the smooth
geometry gives

    integral h_0(1-2delta^2)J_q.d_T=O(s^(2q+4)),
    integral h_0^2 delta(1-delta^2)J_q.d_T=O(s^(2q+7)).    (14.8)

No coefficient of these signed remainders is claimed to vanish.

Let Q_perp=integral_Theta(1-n_d^2)|Q|^2>0. Then

    P_perp(s)=3|D_geo|R_c J_chi(q)Q_perp s^(2q+3)
                                         +O(s^(2q+4)),
    I_perp(s)=kP_perp(s)+O(s^(2q+4)),
    I_perp(s)/(kP_perp(s)) -> 1.                         (14.9)

Thus this second anisotropic construction succeeds in reducing the
full mixed cost from cap order to pressure order for EVERY fixed d.
It reaches the coefficient ONE. It supplies no strictly smaller
coefficient, and the O(s) relative error in (14.9) has no proved sign.
In particular a fixed positive proportional gain is not produced by
this leading estimate. The complete G_1 forcing cost is again zero,
while its filled and common-fluid pieces are opposite; the same full
load L is represented in both own exteriors throughout.

## 15. Minimal resonant repair and the first remaining signed estimate

For either compact geometric test let f denote its forcing on O_1,
and Pi the projection onto ALL of E_1^fill. The spectral Dirichlet
alternative gives a precise version of the failed zero-wall repair:

    Lz=f-r, z in H_0^1(O_1), is solvable iff Pi r=Pi f.

To justify sufficiency, use the complete orthonormal Dirichlet
eigenbasis of the bounded open set O_1. On the complement of the
finite eigenspace at k^2, divide by k^2-lambda_l; the remaining
eigenvalues have positive distance from k^2. The weak Dirichlet
solution converges in its form domain. The entire eigenspace remains
as arbitrary homogeneous amplitudes. Necessity is the test against
every mode, as in (7.1).

Consequently the smallest L^2(O_1) norm of a source correction r is

    min ||r||_L2(O1)=||Pi f||_L2(O1)
        >=P_test(s)/||U_1||_L2(O1)>0,                    (15.1)

attained by r=Pi f. Here P_test is P_chi, P_chi,psi or P_perp for the
specified test. This is an evaluated source cost with actual pressure,
not an arbitrary inverse-Gram constant. Removing the full eigenmode
forcing changes that adjoint equation by at least this
amount, and all matching wall/interface data must change consistently.

The two tested realizations now give different concrete information:
the radial geometric test carries a nonzero cap-order mixed load
(13.2), while the incident-orthogonal test reduces it to a pressure
load whose leading coefficient is exactly one (14.9). Neither pays
the entire negative budget N_j in (4.1). In the second realization
the first remaining signed term is explicitly

    I_perp-kP_perp
      =-integral_Gamma2 h_0(1-2delta^2)J_q.d_T
        +integral_Gamma2 h_0^2 delta(1-delta^2)J_q.d_T.    (15.2)

It must be controlled together with the unchanged original full-wall
current and the full remainder outside this patch. A sign for (15.2)
alone is not asserted to establish (0.1). The attempted global
negative-part route still needs (4.3) on the actual c_p. These are
specific surviving integrals, not a claim that an unknown sign ends
the authorized research. All new calculations remain author-unverified.

## 16. The first signed correction for the perpendicular test

The O(s) error in (14.9) can be evaluated one order further without
dropping an actual later kernel. Let m=mu(q), and define the real number

    C_0=k^2+(1/4-m^2)/R_c^2.

Equation (11.1), (14.5), and the zero degree-(q+1) coefficient show
that the degree-(q+2) coefficient of f=H^(1/2)U solves

    partial_phi^2 f_2+(q+2)^2 f_2=-C_0 sqrt(R_c)A_0 sin(qphi).

Both limiting wall values are zero at this order. Since q+2 is not
divisible by 3, the homogeneous two-endpoint problem has no kernel.
The complete coefficient is therefore

    f_2=-[C_0/(4(q+1))]sqrt(R_c)A_0 sin(qphi).

The wall trace improves to

    q_2=rho^(q-1)Q(theta)[1+a_0 rho+b_0 rho^2]
                                     +O(rho^(q+2)),
    b_0=3cos(beta_0)^2/(8R_c^2)-C_0/(4(q+1)) in R,
    Im(conjugate(q_2)partial_rho q_2)=O(rho^(2q)),
    Im(conjugate(q_2)partial_theta q_2)
       =j_0 rho^(2q-2)[1+2a_0 rho]+O(rho^(2q)).          (16.1)

The error may contain the next independent actual kernel at degree
q+3, as well as the complete forced terms. None has been set to zero.

There is a useful exact geometric cancellation in the angular current
integral of (14.4). Let d_T^theta denote its coefficient on the
coordinate vector tangent to theta on the second wall. The full
normal and area formulas give

    h_0 dS_2=-tau chi lambda^2 H rho^2 beta_rho d rho dtheta,
    d_T^theta=d_theta/H+O(rho^5),
    beta_rho=3tau D_geo rho^2+4g(theta)rho^3+O(rho^5).

Consequently the H factors cancel before expanding. The leading
angular current is the derivative integral (14.7); the next term
from a_0 is a constant multiple of the same zero integral. The radial
current first contributes O(s^(2q+5)) by (16.1). Only the displayed
g term can contribute at order s^(2q+4). Put

    K_chi(q)=integral_(1/2)^1 chi(t)t^(2q+3)dt>0,
    G_d=integral_Theta g(theta)[1-2n_d(theta)^2]d_r'(theta)dtheta.

The ENTIRE first signed correction is

    I_perp(s)-kP_perp(s)
       =4tau j_0 K_chi(q)G_d s^(2q+4)+O(s^(2q+5)).        (16.2)

The quadratic-current term in (14.4) has still higher order and remains
in the remainder. This is an expansion of the complete integral, not
of the self term or a selected commutator summand.

It is possible to evaluate G_d with the ORIGINAL direction. Put
u=d.e_x, v=d.e_y, t=d.a_axis, so u^2+v^2+t^2=1; these are components
of the same fixed unit vector, not new illuminations. Integration by
parts with g=epsilon cos(r theta) uses the polynomial

    P(x)=(1-2cos(alpha)^2 t^2)x
          -2sin(alpha)cos(alpha)t x^2
          -(2/3)sin(alpha)^2 x^3,
    [1-2n_d^2]d_r'=partial_theta P(d_r).

Thus G_d=epsilon r integral sin(r theta)P(u cos(theta)+v sin(theta))
and exactly

    r=1: G_d=(epsilon pi/8)v(5-t^2),
    r=2: G_d=-4epsilon pi sin(alpha)cos(alpha)t u v,
    r=3: G_d=-(3epsilon pi/8)v(3u^2-v^2),
    r>=4: G_d=0.                                        (16.3)

For example the sine-one coefficient of x^3 is (3/4)(u^2+v^2)v,
the sine-two coefficient of x^2 is uv, and the sine-three coefficient
of x^3 is (3u^2v-v^3)/4. Orthogonality of distinct circle characters
then gives every line of (16.3); no numerical computation is used.

The remaining sign at this order is explicitly the product
tau j_0 G_d. The scalar j_0 is determined by the SAME c_p through
the actual leading normal trace; the source identities retrieved in
this round provide no sign for it. If this product is negative, the
specific full forcing cost is less than kP_perp for sufficiently
small s, with a gain of order sP_perp. If it is positive the cost is
greater. If it vanishes (in particular for axial d or r>=4), the next
retained actual coefficients must be considered; they have not been
declared zero. Neither case removes the complete remaining-wall
phase form in (10.6) or pays the full N_j in (4.1). A local strict gain
for this pressure cost is not an A2 estimate against Fwd.

## 17. Final scope of the mathematical advance

The full negative-part comparison (4.2) is on the actual source vector
and contains the variable strain, scalar potential, both full walls,
filled differences, hidden fluid and cap. It has not supplied the
missing upper estimate (4.3). The new geometric adjoint calculations
make a concrete part of the source comparison explicit: its entire
filled resonance has a positive pressure lower cost, and the complete
source-paired volume cost can be of cap order, of pressure order with
unit leading coefficient, and then has the signed first correction
(16.2)--(16.3). All these costs are carried by the same unchanged
physical source and their opposite interfaces remain in the proof.

The currently unproved global step is an estimate using the entire
original walls which pays the source current remaining in (10.6),
or equivalently the full negative budget in (4.3), including the
explicit resonant and mixed costs above. The computations rule out
specified omissions; they do not declare that step impossible.
No original-pair exclusion, strict Delta_p>0, or general uniqueness
has been established. No new fact has been submitted in A30.
