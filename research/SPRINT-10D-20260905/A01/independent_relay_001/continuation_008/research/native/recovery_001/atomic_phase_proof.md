# Definitions for the phase obstruction

Surface area on S² is denoted dS. For g∈L¹(S²), define H_g(x)=∫e^(ikx·ω)g(ω)dS. Every such field is entire real analytic and solves Helmholtz: the exponential series and all local derivatives converge under the integral uniformly on compact x sets, by finite total variation. The finite set E in the final statement is interpreted after combining repeated directions; its atomic coefficients are zero outside E. No smallness is assumed on g or the outgoing field.

# lemma lem:regular-incidence-decay

## statement

For every g∈L¹(S²), H_g(x) tends to zero uniformly as |x|→∞. Every outgoing Helmholtz field outside a compact set is O(1/|x|), uniformly in direction.

## proof

For the first assertion, restrictions of polynomials in the three coordinates are uniformly dense in C(S²): they form a unital real algebra that separates points, so the real Stone-Weierstrass theorem applies; complex functions follow by splitting real and imaginary parts. Continuous functions are dense in L¹ of the finite surface measure, so polynomial restrictions are dense in L¹ as well.

For a polynomial P, its Fourier integral is a finite linear combination of spatial derivatives of the spherical mean

    ∫_S² exp(ikx·ω)dS(ω)=4π sin(k|x|)/(k|x|).

The mean identity follows by rotating x to the polar axis and integrating t=cosθ on [−1,1]. For a monomial ω^β, differentiate under the integral: its integral is (ik)^(-|β|)∂_x^β of the displayed mean. Each fixed spatial derivative of sin(kr)/r is O(1/r) for r≥1 uniformly in direction. To verify this directly, radial differentiation preserves the 1/r upper order, and ∂_(x_j)= (x_j/r)∂_r plus angular derivatives with coefficients O(1/r); repeated differentiation yields bounded angular coefficients times sine or cosine and powers r^(−m) with m≥1. Thus H_P=O(1/r).

Given ε>0 choose P with ||g−P||_L¹<ε. Then |H_g−H_P|≤ε at every x, since the exponential has modulus one. Letting r→∞ yields limsup_(|x|→∞)|H_g(x)|≤ε. Since ε is arbitrary, H_g vanishes uniformly at infinity.

For the outgoing assertion choose a smooth sphere enclosing the compact exceptional set. Green's identity and the outgoing condition give the exterior representation

    s(x)=∫_(S_R)[s(y)∂_(ν_y)Φ_k(x,y)−Φ_k(x,y)∂_νs(y)]dS_y,
    Φ_k(x,y)=exp(ik|x−y|)/(4π|x−y|), |x|>R.

The surface traces are smooth since the sphere lies in the Helmholtz domain. Expanding this explicit kernel and its y derivative for x=rη yields O(1/r), uniformly for y on the fixed sphere and η∈S². The representation itself follows by Green's identity on an exterior annulus and cancellation of its outer boundary term for two outgoing solutions; it is the classical exterior representation at real k>0. No radiation condition is asserted for conjugate(s); only its identical O(1/r) modulus is used below. QED.

# lemma lem:atomic-coefficient-recovery

## statement

Let e_1,...,e_m be distinct unit directions, and b_1,...,b_m complex numbers. If Σ_j b_j exp(ikx·e_j) tends to zero as |x|→∞, then every b_j=0.

## proof

Choose a unit v outside the finitely many proper planes v·(e_i−e_j)=0. Then λ_j=kv·e_j are pairwise distinct. Along x=rv, the bounded finite sum f(r)=Σ_j b_j exp(iλ_j r) tends to zero. Its mean squared modulus on [0,T] tends to zero: for any ε choose R so that |f|²<ε beyond R, and the bounded integral on [0,R] divided by T tends to zero.

On the other hand exact integration gives

    (1/T)∫_0^T |f(r)|² dr
      =Σ_j|b_j|²
       +Σ_(i≠j) b_i conjugate(b_j)
           [exp(i(λ_i−λ_j)T)−1]/[i(λ_i−λ_j)T].

Every cross term tends to zero because the frequencies are distinct. Therefore the limit is Σ|b_j|². Its equality to zero proves the claim. This argument uses exact finite integration, not a sampling or approximate inversion theorem. QED.

# lemma lem:constant-phase-atomic-balance

## statement

Under the field hypotheses of the complete phase statement, constant phase α on a nonempty exterior open set implies a(−e)=exp(2iα)conjugate(a(e)) for every direction.

## proof

Constant phase means U=exp(2iα)conjugate(U) on that open set. Both sides solve the same Helmholtz equation because k is real. A Helmholtz solution is real analytic locally: exp(kt)u(x) is harmonic in four variables when (Δ_x+k²)u=0, so harmonic analyticity and restriction to t=0 apply. The identity theorem on the connected exterior G therefore extends the relation to all of G, including outside a ball.

Subtract the two representations of U and exp(2iα)conjugate(U). The finite atomic part becomes

    Σ_(e∈E∪−E) [a(e)−exp(2iα)conjugate(a(−e))] exp(ikx·e).

The remaining Herglotz terms tend uniformly to zero by lem:regular-incidence-decay; conjugation and the change of direction ω→−ω preserve L¹. The outgoing term and its conjugate are O(1/r). Consequently the finite atomic sum tends to zero. Lemma lem:atomic-coefficient-recovery makes every bracket zero. Conjugating and rearranging gives the stated antipodal relation. No trace regularity or extra boundary assumption is needed for this implication, so it applies in particular to every physical sound-soft solution in the original obstacle class.

For a single coefficient-one direction, the equation at e=d requires a(−d)=exp(2iα), which is nonzero, whereas a(−d)=0 since d≠−d on S². This contradiction is independent of the choice or size of the L¹ correction and outgoing scatter. QED.

# How the exact auxiliary construction tests this obstruction

In the fully embedded obstacle construction, the antipodal involution preserves every positive real atomic weight. The total field W_c is real on both connected exteriors. Hence α=0 and a(−e)=a(e)=conjugate(a(e)) hold. Its nonzero outgoing monopole is balanced by the imaginary smooth-density incident term. This gives a complete actual-obstacle countertest to the stronger but false assertion that a real total field must have no incident atoms. The balance theorem instead identifies exactly the atomic obstruction to such a construction retaining only the prescribed single plane, even after adding arbitrary regular incident corrections.

The global complex-nonconstant-phase case is not addressed by this obstruction. A complex field may vanish on a hypersurface without being real up to a fixed phase on an open set. Accordingly this result does not infer the absence of an original isolated same-data pair from constant-phase failure.
