# C004 — an all-order global-wall estimate and the exact source-growth threshold

AUTHOR_RESEARCH. This is the continuation after C002 finite interpolation and C003 complete-range closure. It is a quantitative ALL-ORDER/global step for the same continuous axial density. It neither supplies a sequence satisfying its budget nor presumes a matching geometry. No carrying review or novelty acceptance is asserted.

## Statement: fixed full analytic walls, not independent cap polynomials

Normalize k=1,d=e3. Fix L>0 and two strictly nested, real-analytic, axisymmetric positive radial graphs A,B, with the full real source segment |t|<=L strictly inside A and r_min>L. No reflection, near-seed or small-size hypothesis is imposed. In the real meridian write

    X_i(θ)=(r_i(θ)sin θ,0,r_i(θ)cos θ),  i=A,B.

Their REAL geometry is fixed in this statement. Smoothness at the poles and axisymmetry give analytic 2π-periodic meridian embeddings; θ->-θ is merely the same rotation surface, not equatorial reflection. Suppose a sequence h_n∈L²(-L,L) has total fields U_n=p+w_(h_n) whose COMPLETE pulled-back wall residuals

    R_(i,n)(θ)=U_n(X_i(θ))

vanish to order M_n at θ=0, where M_n→∞. These are derivatives of the residual on the SAME full analytic graphs. Matching arbitrary cap polynomials with no common global graph does not meet this premise.

There are explicit geometry-dependent constants C<∞ and q∈(0,1), independent of n and M_n, for which

    ||R_(A,n)||_H^(1/2)(∂A)+||R_(B,n)||_H^(1/2)(∂B)
       <= C(1+||h_n||_2) q^(M_n).                    (4.1)

Let F=U_A[p]|∂B be the ACTUAL fixed-geometry original-plane mismatch. Then

    ||F||_H^(1/2)(∂B) <= C'(1+||h_n||_2)q^(M_n),     (4.2)

with C'=C max(1,||E||), enlarged if necessary, E=Tr_B P_A. Hence:

* If (1+||h_n||_2)q^(M_n)→0, these actual A,B have exact original-p matching, by (4.2). No density limit is required for this physical identification.
* If F≠0, EVERY such all-order jet sequence must obey

      ||h_n||_2 >= (||F||/C')q^(-M_n)-1.             (4.3)

This is an exponential source-cost obstruction to the global limit, not merely a failure to prove boundedness. It retains the complete actual field F. F has not been shown nonzero for arbitrary unknown geometry, so (4.3) is not general radial uniqueness.

## 1. The common holomorphic strip is paid by fixed geometry and source clearance

Let δ=min_(i,θ,t)|X_i(θ)-te3|>0 and R_max=max_(i,θ)|X_i(θ)|. The fixed real-analytic periodic X_i extend holomorphically to a strip |Im θ|<σ_0. By reducing to a positive σ<σ_0, continuity on the compact period gives

    |X_i(θ+iη)-X_i(θ)| <= ε := δ/4  for |η|<σ.

The norm here is the complex Euclidean norm; the square in the Helmholtz distance remains the COMPLEX BILINEAR square. Put Q=(X_i(θ+iη)-te3)·(X_i(θ+iη)-te3) and s=|X_i(θ)-te3|≥δ. Then

    |Q-s²| <= 2sε+ε² <= (9/16)s²,
    Re Q >= (7/16)s²>0.

Therefore the principal square root is globally holomorphic and nonzero in this strip for every real t∈[-L,L], agrees with the positive real distance on the real line, and is 2π-periodic. There is no hidden complex branch crossing or source-wall contact. Also

    |sqrt Q| >= sqrt(7)δ/4,
    |sqrt Q| <= R_max+L+ε.

Thus the complete source kernel obeys the uniform bound

    |exp(i sqrt Q)/sqrt Q|
      <= C_K := 4 exp(R_max+L+ε)/(sqrt(7)δ).

The incident term obeys |exp(i X_i,3)|<=exp ε. Cauchy–Schwarz on the complete source interval gives, throughout the ENTIRE infinite horizontal strip,

    |R_(i,n)(θ)| <= B_n := exp ε + sqrt(2L) C_K ||h_n||_2.   (4.4)

This is a full-function estimate with every angular/source order included. Periodicity reduces the geometric bound to one real period, while analyticity applies on the infinite strip. It is not a finite spherical-harmonic norm.

## 2. High-order pole vanishing controls the entire real wall

The conformal map ζ=tanh(πθ/(4σ)) sends |Im θ|<σ bijectively to the unit disk and sends θ=0 to ζ=0. The inverse is (4σ/π)atanh ζ. If a bounded analytic function R on this strip has a zero of order M at 0, then

    |R(θ)| <= ||R||_strip |tanh(πθ/(4σ))|^M.        (4.5)

Proof: compose R/||R|| with the inverse map. The resulting bounded disk function has a zero of order M. Repeated Schwarz lemma, or the maximum principle applied after division by ζ^M on disks and then letting their radius increase to1, gives modulus at most |ζ|^M. No finite-mode or asymptotic argument enters.

For derivative control fix a=σ/2. For a real θ∈[-π,π], every complex point in the disk |z-θ|<=a satisfies |Re z|<=π+a and |Im z|<=a. Put

    A0=π(π+a)/(4σ),  B0=π a/(4σ)=π/8,
    q²=(sinh² A0+sin² B0)/(sinh² A0+cos² B0)<1.     (4.6)

Indeed |tanh(x+iy)|²=(sinh²x+sin²y)/(sinh²x+cos²y), which increases with |x| and |y| on this compact rectangle. Applying (4.5) there and Cauchy's derivative estimate gives

    sup_real |R| <= B_n q^M,
    sup_real |∂θR| <= (B_n/a) q^M.                 (4.7)

An axisymmetric smooth function on a fixed smooth radial surface has H¹ norm bounded by a fixed constant times these two suprema: use its actual meridian metric and area form. Pole smoothness is retained; the surface gradient of a zonal function is its meridian derivative divided by the nonzero meridian metric factor. The embedding H¹→H^(1/2) on the fixed compact surface now proves (4.1). The constants are finite for every fixed such analytic pair, even far from spheres; no uniform assertion across unbounded families of geometries is made.

## 3. Actual physical mismatch forces the source cost

Every source segment is inside A, so w_n=P_A(w_n|∂A) in G_A by full outgoing uniqueness. Write r_i=U_n|∂i. Exactly as in C003/lead003,

    r_B = F + E r_A,
    F = r_B-E r_A.

Use the two FULL residual bounds (4.1) and the actual fixed bounded E to obtain (4.2), then rearrange to (4.3). This proof does not replace F with a shell eigenfunction or a freely assigned boundary normal, and it does not evaluate U_B inside its solid.

If the left source-growth budget tends to zero, then F=0 as an identity on the complete outer wall. Thus the actual original-plane solution of A vanishes on all of ∂B and, by its own-exterior uniqueness, is U_B outside B. Positive strict radial separation supplies distinct ball-like materials, so this would be a genuine SC and CB endpoint. The present note supplies the IMPLICATION only; it has not supplied the required h_n budget for any pair.

Crucially, unbounded ||h_n|| by itself does not kill this implication: subcritical exponential growth relative to q^(-M_n) is sufficient. If such a sequence existed, its physical residuals would converge to zero even if no L² source density represented the limiting exact exterior. This is consistent with C003's nonclosed source range. It does not assume a source-density compactness theorem that is false.

## 4. What the actual A003 Gram family must pay

A003 gives exact finite jet interpolation with ||h_N||²=b_N*G_N^(-1)b_N and a source-free vortex. To use (4.1), its cap coefficients must be the jets of TWO fixed full analytic radial graphs (or a separately justified uniformly analytic convergent family), and the resulting residual order M_N must be verified on those graphs. In its meridian variable s=ρ², order N cap matching corresponds to at least order 2N+2 in a regular pole parameter θ, since ρ~r_i(0)θ with positive radius.

It would then be enough to prove

    (1+sqrt(b_N*G_N^(-1)b_N)) q^(2N+2) -> 0.       (4.8)

No such estimate has been obtained. Conversely, for any fixed pair with nonzero actual F, (4.3) forces at least the displayed exponential growth of this exact Gram cost whenever those full-graph jets are used. A finite positive Gram matrix, an exact vortex, and the full optical identity do not estimate its smallest singular directions as N grows.

One must not replace the actual graphs by unrelated finite cap polynomials at every N, silently reset σ, or let the full source clearance collapse. The current A003 ring prescription adds the exact actual-fluid discrepancy constraint from C003 Section5; it remains a separate condition if its location is required to stay in the shell.

## 5. Limits, priors and first open arrow

This is a global analytic continuation/cost calculation, not another finite jet example or a new layer-potential representation. The tools are elementary strip Schwarz/Cauchy estimates plus the exact outgoing graph already derived independently in C003 and lead003. Its near-prior status is METHOD REUSE/NEW CURRENT APPLICATION, with historical/worldwide novelty UNKNOWN. No former finite-source exclusion is passed to infinite order.

The first open arrow is a demonstrated all-order bound such as (4.8), on one coherent full analytic geometry pair with retained source clearance, OR a concrete stronger lower bound ruling out that budget for A's selected construction. No claim that the original target is impossible follows from the absence of that bound. C119's endpoint route, auxiliary incidence, cumulative analytic widths and dynamic estimates are not used.

Reproduce analytically: check complex distance clearance in Section1, the disk map and exact q in Section2, and then the complete original-source identity r_B=F+Er_A. There is no numerical or computational evidence to reproduce. A complete target proof has not been assembled; verification remains NOT_SUBMITTED.
