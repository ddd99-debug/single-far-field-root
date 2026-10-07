# Sequential proof audit

## 1. Statement: frozen hypotheses and claimed scope

Status: checked. Critical errors: none. Gaps: none.

Hypotheses:

- k is any fixed real positive number.
- d is any fixed unit vector in R^3.
- Incident field is p(x)=exp(ik x·d) with coefficient one.
- Outgoing kernel is exp(ik|x-y|)/(4π|x-y|); far field and Q have exactly the supplied normalization and conjugation.
- Chosen obstacles may be unions of two disjoint balls; fields are auxiliary and are not assumed to satisfy the full sound-soft condition.

1. All divisions by k are legitimate because k>0.

2. A unit e perpendicular to d exists because d⊥ is a two-dimensional Euclidean subspace; the construction applies for every such choice.

3. The target is the scoped insufficiency of PDE/radiation/common-data/full-complex-scalar conditions. It expressly does not assert a physical equal-data obstacle counterexample.

4. The requested energy concerns global layer differences, not physical total-field zero extensions.

## 2. Definitions and elementary dependencies

Status: checked. Critical errors: none. Gaps: none.

1. With the displayed fundamental solution, (-Δ-k²)Φ=δ. Integrating against a smooth density on a compact smooth surface gives (-Δ-k²)Sρ=ρδΣ in distributions.

2. The singularity 1/|x-y| is surface-locally integrable in dimension two. Standard smooth-surface single-layer regularity supplies a common trace and smooth one-sided fields; in the actual construction every density is constant on a sphere.

3. For a continuous piecewise smooth field, distributional Laplacian has no derivative-of-delta contribution. The density for -Δ is ∂νu_inside−∂νu_outside, with ν outward from the bounded component.

4. The layer-minus-piecewise-field difference in S2 has zero distributional source on all of R³; elliptic regularity therefore removes all interfaces.

5. For an entire homogeneous solution with real k, Green's identity on a ball makes the imaginary boundary flux zero. Outside the compact interfaces the difference is a finite sum of smooth outgoing layers, so its outgoing expansion and differentiated expansion give limiting flux k‖F‖².

6. Vanishing flux implies zero far field; Rellich uniqueness for outgoing exterior Helmholtz fields gives zero in the exterior, and unique continuation for the constant-coefficient homogeneous equation gives zero globally.

7. The stated interval Poincaré constant (2b/π)² is the first Dirichlet eigenvalue inverse. A zero extension of H¹_0(B_b) belongs to H¹_0((-b,b)³), and almost every coordinate slice has zero interval trace.

8. All needed uniqueness hypotheses hold: real k>0, global absence of distributional source for the difference, and outgoing behavior.

## 3. lemma C003-S1

Status: checked. Critical errors: none. Gaps: none.

1. Under the full boundary condition, substitution Sη=−p into Q gives Q=−∫p overline(η).

2. Because k and d are real, ∫p overline(η)=overline(∫exp(−ik d·y)η(y)ds), giving Q=−4π overline(Fη(d)).

3. Q uses no conjugation on its first factor, exactly as stipulated; its scaling will therefore be |λ|².

4. The real and imaginary parts of Φ are real symmetric kernels. Swapping x,y in the conjugate of each quadratic form proves that form is real, including for complex densities.

5. ∫S² exp(ikθ·z)dS=4π sin(k|z|)/(k|z|). Multiplication by k/(16π²) gives sin(k|z|)/(4π|z|)=Im Φ, including the removable diagonal value.

6. Fubini is valid: the imaginary kernel is bounded at the diagonal and the smooth compact surfaces and densities have finite integrals.

7. Factoring the angular kernel gives the squared modulus of ∫exp(−ikθ·y)η(y)ds. The factor 1/(16π²) is exactly the square of the far-field normalization, so Im Q=k‖Fη‖².

8. The argument includes all cross-component terms on a disconnected boundary and imposes no physical boundary condition for the radiation identity.

## 4. lemma C003-S2

Status: checked. Critical errors: none. Gaps: none.

1. a=1/(2k), b=1/k and t0=1/2 satisfy ka=k(b−a)=t0, 0<a<b, sin t0>0 and cot t0>0.

2. For u(r)=g(r)/r, (Δ+k²)u=(g''+k²g)/r for r>0. Each given sine numerator solves g''+k²g=0.

3. The inner sine quotient is smooth at the origin; its limit is ak/sin t0=1/(2 sin t0).

4. The two pieces both have value 1 at a, and the annular value at b is zero. Their gradients are square-integrable, hence the compact zero extension lies in H¹_0(B_b).

5. v'(a−)=k cot t0−1/a and v'(a+)=−k cot t0−1/a, so their difference is 2k cot t0=σa.

6. v'(b−)=−ak/(b sin t0)=−k/(2 sin t0)=σb, while v'(b+)=0.

7. The continuous matching eliminates derivative-of-delta terms; regularity at zero eliminates any point source. Thus (-Δ−k²)v=σa δ∂Ba+σb δ∂Bb.

8. Subtracting the sum of the two outgoing layers yields an entire outgoing homogeneous solution, which vanishes by the previously checked uniqueness argument.

9. Because B0=−S∂Bb σb, the layer equality is A0−B0=v, with the sign exactly as written.

10. Direct spherical angular integration gives far field σR² sin(kR)/(kR) for a constant density σ on ∂B_R.

11. At a the far field is (2k cot t0)(1/(4k²))(sin t0/t0)=cos t0/k.

12. For B0 at b it is (k/(2 sin t0))(1/k²)sin(1)=cos t0/k, using sin(1)=2 sin t0 cos t0.

13. Green's identity on the inner ball and annulus gives the inner-interface term 4πa²(v'(a−)−v'(a+))v(a), and the outer-interface term vanishes because v(b)=0.

14. Consequently q(v)=4πa²σa=2π cot(t0)/k>0. No floating-point or spectral assumption is used.

## 5. lemma C003-S3

Status: checked. Critical errors: none. Gaps: none.

1. Choose a unit e⊥d; c=(4π/k)e has |c|=4π/k>2b. In each obstacle the two closed component balls are disjoint; the same holds for the support balls of v and vc.

2. D1 and D2 are bounded nonempty open sets with smooth analytic spherical boundaries and one-sided interiors. Removing finitely many disjoint closed balls leaves a connected, indeed path-connected, exterior.

3. An x with a<|x|<b lies in D2 and not in D1 because it is farther than b from c; hence the obstacles are distinct.

4. Linearity and translation of the layer identify the listed component densities with w1=A0+Bc and w2=B0+Ac.

5. The constants σa and −σb are smooth on their respective sphere components. Every source lies on its obstacle boundary, so wj solves homogeneous Helmholtz on the whole corresponding exterior, and each wj is outgoing.

6. The far field of a translate is exp(−ikθ·c) times the original far field. Both wj therefore have exactly F(θ)=f0(1+exp(−ikθ·c)).

7. Since c·d=0, F(d)=2f0>0, proving the common far field is nonzero.

8. Expanding |F|² gives f0²(2+2cos(kθ·c)); spherical angular integration gives N=8πf0²(1+sin(k|c|)/(k|c|)).

9. k|c|=4π, so sin(k|c|)=0 and N=8πf0² exactly.

10. I(x)=c−x is a Euclidean isometry preserving surface measure, exchanging ∂B_a(0) with ∂B_a(c) and ∂B_b(c) with ∂B_b(0). The density values match under this transport.

11. The double integral for Q is absolutely integrable even on each diagonal, since 1/|x−y| is locally integrable on a smooth two-dimensional surface.

12. Changing both integration variables by I preserves Φ, the density, its conjugate and surface measures. It therefore proves equality of the full complex Q1 and Q2 without taking real or imaginary parts.

13. S1 gives Im Q=kN>0, so Q is finite and nonzero; no numerical estimate or cancellation assumption is required.

14. W=(A0−B0)−(Ac−Bc)=v−vc belongs to compactly supported H¹. Disjoint support balls make both the value and gradient cross terms vanish almost everywhere.

15. q(W)=2q(v)=4π cot(t0)/k>0. Its distributional source is the two original sphere densities minus their translates, supported only on the four distinct sphere boundaries.

## 6. lemma C003-S4

Status: checked. Critical errors: none. Gaps: none.

1. F(d)≠0 and Q≠0 make λ=−4π overline(F(d))/Q a well-defined nonzero explicit complex number. Defining a number by its finite, exactly specified surface integral does not require a numerical approximation.

2. From λQ=−4π overline(F(d)), multiplying by overline(λ) gives |λ|²Q=−4π overline(λF(d)); this is the correct complex conjugation.

3. S is linear and Q is sesquilinear in the stated convention, so QΣj(λρj)=|λ|²QΣj(ρj)=|λ|²Q. Thus with ηj=λρj and A=λF both target scalar identities hold.

4. More directly, linearity gives sj=λwj and FΣjηj=λF=A. Since λ≠0 and F≠0, A≠0.

5. Taking imaginary parts gives k‖A‖²=4π Im A(d), consistent with S1; this consequence is not substituted for the full complex equality.

6. The difference is λW. Sesquilinearity of the energy yields q(s1−s2)=|λ|²4π cot(t0)/k>0.

7. Both totals are defined as the original p plus sj, so neither k nor d nor the incident coefficient one is changed by scaling the scattered fields.

8. For h satisfying Helmholtz on a ball of radius R≤1/k and with zero trace, h∈H¹_0(B_R) in the actual smooth layer application. Zero extension to the cube gives an H¹_0 function, so the interval Poincaré bound applies on almost every coordinate slice.

9. Integrating the slice inequality gives ‖h‖²≤(2R/π)²‖∂1h‖²≤(2R/π)²‖∇h‖².

10. Testing the homogeneous Helmholtz equation with overline(h) and using zero trace gives ‖∇h‖²=k²‖h‖², also for complex h.

11. Since (2kR/π)²≤4/π²<1, h=0. Thus this particular geometry has no nontrivial interior Dirichlet mode at k; an obstacle-wide unproved nonresonance condition is not assumed.

12. If both complete sound-soft boundary conditions held, continuity of the layers would give the same zero traces for the interior restrictions of p+sj on all their own ball components.

13. Each interior restriction solves Helmholtz throughout that ball because all layer sources are confined to its boundary or to the distant other component. The preceding uniqueness argument forces p+sj to vanish in Dj.

14. Zero belongs to both D1 and D2; subtracting the interior identities there would give s1(0)−s2(0)=0.

15. But the explicit compact difference is λ(v(0)−v(−c))=λ/(2 sin t0)≠0 because |c|>b. This contradiction proves at least one full boundary condition fails.

## 7. theorem C003-LAYER-STRONG; scope limitations and reproducibility

Status: checked. Critical errors: none. Gaps: none.

1. S2 supplies the exact radial surface sources and positive compact energy; S3 supplies the stated distinct admissible two-ball geometry, complete exterior Helmholtz fields, common data and equality of complex self-energies; S4 supplies nonzero scaling, both desired scalar identities and boundary failure.

2. All statement quantifiers are preserved: construction works for every prescribed k>0 and d∈S², with a chosen perpendicular unit e and no altered incident amplitude.

3. V=λ(v−vc) is compactly supported H¹ and solves Helmholtz away from the four sphere boundaries. Its distributional right-hand side has surface terms only, with no volume or point term.

4. The strict positivity disproves the proposed nonpositive-form implication under exactly the auxiliary conditions stated.

5. Failure of at least one complete boundary condition is proved, so the construction is not promoted to an equal-data pair of physical sound-soft solutions.

6. Im Q=kN=8πcos²(1/2)/k exactly. This proves existence and nonvanishing of the integral used for λ and makes the construction reproducible without a numerical certificate.

7. No unproved implication remains within this scoped theorem. The original fixed-plane-wave physical uniqueness/counterexample arrow is expressly outside scope and remains open.

Assumption audit: k>0 is used for radii, signs, uniqueness, radiation and nonresonance; d∈S² is used for the incident wave and choice c⊥d; all regularity, geometry and outgoing assumptions are verified for the constructed fields. No unused hypothesis indicates an omitted argument.

