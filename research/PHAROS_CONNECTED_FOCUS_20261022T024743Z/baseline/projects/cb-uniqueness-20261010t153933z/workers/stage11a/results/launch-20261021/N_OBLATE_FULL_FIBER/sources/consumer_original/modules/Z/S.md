# Uniform outgoing inverses near a zero-volume core, and an original-source consumer

Worker stage11r2b, continuation round25. Execution backend: PHAROS.
Status: **AUTHOR_UNVERIFIED**. One integrated author theorem and proof;
no fact_submit is authorized or made. This is not the general CB theorem.

## Fixed spaces, geometry, and physical normalization

Fix k>0 and radii 0<r<L. Write D_t={x in R^3:|x|<t},
S_L=partial D_L, and N_epsilon(K)={x:dist(x,K)<epsilon}.
Let K be a nonempty compact subset of D_r such that |K|=0 in
three-dimensional Lebesgue measure and G_K=R^3\K is connected.
No assumption on the Newtonian capacity or regularity of K is made.
The empty K case has no nonempty confined obstacles and is vacuous.

An admissible obstacle B is a nonempty bounded open set with complete
compact embedded one-sided C-infinity boundary and connected complete
exterior G_B=R^3\closure(B). Its material or boundary may have more
than one component. A legal CB obstacle additionally has path-connected
material and connected complete boundary. The inverse assertion below
holds on the larger admissible class.

All spaces are complex. Put

    H=H^1(D_L),
    ||v||_H^2=integral_D_L (|v|^2+|grad v|^2),
    V_B={v in H:v=0 almost everywhere on B},

where closure(B) is contained in D_r. The space V_B has the norm
inherited from H. It is exactly the isometric material-zero extension
of H^1(D_L\closure(B)) with zero trace on the ENTIRE inner wall;
the outer-sphere trace is free. V_B' denotes the continuous anti-dual,
with norm sup_{v in V_B, ||v||_H=1}|ell(v)|. Let gamma be the trace on S_L.

Let T_k:H^(1/2)(S_L)->H^(-1/2)(S_L) be the full exterior outgoing
Dirichlet-to-Neumann operator. With an orthonormal basis of spherical
harmonics e_lm in L^2(S_L), l>=0 and -l<=m<=l, its multipliers are

    t_l=k h_l^(1)'(kL)/h_l^(1)(kL),

where h_l^(1) is the spherical outgoing Hankel function. No degree,
multiplicity, resonance, or kernel is removed. The sphere normal is
the increasing radial direction. Pairings are linear in the first
entry and conjugate-linear in the second. Set

    a(u,v)=integral_D_L (grad u dot grad conjugate(v)-k^2 u conjugate(v))
           -<T_k gamma u,gamma v>,
    (A_B u)(v)=a(u,v),   u,v in V_B.

For the physical statements, fix one real unit direction d and retain
the coefficient-one plane p(x)=exp(ik d dot x). For each admissible B,
U_B=p+s_B is its actual sound-soft total field on ALL of G_B, with
zero whole-wall trace and outgoing scattered field s_B. Use complete
complex FF4 data:

    s_B(t theta)=exp(ikt) F_B(theta;d,k)/(4pi t)+O(t^-2).

Denote the material-zero extension of U_B by u_B, locally in H^1(R^3).
Define the single fixed ambient load

    ell_p(v)=<partial_r p-T_k gamma p,gamma v>,   v in H.

For an obstacle normal nu_B pointing out of the material into its
own fluid, the complete physical source is

    T_B=(Delta+k^2)u_B=(partial_nu_B U_B) dS_partial B.

Here H^(-1)(R^3) means the anti-dual of H^1(R^3), and distributions
use the same conjugate-test convention. This convention fixes the
positive sign of the displayed source.

## The uniform theorem

There are epsilon_0>0 and M<infinity, depending only on k,K,r,L,
with closure(N_epsilon_0(K)) contained in D_r, such that for EVERY
admissible B with closure(B) contained in N_epsilon_0(K),

    A_B:V_B -> V_B' is an isomorphism,
    ||A_B^(-1)||_{V_B' -> V_B} <= M.                         (U)

Equivalently, ||v||_H<=M ||a(v,.)||_{V_B'} for all v in V_B, and
every anti-dual load has a solution. The constants do not require B
to contain K, a two-sided Hausdorff limit, monotonicity, any prescribed
topology, uniform curvature/charts, or capacity tending to zero.
They are independent of d and of any reference obstacle or matching data.

The ACTUAL physical fields solve

    A_B u_B=ell_p|V_B,
    ||u_B||_{H^1(D_L)} <= M ||ell_p||_{H'}.                 (P)

Choose any fixed real chi in C_c^infinity(D_L) equal to one near
closure(N_epsilon_0(K)), and let C_chi be the norm of multiplication
by chi from H^1(R^3) to H^1(D_L). Then the entire original source obeys

    ||T_B||_{H^(-1)(R^3)}
       <= (1+k^2) C_chi M ||ell_p||_{H'}.                 (S)

This is an independent upper budget for each whole original-p source.
It is neither a smallness estimate nor a statement that the fields or
sources converge to one fixed capacitary-screen response. In particular,
no strong H^1 or strong H^(-1) convergence is claimed for arbitrary
confined sequences.

## Conditional known-reference consumer

Fix an actual legal CB reference A with K compactly contained in A
and closure(A) contained in D_L. Its field U_A and its data F_A use
exactly the same k,d,p and FF4 convention. Independently supply a
single-valued function H_A in H^1_loc(G_K) satisfying

    (Delta+k^2)H_A=0 on G_K,
    H_A=U_A on G_A.                                      (C1)

The equation is distributional; it makes H_A real analytic off K.
Assume, independently of unknown obstacles, that

    there is no h in H^1(D_L) with h=H_A a.e. on D_L\K.   (C2)

This is failure of ambient finite local energy through K, not failure
of square integrability of the incident plane at spatial infinity.

Then there is epsilon_A>0, chosen from the fixed data and supplied
reference information BEFORE B, such that every original legal CB B
with closure(B) contained in N_epsilon_A(K) satisfies

    F_B(.;d,k) != F_A(.;d,k).                             (C)

One may take epsilon_A<=epsilon_0 with
closure(N_epsilon_A(K)) contained in A. There is no B-dependent
response budget, chosen limiting screen, or matching-data assumption
in the forward estimate (U).

The following weaker, precisely specified continuation premise also
suffices in place of (C1)-(C2). There are a fixed open neighborhood
O of K with closure(O) contained in D_L, a connected open set
Omega contained in D_L\K with O\K contained in Omega, and a nonempty
open seed Q contained in Omega lying in a fixed outer collar outside
closure(A) and closure(N_epsilon_0(K)). A single-valued H_A in
H^1_loc(Omega) solves Helmholtz on ALL of Omega, agrees with U_A on Q,
and has no extension in H^1(O) agreeing on O\K. All these objects and
identities are supplied independently of B. No field is assumed on
unidentified or deleted fluid merely by naming a continuation domain.

## Credit and remaining application input

C043 phase032 already proves its complete positive-capacity,
zero-volume decreasing-family scattering limit, original shell mass,
binary mask, strong gradients, and both distinct nonzero H^(-1)
sources. Those results retain their original credit and scope. The
present proposed extension is the uniform inverse under one-sided
confinement with no limiting-space identification, and its consumer (C).

C142 Lemma 5.1 supplies an actual original-p continuation off the
ellipsoid's focal disk; the inspected original source does not supply
(C2). Exact ellipsoid uniqueness is already a separate historical
result. No new unconditional ellipsoid-perturbation family or general
CB uniqueness is asserted here. The prolate focal segment remains a
consistency check already covered by the earlier small-capacity consumer.
