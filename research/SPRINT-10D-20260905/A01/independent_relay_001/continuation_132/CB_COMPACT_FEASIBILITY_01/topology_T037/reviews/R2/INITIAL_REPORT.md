# R2 independent whole-packet review: CB-COMPACT-FEASIBILITY-01

Terminal verdict: **PROVED**, scoped exclusively to the finite degree-zero/one statement in the immutable packet identified below.

Disposition: mathematical audit PASS of this packet. First unsupported implication: **NONE**. This is a nonauthor proof audit, not a service verdict, formal verification, canonical promotion, or proof of complete CB/SC matching. No carrying repair, changed constant, additional hypothesis, or replacement lemma is required for this disposition.

## Identity, isolation, and binding

Role R2; requested model `gpt-6-astra`, reasoning effort `ultra`, fork_context=false; backend UNKNOWN. The request is recorded without claiming independent backend/model attestation. No descendants, other reviewers, memory, search, verification, Goal, Git, account, configuration, service, or database APIs were used. No other report, author RESULT/RESUME, root opinion, lead conclusion, or prior correctness verdict was read. All nine packet files were read completely before this report was written. Author provenance and author assertions inside those files were exposed and treated as propositions to check, not proof premises.

Packet: `results/c018_topology/T037/review_packet001/`.

- STATEMENT.md SHA256: `35256185e3c8eb3037c7d141573acb66e67f9ae904b9e36300f7cfc25357f4ae`.
- PROOF.md SHA256: `55b2e85b33d17705d7176a7c01106756b54d109b5a1a829120ae446f8b1c2e33`.
- The packet checksum manifest matches every file it lists. Its own SHA256 is `6803d30359fe1399094ce1971edcd4a49a6c01da600bce810ea13c525e41b1b3`.

The original draft PROOF hash in SOURCE_BINDING differs from the packet PROOF hash. This is explicitly distinguished by that binding file; I audited the latter, requested bytes. I did not inspect or validate the original draft or the named source originals. P4 was read as the complete supplied extraction, not as the complete original B004.

## Exact theorem and scope reconstructed

Fix k>0, d in S², the coefficient-one plane exp(ik d.x), and the stated FF4 farfield normalization. For every sufficiently large integer n, set a=n*pi, b=a+pi, and select j0=0 and the three rounded positive roots of j(j+1)=2a*lambda for lambda=pi/2, pi, 3pi/2. There is a REAL z in R4 with l1 norm at most 4/a such that the sound-soft obstacle with radius (a+sum_i (-1)^(j_i+1)z_i P_(j_i)(d.omega))/k and the sphere of radius b/k have exactly equal complex degree-zero and degree-one farfield projections for this same original plane.

For each n fixed once, the entire closed parameter ball defines a C-infinity compact family of strictly nested, distinct, smooth ball-like materials with connected walls and own exteriors, positive reach, the stated support and gap, and the fixed witness ball. No claim is made for a common family as n or the output order changes. No degree-two equality, complete residual estimate tending to zero, complete second zero wall, complete farfield equality, or resolution of full CB/SC is established.

## Whole-chain reconstruction

### 1. Physical fields, scaling, and actual sphere forcing

Use y=k O^T x with Oe3=d. The incident plane becomes exp(iy3), with coefficient one unchanged. The dimensionless FF4 equals k times physical FF4, so A_l=kF_l/(4pi) is precisely the dimensionless normalized Legendre coefficient. Both obstacles have their own full exterior Dirichlet problems. The sphere solution in PROOF 9 retains every incident and scattered angular degree.

With h_l=h_l^(1), the Wronskian j_l' h_l-j_l h_l'=-i/a² gives

Q_l=-(2l+1)i^(l+1)/(a²h_l(a))=(2l+1)(-1)^l e^(-ia)/(a scriptH_l(a)).

Thus the source is the actual full normal derivative, with its phase and all degrees. The outgoing boundary-to-farfield multiplier is (-i)^(l+1)/h_l(a)=a e^(-ia)/scriptH_l(a). At a=n*pi, both sphere monopoles vanish, while the dipole coefficient of a sphere is 3ia/(a+i). Subtracting its value at b gives exactly 3pi/[(a+i)(b+i)]. This checks the residual sign and the scaling of G=(H0,a(H1+3H0)). No auxiliary illumination or adjustable complex source enters.

### 2. Exact derivative and uniform high-band inverse

At the reference sphere radial speed equals normal speed. Differentiating its zero trace gives outgoing boundary data -gQ. The exact Gaunt selection for output zero gives (-1)^(j+1)/scriptH_j; output one gives the two-neighbor expression in P2 29–30. The e^(-2ia) factor is one here. These formulas follow from the complete source; they are not finite-mode forward approximations.

I checked the finite-product proof in P3, including the discarded finite-polynomial tail. For J=j(j+1), S_s=s(s-1)(s+1)/3, its combined error majorant is

P(s)=s²(s-1)²(s²+8s+25)/18.

Its exponential generating sum is exactly lambda² e^lambda(lambda⁴+21lambda³+135lambda²+258lambda+90)/18. Division by J²=4a²lambda² cancels the small-lambda denominator. The first correction is A(lambda)=lambda/2+i lambda²/6. Consequently the stated error is uniform down to positive small integer degrees; j=0 is handled exactly. The reciprocal identity and its threshold in P3 44–51 are valid finite estimates, with constants independent of a.

All four weighted neighbor moments in P3 70–73 are correct. In particular the SIGNED cubic moment is 4lambda/a²+1/a³. It is essential that this moment, rather than a sum of absolute cubic deviations, is used. The fourth-order exponential remainder and the first two derivatives of e^(-ix)A(x) on the bounded neighbor interval give a genuine uniform O(a^-2) error in the weighted reciprocal. This uses no derivative of an unexplained remainder. Nearest-integer rounding gives exactly the stated O(a^-1/2) degree-parameter error.

For signed real controls the limiting columns are therefore

(e^(-i lambda),3(2i+lambda)e^(-i lambda)).

Writing w=v-6iu yields z2=-Re(w)/(3pi), z0=Re(u)+z2, z1=Im(w)/(3pi)-3Im(u)/2, z3=Im(w)/(3pi)-Im(u)/2. Substitution checks all four real equations. The u-part bound sqrt((1+4/pi)²+(2+4/pi)²)<4 and the v-part bound 2sqrt(2)/(3pi)<1 imply the claimed inverse norm bound from |u|+|v| to real l1. Uniform matrix convergence then gives the finite Neumann bound 8. For the ACTUAL residual, a times the Newton right side tends to (0,-3pi), yielding a z_N -> (1,0,1,0), hence ||z_N||_1<=3/a. The inverse and source displacement are established, not inferred from ordinary forward uniqueness.

### 3. Complete Taylor fields and quadratic gain

The recursion for W_m has no omitted Taylor factorial: W_m is homogeneous of degree m, not the m-th derivative itself. The exact sphere radial derivatives of U0/Q through order four are those in P2 92–95. In particular the fourth multiplier is 4/a-(8l(l+1)+24)/a³. Substitution into the m=2 recursion gives

W2(a)=g T_a(gQ)+g²Q/a=i g²Q+g S_a(gQ).

The curvature term cancels with the real -1/a part of T_a; its outgoing imaginary part remains. The leading farfield is -i times the first derivative with speed g².

The two exact scriptH neighbor recurrences and their common denominator D give the identity (2.1). Their O(j/a) numerator terms cancel. The denominator estimate follows from |scriptH_l|>=1, proved by the positive squared-Hankel polynomial, and gives the finite C_B for lambda<=36. The selected quadratic degrees lie in this interval. The endpoint j=0 is the exact 3(scriptH_1^-2-1) expression.

The factorial Gaunt formula in PROOF 93 has the correct normalization, triangle/parity restrictions, positivity, sum one, and detailed balance. In particular multiplication by P_j has norm at most one on sup_l |v_l|/(2l+1). Transposing the polynomial multipliers and the diagonal S_a against a fixed low output is legitimate: these reversed paths are finite even though Q is infinite. The source pairing costs 1/a, S_a costs Lambda E/a, and the outgoing low factor costs at most a. The remainder in D²G_l is at most 2(2l+1)Lambda E Z²/a. Combining outputs 1 and 3 times 0 gives the factor 12Lambda E in D²; dividing by two gives C2=R2+C_B+6Lambda E for W2. There is no missing factor two.

For orders three and four only the low-output reverse paths, not the physical fields, are confined to l<=1+mJ. On this band 1+l/a<6. The ODE bounds imply the multiplier bound 48^q q!, and the recursion yields R_m=2^(m-1)48^m. Thus the scaled low-output bounds 7aR3 Z³ and 7aR4 Z⁴ are valid.

### 4. Uniform full-source bounds and bilateral series

The weighted plane norm in P2 is finite uniformly in a: below 8a the exact plane Parseval identity pays the weight by e⁴9^(2s)<81*9^(2s); above 8a the elementary integral bound on j_l and l!>=(l/e)^l give e^(sigma l)|j_l(a)|<=(1/2)^l. The displayed rational sum S_s bounds the entire tail. It is not an assumed cutoff.

In the orthonormal Legendre basis the Gaunt multiplication matrix is nonnegative with unweighted operator norm at most one. Its weight ratio on |l-m|<=j is at most e^(sigma j)(1+j/a)^s. Entrywise positive domination proves the claimed weighted norm estimate, hence M_s=3*5^s suffices for J<=4sqrt(a).

The squared-Hankel ODE in P4 has the correct +4l(l+1)M/x³ coefficient. Its coefficient recursion gives positive c_j and top coefficient ((2l-1)!!)². This proves both denominator bounds and monotonicity needed in P2. The derivative recurrence h_l'=h_(l-1)-(l+1)h_l/r and the radial ODE give D_t=8^t t!. The factorial/binomial induction has ample margin; its leading first-coefficient sum divided by D_(t+2) is bounded by 2/[3(t+2)], with the second-coefficient sum smaller. Thus no a-dependent constant is concealed in this bound.

For |r-a|<=1/8, the ratio of each positive squared-Hankel monomial is bounded by (a/r)^(2l+2). This gives exp(sigma0(l+1)), where sigma0=log(a/(a-1/8))<sigma=1/(4a). The strict inequality supplies a bilateral analytic collar BEFORE evaluating any negative displacement. The complete recursively defined f_m are controlled by the displayed finite B and C recursion; only m+s<=7 is needed. The known outgoing part of U0 is -E_a p(a), so its source term in that recursion is paid by P_(s+j). The comparisons are explicit series with singularities inside the material, not a continuation assertion about an unknown physical field through a solid.

### 5. Variable-radius remainder and full current-domain correction

Taylor expansion through total degree four cancels exactly by the recursion. The remaining integral in P2 151–152 has power q=5-m and denominator (q-1)!, giving 1/q! after integration. For graph evaluation, the radial fundamental theorem followed by Minkowski bounds the varying radius by fixed-collar norms. Applying the same argument to angular derivatives and retaining the chain term uses ||grad_S g||/a<=16Z<=2. D_q, D_(q+1), D_(q+2) suffice; E_q=8(D_q+D_(q+1)+D_(q+2)) is conservative. The incident term has the stated sqrt(4pi)(q+5) bound. Differentiating g^q accounts for 16q. These checks justify the exact finite C_* and its independence of a, rather than a generic smooth-dependence constant.

The graph metric gives the bound 3a C_* Z⁵ for the sum of boundary L2 and tangential-gradient L2 norms. The same whole graph satisfies area<=16pi a², R<=2a, and beta=y.nu>=a/4. Both poles are smooth sphere points; no meridian chart singularity is suppressed.

For the actual outgoing correction, direct differentiation of the P4 current gives div J=|partial_r e-i e|²+|grad e-e_r partial_r e|². The outgoing infinity flux vanishes; the inner normal of the fluid is -nu. This gives the stated sign of the boundary inequality. Young's/quadratic estimate gives (2), including the complex Dirichlet term. With the above geometric constants, ||partial_nu e||<=72a C_*Z⁵ is conservative. Green's formula retains both boundary data and normal data. Cauchy–Schwarz with the full area gives ||F_e||<=600pi a² C_*Z⁵; extraction of the two Legendre coefficients and the scaled row is bounded by 1000 C_*a³Z⁵.

The comparison field exists on the ENTIRE true exterior and has the original plane plus outgoing terms. Adding this current-domain correction closes its complete wall trace. Exterior uniqueness now identifies it with the actual field. That uniqueness is used for physical identification, not substituted for the real shape-control inverse.

### 6. Continuity, Brouwer, and all complex/all-m output

The radial cutoff diffeomorphism is invertible for small Z and fixed a, equal to the identity near the origin and a fixed outer sphere. Pullback gives continuous uniformly elliptic coefficients and the unchanged full outgoing DtN and original plane load. Standard smooth sound-soft exterior wellposedness, or the stated Fredholm/injectivity argument, provides continuity of the actual finite output. Its constants are not used to pay a nonlinear radius. The mass-coefficient notation in PROOF 64 is compressed; the ordinary Jacobian determinant and the explicitly written inverse-metric coefficient are the usual pullback, and this presentation issue is not a carrying gap.

On ||z-z_N||_1<=1/a we have Z<=4/a. The nonlinear bound becomes at most

[16C2+448R3+1792R4+1024000C_*]/a².

The quartic term actually has an additional 1/a, so its displayed weakening for a>=1 is valid. Multiplication by the inverse bound 8 and a single finite lower threshold on a gives the claimed self-map. Brouwer applies to the real closed l1 ball. The fixed point solves both complex components, hence H0=H1=0. Rotational invariance of both materials AND the fixed incident plane, together with full forward uniqueness, makes all m!=0 coefficients vanish in the d-adapted frame. The degree projection is rotation invariant, so this is exactly the full Pi_1 assertion, not just a selected real zonal scalar.

The asymptotic, source, analytic, geometric, and Brouwer thresholds are all finite and independent of sufficiently large a. Taking their maximum proves the statement for every sufficiently large n, despite the proof subsequently fixing one n for compactness.

### 7. Fixed-family geometry, normal control, and quantifiers

For fixed a the four selected Legendre degrees are fixed and distinct. The parameter ball maps continuously into smooth radial embeddings; every derivative has a finite common bound. The cutoff radial derivative is positive, yielding an ambient diffeomorphism and therefore ball-like materials, connected complete walls, and connected own exteriors. The family is defined on the entire coefficient ball independently of solving G=0.

The P2 normal-chord bound also checks directly. For two directions separated by theta, expand g along their shorter great-circle segment, with remainder bounded by G2 theta²/2. In the radial normal pairing, the other terms are bounded by (a+Z)(1-cos theta), G1 theta²/2, and G1²theta²/(a-Z). Use theta²<=pi²(1-cos theta)/2 and chord²>=2(a-Z)²(1-cos theta). The resulting denominator is exactly that displayed in P2 21. The nearest-point normal-chord argument gives the positive reach lower bound. This is a reconstruction of the asserted estimate, not an extra geometric assumption or a replacement carrying lemma.

The two Hessian eigenvalues are mu P_j'-j(j+1)P_j and -mu P_j'. With |P_j'|<=j(j+1)/2 they remain bounded at both poles. Thus the all-order smooth and reach statements apply to whole boundaries. The radial gap pi-Z>=pi/2 also implies the claimed Hausdorff separation. For the fixed witness ball its radial coordinates lie between a+3pi/8 and a+5pi/8. If Z<=pi/4, its margins from the inner material and outer boundary are at least pi/8 and 3pi/8. Restoring scale divides all lengths by k and rotates the witness center to d. Original source, normals, and surface measures have not been replaced by freely chosen data.

## Four separate assessment axes

1. **Correctness:** the complete immutable finite-Pi_1 statement is supported by the packet proof. First gap NONE. No assertion that the theorem is false, and no incomplete carrying dependency found. The independent calculations above check the packet inequalities; they are not an author-side repair or a stronger theorem.
2. **Targeted novelty:** relative to the actual supplied predecessor text, P3 establishes a linear/source-specific step and explicitly leaves nonlinear closure open; P2 establishes a nonlinear budget conditional on the inverse/source step; P4 supplies standard full-forward estimates. The assembly closes those displayed interfaces in a protected fixed family. I did not read the originals, A003, C033, C095, any whole corpus, or public literature; no historical priority or broader novelty finding is justified.
3. **Actual finite state gain:** exact complex degrees zero and one are matched by two distinct strictly nested lawful obstacles in one once-fixed compact family, with the actual original incident plane and complete physical fields. This is an existence result with a finite analytic threshold, not a numerical geometry or finite forward solve.
4. **Terminal contribution:** this completes only the stated finite feasibility theorem. Full CB/SC, complete-data equality, higher output feasibility in the same family, and a controlled complete residual remain unresolved. Root acceptance, a second independent review, service verification, and archiving are separate processes not performed here.

## Reproduction and runtime boundary

Read exactly the nine files and line ranges in READ_SCOPE.json; check their hashes in BINDING.json; reconstruct the equations above in the order source, exact derivative, uniform inverse, quadratic cancellation, complete remainder, current-domain repair, Brouwer, fixed geometry. Only standard smooth sound-soft exterior wellposedness/uniqueness, spherical/Legendre identities, elementary estimates, and finite-dimensional Brouwer are used in their stated settings. No unpublished external theorem or unprovided source is a carrying premise.

No floating-point scattering, numerical scan, optimization, new mathematical search, or computational proof was performed. The filesystem commands only read, hash, and save the audit. The initial directory probe returned exit code 1 with no diagnostic because the assigned output directory did not yet exist; later Test-Path returned False. It was then created within the authorized directory. No denied service was called or retried. See OPERATION_LOG.json for exact observed command metadata.

The operational quota update was received after all packet reading and the mathematical reconstruction. It supplied no correctness opinion and did not shorten the read scope. All owned requests have returned; no authors, reviewers, services, or descendants are pending. No source or packet bytes were edited. This INITIAL_REPORT is frozen on first save; its exact saved bytes are bound by the accompanying checksums.
