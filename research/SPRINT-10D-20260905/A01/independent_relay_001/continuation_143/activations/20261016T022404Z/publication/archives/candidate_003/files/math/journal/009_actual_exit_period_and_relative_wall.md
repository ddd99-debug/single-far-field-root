# Actual exit period and the resulting relative-wall restriction

AUTHOR_RESEARCH, not independently reviewed. Packets 001 and 002 and
journals 001-008 retain their old bytes. This continues the local transport
in journals 007-008; it does not import a theorem about global source cycles.
The coordinator's COORDINATOR_RAMIFIED_SOURCE_FORM_005.md was read in full
and its proposed ramified primitive is checked below on the SAME actual
density. No new verifier or helper is launched.

## 1. Keep the actual full Green form

Put Omega=dv1 wedge dv2 wedge dv3. For any actual holomorphic Helmholtz
germ w(v) and a compatible rooted kernel Phi_sigma(y-v), define the source
two-form

    alpha_sigma[w] = i_(w grad_v Phi_sigma - Phi_sigma grad_v w) Omega.

Off the kernel divisor,

    d_v alpha_sigma[w]
       =(w Delta_v Phi_sigma-Phi_sigma Delta_v w) Omega=0.       (EP1)

On an oriented parametrized surface V(s,t), its pullback is exactly

    [w(V) grad_v Phi_sigma.n - Phi_sigma grad_v w(V).n] ds wedge dt,
    n=V_s cross V_t.                                          (EP2)

This formula is required for an AMBIENT deformation: the moved trace w(V)
is generally nonzero. The two terms cannot then be discarded separately.
For the scattered field at a real sound-soft wall, w=u-p and u=0 give

    alpha_+[u-p]|_Gamma
       =[-p partial_nu Phi_+ - Phi_+ gamma
                              +Phi_+ partial_nu p] dS.         (EP3)

This has exactly the signs of packet 002's full physical representation.
The entire plane compensation is integral alpha_+[p]=0 on the exterior
physical branch. The incoming/reflected formula has the same orientation.

At the visible regular patch of journals 007-008, actual u_K is holomorphic
in a paid ambient ball, and the complex surface V is its ZERO surface:
u_K(V)=0 by the identity theorem in TWO independent source parameters.
The same is true of u_K^sharp(V). Consequently the total-field source form
on THIS complex surface reduces legitimately to

    V^*alpha_+[u_K]=-Phi_+(y-V) G(s,t) ds wedge dt,
    G=grad u_K(V).(V_s cross V_t),                             (EP4)

with the ACTUAL continued density G. The cutoff used to move a chain is
not inserted into G. All chart determinants and orientations are retained.

## 2. A fixed-exit product chart, and the exact primitive

Fix a nonincident exit target y_b. Suppose both the transported patch and
the original real patch lie in one of the paid source coordinate regions

    (xi,t) -> V(Psi(xi,t),t),
    q_(V(Psi(xi,t),t))(y_b)=xi,
    |xi|<A, |t|<B.                                          (EP5)

Here Psi is the inverse on the SAME source chart, including xi=0, and
|q_s|>=a>0 there. All density values come from the same actual u_K germ
used in the transport. A collection of unrelated pointwise charts would
not satisfy (EP5). On the double cover xi=zeta^2, |zeta|<sqrt(A), set

    L(xi,t)=G(Psi(xi,t),t) Psi_xi(xi,t).

The full SINGLE-layer two-form is

    omega_sigma = exp(sigma i kappa zeta)/(2pi)
                              L(zeta^2,t) d zeta wedge dt.    (EP6)

The factor 2 zeta in dxi cancels the kernel denominator. This is a
holomorphic two-form on the ENTIRE product bidisk, including zeta=0.
Its explicit primitive is

    theta_sigma = [integral_0^zeta exp(sigma i kappa eta)/(2pi)
                                      L(eta^2,t) d eta] dt,
    d theta_sigma=omega_sigma.                              (EP7)

The integral is along a straight segment in the zeta disk. Holomorphy and
the derivative identity follow either by differentiating that integral or
by integrating the convergent two-variable power series term by term.
Thus this is not a homology assumption or a renamed unknown period.
If |G|<=G_max and |q_s|>=a on the paid chart, then

    |theta_sigma/dt| <= |zeta| exp(kappa |zeta|) G_max/(2pi a). (EP8)

G_max is paid by the actual reference source bound and the implicit graph
in journal 007, not by an assumed analytic norm of gamma_D. The fully
reflected actual form has G replaced by G^sharp=grad u_K^sharp(V).n;
it has the same bounds and the opposite kernel sign. It is defined before
restriction to the source surface.

For completeness, each plane term is retained too. Write

    H(xi,t)=p(V(Psi(xi,t),t))
                 (V(Psi(xi,t),t)-y_b).n(Psi(xi,t),t) Psi_xi(xi,t).

The ramified double-layer form is

    exp(sigma i kappa zeta)(sigma i kappa zeta-1)
                   H(zeta^2,t)/(2pi zeta^2) d zeta wedge dt. (EP9)

Its Laurent expansion has a pole of order two and NO residue: the product
exp(sigma i kappa zeta)(sigma i kappa zeta-1)=-1+O(zeta^2),
while H(zeta^2,t) has only even powers. After subtracting its zeta^-2 term,
the remaining coefficient is holomorphic. Integrating this coefficient
in zeta and adding the elementary primitive of zeta^-2 gives a single-valued
meromorphic primitive on the punctured product bidisk. The plane normal
single layer has (EP6)-(EP7) with its actual conormal derivative in place
of G. Hence the full plane compensation also has zero period on closed
cycles in this product region. The proof does not suppress the double layer
by asserting that an arbitrary moved source trace remains zero.

## 3. Matching lifts and RESET of the full exit germ

Let W0 be the real source parameter DISK used in journal 007, with the
transport equal to the identity on a neighborhood of its connected boundary.
At y_b suppose the full real wall is nonincident. Its real patch W0 has a
continuous square root of q because W0 is contractible. The unchanged
complement already has the root carried from the entry target, where the
whole real wall was nonincident. Choose the sign on W0 to match this root
at one boundary point. Continuity on the connected boundary then matches
it at every boundary point. Thus the original complete real source cycle
has a compatible exit root; it is not reset by an arbitrary sign choice.

Lift both the transported patch and the real patch to the double cover in
(EP5). Their boundaries agree as LIFTED oriented chains, because the
transport is fixed near the patch edge and the roots just matched there.
Their difference is therefore a closed real two-chain C. Both lifts must
lie in the single product bidisk on which (EP7) is defined. Stokes gives

    integral_C omega_+=0,
    integral_C omega_-^sharp=0.                            (EP10)

This conclusion uses an explicit primitive, not merely the statement that
the kernel divisor is smooth. It is valid even if a filling crosses
zeta=0 for the single layer, since (EP6)-(EP7) extend there. The original
patches themselves are nonincident. For the plane double layer the
meromorphic primitive is evaluated on the nonincident chain; Stokes on
the closed chain also gives zero without requiring a filling through its
pole. No jump or source orientation is lost.

The same argument holds for ALL targets in a small full complex ball about
y_b. Nonincidence of the original and transported compact chains persists;
the product inverse, its chart inclusions and its lower derivative bound
persist after a strict shrink. Roots are fixed by the above matching and
their holomorphic continuation in that target ball. Therefore (EP10)
identifies FULL exit germs, not just a value at y_b:

    continued u_D = p - S_(exit root) gamma_D,
    continued u_D^sharp = p^- - S_(opposite exponential,
                                      same exit root) bar(gamma_D). (EP11)

The unchanged source complement is exactly the same on both sides. The
incoming full-germ identification was already paid by the three-real-
dimensional isotopy and Stokes in journal 008. Together these establish
an actual entry-to-exit source law, rather than a local crossing with an
unidentified eventual branch.

## 4. Why the exit product chart is paid locally, but not globally

At the isolated visible regular first contact (y_*,v_*), journal 007 pays
a source bidisk using d=dist(v_*,Gamma_K)>0, the nonzero actual trace
a0=|gamma_D(v_*)|, the actual fixed reference norm N_K, and kappa. It pays
a1=|q_s(y_*,0,0)|>0 by real-incidence linear algebra. Choose a source box
and a full target ball where |q_s-q_s(y_*,0,0)|<=a1/4. Cauchy bounds on
the paid chart control all needed coefficient derivatives.

The holomorphic implicit contraction then gives a COMMON inverse

    s=Psi_y(xi,t), |xi|<A, |t|<B,

for every y in a smaller target ball about y_*. Take A and B strictly
inside the inverse-function radii. Choose W0 still smaller, and take the
target radius and all source displacements smaller, so that BOTH the real
W0 and the transported T_y(W0) satisfy |q_y|<A/2, |t|<B/2 and stay on the
same inverse branch. The complement/transition annulus has a strictly
positive gap at y_*; preserve it by the explicit polynomial variation
bound and the implicit displacement bound, as in journal 007. These are
finite positive inequalities in paid chart derivatives and actual source
geometry. They can be achieved simultaneously by shrinking W0 first,
then the target ball, and then choosing a nonincident entry target y0
sufficiently close to y_*.

This proves that the local transport can be selected with an exit RESET
whenever a nonincident exit target is reached INSIDE THIS SAME target
ball. It does NOT prove that the quartic escape path reaches such an exit
before leaving the ball. A source-incidence pair can travel beyond the
paid patch, or persist past that target radius. Resizing the ball to include
its eventual disappearance would require new analytic/geometric bounds.

It also does not say that each already-present transverse real-cycle
intersection can be removed within an arbitrarily small source collar.
The entry is a nonincident cycle before the first contact. The entire
localized cluster is carried with that history, and a separated transition
annulus and ONE common inverse chart are essential.

## 5. Concrete relative-wall implication on the original branch

Use the exact quartic escape path QY(z), with a signed coordinate
permutation Q and an initial visible reference patch at b=Q rho e1, as
in accepted packet 002. Thus u_D and its FULL sharp germ vanish on the
two-variable complex reference-wall germ and then near the start of the
escape curve. Do not assume this visibility for an arbitrary competitor.

Suppose all real source incidences along the escape path are confined to
finitely many ordered disjoint parameter intervals [a_j,b_j]. Require:

* The entry and exit targets are nonincident and the complement of these
  intervals is nonincident.
* Each interval lies in one local target ball constructed from an isolated
  first source contact with v_j in OPEN G_K, a visible actual D patch, and
  gamma_D(v_j)!=0, as paid in journals 007-008 and section 4 above.
* Its entire target subpath, its transported source patch, and the real
  exit patch remain within that SAME paid construction. In particular no
  source chart or root is silently replaced along the interval.

Then no such equal-data competitor exists. This is a restricted
source-geometry implication, not T_Q1 and not a new hypothesis on T_Q1.

Proof: on every nonincident segment use packet 002's explicit positive
compact source gap, actual N_D bound and full-ball germ chain. At each
interval use journal 008's entry identification, the holomorphic full
local transport, and (EP11)'s exit reset. Consequently the ORIGINAL
physical germs are continued, with their actual density, all sources,
both plane terms, and two-variable initial zero identities, all the way
to the large positive tail. At the end the source cycle is again the
complete REAL Gamma_D, with one continuous root. Relative to the standard
large-z root z h0, its sign is constant on connected Gamma_D. Call it
sigma in {+1,-1}. Thus the zero identities give exactly

    p(QY(z)) = sigma S_sigma gamma_D(QY(z)),
    p^-(QY(z)) = sigma S_(-sigma) bar(gamma_D)(QY(z)).            (EP12)

The paid actual-source tail bound B_D/z from packet 002 applies to BOTH
signs. Since the original phases multiply to one, (EP12) implies

    1 <= B_D^2/z^2,

which fails for z>max(48 R_D,B_D). Interior resonances and the original
direction are unrestricted. This proof explicitly reconnects to the real
source cycle; it does not confuse local holomorphy with that reconnection.

Equivalently, under initial visibility, a distinct equal-data D cannot
have ALL its necessary incidences exhausted by finitely many such locally
paid and resetting visible clusters. At least one required cluster must
fail one of the displayed actual conditions, or the incidence set is not
covered by such a finite collection. This is stronger than the statement
that some incidence occurs, but it is deliberately not called general
uniqueness or an automatic global absence-of-period theorem.

## 6. Hostile tests and the first unproved arrow

1. Strictly nested D has no source patch in OPEN G_K. The source analyticity
   payment here does not apply to it. The radius-1/2 spherical incidence
   example in journals 005-006 therefore causes no contradiction. Its
   special all-mode continuation was a separate actual-field calculation.

2. A smooth arbitrary interior representation surface may have nonzero
   trace. In ambient deformations its full form is (EP1)-(EP2), with BOTH
   terms. The present analytic ZERO chart is paid specifically by actual
   equality on a visible wall and the nonzero normal trace. It is not
   available for an arbitrary hidden smooth two-trace surface.

3. Packet 001's nontrivial actual return is counterevidence to every
   proposed universal period-zero rule. Its complete returned real cycle
   cannot simply be treated as a closed difference in the common product
   chart of (EP5), with matching lifted boundaries and this source data.
   No claim of globally two-sheeted continuation is being made here.

4. Nonzero target chi is irrelevant to (EP5). The source differential q_s,
   the actual density domain and the common chart inclusions are separate
   inputs. Smoothness of the kernel divisor alone does not pay them.

5. A local first-contact ball usually need not contain a later nonincident
   exit. The finite-cluster condition in section 5 is a real limitation,
   not a conclusion of the local lemma. No claim is made that all visible
   regular contacts satisfy it, or that the excluded class has been shown
   to include every geometric configuration of interest.

First open arrow: show that arbitrary required actual-source excursions,
including hidden and strictly nested ones, can be controlled beyond these
local paid charts (or derive an independent wall exclusion). The new exact
primitive pays the local EXIT period; it does not pay that global arrow.
T_Q1 and general CB remain UNRESOLVED. All new claims in this journal remain
AUTHOR_RESEARCH until a separately scoped independent response.
