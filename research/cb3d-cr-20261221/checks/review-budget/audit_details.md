# Proof audit of joint halvings and distortion

Run `20261221T124336Z_96bb2f0d68f7` · Native Rethlas · `gpt-6.3-astra` · `max`

The audit covers the submitted U sequence, DP and UC, BF, the U part of DT, and DF. It follows the original order of the argument. Only the auxiliary results actually needed for that sequence enter the verdict. No Lean formalization was performed.

The controlling result is [verification.json](verification.json). The [original submission](prompt.md) has SHA-256 `553B166A61F208183B3FB72C2099A7A30455A299C6D6CF370A3BC92514C539FA`. The local Rethlas checkout was `887cc46427636bbdd235160a112f9a30ae81d040`. The upstream HEAD observed during verification was `e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7`. The pre-existing worktree changes were preserved.

## How the sequence is chosen

| Stage | Data fixed by that stage | Freedom used later |
| --- | --- | --- |
| U2 | Smooth envelope, true exterior and local comparison pair with matching jets | Use the local pair only near the seam |
| U3–U6 | Separate even doublet, collar, positive weights, actual openings and scale α | Retune the two-dimensional block with three buried controls |
| U7–U9 | One finite chamber with its true doublet and exact equations through the chosen grade | Prescribe finite K and accuracy before the analytic approximation |
| U10–U12 | Analytic open face, all matched jets, full pressure convergence and physical estimates | Choose the UC and BF tolerances simultaneously at U10 |
| DT and DF | Same outer wall, true pressure, incident plane and fixed impedance along the trajectory | Vary only the three buried controls at scale α² |

## Exact arithmetic

The [output log](audit_arithmetic.txt) records reruns of the independent [trace recurrence](audit_trace.py), [angular harmonic calculation](audit_harmonic.py) and [transport identities](audit_transport.py). The first verifies the degree-ten trace and the degree-fourteen variation. The second gives the projected period factor −192/5 in J6. The third checks the arbitrary-grade factor 16/3 and the constants 7/36, −1235/3 and 358/27. These checks cover finite identities. The convergence and PDE arguments are assessed separately below.

## Sequential checks

### 1. Statement and proof scope

- A and MA are bounded smooth one-sided material balls to be constructed with connected exteriors and exactly one negative room, two open disk faces and an orthogonal circular rim. J flips y and M flips x. The fixed real coefficient at wave number one and the sole incident exp(iz) determine every radiating total. Direction for both Cauchy traces is outward from Q.
- The two independent real loads are Re q and Im q. C=R+iH is complex linear, R,H real selfadjoint, H≥c₀I. U.14 only needs the common lower bound. Uniform upper bounds are also assumed for UC, BF, DT and DF. Fix C along each DT motion.
- Check all seam grades and full face convergence on the actual even doublet, the three physical limits, the extra UC/DP accuracy, arbitrary finite BF budgets selected before U10, and the three-parameter DT estimates with DF composition. Earlier triple, positive kernel model and auxiliary static problems have distinct roles. No old Z housing result, extra descent, exact completion, or general uniqueness claim is in scope.

### 2. Theorem E, E1–E8

- The incident is M-even and uniqueness transfers the symmetry. The substitution sqrt(ρ/b) cancels the first radial derivative, leaving +1/(4ρ²). Even Dirichlet frequencies in |φ|<π/4 are 2 mod 4. The resonant harmonic's λ derivative has face trace −(π/4)sin(mπ/4) and center log coefficient 1. E5 cancels exactly T_m with the displayed sign.
- The outward normal on the negative face points in increasing φ, so the leading derivative is 2c₂s and the order-nine log coefficient is +40T₁₀/π. Rellich and transmission would impose a smooth trace up to the rim from a true smooth material wall.

### 3. Theorem E, E9–E12

- The crossed-coordinate map has Jacobian I+O(R). The scaled nondivergence errors gain at least R. Tangential quotient commutators only use previously bounded derivatives with the indicated extra graph derivative. Poincaré on angular sections provides the missing unweighted strip L² norm.
- After separating θ terms the strip equation has uniformly elliptic transverse block. Tangential w quotients and recovery of the normal derivative yield H². Inverting each even frequency gives the negative convolution kernel, excludes growing terms by energy and leaves summable tails when δ avoids the frequencies.

### 4. Theorem E, E13–E14 and analytic extraction

- Boundary lift and logarithmic kernel inversion have exactly one free constant at resonance. At step m the scaled forcing remainder is O(R^(m+1/2)) including the O(R) times the old remainder, and the exact trace lift has two scaled derivatives. The old exponent excludes lower homogeneous terms.
- The first field degree is two, so order N of the wall only contributes to the trace remainder. The angular indices allow two derivatives lost per step. Projection on shifted strips followed by uniform holomorphic convergence and finite Fourier projections gives the stated norm dependence, also for the unreflected quadrant after using both traces.

### 5. Prescribed five-jet and T1–T5

- The even x recurrence propagates center data, with the trace multiplier one for h_(n−1) in the comparison field. In T3 the two trace-relevant frequencies have divisors 4(m+3),12(m+1). The Y terms cancel, leaving zero at m=2 and −4/(105b²) at m=6.
- Independent exact evaluation in audit_trace.py gives zero comparison traces at orders 2–6 and verifies the whole T4 polynomial for independent Fourier orders of c and the variable high jets. In particular H8 drops out. The order-ten condition determines the preceding actual amplitude.

### 6. T6–T9 and radial trial

- Derivative of D₄ at the straight arm is −u³L₀c/6. D₅ and the induced n−3 harmonic together give (2n−16)h₄cs₀. Degree n−1 cannot contribute to n because h₂=0. Taking the real transverse component yields the stated Wronskian identity. T8 retains both actual coefficient derivatives.
- The radial series check in audit_trace.py gives P5 through order five. The odd part of the exponent orders the radii, the nonconstant sixth jet rules out an axial rotational patch, and tangency at the seam and its x derivative exclude other axes.

### 7. O1–O2

- The scaled static inverse is coercive by the negative sphere multipliers. The coefficient estimate on P_l and its limit justify the low-frequency and fixed-frequency compact perturbation arguments respectively. The pulled-back incident forcing is on the same outer sphere.
- Maximum principle on the full and half exteriors gives positive meridian factors. The quadratic barrier has leading Laplacian 2(a+u), and a small sector permits comparison even with bounded positive potential. First variation at frequency zero has the asserted constant and dipole dependence.

### 8. O3–O4

- Fixed translated obstacles have off-diagonal trace and return estimates by the outgoing kernel. Nonzero Im(C̄D) follows by the analytic family and its limit. The central response at distance one is O(b), with variation across the scaled sphere O(b²). Dividing the odd derivative by sinθ uses J parity and the C² bound. The determinant over Frobenius norm gives O.6.
- Flares connect along a tree without changing the crossing. Logarithmic cutoffs in the transverse distance have vanishing energy. Extension compactness and Gårding give the connected-to-disconnected exterior limit. The same min-max comparison on the room gives the ground-state cluster, with the standard dihedral plane irreducible and the positive ground state simple.

### 9. O5–O6 and O8

- At the common eigenvalue, shape differentiation cancels the frame terms, giving minus the integrated products of normal derivatives. On a patch a polynomial constraint on two derivatives would give a constant ratio locally, excluded by Cauchy uniqueness. The parity restrictions in the two-control argument are essential.
- The order-nine localized motion is small through six derivatives. Actual feedback is controlled by E and O2. In O8 the half-room first odd mode has one sign, the rotated derivative gives the required nonzero tests, and compatibility plus Green's identity gives O.12. This rank repair is auxiliary to the independent three-control formula reused later.

### 10. P1–P2

- The scaled shell velocity has first derivative O(δ^(m−4)). On the complex disk the form perturbation is small and acts on a field with local energy norm O(δ²). Angular differentiation preserves these powers. Cauchy and the inner rescaling give δ^(2−l+j(m−4)) times at most fixed log powers. At l=m the j=2 term can survive only at m=6.

### 11. P3–P4

- The singular test through degree two with trace subtraction has square-integrable residual. Green's inner cylinder factor is −mπ/2. The lower free coefficients vanish in the pulse limit. At the wall the straight harmonic is odd, so no relative order-two evaluation error enters the leading derivative. The two moments cancel the singular δ^−2 term and retain exactly P.3.
- The m=6 scaled first variation has the two Dirichlet traces of the same real profile. Finite transverse energy and angular Poincaré give uniqueness in the log strip. The second-order boundary condition yields the real multiple of cD², annihilated by the transverse projection. Bounds with two baseline derivatives suffice for one derivative in the limit.

### 12. D4, R2 and R4

- The first positive degree-one radial zero lies between π and 3π/2, below the second radial root. Higher sectors increase the Rayleigh quotient. The unit-level boundary derivatives are a common nonzero multiple of n_i. Min-max, strong energy convergence of the extended finite cluster and the uniformly bounded contour inverse justify the limiting shape matrix and contraction in the stated domain regime.

### 13. F1–F2

- The scaled cubic, quartic and quintic coefficients are 1/4, −√2/192, b²/120. The chamber graph reflects p only, so the minus sign in returning physical modes is required. Without interchange symmetry the strip eigenvalues are all positive even integers and the two boundary lifts can be interpolated.
- In the prototype, the limiting negative ball supplies the triplet. The two rotational speeds split axial and transverse eigenvalues, while first and second cosines supply the other two J-allowed entries. The common gap plus R4 suffices at the connected rotational base. This triple is not a hypothesis for U.

### 14. F3–F4

- The mean and first harmonic determinant is of order b. Acting by T_b keeps the main real static response bounded, and its inverse stays bounded. A real static inverse commutes with the change of quadratures, so conjugating the O(b) error costs at most O(1). At fixed b the difference of local solutions with identical source is homogeneous on the common collar. Compactness and cutoff testing give local norm convergence.
- The Bessel series give j₁<4<2j₀. Weighted energy uses α′<j₀ and small volume, yielding the upper exponent. Dividing the first harmonic by ρ yields the lifted positive factor, with κ_i from the transverse ground mode. The polynomial Harnack losses are absorbed by β>j₁/ϑ. The sector barrier and subharmonic zero-extension argument compare local norm and leading coefficient. These neck estimates concern the prototype.

### 15. F5–F6

- In the bordered form the independent moments determine the resonant part and the complementary gap bounds the rest. Differentiating the moment constraints eliminates the frame terms. Two small central factors in the matrix correction give exp(−2αL/η), dominating normalization at rate β<2α.
- For complex angular shifts the finite-band input norm grows by at most exp(M|Im ζ|). Rotational covariance includes the test moments and plane data. The analytic continuation is applied to the real pair with its coupled far boundary condition. Only ζ=0 is the physical experiment.

### 16. G1–G3

- At fixed domain coordinates the Dirichlet traces of the derivatives have the stated opposite signs. On a shell the speed δ^−1 multiplies an O(δ) normal derivative. Transposed local inverse and the quadrant H² estimate give L² bulk cost O(√δ), independently of angular derivatives of the imposed amplitude. The spectral compensation pairs two normal derivatives and costs δ² times the small modal factors.
- In G.7 the fourth harmonic has opposite signed derivatives on the two rays, removing it from the common displacement response. The inner flux factor is −π and the two faces contribute 8/π per quadrant. The basis adds −iμc_Q to the difference.

### 17. W1–W4

- Projection of W.2 gives ωY′+ω′Y/3. The integrable weight and positive denominator fix the one scalar. The endpoint integral is regular, even and holomorphic on the reduced strip. Fourier truncations preserve the real symmetry.
- The new high tail is estimated on the solved PDE at bandwidth M, while the finitely many low errors incur a polynomial sum times δ^(1/2). The ratio N′/N is polylogarithmic, so the indicated induction and improvement of any fixed power hold. The remaining free fourth harmonic is correctly distinguished from its canceled derivative.

### 18. B1–B3

- For the quarter disk the order-four mode vanishes by symmetry. Arc differentiation with fixed pole gives B.2. The two Fourier kernels have inverse-square and log singularities, so multiplication by sin(4φ) on a punctured interval preserves independence.
- The cutoff Poisson singularity lies in L^p for p<2. The correction lies in H¹₀, with the kernel normalized by the negative normal derivative of the volume inverse. Coercivity, domain compactness and fixed controls give convergence under rounding. The divided difference of the two sector potentials tends to one on the same changed shape.

### 19. B4

- The bend opens out of the model cell and ordered graphs in S give two disjoint radii away from the rim. Positive meridian factors turn the normalized corner ratios into averages with weights equal to the trace times the positive leading kernel coefficient. Uniform pole continuity at fixed cell scale permits the finite-dimensional self-map after fixing ε before the small passage.

### 20. H1–H2

- Adding and subtracting the two face displacements gives G.8 terms with opposite signs for d. The change A=A₁+Y/2, B₁=B₂+D/2 leaves exactly the R and d products shown in H.3. Dual scaled moment functions cost at worst δ^−1.

### 21. H3–H4

- The degree-six d particular has radial divisor 20. The cosine cancels the opposite wall traces and the free sixth sine is symmetric. The singular fourth test has degree −2 coefficient L₀/12 and the degree-zero leading operator L₀²/192. The interchange parities remove the lower cylinder constants, giving −2π for d.
- The first two test derivatives are 4s^−5 and L₀s^−3/3. The d contributions on both faces give 4/3 and −4/5 after multiplication. In H.8 the three fourth-order coefficients are 1/24, −1/18, 1/48. At the endpoints the only transverse D″ coefficient is 6/24−1/18=7/36. This verifies H.9 and the signed response H.10.

### 22. H5 and C2

- The two jets of D solve the independent endpoint tests. Dividing the even vanishing numerator by the odd simple-zero Wronskian yields an odd periodic function with a periodic primitive. The terms omitted in the linear solve multiply small discrepancies by corrections. The strip and Taylor estimates give the same improving recurrence as W.
- For the weighted transport with γ not an even integer the homogeneous even branch cannot be C^q for q>γ. Taylor subtraction makes the endpoint integrand and its differentiated remainders integrable, with the matching constant exactly the finite part. The right endpoint reverses the sign.

### 23. J1–J3

- With h₆=0 and b=0, T4 gives C₄=1/(32·405) and the constant jets make C₂=C₄ and C₀=0. The multiplier of the sixth sine is +4b²/105. The first derivative of the sphere radiation multiplier vanishes in nonconstant harmonics, so the genuine incident expansion after normalization gives the two required ratios.
- For the symmetric sixth pulse the degree-four leading densities cancel and the sixth terms are 12 and −2L_i/5 per ray. The second variation has the same sign and harmonic profile on both sides, so it cancels in the difference. Scaling to the unopened cell and the estimates for the two direct jets permit the closed-ball selection with strict margins.

### 24. J4–J5

- The logarithmic dual cancels the absolute log moment after scaling. The s^−1 coefficients for the fourth products have equal signs on the two rays, so the antisymmetric control leaves them unchanged. The sixth singular test has a compatible −2 resonance by pairing with arbitrary leading data, and its negative Laurent representation has no zero inverse divisor through relative order five.
- The degree-six inner flux is −3π. The missing lower terms are restored before extracting the free coefficient and the basis speed is then added. Projection of J.13 yields transport exponent 1/3.

### 25. J6 and exact finite sums

- Independent angular harmonic inversion by n²−l² and substitution at Q/P=P²/2−P³/48 in audit_harmonic.py reproduce the differences 14/15 and −472/15. The scale factor is 2^(−5/2). With the two period ratios, the weighted projected value is −192/5 times ℓ(1), which is nonzero by the ordinary sin² integral.

### 26. J7–J8

- The H.8 projection gives (ω/6)D‴+(7ω′/36)D″ plus lower derivatives, yielding J.16. The commutator moves to −20x^−3 on F′. Its contributions −150+175/3 and the remaining −300−20 sum to −1235/3. The compact test can be approximated preserving the required endpoint vanishing.
- The scalar adjustment for T is substituted into all earlier solves. The direct jets are O(δ) through the six radial derivatives needed for their indirect response. Finite angular losses can be fixed before D₀. The low-frequency error, nonlinear Taylor bound and new true high tail give J.19 on the same graph.

### 27. K1–K2

- The Gram dual agrees with the free sine coefficient for a polynomial and commutes with ray exchange. Negating the p reflection preserves all even free sines. The formal trace rows equal actual obstructions upon cancellation of the earlier rows. The two sine-to-center signs cancel in β_l and the physical-to-scaled factor is b⁴.
- The dual moments exist by independence of exponentials times polynomials in log s. Scaling jets produces finite parts of order δ^(j+1−l) times log polynomials, so the correcting profile sizes and unchanged jets follow.

### 28. K3–K4

- Through s⁰ one needs the regular field to m+2 and the singular test to zero. The actual inner cylinder cuts the face at s_i=ε+O(ε⁵), so a moving jet may have a finite extra term. It is included. The Eulerian subtraction leaves the differentiated expansion in fixed coordinates, giving exactly −mπ/2 on the free derivative. The bulk L² pairing and remaining s^(1/2) products give K.5.
- With minimum moment m−5 the real first derivative costs δ^(m−7) times log factors, enough for the differentiated strong estimate. Rescaling to an inverse-polynomial radius bounds the needed higher derivatives. Tangential energy precedes rescaling, avoiding dependence on an inverse small angular ellipticity constant. Bounded low forms also allow the complex neighborhood used for Taylor estimates.

### 29. L1–L2

- After the indicated coefficient substitution, the signed I product gains (−1)^j and the exposed product gains τ_m. There is no relative-one factor to couple with relative four. The m−2 harmonic has opposite interchange parity and gives zero cylinder coupling. The equal m−1 jet when m is divisible by four gives only a symmetric correction.
- Differentiating the B and E angular terms at zero and combining both derivative products gives a_m=−m/((m−3)(m−1)), b_m=2m/(3(m−1)). audit_transport.py checks these rational identities symbolically and the value 16/3. audit_harmonic.py also computes the independent ray coefficients for even m=8 through 24.

### 30. L3–L5

- For non-even γ the finite part is the one compatibility equation. For positive even γ, integrating x^−1 gives two separate endpoint tests and the even homogeneous term permits matching at the midpoint. In the first case integration by parts gives the leading density x^(−3−γ), distinct from x^(−1−λ) in the extra test. In the second the two endpoint jets are independent of a compact interior test.
- Substitution in L.9 cancels 2M₃+4M₂/√2 and the remaining 4M₀−2M₀ combination including κ_k. The individual exterior response L.10 then has exactly the L.7 compatibility for the direct jets. At the new grade the opposite fourth product cancels. For L.12 the relative-third U effect cancels at the preceding grade. The shifts Y→Y+V/√2 and X→X−κ_m V/(4m) preserve the difference and give L.14.

### 31. L6 and M1

- The right inverse is triangular in grades, including the complete earlier responses. Its finite losses precede radial scale choices. The grade-ten pivot needs separate control as b tends to zero.
- The exact recurrence in audit_trace.py gives 128T₁₄=64/9009+(244/45045)X−(4/1287)X² for a center-six variation, X=∂θ². The leading commutator adjoint on t^−h is −(4h+2)h(h+1)t^(−h−2). The weighted Y₀ moment and addition of ad″ give −17a/9. The period coefficient after the other term is 358/27. Its power t^(−20/3) is independent of the two constraint powers. Stability at small b follows because the other last-amplitude term carries b².

### 32. M2–M3

- At m=8,12 the two preceding sixth or tenth responses equal −4Y/π, preserving their difference. The additional signed d_i contribution is −4m d_iY before division by mπ/2. At m=10 it cancels. The quadratic error starts at σ^(m−6). The two direct jet entries for T₁₄ have coefficients −5L_i/39 and 2, independent of the sector-ten amplitude at b=0.
- Larger closed parameter balls are fixed before taking smaller annuli. The fourth residual removes the d_iY term. Pole continuity permits replacing the centered comparisons. The small-frequency and thin-tube selections then give O(b) for actual data. With the uniform pivot, the iteration through 12 does not divide by b². At fixed grade and b, polynomial high-norm bounds are absorbed by the stronger starting threshold.

### 33. N1–N2, all-order extension

- For m≥14 the new controls have minimal moment m−5 and no low jet. The degree-five regular term is independent of d, so the relative-third U cancellation holds before imposing the low match. The only possible lower nonzero responses occur at m−2 in the divisible-by-four case. Only relative orders up to five, hence data through regular degree seven, enter the restricted linear response. The fixed positive b permits using the remaining scalar of L.14.

### 34. N3

- On the disk of radius c ε^(7−m) times inverse log factors, form variation is small. Local forcing on each background solution is O(ε²) and the same estimate reaches the retuning parameters and angular energies. Coefficient rescaling then gives a quadratic tail ε^(2m−12−l), bounded by the m−12 power up to logs. No two changed labels multiply in an affected obstruction.
- Real uniform convergence at rate 1/3 and a polynomial complex bound yield rate at least 1/6 through second derivatives by the specified Taylor interpolation on lines and polarization. The finite-band strip has polynomial prefactor.

### 35. N4–N6

- In N.7 the differentiation is performed prior to replacing low coefficient values. The low response through six is settled by the controls through ten. Later background moments have index at least seven. At the last grade the pulse increment itself includes the possible compensating jets. This accounts for the middle derivative of the affine approximation.
- The radial exponent is chosen after angular losses, then σ(L′+4)<1/6 and finally Aσ>1 and A/3>P. There are increasingly many iterations before stopping, so the one-power improvement gives all fixed powers at transition. The resulting full graph has polynomially bounded finite norms and the required bandwidth ratio. The final correction can be made arbitrarily small in the chosen norms. Summable C^(m−7) costs and eventual exactness at each fixed grade give all-order jets on one pair. This does not imply equality on an open patch.

### 36. S2 and identification of S1

- The defining function numerator vanishes through x⁶ on the graph. Gaussian approximation after division by x⁷ preserves all lower jets and transversality. Restricting to the embedded copy in its original tube avoids other components. Contour shifts on a smaller analytic cap have exponentially small real tails.
- The referenced S1 domain is 0<|u|<r₀, |arg u|<π/2+ε and |Im θ|<c√|u|, with |H|≤C|u|². Confirmed the previously stated definition in same-project input results/20261221T121330Z_60c1666d01b7/prompt.md and the S1 statement in results/20261221T124222Z_81b553ed7ea7/prompt.md. Used the definition only. The reference coordinate shift is flat with derivatives there on smaller sectors. The pullback keeps the trace calculation in the original chart.

### 37. S3–S4

- On the sector the principal square roots have positive real parts relative to their moduli. Growth from exp(ilθ) and the regularizing factor is absorbed by exp(−c√(|u|/η_l)). Subtraction of the exact monomial below η_l gives the mixed derivative and jet estimates. Summing Fourier coefficients gives the stated finite loss.
- The decaying profiles have independent weighted moments. The flat reparametrization error can be made smaller than any needed power upon integration. Dyadic energy summation preserves δ². For the noncompact perturbation apply scaled extraction to the whole analytic family inside cδ, then Cauchy in the amplitude. The m=6 profile integral is dominated by s^−8|χ|.

### 38. V1–V2

- The rotational analytic reference and the fixed Fourier character displacements are analytic at the axis. Flat end patterns with a double zero at the witness latitude preserve the jet calculation. The real shift is a covariance calculation with prescribed rotations, so it does not require retuning on a complex parity class.
- The moment Gram matrix on the half-line is positive definite. At fixed physical coordinate the speed is δa−h_sδu. The error in this speed has arbitrarily many powers of s near the edge and rapidly decays in s/δ. Integrating against the finite list of singular terms and controlling the tails of end controls preserves the weak bound with finite angular loss.

### 39. V3–V4

- The transverse cutoff and dyadic decay give the same O(ε²) local forcing on the large amplitude disk. For M√δ small the analytic component cost is bounded by δ^(a−2) times log powers, including δ^−3 at worst. At the transition the entire high pulse costs ε^(m−8) times log powers. Fourier truncations converge in the absolute component sum used for the complex limit. Inversion of the exponentially flat parameter correction on a slightly smaller sector and angular strip preserves S1.
- Solving for the scalar over the smooth rotational reference with L fixed avoids a persistent reparametrization error. The cutoff join on the negative side preserves the common signed jets. The small angular witness has nonzero derivative on the tube. The end-pattern double zero and exponential damping of the later profiles protect it. Analytic continuation of a tangent rotation and the two seam tangency identities then exclude any rotational open patch.

### 40. Collar supplement N1 and G2

- The outgoing sphere multipliers have positive imaginary and nonpositive real parts. The displayed square-modulus series and Wronskian give the uniform order-one bound. A coercive shift, compact mass and uniqueness give the truncated inverse. Reflection in normal coordinates yields Lipschitz coefficients, with the other orthogonal face C¹,¹ after reflection. Difference quotients give the H² estimate used for the dual normal trace bound.
- For real inputs the imaginary Green identity gives −Im ∫g γv = ⟨γv,Hγv⟩. Smooth patch Cauchy uniqueness and the two matching traces justify the gluing test in both directions. The far-field normalization throughout is outgoing exp(ir)F/(4πr).

### 41. Z1–Z2

- The cluster projections have uniformly bounded derivatives on an isolating contour. Flattening small disks changes first derivatives by O(δ), with uniform C¹,¹ charts. Local W²,⁴ bounds and compact embedding in dimension three give conormal convergence. The specific reservoir and positive cone are constructed in U3.
- Flow from the exposed face follows the buried arm at the seam. The fixed thin layer has a Poincaré estimate from the zero exposed trace even with nonzero inner data. Its inner disk permits detours. Transposition using the right-angle H² bound gives L² convergence and smooth convergence at separated source patches. Green's identity and Cauchy uniqueness yield Z3.

### 42. Z3

- A real right inverse and a positive null vector give positive weights. Continuity of the separated observation kernel allows finite quadrature with distinct sites. The fixed product charts and prescribed local end isometries allow simultaneous shrinking with round mouths.
- The flat Poisson singularity O(r^−2) is locally L^(6/5) and cannot be canceled by the energy correction. The gap gives positivity. Testing at a passive mouth gives cη^−1‖d_l‖²₂≤C m_i‖d_l‖₁, hence ‖d_l‖₁≤Cη³ m_i. This yields normalized kernel convergence at fixed layout independently of a transmission lower bound.

### 43. Z4

- Shrinking a window leaves zero trace on each side of the cut. The rim curves have zero H¹ capacity by logarithmic cutoffs. Compact interior recovery and the contour argument preserve the full isolated cluster. Projecting on the isolated reservoir cluster before solving the complementary Dirichlet problem gives Z6 even if the isolated eigenvalues equal one.
- The half-space multiplier differs from |D| by a bounded operator. Cutoff errors are off the input support, and complement and full volume inverses have locally bounded conormals. Compression of 2|D| scales like inverse radius. With a_i=εr_i the trace has L² size O(ε²) and integral −c_*a_i³β_k(Y_i)+o(ε³), fixing the sign and normalization.

### 44. Z5–Z6, transferred parts

- Thickening the screens uses inner recovery. Adding a web of vanishing volume to a Lipschitz room gives the same support limit. Full disk sections change multiple handles to a single connection along disks. Transverse-field smoothing preserves topology. Strong frame convergence on unchanged collars permits errors below any fixed fraction of the already selected window scale.
- For a smooth embedded boundary sphere the bounded side is a ball by smooth Schoenflies. The mirror fills the removed negative room. The cross-section cost is a separate observation. The relevant transfer estimates use the complementary projection, trace orthogonality and the exact outgoing map. No housing obstruction or further-descent result for the separate Z sequence is used.

### 45. U1–U2, new reference envelope

- Replacing the remote balls by radius 12 at ±R does not use an interior Dirichlet inverse on them. The exterior single-ball solution, translations and O(1/R) return give (C,D_z)→(1,i). The scaled small central receiver, tube-removal convergence at fixed b and T_b normalization therefore apply to the original plane.
- The second pair here solves a coercive local boundary problem on the unopened cell. Its arc bumps give positive normalized averages independently for orders zero and one. Once the previous scales are fixed, the pole, b and tube limits preserve the product self-map margins. The M3 and N estimates use its local zero-boundary inverse for variations, with no global spectral assertion. Inverting the weighting and comparison matrix yields w with the correct conormal jets.

### 46. U3

- The four independent products on a patch span the even block and odd scalar. Reflection-averaging admissible speeds retains these pairings. The inverse function theorem splits the odd level upward by fixed κ while retaining the even doublet and one lower level. Flattening and retuning preserve the positive cone at the three angular sites by conormal convergence. The radius-twelve end has room for the disjoint test balls, each with first level π²/(π+1/4)²<1. This larger housing does not yield the old obstruction.

### 47. U4, U.3–U.4

- The complement of the deleted small corner tube is connected by detours at a radius inside the product chart. An annihilating dual pair gives Lv=b₀1_Va in the interior. Mollified derivative measures on the separated smooth patch yield a uniformly locally L² bounded sequence near the receiving disk and smooth convergence on smaller patches. The normal derivative is the negative input functional, forcing zero on the connected remainder.
- One may take Ψ equal to w on a slightly enlarged V_a since h agrees on that overlap. Successive normal derivatives cancel the boundary jets of LΨ away from the edge. The resulting source is approximable by compact interior tests outside V_a in the finite norm in U.4. Hence the annihilator kills the target. Reflection averaging respects the paired disks. All derivatives of the cutoff mismatch tend to zero by flatness.

### 48. U5

- The operator now takes values in L²(V_a)×C^s(K_a). The separated flat Poisson subtraction gives energy convergence at the distant observations and local smooth estimates on K_a. Finite positive quadrature is valid in this norm even for large fixed weights.
- The control-free reservoir rectangle can contain the three upper sites and their mirrors. Centering the two normal collars on an unobstructed radial interval in y=0 permits the symmetric product. Paired sites on the perpendicular diameter can be moved within their open half-disks. The diameter web and the final smoothing are invariant under J.

### 49. U6

- At each fixed layout, positivity and passive-mouth concentration prove U.6 in both observation norms before choosing the window sizes. Equal mirrored masses allow the same radii. The limiting isolated cluster is the even reservoir doublet, with its odd gap and the other component above two. The three controls have a uniformly invertible limiting derivative.
- The window mass ε^−3∫γ→−c_* r_i³ β_k(Y_i) gives exactly the chosen b_i after division by m_i. With α=ε³ fixed, the screen, web and smoothing errors may be taken o(α) at the prescribed accuracy. The collar and disjoint controls are preserved. Strong energy and local homogeneous estimates on the unchanged patches give U.7. The disk connection and two disk faces give the asserted ball topology.

### 50. U7, normalized perturbation bounds

- Compact moment tests on Ω stay invertible by frame convergence. The complementary gap bounds the bordered inverse uniformly. The unnormalized modes have O(α) energy norm on the smaller fixed collar by U.7 and cutoff testing. Differentiating the matrix pairs two such factors. The remote correction is O(α²‖H‖_C¹) and its action on the amplified mode is O(α‖H‖_C¹).
- U.10 concerns the difference at fixed moments, so the large baseline global norm causes no extra factor. Remote pressure changes obey fixed boundary estimates for this homogeneous difference and U.7 for the separate basis increment. The Hadamard and adjoint estimates of G2 are uniform in the passage geometry after this replacement.

### 51. U8, local angular shifts

- The real reparametrization shifts θ only in the chosen chart. The graph and Jacobian entries there admit analytic shifts of size c/M and their low-norm difference is O(c). The variation of the forms on normalized fields uses just local energy. The multiplier tests, incident load and passage coordinates are unchanged. The holomorphic disks agree on real overlaps, giving the required strip without rotating the ports.

### 52. U9, finite-grade correction

- For the continuity argument, first fix an auxiliary expansion order greater than s+2. Select the solved grade n large enough that n−5 exceeds the graph regularity needed at that auxiliary order. K1 at grade n supplies the required polynomiality. Uniform differentiated remainders give small edge tails and the remaining annuli are smooth.
- At fixed small a, choose U.7 and the trigonometric seed accuracy to beat the finite iteration threshold. U7–U8 are uniform at these fixed orders. The estimates on r≤3a/4 and r≥a/2 overlap, so the same corrected pair achieves a strict C^s error on the full face. No upper restriction on the subsequent accuracy is imposed by the ports.

### 53. U10, analytic and all-order selection

- Only the positive reference and short signed continuation have to be rotational before the central scalar changes. The negative-side join can be kept away from the band-limited core. At each fixed room the global analytic approximants use tubular extensions disjoint from the moment tests, with all spectral adjustments buried. Constants after this step may depend on that room and α.
- The witness, sector convergence and N5 summability allow extra fixed tolerances after the U9 choice. Using s=j and vanishing tolerances in increasing finite chart norms preserves the common positive collar, the room volume and compact interior convergence. Small basis and map changes on the unamplified frames give U.13 in extended H¹. The leading pressure directions persist by continuity with the fixed invertible T_b.

### 54. U11–U12, true solutions

- Subtracting the zero-trace Dirichlet comparison yields the load −f for each Robin problem. Coercivity and Cauchy–Schwarz give Φ≤‖f‖²/c₀ without an upper norm bound on C. For the actual total subtract its full spectral projection, so testing against both modes eliminates their complete conormals in the trace pairing.
- The outgoing correction has the zero-extended trace, with the correct imaginary flux. The compact exterior mass estimate and trace absorption give the real upper bound in U.15 uniformly. A normalized complementary remainder has limiting trace zero by Rellich, support in S∪Ω and zero mass by the two limiting spectra and U.13. The real inequality rules out unit energy.
- The remaining conormal observations are O(d_j). Two independent real pressure tests force the complex coefficients in the amplified basis to converge to (1,i). The mass Gram of the unamplified pair tends to I, yielding U.16 uniformly in phase. The fixed sphere representation gives convergence with all fixed far-field derivatives. There is no conclusion of exact equality or of a legal limit.

### 55. DP1–DP2

- For the two separate Robin inputs the dissipative identity controls each trace. Complex linearity gives the jump of v⁽¹⁾+iv⁽²⁾ as −Cγw; the norm is bounded prior to real projection. For a Dirichlet fit only the normal jump occurs. The local ball inverse on a ball with λ₁>2 represents these jumps by an L² correction of size O(e), leaving a homogeneous field.
- For the true total the outer correction comes from its trace. The incoming adjoint and Dirichlet Rellich identity give the L² boundary-to-volume estimate. Transverse smooth minima yield uniform wall vector fields and compactness of zero extensions controls the rounded inverse. No line-supported H^−1/2 boundary term survives. In this right-angle setting the same dual bound follows from the preceding reflected H² estimate.

### 56. DP3

- No unit real projection of the limiting incident-plus-outgoing solution vanishes identically at infinity. Flatness of the transverse derivative together with zero trace gives flat Cauchy jets. The lift by exp(τ) is harmonic and the normal-coordinate metric has no mixed normal entries. Reflection gives Lipschitz elliptic coefficients and a weak equation on the full ball.
- The surface derivative identity uses tangential integration by parts with O(r) tangential coefficient. The Rellich vector field has normal component r. Weighted Cauchy gives (log(rD/H))′≥−C, hence a power lower bound for H at small radii, contradicting flatness. A finite nonzero derivative exists even at a nodal pressure point.

### 57. DP4–DP5

- For unbounded L, interpolation at arbitrarily high fixed order gives the exponent γ/2 up to the exterior graph. Degree O(log L) Taylor approximation and the exterior-disk polynomial bound control every fixed derivative a distance 2(log L)^−3 inward. The same bound on a small fixed radial extension of the comparison disk retains power γ/4.
- The nonzero projected directional derivative persists for the vertical divided difference in the small strip by common jets and smooth convergence. At height H=(log L)^−3 there is a disk of radius comparable with H. Its lower bound H^m by signed finite differences contradicts O(H^−1 L^−γ/4). For bounded L the limiting analytic field vanishes on both graphs, contradicting the derivative on accumulating departure sets. A convergent subsequence of phases gives the asserted uniform quantifier.

### 58. UC1–UC2

- The sphere-to-flare transition stays fixed through U9. A closed disk from the interior of the coincidence set can be tangent to the departure set. The later tolerance δ_j≤α_j^j is imposed at a fixed positive α_j. The normal jump test only uses the portion of the face inside the ball.
- Real pressure independence follows by zero Cauchy data and the unit incident. Two tests give uniformly invertible patch matrices by U.2. All fits with error at most one therefore have bounded coefficients in the amplified basis and mass O(1/α_j). Applying DP to the actual complex q_j or separately to any unit real projection with a real mode permits absorption of δ_j.

### 59. UC3

- The physical upper mass estimate follows from U.16. For the Robin inputs the real energy bound on the complement uses both the uniform trace bound and the common operator upper bound. A normalized violating sequence has zero trace, is supported in the limiting components, and is orthogonal to the full reservoir eigenspace. This gives the uniform complementary energy bound and the two local tests control the removed coefficients.
- The lower bounds make δ_j negligible even for a nonminimal vanishing complex pressure error. For each p choose γ<1/p, so the projected mass times e^p diverges uniformly. The e here is the chosen complex fit error, the two-input √Φ, or the physical trace norm respectively. No real projection error is substituted for a complex fit error.

### 60. UC4

- On the fixed annulus positivity of the Hankel square coefficients bounds low harmonics by exp(C(l+1)log(l+2)) and suppresses high ones relative to the radius-R trace. Cutting at α^(−γ/2) yields exp(−cα^(−γ/2)) under the contrary far-field assumption.
- The uniformly finite Lipschitz atlas and compact interior paths supply O(1+|log h|) balls. Logarithmic convexity on the harmonic lift loses at most a power of h in the exponent. Choosing h=α^p₀ with p₀C₁<γ/2 makes the pointwise term negligible. The strip L² mass costs h^(1/3) and the trace costs h^(1/6), contradicting the lower bound at a smaller exponent.

### 61. UC5

- The Dirichlet pencil under a W¹,∞ displacement changes by O(ε) uniformly via metric and Jacobian coefficients. The uniform adjacent gaps give the same projection estimate on a fixed contour. Exact matching forces two independent real modes, hence the entire cluster is at one.
- Testing the transported conormals by bounded lifts includes the surface measure and costs O(ε). For ε≤cα_j the smallest singular value is still of order α_j. Matched mass is O(1/α_j), whereas δ_j≤α_j^j+Cε contradicts DP with γ=1/2 and zero error. The moving-envelope claim is sequential under the stated identifications and collar assumption.

### 62. BF1–BF2

- At the fixed pre-analytic comparison member an analytic Helmholtz field vanishing on the patch vanishes also along the analytic continuation of the sphere. Factoring out t−P₀ gives a quotient vanishing on open departure sets. Equal jets at p force the normal derivative to vanish analytically on the sphere. This is a local Cauchy obstruction.
- The reference is fixed before K-dependent tolerances. The room map is on closures, the envelope map is ambient, and the additional physical estimates use the separate ambient material hypothesis. The one-sided patch distance is all the limit argument needs.

### 63. BF3

- Anchoring a point by the patch distance and using the diameter bounds yields compactness of the maps and ambient inverses. The distance to the boundary on interior images persists, so indicators converge off null limiting boundaries and compact interior tests are legitimate.
- Pulling back near the inner wall only for the density argument identifies the limiting zero-trace space. Testing away from the wall and near the sphere passes the prescribed load. Rellich, connectedness and the real sphere sign preclude blowup and identify the limit. No convergence of derivatives of the bi-Lipschitz maps is assumed.

### 64. BF4

- Extending the room solutions by zero across I and then using an ambient extension for the envelope bounds the pressure pairing without a common surface L² pressure bound. The real identity yields BF4. Uniform inverse Lipschitz control separates the buried face from a fixed smaller ball about p.
- Normalization by diverging mass and strong volume convergence with domain indicators would leave a mass-one limit in the connected room. The jumps tend to zero against ball tests by the area bound, giving a homogeneous limit vanishing in the exterior and hence in the room. Without that normalization one obtains an analytic continuation vanishing on the limiting patch. BF2 contradicts the nonzero projected incident. This covers arbitrary eigenspaces and bounded dissipative impedances.

### 65. BF5–BF6

- For physical traces use interior uniform convergence and the lower area bound near limiting face points. For physical far fields use the fixed sphere representation, Rellich on the limiting connected exterior and the mirror material's zero trace. Both require the extra ambient material maps.
- The pre-analytic comparison with allowance 2K_j and the subsequent factor-two identification leave margin in η_j. The patch tolerance is imposed before the final analytic choice and persists with the stated additional allowance for moving envelopes. Distance inequalities for an ambient flow bound both Lipschitz constants by exp of the integrated seminorm. Products give the same obstruction for every discrete iterate.

### 66. DT1–DT2, U case

- For the physical load subtract Z on E to obtain L with the outgoing sign. The two Robin loads use −C. Green's formula on the scaled decomposition gives exactly the mixed blocks of DT.5 and zero resonant diagonal. Fredholm follows by a positive mass and trace shift and compact embeddings. The homogeneous problems have zero trace and then zero Cauchy data.
- For uniform invertibility, testing a unit approximate null vector gives vanishing trace from coercivity or flux, compact trace and the limiting outgoing problem. Compact interior tests use b=aβ, so the singular resonant scaling does not enter the interior limit. Orthogonality and the limiting spectra imply zero mass. The real part gives zero energy, and two lifted face tests give c→0. The three approximate vectors with c⁰=e₁,e₂,(1,i) yield DT.6.

### 67. DT3

- The three fixed buried speeds have an invertible limiting shape matrix by strong convergence of the unamplified frames and the fixed smooth patches. The linear change to symmetric-matrix coordinates is uniformly bounded. Scaling the graph by a² yields block orders a², a, a, 1 since the decomposition uses a^−1 on both trial and test modes.
- The metric and Jacobian coefficients have uniformly convergent small-parameter series. A common ball has a bounded inverse and derivatives through order three. The traces are unchanged by pullback. The reflected far-field difference is (1−M) applied to the outgoing correction of that same trace.

### 68. DT4

- At the origin the finite row gives N*γz′=−Dc⁰+O(a+d_j). The two Robin columns test the full matrix and |D(1,i)|² is exactly its squared Frobenius norm for real D. For the far field, a zero antisymmetric limit would force the outgoing field to equal its reflection. The opposite-face trace is zero, contradicting the finite row.
- The derivative lower bounds and uniform higher derivative bounds dominate the second term of the squared-norm Hessian for a common small radius and late anchors. Each Hessian is uniformly positive, and the gradient bound at the origin places its unique minimum inside at O(d_j).

### 69. DT5, U case only

- Integrating the Hessian from zero gives derivatives comparable to s and losses comparable to s² for s≥C₀d_j. Choosing a fixed level below the outer endpoint then reversing s gives simultaneous strict descent and every dyadic level above the stated cutoff. Speed O(a²) per unit s gives both slope and summed length.
- Under any additional bi-Lipschitz room map fixing the exposed face, the scaled form change is O(ε/a²), with the load and the impedance fixed. For small ε/a² the inverse perturbation controls the change of the measured Robin pair. The reverse triangle inequality forces the claimed a²√Φ_start lower bound. Larger ε already suffices. The distinct Z-only final descent claim is excluded by the submitted statement.

### 70. DF1

- The imaginary rank-two terms have norm at most 2ε times the stated sum. The smooth exterior convergence and the fixed collar give common upper bounds and permit a single positive ε. Operators stay fixed throughout each descending path.
- Choose BF at 4K_j and enlarge its pre-U10 allowance as in BF6, then impose UC simultaneously. All DT maps from the anchor, including those to the separate minima, have distortion at most two for large j, preserve the envelope, and may be reflected on the material supports. Composition covers onward K_j comparisons. The separate BF hypotheses for physical measurements hold on the constructed paths. The individual floors and arbitrary finite number of halvings have compatible quantifiers.

## Reference checks

The submitted proofs contain the working versions of the earlier project arguments. For the following three classical inputs, the theorem search endpoint returned HTTP 500. The stated results and their hypotheses were checked using the web fallback.

### Z5, U6, U10

The closure of the bounded component of the complement of a smooth embedded two-sphere in three-dimensional Euclidean space is homeomorphic to the closed three-ball (smooth Schoenflies theorem).

Locally flat codimension-one sphere embeddings in Sⁿ have closed ball complementary closures. The assembled material wall after smoothing and signed-jet joining is a smooth embedded S², hence locally flat also in the one-point compactification. With n=3 the bounded side avoids infinity and has the required ball topology. The room itself is a separate disk-gluing construction. [Topological Manifolds, Theorem 6.19](https://www.maths.gla.ac.uk/~mpowell/Topological-manifolds-lecture-notes-after-seminar.pdf#page=73)

### Theorem E zero test, exterior G2, U11, UC4, BF3–5 and DT2–4

If a radiating solution of the Helmholtz equation in the exterior of a ball in three dimensions has identically vanishing far field pattern, it vanishes outside the ball (Rellich's lemma).

The spherical L² integral must tend to zero. For an outgoing homogeneous solution outside the enclosing ball the far-field expansion gives this condition when its pattern is zero. The remainder is O(r^−2). Interior analyticity then extends the exterior identity through the connected fluid. In DT4 the field to which this applies is the outgoing correction minus its reflection. It does not apply to a nonzero incident wave alone. [Cakoni, Colton and Haddar, 2nd ed., Lemma 1.6](https://sites.math.rutgers.edu/~fc292/Cakoni-Colton-Haddar-Ed2.pdf)

### Z1 and U3 local conormal stability

On a bounded C^{1,1} domain in R^3, the zero Dirichlet solution of the Poisson equation with L^p right hand side belongs to W^{2,p}, with a W^{2,p} estimate for 1<p<infinity.

The needed estimate is local with a zero Dirichlet condition on a C¹,¹ boundary portion. Theorem 9.13 bounds strong solutions on smaller patches by the L^p norms of the function and the load. At each stage the face near the flattened disks is smooth. The principal coefficients have a common modulus after flattening, ellipticity is uniform, and the Helmholtz mass can be put on the right. H² provides L⁴ bounds in three dimensions. W²,⁴ gives uniform Hölder control of first derivatives, hence uniform convergence on smaller patches along the energy-convergent frames. No C¹,¹ assumption on the degenerating passages is made. [Gilbarg–Trudinger, Elliptic Partial Differential Equations of Second Order, Theorem 9.13 and §9.6 (Theorem 9.15 and Lemma 9.17)](https://djvu.online/file/jxRRleAzbYjsl)

### T1–T8, J6, M1

Internal MT/rooms-04 comparisons and accompanying arithmetic for the wall jet, sixth moment and fourteenth trace.

The Cauchy polynomials, scaled operator, and center/free-sine conventions are explicit in the submission. T3, T6 and their projection were checked directly. The independent arithmetic checks are saved with this run. The historical PC labels are attributions, not assumptions of the physical problem.

### F–N, S and V

E expansion, direct and annular controls, S1 graph bounds, local coefficient extraction and analytic transfer.

These are internal chapters. Compared the S1 definition against the prior project statement only. It requires an angular strip shrinking as √|u|, with a sector slightly larger than a half plane in the radial variable and the quadratic bound. V3 and U10 retain these with parameters allowed to depend on each finite member. No calibration for a nonsymmetric wall is required.

### Collar supplement, Z2–Z6 and U2–U11

The ports-body and R848/R2476 antecedents concern a fixed layer and small windows coupling a separate reservoir to the exposed collar.

The required kernel, passive-mouth, complementary window and topology arguments are reproduced locally. The two-output density argument is proved in U4 and U5–6 strengthen the kernel limit. The old room and its housing hypothesis are not imported.

### DP–DF, in particular BF1 and DT5

The far-field normalization and the discrete and slope consequences referenced by FF4, (9) and (10).

In the normalization of U.15 the radiating coefficient is F/(4π), yielding the flux stated in DT.4. BF6 treats any sequence of the indicated maps by composition, so it includes the discrete consequence without invoking a descent existence theorem. DT5 derives the differential inequality and summable lengths directly. There is no reliance on the out-of-scope four-power extra direction.
