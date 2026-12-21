# Verification of the smooth rotational buried collar theorem

Run `20261221T123402Z_32ae1ae02dc5`  
**RETHLAS_VERIFIED · correct**  
**40 proof checks · 6 reference records · 0 critical errors · 0 gaps**

The conclusion applies to a full rotational collar of the buried arm with the stated single plane wave and the specified one-room geometry. No analyticity at the seam or rotational symmetry on the exposed arm is needed. The argument does not cover an angularly varying buried arm.

## Why the contradiction follows

1. The physical normalization and outgoing conditions give two distinct finite orders in every cosine channel. The resonances and the integer obstruction then force every transverse jet of the wall to match the confocal parabola.
2. For a possible flat difference, the upper and lower complex endpoints give two pressure tests with controlled errors. They permit bounded Mellin multipliers on complementary half-lines. The sign test settles the distinct-order and constant-coefficient alternatives.
3. In the nonconstant angular case the limiting ratio is $(j+3)(1+i)$. Keeping the next three orders modulo constant multiples of $v'$ gives the coefficient $-(5j+14)/(3(j+1)^3(j+3)(j+5))$ of $vv'$. It is nonzero for all allowed orders. Thus $vv'$ would be a constant multiple of $v'$, which contradicts the existence of an interval where $v'$ is nonzero.
4. The buried wall must therefore agree exactly with the paraboloid in a collar. The analytic continuation in DA and the surface lemma force the exposed wall to contain the unbounded positive branch, contradicting compactness.

## Sequential verification

### 1. CP1. Scope and coordinates

The assumed CP1 orientation and the circle give b>0 and an invertible local change with P'(0)=1 and P(i conjugate(w))=i conjugate(P(w)). A rotational buried half fixes the transverse jets along the whole seam by smoothness. No analytic inference from these jets is used.

### 2. CP2. Gluing and independence of the two real parts

Closure of the interior of the union closure equals that closure, so the common exterior is exactly E. Rellich for the scattered difference and interior continuation give equality there. Reflection preserves the incidence and outgoing condition. Smooth own-wall jets agree at the seam by taking derivatives to the limit from E. The full-circle set connects along x=0, rho>b to the outside of a ball. On it the cosine coefficients solve the real meridian equation. The leading incident coefficient is i^n times a nonzero real function since cos^n(theta) has nonzero nth cosine coefficient. Any annihilating real functional must kill i^n by the large-x limit. The rotated scattered mode times cos(n theta) would then be real, regular across the axis by rotation averaging, and outgoing. Zero imaginary flux implies zero far field, hence it vanishes. Continuation to a side with nonconstant rho contradicts the resulting incident trace.

### 3. CP2. Finite order on the 3π/2 sector

The harmonic lift has bounded derivatives on each piece. Both outward normals have strictly negative radial projection at the seam. The translated center offsets the quadratic error in the tangent-plane test. Divergence with w and w² gives dH'=(N+2)H+I/2 and dI'=(N+2)I+8J plus the nonnegative boundary term. The removed edge has vanishing flux by boundedness. I²≤16HJ implies convexity. The three shifted radii bound the two outer H values above by G(r/4), G(r) and the middle one below by G(r/2). The spacing ratio is 1+O(r), yielding a dyadic power lower bound. The nonzero harmonic leading term is a sine harmonic with j even by the two traces and j=2 mod 4 by interchange. Cancellation of equal leading coefficients preserves nontriviality by independence, producing a second order for every n.

### 4. CP3. First resonance (CP3)–(CP5)

Conjugation by sqrt(rho/b) gives 1/4−n² and scaling by sqrt(2)b gives the factor 2. The cubic trace condition is d=gamma−2 alpha². With the specified complex L one has CL=i alpha and L²=−i/2, giving the stated quadratic source. The degree j+4 free harmonic has zero trace. The two inverted terms contribute −j(Bd+AE)/((j+1)(j+3)), opposing j mu. The two allowed orders force mu=0, and varying n forces d=E=0. The product formula for 1+U+V and the sum of squares for 2|P'|² give the separated operators exactly.

### 5. CP4. Higher obstructions (CP6)–(CP9)

Interchange gives equality of odd powers of the two commuting operators at the vertex while the equation gives opposite signs. The trace expansion using Y_tt=−(D_s+V0)f gives error of order j+3L−3>j+L+4 even for L=4 and j=2. Absence of the N−1 derivative and p1=0 kill [s^{L+1}]H. Inverting the monomials and imposing the symmetric harmonic trace gives CP7. The free degree-four term cannot affect p5. I independently computed the normalized derivative multipliers by normal ordering the powers of ∂²+V. Convolution with H and p gives CP8 and both branches of CP9 exactly. See check_cp.py in the run directory.

### 6. CP5. Integer obstruction and conversion to the paraboloid

For nonzero leading quadratic coefficient, a=0 would give the forbidden zero root. Vieta bounds both roots above and below by positive constants times n² for large n. The discriminant expansion works also in degrees zero and one in n². D+(L/2−1)²=(j+L/2+2)². Integer differences converging to p must stabilize. The two polynomial extensions at n=0 would be nonpositive or coincide, both excluded. The remaining linear identity forces a=c=d=0 and the induction advances by four. On t=0 the map gives x=(rho²−b²)/(2b). The last exact-patch inference uses DA and L1, checked below. The separate exposed-only hypothesis is unnecessary.

### 7. Theorem E. E1–E6, flattening and strip estimates E9–E11

Cylindrical conjugation adds 1/(4 rho²). Swapping the two straight coordinates reflects x. The map has identity linear part and the deviations from the inequalities are A+O(A²), U+O(U²). Multiplication by R² makes the error coefficients O(R). Tangential differences preserve the zero trace, and localized energy controls their H¹ norms. Poincaré across the angular interval gives the unweighted strip L² bound. Tangential strip quotients followed by the equation control the two transverse derivatives, spending at most two additional theta derivatives. These are the estimates reused in A. The first resonant correction is the lambda derivative of r^lambda cos(lambda phi), with side coefficient −(pi/4)sin(m pi/4).

### 8. Theorem E. Strip extraction E12–E14 and dependence

Even Dirichlet frequencies are 2+4p. The decaying Green kernel with factor −1/(2 nu) gives the extracted modes below delta and summable exponential tails above it. The angular ODE separates the resonant constant with surjective polynomial operator 2m∂+∂². Cancellation in the physical equation, the boundary lift, and the O(R) errors yield the half-step gain. Replacing the graph by its N−1 jet costs order N+1 in the trace since field degree begins at two. The two-derivative loss at each step leaves j+1 angular derivatives. Bounded complex-parameter estimates and finite Fourier projections give the claimed norm upgrade. The matched buried case instead has the CP2 Taylor bounds directly.

### 9. A §§1–2. Uniform analytic estimates, Riemann kernel and characteristic data

The elliptic energy cutoffs use spacings of order 1/n. The binomial commutators are bounded by a geometric sum after dividing by (C n)^j. In log strips the weighted gradient includes r_*∂θ, while the initial Cartesian bounds supply unweighted pure angular derivatives. Solving for the second transverse angle derivative lowers its count and gives factorial bounds after Sobolev embedding. In A5 the exterior derivative vanishes by the common mixed PDE. At Q, R=1 and R_{z2}=0, and at P, R=1 and R_{z1}=0. Hence the antiholomorphic derivatives cancel. Equality on a totally real open slice determines the holomorphic PDE. The central ray bound Cr exp(−c|ell|/2) and arc lengths O(r) control the integral, with compactness disposing of the arc limits. Ordered double integrals cost (j!)^{-2}, allowing a small strip loss for the mode sum.

### 10. A §3. A7–A15

At fixed second physical argument the derivative is ∂θ−(gθ/gw)∂w. Integration of the mixed equation over [w,z] times [0,w] gives A9 with lower endpoint w. In Dθ² the one- and two-w-derivative coefficients are O(w²) and O(w⁴). Cauchy loss per pair is O(j²/delta²), the radial and distance integrals each supply 1/(l+1). The series and its comparison with the known solution on a subband follow for small r_*/delta. The diagonal condition is propagated by equality of the two Goursat solutions on the common product and continuation in the second argument. The finite losses and factors with r_*=O(P^−2), delta=O(P^−1) leave a uniform bound and the indicated lambda domain.

### 11. A §§4–6. Formal propagation, half-plane uniqueness and graph comparison

After polynomial-axis reconstruction the mixed equation fixes the finite jet. Interpolation of real remainders against the Fourier exponential pays for the kernel growth. Each application of the turned integral gains two powers and its tail is controlled by the two factorials. On the parabolic domain the square-root substitution works also for the shifted function after enlarging D. The positive slit potential is uniformly bounded on the slit and R times it tends to 2 log(2) Re(mu). Comparison with −log|H| forces vanishing for arbitrary m. The periodic data are removable across the origin by boundedness. The graph factorization compares all jets at the boundary of open agreement, giving zero Cauchy data if the graphs ever separate. DA uses the same reasoning with the initial arm reversed.

### 12. L1. Analyticity of a smooth zero surface

Choose a transverse direction at which the first nonzero Taylor form does not vanish. For one-variable restrictions, the first vertically differentiated nonflat composition has finite order k. Substitution of P+t^{N+1}w, N>k, yields an analytic equation with nonzero w derivative after division by t^{N+1+k}. Its branch has flat difference from the smooth branch. The lower vertical derivatives vanish identically there by analyticity, and the first nonzero order excludes a nonzero flat difference. Baire gives a common bound on an arc. Interpolation on that arc costs at most an exponential by j^j/j!≤exp(j), giving joint convergence and equality by linewise continuation.

### 13. L2. Interior trace and continuation along a face

An exposed patch is inside the other exterior. The real part of the mirror total cannot vanish as a germ by connected continuation and cos(z)+O(1/|X|) at infinity. Thus L1 applies also at singular zeros. Equality of analytic surfaces is relatively closed away from the seam using compact closure and tangent convergence. For the paraboloid it suffices to continue along its connected x>0 part using compactness of the actual wall.

### 14. DA1–DA2. Analytic negative germ and 3π/2 sector

The common boundary contacts belong to the closure of A∩B by transversality. The exterior is the glued union, with finite energy, zero trace on the buried faces, and equal Taylor polynomials through every order by CP2. The two distinct normals force the first jet to vanish. Analytic straightening of the two negative faces identifies the excluded quadrant without requiring analyticity of the actual positive arm. The longer interval still has Poincaré control, and the strip proof involves no H² estimate across the corner. The Riemann kernel is built on a bidisk, and real integration uses arcs and an interior ray in a simply connected sector, so nonconvexity creates no segment assumption in DA1.

### 15. DA3. Marked turn and intrinsic metric

Interchanging the negative-wall characteristic arguments gives g'(0)=i with marked shift −3π/2. If the marked angular separation is at least pi, every path crosses the opposite ray, giving the lower bound by the sum of radii. Small joining arcs approach it. The metric on nested sectors agrees for their common points. Cauchy shifts of eta add at most twice the shift length to the weight. Distance from w equals accumulated length along either minimizing path. The two integrals therefore still give two factorials and the radial primitives have a valid vertex limit. The common marked band near kappa−3π/4 lies inside both reconstructions. Substitution of g(z) after continuation in the second argument restores the zero graph. Both directions and all finite turn counts are consistent on the argument cover.

### 16. DA4. Full turn, single-valued extension

Vandermonde interpolation at radial multiples with r=c0 exp(−c|ell|/(n+1)) gives exponential bounds for every degree ≤n. Finitely many interior directions recover the homogeneous coefficients. The mixed equation recovers the Taylor truncation from its axes and the real remainder gives all-order characteristic asymptotics after the Fourier loss. One clockwise continuation puts the mark −2pi over the old subband near −pi/2, strictly inside the original real sector. There both variables may stay on a convex subband and the double integral gives its unique formal expansion. This is a 2pi difference, so the slit argument gives one-valued data and a full analytic extension.

### 17. DA5. Forced exposed continuation and CP5 conclusion

The analytic extension agrees with the actual glued field on the local exterior and vanishes on the true wall as well as the analytic continuation of the buried patch. At a relative boundary of interior agreement, jets from open agreement and open disagreement imply that the analytic normal factor restricted to the analytic graph has zero jet. Analyticity and zero Cauchy data then contradict the incident amplitude. L1 makes the open positive face analytic. A paraboloid patch would propagate over the entire unbounded connected x>0 part, incompatible with compactness. This discharges the CP5 dependency.

### 18. DA6. Ancillary example

The stated cutoff removes the interior pole of the actual graph. The positive odd coefficients and the strict inequality of c(v), c(−v) give the claimed ordering. The slope and the nonzero u derivative at the seam give the required chart. The analytic comparison graph diverges as v tends to 1/2 from below. This example and the historical five-jet comparison are not inputs to FB.

### 19. FB1. Physical inputs and coordinates

With s,t as in CP1 the angle operator is L=b²+1/4+∂θ² and T=4b²−2L. The chain rule gives FB1 and the swap sends (ξ,η) to (iη,−iξ). CP5 gives zero formal trace on t=0 for both phases. Negative arclike radius has derivative −1 with respect to s at zero, so the angular displacement and r times it are smooth flat real functions. Rotation on just this arm makes them independent of θ, and reflection gives the stated second sector boundary.

### 20. FB2. Exponential estimates up to both rims

The angular derivative commutes with the physical operator and preserves the rotational Dirichlet faces. m nested cutoff estimates give a bound (Cm)^m, hence exponential Fourier decay by choosing m proportional to |n|. On a two-dimensional interior cone the Taylor remainder after scaling the L² norm by d^(−k−1) is O(d^(k+4)). Choosing d exponentially small yields exponential control at any fixed derivative order. Common CP2 jets and paths of length O(r) give differentiated Taylor bounds including the sides.

### 21. FB2. Holomorphic data in D times its conjugate

As in A5 the mixed PDE closes the form and the characteristic values cancel the moving antiholomorphic endpoint terms. For the axis trace the arcs and segment have length O(r), and the endpoint derivatives have common limits. The symmetry gives the second datum f(iη). Ordered integrals along the paths have the double factorial bound and identify joint jets by restriction to the real slice. Reducing the radius absorbs the exponential kernel loss for the fixed derivatives and truncations.

### 22. FB3. Extension, path error and negative identity (FB3)–(FB5)

Cubic angular continuation matches the first derivatives and gives at least quadratic vanishing of the Cauchy–Riemann residual in angular distance. The spare flat factor absorbs the polar derivative and any fixed inverse power of r, including where the gap closes. Collecting the innermost datum leaves factorials (j−1)! and j! and an analytic kernel. Green's formula on arcs inside the straight sector gives the integrated error in FB4. The jet of the diagonal and its angular derivative vanish. On the real negative pair s=−r cos(delta), t=r sin(delta), so the displacement to first order is (0,h). The sign in FB5 follows by subtracting the zero on the wall. For negative delta the comparison uses the true real arc, never a straight extension outside the designated sector.

### 23. FB3. Complex endpoints and determinant (FB6)

At the upper end iη approaches the upper rim and ξ stays interior. The lower end exchanges the held coordinate and the interior one. After division by η^j (respectively ξ^j) the root close to one is uniformly simple on compact subarcs where the leading scalar is nonzero. The actual exposed zero curve lies inside the positive-ray band and selects that root. Its accumulating zero set gives the other component's vanishing on the same graph by the identity theorem. The variable-radius band from that curve to the endpoint is connected. On the graph-to-diagonal segment 2iY_ξ=Y_t+iY_s and −2iY_η=Y_t−iY_s have pressure jets since the formal tangential trace is zero. Their selected entries are bounded below by a constant times r^(j−1). Extra truncation orders absorb this loss in the relative error. The remaining angular displacement costs FB4 since the diagonal and its angular derivative are flat. This comparison never imposes rotationality of the exposed graph.

### 24. FB4. Diagonal operators and inverse kernels

Subtracting the value at (y,y) gives the negative rectangle when x≥y and the positive split rectangle when x≤y. The first recursion orders both variables downward. In the second unknown triangle x increases and y decreases. Holding one input variable free replaces one j! by (j−1)!, so B inverse and finite products retain exponential-in-|n|r_* bounds. Scaled polynomial kernels start at degree two, have rotation factors omega^l and input denominators z+positive integer. Finite inversion preserves these properties. Cauchy on a larger small disk supplies the stated homogeneous remainders.

### 25. FB4. Four rotations, averaging and residual (FB7)–(FB8)

The separated ODE coefficients start at degree 2l+1. The symmetric lambda^(2m) solution has a nonzero s^(4m+1)t term, harmonic leading part and nonzero characteristic monomial. Four successive diagonal relations therefore annihilate these data after subtracting the identity. At each kernel degree all moments against σ^(4m+2) vanish. Density of polynomials in σ⁴ and absence of an atom at zero kill that coefficient. Analyticity then proves the operator identity. Cyclic relabeling gives the stated L intertwiner. Expanding the three d terms cancels the two intermediate data using a⁴=1, including the lower mark −i. Summing over a recovers W. Differentiation of the analytic scaled kernels passes the residual only to the data, giving FB4 with summable Fourier decay.

### 26. FB5. Weights and cutoff errors (FB9)

Any fixed interval with nonzero mass closer to the vertex dominates all larger radii as N increases. Such intervals occur arbitrarily close to zero, giving superexponential growth and F_(N−1)/F_N→0. Changing variables on the logarithmic line in a homogeneous integral gives σ^(N−l). With a bounded density the bound is 1/(N−l+1) times the shifted norm. This covers the integrated FB4 error with l=M+1. Cutoff changes occur away from zero, where a bounded or polynomially growing output has norm O(C0^N).

### 27. FB5. Fourier propagation and endpoint multipliers (FB10)–(FB11)

The weighted derivative has symbol N+iλ. The homogeneous angular factor is exp(izφ), which decays from the lower endpoint for λ≥0 and from the upper for λ≤0. The scalar equation for d(−r) has denominator 2 cos(pi(z−k)/2)−(−1)^k for a=i^k. Its real zeros have fractional parts 1/3 or 2/3, off all shifted lines. After factoring out exp(pi|λ|/2), the modulus has a positive lower bound by periodicity, compactness and the tail limit. Integrating the inhomogeneity in the decaying direction preserves its L² bound. Applying both directions of FB8 and the negative pressure expansion gives FB11 per mode.

### 28. FB5. Finite transfer (FB12)–(FB14)

Finite triangular inversion is legitimate because S has identity constant term. The composed residual starts at m+1, so FB11 and the kernel estimates give the required shifted error with only fixed polynomial Fourier losses. For output weight N+q a net degree l requires input weight N+q−l and coefficient evaluated there, including all intermediate shifts. Taking sufficiently many pressure terms absorbs both the relative and absolute endpoint errors under normalization. On λ≥1, C_−(w)=1/(1−exp(iπw/2)+exp(iπw)), which differs from 1 by O(exp(−πλ/2)). L_(1,1) T_(−i)=L_(1,−i) gives FB14 exactly as a finite series. Only terms with exact cancellation of the order-one multiplier part gain the extra reciprocal exponent.

### 29. FB6. Adjacent weights (FB15)–(FB17)

At N+q the two terms control each other by the uniform leading bounds, with errors O(1/N) times their norms and o(F_(N−1)). This proves FB15 on every shifted line. FB15 shifted once absorbs H_(N−1)/z into O(F_(N−2)). Division by the second multiplier gives FB16. Dividing by z and using |z−1| comparable to |z| yields FB17 by absorption on both sides.

### 30. FB6. Frequency concentration (FB18)

Failure of the asserted subsequence and reality of h give a fixed low-frequency fraction, so FB15 implies two-sided ratios comparable to 1/N. Log-convexity and telescoping over a dyadic interval give a subsequence with the adjacent product ratio 1+O(1/N). The expectation of cosh(2(t−t')) is its square, implying variance O(1/N). Weighted Cauchy–Schwarz gives the N^(−1/4) improvement of the L¹ norm. Thus the normalized low-frequency L² mass tends to zero for delta0<1/2. Reindexing with slightly larger delta0 proves the shifted versions.

### 31. FB6. Sign test and contours (FB19)–(FB21)

The Gaussian cutoff kills the complementary frequencies exponentially and its derivative on the unit strip is O(D^(−1/2)). FB16–FB17 give o(F_(N−1)²) after pairing. The two choices of alpha give arguments 3π/8 and π/8 for −exp(i alpha)gamma. Upward shift by i/2 yields two factors of weight N−1/2. The reverse half-shift for the square-root denominator has modulus sqrt(|z| |z−1|), hence the bound in FB21. Flatness and smooth cutoff give the required vertical contour decay for each N. Replacing the shifted Gaussian thus costs little-o, and the nonnegative real part of the second term contradicts the positive high-frequency contribution of the first.

### 32. FB7. Orders, normalizations and multipliers (FB22)–(FB26)

CP2 excludes a flat nonzero real combination. If two independent functions share the leading order they may be used as given, otherwise cancellation raises one order. Angular analyticity supplies common nonzero subarcs. In the power test the input sign is (−1)^l since ell=1 mod 4. Homogeneity after rotation gives FB23. The identical quadratic actions on the two axis data cancel from T, leaving S2=L/(2(z+j)). The numerators of the multiplier differences reduce to cos or cos±sin−1, whose complex zeros here are real integral shifts. On the chosen grid the normalized moduli have positive lower bounds. For λ→+∞ the factors at q and q+1 tend to 2 exp(iπell/2) and −(1+i)exp(iπell/2), also on the adjacent input line. Thus the limiting ratio is (1−i)A1/B0.

### 33. FB7. Distinct orders and equal leading order (FB27)–(FB28)

If the degree-two constant difference vanishes, LC_i/((j_i+1)C_i) is common. The degree-three difference then contains the nonzero difference of b²/(j_i+1). The 1/z term at degree two is nonzero for a nonzero common value, while the entire degree vanishes for zero common value. For equal j the forced determinant is W'=det(C,C'')=0. If W vanished, real analytic continuation would make the two leading functions proportional. Thus W is a nonzero constant and v is globally real analytic even at zeros of an individual component.

### 34. FB8. Constant angular coefficient (FB29)–(FB30)

Constant v restricts C to a single circle eigenvalue. If all pressure coefficients were constant multiples of C, another cosine order would have zero Cauchy jets, contradicting CP2 by the equation. The first deviation D must therefore occur at a free shift m divisible by four. The degree-m term cancels by the multiplier period and shift one is absent. The two subsequent shifts are exactly the new free input responses minus D_i/C_i times the old ones. For D=alpha C, the transverse part of LD is 2 alpha' C', forcing alpha constant. Otherwise at an unequal ratio point, cancellation of the degree-two constant leaves a nonzero degree-three constant because k differs from j. The full degree-two difference vanishes when v=0, and its reciprocal-exponent term is nonzero otherwise.

### 35. FB9. Nonconstant v, pressure and exact small shifts (FB31)–(FB34)

The constant W gives the basis C,C' with transverse coordinates 2v' for L²C and 4v'''+6vv' for L³C. CP7 gives e/2 as the quadratic coefficient in E. Three constant-potential insertions and subtraction of the shift-four pressure give rho_* in F. For shift four the exact bracket after the common exponential is (M0−M2)v'(a+1/(2(z+j)))/(z+j+2). The free D and direct fourth correction cancel by periodicity. Shift five has leading coefficient (epsilon i)^5(−M1−M0)e v'. The remaining products contain at most two powers of L acting on C or two parallel vectors. No D derivative enters those orders. Thus the entire two coefficients, including rational remainders, are constant multiples of v'.

### 36. FB9. Adjacent relation in the nonconstant case (FB35)–(FB36)

At a point with v' nonzero the normalized coefficients are bounded away from zero on the relevant half-lines. The limits 2a v' and (−1+i)e v' give gamma=(j+3)(1+i). This does not use the opposite sign test. FB16 and FB17 on the restricted positive tail give FB36, with exponentially small correction relative to F_(N−1).

### 37. FB10. Quotient and extraction (FB37)

Use fixed evaluation differences annihilating v'. All shifts below six then vanish exactly. At weight N+6 the high tail of H_N and FB9 force the first quotient identity. The exact constant at shift six is proportional to (M2−M0)(f_*−av u) after removal of the common rotation, so its replacement error gains 1/|z|. The restricted norm of H_(N−1) on a subsequence and the adjacent relation give line two. After separate cancellation of its terms, FB17 and the shifted FB16 identify H_(N−1)/(z−1) and H_(N−2) to errors o(F_(N−2)). The bound sup exp(−cλ)|z|=o(1) on this tail absorbs the earlier exponential errors. The high-tail subsequence for H_(N−2) gives the third identity. No common subsequence for all three masses is assumed.

### 38. FB10. Kernel and alternating products (FB38)–(FB41)

I enumerated the ordered monomial insertions in A and B, then solved V B_(−1)=A_(−i) with the input exponents shifted in each product. This gives J2=L/(z+j+q), the J3 coefficient −(1+i)T/4, zero quartic reciprocal term and quartic second term L²/2. Active denominators give the polynomial degree bounds for all remaining entries. Independent alternating products give FB40. D61 is real modulo v' and gamma times D70 is purely imaginary, so both vanish separately. The first two constraints give precisely FB41.

### 39. FB10. Final angular obstruction (FB42)–(FB43)

Using the basis C,C', the computation retains an arbitrary constant times v' in w_* before projecting. Summing all q,p,l triples yields FB42, including the sign of −2i beta e v'. The imaginary and real equations give X≡(6+8/(j+1))vv' and vu≡−3a² vv'. Only constant scalar combinations of congruences are used. The final coefficient simplifies to −(5j+14)/(3(j+1)^3(j+3)(j+5)), nonzero for every allowed j. This would make v constant on an open set where v'≠0, impossible. See check_fb.py in the run directory.

### 40. FB11. Consequence and hypotheses

All possible pairs of leading real components have been covered, including cancellations, individual angular zeros, the zero eigenvalue case, and the nonconstant angular equation. Therefore the scalar real flat displacement vanishes on a buried collar. This gives an analytic negative germ by CP1, to which DA1–DA5 and L1 apply, contradicting compactness through CP5. The normalization and both outgoing conditions enter through CP2. No nonzero pointwise pressure, rotational exposed wall, or analyticity of the original smooth seam is assumed. The named q and g impose no further premise.

## Reference checks

The native theorem service returned HTTP 500 on each of five searches. The web fallback supplied matching statements. Internal cross-references were checked against the supplied derivations.

### CP2, A §6, L2, DA2. Rellich and continuation

Apply first outside a ball enclosing the two materials. The incident coefficients agree exactly, so their difference satisfies the outgoing condition and has zero full complex amplitude. The conclusion extends to connected E by interior analyticity. Equality of intensities alone would not suffice. See [David Colton, Inverse Acoustic and Electromagnetic Scattering Theory, Theorem 3.1](https://library2.msri.org/books/Book47/files/colton.pdf#page=14).

### CP2. Real radiating projected mode

In d=3 the outgoing normalization is exp(ikr)/r. Use a ball as the excluded set, with normal directed into its exterior as in the source. The rotated scattered coefficient times the cosine is a smooth exterior Helmholtz solution by the rotation average. Its real values make the imaginary flux zero. The formula and k=1 force the whole projected far field to vanish, so Rellich applies. See [Chandler-Wilde, Graham, Langdon and Spence, Acta Numerica (2012), Lemmas 2.5–2.8 and (2.14)](https://www.personal.rdg.ac.uk/~sms03snc/chandlerwilde120405X.pdf#page=17).

### CP2, Theorem E, A §6, DA2. Exterior uniqueness

For a bounded Lipschitz open set the source uses a connected exterior, local H¹ up to the Lipschitz boundary, trace data and Sommerfeld radiation of the scattered field. The individual walls are smooth. Both right-angle and reentrant seams are locally Lipschitz. The prescribed data are zero for the total, so scattered differences have homogeneous boundary conditions. The mirror incidence is the same. This justifies both reflection uniqueness and identification of the common total with Z. See [Chandler-Wilde, Graham, Langdon and Spence, (2.12), Corollary 2.9, Theorems 2.10 and 2.12](https://www.personal.rdg.ac.uk/~sms03snc/chandlerwilde120405X.pdf#page=18).

### CP2, DA2, FB2. Smooth own-wall Dirichlet regularity

Use the identity principal matrix, −Δu=k²u on each smooth own exterior. A cutoff on a bounded truncation vanishing near its outer boundary gives H¹₀ data. The cutoff commutator is supported away from the wall, and smooth by interior regularity. First get H², then iterate the H^m to H^(m+2) estimate and embed. The proof transfers jets across an open overlap and never applies a smooth-boundary theorem to the reentrant corner. See [J. K. Hunter, Elliptic PDEs, §4.12, Theorems 4.30–4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf#page=27).

### CP2, L1–L2, DA4–DA5. Interior analyticity and uniqueness

For the unit constant-coefficient Helmholtz equation real and imaginary parts are real analytic inside the domain. The projected meridian functions can be reconstructed locally as Helmholtz modes away from the axis. Continue over connected open sets only. At a zero-Cauchy patch the coefficient of the second transverse derivative is nonzero by ellipticity, so the PDE and tangential derivatives recursively kill all jets. Analyticity and continuation would then contradict the incident plane. See [O. Scherzer, Inverse Problems, Theorem 5.11 and following consequence](https://www.csc.univie.ac.at/files/InverseProblems_SS15/InverseProblems_full.pdf#page=68).

### CP3, CP5, A §§1–6, L1–L2, DA1–DA5, FB1–FB11

CP, E, A, L and DA arguments used for FB are included in the supplied text. The mentions of MT, PC2, PC12 and G1 carry no unproved theorem used in this implication. CP4 and the slit estimate are derived in the text and the relevant geometry is explicit. The Baire, polynomial approximation, identity, Cauchy, Sobolev and Plancherel steps are standard results used on complete spaces, compact intervals, connected analytic domains, fixed strips or real Fourier lines, respectively. No additional external-paper result is imported.

## Reproducibility

The [original input](prompt.md) was preserved. The two independent SymPy 1.14.0 checks ran with assertions enabled.

- [check_cp.py](check_cp.py) recomputes the monomial recurrence and normal-orders the operator through derivative deficit five for both cases of CP9.
- [check_fb.py](check_fb.py) enumerates kernel insertions and expands the alternating products through shift eight. It keeps an arbitrary constant times $v'$ when substituting the angular constraint.

The native Rethlas verification agent used the project configuration `gpt-6.3-astra` with effort `max`. Local main at `887cc46427636bbdd235160a112f9a30ae81d040` differed from the read-only upstream HEAD `e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7`. Existing changes were preserved. This is a mathematical proof audit with exact algebra checks. No Lean formalization was performed.
