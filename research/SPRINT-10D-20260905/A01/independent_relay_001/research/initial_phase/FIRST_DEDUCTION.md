# First concrete deduction and exact counterexample test

RH_MODE = RETHLAS_ONLY
History visibility: current task/original problem, the preserved preliminary judgment, fresh lane work, and the public source listed below.
Overall status: staged research; the original alternatives remain unresolved.

## Scope and notation

The target remains exactly data/relay001/original.md. Fix its k>0 and d in S^2. Write p(x)=exp(ik x·d), G_D=R^3\closure(D), and U=p+u^s. A real Dirichlet eigenspace at k^2 on a bounded smooth domain Omega means
E_k(Omega)={v in H_0^1(Omega;R): integral grad(v)·grad(phi)=k^2 integral v phi for every phi in C_c^infinity(Omega;R)}.
Multiplicity here is dim_R E_k; it is not the number of incident waves or a far-field-operator eigenvalue.

No claim below changes the fixed incident direction, coefficient, or frequency. Strict nesting appears only in Proposition 3, as an explicitly additional hypothesis of that scoped proposition.

# Supporting facts and dependency boundary

## Statement and justified use

**UC.** If H is a connected open subset of R^3, k is real, v is C^2(H), (Delta+k^2)v=0, and v vanishes on a nonempty open subset, then v=0 on H. This holds separately for real and imaginary parts. One elementary reduction is W(x,t)=exp(kt)v(x): W is harmonic on H times R. Harmonic functions are real analytic (locally this follows by differentiating and power-series expanding the Poisson kernel on a ball). Thus v is real analytic, and the identity principle propagates its zero set through connected H. This is an interior statement and does not assume an analytic obstacle boundary.

**RAD.** A C^2 solution w of (Delta+k^2)w=0 outside a ball, with k>0 and the outgoing Sommerfeld condition, satisfies
w(r theta)=exp(ikr) F(theta)/r+O(r^-2), uniformly on S^2, with smooth F. In particular w=O(r^-1).
Source grounding: Chandler-Wilde, Graham, Langdon and Spence, *Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305.
paper_id=doi:10.1017/S0962492912000037; theorem_id=Lemma 2.5, specialized to dimension 3; arXiv id=not used.
The source states the same conclusion in dimension m with prefactor r^(-(m-1)/2) and remainder O(r^-1) inside the bracket. Its radius R encloses the scatterer, theta=x/|x|, and its field u is the radiating scattered field, not the total field.

For transparency, the exterior representation used to obtain this asymptotic is as follows. On any sphere S_R lying outside the excluded set, with n the normal pointing out of B_R and Phi_k(x,y)=exp(ik|x-y|)/(4 pi |x-y|),
w(x)=integral_{S_R} [w(y) partial_{n_y}Phi_k(x,y)-Phi_k(x,y) partial_n w(y)] ds_y, |x|>R.
paper_id as above; theorem_id=Theorem 2.21 (the nonzero exterior case); arXiv id=not used.
In the full theorem, for a bounded Lipschitz open set Omega_- with connected exterior Omega_+, a C^2 Helmholtz solution w in Omega_+, locally H^1 up to its boundary, obeying Sommerfeld satisfies -S_k partial_n^+w+D_k gamma^+w=w in Omega_+ and equals zero in Omega_-. Here S and D integrate Phi and its y-normal derivative, gamma^+ is the exterior trace, and the normal points from Omega_- into Omega_+. We use only Omega_-=B_R, so all traces are smooth. The proof passage was read: apply Green representation in a truncated exterior and let the outer radius tend to infinity; the outgoing condition for w and Phi eliminates the outer integral. Expanding |r theta-y|=r-theta·y+O(r^-1) and its y derivatives on the fixed sphere proves RAD and smoothness of F. The data normalization may multiply F by a common nonzero constant; equality and vanishing are unaffected.

**REL.** If an outgoing Helmholtz solution w outside a ball in R^3 has identically zero far field, then it vanishes there. Consequently two physical fields with the same incident wave and equal far fields agree on the unbounded component of their common exterior, by UC.
Source grounding: the same paper, Lemma 2.7 (Rellich), whose full stated hypotheses are a C^2 Helmholtz solution on the connected Lipschitz exterior Omega_+, satisfying Sommerfeld and lim_{r->infinity} integral_{S_r}|w|^2 ds=0; its conclusion is w=0. RAD with F=0 yields that integral limit. No smoothness of the boundary of a union of obstacles is needed: first apply the result outside a containing ball, then UC inside the unbounded open common exterior.

A direct reconstruction of REL also explains the dependency. Choose a spherical harmonic Y_lm and set a_lm(r)=integral_{S^2}w(r theta) conjugate(Y_lm(theta))dtheta. Differentiation and spherical integration give
a_lm''+(2/r)a_lm'+[k^2-l(l+1)/r^2]a_lm=0.
Hence a_lm=A_lm h_l^(1)(kr)+B_lm h_l^(2)(kr). For fixed l, these elementary spherical Hankel solutions have leading terms (-i)^(l+1) exp(ikr)/(kr) and i^(l+1) exp(-ikr)/(kr). Projecting the uniform Sommerfeld condition excludes B_lm. Projecting RAD with F=0 yields a_lm=O(r^-2), excluding A_lm. Completeness of spherical harmonics makes w zero on each sphere. This uses the standard orthonormal spherical harmonic basis, not a finite-mode truncation.

**REG.** For a smooth obstacle and smooth incident field, the physical Dirichlet solution is locally H^1 up to its boundary and smooth there from the exterior. For the uses below only H^1 and zero trace are needed; standard local elliptic Dirichlet regularity supplies them. On a bounded smooth domain, the kernel of the H^1 trace map is H_0^1. These are standard regularity/trace facts, with no spectral simplicity assumption. The argument concerns the physical solution from the problem, not arbitrary singular C^2 solutions with pathological boundary behavior.

# Lemma 1: local phase nondegeneracy of the physical field

## Statement

For every admissible D and every nonempty open O subset G_D, Re U_D and Im U_D restricted to O are linearly independent over R.

## Hypotheses and dependencies

Exactly the target's fixed real k>0, real unit d, coefficient-one incident plane wave, bounded obstacle, connected exterior, and physical outgoing scattered field. Dependencies: UC and RAD above.

## Proof

Suppose a Re U+b Im U=0 on O for real a,b not both zero. Put C=sqrt(a^2+b^2)>0 and choose a real alpha with -sin(alpha)=a/C and cos(alpha)=b/C. Then
Im(exp(-i alpha)U)=(-sin(alpha))Re U+cos(alpha)Im U=0
on O. This real scalar function solves the same Helmholtz equation. UC gives its vanishing on all of G_D.

Because D is bounded, t d lies in G_D for every sufficiently large t. RAD gives u^s(t d)=O(t^-1). Taking the rotated imaginary part at t d therefore gives
sin(kt-alpha)=O(t^-1).
Choose t_n=(alpha+pi/2+2 pi n)/k for sufficiently large integers n. Then t_n tends to infinity while the left side is 1, a contradiction. Thus a=b=0 was necessary.

## Scope limitations and first unsupported extension

This proves nondegeneracy on open subsets of the exterior, not pointwise independence of gradients, nor simplicity of any bounded-domain spectrum. It does not by itself exclude a smooth two-dimensional common zero set.

# Lemma 2: a bounded nodal domain forces multiplicity

## Statement

Let D be admissible. Let Omega be a nonempty bounded smooth domain contained in G_D, and suppose U_D|Omega belongs to H^1(Omega) with zero trace on partial Omega. Then dim_R E_k(Omega) is at least two.

## Hypotheses and dependencies

The bounded domain and its zero trace are explicit hypotheses; no assertion that every difference of arbitrary obstacles automatically has these properties is made. Dependencies: Lemma 1 and the trace characterization in REG.

## Proof

Set v=Re U_D and w=Im U_D on Omega. Their zero traces imply v,w in H_0^1(Omega). The Helmholtz equation and integration against compactly supported tests put both in E_k(Omega). Lemma 1 applied to O=Omega shows they are linearly independent. Therefore the eigenspace has dimension at least two.

# Proposition 3: strictly nested equal-data obstruction

## Statement

Suppose D1,D2 satisfy all original admissibility conditions, closure(D1) subset D2, and their full complex far fields at the fixed k,d agree. Then, on every nonempty connected component Omega of D2\closure(D1), k^2 has real Dirichlet eigenspace dimension at least two.

## Hypotheses and dependencies

The strict containment is an extra hypothesis of this proposition alone. Dependencies: REL, UC, REG and Lemma 2.

## Proof

Since closure(D1) subset D2, G_D2 is contained in G_D1 and is connected. REL and UC give U_D1=U_D2 in G_D2. Every point of partial D2 lies at positive distance from closure(D1), so U_D1 is smooth in a full neighborhood of partial D2. Its exterior trace there equals that of U_D2, hence is zero. On partial D1 its exterior trace is already zero.

The two compact smooth boundaries are disjoint and separated by positive distance. Locally a boundary point of D2\closure(D1) lies on exactly one of them; this set is a smooth half-neighborhood there. If that point belongs to the boundary of a component Omega, the half-neighborhood is connected and belongs to that component. Thus Omega has smooth boundary made from these boundary pieces. Compactness permits a finite local cover; no accumulating singular junctions occur. Omega is bounded, nonempty and contained in G_D1. REG gives U_D1|Omega in H^1(Omega), and the boundary observations give zero trace. Lemma 2 applies.

In particular a component with zero-dimensional or one-dimensional eigenspace at k^2 excludes this strictly nested equal-data pair. This is only a necessary spectral condition; it is not a theorem for the whole obstacle class.

# Exact auxiliary test: a nonconstant-phase Dirichlet eigenfunction on a ball

## Claim tested

False candidate bridge: every nonzero complex Helmholtz solution on a bounded connected smooth domain with homogeneous Dirichlet boundary values has constant complex phase.

## Exact construction at the same fixed k

Let f(z)=sin z-z cos z. Since f(pi)=pi>0 and f(3 pi/2)=-1<0, the intermediate value theorem gives a root rho in (pi,3 pi/2). In fact f'(z)=z sin z<0 on that interval, so this root is unique there. Define R=rho/k.

For r>0 set
g(r)=[sin(kr)-kr cos(kr)]/(k^2 r^3)
and define
V(x)=(x_1+i x_2)g(|x|).
At r=0 use the convergent series
g(r)=sum_{n=0}^infinity a_n r^(2n),
a_n=(-1)^n (2n+2) k^(2n+1)/(2n+3)!.
In particular a_0=k/3 and a_1=-k^3/30. This series has infinite radius of convergence in r^2, so V extends to a real analytic function throughout R^3. This is j_1(k|x|)(x_1+i x_2)/|x|, but the proof does not assume any imported Bessel theorem.

## Exact PDE and boundary checks

For P(x)=x_1+i x_2,
Delta(P r^(2n))=2n(2n+3)P r^(2n-2).
The displayed coefficients satisfy
2(n+1)(2n+5)a_(n+1)+k^2 a_n=0.
Termwise differentiation of the convergent series therefore proves (Delta+k^2)V=0 everywhere, including at zero. At |x|=R the numerator of g is f(rho)=0, hence V=0 on partial B_R. The field is smooth on the closed ball and belongs to H_0^1(B_R).

Its real and imaginary parts are x_1 g(r) and x_2 g(r). Since g(0)=k/3>0, g(t) is nonzero for all sufficiently small positive t. A real relation a x_1 g(r)+b x_2 g(r)=0 throughout B_R evaluated at (t,0,0) and (0,t,0) gives a=b=0. Thus V has no constant phase. The ball is bounded, connected, real analytic and has connected exterior.

## Physical admissibility check: why this is not alternative B

The entire field V is O(r^-1) as r tends to infinity, whereas a physical field for the prescribed incidence has U=p+O(r^-1). If V agreed with such a U on a nonempty open part of a connected exterior, UC applied to U-V would make them agree throughout that exterior. Along t d we would then have
|p(t d)| <= |V(t d)|+|u^s(t d)|=O(t^-1),
contradicting |p|=1. Thus this interior eigenfunction cannot be patched unchanged to the required physical field by analytic continuation. Choosing B_R as an obstacle and declaring V its total exterior field fails the prescribed incident-plus-outgoing condition.

The exact example defeats only the interior phase-rigidity bridge. It supplies no pair of obstacles with equal plane-wave far fields.

# First open arrow and continuation

**First open arrow:** from equal fixed-plane-wave far fields for arbitrary original admissible D1,D2, exclude a distinct second obstacle boundary, or realize one by an exact physical admissible pair, without imposing nesting or a restriction on Dirichlet multiplicity.

The spectral obstruction above does not settle that arrow. For nonnested pairs, equal fields are first known only in the unbounded common exterior; hidden boundary pieces and potentially nonsmooth difference domains must also be addressed before applying an interior-eigenfunction reduction. The ball test specifically shows why bounded-domain Dirichlet data alone cannot close the arrow.

At the authorized source-order boundary, preserve these results and compare them with the references supplied for the next continuation of this same lead. No global proof verifier is invoked on this incomplete argument.

## Reproducibility and evidence level

All mathematical computations above are symbolic identities proved in the text, not numerical experiments. Reproduce the test using the two endpoint signs, the displayed coefficient recurrence, and the two axis evaluations. No choice of a numerical k or approximation to rho is required. Reproduce source grounding by downloading the DOI-linked author manuscript, running pdftotext -layout, and reading Sections 2.1 and 2.4 (Lemmas 2.5, 2.7 and Theorem 2.21). Local copies are downloads/relay001/high_frequency_acoustic_scattering.pdf and .txt.

This is an author deduction with a separate scoped agent audit. There is no proof-service report, formalization, numerical certificate, or final global nonauthor certification.

