Run 20260908T052746Z_db75b1647b3f: independent audit of the selected frozen-B mathematical scopes.

Mathematical verdict: **correct**. No critical errors or gaps were found. This is a scoped pass; terminal alternative A or B is not established.

Local configuration requests gpt-6-astra with ultra reasoning. Effective backend routing is **UNVERIFIED**: the configuration is not an execution attestation. The audit used the current root agent only, no helpers, and no prior verifier results or memory.

The two integer-interval certificate sources were copied into this run directory without changing their bytes and rerun under the native tool's configured Python 3.12.14. Both exited successfully. Fresh outputs are [C7 certificate](c7_certificate.json) and [C8 certificate](c8_certificate.json). Source and scope provenance is in [provenance.json](provenance.json).

The checks below follow the submitted proof order. Repeated names retain their section namespace. The Picard check that was pending during the sequential pass is resolved by the reference check below.

1. **C10/C7 def:annular-constants** — checked.

   Positive radii, outgoing normalization, Wronskian nonvanishing and real zonal basis checked. The propagation and multipliers are well defined.

2. **C10/C7 lem:seed-resonances-and-ratios** — checked.

   Expanded the degree-three determinant; used ab=P and a²+b²=4π²+2P to verify its zero. Opposite signs of endpoint (B,A) give R3<0 and κρ>1. Radial minmax: λ2,l>1 for l≥1; strict first-eigenvalue monotonicity isolates l=3; l=0 has n=2. Total real multiplicity 1+7=8; mismatch equivalence follows from Wronskian.

3. **C10/C7 lem:origin-of-real-shape-equation** — checked.

   f′l(a)=-a^-2 and f′l(b)=-1/(b²p_l) give the claimed g_a,g_b. Eliminating w_a and testing Im(conj(g_b)Z)=0 gives L0 with its displayed signs and ca normalization. This remains a necessary first-order condition.

4. **C10/C7 lem:large-degree-propagation** — checked.

   Reverse-indexed Hankel polynomial and α_lj product checked; bounded α and exponential domination give z_l→1, hence p_l/ρ^(l+1)→1.

5. **C10/C7 lem:weighted-band-operator** — checked.

   Legendre multiplication offsets ±1,±3 have limits 3/16,5/16. Reweighting yields the four stated bands. Remaining imaginary bands vanish. Dominance quotient <83/270<1/3 verified.

6. **C10/C7 lem:finite-schur-range** — checked.

   Output shift by 3 turns the lower-three diagonal into the invertible tail main diagonal. Uniform convergence of finite bands and Neumann inversion justify Schur reduction; finite block has N+3 rows versus N columns, giving index -3 and closed range.

7. **C10/C7 def:finite-incident-forcing** — checked.

   Finite regular wave mismatch and real forcing formula checked. Incident mode coefficients may be complex; no single-plane conclusion attached.

8. **C10/C7 lem:automatic-and-nonautomatic-conditions** — checked.

   The constant adjoint condition uses I0=I3=0 and ρ+κR3=0. Arbitrarily prescribed nonresonant real/imaginary mismatch kills all other adjoint coordinates; P3² has a nonzero degree-six term, eliminating the remaining degree-three possibility.

9. **C10/C7 thm:linearized-range-index-obstruction** — checked.

   Dimension quotient gives at least two nonautomatic finite-incident conditions. For smooth h, z_l=ρ^(l/2)h_l is square summable and each band sum is finite. Plane Bessel coefficients obey factorial decay, so its weighted forcing is legitimate. Necessity is not promoted to sufficiency.

10. **C10/C7 def:amplitude-phase-family** — checked.

   Reexpanded the phase-rotated equation: Im((c-is)t)+κvY Re((c-is)t)=c f0+s f1 after W. Overall ca factor is retained. Normalization change between the two orthonormal measures changes all vectors by a common constant only.

11. **C10/C7 def:repair-blocks** — checked.

   Input cut at 60/output at 63 and deletion only of the exact zero constant row produces the 62×62 augmented block. Tail signs match A z-F e.

12. **C10/C7 lem:repair-finite-certificate and exact source** — checked.

   Audited floor/ceiling signed interval arithmetic, square roots, alternating remainders, exact resonant substitutions, finite-band margins, preconditioning identity and interval Gauss-Jordan pivots. Independently reran the hash-matching source under Python 3.12.14, exit 0. Fresh output signs (-1,+1), ||Q||<1.389, ||QΔA||<0.001905, ||B||<31.628, ||C||<2e-96, endpoint inverse bounds <8100,<9352. All base/tail assertions pass.

13. **C10/C7 lem:uniform-repair-tail** — checked.

   Checked u-ratio recurrence, invariant interval (1/2,1), limit one, Bessel first-term bound and ε_l decay. Real tail main band >190 and others <77; seven imaginary bands total <1 give inverse <1/112. Backward intermediate degrees are ≥N. Weighted forcing starts at N after degree-three multiplication; F ratio <1/3 and ||WMW^-1||<23 yield 20000 F_N. These are infinite-tail estimates independent of finite truncation.

14. **C10/C7 lem:shape-injectivity-and-crossing** — checked.

   Q-normalized low equation plus small high correction forces zero shape kernel. Endpoint Schur corrections have ||K^-1 correction||<0.01, so determinant signs survive along an invertible homotopy. A true infinite augmented kernel exists inside J and has nonzero phase coordinates.

15. **C10/C7 lem:smooth-realization-of-linearized-data** — checked.

   All-cutoff tail estimate gives superexponential z_l; h_a=ca^-1 Wz is entire. Checked outgoing trace w_a=-q_a-g_a h_a, uniform Sommerfeld bounds, outer phase elimination and analytic division by nonzero g_b. Both graph coefficients cannot vanish since the degree-one plane mismatch is nonzero.

16. **C10/C7 thm:amplitude-phase-restores-plane-linearization** — checked.

   The k-dilation divides displacements by k and multiplies normal derivatives by k. The seed decomposition follows algebraically from y=(h-j)/i: f_l=-i h_l(a)j_l+i j_l(a)h_l. Its absence as a displayed earlier formula is harmless because it is a direct identity and is supplied explicitly later in the submitted package.

17. **C10/C8 def:fixed-compatibility-chart** — checked.

   Q is a left inverse at reference amplitude, P is the orthogonal projection onto ker Q. Hat matrices are the exact high-variable elimination. The constant coordinate remains zero.

18. **C10/C8 lem:finite-transverse-enclosures and exact source** — checked.

   Rechecked derivative formulas V′,Z′,R′, including preconditioned residual identities. Independently reran hash-matching C8 source, exit 0. Fresh Gram determinant >0.0000170205, finite det derivative in (34877325987,34920076261); common entry lower >688903. All bounds (34)-(35) pass.

19. **C10/C8 lem:differentiated-schur-tail** — checked.

   H′ real bands total <132 and imaginary <1, so <200. (H^-1)′ norm <0.02. B omits the lower-three main band, C′=(2/v)C, and forcing derivative has the same factorial tail. Product-rule bounds give all four errors (36).

20. **C10/C8 lem:chart-is-exact-and-transverse** — checked.

   Mean-zero ker Q is two dimensional and E0P has independent rows there, establishing exact compatibility equivalence. Differentiated ΔZ identity checked including the QE_A′ hatZ term. Bounds yield residual errors <0.001 and derivative errors <1. Four determinant-product errors total <1e7, preserving strictly positive true derivative.

21. **C10/C8 thm:unique-transverse-amplitude-phase-crossing** — checked.

   Existence from C7 plus strictly positive true determinant derivative implies the unique interior root. Persistent nonzero entry makes rank exactly one. Differentiating det[R e,R e_perp] gives the amplitude/phase Jacobian and proves its invertibility.

22. **C10/C9 def:entire-angular-space** — checked.

   Cauchy approximation on arbitrarily large disks and Legendre orthogonality prove superexponential coefficient decay; the recurrence gives the converse and preservation under products, derivatives and conjugation.

23. **C10/C9 lem:entire-trace-outgoing-extension** — checked.

   The normalized Hankel polynomial bound is uniform on fixed complex radial compact sets away from zero; quotient and fixed derivatives have at most exponential growth in degree. Entire trace coefficients dominate this growth. The previously established uniform large-radius estimate proves radiation. Harmonic projection proves uniqueness.

24. **C10/C9 lem:entire-real-quotient** — checked.

   Reality on the interval gives Z G#=Z# G by identity theorem. G and G# have no common zeros because c>0, so every zero of G cancels in Z with multiplicity. The resulting entire quotient is real-conjugation invariant. This upgrades the outer C7 displacement.

25. **C10/C9 def:formal-trace-map** — checked.

   The seed vanishes at both fixed radii for every v,theta, so division by t is coefficientwise valid. The divided trace at t=0 is (p_a+f+g_a z_a,p_b+P f+g_b z_b). Each coefficient uses finitely many products and radial derivatives of actual coefficient fields; the exact incident part is preserved.

26. **C10/C9 lem:fixed-flux-projection** — checked.

   For a formal solution of the projected equation, residual=c(t)Y0. Green flux on finite truncations gives the coefficientwise functional identity λ_t(residual)=0. Its constant coefficient on Y0 is nonzero, forcing c=0. Moving-graph orientation gives the displayed λ up to a common sign only.

27. **C10/C9 lem:linearized-projected-trace-is-bijective** — checked.

   Checked identity (43) in resonant modes and cancellation of real displacement terms in λ. Eliminating the complex inner trace and the real outer displacement yields A_v with exactly one automatic mean condition. In weighted variables x=ca W^-1 z_a, the equation is A_v x-F_v e=0. At a zero, the quotient columns of its v,theta derivative are the negatives of hatR′_v e and hatR_v e_perp under the fixed quotient identification: derivative terms of the quotient projection multiply a zero residual and vanish. C8 therefore gives independent columns. Injectivity and Fredholm index give a bijection. Entire source tails and the all-N high inverse estimate upgrade the solution to entire coefficients; the coprime-polynomial quotient lemma handles the outer real displacement.

28. **C10/C9 lem:algebraic-formal-implicit-recursion** — checked.

   At order n the new coefficient occurs only through the invertible linear derivative; all higher Taylor occurrences have strictly higher parameter order. The coefficientwise recursion uses finitely many partitions and proves algebraic existence and uniqueness, without any convergence claim.

29. **C10/C9 thm:all-formal-boundary-orders** — checked.

   The projected recursion followed by formal flux gives all full trace coefficients zero. Finite truncations define actual fields and positive nested analytic graphs on an order-dependent small interval. Initial nontrivial jets persist. Dilation preserves k,d, incident coefficients, and outgoing coefficient fields.

30. **C10 lem:cutoff-realization-of-entire-jets** — checked.

   For j,m≤n/2, the exponent n-j>0 permits epsilon_n to meet the finite seminorm bounds. Uniform derivative convergence in every fixed seminorm proves a smooth Frechet-valued curve; derivatives at zero are j!X_j. Strict epsilon_n→0 gives a finite sum at every nonzero t.

31. **C10 lem:realized-flat-boundary-traces** — checked.

   The extension is continuous from entire angular functions to C∞ on compact annuli by superexponential Legendre estimates. Smooth composition with radial graphs retains formal jets. Taylor remainders in each C^m norm give all-order flatness. Compact real-sphere bounds ensure positivity, nesting and analytic individual boundaries.

32. **C10 lem:uniform-exterior-boundary-correction-near-sphere** — checked.

   Audited the outgoing DtN sign Im τ_l>0, large-degree real-part estimate, trace inequality, coercive-plus-compact Fredholm form, and harmonic ODE proof of injectivity. C1-small radial diffeomorphisms preserve invertibility by operator-norm perturbation. The mode lift has H1 energy O(1+l); far-field division by h_l(R) is smoothing of every order. Smooth operator dependence and uniform estimates take flat trace errors to flat physical far fields.

33. **C10 prop:full-composition-formal-solvability-is-insufficient** — checked.

   The formal scalar reduction φ(w exp(-φ(w)))=w has inverse ψ(w)=w exp(-φ(w)). Residue substitution gives n a_n=[s^(n-1)]exp(nφ(s)); positivity and the quadratic term yield a_n≥n a_(n-2), hence a_(2m)≥2^(m-1)m!. For a hypothetical nonzero-t entire solution, differentiation makes u′ omit 1 and H=u′∘(id-u) omit both 0 and 1. The subsequently verified Picard theorem makes H constant; open mapping then makes u affine, contradicting the exponential RHS. Entire composition on compact sets preserves cutoff jets, so the residual is flat and nonzero at every nonzero t. The native theorem search and primary arXiv PDF subsequently verified the exact Picard statement and its applicability.

34. **C10 thm:smooth-flat-mixed-incidence-far-field-family** — checked.

   For each realized graph, the exact radiating correction has boundary trace -e_j, so U+w_j is its physical sound-soft total field with precisely the common mixed incidence. Their common scattered component cancels; correction far fields are flat in every C^m norm. Division by t preserves smooth flatness after extension at zero. Physical k-dilation multiplies far fields by 1/k. No equality at nonzero t or terminal theorem follows.

35. **C12 def:outgoing-spherical-functions** — checked.

   Independently checked the explicit finite Hankel normalization and radial equation, Legendre orthogonality and recurrence in this section's local namespace.

36. **C12 lem:normalized-hankel-estimates** — checked.

   Reverse indexing gives α_lj∈[0,1] and local uniform convergence z_l→1, including derivatives by Cauchy estimates. Conserved outgoing flux is +1, proving h_l(r)≠0 and Im(h′/h)>0. Positive absolute polynomial coefficients give both uniform outgoing bounds (P4).

37. **C12 lem:entire-angular-outgoing-extension** — checked.

   Taylor approximation gives superexponential Legendre coefficients, and the converse follows from compact-set polynomial growth. On complex radial compact sets away from zero, denominator normalization and bounded z_l control the joint series and its derivatives. This proves joint holomorphy, actual punctured-space Helmholtz solutions, radiation and outgoing uniqueness.

38. **C12 prop:entire-coefficient-jets-can-leave-entire-space** — checked.

   Physical translation covariance preserves coefficient-one plane incidence. The nonzero l=0 trace coefficient -sin(a)/a yields a nonremovable spherical-average 1/r singularity at the center. Translation moves it to td. Parameter derivatives (i-∂d)^n preserve entire angular coefficients and outgoing character. The complex translated radius has no zero for |t|<R uniformly on real μ, giving analytic C^m parameter dependence. If the exact translated trace were entire, its centered outgoing continuation would be smooth near td; exterior uniqueness and constant-coefficient analytic continuation on R3 minus {0,td} contradict the singularity. The fixed-k phase and far-field translation formulas check.

39. **C12 lem:spherical-phase-commutator** — checked.

   Expanded (52) exactly: the real order-one T_R h term has zero imaginary part for real h. Polynomial multiplication has fixed degree bandwidth in the normalized basis; Re τ_l-Re τ_j is uniformly bounded on those bands. Row/column bounds and fixed Sobolev weights give order zero; the imaginary DtN term is smoothing. Division by |g|² is valid and Sobolev bounded because g has no real-sphere zero.

40. **C12 prop:quadratic-good-displacement** — checked.

   Twice differentiating the radial trace gives U0,rr=-2g/r on its zero sphere. With ∂rV1=Qp-T(gh), the real terms combine into Htilde=H-2h B_g h-2h²/r, leaving exactly -2i g h C_g h. The L∞×L2 and H^s algebra (s>1) bounds follow from the order-zero operator; the real change itself still contains an order-one operator. Incident seed terms must be included in Q, as stated.

41. **C12 thm:physical-angular-class-and-quadratic-phase-structure** — checked.

   Both independent scoped conclusions follow with the stated restrictions. For k>0 the outgoing multipliers are k h′_l(kr)/h_l(kr), with the same real leading order -(l+1)/r; U0,rr=-2g/r still holds on a zero sphere. Translation is e^(ikt)w0(x-td), retaining plane coefficient one.

42. **C13 def:outgoing-spherical-functions and lem:normalized-hankel-estimates** — checked.

   Rechecked this section locally: identical finite-sum algebra proves nonvanishing, flux, z_l compact convergence, DtN asymptotics and (P4); no conclusions imported from a repeated label in another namespace.

43. **C13 Explicit seed and coordinate convention** — checked.

   Verified the degree-0/3 determinant cancellation, g_a=ca(1+ivY), g_b=cb(1-iκvY) for every real v, and their nonzero real parts ca,cb. Verified exact decomposition f_l=-i h_l(a)j_l+i j_l(a)h_l. Rotation is only for coordinate components; the physical incident decomposition remains fixed.

44. **C13 lem:uniform-holomorphic-radial-root-chart** — checked.

   On |r-r0|≤δ, Cauchy gives ||V_r||≤||V||/δ, so Φ has derivative <1/2 and center displacement <δ/4. It contracts the closed half-radius disk and gives the displayed displacement bound. Iterates converge uniformly in the same angular domain, preserve conjugation and depend analytically on V by the uniform radial Cauchy expansion. No angular-domain shrinkage is used in the root construction.

45. **C13 def:two-real-root-phase-map** — checked.

   Disjoint radial disks about the simple real roots of f0 give unique nearby positive nested analytic radial graphs. Composition of the imaginary component with these roots is a real analytic Banach-space map. Full zero trace is equivalent to both phase residuals vanishing, with the original field unchanged.

46. **C13 lem:actual-fixed-flux-projection-for-phase-residual** — checked.

   Real Helmholtz Green identity on the actual moving annulus gives λ_U(F)=0. If Pi0F=0, F=s(0,1); λ_U(0,1) stays nonzero by C1 continuity from 4πb²cb. Thus s=0. Holomorphic control on a fixed neighborhood supplies needed real angular derivative control.

47. **C13 lem:derivative-of-the-real-root-phase-map** — checked.

   Direct first and second chain rules give dotR=-dotA/c and dotF=dotB-(d/c)Y dotA. Eliminating ddotR cancels the pure radial quadratic term because B0,rr-(d/c)Y A0,rr=0 on the seed spheres, yielding exactly (57).

48. **C13 prop:normal-phase-and-weighted-velocity-evolution** — checked.

   Checked dotν is tangential and ∇U=gν, so dotg=∂νV+h∂ν²U. V=-gh, ∂νV=Qq-T(gh), ∂ν²U=-Hcurv g give (58). Differentiating the induced metric gives dotJ=Hcurv h J with the outward convention. Real/imaginary parts of dotg/g give (59)-(60); twice differentiating U(X)=0 and substituting these identities gives (62) with the +2i g h dotθ sign. At a reference sphere normal speed derivative equals radial second displacement H. All assertions remain conditional on the stated smooth physical family.

49. **C13 def:analytic-spectral-norms** — checked.

   Weighted real coefficient completions are legitimate for all real s,σ; polynomial directions lie in each. At σ=0 the weights are equivalent to spherical Sobolev weights. α=v,β=-κv match this seed's local derivative convention.

50. **C13 lem:actual-coupled-phase-linearization** — checked.

   For V_h=E_a(-g_a h), the inner real root derivative is h and its phase derivative is exactly zero. Applying the outer derivative dotB-βY dotA to -P(g_a h) gives (65). A polynomial produces a finite outgoing field bounded on each fixed chart neighborhood, so every such direction is an actual zero-incident variation after sufficiently small scalar scaling.

51. **C13 lem:unavoidable-fixed-analytic-width-loss** — checked.

   p_l=ρ^(l+1)z_l(b)/z_l(a) gives |p_l|≤Cρ^l. Two degree-three multiplications imply bandwidth six and |L_ln|≤Cρ^n. After conjugating by the specified weights, coefficients tend to zero under τ-σ<log(b/a), proving compactness by finite-column truncation and estimate (66). An (m+1)-dimensional high polynomial block has a nonzero common kernel of m gauges; normalizing gives gauged singular sequences. Finite control columns vanish when their coordinates are zero, and bounded invertible coordinate changes preserve the contradiction.

52. **C13 lem:no-differentiable-inverse-in-these-norms** — checked.

   Under the explicitly conditional norm differentiability hypothesis, the inverse chain rule would give a bounded left inverse on the constructed directions. This contradicts their unit input and vanishing output norms. No claim is made that the nonlinear map exists on every sequence completion.

53. **C13 lem:fixed-target-dilation-and-scope** — checked.

   Positive dilation scales radii/displacements by 1/k and derivatives by k, preserves outgoing propagation p_l and log(b/a), and preserves admissibility. Coordinate rotation does not alter physical incidence.

54. **C13 thm:actual-phase-chart-and-unavoidable-propagation-loss** — checked.

   The root chart, actual flux equivalence, material identities and compact phase obstruction establish precisely the three requested local/conditional conclusions for all fixed real amplitudes v. They supply no nonlinear integrated equal-data family, no control of more singular function spaces and no terminal conclusion.

55. **Purity lem:plane-data-gap-at-seed-balls** — checked.

   Computed A_l(s)=i sqrt(2l+1) j_l(s)/h_l(s) with normalized spherical area. Direct l=1 substitution gives determinant (a-b)/(a²b²) and |h1|=sqrt(1+s²)/s², hence δ1=sqrt3(b-a)/sqrt((1+a²)(1+b²)). Verified P<5 using π²<10 and b<22/7+27/7=7; numerator>6sqrt3>10 and denominator<10. Thus normalized L2 gap>1. The C1-small smooth-domain operator perturbation supplies the >1/2 neighborhood; dilation supplies 1/k.

56. **Purity lem:local-auxiliary-incidence-floor** — checked.

   The nearby-ball uniform Dirichlet estimate and uniform C1-to-H1/2 pullback bound give ||A_D(q)||≤C||q||C1. Linearity and the plane gap δ yield δ≤data discrepancy+2C||q||. Exact equality gives η=δ/(2C); discrepancies ≤δ/2 give η=δ/(4C). This correctly prevents q→0 inside the fixed seed neighborhoods.

57. **Purity prop:compactness-route-to-exact-terminal-counterexample** — checked.

   At an arbitrary fixed smooth admissible limit, the truncated outgoing DtN form is coercive plus compact. Positive imaginary DtN coefficients force zero outer trace; the weak normal condition forces zero Cauchy data. Analytic continuation of the constant-coefficient Helmholtz equation proves uniqueness on the connected exterior. C1-convergent exterior diffeomorphisms therefore give uniform inversion and far-field continuity. The small q_n contribution tends to zero, yielding full complex plane far-field equality at the two limits. Domain convergence in measure transfers the positive symmetric-difference lower bound to the limits, proving they are distinct. This is a conditional terminal-B implication; none of its sequence hypotheses is furnished by the annular family.

58. **Purity lem:normalized-auxiliary-pointwise-lower-bound** — checked.

   From f_l=-i h_l(a)j_l+i j_l(a)h_l, the incident seed is -i h0(a)j0+v h3(a)j3Y. The degree-three regular solid wave vanishes at 0; j0(0)=1 and -i h0(a)=-e^(ia)/a. Therefore |q_t(0)|=|1-t|/(a|t|), independent of v and unit phase and unchanged by k-dilation. No t→0 subsequence can meet the compactness proposition's small-auxiliary hypothesis.

59. **Purity Exact remaining alternatives for this mechanism** — checked.

   The stated possible continuation/compactness routes are conditional research directions, not established existence claims. The existing normalized C10 auxiliary incidence grows as 1/|t| while the discrepancy is flat; this is consistent with the proved local incidence floor.

**External reference check.** The native theorem search returned the exact [Dovbush Theorem 0.6](https://arxiv.org/pdf/2212.14579) cited by the hostile composition argument. The primary PDF, page 3, confirms the one-variable entire-function statement and the rescaling proof context. No growth hypothesis is needed. For the submitted application, the differentiated equation makes H entire and omitting both 0 and 1, so the theorem applies directly. The separate quantitative tangent bound in Theorem 0.4 is not used.

**Scope consistency.** The C7 reweighting corresponds to input exponential weight -log(b/a)/2 and output weight +log(b/a)/2. Their difference equals the propagation width log(b/a), whereas the C13 compactness obstruction is asserted strictly below that difference. The results are therefore compatible. The strict inequality is sufficient for the stated obstruction; it is not a necessity assertion about every amplitude or a claim of invertibility at the threshold.

The purity compactness proposition remains conditional on an admissible, separated, convergent geometric sequence with small auxiliary incidence. The actual normalized C10 incidence instead has absolute value |1-t|/(a|t|) at the origin. Neither the formal family, the flat physical family, nor this audit supplies the missing terminal sequence.

