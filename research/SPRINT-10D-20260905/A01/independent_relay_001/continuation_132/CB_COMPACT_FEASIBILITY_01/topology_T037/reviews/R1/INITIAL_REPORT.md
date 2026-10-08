# R1 independent whole-packet initial report

## Disposition and exact boundary

Terminal verdict: **CHECKPOINT**.

Correctness disposition: **PASS — scoped independent mathematical audit of the finite degree-0/1 theorem**. First unsupported carrying implication: **NONE found**. I independently reconstructed the whole chain; this is not a division-of-specialties or consensus judgment. No carrying replacement lemma, changed source, altered hypothesis, or reviewer-proposed repair is needed for this disposition.

This report does not constitute a proof-service return, completion of the project's acceptance gates, or a terminal CB/SC contribution. No service was called. The conclusion is an existential, exact finite-output result for each sufficiently large, subsequently fixed radius. It does not produce a numerical radius or an explicitly evaluated root.

Immutable object: `results/c018_topology/T037/review_packet001/`, all nine listed files read completely. Statement SHA256: `35256185e3c8eb3037c7d141573acb66e67f9ae904b9e36300f7cfc25357f4ae`. Proof SHA256: `55b2e85b33d17705d7176a7c01106756b54d109b5a1a829120ae446f8b1c2e33`. All eight entries in the packet's checksum manifest match actual bytes. Full line ranges, hashes, source-binding limitations, and provenance exposures are in the companion records.

Role: R1 NONAUTHOR, no descendants. Requested model/effort: gpt-6-astra / ultra. Backend: UNKNOWN. I did not inspect configuration or independently attest a runtime model identifier. The review used the packet and user instructions only, without peer reports, author RESULT/RESUME, root conclusions, or verifier correctness verdicts. Author provenance/status labels present inside the required packet were exposed and were not premises.

## The theorem actually checked

Fix k>0 and d in S2, with the same coefficient-one incident plane exp(ik d.x) for both actual sound-soft exterior problems and the stated FF4 convention. For all sufficiently large integers n, put a=n*pi, b=a+pi. Select the prescribed rounded degrees at lambda=0, pi/2, pi, 3pi/2 and use precisely the four signed real Legendre controls in STATEMENT. The assertion is existence of z with l1 norm at most 4/a for which every complex degree-0/1 farfield component of the two actual obstacles agrees. For this fixed n the entire independently specified parameter ball is a protected smooth compact family of distinct strictly nested ball-like materials.

All source degrees, both real components of each complex output, both poles, and the full physical exterior are retained. No equality of higher outputs, full farfield near-root, second complete zero wall, arbitrary-N feasibility in this fixed family, or general CB/SC resolution is part of this audit's positive finding.

## Independent reconstruction of the physical and linear chain

1. **Normalization and anchor** — PROOF 7–15. Under y=k O^T x the plane is exp(iy3); the physical FF4 is the dimensionless FF4 divided by k. A_l=k F_l/(4pi) is a Legendre coefficient. The outgoing part of the full sphere response has coefficient -(2l+1)i^l j_l(a)/h_l(a), hence A_l=i(2l+1)j_l(a)/h_l(a). The radial source follows from j_l h_l'-j_l' h_l=i/a^2:

   Q_l=-(2l+1)i^(l+1)/(a^2 h_l(a))=(2l+1)(-1)^l exp(-ia)/(a scriptH_l(a)).

   At a=n*pi the monopole is zero. A_1(a)=3i a/(a+i), so A_1(a)-A_1(b)=3pi/((a+i)(b+i)), with the positive sign asserted in the packet. Thus G(0)=(0,3pi a/((a+i)(b+i))) and aG(0) tends to (0,3pi). This is the actual source, not an arbitrarily chosen forcing direction.

2. **Exact derivative and real controls** — P2 27–41, P3 84–96. The first comparison trace is -gQ. Extracting degrees zero and one by the exact Legendre product rule and multiplying by the outgoing factor (-i)^(l+1)/h_l(a) gives exactly

   D A_0[P_j]=(-1)^(j+1)/scriptH_j,

   D A_1[P_j]=3(-1)^j [j/scriptH_(j-1)+(j+1)/scriptH_(j+1)]/((2j+1)scriptH_1).

   The j=0 endpoint uses only the j+1 term. No truncated incident expansion is used. These are derivatives of the actual map: the subsequent complete comparison and correction bounds also justify the Taylor coefficients without assuming an infinite shape expansion in advance.

3. **Uniform asymptotics** — P3 7–82. Writing J=j(j+1), the finite-product coefficient is exactly the product of 1-r(r+1)/J. The two stated product bounds cover respectively s<=j and the omitted coefficient s>j. Their combined majorant is

   P(s)=s^2(s-1)^2(s^2+8s+25)/18.

   After removing s(s-1) and shifting s=t+2 the remaining polynomial is t^4+15t^3+83t^2+159t+90. Its exponential moments give exactly lambda^4+21lambda^3+135lambda^2+258lambda+90. Division by J^2=4a^2 lambda^2 yields the claimed denominator 72a^2, without a small-lambda singularity. The first correction has sign and value A(lambda)=lambda/2+i lambda^2/6. The reciprocal estimate follows from the displayed exact reciprocal identity and its stated threshold.

   I also checked all four signed neighbor moments. In particular the cubic moment is (2J+1)/a^3, not a bound by the absolute cubic moment. Expanding the exponential through degree three therefore leaves O(a^-2), uniformly in the selected band. For the correction A, the mean first increment is 1/a and the mean squared increment is O(1/a). The needed derivative bounds are maxima of explicitly displayed smooth polynomials times unit phases over the neighbor interval, whose lambda arguments lie in [0,6]. They are finite independently of a. This is sufficient for a finite threshold; a decimal evaluation is unnecessary. Nearest-integer rounding has exactly the error displayed in P3 61–62. j=0 is separate and exact.

4. **Inverse and actual source displacement** — PROOF 19–25. Multiplying by the prescribed sign gives limiting columns (exp(-i lambda),3(2i+lambda)exp(-i lambda)). With w=v-6iu the displayed inverse formulas solve this real four-by-four map. The u contribution is bounded by

   sqrt((1+4/pi)^2+(2+4/pi)^2)|u| < 4|u|,

   and the v contribution by 2sqrt(2)|v|/(3pi). Uniform convergence and the ordinary finite-dimensional Neumann estimate give inverse norm at most 8 eventually. Applying this inverse to the actual negative residual, rather than a generic vector, gives a z_N tending to (1,0,1,0); hence ||z_N||_1<=3/a eventually. The signs agree with P3's different signed-coordinate convention.

## Infinite source, nonlinear coefficients, and explicit constants

5. **Hankel denominators and recurrence** — P4 30–47, P2 125–135. The squared-Hankel polynomial obeys M'''+4(1-L/x^2)M'+4L M/x^3=0. Coefficient comparison gives the positive recursion in P4 and top coefficient ((2l-1)!!)^2. Thus |h_l|>=1/x, the full Q bound holds, and |h_(l-1)|<=|h_l| follows coefficientwise. The quoted sphere farfield-tail bound has no missing factor 2l+1: that factor cancels against (2l+1)!! in the bound for j_l. Its tail-ratio formula is also consistent. The tail formula is supplementary, not a substitute for the whole-source norm used below.

   The first derivative follows from h_l'=h_(l-1)-(l+1)h_l/r, with l=0 checked directly. Differentiating the radial ODE verifies D_t=8^t t! at all t. For example the first coefficient's binomial sum is bounded by 4*8^(t+1)t! sum_(j=0)^t (t+1-j)/4^j; the second is bounded by 8^t t![5+4 sum_(j>=1)(j+1)/4^j]. Their sum is below 8^(t+2)(t+2)! for t>=0. These are genuine uniform bounds for r>=a/2, a>=16.

6. **Gaunt weights and the quadratic gain** — PROOF 33–39,93; P2 55–107. The packet's factorial formula has the correct normalization. Positivity, evaluation at 1, and symmetry of the triple integral give both the coefficient-l1 multiplication bound and detailed balance. They justify the weighted supremum bound for the entire Q and the reverse-path arguments for fixed low outputs.

   The exact recurrence for scriptH_(j+/-1) gives the denominator D and weighted-neighbor numerator in P2 (2.1); the terms of size j/a really cancel. On the required band j<=2J+1, lambda<36 for a>=16. Consequently the displayed C_B is conservative but sufficient. To check its size directly, the triangle bound before simplification is at most

   (3E/a)[W+2+2Lambda+(W^2+2W)/a],

   which is bounded by the packet's C_B/a for a>=16, Lambda=36 and W=36 exp(36). The j=0 bound follows from 3(scriptH_1^-2-1).

   The second Taylor trace is g T_a(gQ)+g^2 Q/a, not twice that expression. Its leading term is i g^2 Q; its contribution equals -i times the first derivative with height g^2. The other term has multiplier scriptH_s'/scriptH_s bounded by Lambda E/a. Transposing the two multipliers and this diagonal onto P_l makes a finite test against the FULL Q; it yields 2(2l+1)Lambda E Z^2/a for the second derivative. Thus (3.2) has precisely the factors 2C_B+12Lambda E, and dividing by 2 gives C_2=R_2+C_B+6Lambda E. No imaginary outgoing term has been discarded.

   The radial U_0/Q derivatives through order four in P2 92–95 follow by differentiating the ODE at its zero trace. On reverse paths s<=1+mJ, m<=4, one has 1+s/a<6. The bound 48^j j! is therefore valid. The homogeneous recursion gives R_m=2^(m-1)48^m. The scaled low-output norm is bounded by (1+6a)R_m Z^m<=7a R_m Z^m. This is an estimate of exact full-series functionals, not a finite-mode PDE replacement.

7. **Full weighted source and multiplication** — P2 111–145. The low part l<=8a of the plane norm follows from exact Parseval and e^4<81. For l>8a, the bounds |j_l(a)|<=a^l/l!, l!>=(l/e)^l, e<3, and exp(1/(4a))<4/3 give exp(sigma l)|j_l(a)|<=(1/2)^l. The rationally summable S_s therefore controls the entire source. Each P_s is finite independently of a.

   In the orthonormal Legendre basis multiplication by P_j has a nonnegative matrix of unweighted norm at most 1. On its support, the weighted ratio is at most exp(sigma j)(1+j/a)^s; entrywise domination consequently bounds the operator norm, including infinite sequences by density. M_s=3*5^s is sufficient. At the anchor the outgoing derivative costs D_j and j extra weighted orders. The incident derivative is multiplication by (i mu)^j and costs at most 2^((s+1)j). These give exactly B_(j,s) and C_(m,s) in P2 (5.3), without losing a source degree or introducing an a-dependent constant. Only m+s<=7 is required for the eventual remainder.

8. **Bilateral series before graph evaluation** — P2 132–166; PROOF 45–53. Positivity of the Hankel square gives |h_l(r)/h_l(a)|<=exp(sigma_0(l+1)) on the full collar, with sigma_0=log(a/(a-1/8))<sigma. The strict exponential margin and the weighted estimates define smooth full outgoing series throughout the collar before any evaluation at a signed height. Higher radial and angular derivatives are controlled there. The center singularity is inside every material. These independently constructed fields therefore exist on the entire current exterior; no unknown physical field is continued through its opponent's solid.

   The variable-radius trace is justified by the radial fundamental theorem and an integral over the fixed collar, followed by Minkowski. For a derivative of order t, fixed-radius bounds cost at most 2D_t in the weighted norm. Radial integration costs at most one further derivative and length 1/4. Applying the same argument to a^-1 grad_S and retaining the chain term, bounded by 16Z<=2 times the evaluated next radial derivative, is dominated by E_t=8(D_t+D_(t+1)+D_(t+2)). No interchange of a variable radius with a fixed-radius L2 norm is used.

   Direct differentiation of (i mu)^t exp(i(a+tau g)mu) gives the incident bound sqrt(4pi)(t+5); in particular K_0's factor 10 is sufficient. The integral Taylor remainder has denominator (q-1)!, q=5-m, and its integration contributes 1/q. Differentiating g^q costs at most 16q Z^q. Thus precisely the factorial q! and factor 1+16q in C_* suffice. All constants are finite positive expressions in P_s, M_s, D_t and the finite recursion, independent of sufficiently large a. This verifies the asserted fifth-order whole-wall bound rather than assuming it.

9. **Actual normal, surface measure, and outgoing correction** — P2 168–178; P4 7–26. For r=a+g, the normal is proportional to r omega-grad_S g and the area density is r^2 sqrt(1+|grad g|^2/r^2). With Z<=1/8, a>=16 and |grad g|<=16aZ, these imply the factor 3a transferring the angular value-plus-gradient norm to the actual wall; area<=16pi a^2, |y|<=2a, and y.nu>=a/4. The inverse surface metric only improves the angular gradient bound. These estimates include the poles since the graph is smooth globally.

   Direct differentiation of P4's current gives div J=|s_r-is|^2+|grad s-e_r s_r|^2. The full outgoing expansion makes the flux at infinity tend to zero. The exterior's inner normal is -nu, giving the boundary inequality with the sign shown. Solving the quadratic estimate yields P4 (2). Substitution of R=2a and c=a/4 bounds its gradient coefficient by 16+sqrt(8)<19 and its value coefficient by less than 17. Applied to the 3a wall bound, this is smaller than the stated 72a C_* Z^5.

   Green's formula retains both value and normal terms. The product of sqrt(4pi), sqrt(area), and the sum of their bounds is at most 600pi a^2 C_* Z^5. Projection onto the Legendre outputs uses |F_l|<=sqrt((2l+1)/(4pi))||F||_2. After division by 4pi and the a-scaling, 1000 C_* a^3 Z^5 is ample. Thus the claimed explicit constants pay for the actual full outgoing repair. The corrected comparison field has exactly the original incident plane and zero trace on the complete current wall, so forward uniqueness identifies it with the actual response.

## Existence, geometry, and scope checks

10. **Continuity and Brouwer** — PROOF 64–76. At fixed a and fixed degrees, a radial cutoff diffeomorphism fixes an enclosing sphere and identifies the own exteriors. The usual pulled-back Helmholtz mass and stiffness coefficients vary continuously; the full outgoing DtN and nonzero incident load remain fixed. The stated standard forward Fredholm/uniqueness argument supplies continuity only. No estimate from that argument is being passed off as a real control inverse.

    The quantitative bound instead comes from the preceding explicit estimates. On ||z-z_N||_1<=1/a, Z<=4/a. The four nonlinear contributions are bounded respectively by 16C_2/a^2, 448R_3/a^2, 1792R_4/a^3, and 1024000C_*/a^2. With inverse norm 8 the exact constant in PROOF 74 follows. Choosing a beyond that constant and the finite other thresholds maps the closed real l1 ball into itself. Brouwer gives a genuine zero of G, hence both complex low coefficients vanish. In coordinates aligned with d, uniqueness gives axial symmetry and vanishing m!=0 outputs; rotational covariance then gives equality of the entire degree-0/1 subspace in any original harmonic basis.

11. **Fixed protected family** — PROOF 80–86; P2 17–23. The family is defined before matching. For each fixed n its four polynomials are fixed, all-order derivative bounds are finite, and the closed real parameter ball maps continuously to C-infinity graphs. The smooth ambient cutoff diffeomorphism has positive radial derivative and factor. Both materials, complete walls and own exteriors have the asserted connectivity and ball topology. The gap is at least pi-4/a>=pi/2, and the fixed witness ball has strict margins for 4/a<=pi/4. Rescaling divides lengths by k and leaves the source unchanged.

    I checked the displayed reach estimate rather than importing the unseen B003 argument. Its elementary normal-chord calculation uses a shortest sphere geodesic of length theta: |Delta g-sin(theta)g'(0)|<=(G_1+G_2)theta^2/2, |Delta g|<=G_1 theta, and |grad g . eta|<=G_1 theta. Together with theta^2<=pi^2|omega-eta|^2/4 and |X-Y|>=(a-Z)|omega-eta|, substitution into the actual graph normal gives |nu_X.(Y-X)|<=|X-Y|^2/(2rho), where rho is exactly P2 21's positive bound. The global normal-chord characterization of reach therefore yields the asserted protection. This calculation checks the stated estimate; it does not import an unexposed B003 conclusion. The Legendre Hessian components mu P_j'-j(j+1)P_j and -mu P_j' give the improved bounds in PROOF 84, including their smooth pole limits.

    The Hausdorff separation follows already from the radial containment and the outermost sphere points; it does not rely on matching. Compactness is asserted only after n is fixed, not for a sequence of growing radii or degrees.

## Noncarrying wording observations

PROOF 64 prints the mass coefficient as “J_z det(DPsi_z)” without defining J_z or showing an equality. The usual coefficient is det(DPsi_z); the stiffness coefficient is stated correctly. This is a notation defect in the explanatory forward-continuity paragraph, not an ingredient in any quantitative estimate or a change to the asserted physical PDE. The ordinary forward continuity assumed explicitly in DEPENDENCIES and reconstructed in that paragraph suffices.

P3 82's derivative maxima should be understood over the neighbor lambda arguments in [0,6], rather than only nonnegative increments Delta. The signed increment can be negative. The displayed polynomial A and the already proved bounds place all lambda+Delta in [0,6], so the same bounded derivative calculation applies. Neither observation requires a carrying repair or changes this packet's finite claim.

## Four separate axes

* **Correctness:** no carrying gap found in the exact scoped theorem. The full physical repair, uniform constants, actual real source inverse, and Brouwer radius close the finite assertion.
* **Targeted novelty:** the packet's P3 conclusion is explicitly a tangent/source diagnostic with unpaid nonlinear closure; P2 concludes a conditional nonlinear interface requiring that tangent. The assembled theorem adds the exact finite nonlinear feasibility conclusion beyond either of those stated module conclusions. This comparison is limited to statements actually in this packet. Referenced B001/B003/A003/C002/C004/M001 and other historical originals were not read, and this review establishes neither historical priority nor novelty against the whole project or literature.
* **Actual finite state gain:** an existential exact match of all complex degree-0/1 outputs by two distinct lawful original-plane obstacles in one fixed protected non-diagonal compact family, for every sufficiently large n chosen and then fixed. This is stronger than a rank computation or small residual. It supplies no computed decimal geometry or complete farfield bound of the desired size.
* **Terminal contribution:** no full CB/SC terminal result, no Pi_2 zero, no arbitrary-N continuation in this same family, and no complete-data counterexample or uniqueness proof. Further project acceptance and verification are separate from this review.

## Reproducibility, exposure, and closeout

Read the nine packet files over the exact ranges recorded in READ_SCOPE.json; recompute SHA256 and compare both the supplied statement/proof hashes and every packet checksum entry. The displayed audit arithmetic uses exact symbolic identities and analytic inequalities only. No numerical scattering, floating-point root search, optimization, scan, Lean, external retrieval, memory, verification, Git, Goal, account, or service action was performed. There are no computation artifacts or unreturned model requests.

The first inventory command returned exit code 1 after including an existence query for the then-absent R1 output directory; source enumeration succeeded. No required packet read was truncated or failed. The output directory was subsequently created successfully. The recorded error is operational and was not interpreted as mathematical evidence. All subsequent packet reads and hash checks returned normally.

The user's quota message supplied operational timing/usage only. No mathematical or peer/root correctness assessment was introduced before this INITIAL_REPORT was frozen. Source-binding origin hashes were read as author provenance; only the actual packet bytes were independently checked. The required SOURCE_BINDING field service=NOT_SUBMITTED is an administrative status, not a correctness verdict.

No owned pending requests. Normal return is safe. No source or peer files were written.
