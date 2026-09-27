# Actual nonlinear correction of the seven nonradial resonant residual coordinates

AUTHOR_RESEARCH draft. RH_MODE=RETHLAS_ONLY. This file is a separate follow-through and does not alter any frozen earlier packet. It concerns an auxiliary radial-plus-plane incidence near the explicit spherical seed. The original fixed-plane inverse problem remains unresolved.

## 1. Fixed chart and precise objects

Use the exact seed, all normalizations and the real shape chart of `RESONANT_SCHUR_ADDENDUM.md`: A=√(4π), inner dimensionless radius x, outer radius y=x+2π, real graph pair f=(f_a,f_b), and actual common incidence Iε=I0+ε(p_d−I0). Let

    X=C^(m,α)(S²;R)×C^(m,α)(S²;R),  m≥5, 0<α<1,
    Y=L²(S²;C), viewed as a real Banach space,
    Δ(f,ε)=F_b(f_b,ε)−F_a(f_a,ε).

Δ is the complete actual scattered far-field difference. On a fixed sufficiently small graph ball it has the exact affine-incidence form

    Δ(f,ε)=Δ0(f)+εΔ1(f),                              (1)

where Δ0,Δ1:X→Y are real analytic. This follows from the fully proved fixed-domain variational inversion in R1 `NONLINEAR_RATE_BARRIER_PROOF_V2.md`, section3, read in full. The coefficient inverse has an operator-norm convergent Neumann series on a fixed ball. Differentiating that series gives uniform bounds for derivatives through order three on a smaller fixed ball. Thus the derivative estimates below are uniform in all graph functions in that ball, not just along a fixed finite cutoff.

Let T:R⁷→X be the fixed injection of the seven real degree-three kernel controls, with coordinates identified with the imaginary phase-normalized shell eigenfields as in the Schur addendum. Every Tκ is real and consists only of degree-three harmonics on both walls. Let C3:Y→R⁷ be the fixed reference real degree-three cokernel functionals defined there. This bounded map extracts one real residual coordinate per degree-three angular mode; it does not extract the entire complex degree-three residual.

The complete full-E calculation gives

    D_fΔ(0,0)T=0,
    C3D_fΔ(0,0)=0,

and the explicitly certified matrix B3 in the Schur addendum is invertible. This is the seven-by-seven restriction of the full eight-dimensional resonant calculation, with the radial optical row handled separately by `RADIAL_OPTICAL_COMPATIBILITY.md`. No physical eigenfunction is projected out of an argument about the original full data.

For η=|ε|>0, let N=N(η) be the largest integer such that D_N=(2N−1)!!≤η^(−1/4). Let h^N be R1's actual real finite correction with all resonant parameters chosen zero, and set

    f_N=εh^N,   δ_N=||f_N||_X.

The exact R1 estimates are

    δ_N=η^(3/4−o(1)),
    ||Δ(f_N,ε)||_Y≤η^(3/2−o(1)).                     (2)

Notation η^(p−o(1)) means that for every τ>0 there is a fixed Cτ and a smallness threshold with the corresponding quantity at most Cτ η^(p−τ). The cutoff may jump with ε; no differentiability of N(ε) is required.

## 2. The initial projected residual is uniformly O(η²)

The required sharper bound is

    |C3Δ(f_N,ε)|≤Rη²                                (3)

with a fixed constant R independent of N=N(η), for all sufficiently small η. The carrying R1 proof is to be named after its exact version is read before this draft is frozen.

Here is the mechanism and independent consistency check. The simultaneous second derivative at the spherical seed has actual wall value

    −2h_j^N ∂r v_j^H−(h_j^N)²U0''.

The normalized second term is real. For every retained degree ℓ≤N, the normalized combined first field e^(ix)v_j^H is real throughout the radial interval, so its normal derivative contributes no imaginary part. Only its actual unmatched plane-response modes ℓ'>N can contribute to C3. On a sphere these normal coefficients are

    −iα_(ℓ')k/[z_j²H_(ℓ')(z_j)],  z_j=kr_j.

The Wronskian gives this exact formula; no arbitrary normal load is substituted. Harmonic selection requires |ℓ'−ℓ|≤3, leaving only a bounded number of pairs with N−2≤ℓ≤N<ℓ'≤N+3. For the same wall, the product of the real control coefficient and the actual tail normal coefficient is bounded by a fixed multiple of

    (2ℓ+1)(2ℓ'+1) z_j^(ℓ'−ℓ−1) D_ℓ/D_(ℓ').

The Gaunt pairing with a normalized degree-three harmonic is at most

    4π||Y3||∞ /√[(2ℓ+1)(2ℓ'+1)].

Since ℓ'>ℓ,

    √[(2ℓ+1)(2ℓ'+1)] D_ℓ/D_(ℓ')
       ≤√[(2ℓ'+1)/(2ℓ+1)],

which is uniformly bounded for ℓ'−ℓ≤3. The fixed wall-power factor is also uniformly bounded. This yields a uniform bound on the projected quadratic derivative. Affine incidence and the fixed analytic chart give remainder C(δ_N³+ηδ_N²), which is o(η²) by (2). The projected first-order residual is exactly zero because N≥6. Together these give (3), without changing any mode of the physical incident field or deleting its unmatched tail.

## 3. A uniform inverse for the actual moving-cutoff seven block

Define the ACTUAL finite-dimensional nonlinear map

    Φε(κ)=C3Δ(f_N+Tκ,ε),  κ∈R⁷,
    Hε=DκΦε(0)=C3D_fΔ(f_N,ε)T.

The analytic derivative Taylor formula from (1) gives

    Hε=C3D_f²Δ0(0)[f_N,T·]
             +ε C3D_fΔ1(0)T+Eε,
    ||Eε||≤C(δ_N²+ηδ_N).                            (4)

There is no independent η² remainder: the incidence dependence is exactly affine, and Δ1 is differentiated only to first order in f here. Also C3D_fΔ0(0)T=0 by the kernel condition.

The exact harmonic selection calculation in the Schur addendum makes the displayed linear coefficient **exactly** −εB3 for every N≥6. Hence

    Hε=−εB3+Eε,
    ||Eε||/η≤C(δ_N²/η+δ_N)→0.                       (5)

This is uniform for the moving cutoff, not an application of a fixed-N little-o estimate. Put β=||B3^−1|| in the chosen fixed finite-dimensional norms. For small enough η,

    ||Hε^−1||≤2β/η.                                 (6)

No inverse of the infinite-dimensional nonresonant shape map is asserted.

## 4. The crucial actual parity cancellation

For any κ,λ∈R⁷,

    C3D_f²Δ(0,0)[Tκ,Tλ]=0.                           (7)

To prove this, use the actual spherical shape-derivative fields. The seed total field and its normal derivatives are radial. The first pure-shape fields for Tκ,Tλ have only degree three and are odd under θ↦−θ. The mixed wall value on each reference sphere is

    −(Tκ)_j∂r vλ_j−(Tλ)_j∂r vκ_j
                  −(Tκ)_j(Tλ)_j U0''.

Each product is even. The actual outgoing exterior solution for an even boundary value on a sphere is even, by reflection and exterior uniqueness. Thus its far field has no degree-three component, proving(7). This argument retains both walls and the exact physical shape derivatives; it is not a generic vanishing-Hessian assumption.

Uniform analyticity, (7), and affine incidence now imply, for |κ|≤r,

    ||Dκ²Φε(κ)||≤C(δ_N+η+r).                         (8)

The fixed norm of T is absorbed in C. The estimate comes from the uniformly bounded third f derivative of Δ0 and second f derivative of Δ1 on the fixed chart.

Without (7), a bound merely of order one on the Hessian would produce a contraction factor of order r/η. At the necessary radius r=O(η), that factor need not be small. Thus the actual parity cancellation is a necessary ingredient of the present proof.

## 5. An actual finite-dimensional contraction

Let R be the fixed residual constant in (3). Choose a fixed M>4βR and set r=Mη. On the real closed ball |κ|≤r define

    Tε(κ)=κ−Hε^−1 Φε(κ).

This map uses the actual physical response Δ, not a quadratic surrogate. Equations(3),(6) give

    |Tε(0)|≤2βRη<r/2.

By(8),

    ||DTε(κ)||
      ≤(2β/η) C(δ_N+η+r)|κ|
      ≤2βCM[δ_N+(M+1)η]→0.                          (9)

For all sufficiently small η the last expression is at most1/2. Then

    |Tε(κ)|≤r/2+(1/2)|κ|≤r,

so Tε is a contraction of the closed real ball into itself. The Banach fixed-point argument can be proved directly by starting at κ0=0: successive differences decrease geometrically, hence the iterates are Cauchy in R⁷, their limit lies in the closed ball, continuity makes it a fixed point, and the same strict Lipschitz bound makes that fixed point unique in the ball. Denote it κε. It satisfies

    |κε|≤Mη,
    C3Δ(f_N+Tκε,ε)=0.                                (10)

Thus a genuine nonlinear seven-coordinate correction exists, with size O(|ε|), for every sufficiently small nonzero real ε. This is a mathematical existence/convergence proof using the actual scattering map; no PDE solver has been run and no numerical value of κε is claimed.

## 6. Admissibility and the remaining complete residual

Set f̃ε=f_N+Tκε. These are real finite-harmonic graph functions. Since ||Tκε||_X≤Cη,

    ||f̃ε||_X≤η^(3/4−o(1)).                           (11)

For small η the two radii stay positive and their gap stays positive. Each graph is a complete C-infinity embedded sphere, with a bounded interior and connected exterior. The obstacles remain distinct. No limiting nonsmooth obstacle is used.

The full physical far-field change caused by Tκε obeys

    ||Δ(f_N+Tκε,ε)−Δ(f_N,ε)||_Y
       ≤C(δ_N+η+|κε|)|κε|.                          (12)

Indeed integrate D_fΔ along the segment and subtract D_fΔ(0,0)Tκε=0; the uniform analytic derivative bound gives(12). Equations(2),(10) therefore imply

    ||Δ(f̃ε,ε)||_Y≤η^(3/2−o(1)).                     (13)

All unprojected angular data remain in this bound. Only the seven real reference cokernel coordinates in(10) have been solved exactly. This does not make the complete complex degree-three component zero, nor the full far field zero.

Moreover the resulting full residual is nonzero for all sufficiently small η, using R1's checked local static rate barrier: for every γ>2/3 and C0<∞, exact equality is impossible for real admissible graph pairs of size at most C0η^γ near this seed. Choose τ<1/12 in(11), so γ=3/4−τ>2/3. The corrected graphs obey that bound, and hence cannot be an exact full same-data pair. This invocation uses the complete proof of `NONLINEAR_RATE_BARRIER_PROOF_V2.md`, which was read; it does not use a verifier verdict as a premise.

The optical identity still holds for these actual fields. The radial residual equation is locally redundant **if all the remaining complete projected equations are solved**. Equation(10) solves only seven of those equations, so it cannot be combined with optical redundancy to declare full equality.

## 7. Scope and first remaining physical arrow

This closes a specific new finite correction step: the moving-cutoff actual seven block is uniformly invertible at scaleη, its parity-controlled nonlinear map contracts on a radiusO(η), and a real admissible graph correction kills its seven actual reference cokernel coordinates exactly. No all-mode inverse, full residual root, repeated contraction with uniform constants, smooth endpoint continuation, or original coefficient-one-plane counterpair follows.

The first remaining arrow is to control the remaining complete projected residual in the actual nonspherical geometry, with real wall corrections and geometry bounds that can escape the already excluded local size rate. The incidence here is Iε near the auxiliary radial seed, not p_d at ε=1.

## 8. Dependencies and evidence

Carrying inputs: R1's complete fixed-chart analytic proof and actual one-step construction (versions2 and3 respectively); R1's new uniform projected-residual proof once read and bound below; R3's complete exact mixed block and parity calculations; the supplied exact rational interval certificate for B3. The primary source for the actual first shape derivative is Kirsch1993DomainDerivative, Theorem2.1 and following remarks, DOI10.1088/0266-5611/9/1/005, whose exact statement and complete proof are recorded/read in the preceding packets. The stronger analytic derivative estimates are derived directly from the fixed-domain inverse, not attributed to a first-derivative theorem.

Native theorem search was performed for this follow-through; its unrelated results supplied no imported theorem. No new model, descendant, independent verifier, solver, installation, service, Git or Goal action was performed.

The main theorem will be frozen after the exact projected-residual source is read and linked. Original status: UNRESOLVED.
