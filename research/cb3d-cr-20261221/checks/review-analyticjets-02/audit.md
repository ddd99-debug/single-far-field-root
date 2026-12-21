# Verification of the mirror chamber construction

Run `20261221T121330Z_60c1666d01b7` covers the supplied W, H, J, N and V arguments. The candidate proof is preserved in [prompt.md](prompt.md). The machine-readable verdict is in [verification.json](verification.json).

## Scope

The comparison uses the same normal from the chamber into the exterior, physical wave number one and the sole incident wave exp(iz) with coefficient one. The normalized real pair uses a fixed invertible comparison matrix. The actual even chamber pair includes the compensating minus sign. The four distant parameters restore the whole spectral cluster. The auxiliary doublet and static sector calculations do not supply the final spectral data.

The audit checks the recomputation of both boundary problems by the solution operators on each deformed geometry. It includes the finite angular iterations, the two scales at rising grades, smooth convergence and convergence in the complex neighborhoods for V. Robin loss, equality on the open face, far-field equality and extra continuation conditions are outside the conclusions. No numerical solution of the boundary problems or Lean formalization was performed.

## Independent arithmetic

The following scripts reproduce finite identities using a separate implementation. The checks at selected high orders supplement the general arguments under L and K.

| File | Calculation | Result |
| --- | --- | --- |
| [trace_audit.py](trace_audit.py) | Angular Fourier shifts in the center recurrence and the change to a radial graph | T6 vanishes. The degree-ten trace agrees term by term, including all four high wall coefficients. The radial logarithm agrees through five. |
| [face_audit.py](face_audit.py) | Real sine and cosine separated equations and derivative products to relative order five | J.15 gives 14/15 and −472/15. The period factor is −192/5. The first harmonic gives zero. |
| [higher_audit.py](higher_audit.py) | Degree-four interpolation for the two static traces and exact scaling arithmetic | J.3, M.1 and M.6 agree. L.3 through L.5 also agree at the even orders 8 through 48. |
| [jet_audit.py](jet_audit.py) | Direct high wall variations, previous resonances and the last center multiplier | The tested identities agree at orders 10, 14, 18, 22, 26 and 30. |

## Sequential findings

### 1. Theorem E, (E1)–(E6)

Invariance of the unique outgoing solution gives evenness in x. Conjugating the cylindrical Laplacian by sqrt(rho/b) gives the positive 1/(4 rho^2) potential. The face argument is pi/4−atan(h/u).

On even homogeneous polynomials vanishing at x=0 the transverse Laplacian is triangular with nonzero diagonal j(j−1). Its complementary even harmonic has trace cos(m pi/4). Differentiating the harmonic in degree gives trace −(pi/4)sin(m pi/4) at resonance, yielding E5 with the displayed sign. The log-free center part of this correction is zero.

### 2. Theorem E, flattening and (E9)–(E11)

D(a,u)/D(A,U) is identity up to O(R). Each face maps exactly and the two inequalities have the signs of the two parameters on a small collar. Scaling by R² leaves transverse error O(R) and angular terms of order at most two.

Periodic difference quotients preserve zero traces. Energy absorption after real parts bounds differentiated solutions, with the L² quotient supplied by the preceding H¹ bound. The loss of one graph derivative fits j+2N+6. Poincaré in the strip angle controls unweighted values. Treat angular and mixed derivatives by the two spare orders of E10. Tangential difference quotients and solving for the pure normal Hessian then yield E11.

### 3. Theorem E, (E12)–(E14) and dependence

Even Dirichlet frequencies are 2+4p. For each, the line fundamental solution is −exp(−nu|w|)/(2nu). At noncritical weights both convolution tails are summable after extracting the slow exponential. Finite unweighted energy excludes the growing solutions.

The angular polynomial inversion is triangular on the complement and 2m d/dlog r+d²/d(log r)² is onto on the kernel for positive m. The physical particular term kills the equation before multiplication by R². The exact lift costs R^(m+1) times log powers. Old decay rules out all smaller exponents.

E11 starts two angular derivatives above l_0. Each recurrence loses at most two, ending at j+1. Because the field starts at order two, the degree N graph Taylor error is multiplied by at least one additional power, also after the two scaled derivatives. The bounded complex strip projections converge with half a power to spare. Fourier projections and Cauchy estimates recover the asserted stronger angular norm.

### 4. Theorem E, (E8) and zero test

On the negative face the normal is increasing angle to leading order. Differentiation of 2cua gives 2cs, and −10 sin(−10 pi/4)=10 gives the coefficient 40T10/pi. Multiplying by the weight or making the smooth distance change preserves the first log. Equality of the totals on the connected union exterior would give a smooth one-sided trace from the smooth individual wall. This is the stated necessary test only. The algebraic assertion T6=0 is checked below.

### 5. Local construction, (T1)–(T2)

The x-power recursion starts with p20=1/2 giving ua, so the new wall coefficient has multiplier one and the analytic implicit argument uses derivative one. Direct homogeneous recurrence gives the displayed H3,H4,H5. Independent rational computation in trace_audit.py also checks the required center coefficient and T6.

### 6. Physical recurrence, (T3)–(T5)

The degree m+2 particular denominator is 4(m+1), the harmonic trace correction is m h3. At m+4 the m±2 terms have divisors 4(m+3) and 12(m+1). The Y terms cancel, leaving sigma·m(1−15/((m+1)(m+3)))/(120b²). This gives zero at m=2 and −4/(105b²) at m=6.

In trace_audit.py the unperturbed degree ten trace is recomputed over rationals on an interpolation grid in b² and Fourier eigenvalue of degree at most four separately. The wall terms are affine in H6–H9 and at most quadratic in the two frequencies, checked with separate input and wall frequencies. The 32b^10 conversion, K product derivatives and T5 agree. No assignment to the outgoing free coefficient is made.

### 7. Direct graph term, (T6)–(T8)

Differentiation on the straight arm gives −L0 c/6 at degree three and −10h4 c−L1 c/(6 sqrt(2)) at degree four. The two induced harmonics have divisors tau/sqrt(2) and tau. Only n−2 survives the last Laplace inversion on the ray. Together these give T6 with (2n−16)h4 and no e0. The imaginary projection uses Im(conj(c)c'')=omega' and L1=−2Y/b³. The actual derivative includes both center responses. A coercive thin Dirichlet collar with cutoff data justifies C¹ dependence.

### 8. Finite radial trial (T9)

The series check in trace_audit.py gives zero difference to fifth order. Reflection preserves f, and all odd terms in the exponent difference are positive on v>0. The open interval fibers prove the asserted topology. The sixth angular coefficient varies. On x=0 tangency for all planar n forces alpha=0,beta=bw, and the axial derivative gives 2w·n=0. The remaining infinitesimal rotation is incompatible with the nonconstant jet. This trial does not provide the later spectral data.

### 9. O1–O2, truncated exterior and (O.1)–(O.2)

The odd difference of the radial profiles has the required sign and the rescaled collar can be fixed analytically in b². Substitution of the outgoing polynomial gives N_b,l. The coefficient products are bounded by 1/j!, the limit polynomial is exp(−iw), and real radial flux precludes positive real roots. At zero, the negative DtN term controls constants. At positive b, compact trace and uniqueness give invertibility.

The static dipole has the asserted sign by oddness and the decay gradient estimate near its zero plane. Angular separation gives the two stated potentials. The test product is positive and its Laplacian begins at 2(a+u), so small-sector comparison gives positive leading amplitudes. The shape and interior equation have no linear variation at zero. Scaling the incident linear term contributes bD cos(theta) with the response B1.

### 10. O3, (O.3)–(O.6)

The six centers are disjoint throughout R>9 and the local translation pullbacks fix the origin. The off-diagonal operators and evaluation at the origin are O(1/R), so real analyticity and the limit 1 of Im(conj(C)D) allow a finite R in the required interval. Scaled outgoing layer data give O(b) on remote components and O(b²) returned variation in the central scale.

Endpoint division by sin uses the even C² error. The two arcs separate the leading cosines by at least 3/2. With G=2(c_re,c_im) the determinant exceeds 4|mu|/b³ and the Frobenius norm is bounded by 4sqrt(2)A0|C|/b². These imply O.6.

### 11. O4, topology, vanishing necks and complete doublet

Transverse flares can be placed away from the opposite body by positive clearance. Attaching on a tree to each radial ball and their union adds connected lobes without a new complementary component. A small ambient change preserving the first jet preserves the local crossing.

A segment has vanishing H¹ capacity via the logarithmic cutoff. On the common truncation, the uniform Gårding bound, strong compactness of the trace and density of avoiding tests give the unique exterior limit. A homogeneous cutoff test gives local energy convergence. The chamber uses compact interior trial spaces and lower semicontinuity of zero extensions. The central cell is spectrally separated for small b.

Projection to the three ball ground states is injective by compactness, hence an equivariant isomorphism. The simple positive ground state accounts for the invariant line. The other plane is irreducible and the operator symmetric. Continuity and the two straddling endpoints tune exactly the doublet.

### 12. O5, (O.7)

The parity-restricted eigenspaces are simple. The compact buried speeds permit the Eulerian Dirichlet derivative and give the negative integral of the squared normal derivatives. A linear relation gives a constant ratio on an open patch, impossible by zero extension and interior uniqueness. Symmetrized tests preserve the rank. The two corrections are buried and leave the exterior fixed.

### 13. O6, (O.8) and absence of rotational patches

The ninth-degree cutoff has norm O(delta³) through six radial derivatives, also after the amplitude derivative. The analytic field pullback and E therefore bound both free responses, leaving the order-one direct 2lambda c term. At least one endpoint gives a strict obstruction. Six varying position and normal rows span by independent one-jets, and the determinant argument gives density with J-related patches paired. Baire applies in the open subset of the closed smooth graph space. Buried retuning does not alter this test.

### 14. O8, splitting and (O.11)–(O.12)

Polarizing the compact-support shape formula gives three symmetric products. A nontrivial quadratic relation forces a locally constant derivative ratio on an open patch, so the full restoring derivative is onto. The odd half-chamber ground state is simple and sign-definite. Rotation and absence of a cyclic invariant supply the two types of zeros of the wall derivatives, preserved by small even changes.

Angular differences and the shifted reflected transverse inverse give H² near the edge. The pressure data vanish linearly, so their zero extension permits trace lifting. Orthogonality to the doublet gives Fredholm solvability for Y. Green pairing yields the minus sign in O.12. Factoring a hypothetical annihilator through the two, then three, independent constraints and evaluating at the respective zeros forces Y to equal a chamber mode locally by its Cauchy data. This contradicts the nonzero trace. The resulting determinant variation is transverse. This nonsymmetric variant is auxiliary only.

### 15. Lemma P, P1–P2, (P.1)–(P.7)

Independent moments follow by strict monotonicity of s². The shell displacement is O(delta^(m−3)), with first derivative O(delta^(m−4)), and its scaled derivatives obey the same bounds. On the indicated disk the form difference is small and acts on energy O(delta²). Cauchy extraction gives the exponent 2+j(m−4) in P.5.

Fixed-coordinate first and second coefficients follow by expanding the composition, giving exactly P.6 without a factor two in the second Taylor coefficient. Angular derivatives suffice before scaling, so transverse extraction costs delta^(−l) and log powers. For l=m the quadratic and cubic bounds have powers m−6 and 2m−10.

### 16. P3, (P.8)–(P.10)

At degree 2−m the radial divisor is −4(m−1) and the trace of the second harmonic is sigma. The negative resonances admit the stated polynomial inversion and zero has no Dirichlet kernel. The lifted r³ error has square integrable residual. With the outward inner sign the coefficient is −m pi/2, while both arm terms are positive multiples of Y K_a. Lower constants tend to zero by P.7 and the residual pairing by P.5.

The leading harmonic is odd across a straight ray. Thus its derivative changes by relative order four on the cubic wall. The first moment kills the delta^(−2) contribution, the order-one relative term is absent and the remaining moment gives P.3 by angular integration by parts. Taking the imaginary projection gives (m−4)/6.

### 17. P4, (P.11) and parameter dependence

For m=6 scaling the first variation by delta^(−4) leaves a finite-energy harmonic quadrant problem. Lifting on the log strip and angular Poincaré give existence and uniqueness. The scaled face derivative is of order delta³, the second original derivative term of order delta^8 in the trace. Substitution gives the real common coefficient in P.11. Two uniform baseline derivatives give compactness with one derivative. All fields here are from the original single-wave boundary problem.

### 18. D4, R2 and R4

The degree-one ball radial numerator has derivative r sin r and first root between pi and 3pi/2. The second radial root is 2pi, and higher sectors increase the first Rayleigh quotient. The normal derivative basis is a common nonzero scalar times n_i. Consequently the shape matrix includes the surface factor r_*².

For the separated limit, compactness of zero extensions and convergence of eigenvalues give norm convergence of extended gradients for projected frames. The contour bound sup lambda/|lambda−z| controls derivatives of the spectral projection. Gram normalization stays nonsingular. Terms from the frame derivative vanish in the limit by the shrinking offsets from one, and a uniformly bounded second derivative gives a uniform contraction. F2 needs the direct sum with the high central spectrum and its own four controls.

### 19. F1, (F.1)–(F.2)

The chamber variable p=−u gives T=(q−p)/sqrt(2). The exterior uses p=u. Differentiation into E changes sign on passage to the chamber, accounting for −T_b^{-1}. On the unexchanged quadrant the entire sine basis has frequencies 2,4,6,… . Linear endpoint lifting leaves the same strip estimates. Only finite graph norms are required at each fixed degree.

### 20. F2, exact base triplet

The ordered negative radial interval between the central poles connects to the negative sphere along the axis. At fixed b the only limiting modes near one come from that sphere. The central eigenvalue is separated by containment, and the ball provides one lower and three cluster modes. In the J splitting the admissible products are n_x²,n_z²,n_y²,n_x n_z. Two axial profiles and the first two cosines span them on an interior latitude interval. Two rotational corrections tune the line and plane first. Strong frame convergence and R4 then give the four-variable derivative and the complete gaps.

### 21. F3, (F.3) and local inverse

The two-ball coefficient determinant is of order b with nonzero leading constant. Mapping the two Fourier vectors to the coordinate basis costs O(1/b) with bounded inverse. Its action on C stays bounded by the static leading term. Rotation fixes the constant background, so the same estimates hold for complex shifts of the incident pair.

For dual energy inputs the physical factor is b. Central isolated inversion is real static plus O(b), and remote returns also cost O(b). Conjugation by T_b preserves the real static block. For fixed b, opposing solutions for the same bounded collar input have identical weak limits by cutoff density. Their homogeneous difference on the unchanged collar improves strong L² convergence to H¹ locally. Taking eta after b suffices for operator norm control.

### 22. F4, (F.4)–(F.5)

The upper series bound for 2J1(4)/4 is −1/45. The lower bound on J0 up to 2 is positive, so j1<2j0 and the strict exponents can be chosen. The Agmon identity uses a real cutoff constant on the center. The transverse disk gives the factor (alpha'/j0)². Whole-space Sobolev and the support volume bound absorb the mass. An O(eta) difference in length contributes a bounded factor.

### 23. F4, (F.6) and uniform normalized local energy

Lifting U_i/rho^i gives the ordinary Helmholtz equation in 2i+3 dimensions. The unchanged cap section inherits uniform sign and boundary derivative from the simple ball zero. Small downstream volume gives the comparison principle, hence positivity. Geometric Harnack chains use O(1+|log eta|) balls, producing polynomial losses. The smaller disk ground state times the sinh quotient gives the exponent j_i/vartheta<beta.

In the scaled meridian the potential is bounded and the cubic walls leave 2(p+q) as the leading barrier Laplacian. Fixed tangent disks and Harnack give the necessary lower arc data. For the reverse estimate the harmonic lift has zero extension subharmonic locally. A fixed exterior volume fraction gives geometric decay of the local supremum. A pointwise doubling sequence would have summable travel by the interior power bound, contradicting local boundedness. Cutoff energy then gives the uniform normalized H¹ estimate.

### 24. F5, (F.7)–(F.9)

Testing on the triplet determines the multiplier by the fixed moment matrix. The gapped complement and the remaining moments determine the field. The bordered matrix is symmetric and vanishes exactly for the full cluster. The derivative of the frame drops out since its test moments vanish.

The central variation applied to either unit-test mode has exponential size exp(−alpha L/eta). Integrating the two-factor matrix derivative gives exp(−2alpha L/eta). After mode normalization the end error is bounded by C(b)exp(−(2alpha−beta)L/eta), so the local b^(−1/2) norm conversion is absorbed. The exterior end blocks cost C(b), multiplied by the same small retuning. Real pair conjugation is legitimate since only the local forms commute with T_b. The full radiation condition is retained.

### 25. F6, (F.10)

Rotate the prescribed end controls, incident components, tests and moments along with the graph. On complex shifts of size c/M the trigonometric bound costs exp(c) in each fixed derivative, and the two base order-one normalizations agree. The bordered and exterior equations extend analytically with those prescribed data. Real covariance fixes the continued coefficient by uniqueness. Contour shifts yield exponential Fourier tails for actual solutions.

### 26. G1–G2, graph signs, (G.4)–(G.6)

On Q the graph speeds of q=h(−p) and p=−h(q) are both F. On E both are −F. Zero Dirichlet differentiation therefore gives opposite traces. The Hadamard integral for the unit-test modes uses s² times support length delta times speed delta^(−1), giving the extra delta² in the restoring motion.

Splitting the two boundary data through the bordered inverse allows multipliers whose sum is zero. The true end cost uses 2alpha>beta. The central L² boundary data cost sqrt(delta). Duality against the normalized local inverse uses the same factor b on both sides. Angular energy control for an L² source followed by the shifted transverse quadrant estimate gives the required adjoint H² trace bound. No angular derivatives of the input speeds enter the bound.

### 27. G3, (G.7)–(G.9) and Lemma G

The harmonic correcting equal cubic-wall errors is −2h_* c_* cos(4phi) and the radial divisor is 12. The free sine contributes +4d and −4d on the two arms. The singular test needs L0 psi sin(2phi)/4 and a constant −2h_* psi. The inner normalization is −pi. Each product begins at 4c_*psi s^(−2), with the opposite d terms canceling. The remaining moment produces L0(cY)/4−Y L0 c/12. Subtraction doubles the average, and the real basis rotation gives −i mu c_Q.

### 28. W1–W2, (W.2)–(W.5)

Projection onto the direction perpendicular to c gives omega Y'/2+omega'Y/6. The integrating factor |omega|^(1/3) gives the integrable weight |omega|^(−2/3). Positivity of the real product fixes a unique mu, including the constant component of the data. Factoring the odd zero at either end yields the even integral W.4. Analytic continuation of the real products uses the reflected conjugate. The strip bounds survive division on the short strip by C² closeness. Two differentiations in solving for X give the N³ estimate.

### 29. W3, (W.6)–(W.9) and physical limit

The ratio N_j/M_(j−1) dominates log² N_j. The tail losses for the coefficients and for the controls are polynomial times a Gaussian in log N. The scaled pulse costs delta^(−K−1) in the working norm. Summing G.3 to N' costs at most N^(2k0+7−D0/2) E0. The genuine Taylor remainder is quadratic in the working cost. The complementary tail uses the retuned new solution.

Taking P=2L+8 leaves strict powers beyond (N')^(−P). The uniform threshold precedes the choice of b then eta. Induction in the power upgrades decay for each fixed norm. Summable graph and basis changes preserve flatness, gaps and topology. The same fixed T_b and a common b^(−2) pressure factor recover both physical phases. Nonparallel directions persist by invertibility and normalized closeness.

### 30. W4, (W.10)

Reflection in p followed by negation preserves the leading and sine coefficients and reverses the cosine coefficient. With the opposite cubic wall coefficient the only unmatched degree-four freedom is d_Q. The cancellation of its derivative contribution in G does not determine d_Q itself.

### 31. B1–B2, (B.1)–(B.3)

For the symmetric centered pole the degree-four sine projects to zero. The boundary perturbation is away from the pole, so the ratio derivative uses only the fourth coefficient of the data −f times the kernel derivative divided by c. Differentiating the normalized radial solution at the boundary gives −1/(2(l+1)). The value and potential derivative have inverse-square and logarithmic singularities respectively on one side of the pole. Multiplication by the common nonzero sine on the punctured interval preserves independence, giving two fixed speeds.

### 32. B3, corner kernels and (B.4)

The cutoff disk kernel is O(distance^(−1)) and the forcing belongs to L^p for 1<p<2. The coercive correction and the cutoff Green identity give the stated Poisson representation with the outward minus sign. Positivity follows by comparison and the local barrier. The singular patch is unchanged by the rounding and controls, so differentiated bounded-energy corrections converge by zero extension, interior testing and convergence of energies. The vertex coefficients follow from the fixed-chart estimates.

Symmetric rounding preserves the zero at the central shape and the derivative remains invertible. Under p=epsilon P,q=epsilon Q the ratio gains epsilon². The difference of the two potentials divided by epsilon² tends smoothly to one with the same shape for both. Integrating the potential derivative gives B.4 without amplifying a shape error.

### 33. B4, passage, simultaneous tuning and uniformity

Flattening and reversing the circular bend preserves two ordered radii over S. Interpolation to the old two radii is over a small axial interval with positive clearance. The enlarged passage includes the original cell. Each lifted mode stays positive downstream by the small-volume comparison. The chamber remains connected and the distant retuning uses the same spherical limiting derivative.

Restriction to the unopened cell weights each kernel ratio by the trace times its positive leading coefficient. Uniform continuity on the smaller pole arc controls this average regardless of the small trace size. Choose epsilon before ell, then b before eta. The inverse-derivative self-map is continuous and maps the closed parameter ball inside itself. Compactness with the first two scales fixed supplies the local Harnack, positivity and normalized inverse bounds, before the all-mode threshold.

### 34. H1–H2, (H.2)–(H.3)

The four powers are independent in the weighted Gram matrix. Scaling the dual profile by delta^(j−1) realizes exactly moment j. The sum of the chamber third-order terms gives 16dD inside the derivative with the stated normalization. Substituting A=A1+Y/2 and B1=B2+D/2 leaves −4(RY+B(R,D))/pi and +16dD/pi in the difference. These multiply present discrepancies.

### 35. H3, (H.4)–(H.6)

At d=0 the reflected polynomial has the two required traces through six. The additional fourth sine creates opposite trace errors ±4kd, canceled by −4kd cos(6phi), and the order-six inhomogeneous divisor is 20. There is no log through six. The order −2 correction of the fourth test has divisor −12 and the degree zero angular divisor is −16. The factor 1/192 follows. Exchange parities make the inner lower terms integrate to zero, and the leading endpoint errors vanish by both straight traces. The remaining constant is −2pi times the fourth variation.

### 36. H4, (H.7)–(H.10)

The first two test derivative coefficients on I are 4psi and L0 psi/3. Multiplication gives M2 and 16d psi with the indicated opposite and equal signs. The fourth-field and degree-six d terms give 4d L0 psi/3−4psi L0 d/5. Geometry cannot carry four angular derivatives at this relative order. The leading field against the degree-zero test, the two second corrections, and the L0²c term with divisor 12·32 give 1/24,−1/18,1/48.

The only transverse term with D vanishing at an endpoint is (6/24−1/18) Im(conj(c)c'')D''=7omega'D''/36. The e term vanishes there. Signed graph speeds and the inner coefficient −2pi yield H.10. The s^(−1) moments vanish.

### 37. H5, (H.11) and conclusion

The two D'' endpoint values form an invertible pair. Dividing the even numerator by the odd simple-zero Wronskian gives a regular odd periodic function, so the primitive is even periodic. Real projection then solves the parallel equation. On a strip of width a/N factoring the zeros costs at most a polynomial in N. The finite order of H is fixed and e need only be bounded.

After truncation the discarded discrepancy products are quadratic up to the strip tail. The weak errors are made summably small by choosing the radial exponent after the angular costs. B.1 supplies d=0 and initial O(b) mismatch with uniform constants. The W induction applies. Degree five is nonresonant, while degree six is log-free. Differentiating the matched polynomials therefore gives physical error O(s^5).

### 38. C2, (C.2)–(C.4)

Factoring omega by the signed endpoint coordinate gives the local equation x f'−gamma f after the smooth weight change. The Taylor coefficients divide by j−gamma. For this sequence of exponents no even Taylor index equals gamma. With q>gamma the Taylor remainder and its q differentiated terms are integrable. The homogeneous branch fails even C^q regularity. Matching the two regular primitives is precisely vanishing of the indicated finite part. The interior correcting bump has nonzero period because omega has constant sign.

### 39. J1, (J.1)–(J.4)

The exterior center value at degree six contains −e_E. Conversion of the T3 multiplier supplies −4b²/105, hence the e_E coefficient is positive. Substituting the scaled jet normalization in T4 at b=0 gives the 1/(32·405) fourth derivative coefficient. K7 and K9 variations have slopes −1/9 and 2, so the two constant jets can enforce J.3.

The derivative of the spherical DtN at zero cancels for l>=1 and leaves the constant projection. The static Dirichlet forcing for a unit constant is nonzero constant, so the first constant-input correction is proportional to the whole static solution. Remote returns vary only by O(b²) on the scaled patch. The O(1/b) real normalization thus leaves errors O(b) in both extracted orders.

### 40. J2, (J.5)–(J.6)

Static exterior coercivity for differences follows from the homogeneous Dirichlet energy and zero extension. Positivity and the fixed local sector bound normalize both sectors uniformly even as ell varies. The meridian pole is outside the moving support. The Taylor disk radius is proportional to sigma^(−2), giving sigma^(2−l+2j) before normalization.

The fourth leading face products cancel for equal displacements. For the sixth the two leading derivatives are 6s^(−7). Each next density is (3/5−1)L_i plus the opposite 24d terms. With inner factor −3pi the response is ±8(X−L_iY/30)/pi. The quadratic limit involves the same two signs twice, so the real coefficient cancels in the ratio difference. All higher powers and the change of denominator give o(1).

### 41. J3, (J.7)–(J.8)

The narrow jet cutoff is O(tau) in the mixed six-derivative norm while setting exactly h7,h9. On the product of the xi and (X,Y) balls the second map is invertible since the two scalar potentials differ by one. Uniform margins are preserved by selecting sigma,tau before ell,b,eta and retaining the corrected triplet. Both fourth and sixth chamber ratios are covered by the same weighted-average argument. The normalized static comparison and T10 then give an O(b) physical residual.

### 42. J4, (J.9)–(J.11)

The log dual shifted by −log(delta) times the zeroth moment realizes the absolute log condition without changing the power moments. The extra logarithmic size fits the 1/3 error power. The equal-signed order −1 fourth products follow from the opposite parity changes at relative degree three. The new antisymmetric moment cancels there, and P4 cancels by leading antisymmetry. High jets are fixed through six only, as needed.

### 43. J5, (J.12)–(J.13)

In the symmetric singular recurrence no degree −4 resonance correction is needed outside the stated choice. A possible degree −2 log pairs at exponent zero with arbitrary leading regular data. The O(r^5) equation and O(r^7) trace errors give finite integrals, so that log vanishes. In the Laurent construction before degree zero a negative exponent cannot reach zero by the allowed degree increments. Reflection supplies the chamber terms.

Face products through the constant use field order eight and test order zero. The inner omitted sine term has factor −3pi. Differentiating the lower amplitudes at fixed jets supplies the other constants, and the basis motion is included once. The two new P moments cancel d and yield 4/(3pi) times the displayed operator. Its projected transport has coefficient 6/5 and exponent 1/3.

### 44. J6, (J.14)–(J.15) and scalar compatibility

Under p reflection the negative arm contributes the opposite coefficient at s^(−1). The signs of both displacements give −4/(3pi) on the difference. In variables P,Q the two normalizations and derivatives contribute 2·2^(−3)·2^(−1), and the leftover P^(−1) contributes sqrt(2).

Independent real sine/cosine recurrence in face_audit.py gives (14/15,−472/15). The transport annihilates the projected first and third input cosines in its range, so ell(cos2)=2ell(1), ell(cos4)=5ell(cos2)/4. The frequency-three profile yields −192ell(1)/5. Since ell(sin²) is nonzero, so is ell(1). The frequency-one profile instead gives zero. The pivot depends continuously on the bounded finite data used here.

### 45. J7, (J.16)–(J.17)

At the reference the transverse coefficients from H.8 are 1/6 and 7/36. Division by 4omega/3 gives −1/8 and −7/48 in Y'. The exterior response has real part proportional to Y+D''/4+D/24 and the specified transverse part. L kills constant and first harmonics. Thus integration by parts for compact D involves no endpoint contribution even when Y has different constant values at the two ends.

The commutator adjoint acting up to F' gives −20x^(−3). The leading contributions on D are −150+175/3−300−20=−1235/3. Compact support sufficiently near zero works uniformly for bounded E_i. Trigonometric approximation after division by sin^4 preserves the two required endpoint jets. All higher e-response terms in the pivot carry the factor 4b²/105.

### 46. J8, (J.18)–(J.19) and exact finite sums

The independent D_* direction leaves the H endpoint choices free. Compatibility first determines t1 at gamma=1/3 and then t_* at gamma=1, with recomputation of all affine answers. The true T derivative uses individual exterior responses and the direct jets. The mixed six-derivative norm of the latter has a factor delta. Taylor subtraction on the endpoint rectangles works for either exponent with q>gamma.

The log profile has no growing coefficient in the principal change. All angular losses precede the radial exponent. Weak errors sum to N^(−4) times the residual and genuine second-order terms to N^(2L) times its square. The retuned new solution supplies the remaining tail. J3 and the uniform iteration give a common limit. The seventh equation is nonresonant, so matched sixth data imply the asserted pressure through order six. T10 is zero for the physical normalized exterior. The supplied Laurent code uses the same trace and derivative convention as the independent face calculation.

### 47. K1, (K.1)–(K.3)

The chosen trigonometric space is invariant under exchange. Each sine is an eigenvector of exchange and its Gram dual has the same parity. Hence the zero exterior rows for multiples of four hold also in the stated log convention. When lower obstructions vanish, the reflected polynomial solves the chamber equations and both traces, with the free coefficient fixed uniquely by this functional. Induction kills resonant logs. The two sine-to-center signs in T3 cancel and the scaling gives beta_l as written. For provisional rows the last-amplitude difference starts at l and the high jets start later, so no earlier omitted log is needed to compute those changes.

### 48. K2, (K.4)

The Euler change t=exp(x) converts the weights to independent exponential polynomials. The positive bump Gram matrix is invertible. Scaling shifts logs by log(delta), giving a unipotent triangular system with polynomial inverse. An integral cut off at the origin for a degree j jet has constant term delta^(j+1−l) times a log polynomial, including l=j+1. Subtraction by dual profiles therefore costs only delta^j with log factors. The signed jet coefficients match on the two sides.

### 49. K3, Green prescription and (K.5)

Dirichlet differentiation gives E signs P−U twice and Q signs −P−U,−P+U. The prior field through m+2 and the singular test through zero cover the constant and lower powers since the first regular order is two. The small interval between the physical cylinder and the arm cutoff must be included. Its length is O(epsilon^5), so jets >=m−1 give no constant there.

The chart velocity is O(r^7) for each fixed motion. Subtracting the chart term recovers the fixed-coordinate derivative with sufficient remainder. The top sine contributes −m pi/2 and the other inner constants use previously determined responses or explicit jet derivatives. A finite bulk limit justifies comparison of constant terms. The G2 bound extends by C¹ velocity approximation at the edge. The integrated omitted arm terms cost delta^(1/2) times fixed logs, as does the bulk. Taking finite adjoints before testing on characters gives K.5.

### 50. K3, (K.7) and K4

For the restricted indices the first derivative costs at worst delta^(m−7) times fixed logs. The same bound with prescribed extra angular derivatives holds for material energy by localized angular differences. The coordinate correction in L² and transfer of the test derivatives give the strong error after angular Sobolev embedding.

With b,eta fixed the physical inverses need only low-norm smallness. Differentiated collar estimates cost polynomials in the high bound D at each fixed order. Shrinking to r0=c D^(−C) gives bounded rescaled charts by Taylor estimates using both vanishing first jets. The derivatives in theta are supplied beforehand, so no inverse of the small angular coefficient is needed. Scaling back costs only powers and logs. Small complex neighborhoods allow Cauchy bounds for the true Taylor error. Rotation of the finite bandwidth graph controls both the low and the high norms with fixed factors.

### 51. L1, (L.1)–(L.2)

Substitution is in the coefficients only. Recomputing from the free data makes the cost a finite sum of products of low mismatches with controls, and does not change an actual residual. Through relative order five no first correction can couple to the fourth log or the sixth free regular term. Formal reflected Laurent terms can be used at the odd relative orders.

On I the product picks up (−1)^j from evaluating at −s, and on Sigma it picks up tau_m. With the signed velocities these give L.2. At relative four the chamber product has parity tau_m. A sole lower m−2 change has the opposite parity, including its induced degree m particular. Straight traces vanish so endpoint shifts contribute no constant. For m divisible by four a signed m−1 jet gives symmetric trace changes and zero pairing with the antisymmetric test.

### 52. L2, (L.3)–(L.5)

Multiplying the regular and singular first corrections gives m L0(cV)/(2(m−1))−mV L0c/6. Its imaginary projection gives gamma_m=(m−4)/6. In P,Q units each angular second derivative coefficient at relative three is −2 times its relative-two counterpart. Scaling restores −sqrt(2).

The three angular divisors at relative five come from (m−5)^2 minus the squares of m+1,m−1,m−3. The homogeneous correction cancels the two traces. The derivative at zero gives −m/(2(m−3)(m−1)), to be multiplied by two. The mixed term gives 2m/(3(m−1)). Expanding the adjoints gives L.4 and 4gamma_m+6+b_m/a_m=16/3. An independent Fourier separation test in face_audit.py also agrees for all even m from 8 to 48.

### 53. L3, (L.6)–(L.8)

For even positive gamma the x^gamma Taylor term is precisely the source of a log, leaving two endpoint conditions and one homogeneous even solution. Fixing a midpoint value chooses a bounded inverse on the range. For all other positive exponents the finite part is the single condition. The adjoint third and second derivatives give the leading x^(−3−gamma) coefficient proportional to (gamma+1)(gamma+2)16/3. At resonance the free jet x^(gamma+2) produces the same nonzero factor.

For k=m−2 the extra functional on interior functions has coefficient k(lambda−gamma_k)/(k−1) and exponent −1−lambda, distinct from the first. It is independent also of the endpoint jets. Approximation in a sufficiently high angular norm retains surjective finite matrices near the chosen c.

### 54. L4, (L.9)–(L.11)

At m−4 the common leading displacement cancels and there is no relative-first term. At k=m−2, 2M3+4M2/sqrt(2) cancels except 2kappa_k cD, removed by the zeroth term. The individual exterior change still equals L.10. The transverse compensation of beta_k times that change is precisely L.7, and costs O(b²) in the two jets. Parity removes these jets and the common lower change from the current inner constant. L.11 then has the L3 tests and the parallel M0 solve.

### 55. L5–L6, (L.12)–(L.14) and right inverse

For the lower multiple-of-four grade the relative-third product has equal signs and cancels for U. The leading P change cancels too. At the new grade substituting the increments in Y and X leaves 4M0+4M2+2M3−4M5 unchanged. The individual exterior change is −sqrt(2)M2+kappa_m cV. By L.8 it supplies the scalar for the latest exterior row when b>0. The two remaining jets then solve it. This inverse loses b^(−2) until the special grade-ten construction.

All earlier responses are propagated by K3. For a fixed list of grades, nonvanishing scalar matrices and the endpoint formulas give finite polynomial losses on successively smaller angular strips. No inverse uniform in the number of grades is claimed.

### 56. M1, (M.1)–(M.4)

Using H7=119/2880 and H9=127/69120 in the independent trace recursion, the center-two degree-ten polynomial is (X+X²)/405 and the center-six degree-fourteen polynomial is 64/9009+244X/45045−4X²/1287. Five distinct X suffice since four insertions is the maximal possible degree. A pure sixth sine change has the negative center sign. There is no tenth free response in T14 at b=0.

Under M.2 the order-eight direction can leave its own and lower principal equations unchanged, with corrections controlled by beta6. From L.4 the leading transport coefficient is −2a and the next in brackets is 2/3. Substituting k=6 in L.10 gives a times D'' and the transverse 2a omega D'−(2/3)a omega'D, as in M.4.

### 57. M1, (M.5)–(M.6) and uniform pivot

The two constraints on a shrinking interior interval have rescaled weights t^(−11/3),t^(−2). Vanishing of the first makes the regular Y compactly supported there. Scaling its equation by xi with xi²Y retained eliminates the lower terms. The leading adjoint of the commutator yields −(4h+2)h(h+1). Integrating the Y equation against t^(−h−1) adds the factor −17/9 after the direct D'' term. The full factor is 358/27, independently recomputed in higher_audit.py.

The third weight t^(−h−4) is independent. Correcting two test coefficients and approximating in fixed high norms preserves the third nonzero value. Restoring the grade-ten difference does not alter grade six, and its latest exterior term costs O(b²). This gives the uniform substitute for the only b^(−2) pivot through twelve.

### 58. M2, (M.7)–(M.8)

The Taylor tail at grade m begins with sigma^(m−6) times logs and is negligible for these m. The common leading response at grade m−2 for m=8,12 is −4Y/pi per field. At m=10 the antisymmetric chamber leading product cancels. In the next row the two relative-second densities contribute the ratio (m−4)/(12(m−1)). the d_i part on the chamber gives −8d_iY/pi at m=8,12 and cancels at m=10. Division by the new leading value changes only o(1).

The static direct pair has slope 1/26−1/6=−5/39 in the first column and 2 in the other. Eliminating the bounded d_i contamination preserves simultaneous zeros. Choosing successive finite balls then successively smaller widths protects each earlier margin. Grade twelve only changes the common tenth value at leading order, invisible to static T14. The pole average is valid for the linear log-degree-zero extraction also. Compactness after freezing these scales and then the genuine b,eta comparison supply O(b) for all required residuals.

### 59. M3, (M.9) and quantitative version

The new moment realization retains the old moments and kills every required log pairing. High compensating jets cannot enter the lower constants. With the special M1 pivot the right inverse through twelve is uniform. The genuine physical Taylor and tail bounds give J.19. Thus M2 starts the finite induction before choosing b,eta.

For fixed later grade, K4 controls all necessary constants by powers of the starting index. Strict room for the low pivots gives a working ball of inverse-polynomial radius by derivative bounds. Choosing the radial exponent after these polynomial costs and then the induction power to fit the ball proves the stated small-change version under superpolynomial starting smallness.

### 60. N1–N2, (N.1)–(N.2)

For the multiple-of-four table the common moment at m−4 cancels and all lower indices miss the supported list. For the other table the m−2 relative-third terms cancel against U even before L.1, since the degree-five field is independent of d. The basis speed is zero. Hence the restricted linear change reaches at most grades m−2,m. Its face terms require only relative orders through five, and the possible cylinder contribution uses a change at m−2 or the single m−1 jet. The trace changes use just the last free response and K.3. Thus the coefficient dependence of this restricted map stops at field order seven. At the matched starting point L4 or L5 gives a full smooth V0 with the earlier rows protected.

### 61. N3, (N.3)–(N.4)

The smallest moment index m−5 gives amplitude epsilon^(m−6) and derivative epsilon^(m−7) up to logs. Multiplication by the disk radius leaves a small pulled-back form change on the fixed collar. The original near-edge energy is O(epsilon²). The bordered inverse first at fixed ends, then the uniformly invertible small root, preserves the O(epsilon²) bound. Angular difference quotients use only bounded coefficient derivatives in theta. Inner scaling therefore gives O(epsilon^(2−l)) up to log powers for each individual coefficient.

Two Cauchy powers cost epsilon^(2m−12−l), at least epsilon² through grade m. The strong first variation has the K.7 error. Only the latest nonzero exterior amplitude change can enter the affected trace and the high jets multiply unchanged low data, so no quadratic limiting product is lost. Low coefficients through eight have zero principal change.

A polynomial complex input bound plus interpolation on a real line of step epsilon^(1/12) gives first and second derivative errors at most C epsilon^(1/6) after choosing the Taylor length. Polarization handles mixed directions. The bandwidth strip costs polynomial powers of epsilon^(−1), sufficient at the later transition.

### 62. N4, (N.5)–(N.8)

The background truncation is of the perturbation in a rotational chart. Smoothness makes its errors smaller than any specified inverse power. The physical initial estimate follows from N.2 and N.3. At m>=14 no restricted response touches grades through ten. Starting at grade twelve the added directions have moment index at least seven and cannot change individual low responses through six. Thus the middle term in N.7 can be computed after the solve through ten. It is subtracted before finishing the background, and only the remaining top response is supplied by the independent pulse.

Substitution of the matched coefficients follows differentiation, leaving the difference bounded by background low discrepancies times the direction. N.3 makes these discrepancies O(E_*+epsilon^(1/3)). Weak errors are controlled before fixing the radial exponent. Derivative interpolation in the separate variables costs epsilon^(1/6) times a polynomial. The new true strip tails can absorb N^(A Q') for each fixed A. Retuning is on the sum of changes.

Choosing sigma(L'+4)<1/6 bounds the last term by N^(−4)E_*. Then A sigma>1 and A/3>P allow entry below threshold. The number of steps tends to infinity with the initial index, since any fixed number increases its logarithm by only a relative o(1). Each fixed extra inverse power is gained after finitely many steps uniformly for sufficiently large initial index.

### 63. N5–N6 and accompanying order-fourteen code

At the transition the ratio of bandwidths retains the required log² margin and epsilon^(−1) is at most N_*^(1/sigma). Polynomial high norms, small low norms, strict scalar neighborhoods and superpolynomial error are precisely the quantitative M3 hypotheses. The new m−5 moment has C^(m−7) cost O(epsilon) times logs. The final correction and low output changes can be made arbitrarily small for each finite list of tolerances.

A geometric budget for every already chosen pivot and summability in the growing graph norms imply convergence in each fixed smooth norm. The frame stays invertible, retuning is continuous and the single b,eta and physical incidence remain fixed. Each finite relation is permanent from its stage on and passes to the smooth limit. E with differentiated remainders converts all the matched polynomials into equal conormal jets. No unique continuation from a flat boundary remainder is invoked. The order-fourteen recurrence and its stated exact values agree with trace_audit.py and higher_audit.py.

### 64. S2, analytic reference and (S2)–(S4)

The prescribed axial Taylor coefficients through six make the defining function quotient smooth. The gradient in the radial direction stays nonzero near the seam and normal coordinates on the compact wall justify the nearby embedded component after Gaussian smoothing. Rotation averaging preserves a rotational reference. For analytic subpatches the contour shift has exponentially decaying side faces on smaller boxes.

For X>0 the regularized radius and positive variable U_* stay nonzero even at an axis point. In the seam sector the exponential in the inverse square root is flat and square-root branches are fixed by the leading term. The displacement gives u-component ell and a-component 1+ell by direct differentiation. Equation S4 parametrizes the exact two faces, with unchanged first jet and flat tangential correction. The E estimates use the fixed pullback without differentiating an inverse map of merely smooth graphs.

### 65. S3, (S5)–(S9)

On closed subsectors with angular opening below 2pi the real parts of the root and reciprocal root are positive fractions of their moduli. The cutoff is flat relative to one at zero and decays exponentially in the square root at infinity. The possible T_l growth is dominated by sqrt(|u|/eta_l) since B>=4. On compact positive charts U_* stays bounded away from zero.

Real derivatives follow by Cauchy estimates with u radius proportional to u and angular radius proportional to 1/(1+|l|), subtracting the monomial for u<eta_l. The resulting eta_l^(r−i) and the factor (1+|l|)^q sum under B(r−k)>L+1. Dividing the complex bound by |u|² leaves tau^(r−2) for r>2. Only these chart and kernel estimates are needed here.

### 66. S4, (S10)–(S13)

The two weighted moments form a positive Gram matrix. The flat argument change gives S11 after comparing logarithms on comparable positive radii. The transverse cutoff of the extension has rapid dyadic decay, with any fixed derivative losses absorbed by increasing N. Summing r² times the shell weight gives O(delta²) for N>2. Scaling the entire inner chart and applying Cauchy to the pullback, whose new jet is flat, gives the powers in S12 and S13.

On the physical walls each flat error has arbitrary extra powers after testing against the fixed singular expansions. The first two half-line moments give P.3. At m=6 the scaled harmonic lift has finite strip energy, and s^(−8)|chi(s)| is integrable at both ends. This gives dominated convergence of the quadratic contribution and preserves its real phase. The fixed baseline derivatives obey the same shell estimates. Unrelated exterior calibrations are outside the request.

### 67. V1, physical chart, end patterns and rotations

The rotational approximation preserves the six jets. Multiplication of the smooth end coefficients by the flat factor after approximating their quotient gives analytic controls on the positive arm with the required finite angular representations. The support of the originals avoids X_*, allowing an extra double zero at that level. The four-parameter derivative persists by finite-norm continuity at the fixed b,eta.

In each quadrant the two given parametrizations are achieved on the two axes, with flat changes of tangential parameter. The low-norm form variation is analytic in these fixed displacement charts. Rotating graph, patterns, incidence and moments together gives exact real covariance. A small imaginary shift relative to 1/M stays close to a real rotation in Lipschitz norm, so the full inverses continue with the required polynomial high bounds.

### 68. V2, (V.1)–(V.2)

Independence gives the full positive-definite half-line Gram matrix. The flat cutoff and rapid decay preserve the finite-part scaling. The two signed arms can be prescribed separately with common Taylor jets. At fixed physical abscissa the velocity is dot a−h_s dot u. The angular power comparison costs at most |l| times a flat error on the real collar, giving V.2 with polynomial derivative losses.

Splitting the Laurent and log integrals at delta permits arbitrarily high powers from the flat error. The surface speeds weighted by two normal derivatives cost O(delta²) times logs for the restoring matrix. The end patterns themselves are flat and their singular pairings bounded. The central differentiated trace has L² norm O(sqrt(delta)) times logs. The additional finite angular losses in K.5 precede the choice of the radial exponent.

### 69. V3, real iteration and complex convergence

For high pulses the smallest exponent a is m−6. After multiplication by the N.4 radius, derivatives on outer dyadic shells retain arbitrary powers of 2^(−j), against original energy O((2^j epsilon)²). Summation and the exact inner scaled chart give N3 with the same exponents. The remaining end changes are small and flat at the seam.

For ordinary updates M sqrt(delta) tends to zero since D0>6. At the intermediate stop it is bounded by epsilon^(1/2−sigma) times a fixed log power. Thus sector growth of the modes is absorbed by radial damping and so is compact-chart growth. Division by |u|² leaves delta^(a−2) times logs. The worst loss delta^(−3) is a fixed polynomial and the total high-pulse cost is epsilon^(m−8) times logs.

Absolute summability permits angular truncation of the preceding background and summable changes across grades. Convergent end coefficients multiply fixed analytic patterns. The flat abscissa shift has a small derivative on a smaller sector, and a disk of radius proportional to |s| fits after decreasing both sector and angular margins. Holomorphic inversion then preserves the quadratic physical bound.

### 70. V4, seed, witness and common limit

The scalar representation equation has derivative 1+ell−ell h_tar' bounded away from zero on the small central patch. Division by X^7 of the signed scalar is smooth. Gaussian approximation and angular projection with two spare angular derivatives give the required arbitrarily high fixed inverse-power accuracy. The fixed regularization scale and proximity of the real charts preserve uniform real estimates. The actual seed is retuned.

On the selected tube latitude the first angular derivative of the added scalar is −t E_X R_c. The radial component at fixed axial coordinate remains nonzero by the small original slope, and the double zero of the end patterns leaves o(t) error at the shifted point. The residual O(t) fits M3 with P chosen sufficiently large. The direct analytic updates on the tube are exponentially small, and later grades may be kept within a summable fraction of this witness.

Connected analytic continuation propagates tangency of any rotation field. At the seam the first two tangency conditions yield alpha=0, beta=w and w=0. The only remaining axial rotation is ruled out by the witness. All approximations and limits retain the same real physical pair, and only the seam-sector extension is used.

## References and internal dependencies

The native theorem search returned HTTP 500 on the three external checks. The published statements below were then consulted directly through the required web fallback.

### E, pressure and zero test. O2, homogeneous exterior problem

[D. Colton, Theorem 3.1](https://library2.msri.org/books/Book47/files/colton.pdf#page=14)

Use the radiating difference on the exterior of an enclosing ball. The identical incident waves cancel. A vanishing pattern is independent of the constant 4pi scaling. Rellich first gives vanishing outside that ball, and analytic continuation uses connectedness of E. No smoothness at the corner is inferred from Rellich.

### T1, local comparison solution

[C. Schnell, Theorem 15.3](https://math.stonybrook.edu/~cschnell/pdf/notes/d-modules.pdf#page=74)

The operator here is linear of order two with analytic coefficients because b>0 and b+t stays positive. Its coefficient of the second x derivative is one. The prescribed polynomial and zero first derivative on x=0 are analytic. This justifies only the local comparison field. The outgoing field coefficients are determined separately.

### E, O2–O4 and F3, exterior solution and return maps

[A. Albicker and R. Griesmaier, Lemma 2.1 and equation (2.4)](https://www.math.kit.edu/ianmip/~griesmaier/media/monotonicityhelmholtzobstacle.pdf#page=3)

Use dimension three, D1 the full bounded Lipschitz obstacle or the separated union of finitely many such components, D2 empty, connected complement, k>0 and Dirichlet data in H^(1/2). Their outgoing sign and 1/(4pi) coefficient agree. The zero-frequency and uniform small-neck arguments are proved separately in the submission.

### T1–T3, T9

MT, rooms-04, PC11, PC2, PC12 and edge-ten.py

Historical labels and reproducibility pointers. The actual Cauchy data are specified, and the ratios, trace multiplier and jet conversion follow from the displayed recurrence. No assertion of matching an unavailable manuscript is needed for the proof. The algebra was independently recomputed.

### C2, K1, J6, M1

C.1, C3, outer-rim-lattice.py and outer-rim-fourteen.py

The Wronskian assumptions are restated and follow here from normalized closeness. K1 specifies the provisional polynomial convention directly. The exact two finite-sum algorithms are included with the proof and their claimed values were checked independently.

### S2–S4 and V

Reference chart, cutoff and pulse estimates of edge-sector.md

The relevant chapters are supplied in the proof. The positive chart uses a regularized radius and the motion is compared at fixed physical coordinate. The signed jet extension is given in K2 and V2. Independent C4 calibration, NC1 and exclusion claims are outside the target.

## Reproducibility

The native Rethlas verifier used the configured gpt-6.3-astra model with max reasoning effort. The checkout at 887cc46427636bbdd235160a112f9a30ae81d040 had pre-existing tracked changes. The observed upstream HEAD was e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7. The repository was left at its original revision. The scripts use Python 3.12 with standard rational arithmetic and SymPy for the radial power series. The original statement has SHA-256 digest `60c1666d01b7de31a2c1c081bd1db2556558027c0922cf9fdbf1c0de8b5c4f94`.
