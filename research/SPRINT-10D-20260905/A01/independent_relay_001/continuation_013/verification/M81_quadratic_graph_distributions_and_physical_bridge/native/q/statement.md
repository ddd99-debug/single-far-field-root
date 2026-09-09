# Fifth-pass exact graph-trace claims

problem_id=relay001/continuation_013_graph_trace
RH_MODE=RETHLAS_ONLY; DEVICE=A.
Requested gpt-6-astra / ultra for lead and one bounded helper; effective backend UNVERIFIED.
History visibility: the complete current input and complete staged graph candidate, its directly staged support, public primary literature, fresh work and preservation-only hashes of four frozen passes.
All statements below are scoped author candidates for controller-owned fresh verification. No M79 or staged candidate verdict is a premise. Terminal original verdict: CHECKPOINT.

## Definitions

Fix k>0. Write x=(y,z) in R2 x R. For an arbitrary finite-order complex distribution g on S2 put W_g(x)=g(exp(ik x dot omega)). Its intrinsic radius-k sphere distribution w obeys (k^2-|eta|^2-s^2)w=0; no derivatives in the normal direction to that sphere are allowed by this identity, while arbitrary tangential derivatives are allowed. A strict positive branch means supp g is contained in omega_z>=a>0. The local hypothesis (LG) asks for exact injectivity of the trace W_g(y,f(y)) near zero when f is real analytic, f(0)=0 and grad f(0)=0.

## QG: all finite-order distributions on a definite quadratic graph

Let C be any real symmetric positive or negative definite 2x2 matrix. If supp g omits the south axial pole (equivalently s>=b>-k on its compact support) and

    W_g(y,y^T C y)=0

on any nonempty real open set, then g=0. Omission of the north pole instead also suffices, by reflection. In particular this proves the exact LG conclusion for every such definite quadratic graph and every finite-order strict-cap distribution, with no order bound or regular-zero hypothesis.

Dependencies: global monic entire division with a proved growth bound; the precisely stated Paley-Wiener-Schwartz converse; standard uniformly elliptic self-adjoint Dirichlet spectral theory on a fixed smooth disk; an explicitly derived lens identity; smooth transpose duality for a compactly supported distribution; normal-order elimination; an all-degree weighted polynomial Green identity. CORE_PROOF.md Sections 1-5 prove the complete chain. No layer-potential regularity for the unknown quotient is assumed.

Scope: this does not include indefinite quadratic C, arbitrary analytic f, all bounded zero walls or the original physical alternatives.

## PC: full-sphere finite-measure counterattack, exact whole paraboloid

At k=1 there exists a nonzero finite measure g=G(s)dS on the ENTIRE unit sphere such that W_g is real on real space and

    W_g(y,z)=(z-|y|^2) A(y,z),

where A is entire. Thus every point of the unbounded paraboloid z=|y|^2 is an exact zero.

Define phi(r)=sum a_n r^(2n), a0=1, a_-1=0,
a_n=-lambda a_(n-1)/(4n^2)-a_(n-2)/(16n^2).
Let lambda be the unique root phi_lambda(1)=0 in (5,6). Then the explicit density, for -1<s<1 and ordinary area dS, is

    G(s)=-phi'(1)(1-s^2)^(-1/2)
         exp(-is/4-i lambda atanh(s)).

It has total variation 2pi^2|phi'(1)| and support including both poles. CORE_PROOF.md Sections 6-7 prove the all-point factorization by a compact L1 spectral function, the exact lens equation and distributional Green's formula. Complete-tail interval arithmetic establishes the specified eigenvalue, phi'(1)!=0 and W_z(0,0)!=0; the latter lies in 0.0154319422339168318936546075 with error below 5e-29.

Scope: the strict-cap hypothesis fails; this is not an LG counterexample, a bounded whole zero wall or a physical scattering pair. No normalization back to the original fixed k,d is asserted for this auxiliary k=1 example.

## VF: two vertical roots and a complete bounded-wall exclusion

Let W be analytic Helmholtz near a real C2 graph z=f(y), with f(0)=0 and grad f(0)=0. Assume

    (partial_z-i c1)(partial_z-i c2)W=0,
    c1,c2 real and c1+c2!=0.

Exact zero trace implies W=0 near zero. This includes repeated roots and singular zeros. An entire nonzero W obeying this annihilator cannot vanish on the ENTIRE C2 boundary of any nonempty bounded open set, because a height maximum is such a critical graph. No connectedness or spectral-simplicity condition is imposed.

The equivalent sphere-distribution hypothesis is the multiplication identity (s-c1)(s-c2)w=0. Set-theoretic support on two latitude circles is insufficient for arbitrary distributions. OTHER_PROOFS.md Section 1 gives the all-Taylor-degree transport proof and sharp opposing tests: sin(kz) when c1+c2=0, and the tangential derivative-atom plane (z-3x/4)exp(i(4x+3z)/5) at zero normal frequency.

## SJ: explicit failure of a three-latitude spherical jet realization

There is a finite complex measure at heights 1/3,2/3,1 matching the complete order-two spatial jet of the translated first radial sphere at its vertex, with nonzero normal derivative. Its exact spherical trace fails at degree four, with coefficient

    -29/(96pi^2)+3/(8pi^4)+i[1/(2pi^3)-5/(144pi)],

whose imaginary part is strictly positive. The complete measure and calculation are in OTHER_PROOFS.md Section 2 and GRAPH_CHECKS.json. It is opposing evidence against upgrading matched curvature to an exact wall.

## SW: every spherical radius, arbitrary proper angular support

For any finite-order g whose support misses a nonempty relatively open subset of S2, vanishing of W_g on any open patch of a real sphere of any radius R>0 and any center implies g=0. The proof uses harmonic projection and a radial energy bound showing only finitely many resonant degrees are possible. It assumes no Dirichlet simplicity and handles all multiplicities. OTHER_PROOFS.md Section 3 contains the full proof.

## PB: the direct entire-wave physical identification is impossible

For any NONEMPTY obstacle D admissible in the exact original problem, its physical coefficient-one plane-wave total field U_D cannot agree with any entire Helmholtz wave E on any nonempty open subset of G_D. Connected exterior continuation and the entire-outgoing uniqueness argument would force U_D=p_d, contradicting its sound-soft boundary. OTHER_PROOFS.md Section 4 proves this without a surrogate incident field.

Scope: the nonempty qualification is necessary; this theorem does not imply original uniqueness. It excludes direct entire identification even on an open exterior difference region. It does not exclude a different, proved indirect use of an entire-wave lemma.

## SA: complete bounded-helper single-atom results

For W=e^{ikz}P with polynomial P satisfying Delta P+2ik P_z=0, the retained complete graph_helper/STATEMENT.md and PROOF.md prove:

1. the unique terminating transverse square-root propagator representation;
2. no regular critical real analytic graph for total amplitude degree at most four, and for any amplitude affine in z;
3. no polynomial graph with definite leading homogeneous part of degree at least two, for arbitrary amplitude degree;
4. no polynomial cylindrical graph of degree at least two, for arbitrary amplitude degree.

Its four exact rank exclusions have quotient degree at most six; only the analytic arguments in items 1-4 apply beyond a finite scan. The helper is author support and was not an independent native verifier.

## One first unresolved implication and original boundary

First open arrow: an arbitrary finite-order positive-branch distribution with zero trace on a general exact real analytic critical graph outside the classes above -> injectivity, or a counterexample satisfying all those hypotheses.

No such counterexample was constructed. General LG remains open in this packet. Neither a general strict-cap bounded-wall exclusion nor a nonzero strict-cap complete bounded wall has been supplied. The direct physical identification proposed as an easy bridge is false by PB; an indirect physical argument would be additional work. Neither alternative A nor B of the unchanged original problem is established. The exact original statement is reproduced, without paraphrase, as the last theorem-target statement in PROOF.md and blueprint.md.
