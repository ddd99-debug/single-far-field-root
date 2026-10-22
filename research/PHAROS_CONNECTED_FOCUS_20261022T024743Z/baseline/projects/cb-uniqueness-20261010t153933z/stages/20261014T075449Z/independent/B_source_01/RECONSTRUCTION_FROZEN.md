# B06 statement-first reconstruction — frozen before author proof

Checker: sub50, activation 20261014T075449Z. Advice only. Clock sampled immediately before preparing this file: 2026-10-14 13:02:59 UTC. The separate FREEZE_RECEIPT.txt records the actual post-write UTC time and SHA-256. This file is not to be revised after that receipt.

## Exposure and exact scope

Read first: control/TASK_B_SOURCE_CHECK_01.md and authors/B/round06/STATEMENT.md (SHA-256 9b8f6f47d04173003d7821c6958837cca4ae78059a698990321dc06237def1bb). Then the required current MAIN_INSTRUCTIONS and fixed TASK/MATH_TARGETS. Those protocol documents expose historical A/B/N summaries. No B06 PROOF, WHOLE, SOURCE_READINGS, FAILED_TESTS, SOURCE_COMPARISON, main mathematical advice, author reports, GM evidence, or old independent reports has been opened. Generic OPERATOR/GUIDANCE was not read. Directory/file names were seen while locating dependencies.

Native fact_search and one exact with-proof fact_get both returned tool errors; neither was retried. Per task, I used the six exact graph objects and authenticated stage bindings. Binding records include verifier summaries for accepted inputs; these are exposure, not independent confirmation of B06. Consequently this is a new nonauthor statement-first reconstruction with disclosed protocol and accepted-proof exposure, not a claim of strict blinding or operating-system isolation.

Carrying accepted proofs actually read before freeze:

- edce6d1507222d53: proof §0 and §2, the one-obstacle source/FF4 representation, zero-extension equation, equality only in E, and direct outgoing uniqueness. Graph SHA ecdabac80353ce2c1c3637b8604db63843e36fdb1ffc2788ed48864885becb4c.
- e134fee5ad2d6fa8: proof §§1–3, §5 and source appendix, lawful common jets, undivided first row and finite actual phase order. Graph SHA a197d9f702c8b3fd7c5886f801aa7c6ba7aab93f4d089d6cbfcce64b8b48ec05.
- 2c98210dc59fde04: proof §§1–3 and §7, actual two real phases, full finite boundary order, conormal-to-field jet induction and exposed-curve entrance. Graph SHA 60ab6762456a3b3a2242c3d5804d74dcaa866a502fbd3d5e8759244601886bf3.
- 352e15c5acb74e86: proof §§1–4 and §6, full gauged operator, full raw successor, finite all-degree recurrence and flatness induction. Graph SHA 7c1e2bf1dc5e14fc5bffd9c98a3f58e79b5a8970510a7c2923ebf0c5a9cf214e.
- 13151e527ea18cb0: proof §§2–6, entire zero-arc row including both wall substitutions and projection. Graph SHA c1e1937641bb6cc3ae28275eb928aac2049e872db79dc032bc3d7ee3300c691e.
- d7d67e80115d22f9: statement, proof §§1–5 including §1.1 and §3.1, and Appendix A. Graph SHA 2af7a3eb3d392a76bf3046a21e6aacedb192b403b13a0ce6462cb8e584edfded. A short tool-output truncation inside §3 was explicitly reread. Its regular-C same-origin endpoint restriction supplies n≥6 and w0≠0, with no adjacent-component assumption.

The unrelated portions of accepted facts are not claimed fully read. An initial concatenated read was truncated, so it is not counted as full reading. The carrying sections above were subsequently displayed separately. All six measured graph hashes match the applicable baseline or current acceptance bindings. I have not imported B04, A04 or N's strict-nesting theorem.

## 1. Entrance and scope of the theorem

The fixed unit plane and connected own exterior make every nonzero constant real phase of U nontrivial: along Rd its plane contribution oscillates with fixed amplitude while the scattered contribution is O(R^-1). Equality of complete far fields identifies U1 and U2 in E only. At an exposed transverse crossing the connected common fluid quadrant lies in E; smooth boundary limits give identical full edge jets. Both actual wall substitutions hold for these jets without imposing any equation in the fourth material sector.

Normal degrees below the least nonzero section n vanish identically on the negative arc, hence all their t derivatives are zero at the endpoint. The lowest homogeneous normal polynomial is harmonic and vanishes on both tangent axes; thus n is positive even and Wn=A Hn. The complete accepted zero-arc row is κn Ln A=0. C(0)≠0 makes it a regular real second-order equation through the endpoint. Two independent real solutions have nonzero endpoint Wronskian. The accepted endpoint rank argument, including accumulating twist components, supplies n≥6; it does not make lower coefficients vanish on the positive side.

## 2. Independent finite recurrence and the representative defect

Let ρ=xX+yY, h=1−ρ, J=−Y∂X+X∂Y, D=∂t−τJ, β=Dρ, K=x²+y². The gauged operator is

    P=Δperp + D(h^-2 D) + k² + K/(4h²)
                         + (Dβ)/(2h³) + 5β²/(4h⁴).

Its homogeneous degree-a part Qa outside Δperp is obtained by expanding the three geometric series. At degree r use Gr=−Σ(a=0..r−2) Qa Wr−2−a. Decompose Gr into R2^q Hl and R2^q Cl, and invert Δperp with the multipliers 1/[4(q+1)(l+q+1)] while raising q by one. This gives a particular polynomial with no top harmonic. The exact wall shift from all lower Wℓ is

    S_i,r=Σℓ<r Σq=1..ℓ (∂wi^q Wℓ)(vi)/q! · [u^(r−ℓ+q)] fi(t,u)^q.

First-wall substitution fixes Cr. The second fixes Hr in odd degree and gives the even compatibility

    Πr Gr+r(S1,r−(−1)^(r/2)S2,r)=0.

This is finite algebra at every chosen r and uses all actual wall coefficients. The contribution of zj Hj and its entire next odd response −jzj[a Cj+1+e Hj+1] is Kj Tj zj. All lower differential loads must be kept.

A specific correction is necessary if the accepted averaged raw n+2 representative is used to define a second-order Rn. Put M=n+1, j=n+2, r=n+4, L=n+3. Its averaged cosine coefficient is Bn=n[(f−b)/2+M ae]A, while the first-wall coefficient is −nbA+nM aeA−Q with Q=n(2τA′+τ′A)/(4M). Their difference is

    γ=−n Tn A/(2M).

This cosine defect has no first-normal derivative on either tangent ray, so it produces no extra odd n+3 response. Its full contribution to the next row is

    Hdef γ=−r/(2L){γ″+[V0−j²τ²+LMj(a²+e²)]γ},  V0=k²+K/4.

Using the first actual row, γ=Fn/[2(n+2)]. Thus the raw second-order Rn may be retained only if Hdef(Fn/[2(n+2)]) is transferred into the complete lower load. In particular Fn″ and derivatives of every geometric coefficient inside Fn remain. Without this correction the claimed globally second-order Rn in the harmonic-free first-wall convention would be suspect. This explicit formula is a priority check against the author's proof.

Since τ,δ and all their jets vanish at 0, the accepted zero-arc reduction gives the entire endpoint jet Rn=κn Ln, not just the top coefficient. The complete lower loads are flat there.

## 3. Adjoint and current reconstruction

For R=c2∂t²+c1∂t+c0 the scalar Lagrange boundary term is

    c2β A′+[c1β−(c2β)′]A.

The T rows add KnταA and KjτβZ. Any lower differential term fℓ∂t^ℓz contributes the exact finite boundary sum Σq=0..ℓ−1 (−1)^q(fℓβ)^(q) z^(ℓ−1−q). At 0 these lower terms vanish by flatness. The formal T adjoint is −τ∂t−τ′/2+(m+1)δ.

The Z coefficient in a homogeneous adjoint of the finite system must obey Tj*β=0. On every component where τ≠0, any two such smooth β solve the same scalar first-order ODE, so β0β1′−β1β0′=0. Nonzero-twist points approach 0, and continuity gives the same identity at 0, independently of whether an adjacent interval exists. The two endpoint row determinant is c2(0)² times this Wronskian. Earlier adjoint equations can restrict the set further but cannot evade this last equation. This proves exactly the stated finite smooth-adjoint limitation, not a limitation on every conceivable source comparison.

Conversely c2(0)=κnC(0)≠0 gives two regular R* solutions with independent endpoint data, hence a nonzero endpoint determinant. Green's identity must then retain the Z forcing and all lower loads. For a compactly supported moment functional, move the finite A derivatives onto its real kernel and solve R*β=that kernel with zero right terminal data. A regular second-order fundamental matrix on a fixed neighborhood gives only polynomial losses in the scale R from cutoff derivatives. Products of those bounds with lower-flat or τ-flat coefficients are O(R^N) for every N. The nonflat contribution can therefore occur at the left zero-arc boundary, together with any direct Z/source-tail terms; there is no estimate for an inverse divided by τ.

Multiplying the two actual rows by conjugate(A) and taking imaginary parts gives exactly

    Kn τ wA=−Im(conj(A)Fn),
    (c2wA)′+(c1−c2′)wA=−Im(conj(A)[KjTjZ+Gn]).

For the PDE current the transverse divergence plus D of Im(conj(W)h^-2 DW) is zero. Differentiating t produces P(Wt)=−[∂t,P]W; [∂t,D]=−τ′J, ∂t(h^-2)=2ρt h^-3, and the full potential derivative must be kept. Iterating uses the full binomial commutator sum. Localization produces the annular derivatives of the cutoff. For a Cartesian vector field V=b·∇, [L,V]=2(∂i bj)∂ij+(Δbj)∂j. Applied to a zero extension, Hessians also have wall delta terms and differentiated sources can have delta-prime terms. A proof omitting these interface terms would not establish the claimed full comparison.

## 4. The two exact moment determinants

The accepted source convention is L U_i^0=qi δΓi and LΦk=−δ. Therefore Lw=S, L(χRw)=SR+fR. The difference w is compactly supported because it vanishes outside a ball, but hidden-fluid values are retained. For any entire Helmholtz φ, distributional integration by parts gives <SR,φ>=−<fR,φ> exactly.

At the endpoint use Cartesian frame (e1,e2,T), σ=(−1)^(n/2). The leading signed densities in wall parameters are nA r^(n−1) on wall 1 and σnA r^(n−1) on wall 2. In particular φ0=Cn−1(ξ) kills the leading wall-2 term, and φ1=z Cn−1(ξ)+higher gives the extra t factor. Radial parity kills constant-A contributions to the second moment at its first two relevant orders; A′t supplies the first nonzero term. This yields S5 with positive In,Jn and determinant n²InJn w0 R^(4n+2).

The Herglotz densities are independently normalized by ∫θiθj=4πδij/3 and ∫θiθjθkθl=4π(δijδkl+δikδjl+δilδjk)/15. Their Taylor series give ψ0=ξ1+O(|ξ|³), ψ1=zξ1+O(|ξ|⁴). The same parity argument gives S6 with I-hat_n,J-hat_n and determinant n² I-hat_n J-hat_n w0 R^(2n+6). Complete source tails are not zero: a legitimate proof must express them as exact remainders and show only the displayed asymptotic order.

## 5. Full radiation, cutoff corrections and limiting profiles

The kernel identity ∫S² exp(ikω·(x−y))dω=4π sinc(k|x−y|) gives the four-wall signed Gram S7 by Fubini. Real densities imply F(−ω)=conj(F(ω)), making the Gram real. The two Herglotz functionals are orthogonal, with squared norms 3/(4πk²), 15/(4πk⁴). Projection therefore gives det G≥[16π²k⁶/45]det(P)², which has exactly the exponent and constant in S8.

The upper bounds require more than this positivity. The local leading source density is odd in r, so the radiation is O(R^(n+2)). After a constant phase rotation A(0)=a*>0, the other phase has A_I(0)=0. Its possible next order R^(n+3) also integrates to zero by total parity; the n+2 free harmonic has odd conormal degree n+1, so it does not produce an earlier monopole. Hence its entire radiation is O(R^(n+4)). Together with the determinant lower bound these yield both singular scales in S9.

The curvature cancellation in the leading real monopole is essential. To first order,

    q1 dS1=nA[r^(n−1)+{−(n+1)e−x/2}r^n+...]dt dr,
    −q2 dS2=σnA[r^(n−1)+{(n+1)a−y/2}r^n+...]dt dr.

Wall 1 has |Y1(t,r)|²=t²+r²−x t²r+O(4); wall 2 has the same formula with y. Thus the first radial-cutoff correction cancels the −x/2 and −y/2 terms, using

    ∫ (χ′(s)/s)t²r^n dt dr=−∫χ(s)r^n dt dr.

The resulting monopole is n(n+1)A(σa−e)I-hat_n and dipole is nA I-hat_n(e1+σe2), giving the first S11 profile including c_geo.

For the rotated imaginary phase the degree-n density b*t r^(n−1) has no monopole or dipole contribution at the earlier orders. Its quadratic Fourier term has only the mixed tr term surviving parity; it gives exactly −k²n b*J-hat_n (T·ω)(v_normal·ω). It is a nonzero trace-free spherical quadratic harmonic. All terms of degree three or more in the Fourier expansion are too high or integrate to zero at this order. The remaining order R^(n+4) terms are a real monopole m* and an imaginary dipole −ik p*·ω.

An independent finite prescription for these constants is as follows. Expand the entire signed density χ(|Y_i(Rt,Rr)|/R)qi^I(Rt,Rr)Ji(Rt,Rr) as R^n a_i,n+R^(n+1)a_i,n+1+R^(n+2)a_i,n+2+..., and Y_i(Rt,Rr)=R yi,1+R²yi,2+.... Then

    m*=Σi εi ∫a_i,n+2,
    p*=Σi εi ∫(yi,1 a_i,n+1+yi,2 a_i,n).

Here εi is included only once, either in a_i or in the sum; this displayed version uses unsigned a_i. These are coefficient extractions from the actual finite jet through field degree n+3, with cutoff, area, geometry and forced n+2 section included. No formal convergence or prescribed source is required. The exact higher-source tail remains higher order by smooth Taylor estimates.

The free successor z*=Im Z(0), j=n+2, has σj=−σ. Repeating the real leading-profile computation for that entire column gives

    j I-hat_j z*[(j+1)(−σa−e)−ik(e1−σe2)·ω],

which is S14. Z′ terms have t r^(n+1) parity at the only possible order and vanish; higher derivatives cost higher powers. The two normal vectors v=e1+σe2 and u=e1−σe2 are orthogonal and both have squared norm two.

## 6. Exact determinant, convexity and compensation

Spherical degrees 0,1,2 are orthogonal, and ∫(T·ω)²(v·ω)²=8π/15. Taking the Gram determinant of the two profiles gives exactly S12. Dropping only the nonnegative degree-0/1 Gram contribution gives S13. This is stronger than the two selected test-function lower bound and is compatible with it.

Put c=(n+1)(σa−e), cs=(n+3)(−σa−e), d=k²/3. The coefficient of the successor scalar squared inside the lower-degree determinant, after its positive normalization j² I-hat_j², is

    (c²+2d)(cs²+2d)−c²cs²=2d(c²+cs²+2d)>0.

This proves strict convexity without claiming the physical successor can be optimized. The nonzero quadratic harmonic is unaffected by z*.

The entire original signed source has zero radiation: either use the compact w and LΦ=−δ, or its two original single-layer representations. This also holds separately for the two real phases, since L is real and their zero extensions are compact. Thus the complete complementary source and fR each have far field −FR. The four-column Gram is exactly [[G,−G],[−G,G]], rank two. It is not a small-remainder decomposition, and positivity of its local block is compatible with the original pair.

## 7. Frozen assessment and outstanding checks

Every stated conclusion has a reconstructed mechanism. This is not yet a verdict on the author's complete proof. Priority audits after freeze: the explicit cosine-defect formula and all lower derivatives; exact regular-adjoint source kernels and terminal signs; full curved-current/interface commutators; both moment parity arguments with area/cutoff errors; the complete source coefficient extraction for m*,p*; the full upper radiation estimate; and exact complementary/annular cancellation. These may still expose an error even though the high-level structure is coherent.

The first unpaid GENERAL implication is explicitly outside this theorem: an independent incompatible original-source restriction, for example o(R^(4n+12)) for the whole radiation determinant. The necessary positive determinant and its compensating sources do not provide that bound. No endpoint pair exclusion, general X/N/CB/SC theorem, native acceptance, or novelty conclusion has been reconstructed.
