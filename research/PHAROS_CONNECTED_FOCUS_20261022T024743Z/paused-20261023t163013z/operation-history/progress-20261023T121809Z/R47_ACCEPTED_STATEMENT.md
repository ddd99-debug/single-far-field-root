---
fact_id: 16b7be00bddb7233
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2a
predecessors: [be009316fe50f7a8, edce6d1507222d53, 9c6765dbbdd8695f, 428d11a65fe08077]
glossary_introduces: {}
external_refs: [{"key": "SAV10", "authors": ["Tatiana Savina"], "title": "On non-local reflection for elliptic equations of the second order in R^2 (the Dirichlet condition)", "arxiv": "1009.1262v1", "year": 2010, "cited_for": "Only the local zero-first-order reflection identity, equations 3.2-3.3, with definitions 2.6-2.8 and reflected data 4.37. P2 restates the full specialization and checks applicability. All larger-domain kernel convergence, source derivatives, deck and physical gluing estimates are internal.", "grounding": "R34 fresh Matlas author/mechanism query returned irrelevant theorems; no returned theorem used. Exact official arXiv abstract and v1 PDF opened; submission history lists only v1, 7 September 2010. Preserved primary text lines 1-1065 read continuously, including the complete definitions, Theorem 3.1 and section 4 proof. No global-singularity sentence used.", "paper_id": "1009.1262v1", "primary_url": "https://arxiv.org/abs/1009.1262v1", "theorem_id": "Theorem 3.1"}]
---

## statement
# Actual cavity access obstructs the complete bare trace target

execution_backend: PHAROS. Worker stage11r2a, continuation R34.
One whole consumer of the complete R47 construction, prepared for the
sole authorized native review. The original author source remains frozen.
Every mathematical conclusion and limitation of that source is retained.
All new-depth arguments are internal to the proof. Native b0d83d237e1e7fff
only reaches 237/(50k) and is context, not a carrying predecessor here.
No acceptance, coupled-wall obstruction, trajectory or original CB endpoint
is asserted by this pre-submission status.

Fix k>0 and d in S² before choosing any material. Use only
p(x)=exp(ik d·x), with coefficient one. Choose an orthonormal frame
(e1,e2,e3) with e3=d, and write x_j=x·e_j. Put

 rho(x)=sqrt(x1²+x2²), R0=32/k, x0=R0 e1,
 r(x)=sqrt((rho(x)-R0)²+x3²), C_b={r<b}, G_b={r>b},
 B=C_(8/k), Sigma=boundary B, K_*=B_(4/k)(x0).

The notation G_b is the whole complement of the closed solid torus C_b.
Let U_B=p+s_B be the actual sound-soft field on G_(8/k), with the
complete FF4 convention
s_B(R omega)=exp(ikR)F_B(omega)/(4pi R)+O(R^-2).
A legal CB material D is a nonempty bounded path-connected open set with
compact connected embedded one-sided C-infinity complete boundary Gamma
and connected own exterior G_D=R³\closure D. Assume closure D is compactly
contained in B. Let U_D=p+s_D be its actual complete sound-soft field.

For an integer s>=4 let E_D^+ be the complete outgoing exterior Dirichlet
solver, let

 A_s:H^s(Gamma;C)->C-infinity(Sigma;C), A_s g=Tr_Sigma E_D^+g,
 T=Tr_Sigma U_D, Y_s=A_s H^s(Gamma;C).

No rotation or angular averaging is applied to the physical observer.
For an outgoing field w with complete FF4 F_w, the master norm is
||Obs(w)||_X²=||w||_H²({50/k<|x|<52/k})²+||F_w||_H²(S²)².
Every Cartesian multiindex of order at most two occurs once in the
volume norm. The sphere norm uses the function, covariant gradient
and covariant Hessian with ordinary sphere area. Y_plus uses
46/k<|x|<54/k with the same full FF4 norm.

## The single consumer proposition

1. The actual original field has a unique single-valued real-analytic
continuation W_3 to ALL G_(3/k), equal to U_B on ALL G_(8/k). It has
the original Cauchy data on Sigma and the original incident plane and
outgoing scattered field. Its Cartesian derivatives of each fixed order
are bounded on every compact subset of G_(3/k). This continuation is
constructed internally using the full reflected kernels and the local
Savina formula, including its nonlocal integral.

2. Suppose K_* is contained in G_D. Let Q_D be the connected component
of G_D intersect G_(3/k) that contains G_(8/k). The following actual
access condition is sufficient:

                 Q_D intersect K_* is nonempty.                 (ACC)

Then NO single-valued locally H¹ solution H of (Delta+k²)H=0 on ALL
G_D can agree with U_B on ALL G_(8/k). No boundary condition on Gamma
is imposed in this nonexistence assertion. Consequently

                 T notin Y_s and -T notin Y_s,   every s>=4.     (NR)

In particular an equal-full-FF4 actual field U_D is impossible for
such a geometry. The substantive range assertion is stronger: even
an arbitrary complete inner trace cannot provide the continuation.

3. Conditions K_* subset G_D and (ACC) can be met by an independently
chosen INITIAL be009 construction, while retaining its complete finite
source, positive full three-column Gram, linked original-plane load,
all three cavity modes, all six real tuning equations, protected actual
polar conormal-zero charts, and arbitrary prescribed positive seed
accuracy. This is not a modification of the already frozen first-H
instance ac6edaca56e3ddfa or an assertion about its routes.

More precisely, let epsilon_B>0 be the native inward analytic collar
width, delta=min(epsilon_B/4,1/(2k)), and C=C_(8/k-delta), retaining
the old matched collar from be009316fe50f7a8. Use the same degree-one
reference cavity K0=B_(z1/k)(x0), where z1 is the first positive zero
of spherical j1.

The accuracy quantifier in item 3 is: for every epsilon_seed>0 choose
one finite design, followed by h_initial>0, so that every selected
0<h<h_initial has all the stated properties and
||U_Dh-W_old||_N<epsilon_seed. Here W_old is the native matched field
on G_C. Define K_obs={dist(x,Sigma)<=delta/4}; take the native fixed
eta>0 for the full separated Poisson kernel, O_eta={z in C³:
dist(z,K_obs)<eta}, and, for an outgoing difference w,
||w||_Yold=max(sup_O_eta|w|,||F_w||_C0(S²)),
||w||_N=max(||w||_Yold,||Obs(w)||_Y_plus).
These observation domains precede the finite design. The finite design,
its constants and h_initial may depend on epsilon_seed; no uniform
positive residual floor or infinite-iteration budget is asserted.

At the INITIAL finite quadrature stage reserve

 y_*=(R0+8/k-delta)e1,   a_*=lambda_* e1, lambda_*>0,
 gamma_*={x0+t e1: z1/k<=t<=8/k-delta}.                 (RAD)

Choose lambda_* sufficiently small, independently of h, after an
accurate finite quadrature. It is one additional finite row and channel
chosen BEFORE the initial design is frozen; it is not a new cavity,
mode, incident field, or post-freeze control. Perturb all other finite
rows by arbitrarily small amounts to make their directions distinct
and different from e1 and the two polar directions. Choose the original
protected six-control patch disjoint from these mouths and polar charts,
and its radial support outside the closed ball K_*. Route every other
channel disjointly around the fixed segment gamma_*, using the original
normal-end and clearance requirements. P.md verifies that these choices
are possible and retain all original source margins.

After this entire finite design is fixed, choose one strictly positive
h satisfying the native realization, six-root, field-error, conormal-chart
and geometric inequalities. The physical channels have the original
radii ell_p h(1+beta_p h)/k, with beta_p determined by the actual row
and route length, and the original h²/(100k) rounding. The controls
are identity near gamma_* and K_*. Then the actual complete fluid
contains K_* and the complete radial path x0+t e1 for t>=7/(2k).
This path lies in G_(3/k) and reaches G_(8/k); hence (ACC) is paid on
the same physical branch. Conclusions (NR) apply at each such chosen
positive h, including choices with arbitrarily small full seed error.

4. Connected G_D alone does not imply (ACC), even within the allowed
initial route geometry. P.md gives disjoint routes for which every
cavity-to-housing channel has a transverse cut entirely in {r<3/k},
away from the cavity and all other channels. For sufficiently small
positive h these cuts separate K_* from G_(8/k) in G_D intersect
G_(3/k). This geometric countertest does not prove that H exists for
those routes, or that (NR) fails there. It explains exactly why the
radial access choice is not silently imposed on older frozen designs.

## Scope

This is an actual bare-target/range obstruction for the stated geometry,
with a checkable sufficient criterion for other fixed geometries. It
does not identify a physical singularity at a named point or core circle.
The circular gauge pole is never used as a physical singularity.
It does not exclude cancellation by an outer trace, a physical two-wall
q_B derivative control, other analytic control domains, all torus
competitors, the accepted first-H result, or renewal architectures.
No migration of the frozen H geometry, uniform residual lower bound,
cost-optimal inverse, original CB counterexample, or general uniqueness
theorem is claimed.

Native predecessors used at exact scopes: be009316fe50f7a8 (original
torus, cavity, matched collar and fixed housing/source data),
edce6d1507222d53 (complete source, uniqueness and analytic continuation
inputs), 9c6765dbbdd8695f (complete fixed outgoing solver/regularity),
and 428d11a65fe08077 (the supplied constant-path finite-row/route
realization with its complete complement and three-mode source law).
R45's target equivalence is reproved internally; R46 is not a premise.

Essential external result: Tatiana Savina, arXiv:1009.1262v1 (2010),
Theorem 3.1, only its local zero-first-order reflection formula. The
definitions, full specialization, source and applicability are in P2.
All global convergence, depth, branch, overlap and access arguments
are internal to this consumer.

