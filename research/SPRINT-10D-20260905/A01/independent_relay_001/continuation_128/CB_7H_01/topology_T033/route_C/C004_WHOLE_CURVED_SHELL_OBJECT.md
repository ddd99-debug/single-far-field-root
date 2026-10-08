# C004 — whole positive-thickness curved-shell object and same-p closure

AUTHOR_RESEARCH / CHECKPOINT. J033 strict-nesting test subclass. This gives
an entire lawful CB geometry for the variable-curvature mechanism, rather
than leaving caps, roots or a remote return unspecified. It is not a solution
of the full-CB target or a claimed new general layer characterization.

## Exact finite geometry

Choose orthonormal e_1,e_2,d. Begin with the closed noncircular planar curve

    gamma_0(t)=5 cos(t)e_1+4 sin(t)e_2,  t mod 2pi.

Reparametrize by arclength s. Let n_0 be its inward unit normal in the plane,
b=d, and let tau_0 be ANY fixed positive tubular embedding radius: the map
X_0(s,y)=gamma_0(s)+y_1 n_0(s)+y_2 d is an embedding for |y|<tau_0 with
1-kappa_0(s)y_1>0. Such a positive radius exists: local invertibility follows
from the nonzero tangent and bounded curvature; compactness and separation
of pairs of curve points outside a small diagonal give a uniform injective
radius. Choosing tau_0 smaller preserves both properties.

Set R=1+100/(k tau_0), gamma=R gamma_0, tau=R tau_0. Its arclength period
is L=R L_0, and kappa(s)=kappa_0(s/R)/R is genuinely nonconstant. Define

    Omega_1={y_1^2+y_2^2<(tau/16)^2},
    Omega_2={y_1^2/(tau/4)^2+y_2^2/(tau/5)^2<1},
    D_j={gamma(s)+y_1 n(s)+y_2 d : s mod L, y in Omega_j}.

Both cross sections lie strictly within the embedded tubular neighborhood.
Their closures have positive separation, since min(tau/4,tau/5)>tau/16.
The materials are nonempty bounded smooth connected solid tori, with whole
boundary S^1 x S^1 and connected own exteriors. Boundary connectivity implies
exterior connectivity here by the collar Mayer--Vietoris calculation given
in the fully read C096 proof, Component1 Lemma2.1. This imports that explicit
topological argument, not the old verdict. The positive transverse gap gives
D_1 strictly inside D_2 and an explicit non-diagonal region. No shared wall,
connector, cap, corner rounding, zero-thickness limit or unknown remote body
occurs. These are CB, not SC.

The physical structure under exploration is variable longitudinal curvature
and a nonhomothetic annular section, not retuning a circular torus radius.
Its exact infinite mode coupling was derived in C003. This fixed family
is a lawful test; neither a shell resonance nor a physical matching root is
asserted at the displayed parameter values. Broader shape variations must
retain the complete equations below.

## Whole shell equation

Put Omega=Omega_2 minus closure(Omega_1), h=1-kappa(s)y_1 and
X(s,y)=gamma(s)+y_1 n(s)+y_2 d. The entire shell is X(S^1_L x Omega).
Any matching field f there satisfies

    partial_s(h^-1 partial_s f)+div_y(h grad_y f)+k^2 h f=0,
    f=0 on BOTH components of partial Omega,
    f(L,y)=f(0,y), (h^-1 partial_s f)(L,y)=(h^-1 partial_s f)(0,y).       (5)

The transverse basis is the ENTIRE Dirichlet basis on this annulus. The exact
system f'=(I-kappa Y)v, v'=(Lambda-k^2-kappa K)f from C003 applies with
periodic closure. This is a bounded-domain elliptic eigenproblem, not a
well-posed arbitrary Cauchy evolution. All resonant multiplicities and all
transverse modes are retained. No endpoint feed is independent.

Because the binormal is the original d, the unchanged physical incident field
has the particularly simple pulled-back value

    p(X(s,y))=exp(ik y_2).                                  (6)

This is an exact geometric identity with coefficient one, not a tunable
phase or a different incident wave. Nonconstant curvature changes the actual
outgoing field, both actual normal sources and every spectral projection.

## Two sources and mathematical layers from the SAME f

For any complex solution f of (5), define q_1 on the inner wall by its
normal derivative into the shell; define q_2 on the outer wall by its normal
derivative out of the shell. The inner shell outward derivative is -q_1.
These are initially candidate densities, not yet physical q's. The normal
is the planar cross-section normal expressed in n(s),d, and the true wall
measure is h(s,eta) ds dl(eta). Define the two mathematical layers

    H_j(x)= integral_0^L integral_partialOmega_j
           Phi(x-X(s,eta)) q_j(s,eta) h(s,eta) dl(eta) ds,
    Phi(x-y)=exp(ik|x-y|)/(4pi|x-y|).

All surface factors and full modes are present. Layers may be evaluated in
material because they are explicitly mathematical source fields; no unknown
physical U_j is read in its opponent's solid.

Green's formula for the zero-Dirichlet f gives exactly

    H_2-H_1=f in the shell,
    H_2-H_1=0 in D_1 and in the exterior of closure(D_2).     (7)

To check the sign, the shell outward source is q_2 on its outer wall and
-q_1 on its inner wall, and the fundamental solution satisfies
(Delta+k^2)Phi=-delta. Thus f is the single layer of its outward derivative.
Formula (7) also follows by distributional zero extension of f; its jumps
are retained, not erased. There is no claim that the zero extension is a
source-free physical field.

## First nonautomatic equation: exact plane synthesis inside the inner material

The physically decisive condition is

    H_1[f](x)=p(x) for EVERY x in D_1.                     (8)

It is not replaced by a finite sample, finite set of moments or an exterior
norm. Given (5), (8) is sufficient as well as necessary for this exact nested
pair to have equal data. Here is the complete sufficiency check.

By (7), H_2=p on D_1. H_2-p solves Helmholtz on the entire connected D_2,
since its source lies only on partial D_2. Analytic continuation gives
H_2=p on all D_2. Define U_j=p-H_j on its OWN G_j. It solves Helmholtz
there, its entire boundary value is zero by layer continuity, and -H_j is
outgoing. Exterior uniqueness identifies U_j as the actual whole original-p
field. The normal jump (partial_nu H_j)_outside-(partial_nu H_j)_inside=-q_j
then gives partial_nu U_j=q_j. Hence the candidate densities become the
actual physical densities only after (8) is paid. Finally (7) gives U_1=U_2
in the entire G_2 and therefore equality of all complex far-field angles.
In the shell U_1=p-H_1=H_2-H_1=f, so the field and BOTH normal traces agree.

Conversely actual equality first gives U_1=U_2 in G_2 by all-mode Rellich;
the restriction of U_1 to the shell gives (5), its normal derivatives give
the two actual q_j, and the actual Green representation supplies (8).
No hidden common-fluid component exists in this strictly nested specialization.
This is not a reduction of nonnested CB, where such components must be kept.

## What the variable-curvature input does and does not establish

Curvature introduces exact off-diagonal operators Y,K with infinite columns;
there is no invariant finite straight-channel feed. It therefore escapes the
specific differential annihilator in C002. But (5) alone only selects a
finite-dimensional complete shell eigenspace at k^2. The outgoing layer image
of this eigenspace must contain the PARTICULAR entire plane in (8), and
curvature cannot be varied independently of this image. That containment,
including its geometry/tail costs, is the first unpaid arrow. No inverse,
near-root, nonlinear correction, or matching coefficients have been assumed.

Next direct attack: the reflection symmetry of this explicit whole geometry
imposes simultaneous even/odd physical conditions; C005 checks their actual
multiplicity cost rather than presuming a scalar or double resonance enough.
