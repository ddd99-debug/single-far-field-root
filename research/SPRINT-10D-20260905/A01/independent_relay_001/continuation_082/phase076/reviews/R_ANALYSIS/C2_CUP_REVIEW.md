# Independent nonauthor review: exclusion of the complete B1 membrane condition

Terminal verdict: CHECKPOINT.

## Exact carrying object and independence

The reviewed repaired proof is phase_076/tasks/C2/cup_followthrough/CUP_RESONANCE_PROOF.md, SHA256 971364b3ec21bf9cec60a4b4655dc49ab611b3d74e6b103a0920a0b6021f7b83. Its exact reviewer snapshot is cup_review_inputs/CUP_RESONANCE_PROOF_REPAIRED.md. The earlier full snapshot 416c55e3968f83e7e3479c33ec1efad1470fbfc19344982724a43507802f0da4 is preserved separately.

The source code reviewed and independently executed is cup_resonance.py, SHA256 73764a8bdaead6ca0fec57b2c6f1c081e37cb2381956a49e488e0fab213f0b4e, together with cup_all_n_certificate.py, SHA256 8e0cdd305ceba64da96ca929f5f757810bc63b9480edf365e36ce938cbe5d211. Copies were executed inside this review directory, so their import-time JSON output did not modify the author's files. All 17 complete exact parameter-polynomial checks passed. The actual stdout is cup_review_inputs/INDEPENDENT_REPLAY_STDOUT.txt.

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; configured gpt-6-astra/ultra; effective backend unverified. This reviewer did not author the cup resonance identity. The proof was reconstructed from the PDE, geometry and recurrence, not from an author verdict. This is outside the lead's req1 service submission and is not a service verdict.

## Scoped assessment

No remaining critical mathematical gap was found in the repaired proof. It excludes the **entire specified B1 cup family's whole-disk zero condition**, for every R>=2delta>0 and every positive axial-plane wavenumber, with the coefficient-one incidence retained. The all-n inference is supported by the rational-function degree proof and the exact certificate together; it is not inferred from finite numerical agreement.

The original arbitrary-obstacle alternatives remain unresolved. In particular this result does not exclude all smooth cups or all deformations of B1's wall jets, and does not supply a physical counterpair.

## 1. Geometry, gauge and parameter range

The exact B1 geometry proof was read; its binding is SHA256 918597d6c216447c834d74a47d65eabd7736a79d463c7c42c0dcf5c2619d1290. The cup is separated from the origin, its full physical wall is smooth, the exterior path argument is valid, and the axial plane and rotational geometry make the actual solution axisymmetric by outgoing uniqueness.

At the inner rim rho=a>0 set ell=delta/sqrt(2), x=(rho-a)/ell, y=z/ell, A=a/ell, T=1/A and L=(k ell)^2. The meridian equation is

    u_xx+u_yy+(A+x)^(-1)u_x+L u=0.

Direct differentiation with v=sqrt(A+x)u gives

    Delta v+[L+1/(4(A+x)^2)]v=0.

The positive gauge is smooth near the rim, has no angular singularity, and preserves parity and finite vanishing order. Its Taylor potential coefficients q0=L+T²/4, q1=-T³/2, q2=3T⁴/4 are correct.

The exact inner-wall equation gives g(y)=sqrt((A+r(y))²-y²)-A with r(y)=1-sqrt(2-exp(2y)). Expanding these two square identities reproduces every displayed coefficient through c5, including the terms 13T²/12-3T³/2+7T⁴/8 in c5. The parameter bound A>=2sqrt(2)-1 implies T<4/7; no small-parameter expansion is being assumed.

## 2. Smooth finite jets suffice; no analytic extension through a solid is needed

I read the complete carried finite-boundary-order proof in phase061/continuation_002/SUBMITTED_PROOF.md, lines 103–188, whose full-file SHA256 is 105f9f220b4e176d5d0b202228ecb94babf640b6ecfada6a2e4d55b0773db77c. The exact inspected excerpt is copied in cup_review_inputs/FINITE_ORDER_CARRYING_EXCERPT.md. The review does not inherit its historical verdict.

The proof's harmonic lift, weighted identities and signs check directly: I=4 integral v(X.grad v)w; sH'=(n+2)H+I/2; sI'=(n+2)I+8J+B with the retained outward boundary term B. The shifted centers y=A0 r² e_n make B>=0 on the required radius range. The three weighted-ball comparisons then yield bounded dyadic logarithmic ratios and a power lower bound, contradicting infinite-order flatness. This is a local lemma for a nonzero real Helmholtz phase smooth to its own Dirichlet wall. It does not require a second same-incidence field or a global reflection identity.

If the whole membrane vanished, local Cauchy uniqueness in the actual fluid gives U(rho,z)=-U(rho,-z) near each interior disk point. At the rim, the common fluid contains the local wedge x<min(g(y),g(-y)), connected to the interior disk. Smooth limiting derivatives along that wedge impose odd y parity on every rim jet. No continuation to infinity is used.

Since rho=a>0, cylindrical coordinates are a smooth local chart. Axisymmetry makes the angular derivatives vanish, so flatness of every meridian derivative would imply flatness of the full Cartesian jet. The finite-boundary-order lemma prevents this for a nonzero real phase of the physical field. Thus a finite first nonzero meridian degree exists. Its harmonicity and odd parity make it a multiple of Im(x+iy)^n, and vanishing on the tangent x=y forces n in 4N. Dividing its nonzero complex amplitude for the algebraic compatibility test does not change the physical incident normalization.

My earlier suggestion to demand analytic extension across the cup wall was an unnecessary stronger route; the actual argument above closes the finite-jet requirement with the carried local lemma.

## 3. The exact finite recurrence and its implementation

At excess j<=4, the potential can contribute only q0,q1,q2. The coefficient recurrence

    p_(r+2)=[b_r-(d-r)(d-r-1)p_r]/[(r+2)(r+1)]

is exactly the coefficient of x^(d-r-2)y^r in the Laplacian. The script sets p1=0 to choose one particular solution. Its potential multiplications by x^l correctly leave the y exponent unchanged while the total degree fixes the x exponent. Its boundary substitution x=yG(y) computes the complete coefficient of y^(n+j), keeping all terms required through excess four.

For j=1,2,3 the diagonal odd harmonic values are nonzero, so the wall condition fixes the harmonic addition uniquely. At j=4 that diagonal value vanishes, making the residual independent of the chosen particular solution. Hence the real-monomial script and a sparse complex-coordinate inverse compute the same obstruction. No free amplitude at the resonant degree can repair a nonzero defect.

## 4. The all-n identity: why 17 exact rows are sufficient

The repaired Section 5 correctly restricts its sparse assertion to the recursively generated particular solutions and their harmonic corrections. The earlier wording said all odd polynomials of degree n+j were in that sparse class, which would be false for large n. That sentence was repaired, its previous version preserved, and the complete before/after comparison showed no other proof change.

For the generated class, use antisymmetric pairs xi^(n+a)eta^b-eta^(n+a)xi^b, with a,b>=0 and a+b equal to the excess. Multiplication by x=(xi+eta)/2 preserves the class. A particular Laplace inverse adds one to both exponents and divides by 4(n+a+1)(b+1). Through excess four its input excess is at most two, so every variable denominator is among n+1,n+2,n+3. Recursive paths have at most four steps, making D(n)=(n+1)^4(n+2)^4(n+3)^4 a valid conservative common denominator. Addition of paths takes common divisors and does not increase the per-factor maximal exponent beyond that bound.

The normalization is essential: for n in 4N, (1+i)^n=(1-i)^n=(-4)^(n/4). After division by this common factor, the diagonal values of the harmonic corrections are fixed nonzero constants for j=1,2,3. No hidden trigonometric or exponential dependence on n remains.

For a boundary substitution of extra order h, coefficients involve only binomial(n+a,r) with r<=h, hence have degree at most h in n. By induction, a coefficient generated at excess j grows at most n^j: multiplication by a potential coefficient has no n growth, a Laplace inverse consumes two excess orders and contributes a denominator, and a subsequent boundary substitution of order h adds at most h powers of n. The total excess is at most four. Thus E_n is rational with denominator dividing D and coefficientwise growth O(n^4). Consequently D E_n is a polynomial in n of degree at most 16 over Q(T,L). The proposed closed formula multiplied by D has that bound as well.

The replayed program checks equality of every rational T,L coefficient at n=4,8,...,68. These are 17 distinct exact roots of the degree-at-most-16 difference polynomial, so it is identically zero. The denominator is nonzero at every allowed positive n. This proves the formula for all allowable leading orders; the finite arithmetic alone would not have done so.

## 5. Strict sign and full-family consequence

With N=(n+1)(n+3), the proved defect is

    E_n/n=-133/120+T+(7/8-7/(24N))T²+(9T-7)L/(6N).

For 0<T<4/7 and L>0, the last term is negative, as is the subtracted T²/(N) term. Dropping them and using the upper bound on T gives

    E_n/n < -133/120+4/7+(7/8)(4/7)^2 = -211/840 <0.

Hence the required boundary compatibility E_n=0 fails for every finite leading n in 4N. The finite-order argument eliminates the only remaining flat-jet possibility. This contradicts whole-disk vanishing for every member of the specified actual cup family. The calculation includes the actual wall's fifth Taylor coefficient and the exact axisymmetric Helmholtz potential, so it is not a planar harmonic surrogate or a finite-mode scattering approximation.

## First remaining physical arrow and acceptance boundary

No critical gap remains in this scoped family exclusion after the sparse-class wording repair. The first original physical arrow remains the exclusion or construction of an admissible distinct same-plane equal-far-field pair in the unrestricted smooth class. A different cup wall or membrane may have a different resonant defect and is not covered.

This is an independent nonauthor review with an exact arithmetic replay and dependency audit. It is outside req1, has not been submitted by this reviewer to the native verifier, and does not inherit any req1 acceptance. The reviewer's other self-authored diagnostics are not independently accepted by this report.

## Reproduction

Use the bound proof, copied source programs and finite-order excerpt in cup_review_inputs/. Execute the copied cup_all_n_certificate.py with the authorized installed interpreter; it uses only fractions, math and json. Read Section 5's denominator/degree proof together with the exact output. All source edits, JSON outputs and logs from this replay remain inside the reviewer directory. No new package, runtime, descendant, verifier or author-file mutation was used.
