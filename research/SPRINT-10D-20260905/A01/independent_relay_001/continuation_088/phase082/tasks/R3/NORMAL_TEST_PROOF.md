# Complete normal-test repair obstruction on a nested physical shell

RH_MODE=RETHLAS_ONLY. C088 R3, new history-aware replacement context. AUTHOR_RESEARCH; no verifier or formalization has been run. Original fixed-plane problem remains unresolved. The theorem below concerns a proposed differential-testing repair; it does not establish original uniqueness.

## Setting and dependencies

Fix the original k>0. Let D1,D2 be admissible smooth obstacles with closure(D1) contained in D2. Keep every material component and every original wall. Write Γj=∂Dj, Ω=D2\closure(D1), and let νj point from Dj into its fluid. The shell outward normal is ν2 on Γ2 and −ν1 on Γ1. No connectedness of Ω is assumed.

Write L=Δ+k². The entire incident field p may be the original coefficient-one plane p_d, or the explicitly labeled Herglotz calibration below. Uj=p+sj denotes the actual complete sound-soft solution; only sj is outgoing. Suppose for the conditional return that s1 and s2 have equal far fields. Exterior Rellich uniqueness gives U1=U2 in the connected G2. Then

    φ=U1|Ω ∈ E={v∈H¹_0(Ω): Lv=0},
    q1=∂ν1 U1 on Γ1,
    q2=∂ν2 U2=∂ν2 φ on Γ2.

The full E is retained. It is neither projected out nor equated with the radical of any energy form. The known matching condition q2∈N(E) is background, not a new result here. For the original plane, φ and q2 are nonzero: vanishing Cauchy data on Γ2 would force U2=0 in G2 and hence force a unit plane to be outgoing.

All fields used below are smooth up to the shell walls. The same formulas follow by Sobolev approximation for the corresponding H¹ solutions. Exterior uniqueness, smooth boundary regularity and Cauchy continuation are supplied with proofs in C087 `SUBMITTED_PROOF_REQ3.md`, Appendix A, which was read. The remaining argument is elementary differentiation and Green's identity, reproduced completely below.

## Lemma 1: the exact cost of a normal differential test

### Statement

Let ψ be any smooth solution of Lψ=0 in Ω with ψ|Γ1=0, including the actual restriction U1^h for any smooth test density h. Let V be a real smooth vector field on closure(Ω), let a be a complex smooth scalar, and set P=V·∇+a. Define

    C_P ψ=[L,P]ψ
          =2Σij (∂i Vj)∂ijψ+(ΔV+2∇a)·∇ψ+(Δa)ψ.

Then the exact complete-wall identity is

    ∫Γ2 (Pψ) conjugate(q2)
      −∫Γ1 (V·ν1) q1^ψ conjugate(q1)
      =−∫Ω conjugate(φ) C_Pψ,                         (1)

where q1^ψ=∂ν1ψ and Pψ on Γ2 is its full trace, including its tangential and scalar terms. Thus neither the inner-wall term nor the commutator may be deleted.

In particular, if V=0 on Γ1, V=ρν2 on Γ2 and a=0, then

    ∫Γ2 ρ (∂ν2ψ) conjugate(q2)
       =−∫Ω conjugate(φ)[Δ,V·∇]ψ.                    (2)

Such a smooth V exists for every smooth real ρ because the two compact walls are separated; extend the prescribed outer normal field in an outer collar and cut it off before reaching Γ1.

For ψ=φ and nonnegative ρ,

    ∫Γ2 ρ|q2|² = −∫Ω conjugate(φ)[Δ,V·∇]φ.           (3)

The positive quantity on the left is a forcing pairing, not a zero functional supplied by equal far fields.

### Proof

Direct application of the product rule yields the displayed commutator; the zeroth-order constant k² commutes with P. Green's second identity applied to φ and Pψ gives

    ∫Ω [conjugate(φ)L(Pψ)−(Pψ)L conjugate(φ)]
       =∫∂Ω [conjugate(φ)∂n(Pψ)−(Pψ)∂n conjugate(φ)].

Since φ has zero trace on every wall and Lφ=Lψ=0, this is

    ∫Ω conjugate(φ)C_Pψ=−∫∂Ω(Pψ)∂n conjugate(φ).

On Γ1, the tangential gradient of ψ and its value vanish, so Pψ=(V·ν1)q1^ψ. Since ∂nφ=−q1 there, splitting the complete boundary gives (1) with the stated signs. The outer normal choice and zero inner choice give (2); taking ψ=φ gives (3). No field was extended through either material. QED.

## Lemma 2: an attempted zero-wall correction is obstructed by the actual normal density

### Statement

Assume φ≠0 and choose smooth ρ≥0 with

    Mρ=∫Γ2 ρ|q2|²>0.

Let V be the actual normal lift in Lemma 1 and w0=V·∇φ. There is no z∈H¹_0(Ω) solving

    Lz=−[Δ,V·∇]φ.                                    (4)

Consequently the forcing of w0 cannot be canceled while retaining both its original zero inner trace and its outer normal trace ρq2. More generally no homogeneous shell solution χ with χ|Γ1=0 has χ|Γ2=ρq2.

For every actual test field χ=U1^h|Ω,

    ||χ|Γ2−ρq2||_L²(Γ2) ≥ Mρ/||q2||_L²(Γ2).          (5)

For ρ=1 the lower bound is ||q2||, irrespective of the angular norm of h. This is an actual trace obstruction at the unchanged physical geometry, not a statement about arbitrary controllable normal loading.

### Proof

Test (4) against φ. Both z and φ have zero boundary values, and Lφ=0. Integration by parts yields ∫Ω conjugate(φ)Lz=0. But Lemma 1 gives

    ∫Ω conjugate(φ)(−[Δ,V·∇]φ)=Mρ>0,

a contradiction. Equivalently, if such χ existed, Green's identity for χ and φ with zero inner traces would give ∫Γ2 χ conjugate(q2)=0, in conflict with Mρ>0. This argument retains every element of E; already its actual member φ supplies the obstruction.

For arbitrary actual χ, the same Green identity gives ∫Γ2 χ conjugate(q2)=0. Subtract ρq2 and use Cauchy–Schwarz to obtain (5). No density assertion, angular L² norm of δ_d, or assumed additional matched illumination enters the proof. QED.

## Lemma 2b: the full eigenspace obstruction is a positive-definite normal Gram form

### Statement

Let E be the entire shell eigenspace above, with no deleted subspace, and let Nη=∂ν2η on the complete Γ2. For smooth ρ>0 on Γ2, choose any smooth real V that vanishes on Γ1 and equals ρν2 on Γ2; let a be any smooth scalar. Set P=V·∇+a. For every η,ζ∈E,

    ∫Ω conjugate(ζ)[L,P]η
       =−∫Γ2 ρ(Nη)conjugate(Nζ).                      (13)

The right side depends only on the boundary weight ρ, not on the interior lift V or on a. The Hermitian form

    Gρ(η,ζ)=∫Γ2 ρ(Nη)conjugate(Nζ)

is positive definite on E. In any L²(Ω)-orthonormal basis of the complete E, the matrix of its obstruction projection has entries −Gρ, and is invertible if E≠{0}. In particular, tuning the interior lift or adding a zeroth-order scalar cannot remove any nonzero resonant normal lift's compatibility obstruction. Adding an arbitrary homogeneous eigenfunction to a prospective correction cannot alter its forcing either.

There is a constant cρ>0, depending on the fixed actual shell and ρ, such that Gρ(η,η)≥cρ||η||²_L²(Ω) for every η∈E. No uniform bound over unrestricted geometries is claimed.

### Proof

Apply the same complete Green identity used in Lemma 1 with η as the differentiated field and ζ as the test eigenfunction. Pη vanishes on Γ1, while on Γ2 it equals ρNη because η and its tangential derivatives vanish there. This proves (13). It also proves independence from a and from all changes of V that retain its boundary values.

The normal map N is injective on E. Indeed if Nη=0, extend η by zero from Ω to G2. The resulting function on the connected G1 has no jump source across Γ2, since both its value and its normal derivative vanish there. It is consequently a weak homogeneous Helmholtz solution on G1, zero on the nonempty open G2. Cauchy continuation gives zero on G1, hence η=0. This argument handles all shell components and avoids any unproved componentwise topology assumption.

Since ρ is strictly positive, Gρ(η,η)=0 implies Nη=0 and hence η=0. The bounded smooth shell has compact Dirichlet resolvent, so E is finite dimensional; equivalently this follows from compactness of H¹_0(Ω) into L² and the fixed eigenvalue relation. The continuous positive form has a positive minimum on its finite-dimensional L² unit sphere. This proves cρ>0 and the matrix assertions. No statement about E equaling an energy radical is used. QED.

## Lemma 3: homogeneous first-order local tests cannot be outward normal lifts

### Statement

Let O⊂R³ be connected and open and k>0. Let V∈C⁴(O;R³), a∈C⁴(O;C). Suppose P=V·∇+a maps **every local Helmholtz solution** Lu=0 to another solution at the same fixed k. Then

    V(x)=Ax+b, Aᵀ=−A, and a is constant.              (6)

The quantifier is every local solution; this lemma does not classify operators tailored to one selected field, nonlocal operators, higher-order tests, or operators that change k.

Suppose P preserves every local solution on each component of the shell, with V tangent to all of Γ1. The fields in (6) may have different constants on disconnected shell components. Then P preserves the homogeneous shell equation and the inner zero trace. For the actual φ∈E,

    ∫Γ2 (V·ν2)|q2|²=0.                               (7)

Since divV=0 on Ω and V is tangent to every complete inner wall, the divergence theorem on the full shell gives

    ∫Γ2 V·ν2=∫Γ1 V·ν1=0.                             (8)

Thus V·ν2≥0 on all Γ2 forces V·ν2=0 everywhere, and cannot produce a strictly positive complete-wall normal weight. A scalar constant a changes neither conclusion because φ vanishes on Γ2.

### Proof

At each x, the commutator in Lemma 1 must vanish on all solution jets. These jets allow arbitrary value u(x), arbitrary gradient, and an arbitrary symmetric Hessian subject only to trace(Hess u)=−k²u(x). To see this without a jet theorem, use sin(kω·(y−x)) to span gradients and cos(kω·(y−x)) to span symmetric Hessians: the rank-one matrices ω⊗ω span symmetric matrices, and their trace is one. Differences of cosines span the trace-free Hessians.

The arbitrary trace-free Hessian therefore forces

    ∂iVj+∂jVi=2λδij,

where λ=divV/3. The remaining independent gradient and value terms give

    ΔV+2∇a=0,        Δa−2k²λ=0.                      (9)

Differentiating the conformal Killing equation and combining its three permutations yields

    ∂i∂jVl=δjl∂iλ+δil∂jλ−δij∂lλ,

so ΔV=−∇λ in dimension three. Hence ∇a=(1/2)∇λ. Taking divergence of ΔV=−∇λ and using divV=3λ gives 3Δλ=−Δλ, hence Δλ=0. It follows that Δa=0, and the second equation in (9), with k>0, gives λ=0. The preceding second-derivative identity now makes every second derivative of V zero. Thus V=Ax+b and its symmetric gradient vanishes, so A is antisymmetric. Also ∇a=0. This proves (6), including the potentially complex scalar case.

For such V the commutator vanishes on each shell component. Tangency on all Γ1 makes the inner term in (1) vanish. On Γ2 the zero trace of φ gives Pφ=(V·ν2)q2. This proves (7). The divergence theorem on Ω proves (8), retaining every component and requiring no extension of V into either material. A continuous nonnegative function with zero surface integral is zero, proving the final assertion. QED.

### Why this is a mechanism limitation rather than a new uniqueness theorem

The natural outward choice V=x has [L,V·∇]φ=2Δφ=−2k²φ, rather than zero. If V is a rigid translation, its commutator vanishes but its inner-wall term generally remains. If V is changed in collars to vanish on all inner walls and point outward on the outer wall, its commutator generally remains. Lemmas 1–3 account for each option exactly. They do not prohibit all conceivable normal-data methods; they prohibit deleting the terms needed by this particular local first-order normal-testing repair.

## Exact physical hostile calibration

Take concentric balls D1=B_a, D2=B_b, b=a+π/k, a>0. Use the **auxiliary** density g0=1/√(4π), whose incidence is √(4π)j0(kr), not the original plane. The complete actual solution outside B_a is

    φ(r)=√(4π)e^(−ika) sin(k(r−a))/(kr).

It has zero trace at a and b, its scattered part is outgoing, and at r>b it is the actual solution for B_b. Thus the complete auxiliary far fields agree. On Γ2,

    q2=√(4π)e^(−ikb)/b,
    ∫Γ2|q2|²=16π².                                   (10)

The original value pairing ∫Γ2 φ conjugate(q2) is zero. The attempted normal self-test is strictly positive, exactly 16π². Set V=χ(r)e_r with χ(r)=(r−a)/(b−a). It vanishes on Γ1 and equals ν2 on Γ2. For any radial f,

    [Δ,V·∇]f=2χ'f''+(χ''+2χ'/r+2χ/r²)f'.             (11)

Lemma 1 therefore gives exactly

    ∫Ω conjugate(φ)[Δ,V·∇]φ=−16π².                   (12)

This can also be checked without using Lemma 1: let w=χφ'. The radial Wronskian satisfies

    d/dr {r²[conjugate(φ)w'−w conjugate(φ')]}=r²conjugate(φ)Lw.

At the inner endpoint the expression vanishes because φ(a)=χ(a)=0; at the outer endpoint it is −b²|φ'(b)|². Multiplying by 4π gives (12). Thus the actual nonzero normal density is detected, but the forcing pairing is exactly the opposite quantity. Removing that forcing would require the impossible correction (4).

For ρ=1, inequality (5) becomes

    ||U1^h|Γ2−q2||_L²(Γ2) ≥ 4π

for every actual smooth Herglotz test h on this unchanged pair. No finite-mode approximation is used. This calibration preserves the full E and physically realizes the failed test. It is **not** a counterexample to the unit-plane problem.

The permitted-interpreter script `normal_test_check.py` checks the endpoint coefficient exactly and gives an independently evaluated radial quadrature as a diagnostic only. The proof of (10)–(12) is analytic above and does not rely on a floating-point residual.

An actual numerical replay caught the erroneous minus sign in the first draft of (11). The Cartesian commutator and Green identity were unchanged; the radial specialization had omitted the two tangential Hessian contributions. The rejected draft and its genuine failed output are preserved as `NORMAL_TEST_PROOF_REJECTED_V1.md` and `NORMAL_TEST_CHECK_REJECTED_V1.json`. Formula (11) above is the repaired version, independently checked by differentiating the radial operator f''+2f'/r.

## Sources and novelty boundary

The local symmetry classification is classical. The relevant primary source was downloaded, extracted and read, including its derivation (equations 22–44): Michael Tsamparlis and Andronikos Paliathanasis, *Symmetries of second-order PDEs and conformal Killing vectors*, paper_id `Tsamparlis-Paliathanasis-2015`, arXiv `1501.06047`, theorem_id `Theorem 2`, https://arxiv.org/abs/1501.06047 .

Its stated n>2 Klein–Gordon result is: for Δ_g u+W(x)u=0 on an n-dimensional metric background, Lie point symmetries have generator ξ^i∂i+[((2−n)/2)ψ+a0)u+b]∂u, where ξ is a conformal Killing vector with conformal factor ψ (L_ξ g=2ψg), b solves the same equation, and ξ·∇W+2ψW−((2−n)/2)Δ_gψ=0. Here a0 is constant. In this source, “Klein–Gordon” includes Riemannian Laplacians with a scalar potential; it does not mean a Lorentzian scattering boundary condition. Set the metric Euclidean, n=3 and W=k². Euclidean conformal factors are harmonic, so the constraint forces ψ=0. The induced homogeneous differential operator has the sign convention used in Lemma 3 after the usual infinitesimal pullback; the independent commutator proof avoids any sign reliance on that conversion. The additive solution symmetry b is an inhomogeneous addition and is not a linear differential test P.

This theorem supplies context, not a black-box proof of the present application. The Green/commutator identity is a Rellich-type calculation, also classical. The packet's new work is their exact application to the proposed physical normal-test repair, the complete retained inner sources and full E obstruction, and the explicit actual resonance return (10)–(12). No world-originality claim is made. N(E), shell matching, two-phase rank, and the old radial resonance itself are not registered as new discoveries.

## Original terminal effect and first open arrow

The normal self-pairing is indeed nonzero, but equal original far fields do not make it vanish. At the original hypothetical nested match, its nonzero value is precisely the compatibility obstruction to converting that normal test into an admissible homogeneous physical test. This closes the specific failed arrow “normal differentiation restores a positive test without changing its equation or original inner sources.” It gives no contradiction to the original match and does not construct one.

The first remaining physical arrow is: obtain a new constraint on the actual unit-plane q2∈N(E) using a test or representation whose extra source terms are controlled, rather than discarded, strongly enough to exclude that actual membership. The current first-order homogeneous normal-lift route cannot do this. No claim is made about the arbitrary nonnested original class.
