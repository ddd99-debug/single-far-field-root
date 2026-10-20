# C153 coordinator derivation: actual source and pointwise closure

Status: AUTHOR_RESEARCH. This document is not a native acceptance.
The coordinator has contributed to this proof and cannot independently verify it.
T0 remains 2026-10-20T16:16:47Z.

## 1. What is new, and what is reused

The high-frequency contradiction below already occurs conditionally in C152's
two coordinator notes. It is not a new C153 idea. The new carrying step is
recovery, visual reading and physical-convention instantiation of Majda's
original unfiltered complex-amplitude theorem. The fixed K satisfies its
strict-convexity and curvature hypotheses. This removes the external-input
condition in that old argument, if independently confirmed.

The following C152 results are dependencies, not new claims:
the exact physical scaling and gluing interface, complete-shell radial
Poincare estimate, the small-rho actual-source exclusion, the low-frequency
exclusion, and joint local finiteness on compact positive-frequency bands
for one fixed original incident direction. The complete relevant proof
bodies, rather than their acceptance labels, must be included in review.

## 2. Original-source identity and glyph check

Andrew Majda, *The inverse problem for convex bodies*, PNAS 73(5) (1976),
1377–1378, DOI 10.1073/pnas.73.5.1377, Theorem 1 on p.1377.
Publisher source:
https://www.pnas.org/doi/pdf/10.1073/pnas.73.5.1377 .
Public original-scan catalogue:
https://pmc.ncbi.nlm.nih.gov/articles/PMC430295/?page=0 .
The actual page-image link recovered from that catalogue is
https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4828/430295/e625b0a63d0b/pnas00035-0007.png .

The original page was actually inspected, including enlarged reading crops,
after the publisher's text extraction had lost a crucial conjugation.
Its downloaded original bytes have SHA-256
6451b28e8e11c6a0ba3113fd9495fd8103400054e25e42b92da06ad86c70ebd5.
The source is an original theorem announcement; its full proof is referred
there to Majda's CPAM 29 (1976), 261–291 paper. We cite the theorem as an
external classical theorem. We do not claim to have read that whole CPAM
proof or reconstructed its glancing analysis.

In the announcement's notation, with alpha and omega denoting the two
direction arguments, the reduced-wave scattered field has boundary value
minus exp(-i lambda x.omega), and its outgoing far-field limit uses
exp(-i lambda r). The scattering-matrix amplitude is

    s(alpha,omega,lambda) = conjugate(a_s(-alpha,omega,lambda)).

The conjugation is visible in the original scan. Its omission in OCR is a
real convention error and is not silently retained.

For a smooth strictly convex body in dimension three, Theorem 1 gives,
at each fixed alpha != omega, the actual complex asymptotic

    s(alpha,omega,lambda)
      = exp(i lambda y_plus.(omega-alpha))
        curvature(y_plus)^(-1/2) R^gamma(alpha,omega)
        + O_(alpha,omega)(lambda^(-1)).

Here y_plus is the Gauss-map preimage of
(omega-alpha)/|omega-alpha|. In dimension three the Dirichlet limit of
the displayed reflection coefficient is -1/2. The exponent in that
coefficient is (1-n)/2; for n=3 its product with the normal/direction
factor is -1/2. No angular-uniform remainder is claimed here.

These formulas must be checked by the independent reviewer against the
original image, not inferred from this coordinator's transcription.

## 3. Translation to the original physical problem

Write the original incident direction as delta, and the physical
observation direction as theta. Our convention is

    p(x) = exp(i k delta.x),
    u_B^s(r theta) = exp(i k r) A_B(theta;k,delta)/r + O(r^-2).

Set omega=-delta and alpha=-theta. The reduced-wave boundary data and
outgoing condition then coincide exactly with the physical scattered
field for this same p. Thus

    A_B(theta;k,delta) = conjugate(s(-theta,-delta,k)).

For theta != delta, let

    n(theta) = (theta-delta)/|theta-delta|,
    y(theta) = Gauss_B^(-1)(n(theta)).

The translated theorem is

    A_B(theta;k,delta) =
       a_B(theta) exp(i k phi_B(theta)) + O_theta(k^-1),
    a_B(theta) = -1/(2 sqrt(curvature_B(y(theta)))),
    phi_B(theta) = (delta-theta).y(theta)
                = -h_B(theta-delta),

where h_B is the positively homogeneous support function, with the last
identity for the chosen origin. There is no extra incident field, no
frequency smoothing, no filtered scattering kernel, and no restriction
to a finite angular projection. We use the theorem only at fixed
nonforward angles. Its known strength implies the permitted weaker
pointwise o_theta(1) statement.

The phase also passes the exact translation check:
translating B by b multiplies A_B by exp(i k (delta-theta).b), and the
displayed phi_B acquires exactly (delta-theta).b.
The Dirichlet sign can be checked separately by stationary phase in
the physical Green representation; it is not used to choose a favorable
phase or an independently loaded amplitude.

## 4. Actual fixed geometry

Put P(x)=sum_j(x_j^4+x_j^2)-1 and K={P<0}.
Its Hessian is diag(12 x_j^2+2), positive definite everywhere.
Its only critical point is 0, with P(0)=-1. Thus the level P=0 is a
compact smooth strictly convex surface, with positive second fundamental
form Hess(P) restricted to the tangent space divided by |grad P|.
Its Gaussian curvature is everywhere positive. The Gauss map is a
smooth diffeomorphism to S^2. The origin lies in its interior.
All hypotheses of the Dirichlet three-dimensional external theorem hold.

For this K, a(theta) is smooth and nonzero away from the forward point.
The phase phi=-h_K(theta-delta) is smooth there and extends continuously
to phi(delta)=0. At theta=-delta it equals -2 h_K(-delta)<0.
The punctured two-sphere is connected, so phi is nonconstant and has
a point with nonzero tangential differential. Consequently there is
a relatively compact nonforward open patch V on which |grad phi|>0.
No radial-graph approximation to the scattered field is used.

## 5. High-frequency collision exclusion from pointwise errors only

The original fixed-direction family consists of K and rho K, 0<rho<1.
By C152 there is an explicit rho0>0 such that no physical collision
occurs for 0<rho<=rho0. At any collision the complete shell eigenspace
is nonzero and the full radial Poincare estimate gives

    k(1-rho) >= q0 := pi/Rmax > 0.

Suppose, seeking a contradiction, that actual collisions occur for
k_j -> infinity. Then rho_j>=rho0, so both k_j and rho_j k_j diverge.
Exact physical scaling gives, for every theta simultaneously at each j,

    A_K(theta;k_j,delta)
      = rho_j A_K(theta;rho_j k_j,delta).

Use the same actual expansion at both frequencies. At a single fixed
theta0 != delta, its nonzero limiting modulus implies rho_j -> 1.
Indeed, with both errors tending to zero,

    |a(theta0)| |1-rho_j|
       <= |error(theta0,k_j)| + rho_j |error(theta0,rho_j k_j)| -> 0.

Set q_j=k_j(1-rho_j)>=q0. At every other fixed nonforward theta,
division by a(theta) exp(i k_j phi(theta)) yields

    rho_j exp(-i q_j phi(theta)) - 1 -> 0,
    hence exp(-i q_j phi(theta)) -> 1.

This is pointwise convergence of an explicitly bounded phase factor.
It does not infer uniform convergence, differentiate a remainder, or
integrate an unbounded actual-error sequence.

If q_j has a bounded subsequence, take q_j -> q_*>=q0. Then
exp(-i q_* phi(theta))=1 at every nonforward theta. The continuous image
of the connected punctured sphere must lie in a single element of
(2 pi/q_*) Z. The forward limit makes this value zero, contradicting
phi(-delta)<0.

Otherwise pass to a subsequence q_j -> infinity. Choose chi>=0,
chi in C_c^infinity(V), with integral chi dS=1. Dominated convergence
applied solely to chi exp(-i q_j phi) gives

    integral chi exp(-i q_j phi) dS -> 1.

With X=grad phi/|grad phi|^2 on supp chi, integration by parts on the
sphere (no boundary term because chi is compactly supported) gives

    integral chi exp(-i q phi) dS
      = (1/(i q)) integral div_S(chi X) exp(-i q phi) dS.

It therefore tends to zero as q -> infinity, a contradiction.

Both alternatives are impossible. There is consequently a finite
H(delta) such that no rho in (0,1) gives equal complete far fields
at k>=H(delta). This is an unconditional, qualitative physical
high-frequency exclusion once the exact external theorem is admitted.
It is not a computed threshold or a uniform L2 residual gap.

One could use Majda's stronger fixed-angle O(1/k) error at theta0 to
bound q_j directly and omit the unbounded-subsequence case. The version
above deliberately shows that the task's weaker permitted input suffices.

## 6. Strict separation of every complete high-frequency resonance block

Let Omega_rho=K\closure(rho K), let E_(rho,k) be the whole complex
Dirichlet eigenspace of -Delta at k^2, and let T_(rho,k)e be its outer
normal trace on partial K, with normal pointing from K into its exterior.
Let g_K be the normal trace of the actual physical total field U_K.

The paid exact gluing equivalence identifies

    g_K in T_(rho,k) E_(rho,k)
      iff A_(rho K)(.;k,delta)=A_K(.;k,delta).

The proof in section 5 excludes this membership for every rho and
k>=H(delta), including all eigenvalue multiplicities and symmetry types.
There is no inverse on a moving resonant complement and no omitted mode.

The old actual annihilator also becomes strictly separating:
put f_rho=U_(rho K)|_(partial K) and

    ell_rho(h)=integral_(partial K) conjugate(f_rho) h dS.

Green's identity for the complete shell shows ell_rho(T E)=0.
Green's identity for the radiating difference U_(rho K)-U_K gives

    Im ell_rho(g_K)
      = -k ||A_(rho K)-A_K||_(L2(S2))^2 < 0.

The strict inequality now comes from the independently established
actual high-frequency exclusion. It is not inferred from the old
automatic nonpositivity identity. No positive uniform lower bound
in (rho,k) or normalized trace-distance estimate is asserted.

## 7. All-positive-frequency finiteness for one fixed original direction

C152 excludes a positive initial frequency interval for every rho and
proves that, for a fixed delta, the set of actual collision pairs in
each compact positive-frequency band is finite. Section 5 excludes the
unbounded upper-frequency tail. The entire fixed-direction collision
set is therefore finite.

This does not prove it empty, find any surviving pair, decide every
isolated event, or produce a physical counterexample. It is not
finiteness of a joint set with delta varying. It concerns the actual
full far field for the original single unit plane wave, not the set of
all spectral resonances, which may be much larger.

The first remaining physical arrow is strict trace-image separation
at every member of the finite compact-frequency candidate set.
For a claimed remaining collision one must still establish or refute
the complete actual trace equality, with all phases and modes.
The old Xi interval, new-middle status, T_QN and general CB status
are unchanged.
