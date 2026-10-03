# AUTHOR C — finite-step complexification and interpolation check

AUTHOR_RESEARCH. This independently checks the lead FINITE_STEP_INTERPOLATION_TEST_001 and A DERIVATIVE_INTERFACE_001 against the complete C095 source. It is not independent nonauthor acceptance. The result below is a conditional regularity upgrade of the SAME old iteration, retaining its exact whole inverse/certificate and corrected analytic estimates. It does not establish the seed root or G1 by itself.

## Dependency boundary

Required old statements, with their proofs read: an:cfie and an:variational (bounded holomorphic physical exterior solution/conormal near real spheres); an:rotation and corrected an:leibniz with r=0,4 and differentiated inputs; an:propagation with all actual area/gauge factors; an:normal-bounds including b_R; an:real-inverse with variable D_n(Q); an:conformal-correction; an:complex-Q; an:local-input-bounds; an:iteration. These require the exact full seed inverse an:hilbert-inverse and its original finite certificate plus complete tail, not a favorable prior verdict. The erratum and supplement001 editorial_scope have both been read. No arbitrary-order angular estimate is extracted from twelve derivatives.

The old complex-Q residual lemma ALONE does not supply the assertion below. Its Green construction and the old real inverse must be combined as follows.

## A full one-step extension with a polynomial loss

Let S=(Phi,Q,c) be any REAL iterate in a smaller closed version of the old uniform neighborhood. The real parameters theta=(t,u,chi) range in a compact slightly enlarged local box. Retain a positive distance to the old geometry, modulus, b_R, and inverse boundaries. Let H be its current geometry width. For delta>0 small set T=H-2delta and sigma=T-log(1/Q), using the real center Q. Take sigma in the same compact positive width range as the old inverse.

Claim: the entire selected correction, restricted to output geometry width H-8delta, has a bounded holomorphic complexification on a state-and-parameter ball of radius c delta, with a fixed c>0. Its norm is at most C delta^(-15) (increase this to C delta^(-P) for any fixed larger integer P if using equivalent chart norms). On a concentric half ball its derivative is at most C delta^(-16). Constants are independent of the iteration index and real center in the stated compact neighborhood. The output comprises Phi_new,Q_new,c_new. No small complex residual is asserted.

Proof details follow; the domain margins are part of the assertion.

1. Complexify the real state Banach space rather than conjugating moving parameters. For a coefficientwise family F, its reflected family is Fminus(z,theta)=overline(Fplus(bar z,bar theta)) initially for real states and then by analytic continuation of coefficients. Thus uminus=u-iv, Qminus=Q, and (exp(i chi))minus=exp(-i chi). The two geometric copies coincide because the original geometric coefficients are real. The companion operator is the incoming kernel exp(-iR)/(4pi R), continued on the SAME geometry and Q. It is an analytic device, not another physical incident.

2. In the complex ball, |log Q'-log Q|<=c1 delta. Choose c1<1/8. The varying terminal width T'=sigma+Re log(1/Q') lies between T-c1 delta and T+c1 delta. Thus it is strictly below H-delta. Evaluate the original Green/variational construction there, in the fixed space C([0,1],A_sigma^(1/4)); its conjugation is (Q')^(-x N), never (Qbar)^(-x N). The normal construction is performed at p=1/4 and p+4 using the corrected rotated estimate. Its fixed finite map derivatives, potential and conormal bounds are uniform, since the geometry has the spare H-(T+c1 delta)>delta width. The analogous incoming constructions have exactly the same absolute bounds; low H_l^- denominators stay nonzero near the positive compact radial segment and high degrees are controlled by the same uniform radial asymptotics. Holomorphy follows from the fixed-space Green series and dense finite-vector Cauchy argument used in an:complex-Q. Neither the operation Q^N nor its derivative is asserted bounded in an unshifted angular space.

3. The actual normal factors and their reflected companions, finite source/control traces, and their products consequently have uniformly bounded norms at the required varying widths. This is the old p+3 normal/multiplier estimate, not a product estimate on an undifferentiated Sobolev input. The incoming/outgoing real projection is the holomorphic algebra

       R F=((u+iv)Fminus-(u-iv)Fplus)/(2iv),
       S F=(Fplus-Fminus)/(2iv).

   The fixed denominator 2iv is harmless. The b_R reciprocal is retained by shrinking the complex ball about the real center: the raw normal maps are bounded holomorphic on the c delta ball, hence their derivative on the half ball is O(delta^-1). The real-center margin |b_R|>=beta0>0 on the whole required ellipse then persists on a smaller c2 delta ball. This step applies to the complete multiplier norm as well as its supremum. It never divides by either complex normal.

4. Normalize every high row by D_n(Q',u')=(Q'/Qbar)^(n+1)D_n(u'), retaining the two unnormalized low coordinates. Before inverting the augmented operator, all its normalized pieces are bounded holomorphic operators on the ONE fixed A_sigma space. For example Q'^(-N) times an output multiplier times Q'^N is bounded by that multiplier's norm at sigma+Re log(1/Q'); this is a transported multiplier estimate on full coefficient matrices. The normalization's finite row shift adds bounded powers of Q'. The finite D_n(u') remain separated from zero; the tail ratios are controlled by the exact old denominator estimate and its polynomial u dependence. The complete reflected products use the same real-diagonal continuation Q', so no mismatch of bar(Q') and Q' creates an exponential multiplier. Controls use their ACTUAL traces, hence G_j generally are not P_j here.

   The raw normalized operator has a uniform bound C0 on the c2 delta ball by the preceding estimates. Its difference from the operator at the real center is at most C1 ||Delta state||/delta by the operator-valued Cauchy estimate. The real center has the uniform complete augmented inverse norm M0 from an:real-inverse, at this sigma. On a smaller c3 delta ball with M0 C1 c3<1/2, its Neumann inverse is holomorphic and bounded by 2M0. This step supplies the FULL inverse extension missing from an:complex-Q alone. The same construction applies to the normalized shape-only high inverse when needed. All tail-to-core couplings are retained.

5. The actual forcing/residual is bounded (not quadratically small) in A_(T')^(1/4) after reserving a portion of the delta margin. Indeed the incidence is a bounded element of X_L on its stipulated larger fixed complex compact; the actual outgoing transfer is the just constructed full transfer. Apply the bounded normalized augmented inverse, then real outer recovery, now complexified. The inner/outer speeds are bounded in A_sigma and A_(T'), with all controls included. For the complex Laurent realization use the same coefficient formulas

       dQ=Q'(A0-B0),
       f_n=2(B_n-(Q')^n A_n)/(1-(Q')^(2n)),
       f_-n=2((Q')^n A_n-(Q')^(2n)B_n)/(1-(Q')^(2n)).

   Since |Q'| is in a compact subinterval of (0,1), the denominators are uniformly separated from zero. Even Fourier coefficients are complexified, so the identities are algebraic and remain valid. The inner coefficients times (Q')^n acquire exactly the extra decay Re log(1/Q'), recovering the same T' decay as the outer coefficients. The old strip-loss argument followed by twelve Cauchy spatial derivatives gives C delta^-15 for Xi on H-8delta. There is ample room: T'>H-(2+c1)delta; three further delta losses still leave more width than H-8delta. The modulus and incidence-control increments have a uniform crude bound C. Multiplication by w Phi' uses the reserved spatial margin as in an:conformal-correction, not an unproved thirteenth-derivative endpoint bound.

6. At the REAL center this restricted correction agrees with the original selected one. The original wider-width complete augmented solution lies in the reduced-width space, solves the identical full equations with the same control traces and the same normalized coefficients, and uniqueness there identifies the inner speed and both incidence-control increments. Outer recovery and the fixed Laurent gauge then identify the rest. The lower-width construction is not a different section.

Steps1–6 prove the claim under the stated complete old estimates. The Cauchy derivative bound is applied to the bounded raw map, not to the real small error. No shell flux argument at complex parameters is used. Flux is used only in the independently available REAL error bound of an:iteration.

## Quantitative finite composition and C2 limit

For delta_j=delta0 2^(-j-1), let r_j=c delta_j and L_j=max(2,C delta_j^-16). Around each REAL parameter theta0 follow its real iterate. The initial state is constant and the external incidence/parameters are locally Lipschitz with a uniform constant Linit. Include theta unchanged as part of each augmented state.

For any finite n choose the external complex radius

    R_n=min_(0<=j<=n+1) r_j/[8 Linit product_(0<=i<j)L_i].

On that parameter ball, induction with the local Lipschitz estimates keeps each intermediate state within r_j/4 of its real center. To justify each Lipschitz use, first use the straight complex segment within the known half ball; the induction bound ensures it never leaves. Thus the finite increment S_(n+1)-S_n is holomorphic there and uniformly bounded in any FIXED output space below H_infty. Also

    R_n >= exp(-C(n+2)^2),  M_n <= C

after changing uniform constants. The product of delta_i^-16 has logarithm O(sum_(i<=n)(i+1))=O(n²). No common nonzero radius survives, and no analytic limit is concluded.

The real increment bound in the same fixed space is

    E_n<=C delta_n^-15 A^-1 2^-40n eta^(2^n), eta<1/2.

Cauchy gives fourth parameter derivative norm B_n<=C R_n^-4. The centered-difference Taylor identity in a Banach space gives

    ||D_v² f_n|| <= 4 E_n/h²+B_n h²/12.

Choose h=min(h0,(48 E_n/B_n)^(1/4)); h0 is a fixed real parameter margin. This proves ||D_v² f_n||<=C sqrt(E_n B_n)+C E_n/h0². Directional polarization controls all mixed second derivatives. First differences with the just obtained second bound control first derivatives. The resulting series are summable because eta^(2^(n-1)) dominates exp(C n²). Uniform convergence of derivatives and the fundamental theorem of calculus identify the first and second derivatives of the SAME real selected limit. Hence (Phi,Q,c_sec) is C2 into every chosen fixed norm below H_infty; in particular c_sec is C2 and walls/field are C1 after the fixed-margin physical chart and actual exterior solver.

The real parameter margin is obtained either on interior boxes or by the norm-continuity Neumann extension of the old uniformly invertible compact u-cylinder to a slightly larger real cylinder inside |u|<.1. The affine t input allows both signs near zero. One-sided stencils are another valid option; a stencil must not leave the proved real domain.

## Hostile tests and restrictions

* Replacing Fminus(theta) by conjugate(Fplus(theta)) at complex theta makes the correction nonholomorphic and invalidates Cauchy. The doubled fixed-coefficient continuation above is necessary.
* Replacing varying D_n(Q') by the seed denominator introduces unbounded exponential ratios. The proof uses the exact normalization throughout.
* The real quadratic flux estimate does not control complex sup norms. The proof only uses raw bounded holomorphic maps for finite-step derivative estimates.
* Entire finite steps plus real uniform convergence alone are insufficient: f_n(x)=exp(-2^n)sin(exp(2^n)x) have tiny real norms but unbounded derivative sums. Their supremum on disks of radius exp(-C n²) is enormous, so they violate the quantitative complex bound proved here.
* Neither C2 nor any merely finite smoothness licenses analytic curve selection. A simple actual root or a separately proved selection argument remains necessary.
* All widths shrink within the OLD fixed retained annulus; this is no G2 extension and no terminal original-plane result.

## Reproduction and first remaining arrow

Reconstruct the seven old analytic operators in the order above, retain the two reflected families, and check each map in the fixed normalized spaces. The only new estimates are elementary operator Cauchy/Neumann perturbation, finite composition, and real finite differences, whose proofs are included here. No numerical solve, scan, certificate replay, imported paper theorem, or service request is used. Generic theorem search returned no needed theorem; literature is not a premise.

For the carrying G1 objective the first remaining arrow after this conditional regularity upgrade is: resolve an ACTUAL zero of d with a legal real branch, with the complete root information still absent in the old endpoint signs. Author B owns that computation. The independent reviewers must also reconstruct the above full operator upgrade before any root result can inherit it.
