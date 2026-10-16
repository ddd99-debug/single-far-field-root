# R003/R2 independent first report: complete scoped arrival/action chain

RH_MODE=RETHLAS_ONLY. Role: fresh nonauthor reviewer R2, gpt-6-astra / ultra, depth one, no children. Parent RUN_ID: `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`. Fixed T0: `2026-10-16T11:20:10Z`; HARD_END: `2026-10-16T15:20:10Z`.

This report was reconstructed without reading R003/R1's report or receiving R003/R1 findings. Only the original problem, actual workspace instructions, the five frozen files, the explicitly assigned historical proofs, and the local primary proofs listed below were used. No verifier, Horizon, Lean, Goal, Git, broad literature survey, or control-state edit was performed. The separate auxiliary-illumination radial stress calculation was not read or used.

## 1. Finding and exact scope

I found no blocking mathematical defect in the five-file necessary-condition chain under its explicit conditional hypothesis: an original strict nested equal-data pair, at the same preselected k,d with the coefficient-one plane wave and actual inner density. The conclusions remain conditional restrictions on the actual M004 component. This is an **AUDIT_FINDING_ONLY**, not a complete N2/X2 exclusion or an original-target proof. The original target is **UNRESOLVED**; whole-problem verification and formalization are **NOT_COVERED**.

The source-boundary probability construction, the particular angular measure and its genericity, the common source action, and the quadratic deck identities fit together without changing the source or discarding a phase. Normalization properness is used only over compact subsets of the full exterior product. No properness or finite degree of a coordinate projection is needed. No bound on all ends, all logarithmic decks, or all source kernels is inferred from almost-everywhere measure statements.

Two presentation details deserve explicit recording, but neither changes the scoped conclusion: the conventional harmonic-conjugate period of a positive logarithmic Green function is -2pi on a positively oriented small loop, and the Green comparison in the injectivity argument also permits additional positive logarithmic poles. Section 5 below records the precise interpretation and the elementary comparison. These are reviewer reconstructions of the existing argument, not independently approved new results.

Exactly one first unsupported implication toward complete N2 remains:

> The complete actual source-boundary relations, including both phase zeros, finite actual sheet, the common real action, the coupled moments and harmonic-measure marginals, and the almost-everywhere genericity restrictions, cannot support the arrival probability measure of the actual M004 component for the original unit-plane-wave source.

No contradiction, sign theorem, nonzero action constant, positive corner mass, or forced forbidden diagonal point has been established. Failure to establish this implication is missing evidence, not a counterexample to it or to the original theorem.

## 2. Frozen inputs and reading boundary

The original input is `data/cb2d/CB2D-R001-20261016.md`, read in full before mathematical assessment. Its SHA-256 is `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`.

All five manifest hashes and byte counts match the actual frozen files:

| Frozen file | Bytes | SHA-256 |
| --- | ---: | --- |
| A_BOUNDARY_MEASURE_001.md | 19667 | `8d1b0caa1b2babee5718bf20466f82c22933fb7d5280142c2a3452ddf2e00208` |
| M_ANGULAR_ARRIVALS_001.md | 13880 | `5af2132d1a9fe2d31d9995a744b34f2e4fa7e910b13ff5c48ea9d8063f3c3ffe` |
| B_SOURCE_ACTION_002.md | 12725 | `a9c60f0c8f7c7d9d3a813863bb95f4f1e91e0ccab8895d363b6054497bb8a525` |
| M_ACTION_DECK_COCYCLE_002.md | 6457 | `15eb5b805c2e0255623e5649e854f35304ad32bb6d9db5158676f1e445f56d4a` |
| M_GENERIC_SOURCE_ARRIVALS_003.md | 5323 | `a532186f0cf18e7154f716290ae635503cc6f06f256ac1246f3b907e6738e9e8` |

The manifest SHA-256 is `bb48e74cf79a46f9ac5b6c5239a1fa4fd8e42eca6ffa9f6cd85ba7d8155dae59`. Actual measured results are in `runtime/R2/MANIFEST_CHECK.json`. The append-only `runtime/R2/READ_LEDGER.jsonl` records complete historical-file hashes and actual reading ranges. A consolidated copy is appended below.

The R002 L report was read for its precise historical audit boundary, then the arguments needed here were reconstructed. Its discussion of other source chains does not make those chains dependencies of this R003 audit. In particular, unread C138/C139 physical theorems, Hardy/M012/M013 chains, and the isolated-end addendum are not imported. The present measure and action arguments do not use the isolated-puncture exclusion.

## 3. Original source and M004 foundation

The original k>0 and d are fixed before choosing either obstacle. The incident field remains p=exp(ik d.x), with coefficient exactly one. The density is q=partial_nu U for that same actual inner field U=p+s; it is not an independent loading. The reflected phase U# is the conjugate physical field continued in exchanged characteristic variables, not a second outgoing experiment. All of both walls, the complete far field, and every resonance remain in the hypothesis.

The source interface is U=p-Sq, with Phi=(i/4)H_0^(1) and F(theta)=-integral exp(-ik theta.y)q(y)ds. In a strict nested pair the common unbounded fluid is the outer exterior. Rellich equality there and the actual trace of U across the outer wall, which lies inside the inner exterior, give the whole outer zero wall. This does not assert field equality on hidden-fluid cells in a general nonnested configuration.

The inner material is the bounded Jordan interior. Its ordinary plane exterior G has fundamental group Z, represented by a positively oriented loop around the material; adding infinity changes that topology. Inverting at a point a0 inside the material gives a bounded smooth Jordan domain after adding the origin. The usual Jordan-disk topology identifies its punctured version with the plane exterior and the winding generator. No simple connectivity of G itself is used.

For a in Gamma, (z-a)/(z-a0) has zero winding on G: the winding of an exterior loop is constant on the connected closed material. Thus the logarithm l_a, normalized to zero at infinity, is single-valued. The entire Bessel series J and regular kernel E give the exact source decomposition

    H=-integral_Gamma J((z-a)(w-conj(a)))q(a)ds,
    U=V-H ell/(4pi),    exp ell=(z-a0)(w-conj(a0)),
    U#=V#-H# ell/(4pi).

The full original plane remains in V; the two separate logarithmic source terms and the regular E term remain. A positive logarithmic deck changes both phase fields by -iH/2 and -iH#/2. The opposite windings of a physical loop produce no deck change.

For completeness, M004's actual component is not an arbitrary determinant component. F is nonzero, since F=0 would force s=0 and then a nonvanishing plane wave to vanish on the whole original wall. The compact-source Bessel asymptotic gives the four distinct frequencies c-1,c+1,1-c,-1-c for c=d.theta outside {-1,0,1}; frequency averaging excludes an identically zero determinant VH#-V#H. The actual outer-source pairing gives integral q_+ conj(H)=-||F||_2^2/(2pi), so H is nonzero on a starting outer-wall arc. A smooth zero arc of the analytic physical field is analytic, including its critical zeros, by the lowest planar harmonic homogeneous polynomial and the analytic implicit-function theorem. These facts select a genuine common-zero germ inside Omega=G x G*.

Normalize its irreducible analytic determinant component C to nu:S->C. Local finite branch disks give a finite proper normalization into the closed analytic C and hence into Omega. This is properness to the complete base product, not to either coordinate. On S, R=4pi V/H is meromorphic, agrees with the actual physical logarithm on the starting germ, and exp R=P by the identity theorem off the discrete zeros of H. At any such zero, R'=P'/P excludes a pole. Both identities V=HR/(4pi) and V#=H#R/(4pi) extend through it. Thus the full connected S has the canonical actual logarithm and both actual phases vanish there. Interior singularities do not justify switching branches; normalization distinguishes them.

This reconstructs the exact M004 boundary needed here. Its historical author status does not by itself certify this reconstruction, and this audit does not promote its unpaid global endpoint conclusion.

## 4. A: exhaustion probability, support and harmonic marginals

Let a closed disk of radius rho about a0 lie in the inner material. Set c=2log rho and

    f=rho/(z-a0), g=rho/(w-conj(a0)), h=1/(1+R-c).

All three are nonzero bounded holomorphic functions with modulus below one, because Re R=log|P|>c. In particular h uses the actual R and is not a freely chosen logarithm. S is noncompact because its coordinate functions are nonconstant on the original wall germ.

A smooth proper exhaustion of S exists, and averaging a nonnegative proper exhaustion with its antiholomorphic pullback preserves properness. Regular sublevels, followed by the component containing the fixed pole s0, give connected smooth compact exhaustion boundaries, invariant under the involution when desired. The local Poisson replacement proof of Perron harmonicity is valid. The exterior tangent disk barrier in A.1 is negative harmonic on the local domain, vanishes only at the contact point, and can be truncated to a global barrier. Thus the continuous Dirichlet solution on each compact bordered surface and its positive evaluation functional are available. Sunder's compact-metric Riesz theorem applies to give probability measures omega_n.

For j=f,g,h, -log|j| is nonnegative harmonic. Its harmonic mean is exactly its value at s0. Markov gives the stated logarithmic tail bound. The weak-limit inequality is used in the correct direction: for an open coordinate sublevel, mu(open)<=liminf mu_n(open). Sending epsilon to zero proves that no limiting mass is carried by F=0, G0=0, or H0=0. This excludes infinity only as a mass carrier; it does not exclude every escaping sequence.

At every remaining limit, the reciprocal formulas recover finite z,w,ell. If its base were inside Omega, a small reciprocal-coordinate neighborhood would have preimage contained in nu^{-1}(K) for one compact K inside Omega. Exhaustion boundaries eventually avoid that compact set. Such neighborhoods carry no limit mass. Hence at least one base coordinate is on its genuine source wall, including the corner where both are.

The actual source integrals have joint one-sided smooth traces on each finite product boundary chart. The reason is structural: there is a sum of single logarithms, not a product of singular logarithms. For the differentiated Cauchy term, subtract the source value in arclength coordinates; the numerator is O(|s-s0|), while the denominator is bounded below by a constant times sqrt((s-s0)^2+t^2). The residual short-arc integral is uniformly O(delta), and the constant part has the explicit one-sided index. Integration by parts transfers higher kernel derivatives to smooth densities. The other characteristic variable is a smooth parameter. The undifferentiated local logarithms have uniformly vanishing O(delta(1+|log delta|)) integrals. This pays arbitrary approaches, including tangential approaches and corners, without continuation through the material. It is enough to pass both exact phase equations and exp ell=P to every finite supported trace, even at H=0.

Holomorphic polynomial moments follow by harmonic mean and weak convergence. The plurisubharmonic inequality follows by comparison with the harmonic extension on each exhaustion domain and continuity on the compact polydisk. No unbounded source kernel is integrated by that argument.

The swap/conjugation involution preserves the actual selected germ and hence its irreducible component. It lifts to the normalization and fixes the real wall lift. The identity theorem gives R(tau s)=conj R(s), so the compact coordinates and the limit probability have the stated involution. Reflection exchanges the two source faces; their union has full mass. Inclusion-exclusion gives each face mass (1+corner mass)/2, hence at least one half.

For nonnegative continuous b on the source wall, the bounded exterior harmonic extension u_b is obtained in the inverted smooth Jordan domain and is continuous at infinity. Its pullback by z is bounded harmonic on S. Testing exhaustion means and passing to the compact reciprocal-coordinate limit gives integral u_b(z)dmu=u_b(z0). Dropping the nonnegative contribution away from the z face yields nu_z<=omega_G^{z0}. This is a measure-order statement, not merely a test on individual points. It assumes no density theorem for harmonic measure.

## 5. M: disk cover, angular limits and genericity

The topological universal cover exists for the connected surface S and inherits its complex structure. The pullback of f is nonconstant bounded holomorphic. Therefore its simply connected cover has hyperbolic type and Huang Theorem 3.3.4 applies, giving a holomorphic cover pi:Delta->S with pi(0)=s0. No covering degree or end classification is inferred.

I checked the actual source proof in Huang sections 3.2-3.3. Its printed formulas must not be copied literally. In the continuous Dirichlet Perron family the boundary requirement is an inequality, not the printed equality. In the Green bound the exterior comparison is v-C_r omega_r, not v-C_1 omega_r; then C_1<=C_r lambda_r and C_r+log r<=C_1 give C_r<=-log r/(1-lambda_r). The Green function is positive, and g+log|phi| has a removable harmonic singularity. The disk automorphism denominator needs complex conjugation, and the comparison uses -log absolute value. Huang's general assertion 3.2.7(1) about bounded harmonic functions is not needed or imported.

Two precise explanatory expansions of M's corrected argument follow. These are reviewer-authored explanations, not a separate independently reviewed repair theorem.

1. If G_p=-log|t|+a harmonic remainder, its usual harmonic conjugate has period -2pi on a positive loop. Consequently exp(-G_p-iG_p*) is single-valued and has a simple zero at p. The sign of the integer period does not change single-valuedness. M's phrase giving a positive 2pi conjugate increment should be read with this orientation convention made explicit.
2. In the comparison G_q<=-(1/n)log|B_q(Psi_p)|, the right side may have additional positive logarithmic poles before injectivity is known. This is allowed. Every compactly supported Green-Perron competitor v satisfies v-h<=0: v-h is subharmonic off the extra poles, tends to -infinity at them, extends with the correct bound at q, and is nonpositive outside a compact set. The maximum principle applies. Taking the envelope gives the comparison without presupposing injectivity. Interchanging p and q gives equality at p in the bounded holomorphic quotient B_q(Psi_p)/Psi_q, hence that quotient is constant of modulus one. The sole zero of Psi_q is q, so Psi_p is injective. Its image is a simply connected proper plane domain, and the planar Riemann mapping theorem finishes the stated hyperbolic uniformization.

M's bounded-function Fatou proof is adequate: the coefficients are square summable by Parseval, the L2 boundary function has the correct Poisson integral, and the dyadic Poisson estimate gives convergence in every fixed Stolz cone at its Lebesgue points. Applying this to f,g,h gives simultaneous angular limits almost everywhere.

The no-growth angular uniqueness lemma was checked independently. Uniform convergence on a compact positive-length subset E0 is obtained by Egorov. The cone union plus an interior disk is a connected domain U where F is bounded and tends uniformly to zero at its unit-circle boundary E0. At an interior boundary point of U an angular interval of size comparable to 1-|z| misses E0, so the Poisson integral v of 1_E0 is bounded there by 1-c. Therefore log(|F|/M)+N(v-(1-c)) has nonpositive boundary limsup everywhere and is bounded above. The bounded-domain maximum principle, followed by N tending to infinity near a density point where v>1-c, forces F to vanish on an open set. This pays the argument without importing Krantz's abbreviated Lipschitz boundary transfer. The conclusion uses angular, not merely radial, limits and requires no Hardy growth assumption.

The nonzero f,g,h consequently have nonzero angular limits almost everywhere, giving finite z,w,R. If a finite limiting base were interior to Omega, proper finite normalization would trap the connected radial tail in a branch neighborhood over a finite fiber, and shrinking neighborhoods would force convergence to one s in S. An evenly covered coordinate disk about s would then force the radial tail in Delta to converge to an interior point of Delta. That contradicts its boundary endpoint. Here nu is proper; pi is used only as a local covering. The argument does not assume pi or a coordinate projection is proper.

At finite limits a local logarithm L0 of P exists. R-L0 belongs to 2pi i Z and is eventually a fixed integer on the connected tail. The same one-sided source trace argument then gives both full actual zero equations on that actual sheet. For a fixed entire Q with Q|C not identically zero, its pullback to Delta is holomorphic and has angular limit Q(b,c). The no-growth lemma makes Q(b,c)=0 a null event. This works for H,H# and for any fixed countable list of such Q, not an uncountable list.

Lifting the real involution to Delta fixing zero gives an antiholomorphic automorphism, an involution by uniqueness of the lift. It preserves normalized circle length. Thus the angular arrival measure is a reflected probability with the same face-mass identity and the coupled polynomial moments.

The angular measure is not asserted equal to every A exhaustion weak limit. M_GENERIC explicitly proves harmonic-measure domination for this same particular angular measure by bounded harmonic pullback and dominated convergence. If the A plurisubharmonic inequality is also desired for this measure, the disk submean inequality and bounded convergence for continuous functions on the compact polydisk give it directly; this last sentence is a reviewer-authored explicit observation, not a claim that M stated equality of the two measure constructions.

## 6. B: exact source action and every finite arrival

Let X be the logarithm pullback exp ell=P over Omega. The two positively oriented exterior generators give pi_1(Omega)=Z^2 and P_*(m,n)=m+n. The map is onto, so the pullback cover is connected; its fundamental group is the kernel {(m,-m)}, generated by a physical loop x->(z,conj z,log|z-a0|^2). X is not simply connected. This exact kernel, not a nonexistent simply connected logarithm cover, is what permits the period test.

For alpha(f,g)=g(f_z dz-f_w dw)-f(g_z dz-g_w dw), differentiation gives

    d alpha=-2(g f_zw-f g_zw) dz wedge dw.

The Helmholtz equation makes it closed. The complete physical inner wall has U=U#=0; smooth exterior parallel loops represent the generator and their alpha-period tends to zero by C1 trace regularity. Closedness makes each such period identical, so the generator period and then every period are exactly zero. Path integration gives the global holomorphic primitive Psi.

Both fields vanish on the canonical lift of connected S, so dPsi restricts to zero and Psi is constant there. Normalize that constant to zero. On the physical slice,

    alpha(U,U#)=-2(j_x dy-j_y dx), j=Im(conj(U) grad U).

This sign agrees with d_minus f=i(f_x dy-f_y dx). Thus Psi is real on the physical connected exterior and has one real constant c_- on the whole physical inner wall. Under swap/conjugation d_minus contributes a minus sign and exchanging the two fields contributes another; alpha and normalized Psi are real under this involution. None of this forces c_- to vanish or have a sign.

At any finite closure point with finite ell, choose a local logarithm chart and its eventual fixed sheet. The U,U# coefficients of alpha extend continuously by the C1 source trace argument. The local exterior product, including a corner, is bilipschitz equivalent to a product of half-neighborhoods. Any two interior points can be joined in a slightly larger chart by a path with length bounded by a constant times their distance. Integrating the bounded covector gives a locally Lipschitz primitive and a unique continuous trace. This argument covers arbitrary approaches, not only rectifiable paths on S. Since Psi=0 on S, every finite finite-sheet arrival has trace zero. There is no transport of oriented periods through a probability weak limit.

On a fixed z-source face, dz=0 gives alpha=f dg-g df. Starting at the physical inner corner with value c_- and ending at the actual arrival with value zero gives exactly B's mixed action -c_-. The displayed mixed integral U^{ie} and its arc correction are both retained. When both endpoint phase values vanish, integration by parts gives 2 integral f dg, not an absolute square. Different paths giving the same actual lift have the same primitive difference; changing total deck changes the endpoint in X and is not permitted.

At a source corner, use the unwrapped actual source path u to t_lift. The traces are U=(i/2)A(v), U#=(i/2)B(v), with the full moving-endpoint integrals. A positive full source turn adds -H and -H# to A,B, consistently with the original -iH/2 deck law. Since dw=0,

    alpha=-1/4 (B A'-A B') dv.

This verifies the sign and factor in (C8). The derivative has the local q(v) term because J(0)=1 and the complete integral of partial_z J multiplied by gamma'(v). Intermediate turns alter the whole integrand and cannot be replaced by a final correction alone. The common action is -c_- at every such corner of this same connected component, but may be zero and has no established positivity.

Boundary-based period statements can equivalently be read as limits of interior paths; uniqueness of the primitive traces pays that convention. They do not assume that a boundary point itself belongs to X.

## 7. M: quadratic deck law and source-loop constants

Write omega=alpha(U,U#), gamma=alpha(U,H#)-alpha(U#,H), theta=alpha(H,H#). All are closed by Helmholtz. Theta is entire on contractible C^2 and has an entire primitive T. The physical-generator omega period is zero as above. On the original wall,

    gamma=i(H# q-H conj(q))ds.

The two physical source pairings both equal -N, N=||F||_2^2/(2pi)>0, so the gamma period is i(-N+N)=0. This uses equality of the integrals, not any pointwise sign. Hence Sigma exists globally on X and has the same type of finite one-sided trace. Fix T(P0)=Sigma(P0)=0 at the physical inner basepoint and Psi(P0)=c_-.

Bilinearity and antisymmetry give exactly

    T_n^*gamma=gamma-i n theta,
    T_n^*omega=omega-i n gamma/2-n^2 theta/4.

Integration for one turn gives constants a,b. Summing the one-step recursion gives

    Sigma(T_n)=Sigma-i n T+n a,
    Psi(T_n)=Psi-i n Sigma/2-n^2 T/4-i a n(n-1)/4+n b.

This identity extends to negative integers by the same recursion, not a new branch selection. The actual reflection fixes omega,gamma,theta and their real-base normalized primitives, and conjugates T_n to T_-n. Evaluation at P0 yields a=iA with A real and Re b=A/4. Writing b=A/4+iB gives the frozen quadratic law and its equivalent K=T-A,J=Sigma-2B form. K and J are invariant under the stated real involution; this means their values are real on the physical fixed locus, not at arbitrary complex points.

The exact constants are fixed by the lifted positive deck path:

    iA=integral_lambda gamma,
    A/4+iB=integral_lambda omega.

They are not adjustable source coefficients. These integrals are not evaluated in the frozen file or in this audit. N is nonzero but cancels in the physical gamma period; it cannot simply be substituted for A or B. No cubic term appears. The equality Psi=0 on S imposes neither J=0 nor K=0.

## 8. Generic source addendum and physical diagonal

For the particular angular measure, the bounded harmonic mean argument already establishes nu_z<=omega_G^{z0}. Ordinary harmonic measure has no point atoms: after inversion, compare data supported near a boundary point a with log(R/|y-a|)/log(R/epsilon) outside its epsilon disk, with R larger than the diameter. The comparison is nonnegative and at least one on the artificial inner boundary. Its value at a fixed pole tends to zero. Regularity of the finite Borel measure then gives zero mass to {a}; finite sets are null.

The R001 B proof was checked through its actual local mechanism. A harmonic function with zero data on the selected smooth wall arc and positive remote data yields conformal flattening with nonzero derivative by Hopf. Odd reflection produces a weak equation with bounded even potential, not a physical continuation through the material. The half-integer Fourier-Carleman multiplier is bounded below by tau/2, and the inner-cutoff limit plus absorption proves boundary finite order. The leading planar harmonic term is c Im(s+it)^m, so the real normal trace is cm s^(m-1)+o(|s|^(m-1)). Its zeros are isolated, hence finite on the compact original wall.

Every fixed real phase projection Re(exp(-i alpha)U) is nontrivial because its nondecaying incident cosine cannot be canceled in the whole far exterior by the decaying scattered field. Consequently every fixed phase's normal-zero set is finite. Domination makes each such set null for the z-face marginal, and a countable list can be removed simultaneously. The complex q-zero set is contained in the alpha=0 real-normal-zero set. This is historical reuse of R001 B sections 1-5; no new boundary-jet theorem or phase-proportionality assertion is made. The R001 root erratum restricts rescaling the selected leading coefficient to nonzero real scalars; that separate two-phase-order construction is not needed here.

The M008 physical-diagonal barrier was independently reconstructed. Its joint one-sided C2 source extension gives, in tubular coordinates,

    U0=q(s)/2 (t_z+t_w+2i delta)
          +O((t_z+t_w+|delta|)^2).

When q is nonzero, the linear modulus controls t_z+t_w+|delta| and excludes exterior-product zeros near the diagonal. When H is also nonzero, R=4pi V/H tends to the physical local logarithm; its discrete sheet difference is then zero nearby. Thus no point of C approaches that regular physical diagonal corner. The angular measure has q nonzero on its source face and H,H# nonzero almost everywhere, so its physical diagonal mass is zero. This says nothing about off-diagonal corners or mixed-source-face arrivals, and does not assert all exceptional diagonal ends are absent.

## 9. External results: exact imported statements and applicability

1. **Compact-metric Riesz representation.** If X is compact metric and T:C(X,C)->C is complex linear and nonnegative real on nonnegative real functions, there is a unique finite positive Borel measure m representing T; m(X)=T(1). `paper_id=Sunder-Riesz-2007`, `theorem_id=2.1`, arXiv not applicable. V. S. Sunder, *The Riesz representation theorem*, September 12, 2007. Local text lines 1-276 were read, including the complete compact-metric proof and uniqueness. Here the spaces are compact smooth exhaustion boundaries and the closed polydisk; positivity and normalization are established directly.
2. **Hyperbolic uniformization.** A simply connected Riemann surface admitting a nonconstant bounded subharmonic function is biholomorphic to Delta. `paper_id=Huang-Complex-Variables-II`, `theorem_id=3.3.4`, arXiv not applicable. Xiaojun Huang, *Lectures Notes on Complex Variables II*. Sections 3.2-3.3 were read in the local range 2681-3030. The surface used is the simply connected universal cover, with an explicit bounded nonconstant holomorphic function. The corrected proof and the unused erroneous general harmonic claim are identified in section 5 above.
3. **Angular uniqueness with no growth hypothesis.** A holomorphic function on Delta having nontangential limit zero on a positive-length subset of the unit circle is identically zero. `paper_id=arXiv:1608.08685`, `theorem_id=Proposition 5.3 and Remark 5.4`, `arXiv_id=1608.08685`. Steven G. Krantz, *Uniqueness Properties of Hardy Space Functions*. Lines 476-620, including the surrounding theorem and full proposition proof, were read. Only the one-variable no-growth statement is relevant; the candidate supplies the direct cone/Poisson proof checked above. No several-variable theorem or Hardy-space hypothesis is imported.
4. **Cover existence and lifting.** Every connected manifold admits a connected simply connected covering; a Riemann surface's cover has the unique pulled-back complex structure. A covering lifts paths uniquely, and continuous maps from simply connected locally path-connected domains lift uniquely after specifying a point. `paper_id=Rainer-Riemann-Surfaces-2018`, `theorem_id=3.12, 3.14, 4.2, Corollary 4.3`, arXiv not applicable. Armin Rainer, *Introduction to Riemann Surfaces*, June 17, 2018. Lines 481-940 were read with the complex-structure, path-class, and lifting proofs. The local chart construction of the complex structure is explicit in M. Rainer's unrelated proper-map degree theorem was not applied to either coordinate of S.

The historical source expansion and real Bessel asymptotic are exactly the displayed dependencies in the assigned I/M004/L proofs: DLMF 10.8.E2 and fixed-order positive-real 10.17.E3 with its remainder. No fresh claim to have read their primary web pages is made in this audit. Their formulas, source signs, compact-source substitutions, and four-frequency consequence were reconstructed from the paid local chain. The boundary-jet and source-trace arguments used here are supplied directly in the fully read historical files; no unread analytic-wall or C033 theorem is substituted for them.

## 10. Errors, missing evidence and exclusions

**False mathematical claim found within the stated five-file conclusions:** none. The small Green-conjugate orientation wording and extra-pole comparison precision are recorded above. The latter is the same Perron maximum-principle comparison, with no added hypothesis or source change. Newly expanded reviewer arguments in this report have not received a separate independent audit.

**Missing evidence toward exclusion:** the single first open implication in section 1. In particular the deck constants and c_- need not be nonzero by any displayed argument; no action has been made positive. The probability mass lower bounds on faces do not force corner mass, much less physical diagonal mass. The harmonic measure null statements do not control every topological end. The complete pointwise source expressions do not become integrable term by term from bounded moments.

**Not covered:** general nonnested X2, hidden-fluid propagation, a reduction of every original pair to strict nesting, all end classifications, formalization, independent review of new reviewer supplements, whole-target proof verification, and any global promotion in canonical state. No resonance was removed, and none of these missing results was silently assumed.

## 11. Reproduction and freeze

Recompute the frozen manifest hashes. Read the original problem and every full historical file listed in the read ledger. Verify the actual source branch and M004 quotient before treating C as an actual common-zero component. Check the negative-log harmonic estimates, full finite boundary support, and one-sided source regularity. Check disk-cover applicability, angular uniqueness, and interior-limit contradiction without coordinate properness. Compute pi_1(X), both physical periods, and the signs in the mixed/corner action before iterating the deck law. Finally apply the fixed-phase finite-zero theorem and M008 only to the particular angular measure and its physical diagonal.

The frozen report's hash and UTC are recorded separately in `FIRST_REPORT_FREEZE.json` so that no self-referential checksum is required. `RESULT.md`, `STATE_DELTA.json`, `DEPENDENCY_GRAPH.mmd`, and `CHECKSUMS.sha256` carry this lane's delivery boundary. No canonical control file is modified. The complete public report is appended to native memory under scope R003/R2 before conclusions are dispatched.

## Appendix: actual source-reading ledger

| Workspace-relative path | Actual read range | SHA-256 |
| --- | --- | --- |
| AGENTS.md | all | 8c1464eb610729e451b0aefedfbba126b30d1c48ec0fd943f9ca9cdbd53b38d8 |
| data/cb2d/CB2D-R001-20261016.md | all | 6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876 |
| data/cb2d/CB2D-R001-20261016.refs/R001/results/math/B/BOUNDARY_JET_PROOF_001.md | all | 920a90a48c2643287085ea7c3b9582de48992db12105e5215df07db0bb1c46af |
| data/cb2d/CB2D-R001-20261016.refs/R001/results/math/ROOT_ERRATA_001.md | all | f6c99f92f12b675e4265ce6eaf3b80b22389a675ad343fcec34bc5ca1440bfb5 |
| data/cb2d/CB2D-R001-20261016.refs/R001/results/math/ROOT_TWO_PHASE_CONTACT_001.md | all | 6f54443c03600591c54ce05f1ec1fb2bdf3e2662127ea2383c3f5a2e9eb27d7b |
| data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md | all | e6f55def0a64e49d7b0180d9492a5f66aed21187eb769c8b5eb896824da801dc |
| data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/L/FIRST_REPORT.md | all | 98f6bc5bde69e222353f0a4ad2fa4a9aa8bfae33909a67fac7ddf9a7f410e96c |
| data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md | all | f2f9683713a76ecf89fe7ea2d066152b1ed5b9d6e0161aa29a50f127988890e3 |
| data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md | all | 1bda437630ff3671790a918fe82fb9d48010cbab29efc9c1dc4c75798f790e6f |
| data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md | all | 780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea |
| results/cb2d/CB2D-R001-20261016/literature/M/krantz_1608.08685.txt | 476-620; 1-38 additional provenance metadata | e74a0bc983201b51c27af8f33f964a2679a2bbd530d649d6fa64fc9e6b75670f |
| results/cb2d/CB2D-R001-20261016/literature/M/rutgers_complex_variables.txt | 2681-3030: complete sections 3.2-3.3 and lead-in; 1-38 additional provenance metadata | 143f482f8eecac614675eb838a1d67f9e717bcd29c68219086783e6732ceb40c |
| results/cb2d/CB2D-R001-20261016/reviews/joined_scope/frozen/A_BOUNDARY_MEASURE_001.md | all | 8d1b0caa1b2babee5718bf20466f82c22933fb7d5280142c2a3452ddf2e00208 |
| results/cb2d/CB2D-R001-20261016/reviews/joined_scope/frozen/B_SOURCE_ACTION_002.md | all | a9c60f0c8f7c7d9d3a813863bb95f4f1e91e0ccab8895d363b6054497bb8a525 |
| results/cb2d/CB2D-R001-20261016/reviews/joined_scope/frozen/M_ACTION_DECK_COCYCLE_002.md | all | 15eb5b805c2e0255623e5649e854f35304ad32bb6d9db5158676f1e445f56d4a |
| results/cb2d/CB2D-R001-20261016/reviews/joined_scope/frozen/M_ANGULAR_ARRIVALS_001.md | all | 5af2132d1a9fe2d31d9995a744b34f2e4fa7e910b13ff5c48ea9d8063f3c3ffe |
| results/cb2d/CB2D-R001-20261016/reviews/joined_scope/frozen/M_GENERIC_SOURCE_ARRIVALS_003.md | all | a532186f0cf18e7154f716290ae635503cc6f06f256ac1246f3b907e6738e9e8 |
| results/cb2d/CB2D-R001-20261016/reviews/joined_scope/frozen/MANIFEST.json | all | bb48e74cf79a46f9ac5b6c5239a1fa4fd8e42eca6ffa9f6cd85ba7d8155dae59 |
| runtime/A/downloads/Rainer_Riemann_surfaces.txt | 1-38, 550-940; 481-550 additional complex-structure and uniqueness-of-lift proof | 42a0838d3a88f0ea4dfe18a9727e4dcea15fed165d558121be86195c40379cfd |
| runtime/A/downloads/Sunder_Riesz_representation.txt | 1-276 | 26df86cccc405b0b0886e985a0d255c35eefdeebe3f427127a6cc76d755d837c |

This table consolidates the append-only reading ledger; full-file ranges include every line. The initial combined L/B output was clipped by the display budget, so both complete files were read again individually before the complete-read entries were recorded.

Terminal verdict: CHECKPOINT
