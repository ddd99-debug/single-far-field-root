# C014 scoped independent verification

Terminal verdict: `PROVED`

This terminal label applies only to the supplied scoped propositions, including the negation of PATCH. The native verification verdict is `correct`; no original physical-obstacle alternative is certified.

Run: `20260909T135609Z_c01d10144372`  
RH_MODE: `AUDIT_RH`  
History visibility: supplied statement, six-section proof, complete SOURCES.md and RESEARCH_NOTES.md, verification instructions/skills and independently retrieved primary identities. No prior PASS or route result was a premise. Mathematical secondary reviewers explicitly used `gpt-6-astra` with `ultra` effort.

The complete scoped proof is correct: all six sections and the accompanying mathematical notes were checked, with no critical errors or gaps. For every prescribed k>0 and H, the construction preserves coefficient-one exp(ikz), proves convergence on every positive annulus and uniform outgoing radiation, and produces a smooth source supported in z<=H-1/(4k) whose total field vanishes exactly on the stated analytic cap with nu_z>sqrt(3)/2. The compact-distribution Fourier representation, limiting absorption, integrable grazing singularity, differentiation, physical surface-source sign, non-L2 trace example and necessity of evanescent amplitude for a nonzero scattered upper field are valid. Real/imaginary independence, the Dirichlet multiplicity obstruction, the exclusion of every whole spherical zero boundary above H and the nonzero smaller-sphere coefficient are also valid. The cited identities match [DLMF explicit formulas](https://dlmf.nist.gov/10.49), [the spherical Bessel power series](https://dlmf.nist.gov/10.53.E1) and [the Rayleigh expansion](https://dlmf.nist.gov/10.60.E7); the stated PDE dependencies fit their applications. This verifies only the auxiliary compact-source results. General smooth-domain CLOSED and both alternatives of the original physical two-obstacle problem remain unresolved. The multiplicity condition carries no novelty certification, and no Lean or numerical certificate is claimed.

## Hypotheses and scope

The exact incident field is exp(ikz) with coefficient one, k is any fixed positive real number, H is any real height, the fundamental solution has Helmholtz source sign -delta, and g is a complex compact finite-order distribution supported strictly below H. The constructed counterexample has g in C_c^infinity. All source and obstacle classes remain distinct.

## Sequential reasoning checks

### Statement and input boundary

- Dimension 3; arbitrary fixed real k>0 and H
- Incident field exactly exp(ikz) with coefficient one
- Bilinear complex distribution pairing; outgoing Phi satisfying (Delta+k^2)Phi=-delta
- Compact finite-order source with positive distance in height below H
- PATCH concerns bounded open real-analytic graphs wholly above H; CLOSED concerns whole smooth bounded-domain boundaries above H
- No equivalence of arbitrary sources and physical sound-soft obstacles is assumed

Scoped counterexample and exact necessary conditions only; full CLOSED and original physical alternatives explicitly unresolved.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 1: compact distribution field and outgoing estimates

- A compactly supported distribution has a finite-order estimate on any fixed compact neighborhood of its support; bilinear pairing is consistent with convolution.
- The kernel is real analytic away from its pole; constant-coefficient elliptic regularity and differentiation under finite-order pairing give analyticity and the homogeneous Helmholtz equation off support.
- The uniform far-distance kernel expansion is differentiable in source variables on a fixed compact source set. Finite source derivatives preserve O(R^-1) and the Sommerfeld O(R^-2) remainder.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 1: Fourier identity, limiting absorption, grazing and all derivatives

- For K=k+i epsilon and Im gamma_epsilon>0, the decaying Fourier kernel is i exp(i gamma_epsilon |z|)/(2 gamma_epsilon); its derivative jump is -1, matching (Delta+K^2)Phi_K=-delta.
- Since z>=H>sup y3, |z-y3|=z-y3; the transform convention and bilinear pairing give exactly the stated A_H and (2*pi)^-2 inverse prefactor.
- Source derivatives yield factors xi and gamma, with no inverse gamma beyond the prefactor. Positive height separation yields exponential decay in the evanescent range.
- Near |xi|=k the bound C/|gamma| is locally integrable against rho d rho d theta; every fixed target derivative adds nonnegative powers of xi or gamma.
- For a=k^2-|xi|^2, |a-epsilon^2+2ik epsilon|>=|a|/2 when |a|>=2 epsilon^2, and the imaginary part controls the complementary case. At large rho, Im gamma_epsilon>=sqrt(rho^2-k^2), so an epsilon-independent integrable majorant exists.
- Dominated convergence holds for the amplitudes and required derivatives, while finite-order pairing gives convergence of source convolutions away from support. This produces the classical closed-half-space formula without a grazing delta.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 1: incident distribution and boundedness of zero sets

- The x'-Fourier transform of the constant-in-x' incident trace exp(ikH) is (2*pi)^2 exp(ikH) delta_0, separate from scattered L1 amplitude.
- Outside a sufficiently large ball |v|<1 whereas |p|=1. Thus all source-free zeros are bounded; no implication excluding a bounded open cap is drawn.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 1: physical sound-soft surface-source representation

- With nu directed from obstacle into exterior, exterior Green representation for outgoing u^s reads integral(u^s partial_nu Phi - Phi partial_nu u^s). Substituting u^s=-p leaves -integral Phi partial_nu U, because the p terms cancel by interior Green identity.
- Equivalently, zero extension of U has Helmholtz distribution +partial_nu U dS, so subtracting p and using LPhi=-delta gives g=-partial_nu U dS. This independently confirms the sign.
- C-infinity boundary and smooth incidence give a smooth exterior normal derivative by boundary elliptic regularity. The density is a compact distribution; positive height separation is exactly the hypothesis needed for (1).
- Disconnected obstacle components do not affect the sum of surface terms; connected exterior is explicitly assumed.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 1: non-L2 trace example

- For g=delta_c the modulus of exp(ik distance) is one, so squared trace equals 1/(16*pi^2*(rho^2+d^2)).
- The polar integral is proportional to integral rho/(rho^2+d^2) d rho and diverges logarithmically. Positive d still gives the stated L1 spectral amplitude.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 1: necessity of evanescent spectrum

- If A_H vanishes almost everywhere outside the propagating disk, its L1 compactly supported amplitude integrates real frequency vectors of norm k. The resulting V extends holomorphically to complex x, hence is an entire Helmholtz solution.
- V=v above H. This half-space belongs to the unbounded component of the source complement; analytic unique continuation extends equality to that component and the exterior of a source-containing ball.
- V inherits outgoing radiation there. Projecting its regular spherical expansion onto each harmonic shows that any nonzero j_l coefficient has a nonzero incoming h_l^(2) component, violating the Sommerfeld condition.
- Thus V=0 and v=0 above H. The contrapositive concerns nonzero upper fields, and does not assert that every nonzero compact source radiates.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 2: nonvanishing denominator and exact all-degree bounds (4)-(7)

- The positive modulus identity has nonnegative terms for real q>0; its m=l coefficient is ((2l-1)!!)^2. This gives (4), including l=0 with (-1)!!=1.
- The absolute j_l power series is bounded by q^l/(2l+1)!! times exp(q^2/(2(2l+3))). Combining (4) cancels (2l+1) and gives exactly (5) with C_q=exp(q^2/6).
- In the finite outgoing expansion, the last polynomial term is (2l-1)!! t^-l. The ratio for m=l-s is (2t)^s/s! times product (l-j)/(2l-j), each factor at most 1/2; hence the sum is at most exp(t) times its last term.
- For real t>0 the exponential exp(it) has modulus one. Multiplication by 1/t proves (7); the l=0 case follows from the empty sum/product convention.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 2: convergence on every positive annulus and sphere cancellation

- Using |P_l|<=1, (5) and (7) produce C*(a/r0)*(k*a^2/r0)^l/(2l-1)!! on r0<=r<=r1. Consecutive majorant ratios are (k*a^2/r0)/(2l+1), tending to zero.
- Uniform convergence on compact subsets permits passing Helmholtz against test functions. Interior elliptic regularity makes the limit smooth and analytic; local derivative estimates for Helmholtz tails give C^m convergence on smaller annuli.
- The entire sphere r=a lies in a positive annulus, so substitution there is legitimate. The Rayleigh coefficients cancel exactly against b_l h_l(ka), including the retained exp(ik c3) factor.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 2: radiation for the infinite series and translated center

- For r>=R, the absolute polynomial sum is bounded by Q_l(R)<=exp(kR)*(2l-1)!!/(kR)^l. Combining with (5) makes sums with any fixed polynomial factor in l convergent.
- Differentiating e^(ikr)/(kr) times each inverse radial power and applying partial_r-ik gives an r^-2 bound with multiplier at most l+1. Uniform summability establishes s=O(r^-1) and (partial_r-ik)s=O(r^-2).
- Markov's polynomial inequality and |P_l|<=1 give sup |P_l'|<=l^2. The convergent l^2-weighted majorants control angular derivatives; physical tangential derivatives have an additional factor 1/r. Thus grad s=O(r^-1).
- Unit radial vectors about c and the origin differ by O(|x|^-1). Their derivatives of s differ by O(|x|^-2), proving radiation about the original origin. Polynomial summability also justifies the stated differentiable far-field expansion.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 3: smooth cutoff, compact support, sign and convolution identity

- For a=1/k>0, the two eta arguments cannot both be nonpositive, so the denominator never vanishes. Endpoint flatness gives a C-infinity cutoff equal to zero near c and one for r>=a/4.
- The product w is globally smooth. Applying L=Delta+k^2 and using Ls=0 yields exactly g=-(chi''+2chi'/r)s-2chi' partial_r s.
- The source support is contained in the compact shell a/8<=r<=a/4; its height is at most c3+a/4=H-a/4, strictly below H.
- Outside that shell w=s is outgoing. Since Lw=-g and L(Phi*g)=-g, the difference is an entire outgoing Helmholtz solution and vanishes by the Section 1 uniqueness argument. No point-source continuation premise is used.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 3: prescribed normalization and exact graph geometry

- The choice a=1/k sets ka=1 without changing the prescribed k. exp(ik c3) in s preserves the original coefficient-one incident exp(ikz).
- Gamma lies on r=a where chi=1, so Rayleigh cancellation and w=Phi*g give U=0 exactly.
- The graph is real analytic on the nonempty disk |x'|<a/2. Its height infimum is H+(sqrt(3)/2-1/2)*a>H.
- Its upward unit normal is (x-c)/a; nu_z=sqrt(a^2-|x'|^2)/a>sqrt(3)/2. The cap is bounded and open as a surface patch.
- The complete sphere has bottom height H-3a/2 and encloses the source. It does not meet CLOSED's all-above-H condition.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 4: smaller-sphere coefficient and source-to-obstacle scope

- j0(t)=sin(t)/t and h0(t)=-i exp(it)/t give h0(1/4)/h0(1)=4 exp(-3i/4).
- The degree-zero coefficient after dividing by exp(ik c3) is 4*(sin(1/4)-sin(1)*exp(-3i/4)). Its imaginary part is 4 sin(1) sin(3/4)>0.
- A nonzero degree-zero projection excludes an identically zero Dirichlet trace on the smaller enclosing sphere. The physical ball r=a extends above H.
- The argument establishes an active smooth-source construction only; it does not assert an admissible sound-soft obstacle below H, two equal-data obstacles, or a solution of either original alternative.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 5: real/imaginary independence and multiplicity obstruction

- A real linear combination alpha Re U+beta Im U is an analytic Helmholtz solution on the connected half-space. Vanishing on any nonempty open subset forces vanishing throughout it.
- Along x'=0, z tending to positive infinity, the source contribution is O(1/z), leaving alpha cos(kz)+beta sin(kz)+O(1/z)=0. A nonzero sinusoid has a fixed positive maximum on an unbounded sequence because k>0, a contradiction.
- For a connected smooth bounded zero domain above H, both real components lie in the real Dirichlet eigenspace at k^2 and are independent. Hence multiplicity is at least two. Standard simplicity of the first Dirichlet eigenvalue on connected bounded domains excludes that eigenvalue.
- The same reasoning holds on each connected component of a disconnected domain. The minimum of the height function on a compact domain closure is on its boundary, since its gradient is nonzero in the interior; all-above-H boundary therefore implies all-above-H closure.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 5: exclusion of every whole spherical zero boundary above H

- The ball is source-free and lies above H, so the regular spherical-harmonic expansion of U is valid through its boundary. Orthogonality gives a_lm j_l(kR)=0 for every l,m.
- Dividing the j_l series by its leading term bounds the deviation from 1 by exp(q^2/(2(2l+3)))-1, tending to zero for fixed q>0. Thus only finitely many l can have j_l(q)=0.
- The remaining finite sum of regular spherical waves has an entire continuation, as seen from solid harmonics multiplied by a convergent series in |x-b|^2.
- Unique continuation equates this entire finite sum with U in z>H. Every fixed-degree term is O(1/z) on a vertical ray, contradicting U=exp(ikz)+O(1/z).
- No simplicity of spherical eigenvalues or disjointness of zeros for distinct l is used. No extension of this finite-entire-mode property to arbitrary smooth domains is asserted.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Section 6 and complete accompanying source list and research notes

- The dependency/status summary agrees with the six sections and preserves the difference between a compact source and a physical obstacle.
- For the monopole control, |p|=1 forces r=|A|, and phase equality gives k(z-r)=arg(-A)+2*pi*n. The converse follows by substitution; bounded z range gives finitely many horizontal-circle or point intersections.
- The rejected plane-wave, approximate Runge, finite-order point-source, whole-sphere-above-H and smaller-obstacle shortcuts are correctly excluded from the argument.
- The CLOSED eigenfunction-extension question and physical source-to-obstacle bridge are identified as unresolved, rather than used as hypotheses or proved conclusions. The multiplicity obstruction carries no novelty claim.
- Claims that the helper previously read sources or ran no tools are historical provenance statements, not mathematical premises; the present audit independently retrieves identities and does not certify that past activity.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

### Completion of reference-dependent checks and assumption audit

- All five pending reference groups are resolved by exact primary-source matches and contextual hypotheses.
- k>0 is used for outgoing real-wavenumber uniqueness, a=1/k, the grazing geometry and nontrivial vertical oscillation. H is arbitrary and preserved by translation.
- Finite distribution order and compact support give controlled derivatives and outgoing decay; strict height separation supplies the evanescent exponential bound.
- Connectedness is used precisely in analytic continuation and first-eigenvalue simplicity; componentwise arguments handle disconnected obstacle/domain cases as stated.
- No incoming component, altered incidence, numerical fit, point-supported infinite-order distribution, hidden obstacle boundary, or general-domain entire extension is assumed.

Final finding: no critical error or gap. Any earlier pending reference match is resolved below.

## Exact external-reference comparison
### Sections 2 and 5

For nonnegative integer n, j_n(z)=z^n sum_{m=0}^infinity [(-z^2/2)^m/(m! (2n+2m+1)!!)]. DLMF 10.53.1, convergent spherical Bessel power series.

Exact match to 10.53.1, including (-z^2/2)^m and (2n+2m+1)!!. DLMF 10.47 restricts n to nonnegative integers and defines spherical j via sqrt(pi/(2z))*J_(n+1/2). The proof uses that convention, real positive q, and absolute series bounds, not a large-order asymptotic.

Returned hits do not directly verify the exact cited spherical identity; not used as evidence against it. Proceeded to built-in web search with the same full query.

- [Primary source](https://dlmf.nist.gov/10.53.E1)
- [Primary source](https://dlmf.nist.gov/10.47.E3)
### Section 2 equation (6)

For nonnegative integer n, a_m(n+1/2)=(n+m)!/[2^m m!(n-m)!] for 0<=m<=n and zero thereafter; h_n^(1)(z)=(-i)^(n+1) exp(iz)/z sum_{m=0}^n i^m (n+m)!/[m!(n-m)!(2z)^m]. DLMF 10.49.1 and 10.49.6.

DLMF gives exp(iz) sum i^(m-n-1) a_m(n+1/2)/z^(m+1). Factoring i^(-n-1)=(-i)^(n+1) and substituting a_m=(n+m)!/(2^m*m!*(n-m)!) reproduces (6) exactly. Integer n>=0 and positive t fit; it is an exact terminating expansion. DLMF note explicitly supports exactness.

Returned hits do not directly verify the exact cited spherical identity; not used as evidence against it. Proceeded to built-in web search with the same full query.

- [Primary source](https://dlmf.nist.gov/10.49.E1)
- [Primary source](https://dlmf.nist.gov/10.49.E6)
### Section 2 equation (4)

For nonnegative integer n and positive real x, j_n(x)^2+y_n(x)^2=sum_{m=0}^n [(2m)!(n+m)!/(2^(2m)(m!)^2(n-m)!)] x^(-2m-2). DLMF 10.49.17 and 10.49.18, exact positive finite squared-modulus identity.

10.49.17 gives s_m=(2m)!(n+m)!/[2^(2m)(m!)^2(n-m)!]; 10.49.18 sums s_m/z^(2m+2). With real positive q, j_n and y_n are real and h_n^(1)=j_n+i*y_n, so sum of squares equals |h_n^(1)|^2 and every coefficient is positive. The last-term lower bound has exactly ((2n-1)!!)^2. The proof does not confuse a complex sum of squares with a modulus at complex argument.

Returned hits do not directly verify the exact cited spherical identity; not used as evidence against it. Proceeded to built-in web search with the same full query.

- [Primary source](https://dlmf.nist.gov/10.49.E17)
- [Primary source](https://dlmf.nist.gov/10.49.E18)
- [Primary source](https://dlmf.nist.gov/10.47.E10)
### Section 2 Rayleigh cancellation

For the ordinary Legendre polynomial P_n with P_n(1)=1, e^(iz cos alpha)=sum_{n=0}^infinity (2n+1)i^n j_n(z)P_n(cos alpha). DLMF 10.60.7, Rayleigh plane-wave expansion.

The theorem-search Rayleigh hits 1902.05132 Lemma 2.4 and 2305.02175 Proposition 4.6 match the formula for real nonnegative radial argument and ordinary Legendre P_n. Independently opened DLMF 10.60.7 verifies the exact cited primary identity. Substituting z=ka and cos(alpha)=(x3-c3)/r gives the expansion used; multiplying by exp(ik*c3) preserves global incidence normalization.

Matching Rayleigh identities returned; other modified-Bessel hit is not substituted.

- [Primary source](https://dlmf.nist.gov/10.60.E7)
### Section 5 fixed-degree spherical decay

For fixed nonnegative integer n, j_n(z)=sin(z-n*pi/2) sum_{m=0}^{floor(n/2)} (-1)^m a_(2m)(n+1/2)/z^(2m+1)+cos(z-n*pi/2) sum_{m=0}^{floor((n-1)/2)} (-1)^m a_(2m+1)(n+1/2)/z^(2m+2). In particular j_n(x)=O(1/x) for real x tending to positive infinity. DLMF 10.49.2 and 10.52.3.

The exact finite sine/cosine formula 10.49.2 matches the queried signs, powers and finite limits. For each fixed n and real x tending to infinity it implies O(1/x); 10.52.3 independently states the same leading term and O(x^-2) remainder. The proof uses this only after reducing to finitely many degrees, never as a uniform estimate in n.

Returned hits do not directly verify the exact cited spherical identity; not used as evidence against it. Proceeded to built-in web search with the same full query.

- [Primary source](https://dlmf.nist.gov/10.49.E2)
- [Primary source](https://dlmf.nist.gov/10.52.E3)
### Standard PDE dependencies throughout Sections 1-5

- Distributional solutions of (Delta+k^2)u=0 on an open set are smooth and real analytic; coefficients are constant and the principal symbol is elliptic. Compact sets used for derivative estimates have strictly larger source-free neighborhoods.
- A real-analytic Helmholtz solution that vanishes on a nonempty open subset of a connected open set vanishes there identically. The half-space and the unbounded component of the source complement are the respective connected sets used.
- Entire C-infinity solutions satisfying the three-dimensional outgoing Sommerfeld condition for real k>0 vanish. The proof supplies the regular-spherical-wave projection argument; no exterior-only solution or missing boundary condition is substituted.
- Exterior Green representation applies to smooth outgoing homogeneous scattering solutions outside a bounded smooth obstacle with connected exterior, using the normal into that exterior. Smooth Dirichlet data and smooth boundary give smooth exterior normal derivative locally up to the boundary.
- Regular Helmholtz solutions in a ball expand into regular radial modes times a complete spherical-harmonic basis. The ball and its slightly larger concentric neighborhood are inside z>H, so projections on the boundary are justified.
- The first Dirichlet eigenvalue of a connected bounded smooth domain is simple over the reals. The proof applies this only to connected domains/components.
### SOURCES.md context, retired references and provenance

- DLMF 10.47 confirms n>=0, the half-integer spherical definitions and h^(1)=j+i*y. No modified-Bessel or nonstandard normalization is substituted.
- The opened DLMF 10.50.1 confirms the nonzero spherical Wronskian, and 10.19.1-2 concern fixed nonzero argument and large positive order. These are expressly not required in the final lower-bound/convergence argument.
- The reported public DLMF version 1.2.7 and release date 2026-06-15 match the retrieved DLMF footer.
- Historical assertions about the helper's previous reading/tool activity are not mathematical proof dependencies and are not independently certified.

## First unsupported implication and remaining scope

There is no unsupported implication within the supplied claimed results. The first open arrow for extending this packet to the physical problem is: the active-source scattered field implies an admissible sound-soft obstacle wholly below H with the same scattered field under exactly exp(ikz). That arrow is neither proved nor assumed. General smooth-domain CLOSED is also unresolved; the necessary multiplicity condition and whole-sphere exclusion do not settle it.

## Verification level and reproducibility

This is an independent paper-proof audit, not a Lean build or numerical certificate. No numerical computation supports the mathematical claims. Read `verification.json`, the ordered `statement_checks.json` and `reference_checks.json`, and the supplied user packet for this run. The two raw retrieval logs preserve the full arXiv-first queries/results and the subsequent built-in web retrievals, including unsuccessful URL variants. Reopen the linked DLMF identities, keep n nonnegative and radial arguments positive where positivity is used, and replay the elementary inequalities and exact signs recorded above. Standard PDE dependencies are stated with the exact domains, regularity and radiation hypotheses used.

The archive does not contain a copied input proof and therefore makes no byte-hash claim about the user message. No frozen source, branch, canonical control file or external workspace was changed. `STATE_DELTA.json` records scoped audit evidence only and is not a canonical claim promotion. `CHECKSUMS.sha256` covers this run's delivered artifacts except the checksum file itself.
