# Verification of the exact auxiliary gluing theorem

Run_id: 20260909T033352Z_bf84db0c6797

RH_MODE: AUDIT_RH

Terminal verdict: PROVED

Scope of terminal verdict: only the supplied auxiliary theorem without the full Dirichlet requirement. This verifier records an independently reconstructed exact audit; it does not promote a canonical claim or decide the original physical problem.

## Theorem statement and hypotheses

Exact auxiliary theorem: equal outgoing exterior branches do not automatically glue. Fix k>0, real unit d and p(x)=exp(ik d·x) of coefficient one. For any a>0 and real unit e, delta=a/8, eta=1/4, r=|x|, t=(x·e)/r, let D_±={r>0:(r-a)^2/delta^2+(1∓t)/(1+eta)<1}, G_±=R^3\closure(D_±), h(t)=delta sqrt((eta+|t|)/(1+eta)), H={0} union {r>0:r<a-h(t)}, E={r>0:r>a+h(t)}. q=r^2-a^2-2ia(x·e); R_0 is its principal square root outside {x·e=0,|x|<=a}; R_+ reverses its sign in the upper half of B_a and R_- in the lower half, with matching analytic extensions across disk interior, restricted to G_±. Put Q_*=15a^2/(64sqrt(10)); for 0<|gamma|<=exp(-ka)sqrt(Q_*)/2, s_±=gamma exp(ikR_±)/R_± and U_±=p+s_±. Each D_± has smooth one-sided boundary, closure diffeomorphic to a closed three-ball and connected exterior. G_+ intersection G_-=H disjoint union E, dist(H,E)>=a/(4sqrt(5)), B_(7a/8) subset H, E unbounded. R_± are nonzero analytic roots on their entire exteriors; U_± are analytic, smooth up to the complete boundaries and Helmholtz; s_± obey uniform (partial_r-ik)s_±=O(r^-2) and have identical full complex far field gamma exp(ka theta·e). U_+=U_- on E, but their difference at 0 is -2i gamma cosh(ka)/a !=0. They cannot glue, and no analytic field on G_+ union G_- can extend their common exterior germ. |U_±|>=1/2 on both complete boundaries, so these are not sound-soft scattering solutions. The claim is only an auxiliary counterexample omitting Dirichlet and does not solve original physical uniqueness/counterpair. Mechanism attribution: Kaiser arXiv:math-ph/0408055v1, Section 1, Eq. (4), pp. 5--6. No prior-result mathematical dependency.

## Dependencies

Elementary real analytic calculus, the regular-level/implicit-function theorem (nonvanishing gradient), the analytic implicit-function theorem (nonzero derivative 2R), the real analytic identity theorem on connected open sets, stereographic coordinates and elementary inequalities. Their local hypotheses are checked below. No prior-result proof, author verifier verdict, numerical residual, Lean build or external-paper theorem is a premise.

## Sequential proof audit

### 1. Statement and introductory scope

1. The input is usable complete mathematical markdown. Hypotheses are k>0, a>0, real unit vectors d,e, coefficient-one incident p(x)=exp(ik d·x), fixed delta=a/8 and eta=1/4, and the stated nonzero complex gamma bound.
2. All theorem quantifiers are preserved: the geometry is independent of d, e is arbitrary, and the gamma bound is a positive real quantity for every allowed a,k.
3. The acceptance target is only the displayed auxiliary theorem without Dirichlet. No original charter theorem, physical sound-soft counterpair, collar theorem, M61, prior verdict, or numerical evidence is used.

Findings: no critical error; no gap.

### 2. Construction (4.1)

1. For t in [-1,1], the angular term in F± is nonnegative. F±<1 implies |r-a|<delta, so 7a/8<r<9a/8. Closures lie in the closed annulus and therefore avoid r=0.
2. F± are smooth real analytic functions on r>0, and their sublevel sets are bounded open sets in R^3. Their displayed formulas exactly match the statement.

Findings: no critical error; no gap.

### 3. 4.1, regular level and one-sidedness

1. The derivative along a fixed direction is 2(r-a)/delta^2. At any level-one point with r!=a it is nonzero.
2. If r=a, F+=1 implies t=-eta and F-=1 implies t=eta. The tangential gradient of t on the sphere has norm sqrt(1-t^2)/r, nonzero because eta=1/4<1.
3. Consequently level one is regular everywhere. The implicit function theorem identifies the sublevel locally with one side, and every level point is approached from both sides, so it is exactly the boundary. No extra boundary occurs at the excluded origin.

Findings: no critical error; no gap.

### 4. 4.1, closed-three-ball diffeomorphism (4.2)

1. For the plus obstacle t>=-eta on the closure, so the south pole is excluded. South-pole stereographic coordinates cover a neighborhood of that closure.
2. Writing s=|u|^2 gives 1-t=2s/(1+s). Multiplication of w^2+2s/((1+eta)(1+s))<1 by 1+s, followed by v=w sqrt(1+s), yields exactly v^2+((1-eta)/(1+eta))s<1.
3. The coefficient (1-eta)/(1+eta)=3/5 is positive; its closed sublevel is a closed ellipsoid, linearly diffeomorphic to the closed unit three-ball.
4. On the ellipsoid |v|<=1, hence r=a+delta v/sqrt(1+|u|^2)>=a-delta>0. Positivity persists on a neighborhood. The inverse spherical and stereographic maps are smooth, injective, and inverse to the displayed coordinate map there. Thus they give a diffeomorphism of manifolds with boundary, not only an interior homeomorphism.
5. Reflection z->-z exchanges the two geometries and supplies the same result for the minus obstacle.

Findings: no critical error; no gap.

### 5. 4.1, connected individual exteriors

1. Solving F+<=1 along a ray gives the stated closed interval if t>=-eta, a singleton at t=-eta, and no interval below -eta.
2. For an exterior point below the lower endpoint, decreasing r stays exterior to the origin. The entire negative e-axis is obstacle-free because t=-1<-eta. Exterior points above the upper endpoint can increase r without crossing the obstacle. The singleton case is covered by the same alternatives.
3. These finite paths connect all points to the connected region r>9a/8 (interpret the stated paths to infinity by stopping at any larger sphere). The origin has an open exterior neighborhood. Thus G+ is path connected. Reflection proves G- connected.

Findings: no critical error; no gap.

### 6. 4.1, union, overlap, separation and hemispheres (4.3)-(4.4)

1. The plus ray interval exists for t>=-eta and minus for t<=eta, covering all rays. When both exist their midpoints are a, so their union is the larger interval. The maximal half-width is delta sqrt((eta+|t|)/(1+eta))=h(t).
2. Taking the complement of the union of the closed obstacles gives exactly H disjoint union E. H is star shaped about the origin and is open there since h<=delta<a. E is path connected by radial paths to any sphere with radius>9a/8. Both are nonempty, disjoint, open and exhaust the common exterior, hence are exactly its two connected components.
3. Since delta/sqrt(5)<=h<=delta, H contains the open ball of radius a-delta=7a/8 and is contained in {|x|<a-delta/sqrt(5)}. E is contained in {|y|>a+delta/sqrt(5)} and is unbounded.
4. For arbitrary x in H and y in E, even on different rays, |y-x|>=||y|-|x||>2delta/sqrt(5). Taking the infimum gives dist(H,E)>=a/(4sqrt(5)); the proof's radial barrier inference is therefore valid in Euclidean distance.
5. At r=a, the minimum of F+,F- is (1-|t|)/(1+eta)<=4/5<1. For t>=0 F+<=4/5 and for t<=0 F-<=4/5. Thus the indicated closed hemispheres are strictly inside the respective open obstacles, including their common equator.

Findings: no critical error; no gap.

### 7. 4.2, zero set, principal root and deformed cuts

1. Since a>0, the real and imaginary parts of q vanish together exactly when z=0 and r=a; the zero set is C. Nonpositive real values of q occur exactly on the closed disk Delta. Therefore the principal square-root composition is analytic with positive real part on R^3 minus Delta.
2. For a fixed disk-interior point with rho=|x_perp|<a, q approaches -(a^2-rho^2) from the lower complex half-plane as z decreases to zero from above, and from the upper half-plane from below. Thus the upper and lower principal limits are respectively -i sqrt(a^2-rho^2) and +i sqrt(a^2-rho^2), with the signs stated in the proof.
3. The plus prescription changes the upper-interior sign, so both limits become +i sqrt(a^2-rho^2). This value is nonzero and the derivative of R^2-q with respect to R is 2R!=0. The analytic implicit-function theorem produces a unique real analytic complex-valued root in a neighborhood of each disk-interior point, including the origin, agreeing with the prescribed branches on either side.
4. Across the southern hemisphere away from its equator, both pieces of R+ are R0, and q avoids the cut locally. Every remaining point of the complement of Sigma+ belongs to one of these patches. The patches agree, giving the global analytic nonzero root without any unproved globalization assumption.
5. The reflected sign prescription for R- has matching disk value -i sqrt(a^2-rho^2); the identical local argument glues it across the disk and across its uncut northern hemisphere.

Findings: no critical error; no gap.

### 8. 4.2, restriction to complete exteriors and overlap (4.5)

1. Each omitted hemisphere Sigma± is compact and lies strictly in D± by the prior sphere estimate. Hence R^3 minus Sigma± is an open neighborhood of closure(G±), and the roots restrict analytically and nonvanishingly to it. This establishes smoothness on every obstacle boundary, not just selected patches.
2. On E one has r>a+h(t)>a, so both prescriptions equal R0. At the origin the constructed values are ia and -ia.
3. On H both roots exist and are nonzero; R-/R+ is continuous, has square one, and equals -1 at the origin. Connectedness of H implies R-=-R+ throughout H. Equivalently this follows directly on either half of H from the prescriptions.

Findings: no critical error; no gap.

### 9. 4.3, analyticity, fixed incidence and Helmholtz equation (4.6)

1. Composition with exp(ikR)/R is analytic on the established nonzero-root neighborhoods, including the complete boundaries.
2. Put X=x-ia e. Unit real e gives X·X=q with a bilinear product. Differentiating R^2=q yields grad R=X/R and grad R·grad R=q/R^2=1.
3. Taking divergence gives Laplacian R=3/R-(X·grad R)/R^2=3/R-q/R^3=2/R.
4. For f(R)=exp(ikR)/R, f'=exp(ikR)(ik/R-1/R^2) and f''=exp(ikR)(-k^2/R-2ik/R^2+2/R^3). Thus f''+2f'/R+k^2f=0. The real-coordinate chain rule proves the asserted Helmholtz equation.
5. Unit real d gives Laplacian p=-k^2p and |p|=1 on real x. The coefficient-one incident field is unchanged, independent of the arbitrary choice of e.

Findings: no critical error; no gap.

### 10. 4.3, uniform differentiated outgoing expansion (4.7)

1. For c=theta·e in [-1,1], R0=r sqrt(1-2iac/r-a^2/r^2). For sufficiently large r the argument lies uniformly in a fixed neighborhood of 1 on which the principal square root is analytic, so the Taylor expansion and its r derivative have uniform remainders.
2. Expansion yields R0=r-iac-a^2(1-c^2)/(2r)+O(r^-2) and partial_r R0=1+a^2(1-c^2)/(2r^2)+O(r^-3). This explicitly verifies the differentiated symbol estimate invoked in the proof.
3. Consequently exp(ikR0)/R0=(exp(ikr)/r) exp(kac)+O(r^-2) uniformly for real k>0 and all theta, yielding exactly the claimed full complex far field.
4. Direct differentiation gives (partial_r-ik)s=gamma exp(ikR0)[ik(partial_r R0-1)/R0-(partial_r R0)/R0^2]. Here 1/R0=O(r^-1), partial_r R0-1=O(r^-2), and the exponential is bounded uniformly in theta, proving O(r^-2). The differentiated radiation conclusion does not rely on differentiating an uncontrolled big-O term.

Findings: no critical error; no gap.

### 11. 4.3, hidden difference and impossibility of gluing (4.8)

1. Using R-=-R+ gives s-= -gamma exp(-ikR+)/R+, so U+-U-=2gamma cos(kR+)/R+ on H. Substitution R+(0)=ia yields -2i gamma cosh(ka)/a.
2. Because gamma!=0, a>0 and cosh(ka)>0, this value is nonzero. Since the origin lies in both exteriors, no single continuous field can have both specified restrictions.
3. An analytic field on the union agreeing with the common exterior germ would coincide with each U± on a nonempty open subset of E. The identity theorem for real analytic complex-valued functions on each connected open G± then forces coincidence on the entire respective exterior, contradicting the center values. This argument does not assume the alternative field is Helmholtz.
4. De Morgan's law gives the stated union domain R^3 minus (closure(D+) intersection closure(D-)). The paths along positive e in G- and negative e in G+ are obstacle-free and realize the stated distinct center continuations. Switching between unequal H germs is not analytic continuation.

Findings: no critical error; no gap.

### 12. 4.4, exact complete-boundary lower bound (4.9)

1. F+=1 implies t=(1+eta)w^2-eta and |w|<=1; every plus boundary point satisfies this. The threshold sqrt(eta/[2(1+eta)]) equals 1/sqrt(10).
2. If |w|>=1/sqrt(10), |q|>=|r^2-a^2|=delta |w|(r+a)>=delta(2a-delta)/sqrt(10)=15a^2/(64sqrt(10))=Q_*.
3. If |w|<1/sqrt(10), t<-eta/2 and hence |t|>=eta/2. Thus |q|>=2ar|t|>=a(a-delta)eta=7a^2/32>Q_*.
4. The boundary formula for minus is the reflected one; the magnitude |q| is unchanged by z->-z. Therefore the same lower bound holds on both entire boundaries. These two cases exhaust all boundary points, with the threshold included in the first case.

Findings: no critical error; no gap.

### 13. 4.4, imaginary-part bound, gamma range and trace defect (4.10)-(4.11)

1. For real x, z^2<=r^2, so |q|^2=(r^2-a^2)^2+4a^2z^2<=(r^2+a^2)^2. For either root R=u+iv one has |R|^2=|q| and u^2-v^2=r^2-a^2; hence v^2=(|q|-r^2+a^2)/2<=a^2.
2. On either boundary |R|=sqrt(|q|)>=sqrt(Q_*) and |exp(ikR)|=exp(-k Im R)<=exp(ka). Therefore the stated gamma bound implies |s±|<=1/2 at every boundary point.
3. Because |p|=1, the reverse triangle inequality gives |U±|>=1-|s±|>=1/2. The allowed gamma range is nonempty for every a,k>0, and gamma may have any complex phase.
4. These particular supplied fields fail the homogeneous Dirichlet condition everywhere. This does not assert that the geometries lack other sound-soft scattering solutions, nor does it establish a counterexample satisfying the physical boundary condition.

Findings: no critical error; no gap.

### 14. Public source coverage and retained-screen comparison scope

1. The proof explicitly designates the Kaiser discussion as attribution and the M5/M7 descriptions as limited comparisons, with no imported mathematical premise or verdict-based dependence.
2. The stationary root, PDE, outgoing and nonzero-trace derivations above are self-contained, so neither a pulsed-wave or electromagnetic theorem nor a screen result is being specialized to the present obstacle problem.
3. Failure with omitted Dirichlet does not logically refute a claim retaining Dirichlet. Properties of distinct constructions cannot be combined without a single object satisfying them all. The proof maintains this limitation consistently.
4. The screen-history descriptions and author/controller reading chronology are not independently authenticated operational facts in this history-limited audit; they are not used to certify any mathematical step. The public Kaiser attribution is checked separately next.

Findings: no critical error; no gap.

## External reference check

The required arXiv theorem search returned five unrelated matches; the exact requested statement was then searched with the built-in web tool. The primary PDF identifies itself as math-ph/0408055v1. The cited mechanism attribution matches [Kaiser, Section 1](https://arxiv.org/pdf/math-ph/0408055). The exact notation comparison, equation locations, limits of applicability and nonblocking access failures are recorded in reference_checks.json. No claim is rejected merely because the theorem search failed to retrieve it.

## Scope limitations and first unsupported line

No first unproved or false mathematical line was found in the supplied auxiliary proof. The historical M5/M7 descriptions and author/controller reading chronology were not independently authenticated; they are disclosed comparisons, not dependencies. This audit neither certifies those separate retained proofs nor makes a novelty determination beyond the explicit Kaiser attribution. No formal proof or numerical certificate is claimed.

The first unsupported extension beyond this result would be to treat these U_± as homogeneous-Dirichlet scattering fields. For these fields that extension is false, since their complete boundary traces have modulus at least 1/2. The original full physical problem is outside this completed lane and remains unresolved; no canonical state is changed.

## Reproducibility and completion

The runtime also supplied prompt.md, which is included in the checksum manifest. Its live log.md is locked by the running host and is excluded from checksums; it is not a mathematical evidence dependency. The manifest seals the seven stable input/report artifacts named in it. An initial broad hashing attempt encountered that live-log lock; the final manifest was regenerated from the explicit stable-file list and every listed digest was verified.

Read the user-supplied proof in its displayed order and compare the 14 records above with equations (4.1)-(4.11). All nontrivial arithmetic and derivatives used for acceptance are displayed in those records. Inspect statement_checks.json and reference_checks.json for structured evidence, and ../../memory/20260909T033352Z_bf84db0c6797/ for timestamped memory channels. Recheck the cited primary-paper equation locations for attribution only. Recompute file digests using PowerShell Get-FileHash -Algorithm SHA256 and compare CHECKSUMS.sha256.

No computational mathematical claims, executable proof artifacts, runtime changes, installations, branch changes, publication actions or Goal operations were performed. Two independent gpt-6-astra / ultra helpers supplied scoped reconstructions; their agreement was not used as a proof premise. Completion requires the validated verification.json to be written successfully with no errors or gaps. The JSON verdict vocabulary is correct/wrong as required by the verifier contract; the terminal lane verdict above applies exclusively to the auxiliary statement.
