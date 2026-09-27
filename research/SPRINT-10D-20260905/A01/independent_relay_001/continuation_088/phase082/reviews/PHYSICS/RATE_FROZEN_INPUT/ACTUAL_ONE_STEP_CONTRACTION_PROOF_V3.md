# A legal nonlinear one-step correction in the actual radial-plus-plane system

Version3. Both frozen earlier versions are preserved byte-for-byte. This version adds an admissible C-infinity limiting-pair qualification to the conditional iteration discussion in section7; the finite-step theorem is unchanged. All nonlinear-field dependencies below refer specifically to `NONLINEAR_RATE_BARRIER_PROOF_V2.md`, including its explicit material-to-Eulerian derivative bridge.

AUTHOR_RESEARCH, independently unverified. RH_MODE=RETHLAS_ONLY. This proof is a complementary quantitative construction to the frozen local2/3 rate barrier; it is not an exact same-data counterpair and does not reach the original pure-plane endpoint.

## 1. Exact selected statement

Use the fixed k,d and explicit high-E radial seed of `NONLINEAR_RATE_BARRIER_PROOF_V2.md`: M=√(4π), 0<A<5/6, B=A+2π, a=A/k, b=B/k, I0=M j0(k|X|), Iε=(1−ε)I0+εp_d. The reference balls have the same actual radial scattered field, and their actual normal derivatives are q_a=M exp(−iA)/a and q_b=M exp(−iA)/b.

Fix m≥5, α∈(0,1) and X=C^(m,α)(S²;R). For every sufficiently small real ε≠0 there are EXPLICIT real finite-harmonic graph functions f_a(ε),f_b(ε) defining positive nested complete smooth radial-graph obstacles with connected exteriors, such that for every τ>0,

    ||f_a(ε)||_X+||f_b(ε)||_X ≤ Cτ |ε|^(3/4−τ),             (1.1)
    ||F_a(f_a(ε),ε)−F_b(f_b(ε),ε)||_(L²(S²))
                            ≤ Cτ |ε|^(3/2−τ).              (1.2)

Here F_j is the complete complex far field of the ACTUAL physical sound-soft response to the full Iε. The constants and smallness threshold may depend on τ and the fixed chart. No incoming mode is truncated. The ratio of this residual to the reference pair's residual tends to zero. For all sufficiently small ε the constructed residual is nevertheless nonzero, by the frozen2/3 rate barrier.

The construction and estimates are analytic, with no PDE solver or numerical residual substituted for the actual response. They establish one genuine local nonlinear contraction of the residual, not an exact nonlinear root, an iterative convergence result or a path to ε=1.

## 2. Explicit finite correction

Let P_ℓ denote the Legendre polynomial relative to the original axis d. The actual incident derivative p_d−I0 has coefficients

    α_ℓ=(2ℓ+1)i^ℓ−M·1_(ℓ=0)

multiplying j_ℓ(kr)P_ℓ(θ·d). Define C_ℓ=exp(iA)α_ℓ and the real radial combination

    w_ℓ(z)=Re(C_ℓ)j_ℓ(z)+Im(C_ℓ)y_ℓ(z).

For an integer N≥1 set

    h_a^N(θ)=−a/M Σ_(ℓ=0)^N w_ℓ(A)P_ℓ(θ·d),
    h_b^N(θ)=−b/M Σ_(ℓ=0)^N w_ℓ(B)P_ℓ(θ·d).                (2.1)

These are real smooth normal graph directions. In each retained degree choose the common outgoing first-variation coefficient

    t_ℓ=−i exp(−iA) Im(C_ℓ).

Then exp(iA)[α_ℓj_ℓ+t_ℓH_ℓ]=w_ℓ is real at both walls, and its boundary values equal −exp(iA)q_j times the specified real velocity coefficients in (2.1). Exterior uniqueness on each reference ball identifies this with its actual physical first variation. Thus the two full far-field derivatives agree exactly in degrees≤N.

This choice is allowed at every shell-resonant degree as well: it selects the zero parameter in the exact real endpoint-matrix kernel, rather than projecting away that kernel. All other possible resonant motions remain unneeded choices. Degrees>N have zero wall velocity, but the original incident derivative and its full physical responses in those degrees remain.

## 3. A complete upper bound on the real graph control

Put D_ℓ=(2ℓ−1)!!. The elementary spherical recurrence estimate from the frozen proof gives, for every fixed z>0,

    |H_ℓ(z)|≤K_z D_ℓ/z^(ℓ+1),
    K_z=sqrt(1+z²)exp(z²/2).                                 (3.1)

Since w_ℓ(z)=Re(C_ℓ conjugate(H_ℓ(z))), its absolute value is at most |α_ℓ||H_ℓ(z)|. The actual plane coefficient satisfies |α_ℓ|≤C(1+ℓ), including the altered constant degree.

Here is an elementary sufficient graph-norm estimate without a hidden uniform harmonic bound. Write P_ℓ as a polynomial in μ. Its coefficient absolute sum S_ℓ obeys S_(ℓ+1)≤2S_ℓ+S_(ℓ−1), by the Legendre recurrence, with S0=S1=1. Thus S_ℓ≤3^ℓ. The coefficient absolute sum of its rth derivative is at most ℓ^r3^ℓ. Since μ=θ·d has bounded derivatives in a finite smooth sphere atlas, the chain rule gives

    ||P_ℓ(θ·d)||_(C^(m+1)(S²))≤C_m 3^ℓ(1+ℓ)^(m+1).

On compact S² the C^(m+1) norm bounds C^(m,α), so this estimate also bounds X. Combining it with (2.1),(3.1), summing finitely many terms, using D_ℓ≤D_N, and increasing fixed constants gives

    ||h_a^N||_X+||h_b^N||_X ≤ C K^N(1+N)^p D_N              (3.2)

for fixed C,K≥1 and a fixed integer p. In particular this is an upper estimate in the TRUE real graph chart needed by the nonlinear remainder. It is not merely a modal L² bound or a freely prescribed complex loading.

## 4. The complete omitted actual plane-response tail

In a degree ℓ>N the actual first wall velocities vanish. The outgoing reference-ball plane-response coefficient is therefore

    t_(j,ℓ)=−(2ℓ+1)i^ℓ j_ℓ(kr_j)/H_ℓ(kr_j).

The exact bounds |j_ℓ(z)|≤z^ℓ/(2ℓ+1)!! and |H_ℓ(z)|≥D_ℓ/z^(ℓ+1) give

    |t_(a,ℓ)−t_(b,ℓ)|
        ≤[A^(2ℓ+1)+B^(2ℓ+1)]/D_ℓ²
        ≤C K0^ℓ/D_ℓ².                                    (4.1)

These estimates were proved in the frozen rate proof by Rodrigues and the exact positive Hankel modulus polynomial. No large-degree asymptotic error is omitted.

The normalized far-field multiplier has modulus4π/k and the Legendre squared norm is4π/(2ℓ+1). Hence Parseval gives a squared tail bounded by a constant times

    Σ_(ℓ>N) K0^(2ℓ)/[(2ℓ+1)D_ℓ^4].                         (4.2)

The ratio of successive positive summands is at most K0²/(2ℓ+1)^4 and is eventually≤1/2. Thus, after enlarging constants to cover a fixed initial range,

    ||D_shape Δ(0,0)(h_a^N,h_b^N)+∂εΔ(0,0)||_(L²)
                        ≤C K1^N/D_N²,                     (4.3)

where Δ=F_a−F_b. Every degree>N is included in this convergent tail. Equation(4.3) does not replace the incident plane by its finite angular truncation.

## 5. Actual nonlinear recomputation and legal step

Define η=|ε| and choose N=N(η) to be the largest integer with

    D_N≤η^(−1/4).

For small η this integer tends to infinity, and

    η^(−1/4)/(2N+1)<D_N≤η^(−1/4),
    N=o(log(1/η)).                                         (5.1)

The last assertion follows from D_N≥N!≥(N/e)^N. Therefore every fixed K^N(1+N)^p is η^(−o(1)). Set the ACTUAL graph functions to

    f_a(ε)=ε h_a^(N(η)),      f_b(ε)=ε h_b^(N(η)).           (5.2)

Equation(3.2) proves δ(ε)≤η^(3/4−o(1)), which means exactly (1.1). In particular δ→0 in C² as well as X. For sufficiently small η,

    ||f_a||∞<a/2,
    ||f_a||∞+||f_b||∞<(b−a)/2.

Thus both radial graphs are positive and separated. Each is a complete embedded C-infinity sphere because it is a finite harmonic graph; its interior is bounded and its exterior is connected. The two obstacles remain distinct, since their radial gap is positive. No singular, unbounded, or limiting material replaces these actual finite graphs.

Apply the fixed-domain analytic field map of `NONLINEAR_RATE_BARRIER_PROOF_V2.md`, section3, to these ACTUAL deformed obstacles. That proof gives a uniform physical Taylor remainder, first in the field trace and then in the normalized full far-field L² norm:

    Δ(f,ε)=D_shapeΔ(0,0)f+ε∂εΔ(0,0)+R(f,ε),
    ||R(f,ε)||_(L²)≤C(δ²+ηδ).                              (5.3)

The physical derivative in (5.3) is precisely the one used in (2.1). To make that identification explicit, if Φ_t=Id+tE_j h_j and u_t=U_t∘Φ_t is the material pullback, then γ_inner dot u=0 while w=dot u−(E_j h_j)·∇U0 has γ_inner w=−h_jq_j and solves the outgoing homogeneous Helmholtz equation. The extension E_j is identically zero near the fixed outer sphere, so w=dot u there. Therefore the analytic pullback Taylor estimate and its outer-field/far-field remainder use the same physical Eulerian solution whose real boundary coefficients were matched in section2. These identities and the compact-exterior differentiation argument are proved in the cited version2, equations(3.4)–(3.5); no zero-trace material derivative is substituted for the physical boundary derivative.

The radial reference difference Δ(0,0) is exactly zero. Equations(4.3),(5.2),(5.3) therefore recompute the TRUE nonlinear full residual with the bound

    ||Δ(f(ε),ε)||_(L²)
        ≤η C K1^N/D_N²+Cδ²+Cηδ
        ≤η^(3/2−o(1))+η^(3/2−o(1))+η^(7/4−o(1)).           (5.4)

For every τ>0 this gives (1.2), after increasing constants and decreasing the smallness threshold. No simulated residual or formal Newton step is used in (5.3)–(5.4): (5.3) is an estimate for the actual outgoing physical solutions, uniform throughout the fixed graph neighborhood.

## 6. Strict contraction and simultaneous nonzero residual

At the undeformed pair, exact linearity in incidence and the common radial response give

    Δ(0,ε)=ε P,
    P=F_(B_a)(p_d)−F_(B_b)(p_d).

Here P is nonzero. For a sufficiently large degree the determinant j_ℓ(A)y_ℓ(B)−j_ℓ(B)y_ℓ(A)>0, proved explicitly in the frozen rate argument; hence j_ℓ(A)/H_ℓ(A) differs from j_ℓ(B)/H_ℓ(B). The actual plane coefficient is nonzero in that degree, so the corresponding far-field difference coefficient is nonzero. Consequently ||Δ(0,ε)||=η||P|| with ||P||>0.

Taking any τ<1/2 in (1.2) gives

    ||Δ(f(ε),ε)||/||Δ(0,ε)||≤Cτ η^(1/2−τ)→0.              (6.1)

Thus this is an actual strict nonlinear residual contraction for all sufficiently small η.

It cannot silently be an exact root. Choose, for example, τ=1/24 in (1.1): then δ≤Cη^(17/24), and17/24>2/3. The frozen nonlinear rate barrier excludes exact full-data equality in this graph neighborhood for all sufficiently small η. Hence the constructed residual is strictly positive even though it obeys (1.2).

## 7. Why no iterative or original endpoint follows

The reference modal system is diagonal only because the current seed is radial. After the first correction the actual geometry is nonspherical. No uniformly controlled real inverse for its new two-wall derivative, nor a uniform lower bound on the relevant singular directions, has been supplied. The new residual is also not the original plane target direction for which the finite correction was explicitly designed. Reusing its data-specific coefficient cancellation as if it applied to an arbitrary later residual would be false reasoning.

More sharply, an iteration converging in the same C^(m,α) chart to an admissible C-infinity limiting pair, with total graph size O(η^γ), γ>2/3, and with full residual tending to zero would contradict the proven local static barrier. The smooth-limit qualification is necessary for this invocation of the stated barrier: C^(m,α) convergence alone does not preserve C-infinity regularity. The actual far-field map is continuous in this chart by section5's analytic construction, so under the stated qualification the residual limit is the far-field difference of that admissible smooth limiting pair. Therefore any proposed such scheme must fail at least one of uniform correction control, convergence, the claimed residual limit, or the retained graph-size estimate. This argument does not identify an actual divergent sequence; it identifies the exact missing implication that a putative convergence proof would have to address.

The first unproved arrow is: control subsequent ACTUAL nonspherical two-wall residual corrections in a way that preserves admissibility and converges to full data equality, while escaping the excluded local size bound. The present one-step estimate does not establish that arrow. Moreover the incidence remains Iε with small ε, not the original p_d at ε=1. No continuation in ε to that endpoint, compactness, or original counterpair follows.

## 8. Dependencies and reproducibility

The real finite correction, fixed graph analyticity and outgoing-transfer bounds are fully proved in this R1 packet. The earlier complete physical shape derivative dependency is Kirsch1993DomainDerivative, Theorem2.1 and Remarks(a),(b), DOI10.1088/0266-5611/9/1/005, stated and context-checked in the frozen nonlinear proof after reading its full primary proof. No new external theorem is needed here. The exact original k,d and amplitude-one plane are unchanged inside the incident mixture.

To reproduce, use (2.1) as the finite real graph directions, choose N by (5.1), and apply the exact factorial and analytic-remainder bounds. There is no solver-dependent or floating-point claim. No original terminal theorem, independent fresh verification, or formalization is claimed.

Terminal verdict for this bounded author result: CHECKPOINT.
