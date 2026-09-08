# Independent full proof audit of the log-radius inverse test

Reviewer: azimuthal_audit (Peirce), GPT-6 Astra/ultra.
Review completed 2026-09-08 UTC; the exact freeze timestamp and byte bindings are in FREEZE_MANIFEST.json.

## 1. Result and independence

No material mathematical gap was found in the final statement, either complete proof, or the root's outgoing-space scope proof. No mathematical repair is requested. This is an independent mathematical review, not a native-verifier result, a convergence theorem, or certification of the original obstacle-uniqueness Goal.

The new log-radius map, nonlinear flux projection, tame countertest, and scalar inverse countermodel were written by finite_span_attack. The additional outgoing-space scope proof was written by root. I did not write these new proofs. I previously contributed the canonical first-order construction, normalized Bessel-symbol arguments, and the earlier entire-continuation countertest and linear-scale diagnostic. This review is therefore independent of these new arguments, but is not blind to the dependency history and does not represent my earlier contributions as independently authored evidence.

I read the entire final PROOF.md, FRECHET_INVERSE_COUNTERMODEL.md, STATEMENT.md, SOURCE_AND_SCOPE.md, and ROOT_OUTGOING_SPACE_SCOPE.md. I checked every asserted mathematical component, including the full degree-one projection and all angular orders, rather than selecting numerical examples. I rederived the carrying radial interpolation estimates and nonresonance needed here. The earlier complete canonical construction and its all-tail proof are mathematical dependencies; no prior native verdict is used in place of them. The 22 author-bound dependency records are checked mechanically against actual bytes. This byte check is distinguished from mathematical rereading and is not a claim of a new full audit of every historical file.

The final author hashes are:

- PROOF.md: `54b94a2c0bfdd9cf175c0d25c93e8d66a3c692bfd4c92a54a9f8f0e64e6f47f2`.
- FRECHET_INVERSE_COUNTERMODEL.md: `f6555e5edf5b2ddec653419bb7deb3dfc80103dd05f5fc68241c381a18ea6b8c`.
- STATEMENT.md: `43bef61791bf007aa40cd816c24472c63dfaa920d2548fa2e951680aadeb7580`.
- Author FREEZE_MANIFEST.json: `6817719bd403383c8f7ad12245d05cad2d65c6e68b0bd58cf5943cf70ad6c9fb`.

The root proof is additionally bound by its actual SHA in SOURCE_BINDING.json. Exact source snapshots are preserved under snapshots/. All original files remain unchanged.

## 2. Complete function-space and linearization check

The spaces are correctly normalized. Entire incident fields use supergeometric A_lm/E_l, while the outgoing class uses supergeometric gamma_lm D_l. Multiplicity and fixed angular derivatives are absorbed by increasing a geometric seminorm. The finite Hankel formula supplies a complex-radius, not merely real-radius, estimate. Its reversed coefficient ratio is at most |r|^p/p!, giving exp(2M) D_l r0^(-l-1) on a compact complex annulus. The regular solid-harmonic series converges on every compact subset of C^3. The uniform all-m polynomial estimate and local Cauchy estimates justify all derivatives.

The angular equivalence O(Q) with the supergeometric sequence space is proved in both directions. The complex addition formula controls reconstruction. The rotation-word proof controls the actual coefficients of an arbitrary O(Q) function: a word of length 2q has Cauchy bound (2q/s)^(2q), Delta_S^q contains 3^q words, and the resulting factor is [12q^2/(s^2 l(l+1))]^q. With q=floor(sl/(4sqrt(3))), this is at most (1/4)^q. Taking arbitrary s gives every geometric weight. Low degrees are separately bounded. Reconstructing the original holomorphic function uses uniqueness on an open totally real chart of S^2 and connectedness of Q; this necessary identification is explicit in the final version.

The nonlinear evaluation is well defined because exp(g) never vanishes. On each fixed compact angular set, a neighborhood of a fixed g maps radial values into a single compact annulus and spatial arguments into a single compact subset of C^3. The series bounds then prove continuity, finite-dimensional parameter holomorphy, and continuous iterated differentials in the stated sense. They do not assert an unproved Banach inverse theorem. For real g close on S^2, positivity and separation of the two radii are open conditions, so the physical moving annulus exists.

The real range of the spherical differential is exactly ker ell. I independently checked the 4/5 and 2/5 projections, including their conjugate partners and the sign in eta_a. The shape correction is an explicit real polynomial on the entire sphere and hence has no pole-smoothness defect. The radial l=1 discrepancy has three complex components; real shape correction covers five real dimensions, leaving exactly the one real imaginary-Psi component ell. It does not leave an unmentioned t or opposite-azimuth component.

The all-degree radial interpolation has no unaccounted denominator: Delta_0 is nonzero, the l=1 compatibility is explicitly imposed, and Delta_l>0 for l>=2. The normalized alpha/E and beta D estimates are correct, with the stated radius powers. A continuous real-linear right inverse follows on ker ell. The canonical tangent lies in ker L; the final text correctly says it must be fixed independently of that right inverse, with corrections starting at second order.

Details of these independent calculations are in INDEPENDENT_DERIVATIONS.md. They show why neither a factorial loss nor a generic locally analytic shell extension has been silently substituted for the global entire incident requirement.

## 3. Exact nonlinear flux check

The normal-area product is exactly rho_R^2(theta-grad_S g_R), with the outward-from-ball orientation on each surface and a minus sign for the inner boundary of the shell. Thus A_R in the proof is the actual pulled-back normal derivative times area. No second-order or higher geometric terms are discarded.

For a real Helmholtz wave number and any smooth complex trial field U, div Im(bar(U)grad U)=0. Therefore J_(g,U)(B)=0 on the true moving annulus without a sound-soft assumption. At the base, conjugation produces the crucial minus sign:

    J_(0,U0)(F) = -b^2 kappa_b ell(F).

For e=(0,iPsi), this is -b^2 kappa_b ||Psi||^2, which is nonzero. C^1 continuity on a fixed real collar supplies a neighborhood where it stays nonzero. Since Pi is real-linear, Pi B=0 implies B=c e with c real, and the exact flux then forces c=0. This proves the local equivalence of the full and projected equations. It assumes that the projected equation has actually been solved; it does not provide that solution or a nonlinear inverse.

## 4. Tame estimate and canonical-tangent check

The quantifier in the final statement is correct and important. For every fixed open input neighborhood, the countertest chooses a sufficiently large fixed output compact. It then defeats every finite polynomial in any finite set of fixed input compact seminorms. It does not deny local estimates on an individually preassigned output compact after sufficiently tight control of the input there.

The test uses actual real polynomial log-shapes c(t/B)^n. They tend to zero on the compact controlling the input neighborhood and in every fixed real-sphere C^m norm. At the chosen points theta_n in one larger compact, the log-radius has imaginary part exactly -pi/2 and real part at least c(A/B)^n/2. Consequently the actual outgoing monopole has modulus R^(-1) exp(R exp(x_n)-x_n). This dominates every finite polynomial of input seminorms, which grow at most geometrically in n. Finite derivative seminorms add only polynomial factors in n. Removing the constant and linear Taylor terms cannot remove the discrepancy.

The transfer of the test to the actual pair map is exact: it is the difference between two trial fields differing by a single outgoing monopole. The real-sphere traces stay bounded, so Pi subtracts only a bounded scalar multiple of a fixed polynomial. It cannot cancel the large-complex-compact output. Both trial fields can be chosen in the same open product neighborhood.

The fixed-background argument uses the intermediate value theorem for the imaginary part; no holomorphic inverse for that phase choice is assumed. The background is bounded on the fixed compact, whereas the added real part tends to infinity. Applying the argument at a fixed small nonzero epsilon to epsilon f_R/R+epsilon^2 eta_R preserves the exact canonical first radial derivative. The field perturbation may also begin at epsilon^2. These are trial paths testing an open-domain estimate. They are not asserted to satisfy the boundary equation.

The conclusion is limited to the stated polynomial tame estimate in the natural grading. It does not exclude a different weighted scale, input-dependent loss, estimates on a correlated solution set, or a convergent physical family.

## 5. Scalar inverse countermodel check

The actual canonical K_R is nonzero, so a real latitude with K_R(t0) nonzero exists. Restriction of g=f_R/R to its complex C* curve is exactly w+C/w with C>0. This establishes both unboundedness and a zero of the prescribed g. It is not an arbitrary replacement tangent.

The map u-epsilon g exp(u) is defined in all O(Q) and has identity u-linearization at zero. The nonexistence proof is stronger than divergence of its formal series. A global solution would restrict to U(w)e^(-U(w))=epsilon(w+C/w). At w=i sqrt(C), U=0 is forced. Along the explicit continuous path parametrized by q, the unique scalar inverse branch in [0,1) is forced by an open-and-closed argument. The square-root corner of w(q) at q=2sqrt(C) does not require path differentiability. At the final finite point where U=1, differentiation in the holomorphic variable w gives a zero left side and nonzero right side. The negative-parameter reduction by w -> -w is valid. Thus there is no O(Q) solution for the exact interval 0<|epsilon|<1/(2e sqrt(C)).

The residue calculation gives a_n=n^(n-1)/n! with the n=1 case handled. Each finite jet is an actual entire angular function with the stated real structure and finite azimuthal support; for each fixed order its factorial A1 decay follows from the complete canonical amplitudes and finite multiplication. The residual estimate is a compactwise Taylor remainder, not an assertion of a common infinite radius. The exact coefficient seminorm is a_n[P_M(g)]^n and its root limit gives radius 1/(eP_M(g)); these radii have infimum zero because g is unbounded on Q.

The model therefore refutes the proposed general Frechet inverse implication even with an identity derivative and the canonical tangent. The text consistently identifies it as a scalar model rather than the Helmholtz boundary map. It proves no physical nonexistence and no original obstacle counterexample.

## 6. Root outgoing-space scope check

The additional root proof correctly identifies a genuine restriction of the chosen outgoing trial class. The supergeometric gamma D condition gives a smooth Helmholtz extension to every real x != 0. In contrast, for 0<|y|<a/2, s_y(x)=exp(i|x-y|)/|x-y| is smooth in all relevant boundary collars and physical exteriors and satisfies the differentiated Sommerfeld estimate. Its point singularity remains inside both sufficiently small perturbed balls.

If an element of the chosen class represented the same exterior field, unique continuation on the connected open set R^3 minus {0,y} would identify their real extensions. The class element is smooth near y, whereas |s_y|=1/|x-y| is unbounded there. This contradiction proves proper inclusion of the trial spaces. The proof does not claim that plane+s_y vanishes on an obstacle boundary. Consequently failure of an inverse estimate in the smaller trial space cannot establish failure in the full physical exterior class.

## 7. Freeze and scope limits

The final statement accurately matches the proved claims. Pre-freeze clarifications about selecting the canonical kernel tangent and reconstructing the original O(Q) function are present in the exact final bytes. No frozen source was changed during this review. No discarded numerical data, new numerical replay, external literature request, native request, Git/GitHub action, Goal/B action, installation, or account operation was involved.

The audit's mechanical records check source bytes, not mathematical truth. The original fixed coefficient-one plane Goal remains unresolved. This packet neither constructs nor excludes an exact physical family and gives no continuation to epsilon=1.
