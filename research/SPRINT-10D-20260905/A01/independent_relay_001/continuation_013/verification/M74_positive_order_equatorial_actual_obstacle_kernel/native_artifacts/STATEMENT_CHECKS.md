# Complete sequential statement checks

Run: 20260909T072120Z_1d2715097039

Records preserve the actual order of the initial proof audit. Initial reference-pending labels are historical; the final dependency-closure record resolves them. No finding has been removed.

## 1. Statement and verification boundary

Recorded: 2026-09-09T07:23:47.512419+00:00

**status:** checked

**steps**

- The verification target is the entire finite scoped packet T1/T2 and all reusable facts, not either explicitly unresolved conjecture.
- k>0 is fixed throughout. g acts complex-linearly. T1/T2 use N=100 and equatorial support, not support in a strict hemisphere.
- T2 concerns the actual physical sound-soft operators for the constructed smooth nested obstacles. The finite-measure kernel and every delta_d are assessed only for that pair.
- The simple-eigenspace exclusion assumes a nonzero incident distribution and a one-dimensional complex Dirichlet eigenspace. The general compressed-momentum identity does not assume simplicity.

**critical_errors**

None.

**gaps**

None.

## 2. 0. Definitions and standard inputs

Recorded: 2026-09-09T07:23:47.628138+00:00

**status:** locally_checked_reference_audit_pending

**steps**

- On compact S^2 a distribution is bounded by finitely many smooth seminorms. Angular derivatives of exp(i k x·omega) are polynomial in real x times a modulus-one exponential; this proves polynomial real growth.
- On compact subsets of C^3, the exponential and its x derivatives converge in every angular C^r seminorm; applying a finite-order continuous functional proves joint holomorphy and allows x differentiation.
- (Delta+k^2)exp(i k x·omega)=0 for real unit omega, hence L W_g=0.
- The embedding omega↦k omega is injective for k>0. Its pushforward is injective on distributions because arbitrary smooth sphere tests extend to ambient compactly supported tests; Fourier injectivity thus implies W_g≡0 iff g=0.
- The supplied entire-outgoing argument uses real k, smoothness across every ball, imaginary Green flux, outgoing far-field expansion, Rellich, and continuation. Its specialized logic is valid; the scattering inputs will be independently source-checked.

**critical_errors**

None.

**gaps**

None.

## 3. 1. Equatorial distribution and generating function

Recorded: 2026-09-09T07:23:47.682072+00:00

**status:** checked

**steps**

- The integral of finitely many transverse jets along the equator defines a continuous functional of order at most 200; no pole coordinate is involved.
- Only m=0 contributes to g_N(1), giving exactly 1.
- Antipodal pullback sends (s,phi) to (-s,phi+pi); every derivative order is even and the integral is periodic. Coefficients are real, so real tests have real values.
- For real x, conjugating the exponential replaces omega by -omega; reality and antipodal invariance of g_N imply W_N(x) is real.
- The Bessel power series is locally uniformly convergent jointly in s and the real-space parameters. Each term is a polynomial in 1-s^2, eliminating a branch ambiguity.
- Azimuthal integration of the exponential yields the displayed Bessel series for complex s and either choice of b with b^2=1-s^2; a sign change of b is absorbed by phi↦phi+pi.
- Differentiating the integral near real s=0 justifies equation (2) and preserves the exact Helmholtz equation.
- The area element in these sphere coordinates is ds dphi. Rotating real x to a pole yields the normalized average sin(k|x|)/(k|x|), with its regular value 1 at the origin.
- The degree-200 polynomial contributes a_(2m)/(2m+1)=partial_s^(2m)A(0)/(2m+1)!, so its weighted integral is exactly W_N. No limit in N is being substituted for this field.

**critical_errors**

None.

**gaps**

None.

## 4. 2. Explicit Cauchy bounds

Recorded: 2026-09-09T07:23:47.717184+00:00

**status:** checked

**steps**

- For |s|=2, |b|^2=|1-s^2|≤5 and the Hermitian Euclidean norm of q is at most sqrt(5+4)=3.
- For real x, |exp(i k x·q)|≤exp(k(sqrt(5)rho+2|z|))≤exp(3k|x|).
- The x gradient is i k q times that exponential; integrating vector norms yields the stated Euclidean complex gradient bound 3k M.
- R=(2pi+1)/k contains both entire collars, since their maximum dimensionless radius is 2pi+1/4.
- pi<4 implies 3kR<27; e<3 and 3^27<2^44 establish M<2^44. The proof of the latter via 3^5<2^8 and 9<16 is exact.
- Cauchy's coefficient formula on |s|=2 gives both scalar and vector derivative coefficient bounds. Differentiating coefficients is valid by local uniform holomorphy.
- The tail starts at n=201, and sum_(n=201)^infinity 2^(-n)=2^(-200). Integrating with total weight one over [-1,1] cannot increase either tail bound.
- Consequently the field error is strictly <2^(-156) and the gradient error divided by k is <3·2^(-156)<2^(-154). The given rational comparisons to 1/160 and 1/40 hold.

**critical_errors**

None.

**gaps**

None.

## 5. 3. Whole analytic zero boundaries and negative annulus

Recorded: 2026-09-09T07:23:47.744204+00:00

**status:** checked

**steps**

- For t=j pi+s, J'(t)=(-1)^j(t cos s-sin s)/t^2. On |s|≤1/4, cos s≥31/32 and |sin s|≤1/4.
- For j=1 the lower estimate ((11/4)(31/32)-1/4)/(17/4)^2=309/2312; for j=2 it is ((23/4)(31/32)-1/4)/(33/4)^2=681/8712. Both exceed 1/20, giving fixed signs throughout each collar.
- Integrating |J'|>1/20 from j pi to either collar endpoint gives endpoint magnitudes >1/80. An error <1/160 preserves the signs.
- The dimensionless radial derivative is theta·grad W_N/k. Its difference from J'(t) has magnitude <1/40, so it retains the sign (-1)^j and has magnitude >1/40.
- The intermediate value theorem gives a root for each theta, and monotonicity gives uniqueness in the collar.
- Nonzero radial derivative enables the real-analytic implicit-function theorem in sphere charts. Uniqueness glues the local roots into global analytic t_j.
- Positive radii and disjoint collars yield smooth embedded analytic spheres. The sets r<t_j(theta)/k with the origin included are open, bounded, star-shaped, connected, and strictly nested; the entire boundaries are the graphs.
- An exterior point moves outward on its radial ray to a large enclosing sphere without crossing the graph, proving each exterior is connected.
- The shell E is connected, for example by the parametrization S^2×(0,1)↦[(1-s)t_1(theta)+s t_2(theta)]theta/k.
- In the first collar W_N is negative after its unique root; in the second it is negative before its unique root.
- Between collars, -sin t≥sin(1/4), t≤2pi, and sin(1/4)>1/5 with 2pi<8 give |J(t)|>1/40. The field error <1/160 preserves negativity there. These three intervals cover every radial section of E.

**critical_errors**

None.

**gaps**

None.

## 6. 4. Exact support, order, and non-measure test

Recorded: 2026-09-09T07:23:47.763351+00:00

**status:** checked

**steps**

- Any test vanishing near the equator has all relevant jets zero, so support is contained in the equator.
- A local test s^200 chi(s/epsilon)eta(phi) extends smoothly by zero when epsilon is sufficiently small and eta has compact support in the angular chart.
- Its derivatives of orders <200 at s=0 vanish, and the 200th derivative is exactly 200! eta; the distribution value is integral eta/(201·2pi)>0.
- The sup norm is O(epsilon^200), so no finite total-variation complex measure can represent g_N.
- Every derivative of total order ≤199 is O(epsilon^(200-r)) for r normal derivatives, uniformly also in fixed coordinate changes; hence the C^199 seminorm tends to zero. This rules out order ≤199.
- Together with the upper bound, the order is exactly 200.
- Localizing eta in an arbitrarily small equatorial arc shows every equatorial point is in the support. The entire equator contains antipodal pairs, so it fits a closed hemisphere but no set omega·v≥a>0.

**critical_errors**

None.

**gaps**

None.

## 7. 5. Actual geometric difference kernel

Recorded: 2026-09-09T07:25:08.898648+00:00

**status:** locally_checked_reference_audit_pending

**steps**

- For each angular distribution h, W_h is smooth near each compact obstacle boundary. The exterior Dirichlet problem needs only the smooth trace -W_h, not a globally decaying incident wave.
- The outgoing scattered solution depends continuously and linearly on its boundary data. Angular differentiation may be passed through this map; equivalently define the distributional far-field extension directly by this trace-solve-far-field composition.
- Equal far fields imply equality of outgoing scattered solutions in the exterior of O_2 by Rellich and continuation. Adding the common W_h gives equality of total fields.
- The smaller-obstacle total field is smooth in a neighborhood of the outer boundary because that boundary lies strictly outside closure(O_1). Equality from the exterior and the zero trace for O_2 imply zero outer trace.
- It also has zero inner trace by the physical O_1 boundary condition. Its restriction to the bounded smooth shell is therefore a k^2 Dirichlet eigenfunction (possibly initially zero).
- If the restriction vanishes, unique continuation through connected exterior(O_1) gives U_1^h=0 there. Consequently the entire W_h is outgoing outside a ball, as -u_1^(s,h). Entire-outgoing uniqueness and Fourier injectivity give h=0. This proves injectivity only on the difference kernel, as required.
- w=-W_N is positive in E, vanishes on both boundary components, and has nonzero gradient there because the radial directional derivative is nonzero.
- A weak Dirichlet eigenfunction on this C-infinity shell is smooth up to both boundaries by elliptic boundary regularity.
- In boundary coordinates with t=w, any smooth zero-trace eigenfunction phi has phi=t times a smooth function, by the displayed integral formula. Thus h_0=phi/w is smooth up to the boundary, even for complex phi.
- Expanding L(w h_0)-h_0 Lw=0 and multiplying by w gives div(w^2 grad h_0)=0.
- Integration against conjugate(h_0) has zero boundary term because w=0 and both h_0 and its derivatives are bounded up to the compact boundary. Taking real parts gives the nonnegative integral of w^2|grad h_0|^2 equal to zero.
- w>0 and connectedness of E force h_0 constant; the entire complex eigenspace is one-dimensional, not just its real subspace.
- Since W_N vanishes on both complete boundaries, the zero scattered solution solves the two exterior problems and uniqueness identifies the physical fields. Thus nonzero g_N is in the difference kernel.
- An injective linear map from that kernel into the one-dimensional eigenspace, together with its nonzero element g_N, proves exact equality with span_C{g_N}.
- No nonzero scalar multiple of a distribution that is not a finite measure can be a finite measure; hence the measure kernel is zero. Every coefficient-one delta_d is a nonzero finite measure and distinguishes this pair.

**critical_errors**

None.

**gaps**

None.

## 8. 6. Simple-eigenspace exclusion

Recorded: 2026-09-09T07:25:08.933230+00:00

**status:** checked

**steps**

- The zero-boundary restriction of nonzero W_g is a nonzero Dirichlet eigenfunction; if it vanished in the open domain, analyticity and Fourier injectivity would imply g=0.
- Complex conjugation preserves the eigenspace. The real or imaginary part of any nonzero eigenfunction supplies a nonzero real eigenfunction; complex dimension one therefore supplies a real spanning phi.
- W_g=c phi in Omega with c nonzero, so Im(W_g/c)=0 on an open set. This real-analytic function vanishes throughout connected R^3.
- The formula J_ang g(psi)=conjugate(g(conjugate(psi(-omega)))) is complex-linear in psi and antilinear in g; applying it to the plane-wave test gives W_(J_ang g)(x)=conjugate(W_g(x)).
- Fourier injectivity applied to g/c proves J_ang(g/c)=g/c. Conjugation does not alter support and antipodal pullback sends support to its negative, hence supp(g)=-supp(g).
- A nonempty antipodally symmetric support cannot be contained in omega·v≥a>0. This excludes strict-hemisphere distributions under the simple-eigenspace hypothesis only.
- If g is a finite measure and its support is in omega·v≥0, antipodal symmetry puts it in omega·v=0. Equality of the exponential along v on that support gives exact field invariance along v.
- For any interior point, the connected interval of its v-parallel line inside bounded Omega has finite boundary endpoints. Trace zero and invariance force the field value at that point to be zero, contradicting continuation.
- A general distribution supported on the equator can act on transverse derivatives, so the same invariance conclusion is not valid in that class. This is precisely the distinction required by T1.

**critical_errors**

None.

**gaps**

None.

## 9. 7. Compressed momentum

Recorded: 2026-09-09T07:25:08.969707+00:00

**status:** checked

**steps**

- For u,w in the fixed eigenspace on a smooth bounded domain, smooth regularity gives w∈H^2∩H_0^1; multiplication by x·v preserves this Dirichlet operator domain.
- The product identity -Delta((x·v)w)=k^2(x·v)w-2partial_v w follows from Delta(x·v)=0 and grad(x·v)=v.
- Self-adjointness with u eliminates the two k^2 terms, leaving integral conjugate(u)partial_v w=0. No claim that -i partial_v itself is self-adjoint on the Dirichlet domain is needed.
- Thus every matrix entry of the compression is zero, regardless of eigenspace multiplicity.

**critical_errors**

None.

**gaps**

None.

## 10. 7. Exact two-atom backflow and local zero planes

Recorded: 2026-09-09T07:25:09.000649+00:00

**status:** checked

**steps**

- omega_1 and omega_2 are unit vectors with v components 1 and 1/2; the spectral support is in a strict hemisphere and |omega_1-omega_2|=1.
- For coefficients 1 and -3/2 the diagonal current is k(1+9/8)=17k/8; cross terms contribute -(9k/4)cos(k(omega_1-omega_2)·x). The complex-linear convention gives exactly equation (7).
- On |x|≤1/(4k), the phase magnitude is ≤1/4, so cos≥31/32 and the current is at most -7k/128. The integral over that positive-volume ball is strictly negative.
- Changing the second coefficient to +3/2 reverses the cosine sign; centering at a point of relative phase pi recovers the same negative-ball formula. This produces a positive real angular measure version too.
- Neither ball has been asserted to be a whole Dirichlet zero domain, so no invalid inference to a counterexample of the assigned question is made.
- The local-zero field is (exp(i k(sqrt(1-a^2)x+a z))-exp(i k(-sqrt(1-a^2)x+a z)))/(2i); its two directions are unit and have third coordinate a>0.
- Its zero set on real space is precisely the displayed union of planes. Modulus invariance along z, or the same bounded-line-endpoint argument, prevents these zero planes from forming the complete boundary of a bounded nonempty domain.

**critical_errors**

None.

**gaps**

None.

## 11. 8. Unresolved scope and physical-total-field obstruction

Recorded: 2026-09-09T07:25:09.030821+00:00

**status:** locally_checked_reference_audit_pending

**steps**

- The statement explicitly withholds a result at arbitrary Dirichlet multiplicity and for the original single-incidence inverse problem; these are not missing parts of an asserted theorem.
- A bounded difference-region Dirichlet eigenfunction obtained from two equal physical far fields is the restriction of a physical total field, not automatically the restriction of its entire incident field.
- If an entire Helmholtz T agreed with the coefficient-one physical total field in the connected exterior, then T-p_d would be entire and outgoing outside a ball. Entire-outgoing uniqueness would force T=p_d.
- The physical sound-soft boundary condition would then force the nowhere-zero exponential p_d to vanish on a nonempty boundary, a contradiction.
- Agreement on an exterior open piece suffices because T and the physical total field solve the same analytic PDE in the connected exterior and unique continuation propagates equality.
- The constructed g_N avoids this obstruction because its incident field already has the whole zero boundaries and hence zero scattered part. Neither equatorial support nor this pair gives a delta_d counterpair.

**critical_errors**

None.

**gaps**

None.

## 12. Supplement: foundational conventions and resolved possible objections

Recorded: 2026-09-09T07:30:58.263689+00:00

**status:** checked

**steps**

- Fourier injectivity is the restriction of the Schwartz-distribution Fourier isomorphism to compactly supported distributions; it needs no angular L^2 density.
- The Cauchy estimate applies to the complex Euclidean gradient vector by integrating its norm, avoiding any componentwise sqrt(3) loss.
- The analytic implicit-function theorem is used on the analytic manifold S^2 only where the single scalar radial derivative is nonzero; global uniqueness prevents chart mismatch.
- The constant-phase argument uses the real-analytic imaginary part on connected R^3, not a holomorphic identity principle applied directly to an arbitrary complex-valued imaginary part.
- Dirichlet self-adjointness is used for the second-order Laplacian; no self-adjoint realization of momentum itself is presumed.
- The 2009 source's connected-boundary requirement is met by each obstacle individually. It is not imposed on the annulus; the annulus is used only for the bounded Dirichlet eigenspace.
- Section 8 applies continuation only in the connected exterior where the physical field exists. Entirety is asserted only for the hypothetical T and the already-entire incident W_h.

**critical_errors**

None.

**gaps**

None.

## 13. 0 and 5: precise exterior solution space and regularity bridge

Recorded: 2026-09-09T07:36:25.458462+00:00

**status:** checked

**steps**

- Choose the physical exterior Dirichlet solution in the standard energy class: H^1(B_R minus closure(O_j)) on each bounded exterior truncation, with H^(1/2) boundary trace and Sommerfeld radiation.
- The primary source Colton-Kress 2009, printed p.10, explicitly gives the H^(1/2)-data energy-space version of its combined-layer construction. On smooth surfaces, the single/double layer trace maps have the standard Sobolev mapping and jump properties; their compact boundary part and the same imaginary Green argument make the combined operator invertible in H^(1/2). This does not require avoiding interior eigenvalues.
- The incident trace is smooth, hence admissible in H^(1/2). Lift this trace smoothly near the compact boundary and subtract it. A cutoff supported in the boundary chart produces a local H^1 zero-trace weak equation with smooth coefficients; standard local regularity and iteration apply.
- Simon's local boundary theorem then upgrades the solution to C^infinity up to the obstacle boundary. Interior smoothness handles the cutoff terms away from that boundary. This supplies the C^1 regularity required for the Green identities.
- No implication from mere pointwise continuity to H^1 is used. No entire Helmholtz continuation through the obstacle is claimed.
- The Sobolev layer mapping/jump rules, Fredholm alternative, Fourier inversion, elementary complex analysis, and Sobolev embedding are explicit standard foundational dependencies; no formal proof-assistant certification or reconstruction of all foundational analysis is claimed.

**critical_errors**

None.

**gaps**

None.

