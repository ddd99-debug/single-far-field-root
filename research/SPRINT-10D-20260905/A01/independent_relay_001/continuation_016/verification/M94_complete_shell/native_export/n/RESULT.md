# Verification of complete scoped candidate M94

Terminal verdict: **PROVED**, restricted to the submitted exact scoped claims.
Verification JSON verdict: **correct**.

Run: `20260910T114756Z_14f6466eda6f`.
RH_MODE=AUDIT_RH. Allowed visibility: the complete current user packet, the two explicitly supplied accompanying certificate artifact paths, public primary literature, and fresh verifier work. Requested mathematical configuration: gpt-6-astra / ultra; effective backend identity UNVERIFIED. No new Lean or formalization claim is made.

## Statement and hypotheses

This audit covers every supplied exact statement and proof section: the first physical mismatch and auxiliary-shell package; the sharper T1/T2 volume theorem; the full all-degree linear existence and uniqueness theorem; all nonlinear reductions and the explicitly changed-illumination scalar repair; and the independent second-order conditional probe.

The original physical hypotheses retain fixed k>0, unit direction d, coefficient-one plane incidence, the same full complex far-field normalization, bounded smooth one-sided obstacles, and connected individual exteriors. Obstacle and boundary connectedness are not assumed. The filled mismatch is the specified component of G_j minus closure(E), including any filled common-exterior cavity. T1 allows any nonempty bounded open Q and assumes two independent real weak H1_0(Q) eigenfunctions at k^2. Deformation implications retain their differentiability, smooth trace, real height, auxiliary incident path, and outgoing-field hypotheses. No auxiliary incident field is identified with the original plane wave.

## Evidence and dependency checks

Thirty-eight ordered statement/subproof records and four source-scope records contain no critical error or gap. The order below follows the supplied proof; parallel helper logs preserve their actual append chronology. The root independently reconstructed the dependencies and assessed the exact assertions rather than accepting a helper verdict as evidence.

The unchanged `certify_linear.py` was copied to `linear_audit/results/relay001/continuation_016_all_mode/`, with the matching `linear_audit/logs/relay001/continuation_016_all_mode/` output hierarchy. It ran using only the permitted installed interpreter and returned exit code 0. The new 125,293-byte JSON is byte-identical to the supplied author artifact, including interpreter metadata. Certificate SHA-256: `e96c7d1184a31b4c7c5fe6018558dd276548a58e64f015a4a74860be6205ea37`. Source SHA-256: `cf7b7c7916e1dafd6f2ce98f1df48f251573b750fd49a5b84f49c23362bfbcd5`.

The certificate audit checked fixed-point outward rounding, complex division, Taylor remainder indices, exact root substitutions, all finite divisors and LU pivots, inverse norm bounds, and rational tail comparisons. The analytic audit separately checked the complete infinite operator, both couplings between finite and infinite blocks, the two infinity conditions recovering degrees zero and one, rapidity, smooth outgoing reconstruction, and pole division. No finite residual replaces an infinite estimate.

External theorem searches were performed through arXiv theorem search first. Their returned statements did not exactly match the cited dependencies, so primary text was then retrieved. [Colton, Theorem 3.1, printed pp.79–80](https://library.slmath.org/books/Book47/files/colton.pdf) supports the exterior-of-ball Rellich step; continuation is restricted to the connected component E. [Levitin–Mangoubi–Polterovich, Theorem 5.1.2 and Remark 5.1.14](https://michaellevitin.net/Book/TSG230529.pdf) support Faber–Krahn and its equality implication modulo measure zero for the variational Dirichlet problem. The same primary text's Theorem 5.1.20 and Remark 5.1.21 corroborate the two-ball constant and connected nonattainment. Complete relevant printed pp.151–162 were read; p.159 was also rendered and inspected. Downloaded book SHA-256 matches the supplied `b96684a73839c4a25f03f360213f64f88208ce95220cce243c51720e0993bf00`.

## Scope limitations

The abstract volume equality example is not a physical scattering pair and establishes no physical optimality. The earlier all-mode checkpoint is superseded only for the linear arrow by the later complete theorem. The actual quadratic QTAIL condition, the remaining coupled second-order block, nonlinear integration and continuation to epsilon=1 are not established. The analytic auxiliary counterexample does not decide the actual quadratic source. The entire J repair solves only the scalar block on the explicitly altered auxiliary interpolation. The two second-order conventions agree under Z=2V and R_l=-P_l^1.

Exploratory Decimal tables were not independently rerun in this verifier run. They remain DIAGNOSTIC_ONLY and are excluded from exact proof dependencies, interval certification, infinite-growth conclusions and physical equality. No original uniqueness theorem or physical counterpair is accepted. No branch, canonical control state, frozen author output, Device B, environment or package was changed.

## First unproved original-target implication

The necessary constraints on all filled mismatches rule out every distinct original-class equal-far-field pair.

That implication remains unproved. There is no detected false or unsupported line within the accepted scoped proof. The original endpoint is not a declared completed claim of this packet.

## Reproducibility

From this verification workspace, run the unchanged copied source with the permitted interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260910T114756Z_14f6466eda6f/linear_audit/results/relay001/continuation_016_all_mode/certify_linear.py'
```

The output stays under this run's verifier-owned `linear_audit/logs/` hierarchy. Original execution output is preserved in `linear_audit/logs/certificate_stdout.txt`; comparison fields are in `linear_audit/comparison.json`. `STATEMENT_CHECKS_ORDERED.json`, `REFERENCE_CHECKS.json`, the two sub-audit files, and the run memory channels contain the detailed reasoning. `CHECKSUMS.sha256` binds all produced run files except itself. The final JSON is written through the native `write_verification_output` tool.

## Sequential checks

### 1. continuation_016/PROOF.md: Definitions and foundations

- Same prescribed positive k, unit d, coefficient-one incidence and common complex far-field normalization are retained.
- Rellich is applied outside a containing ball; analytic continuation extends equality only through E.
- Smooth original boundaries supply continuous zero extension and local H1; no trace theorem is imported on mismatch boundaries.

Dependencies: Colton Theorem 3.1 (reference checked separately); Interior Helmholtz analyticity; Smooth-boundary Dirichlet regularity and Sobolev chain rule.

Finding: no critical error or gap.

### 2. continuation_016/PROOF.md: Lemma 1

- Any nontrivial real dependence of Re U and Im U is Im(zU)=0 with z nonzero.
- This real Helmholtz solution is analytic and vanishes throughout connected G.
- Choose radii r tending to infinity with arg(zc)+kr=pi/2 modulo 2pi. The O(1/r) error cannot cancel |zc|.
- A fixed finite regular spherical standing-wave sum is O(1/r), so the stated auxiliary extension is valid.

Finding: no critical error or gap.

### 3. continuation_016/PROOF.md: Lemma 2

- Exterior Rellich plus continuation gives U1=U2 on E.
- A small ball avoiding both original boundaries cannot cross the boundary of an exterior component; hence partial E lies in their union.
- Zero extensions Vj are continuous and locally H1; equality from E forces zero on its boundary, and hence on partial Cj and partial Q.
- Q is bounded and open; its component boundary lies in partial Cj.
- Each closed epsilon superlevel of |Vj| in Q is compactly contained in Q. Radial Lipschitz truncations are compactly supported H1 functions, hence H1_0; the chain rule and zero-level gradient property give H1 convergence.
- The weak PDE extends by density from compact tests to H1_0. Lemma 1 makes the two real components independent.
- Distinct regular-open obstacles have a nonempty D_other minus closure(Dj), which lies in Cj. No replacement of Q by a difference set is used.

Finding: no critical error or gap.

### 4. continuation_016/PROOF.md: Proposition 3

- Real eigenfunctions may be L2 orthonormalized; zero extension preserves H1 energy.
- Unitary Fourier transform gives mass m and second moment mk^2 for g.
- Bessel inequality gives cap |Q|/(2pi)^3 pointwise.
- The pointwise product (|xi|^2-R^2)(g-c1_B) is nonnegative, so the capped ball minimizes the second moment.
- R^3=6pi^2m/|Q| and k^2>=3R^2/5 give the stated constant, including m=2.

Finding: no critical error or gap.

### 5. continuation_016/PROOF.md: Lemma 4

- The displayed radial terms solve the dimensionless Helmholtz ODE.
- The sine addition identity gives U0-j0=s0 exactly.
- U0 vanishes at a and a+pi; s0 is outgoing on both full ball exteriors.
- The far-field coefficient includes the physical 1/k scaling. The central singularity stays inside both balls.
- The sole substituted terminal input is explicitly labeled auxiliary j0 illumination.

Finding: no critical error or gap.

### 6. continuation_016/PROOF.md: Proposition 5

- On the pi-width radial interval, l=0 eigenvalues are 1,4,...; l>=1 first radial eigenvalue is at least 1+2/b^2.
- Consequently the shell eigenvalue 1 is simple and its second eigenvalue has the stated strict gap.
- A C1-small shell diffeomorphism bounds Rayleigh quotients below by (1-delta)^3/(1+delta)^5; min-max preserves a gap above k^2.
- Close separate normal graphs remain nested and admit such a map.
- Equal auxiliary-data fields with nonzero real epsilon would restrict to the shell as two independent real Dirichlet eigenfunctions, contradicting lambda2>k^2.

Finding: no critical error or gap.

### 7. continuation_016/PROOF.md: Proposition 6

- Differentiating the two radial zero traces produces the displayed opposite signs at a,b.
- For l>=1 the imaginary part after multiplication by exp(ia) has zero endpoint values and no eigenvalue 1, hence is zero throughout the shell.
- Resolving the independent j_l,y_l radial solutions gives c_l=-i exp(-ia) beta_l and the two height formulas.
- At a=pi/2, even degrees have alpha_l=0 and |beta_l|=2l+1.
- The negative-y recurrence yields |y_(l+1)|>=(l/a)|y_l|, starting from |y2|=3/a^2, and hence the factorial lower bound for inner heights.
- Distribution coefficients grow at most polynomially; polynomial changes of Legendre normalization do not absorb factorial growth.
- For even l, c_l=-B_l; the corresponding far-field Legendre coefficients fail the L2 sum.

Finding: no critical error or gap.

### 8. continuation_016/PROOF.md: Lemma 7

- Outgoing h_l has no positive real zero by the real Wronskian.
- Equal plane-wave far fields equate j_l/h_l for l=0,1, whose incident coefficients are nonzero.
- The exact h0,h1 formulas give first exp(-2ix), then (x-i)/(x+i).
- Cross multiplication makes the latter ratio injective for positive radii. A common translated center only introduces the same nonzero incident phase.

Finding: no critical error or gap.

### 9. continuation_016/PROOF.md: Lemma 8

- The derivative of entire j0 gives the stated entire degree-one auxiliary field including the removable origin.
- The first two positive roots lie on the claimed tangent branches; their separation is between pi and 2pi, and j1'=cos r is nonzero there.
- r j1 has one sign inside the shell; its ground-state identity gives the first l=1 radial eigenvalue 1.
- Increasing the angular potential excludes l>=2 at energy 1. The first two l=0 eigenvalues straddle 1.
- The angular l=1 eigenspace has real dimension three, and the e1/e2 axes show nonconstant complex phase.
- Both balls have exactly zero auxiliary scattered field; the field is not the prescribed plane wave.

Finding: no critical error or gap.

### 10. continuation_016/PROOF.md: Construction attempt 9, (T),(C),(S),(L),(M),(R),(REC)

- Shape differentiation gives W=-j1' rho exp(i phi)H at each base wall; reality pairs m=0 and m=2 by conjugation.
- All plane forcing is m=0, whereas -I0 is m=1 and has zero base-wall trace.
- The Legendre ODE and telescoping derivative identity give (L), with parity preserved.
- Substitution and rapid trace coefficients give (M) at every j and both radii; e0=e1=0.
- The difference between normalized degree j and degree j+2 has coefficient (j+3)(j+4)/(2j+5) and the phase shown in (REC).
- Smooth order-two amplitudes vanish as rho^2; division by rho reconstructs smooth real m=+-1 wall heights.
- Finite hard-cutoff/free-tail diagnostics are not used as existence or nonexistence evidence. The earlier checkpoint is historical and superseded only by the later supplied all-mode theorem.

Finding: no critical error or gap.

### 11. continuation_016/PROOF.md: Special functions and reproducibility

- The j power series solves the radial ODE with the correct leading coefficient; y recurrence and finite h expression agree at l=0,1.
- The Wronskian is 1/r^2; h is outgoing.
- Rodrigues integration gives integral exp(irt)P_l=2i^l j_l, fixing the plane-wave phases.
- Decimal observations remain outside the exact mathematical claims and are not interval certificates.

Finding: no critical error or gap.

### 12. mismatch_volume_sharpening/PROOF.md: Section 1 spectral input

- The variational lambda1 uses exactly H1_0 defined by Cc-infinity closure.
- Primary Theorem 5.1.2 and Remark 5.1.14 match the inequality and rough-domain null-set equality implication.
- For a compactly supported test, a regular superlevel of a bump gives a smooth relatively compact open S; its compact smooth boundary has finitely many components.
- Applying smooth FK to each component with volume at most |O| proves the uniform bound; H1_0 density extends it to arbitrary bounded open O.
- The positive ball eigenfunction sin(pi r/a)/r, with its removable central value, and the ground-state identity give lambda1(Ba)=pi^2/a^2.
- A normalized minimizing sequence extended into a containing ball is compact in L2; the closed zero-extension image gives a minimizer, positive inside connected O.

Finding: no critical error or gap.

### 13. mismatch_volume_sharpening/PROOF.md: Section 2 Sobolev zero sets

- The gradient difference for absolute value is controlled using sign convergence away from f=0 and grad f=0 almost everywhere on that level.
- This proves H1 continuity of absolute value, positive/negative parts and min, and preservation of H1_0.
- For nonnegative continuous-inside v, b_n=min(v,(phi_n)+) converges in H1 and is supported in supp phi_n.
- The epsilon truncations have compact support in supp phi_n intersect {v>=epsilon}, contained in O={v>0}.
- Mollification inside O and successive epsilon/n limits prove v|O in H1_0(O) without a boundary trace or component-count hypothesis.

Finding: no critical error or gap.

### 14. mismatch_volume_sharpening/PROOF.md: Section 3 T1

- Integration is a bounded real functional on the two-dimensional real eigenspace, so a nonzero mean-zero w exists.
- It has both signs; interior regularity makes O+ and O- nonempty open sets.
- Section 2 puts the two sign restrictions in H1_0 of their sign sets; they are also legitimate tests for w on Q.
- The two tests give Rayleigh quotient k^2 separately on O+ and O-.
- FK gives each sign volume at least 4pi^4/(3k^3); disjointness yields |Q|>=8pi^4/(3k^3).
- Two disjoint pi/k balls supply equality through independent first eigenfunctions, solely in the abstract interior spectral class.

Finding: no critical error or gap.

### 15. mismatch_volume_sharpening/PROOF.md: Section 4 physical applicability

- The physical equality-on-E, independence, component topology and continuous H1 zero extension are rederived, not inferred from an author verdict.
- Partial Q is contained in partial G_j union partial E, where Vj vanishes.
- Compact epsilon superlevels and radial truncation give complex H1_0(Q), hence two real weak independent eigenfunctions.
- Distinctness supplies a nonempty filled component via regular openness.
- Every assumption of T1 is met for actual Q; no regularity is imposed on its boundary and bounded common-exterior cavities are retained.

Finding: no critical error or gap.

### 16. mismatch_volume_sharpening/PROOF.md: Section 5 T2 strictness

- The physical w is continuous up to partial Q and zero there. Each selected positive or negative component has zero boundary values.
- Compact-superlevel truncation gives H1_0 on each selected component; FK gives volume at least Vk to each.
- If |Q|=2Vk, the two components exhaust Q in measure and each saturates FK.
- The verified equality implication identifies each component with an equal ball only modulo null sets.
- The ball interiors are disjoint. Openness forces Q into their closed union, then into the union of open interiors; a tangency point has no neighborhood in the closed union.
- Connected Q meets both ball interiors, a contradiction. This proves strictness without upgrading a null-set equality to literal equality.

Finding: no critical error or gap.

### 17. mismatch_volume_sharpening/PROOF.md: Section 6 and SOURCES_AND_SCOPE

- The constant ratio (2pi^2/9)(5/3)^(3/2) is greater than one.
- Min-max and the independently verified Krahn-Szego theorem corroborate the non-strict constant and connected nonattainment but are not needed for the two-sign proof.
- The freshly downloaded primary PDF hash matches the supplied b96684... receipt; relevant complete pp.151–162 were read, and p.159 rendered.
- Historical author provenance is not independently promoted to mathematical evidence.
- No physical optimality, uniform positive excess, symmetric-difference bound or original uniqueness conclusion is inferred.

Finding: no critical error or gap.

### 18. all_mode PROOF.md — Definitions

- The explicit j-series has leading term r^l/(2l+1)!! and adjacent terms -r^2/[2m(2l+2m+1)]; direct substitution verifies its radial ODE.
- The y recurrence and two initial terms agree with the finite outgoing Hankel polynomial H. The Wronskian normalization propagates to every l through the degree recurrence and is 1/r^2, excluding positive real zeros of h_l.
- Rodrigues integration by parts gives the stated plane-wave coefficients (2l+1)i^l j_l, with smooth convergence from the factorial series bounds.
- The root branches identify the first two positive j1 zeros; differentiation of j1=(sin r-r cos r)/r^2 at a root gives A_r=cos r, which is nonzero.
- The entire auxiliary seed is exactly -k^-1(partial_e1+i partial_e2)j0(k|x|); its zero walls and illumination scope are correct.

Finding: no critical error or gap.

### 19. all_mode PROOF.md — Lemma 1

- Taylor differentiation with dimensionless radial height gives W=-A_r q H at both walls. Derivative far-field equality and outgoing uniqueness justify a common scattered derivative under the stated differentiability hypotheses.
- Real H pairs the m=-1,+1 Fourier amplitudes. Multiplication by rho exp(i phi) yields W2=conjugate(W0), with no conjugate phase missing.
- The identity t P_l'=lP_l+sum_(j<=l-2,same parity)(2j+1)P_j and Legendre ODE give L including its factors and signs. Checks at l=2 and l=3 agree, and telescoping proves all degrees.
- Substitution into the conjugated plane-wave expansion yields M at every j including 0,1. Rapidity controls all polynomial coefficient factors and sum exchanges.
- Degree-j minus degree-(j+2) equations divided by 2j+1 give REC. The coefficient of e_(j+2) is (j+3)(j+4)/(2j+5); the forcing is (-i)^j(2j+3)j_(j+1)/r.

Finding: no critical error or gap.

### 20. all_mode PROOF.md — Lemma 2

- For z=r h_l, differentiating |z|^2 three times gives K'''+4(1-L/r^2)K'+4LK/r^3=0.
- The finite formula H implies an even polynomial in 1/r for K with constant coefficient 1. Comparing coefficients yields A_(m+1)=(2m+1)[L-m(m+1)]A_m/[2(m+1)].
- This recurrence gives HP and the top term D_l^2 r^(-2l). All coefficients are positive.
- The descending term ratio equals 2m r^2/[(2m-1)(l+m)(l-m+1)] and is bounded by 2r^2/[(l+1)(l-m+1)]. Summing its factorial majorant and taking square roots proves HB for every stated l,r.
- Absolute summation of the regular series proves JB. For r<=8,l>=128 its exponential factor is below 2, giving E. The ratio 64/[(2l+1)(2l+3)] is exact, decreasing, and below 1/1000.

Finding: no critical error or gap.

### 21. all_mode PROOF.md — Lemma 3

- Subtracting b_j times the inner M equation from the outer equation cancels conjugate(c_j). The regular forcing difference is j_j(b)-b_j j_j(a)=h_j(a)delta_j/2, yielding B with g_j=(-i)^j h_j(a)delta_j/4.
- Writing B as T_(j+2)-b_j S_(j+2)=kappa_j delta_j x_j+g_j, its difference with degree j+2 has left side delta_(j+2)x_(j+2)+d_j S_(j+2). This proves the displayed p_j,t_j,f_j and S exactly.
- Taking the difference of S at j and j+2 produces A with the stated lower, diagonal and upper entries and right side.
- For a rapid solution of A, Y_j tends to zero because p_j,t_j are bounded and f_j is rapid. Telescoping Y_j-Y_(j+2)=x_(j+2) to infinity recovers S.
- The B residual is constant along each parity. Its limit is zero because q_j decays geometrically, x is rapid, g_j tends to zero, and both weighted tail sums tend to zero. Thus B also holds at j=0 and j=1; no low-degree compatibility is lost.
- C reconstructs the unique c_j from the inner M equation; B gives the outer equation. The finite certificate and analytic tail together establish that every required d_j is nonzero.

Finding: no critical error or gap.

### 22. all_mode PROOF.md — Lemma 4

- Applying HB to all four factors gives |q_(j+2)/q_j| <= (a/b)^2 exp(b^2/(j+3)+a^2/(j+1)). The certified root bounds imply a/b<3/5 and exponent<64/130+81/512<2/3.
- The Taylor-geometric bound exp(2/3)<2 gives ratio<18/25<3/4, hence |d_j|>|q_j|/4 for every j>=128.
- Writing q_j=h_j(b)/h_j(a) and using j=(h+bar h)/2 gives |delta_j|/|q_j|<=2(|j_j(a)|/|h_j(a)|+|j_j(b)|/|h_j(b)|)<=4E_j.
- Since kappa_j<=j/4, these bounds imply |p_j|<=4jE_j. Combining the q-ratio estimate with kappa_(j+2)+1<=(j+6)/4 gives the stated bound for t_j.
- The forcing satisfies |g_j|/|q_j| <= (|j_j(a)|+|h_j(a)||j_j(b)|/|h_j(b)|)/2. JB/HB bound this by C16^j/(2j+1)!!, using b^2/a<16. The same shifted estimate and the d_j lower bound prove rapidity of f and F.
- For n>=130, the sum of moduli of the three entries of A-I is bounded by 32(n+6)E_(n-2). Converting to the complex coefficient l1 norm costs at most 2; the largest bound is at n=130 and is <=8704E128<10^5E128.
- The only head-to-tail entries omitted from A0 are t128 and t129. The tail-to-head entries are -p128 and -p129 in rows 130,131 and were included in the tail row bound. Thus the full infinite operator A-A0, including both boundary directions, has the claimed norm.
- The exact rational certificate establishes 10^5E128<10^-100. No finite-degree sample substitutes for the all-degree tail estimate.

Finding: no critical error or gap.

### 23. all_mode PROOF.md — Lemma 5 and certify_linear.py

- The inspected source matches the complete supplied Python listing. Copied source SHA256: cf7b7c7916e1dafd6f2ce98f1df48f251573b750fd49a5b84f49c23362bfbcd5.
- All interval endpoints are integer multiples of 10^-110. Addition/negation are exact. Min/max endpoint products with integer floor/ceiling enclose multiplication for all signs. Division reduces negative denominators by simultaneous sign change and uses all four endpoint quotients; it rejects intervals containing zero.
- Complex rectangular arithmetic is inclusion monotone. Repeated-variable dependency only widens bounds. The component-square lower bound may be conservative but positivity is explicitly checked before every reciprocal, so no unsafe division is made.
- sincos retains sin degrees through 361 and cos through 360. Its remainder denominators 362*363 and 361*362 are the correct first omitted ratios; subsequent absolute ratios are below 1/2 on |r|<=8. The Bessel series analogous ratio is 64/[362(2l+363)]. Twice the first omitted term is a rigorous bound.
- Root endpoint intervals have opposite strict signs. Their actual endpoints lie in (pi,3pi/2) and (2pi,5pi/2); tan r-r is strictly increasing there. On all earlier positive branches tan r-r has no additional positive root before the appropriate branch. The two intervals isolate exactly the required roots.
- Setting j1(a)=j1(b)=0 is legitimate because the computation concerns those exactly isolated roots; all remaining root dependence remains enclosed.
- Every d_j for j=0..131 is used as a tested nonzero complex divisor. The two parity blocks are precisely the finite principal matrix on degrees 2..129.
- The interval LU recursion matches LDU elimination of the exact tridiagonal matrix. Every pivot, including the last, is tested nonzero. Forward bounds Y_i and backward bounds X_i use the submultiplicative complex l1 norm and enclose the sup-norm inverse bound for arbitrary right sides.
- The computed common upper bound is 12.908959638034096..., below 13 and therefore below the asserted 10^6. Infinite-tail rational comparisons in the source are exact Fraction comparisons.
- The unchanged script was executed with the permitted installed interpreter in a recreated verifier-owned directory; exit status was zero. Fresh and supplied artifact copies are exactly identical as bytes and JSON, including interpreter metadata: 125293 bytes, SHA256 e96c7d1184a31b4c7c5fe6018558dd276548a58e64f015a4a74860be6205ea37.

Finding: no critical error or gap.

### 24. all_mode PROOF.md — Theorem 6

- The head inverse bound and full operator perturbation estimate give ||A0^-1(A-A0)||<10^-94. Since A=A0(I+K), the explicitly convergent Neumann series gives a bounded inverse on all bounded coefficient sequences.
- The forcing F belongs to that Banach space; there is one bounded solution x. The equation itself bounds x_n by a rapid forcing plus ||x||_infinity times superfactorial coefficient tails, so x has weighted l1 rapidity of every order, not merely pointwise convergence.
- Lemma 3 recovers M at both radii in every degree, including 0,1. In C the modulus of the denominator cancels the desired |h_j(a)| factor; polynomial factors of x, parity tails and regular j_j(a) are rapid, proving R.
- Conversely R gives a bounded solution of A, so the constructed pair (e,c), with e0=e1=0, is unique in the stated forced sector.
- From HP, r^2|h_l(r)|^2 is decreasing for r>=a, giving r|h_l(r)|<=a|h_l(a)|. Radial degree recurrences and HB bound each fixed-order derivative by polynomial factors in l on compact radial intervals. Angular derivative norms are also polynomial in l; R yields smooth convergence to r=a.
- For radiation, r|h_l'-i h_l| is bounded by a polynomial in l times |h_l(a)| uniformly for r>=a, using h_l'=l h_l/r-h_(l+1), HP and the ratio |h_(l+1)(a)|/|h_l(a)|=O(l). Each fixed mode has vanishing Sommerfeld remainder by H, so dominated summation proves the full outgoing condition.
- W2=(1-t^2)psi_r with smooth psi_r follows from the rapidly convergent P_l'' series. M implies W0=(1-t^2)bar psi_r. Thus H_-=-rho bar psi_r/A_r has smooth spherical m=-1 behavior; multiplying by exp(+-i phi) gives smooth Cartesian angular coordinate factors and a real H.
- The constructed W=W0+W2 exp(2i phi)-U0 obeys both linearized zero-wall conditions. Dimensionless height H means physical H/k with fixed k,d. No nonlinear existence or original endpoint is inferred.

Finding: no critical error or gap.

### 25. all_mode/NONLINEAR.md: Proposition 7

- Taylor coefficients with epsilon^2/2 yield Z+2H W_r+H^2 j1''q=-AqK; substitution F=W+U0 gives L=K-2H and (N).
- j1''=-2A/r at both roots, so its term divided by q is real.
- Modes -1 and 3 of 2H F_r are 2hU and 2 conjugate(h)V, giving (N13). The central imaginary part gives (N1) with factor two.
- At the walls u,v have rho^2 factors, h has rho, and V has rho^2. Thus the m=3 numerator has rho^3; (N13) forces the extra rho^3 vanishing in mode -1 too.
- The quotients in modes -2,0,2 after dividing by q are smooth; (N1) ensures reality in the central quotient.

Finding: no critical error or gap.

### 26. all_mode/NONLINEAR.md: Lemma 8

- Im[(r_l+i s_l)h_l]=r_l y_l+s_l j_l; inversion gives (RS) with the printed determinant orientation.
- At l=1, j1 vanishes and -A y1=1/r^2; (COMP1) follows, with free Im a1.
- The ground-state inequality on the consecutive-root shell and strict angular-potential increase prove every D_l nonzero for l>=2.
- For the actual smooth F, the oriented shell flux integral is zero. Its azimuthal average equals A rho g/2; orthogonality selects degree one, proving COMP1 identically.
- Large-degree regular-j lower bounds, Hankel bounds and y/h comparability give |D_l|>=|h_l(a)j_l(b)|/4 eventually.
- Hence |r_l h_l(a)|<=4|g_(a,l)|+16(a/b)^l|g_(b,l)|, a rapid sequence.
- Because r_l,s_l are real, |a_l h_l(a)|^2=(r_l^2+s_l^2)|h_l(a)|^2; rapid outgoing solvability is equivalent exactly to (QTAIL).

Finding: no critical error or gap.

### 27. all_mode/NONLINEAR.md: Lemma 8a

- The differentiated Legendre generating series at s=1/2, less its l=1 term, gives the printed analytic data with only degrees l>=2.
- Degree-one compatibility holds as both its coefficients are zero.
- RS gives a_l=-s^l conjugate(h_l(a))/D_l and hence the exact trace -s^l |h_l(a)|^2/D_l.
- HB/JB upper-bound D and lower-bound h to give factorial growth of the necessary trace; even distributional angular growth is violated.
- These auxiliary data are not asserted to be the actual quadratic source.

Finding: no critical error or gap.

### 28. all_mode/NONLINEAR.md: Actual nonlinear countertest

- The Decimal finite values, precision agreement and tiny residuals are explicitly diagnostic.
- Any finite sequence of large coefficients is compatible with eventual rapidity, so no failure of QTAIL is inferred.
- This verifier did not reproduce the exploratory Decimal tables; they are not dependencies of accepted exact results.

Finding: no critical error or gap.

### 29. all_mode/NONLINEAR.md: Proposition 9

- At the root spheres i tau h1 q=-tau y1 q=-Aq H_rad, with a real radial height.
- Cross products of this radial mode with forced m=0,2 fields or m=+-1 heights have modes 0,2, so cannot change the scalar m=1 source.
- The pure radial product contributes -2tau^2 y1 rho; this is exclusively degree one.
- The Hessian term divided by q remains real. No claim about other homogeneous sectors is made.

Finding: no critical error or gap.

### 30. all_mode/NONLINEAR.md: Proposition 10

- The established forcing double-factorial bound and superfactorial off-diagonal estimates upgrade the bounded solution recurrence to |x_l|<=C K^l/l!.
- Polynomial factors, parity tails in (C), and fixed-order radial derivatives preserve factorial bounds after enlarging K; the outer-wall q_l factors are bounded.
- The elementary complex Legendre bound and Cauchy derivative bounds yield entire finite-exponential-type t functions for u,v,U,V and v/(1-t^2). The wall identity also cancels the factor in u by analytic continuation with conjugated coefficients.
- Products give the same property for g/rho. An entire antiderivative B has derivative bounds |B^(l)|<=C K^l on [-1,1].
- Rodrigues integration by parts bounds the Legendre coefficients of B factorially; differentiating its convergent expansion gives the same coefficients in the R_l expansion of g.
- The determinant lower bound and regular-j lower bound imply |s_l|<=C K1^l, using (2l+1)!!/l!<=(2l+1)2^l.
- Consequently the regular j series defining J converges with all derivatives on bounded spatial sets. The solid-harmonic factor removes the origin, so J is entire Helmholtz.
- The outgoing r_l series is smooth by Lemma 8; r_l y_l+s_l j_l equals the specified scalar data exactly.
- The added epsilon^2(1-epsilon)J/2 preserves both endpoints and first derivative, and gives incident second derivative J. Only the scalar block on this changed auxiliary path is solved.

Finding: no critical error or gap.

### 31. all_mode/NONLINEAR.md: Remaining coupled block and scope

- Differentiating the original telescoped Legendre identity and eliminating t P_l'' gives L13, including coefficient four.
- Multiplication by rho and substitution in N13 yield M13 with degree zero absent because P0'=0.
- The J correction is solely m=1 and leaves this coupled block unchanged.
- Actual QTAIL, coupled-block solvability, nonlinear integration and continuation to the plane-wave endpoint remain unproved and are not asserted.

Finding: no critical error or gap.

### 32. second_order_shell_probe/PROOF.md: Section 1

- The epsilon^2 convention produces V+H W_r+K U0_r+(H^2/2)U0_rr=0; using U0_rr=-2q_i s exp(i phi)/r_i gives the stated G.
- The incident path is affine, so V is outgoing under the family hypotheses.
- Azimuthal averaging of the imaginary part gives Im V1=-Im G1.
- With P_l^1=-sP_l', its norm is N_l=2l(l+1)/(2l+1), and projection gives y_l Re v_l+j_l Im v_l=b_(i,l).
- Conventions agree with the other proof via Z=2V and R_l=-P_l^1; the factors and signs are not contradictory.

Finding: no critical error or gap.

### 33. second_order_shell_probe/PROOF.md: Section 2

- The Wronskian gives y1(r_i)=-1/(r_i^2 q_i) and rank one at l=1.
- The compatibility has exactly the printed oriented r_i^2 q_i weights.
- The ground-state potential comparison excludes a zero D_l in every degree l>=2; no rounded resonant determinant is inverted.

Finding: no critical error or gap.

### 34. second_order_shell_probe/PROOF.md: Section 3

- The current Im(conjugate(W) grad W) is divergence-free for a smooth Helmholtz W on the shell.
- Substituting the real-height trace gives Im(conjugate(W)W_r)=-q_i s Im(exp(-i phi)G).
- b_(i,1)=(3/4) integral s Im G1, so each boundary flux is -8pi q_i b_(i,1)/3.
- The inner boundary normal is minus radial; its orientation proves the printed compatibility for every actual smooth first derivative, without an outgoing or restricted-mode assumption.

Finding: no critical error or gap.

### 35. second_order_shell_probe/PROOF.md: Section 4

- The prescribed H_- is smooth with the required polar behavior for finite E, and for infinite E with the stated smooth convergence.
- The central product H W_r has the exact printed expression; the H^2 term has real central coefficient.
- Projection onto P_l^1 gives the negative sign in b_l.
- For delta=W0-s^2 conjugate(E), the averaged current equals -(4/3)q_i b_(i,1)+integral Im(conjugate(delta)W_r0).
- The finite modal field plus full plane wave still solves Helmholtz on the shell; its m=1 real standing-wave radial factor has zero current.
- The oriented flux identity therefore gives the exact factor-3/4 defect formula.

Finding: no critical error or gap.

### 36. second_order_shell_probe/PROOF.md: Section 5

- Direct real-matrix inversion followed by multiplication by h_a yields Re(v_l h_l(a))=-|h_l(a)|^2 eta_l/D_l.
- Smooth traces have rapid harmonic coefficients up to polynomial normalization, giving the necessary A_l eta_l decay.
- The finite-approximation lower bound follows from the triangle inequality with both certified error terms.
- Weighted Cauchy-Schwarz gives epsilon_(i,l)<=e_i sqrt(2(2l+1)/(3l(l+1))).
- Subtracting the two quadratic source products yields [a_E(M_R+M_0)+(M_E+a_E)(a_R+a_0)]/|q_i|.
- The assumptions require actual uniform coefficient-function and normal-derivative errors. The proof does not derive them from trace residuals or claim an infinite no-go from finitely many large values.

Finding: no critical error or gap.

### 37. second_order_shell_probe/PROOF.md: Section 6

- The exact identity (1-t^2)P_l'=l(l+1)(P_(l-1)-P_(l+1))/(2l+1) follows from standard Legendre recurrences.
- Rodrigues integration gives the stated parity-restricted monomial moment formula.
- The exponential Taylor moment series converges uniformly absolutely, justifying its termwise integral; the integration-by-parts recurrence has the printed endpoint signs.
- The plane integral and h_l' recurrences match the normalized spherical functions.
- These exact formulas validate the finite projection method; quoted rounded precision comparisons were not independently rerun here.

Finding: no critical error or gap.

### 38. second_order_shell_probe/PROOF.md: Section 7 and final verification boundary

- The finite equations, smooth finite heights and full-plane boundary defects are distinguished explicitly.
- Small finite trace residuals and high-precision repeatability are not used as infinite inverse or tail bounds.
- No other first derivative, nonlinear family, full physical counterpair or unrestricted uniqueness theorem is excluded or constructed.
- The final verification scope is the submitted exact scoped mathematics plus the independently reproduced integer certificate, not the unresolved original endpoint.

Finding: no critical error or gap.
