# Independent proof verification

Run_id: 20260908T160654Z_779bc5f31b7a

RH_MODE = AUDIT_RH. Allowed history: the exact supplied statement and complete proof packet, required verification instructions, current-run artifacts and explicitly cited primary sources. Earlier verdicts and historical status labels were not mathematical premises.

Terminal verdict: PROVED

This terminal vocabulary applies only to the exact scoped theorem as checked by an independent mathematical audit. The native JSON verdict is `correct`. No Lean formalization, numerical certificate, unrestricted obstacle uniqueness result, or equal-data construction is asserted.

## Theorem and hypotheses

Fix k>0, a unit incident direction d, and the coefficient-one incident plane. Let alpha and beta be the first and second positive spherical j1 zeros, r*=alpha/k and R*=beta/k. The exact finite-energy Dirichlet screen has two circular geodesic windows with fixed nonparallel center directions and disjoint closures for small epsilon. Assume Im(conj(g1)g2)!=0 for the physical closed-sphere derivative at R*, R_epsilon->R*, (R_epsilon-R*)/epsilon^3->0, and |tau_epsilon|->infinity for the explicitly pole-removed effective vector.

The proof establishes a fixed annular radial interval containing r* and, for each sufficiently small epsilon, a direction on which the exact total field is nonzero throughout that interval. The first-exit argument excludes every open domain with the stated inner-ball inclusion, outer-ball containment, and zero field on its entire boundary. It also establishes |tau_epsilon|<=C epsilon^-5 and persistence under the supplied smooth physical thickenings, with thickness chosen after fixing epsilon.

## Verification result and scope

All 29 sequential statement-check records and seven reference-check records have been aggregated. Critical errors: 0. Gaps: 0. First unsupported or false line: none identified within the submitted scope. The detailed deductions below are the evidence for this conclusion; agreement between reviewers is not itself evidence.

The main proof's delicate steps were checked explicitly: the individual-window cancellation in the radiation quadratic limit; the real operator used for the real component transformation; preservation of residual center loads without an assumed rate; the two possible limiting source types; the polar exceptions of the exact finite-jet theorem; and fixed-screen convergence at the radial pole.

The separate bright-amplitude and physical-vortex appendix conclusions were also checked within their own stated hypotheses. They are not silently substituted for the unbounded dark-amplitude theorem.

## Sequential statement reconstruction

### Statement and Main Sections 1–2: hypotheses and exact foundations

- The fixed incident coefficient, real R and k, two disjoint circular windows, nonparallel centers, phase independence, detuning o(epsilon^3), and unbounded |tau| are retained.
- The degree-one basis is orthonormal for physical dS; C_R=3/(4 pi R^2). The exterior Wronskian gives Im(tau_l)=1/(k R^2 |h_l|^2)>0 and the displayed -i closed-sphere load sign.
- The pole-removed degree-one interior trace is sigma E_R t and its radial derivative E_R t, so the two equations in (2.8) imply the trace and normal matching including R=R*.
- A_R-B_0 is uniformly L2-bounded after removing degree one. Small-support Poincare plus this bound yields both variational inverses; positivity of J establishes invertibility of sigma I+M.
- Disk scaling and denominator isolation are deferred to their supplied appended proofs, not accepted from historical labels.

Critical errors: none. Gaps: none.

### Main Section 3: exact reflection blocks and planar amplitude

- Reflection fixes each centered circular disk and commutes with every real zonal multiplier and its inverse; even-odd pairings therefore vanish exactly, also for complex S.
- The disk moment limits give epsilon^-3 M->kappa VV^T and epsilon^-3 b->kappa Vg.
- V has rank two on P; sigma/epsilon^3->0 makes the planar inverse uniformly bounded and its limit uniquely satisfies V^T t_P^0=g.
- The n component therefore satisfies precisely tau=b_n/(sigma+M_nn), with no approximate cross-block remainder multiplied by tau.

Critical errors: none. Gaps: none.

### Main Section 4: epsilon^10 radiation and epsilon^-5 amplitude bound

- The e_n load has L2(window) norm O(epsilon^2); coercivity gives q(v)=O(epsilon^5), ||v||2=O(epsilon^3), and ||v||1=O(epsilon^4).
- Oddness is individual to each window, yielding exact zero masses. The linear-load disk limit gives v/epsilon^2 -> (sqrt(C*)/R*)Psi_n.
- Subtracting the test value at each center yields a uniform C1-dual bound on epsilon^-5 v dS; the second Taylor remainder is O(epsilon) in (C2)*.
- The two physical-to-angular derivative factors give exactly D=(kappa1 sqrt(C*)/R*^2) sum D_n delta.
- Smoothness of J and the C2-dual convergence permit the conjugate quadratic-kernel limit, not just a single weak test. In unit harmonics its value is R*^-2 sum j_l^rad |D[Y_lm]|^2>0 because D is a nonzero distribution and every weight is positive.
- Complex bilinear symmetry gives b_n=int v g; subtracting the center loads gives O(epsilon^5). Real sigma and Im M_nn >=c epsilon^10 then yield |tau|<=C epsilon^-5.

Critical errors: none. Gaps: none.

### Main Section 5: uniform radiative load

- The exact trace split h=h0-tau v follows from linearity and the exact planar block.
- Bounded smooth h0 forcing gives ||h0||1=O(epsilon^3). Oddness plus subtracting source-center values gives ||Jv||Cm=O(epsilon^5).
- The amplitude bound therefore gives uniform ||Jh||Cm. Reflection equivariance makes Jv vanish exactly at both centers, where Jh=Jh0=O(epsilon^3).

Critical errors: none. Gaps: none.

### Main Section 6: invertible real transformation

- For sufficiently small epsilon, T=|tau|>0 and multiplication by zeta followed by real scaling 1/T has determinant 1/T, preserving precisely the original zeros.
- The regular Poisson operator and interior radial factors are real, so Q commutes with their action. Applying Q to t gives the exact vector in (6.3).
- Every subsequential limit is n+i b_P. Phase independence of g1,g2 excludes b_P=0 for every phase; compactness of S1 gives its positive uniform lower bound.
- At least one center has nonzero Y value; requiring both would be unjustified, but the proof does not do so.
- From (C-iJ)h=g-Et one obtains Ch=g-Et+iJh. Applying Q to this real operator yields exactly the two signs and couplings in (6.8).
- The bounded Jh and T->infinity give Re F->-e_n in Cm. Center values tend to zero using V^TtP0=g and Jh(center)=O(epsilon^3), with no assumed rate.
- Along T epsilon^5->ell and zeta->zeta0, zeta Jh= -T Jv+o(1) gives the negative ell J*D term in (6.10). Consequently both limiting real physical gradients equal -(sqrt(C*)/R*)n.

Critical errors: none. Gaps: none.

### Main Section 7: normalized polynomial loads and first-moment compactness

- c_i->0, bounded first derivatives, and the two nonzero limiting real n derivatives yield L->0 and L>=c epsilon.
- Taylor expansion divided by L has O(epsilon^2/L)=O(epsilon) remainder in each fixed rescaled smooth norm. Normalized constant/linear coefficients have maximum modulus one, so some subsequential limiting coefficient is nonzero.
- The real coercive inverse has the same 2|D| principal form; scaling h'=epsilon L H gives weak disk limits H_i=C_i Psi0+B_i dot Psi, hence m0=kappa C_i and mj=kappa1 B_ij.
- If M/epsilon->0, both m0 and all first moments tend to zero. Their positive constants would force every normalized coefficient to vanish; contradiction. Thus M>=c' epsilon, as well as M<=C.
- The exact test expansion has point coefficients m0/M and physical derivative coefficients epsilon mj/M; its second remainder is O(epsilon^2/M)=O(epsilon). Independence of these jets at distinct centers and a coefficient of modulus one make every selected limit nonzero.
- If epsilon/M->0, the limit is purely atomic and nonzero. Otherwise epsilon/M->s>0 forces C_i=0; nonzero B then forces epsilon/L->r>0, and the real dipole component at each center equals the nonzero expression (7.12). No assumed order for residual center loads is used.

Critical errors: none. Gaps: none.

### Main Sections 8–9: phase obstruction, uniform ray, thickening and scope

- The uniform (C2)* source bound and smooth interior kernels give W_epsilon convergence and uniform derivatives on a fixed annular compact set.
- With physical dS, the inner-sphere transfer equals R*^-2 T mu; its degree-one multiplier is zero and the large-order ratio is rho=alpha/beta.
- Conditional on the supplied finite-jet classification: a nonzero atomic limit cannot be a phase-kernel source; a limit with dipoles at both centers has support outside the two Y zeros because at least one window center has Y!=0. Thus every subsequential phase residual is nonzero.
- If the supremum residual had no uniform positive lower bound, subsequence compactness would produce a forbidden zero limit. Uniform radial derivative bounds then produce a single h>0 after shrinking to 0<r*-h<r*+h<R*.
- Multiplying the exact field decomposition by conjugate(A') eliminates the real j1 term exactly, and a_epsilon>0 gives nonvanishing throughout the selected segment.
- Any open domain containing the inner open ball and compactly inside the outer open ball has a first ray exit on that closed segment, regardless of boundary regularity.
- Fixed-epsilon uniform convergence of a specified smooth thickening preserves the compact segment minimum; this final dependency is checked in the supplied physical appendix.
- The original fixed incident wave is never redefined, and neither unrestricted uniqueness nor an equal-data pair is claimed.

Critical errors: none. Gaps: none.

### Finite-jet appendix §1: multiplier assumptions and Theorem 1 conventions

- The eventual ratio a_(l+1)/a_l -> rho in (0,1) yields a geometric upper bound and hence C-infinity convergence of the zonal Legendre series with all fixed derivatives.
- Real independent a,b make Y vanish at exactly the two antipodal points q_±; both a,b are tangent there.
- Positive evaluation derivative convention is carried consistently into eta_q and all subsequent pairings.

Critical errors: none. Gaps: none.

### Finite-jet appendix §2: exact harmonic reduction (2.1)-(2.9)

- The degree-(l-1) product component equals (grad u dot grad psi_l + l u psi_l)/(2l+1); subtracting it gives the degree-(l+1) component.
- Duality of the real multiplier T gives Pi_l R_T mu=A_l Pi_l F+B_l Pi_l W with the stated sign of W.
- Degree zero is separately handled: T applied to u times a constant is a_1 u times that constant and W annihilates constants.
- The neighboring multiplier assumptions imply A_l/a_l -> c>0 and l B_l/a_l -> d>0.
- Multiplication by u,v connects only adjacent degrees, so smooth z gives rapid decay after division by a_l.

Critical errors: none. Gaps: none.

### Finite-jet appendix Lemma 2, §3.1: diagonal jet asymptotics

- The finite Taylor expansion at scale 1/l follows from the exact P_l^(r)(1) formula and yields J_0(|x-y|).
- Applying top homogeneous jet symbols gives the positive diagonal integral in (3.5). A nonzero homogeneous polynomial cannot vanish on the whole real unit circle.
- A degree-n and degree-(n+1) top-symbol cross term has odd total degree and integrates to zero, preventing cancellation after weighting the latter by l^(-1).

Critical errors: none. Gaps: none.

### Finite-jet appendix Lemma 2, §§3.2-3.4: separation and antipodal support

- In the integral representation of P_l(cos vartheta), at fixed nonpolar vartheta each D-th coordinate derivative is bounded by a constant times l^D times the modulus to power l-D; Gaussian endpoint localization contributes l^(-1/2).
- With n=max(ord F,ord W-1), all diagonal top terms survive at scale C_l l^(2n), their mixed term vanishes, and all lower-order/off-diagonal terms are negligible.
- The n=-1 case gives squared norm of order l^(-1), which also contradicts rapid decay.
- Pushforward under the antipodal map gives the exact (-1)^l identity for every jet. Applying the preceding argument along even and odd degrees annihilates both sum and difference jets, hence all original jets.

Critical errors: none. Gaps: none.

### Finite-jet appendix §4: exclusion away from the zeros of Y

- Where u or v is nonzero, F=0 permits the exact real-distribution representation mu=Y lambda.
- Substitution yields W=div(X lambda) for X=(a cross b) cross theta.
- At any nonzero X(q), the top jet symbol of div(X lambda) is the product of the nonzero linear symbol X(q) dot xi and the nonzero top symbol of lambda. Thus it cannot vanish.
- Disjoint local tests separate contributions at distinct source points.

Critical errors: none. Gaps: none.

### Finite-jet appendix §5: exact polar classification

- The invertible real matrix converting (x,y) into (u,v) converts (nu_R,nu_I) into (mu_R,mu_I) with the same determinant factor in both F and W.
- With positive evaluation derivative jets, multiplication by coordinates differentiates the jet polynomial, yielding Q_xi-P_eta=0.
- Using that equation, all orthographic curvature terms in W cancel exactly, leaving xi Q-eta P=0.
- Polynomial coprimality yields P=xi H,Q=eta H; rotation invariance forces H to be a real polynomial in xi^2+eta^2.
- The intrinsic recurrence Delta J_m=J_(m+1)-(2m+1)(2m+2)J_m follows from the exact chart Laplacian and Euler identities on homogeneous jets; its monic triangular form spans exactly real polynomial Laplacians of eta_q.

Critical errors: none. Gaps: none.

### Finite-jet appendix §6: completion and countertests

- The smooth-correction alternative implies the hypotheses of Lemma 2, hence F=W=0 and the polar classification; classified sources conversely make every harmonic block vanish, including exceptional low degrees.
- Direct differentiation gives T eta_q=Y K'(theta dot q) with the correct positive sign.
- T eta_q cannot vanish because the source would otherwise have only finitely many harmonic coefficients and would be smooth and point-supported.
- The displayed formula for Delta(Y H(t)) has the correct -4t H' term.
- Since the highest-order term of a nonconstant polynomial Laplacian of eta_q has odd order at least three, there are no atomic or genuine quadrupole exceptions.

Critical errors: none. Gaps: none.

### Finite-jet appendix §§7-8: spherical transfer application and dependency scope

- The fixed-argument j_l power series gives the stated first correction and O(l^-2) remainder, hence both adjacent ratios with rho=alpha/beta.
- Nonvanishing denominators are imported from the separately supplied parent denominator-isolation appendix; that boundary is explicit and is outside this bounded subreview.
- The matched values Y(q_i)=g_i and Im(conj(g_1)g_2) !=0 put both source points off the two zeros and make the real coefficient vectors independent.
- The application concludes only the phase obstruction conditional on a nonzero finite-jet source; it does not claim to supply the aperture compactness or the moving-wall bridge.

Critical errors: none. Gaps: none.

### Complete denominator-isolation appendix

- The positive j1 zeros satisfy tan z=z with j1'(z)=j0(z)=cos z!=0.
- At beta the recurrence gives j2=-cos beta, j3=-5 cos beta/beta and j4=cos beta(1-35/beta^2)>0 because beta>2pi>6.
- The radial operators have the common H01(0,1) form domain by Hardy's inequality. For increasing l the potential increases by a strictly positive lower bound on (0,1), so min-max strictly increases each indexed eigenvalue.
- The second j4 zero exceeds beta; positivity near zero and at beta precludes a first zero below beta, since all positive zeros are simple. Thus j4 and higher degrees have no zeros at or near beta.
- The explicit low-degree values and a small interval below the first j4 zero isolate degree one uniformly. At alpha monotonicity makes all l>=2 first zeros larger and j0(alpha)!=0.

Critical errors: none. Gaps: none.

### Synchronous pole-removal appendix Sections 1–4

- Its bright-regime theorem is separate from the main dark hypotheses, and the exceptional scales are explicitly excluded only for that appendix conclusion.
- The denominator argument is valid as checked separately. The exact high-order recurrence makes B_R-B_0 uniformly L2 bounded after removal of the l=1 singularity.
- The Laplace form coefficient 1/(2pi) agrees with B_0=2 Lambda_int+1/R; restricting to window-supported traces gives the stated epsilon Poincare inequality and uniform coercivity.
- Finite-rank elimination away from the pole yields (sigma I+M)t=b. At the pole the given interior solution has the prescribed compatible trace and resonant normal derivative, so the formula reconstructs the exact connected-complement physical solution.
- For v=S E c, the variational pairing is conjugate(c*Mc), giving the positive rather than negative imaginary part for M. Real sigma then gives a nonsingular effective matrix.
- Differentiating j1(kR)/(k j1'(kR)) at R* gives derivative one, hence sigma=(R-R*)+O((R-R*)^2).

Critical errors: none. Gaps: none.

### Synchronous pole-removal appendix Section 5: uniform disk limit

- For bounded smooth loads the window L2 forcing is O(epsilon); coercivity gives the epsilon^3 energy and epsilon^2 L2 trace estimates.
- The physical scaling h=epsilon H makes the principal weak form of size epsilon^3; the uniformly bounded L2 perturbation pairs at order epsilon^4 and vanishes after normalization.
- On fixed rescaled disks, smooth metric/distance convergence is relative to the fractional kernel; Cauchy-Schwarz and the uniform energy bound control errors. The zero-extension tail outside M is O(1/M), and the separated other window contributes vanishing coupling.
- Contraction then mollification shows the limiting supported H1/2 function belongs to the closure of test functions in the disk, including the critical index.
- Weak convergence against the fixed flat form and its coercivity uniquely identify the profile and its moments. The argument applies componentwise to convergent polynomial loads after their stated amplitude scaling and to the real part inverse.

Critical errors: none. Gaps: none.

### Synchronous pole-removal appendix Sections 6–7: separate bright theorem

- For nonexceptional finite s, sI+kappa VV^T has the three stated nonzero eigenvalues. Resolvent convergence yields t0 and the real invertible map f=s(sI+kappa V^TV)^-1 g.
- A real invertible 2x2 map multiplies Im(conj(g1)g2) by its determinant, preserving nonvanishing; t0=(kappa/s)Vf gives the real nonzero coefficient D.
- The regular Poisson expansion is uniformly smooth on compact interior balls and yields the stated W0.
- The phase residual expands exactly into the displayed determinant times mu1 tau(mu2)-mu2 tau(mu1). The image of the two dot products contains a neighborhood of (0,0). If the bracket vanished, analyticity would force tau to be linear, contradicting its nonzero degree-zero multiplier.
- The real radial j1 factor contributes no phase residual; a fixed direction, compact radial interval, first-exit argument, and last-chosen fixed-screen thickening establish only the bright-regime conclusion.

Critical errors: none. Gaps: none.

### Synchronous pole-removal appendix Sections 8–10: dark and bright radiative scales; scope

- Reflection makes the dark-planar coupling exactly zero. For loads vanishing at the centers, h=epsilon^2 H and the moment pairing scale epsilon^5 yield c5=2 kappa1 C*/R*^2.
- For b_n, the odd component of g vanishes at both centers and the bilinear inverse symmetry permits use of the same first-gradient moment; the bounded t_n conclusion is restricted to s5!=-c5.
- The bright radiative quadratic limit uses epsilon^-3 measures of uniformly bounded total variation and the smooth J kernel. A nonzero c in P gives a nonzero two-point measure and positive harmonic quadratic form, hence the epsilon^6 scale.
- The text does not use those leading real coefficients to locate a pole inside its smaller radiation width, and explicitly leaves all other regimes outside that appendix conclusion.

Critical errors: none. Gaps: none.

### Physical screen/fixed-screen thickening appendix §1

- The nonresonance assumption makes the interior Dirichlet map well-defined; outgoing Hankel denominators cannot vanish at real positive arguments by the Wronskian.
- Adjacent-order recurrences give the displayed difference b_l-(2l+1)/R, and fixed-argument asymptotics make its remainder L²-bounded.
- The Dirichlet-to-Neumann kernel coefficient 1/(2π), Kelvin relation, and symmetrization give exactly the claimed B_0 quadratic form. A degree-one test reproduces eigenvalue 3/R.
- All signs use increasing-r derivatives on both sides and the outward outgoing convention consistently.

Critical errors: none. Gaps: none.

### Physical screen/fixed-screen thickening appendix §2

- Matching common H^{1/2} trace across windows, zero traces on screen, and the weak normal equality construct a finite-energy solution in the connected complement.
- Outside-window annulus interactions in the positive Laplace form give ||h||²_2 ≤ Cεq_0.
- Combining the L²-bounded remainder and small-support inequality proves coercivity on the supported space, so Lax–Milgram applies.
- The smooth load has window L² norm O(ε); testing gives q_0=O(ε³), ||h||²_2=O(ε⁴).
- Variational Green identity, positive outgoing flux, Rellich, and continuation prove uniqueness; no disconnected interior component is present.

Critical errors: none. Gaps: none.

### Physical screen/fixed-screen thickening appendix §3

- Physical geodesic rescaling h=εH gives principal energy scale ε³ and L² scale ε⁴.
- Local metric comparability controls the supported H^{1/2} norm; tails are bounded by C||H||²_2/M because H is supported in the unit disk.
- Contraction followed by mollification proves equality of the supported full-space H^{1/2} disk space and closure of interior smooth functions, including the critical index.
- Relative kernel convergence, energy Cauchy–Schwarz, weak H^{1/2} convergence, and removable tails prove the limiting bilinear form is 2|D| with the stated constant.
- Cross-window bilinear terms have size O(ε⁶), far/local mass and bounded-operator remainder O(ε⁴), all negligible against ε³.
- Uniqueness identifies each weak limit; the integral moment converges. Smooth Poisson kernels and the O(ε³) L¹ bound give the full interior C^m transmission limit.

Critical errors: none. Gaps: none.

### Physical screen/fixed-screen thickening appendix §4

- At the first j_1 zero, simplicity follows from j_1'=j_0; centrifugal min–max excludes other l≥2 first zeros and j_0 is nonzero.
- The Wronskian gives the closed-sphere derivative with coefficient -i/(kR²). Rapidly decreasing Hankel reciprocals justify all smooth dependence claimed.
- If all Neumann data had one phase, the corresponding imaginary total field would have zero Cauchy data; zero extension and the harmonic lift imply continuation, contradicted by the coefficient-one incident plane along the specified ray.
- Continuity permits choosing the two phase-independent directions nonparallel.
- Isolating l=1 in the Poisson kernel leaves a uniformly smooth compact-interior remainder; the normalized limit F has independent real and imaginary transverse coefficients.
- The positive radial factor near the origin and the invertible transverse linear map give a regular zero and boundary winding +1 after orientation choice.

Critical errors: none. Gaps: none.

### Physical screen/fixed-screen thickening appendix §5

- Positive boundary minimum and transverse derivative singular-value bounds furnish a C¹ tolerance.
- R is selected nonresonant first and then fixed while ε is selected, so the fixed-R aperture estimate is not used through a pole.
- Both approximation errors fit the tolerance; the boundary degree gives an interior zero and C¹ control makes its transverse derivative rank two.
- The normalization is a fixed nonzero scalar applied to an already constructed physical field and therefore preserves its zeros and phase circulation.

Critical errors: none. Gaps: none.

### Physical screen/fixed-screen thickening appendix §6

- Disjoint caps imply F has exactly the asserted sign pattern and nonvanishing gradient on its zero level.
- q is smooth including its flat extension at zero, strictly increasing for positive arguments, and q(b)=1 has a unique solution.
- D_η contains the screen and lies in a vanishing tubular neighborhood. Its boundary gradient is radial away from r=R and angular/nonzero at F=-bη when r=R, so it is globally smooth and one-sided.
- Each angular ray meets D_η in one interval or no interval; exterior points can move radially to the inner or outer free regions, which connect through an aperture-center cone. The full complement is connected.
- Each V_η function has zero fixed-screen trace, establishing the weak-limit inclusion.
- Logarithmic transverse cutoffs have gradient energy O(1/|logδ|); bounded H¹ truncation therefore removes the edge curves at arbitrarily small H¹ cost.
- After edges are removed, the zero trace enables localized one-dimensional Hardy estimates on both sides. Normal strip cutoffs have H¹ error tending to zero.
- Compactness of the screen and a diagonal construction provide strong recovery approximants in V_η for every V_0 function.

Critical errors: none. Gaps: none.

### Physical screen/fixed-screen thickening appendix §7

- The finite Hankel polynomial, product with its conjugate, and third-order ODE give the displayed positive A_lj coefficients; the real and imaginary DtN formulas have the correct signs and scales.
- These formulas imply boundedness H^{1/2}→H^{-1/2}, Re<Tφ,φ>≤0, and the common exact Garding inequality.
- Restriction to each closed V_η or V_0 plus compact H¹→L² embedding is a Fredholm compact perturbation of a coercive form. Homogeneous uniqueness follows from positive outgoing flux and connected-complement continuation.
- Normalized unbounded solutions, weak inclusion, and strong recovery of tests would yield a zero limit; self-testing and Garding then contradict unit H¹ norm, proving uniform bounds.
- Recovery tests identify the weak limit with the unique screen field. Recovery of that field itself and the equation for e_η prove strong H¹ convergence.
- Fixed compact sets away from the screen eventually avoid D_η; common Helmholtz equations and interior elliptic estimates upgrade convergence to every C^m norm.
- The convergence proof itself imposes no ball-interior nonresonance; it applies at R=R_* once the pole-removed screen field is constructed.

Critical errors: none. Gaps: none.

### Physical screen/fixed-screen thickening appendix §8

- Choosing η after the fixed R and ε preserves the C¹ vortex tolerance, so the actual smooth obstacle has a regular exterior zero.
- The zero lies in a cavity connected to infinity, hence in the physical exterior, and the original coefficient-one incident plane is retained.
- Fixed scalar normalization leaves Im(conjugate(U)dU)/|U|² invariant; its period is 2π times the established winding.
- Rank two gives a local smooth zero curve by the real implicit function theorem. The appendix correctly makes no claim of another equal-data obstacle or an entire closed zero boundary.

Critical errors: none. Gaps: none.

### Root dependency closure and hypothesis audit

- Root independently reconstructed the main analytic argument and denominator/pole/disk appendices; the finite-jet and screen/thickening subreviews were read and their dependency boundaries reconciled.
- Finite-jet denominator isolation is established in the supplied appendix; its exact kernel theorem supplies the required atom exclusion and support restriction.
- The fixed-screen thickening proof uses no interior-ball nonresonance in its capacity, recovery, outer-DtN, or compactness arguments, so it applies to the pole-removed screen even at R*.
- The coefficient-one incident plane is used in the smooth physical load and fixed-screen formulation; circular-window symmetry gives exact dark decoupling and individual zero masses; nonparallel centers give planar rank; complex load independence supplies the limiting independent field components and a nonzero center; small detuning gives the planar matched load; |tau|->infinity gives the limiting transformed real n field. No suspiciously unused hypothesis or extra detuning/growth assumption is required.
- All dependency deferrals in earlier main-section records are discharged. No unsupported or false line was found within the scoped theorem and complete appended mathematical dependencies.

Critical errors: none. Gaps: none.

## External references and applicability

The arXiv theorem-search tool was queried first with the referenced statements. Related hits were not treated as exact matches. The same statements were then searched with the built-in web search and the cited primary pages were inspected. Raw search responses are preserved in reference_search_raw.json. Missing exact arXiv hits were not treated as evidence of falsity.

### Finite-jet appendix §§1-8

The spherical-transfer specialization imports the separately supplied denominator-isolation appendix. The abstract finite-jet theorem is internally derived.

### Primary-source audit: spherical definitions, recurrences and fixed-argument asymptotics

DLMF 10.47 defines the spherical functions by half-integer ordinary Bessel/Hankel functions. DLMF 10.51.1-2 gives both order and derivative recurrences for j,y,h(1),h(2). DLMF 10.19(i) is fixed argument and large order, not high frequency. Half-integer substitution and the supplied fixed-argument series justify the needed adjacent ratios; compact-positive-argument uniformity is supplied by the packet's series estimates.

Sources: [1](https://dlmf.nist.gov/10.47), [2](https://dlmf.nist.gov/10.51), [3](https://dlmf.nist.gov/10.19).

### Primary-source audit: Hunter Theorem 2.10 and Corollary 2.11

Theorem 2.10 (printed p.24) gives real analyticity for C2 harmonic functions on an open set. Corollary 2.11 (p.25) assumes equality of all derivatives at one point of a connected open set. Equality on an open subset implies precisely that premise. The weak zero-Cauchy extension is locally regular by the constant-coefficient equation, and H(x,t)=exp(kt)U(x) is harmonic because Delta_x U=-k^2 U. Connectedness and the fixed-incident contradiction are correctly supplied.

Sources: [1](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf).

### Primary-source audit: Hunter Chapter 3 and elliptic regularity

Chapter 3 gives the trace and compact embeddings used on the fixed smooth ball; Theorem 3.49 applies with n=3, k=1, p=2, q=2<6. Theorems 4.30-4.31 are boundary estimates for zero-Dirichlet weak solutions on smooth domains; they can provide the needed interior estimates after smooth cutoffs, and the same chapter also gives direct interior estimates. The proof uses ordinary constant-coefficient interior bootstrapping on compact sets away from the screen, not boundary regularity across screen edges. The aperture-edge density is proved in the submission. This contextual distinction does not invalidate the application.

Sources: [1](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf).

### Primary-source audit: Chandler-Wilde–Hewett arXiv:1407.6863

The cited paper is Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens. It treats first-kind boundary-integral formulations and fractional supported Sobolev spaces for planar Dirichlet and Neumann screens. The proof correctly limits it to contextual background: neither the curved-window asymptotic nor solid-thickening convergence is imported from it.

Sources: [1](https://arxiv.org/pdf/1407.6863).

### Primary-source audit: Stefanov–Uhlmann, proof of Proposition 1

The cited author PDF (p.3) uses Rellich to infer equality outside a ball from equality of far fields and then analytic continuation. Applied to an outgoing difference with zero far field, this is exactly the uniqueness implication needed. The proof supplies connectedness of the screen/thickening complement separately. The paper's local-volume obstacle-uniqueness hypotheses and conclusion are not imported.

Sources: [1](https://www.math.purdue.edu/~stefanov/publications/obst.pdf).

### Primary-source audit: resonator route-selection references

Both sources exist. The manuscript is Duyckaerts–Grigis–Martinez, Resonance widths for general Helmholtz resonators with straight neck. The packet names it informally by two authors but imports no theorem from it or the publication list; there is no mathematical dependency to validate or replace. No resonance-width estimate from either source is used in the present two-window proof.

Sources: [1](https://gadylshin.narod.ru/publications.html), [2](https://cris.unibo.it/retrieve/e1dcb338-9216-7715-e053-1705fe0a6cc9/DuMa2016-165.pdf).

## Reproducibility and artifacts

1. Read the immutable input in prompt.md in mathematical order.
2. Reconstruct the exact spectral and variational identities, then the two disk scalings, followed by the transformed moment normalization and phase argument.
3. Independently verify the finite-jet separation/polar algebra and the fixed-screen density/Fredholm arguments using the two subreview files.
4. Compare the cited source statements and their hypotheses using reference_checks and the raw retrieval log.
5. Inspect verification.json and verification_records.json. The native payload was schema-validated before it was written.
6. Verify each named file against CHECKSUMS.sha256 with PowerShell Get-FileHash -Algorithm SHA256.

No numerical computation supports any mathematical claim in this audit. The source proof is prompt.md; the raw mathematical verification records are in verification_records.json and memory/20260908T160654Z_779bc5f31b7a/. No runtime was installed or replaced. No B-side workspace, frozen source, Git branch, canonical control state, publication, merge, or Goal status was modified. Both bounded mathematical helpers were explicitly configured as gpt-6-astra with ultra reasoning.

All declared local completion conditions are met when the verified native JSON and the accompanying round artifacts have been written. No first open arrow remains for this scoped proof. The unrestricted original obstacle problem is outside the declared done_when boundary.

