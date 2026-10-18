# Independent first report — CB2D-R006-REVIEW-RECOVERY-01

Date: 2026-10-18. Role: the single fresh, independent, non-leading checker. RH_MODE=AUDIT_RH. This is a finite postmortem review of fixed bytes, not a new proof project. No author response to this review was viewed before this report was written. No other agent or model was called. The configured model/effort was not changed. The hard end in `input/RUN_CLOCK.json` is 2026-10-18T14:52:59.159091Z.

**Terminal verdict: CHECKPOINT.** The principal local calculations survive the checks below within their stated hypotheses. The frozen recovery integration needs a correction/explicit convention at §6.2, (6.5): its replacement of the archived fixed upper source endpoint by `T(t)` is unsupported as written. If genuinely variable with the old mixed reference field retained, the formula is wrong; the upper-endpoint and reference-field terms below cannot be omitted. This finding concerns the NEW integration, not the fixed-cut formula in archived B002. No global exclusion of positive mixed mass has been proved.

## 1. Frozen identity and reading boundary

The declared mathematical/archive baseline is `f2dca3b52dd6849c7c80390443edceaec896e717`. No Git operation was made: commit/tree ancestry is not independently attested by this checker. File identity was checked directly against both manifests before reading the integration. All five bound author files and all seven complete R006 drafts match their expected SHA256 and byte lengths. The repeated, saved check is `results/HASH_CHECK_RETURN.json`.

The frozen author manifest is `frozen/AUTHOR_PACKET_MANIFEST.json`. Its main object is `frozen/POSTHOC_INTEGRATION.md`, SHA256 `f92b62c97f3a8217646e70dd252850b5409c1878fb19472adac62e6fe63479ca`. The other four bound files are `frozen/READ_LEDGER.json`, `frozen/CLAIM_TABLE.md`, `frozen/NEXT_DECISION.md`, and `frozen/DEPENDENCY_GRAPH.mmd`. I read them as author material, not as evidence of my own reading.

The original problem is `data/cb2d/CB2D-R001-20261016.md`, SHA256 `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`. Its fixed positive k, preselected direction d, coefficient-one incident plane, smooth Jordan materials, complete complex far field, and two-dimensional normalization are unchanged. The problem_id remains `cb2d/CB2D-R001-20261016`.

Below `refs/` means `data/cb2d/CB2D-R001-20261016.refs/`, and `I` means the frozen integration. The exact seven full-read objects in `refs/R006/results/PROOF_INVENTORY.json` are:

|Short name|Exact path below refs/|SHA256|
|---|---|---|
|A001|R006/results/lanes/A/RATIO_TRANSFER_AND_FORCED_JET_001.md|c9fc62529c1a16a1f777344f452a852975bd87ad3577c15db840fb9c03e738c9|
|A002|R006/results/lanes/A/GLOBAL_SOURCE_GREEN_CORRELATION_002.md|5ae60002dd55cbf32a236c6c259665213801124191366f3dba719e99240ddbbb|
|B001|R006/results/lanes/B/B001_ACTUAL_CONTINUATION_AND_OVAL_SCREEN.md|6a20cecb6c091f0da55888d0199a1b084c6c0d0b10627beb6beb9723f7c36d09|
|B002|R006/results/lanes/B/B002_SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS.md|eea1559ad07a7b88bac49d900297897a7131b33a3be8672a6b862eccbd7f4fe7|
|C001|R006/results/lanes/C/C001_PLANE_RADIATION_MATRIX.md|572da6a1319fe5dda31215b6f93b1051fd5347df86996f0ff1f604a734d6bab0|
|C002|R006/results/lanes/C/C002_PHASE_ENERGY_AND_ZERO_SET.md|7f4c040bb3b528bf6e9fdde3a632417634704e4eded48ce38ad30a3c4b0b71a5|
|M001|R006/results/math/M_SAME_MEASURE_ENTRANCE_001.md|0db8eb7dd51de969a72df821f46646c57816dffa45e930f20f4b95ae90d6f6f5|

The machine ledger, not this abbreviated table, is authoritative for computed file hashes and read ranges. Both old `R005/results/lanes/A/FULL_SOURCE_PRODUCT_AND_CYCLE_004.md` (old A004) and `R005/results/lanes/A/PHASE_AND_CURRENT_PROBE_002.md` (old A002) were read completely. Bearing source, jump, chart, normalization, angular-arrival, finite-fiber and interface files were also read directly; see `READ_LEDGER.json`.

## 2. Frozen per-claim assessment

The categories below assess individual claims, not terminal project status. “Confirmed” always means **confirmed calculation within stated hypotheses**. “Not covered” is not a finding of falsity.

|Claim and precise location|Assessment|Decisive scope/evidence|
|---|---|---|
|I §1; M001, positive original-mu collar localization|standard/reused consequence|Countable restriction of the original measure, conditional on old C and the actual collar/arrival inputs. No positive-mass interval or new mean identity follows.|
|I §3.1 (3.1)-(3.2); A001 §2|confirmed calculation within stated hypotheses|Product differentiation gives `-h' U_w`; `-(i/2)H#`, full E/log kernels and actual branch remain. The forcing already appears in old A002 (4.2).|
|I (3.3), A001 §3 mixed quadratic jet|confirmed calculation within stated hypotheses|Requires A r nonzero; nonzero coefficient also requires h' nonzero.|
|I (3.3a)-(3.3c), a.e. noncritical ratio|standard/reused consequence|Old A002 §3, actual derivative fields, finite angular limits and angular uniqueness. Nonconstancy is reconstructed below; no uniform sheet bound is implied.|
|I (3.6), A001 §4 physical jet|confirmed calculation within stated hypotheses|Physical branch, smooth one-sided h, and pointwise mismatch zero are essential. It does not prove that mismatch zero occurs on positive mass.|
|I §3.3, source marginal domination|standard/reused consequence|Nonnegative harmonic extension and Fatou on the original disk measure; only an upper domination.|
|I §4.1 (4.1)-(4.5), test ph and d-alpha|confirmed calculation within stated hypotheses|Nonzero ambient exterior derivative survives. Zero pullback to S does not pay ambient homology.|
|I §4.2; A002 §§1,3, cutoff Green and full source insertion|confirmed calculation within stated hypotheses|Signs checked with fluid normal `-nu`; all volume, cutoff and full-kernel terms remain.|
|I (4.11), optical constant|standard/reused consequence|Full reciprocal physical source pairing gives Im F(d)=norm(F)^2/(8 pi).|
|I (4.12); A002 §4 double-wall cancellation|confirmed calculation within stated hypotheses|Requires actual global single-valued h and matching on both walls. The same scalar occurs twice with opposite orientations.|
|I §5; B001 §1 finite local continuation|standard/reused consequence|R005 A003 and B006 reconstruct local sheet/fiber restrictions. No global finite degree, compact end, or mixed cycle follows.|
|I (5.1); B001 §§2-3 physical oval and compact filling screen|confirmed calculation within stated hypotheses|Actual analytic outer-wall lift has windings (1,-1); its being the ENTIRE boundary of a compact filling contradicts Stokes.|
|I (6.1)-(6.4); B002 §§1-2|standard/reused consequence|Homogeneous single-valued forms on X, physical generator and full source trace; exact period subtraction.|
|I §6.2; B002 §3 continuous primitive traces|confirmed calculation within stated hypotheses|Bounded full first derivatives and short paths in finite fixed-sheet product charts yield Lipschitz primitive traces. A nonrectifiable path has a defined primitive period, not an ordinary unspecified line integral.|
|I §6.2 (6.5), `T(t)`|error|Unsupported endpoint change as written; see §3 below. Locally constant fixed-cut notation can repair it, but that convention is not specified in the frozen text.|
|Archived B002 (9), fixed upper T|confirmed calculation within stated hypotheses|N2b (21)-(22), fixed compatible cut, both phases and actual sheet. The new endpoint objection does not apply to this archived formula.|
|I §6.3 (6.6), old A004 (4.1)-(4.3) with C0 labels|confirmed calculation within stated hypotheses|No label derivatives occur. Finite controlled actual lifts, other coordinate compact inside G*, and logarithmic domination suffice.|
|B002 lines 139-141,174-175: differentiability debt relative to old A004|error|Overstated relative coverage. Old A004 imposed C1 unnecessarily for its actual dt kernel pairing. B002 still supplies a valid conditional primitive representation.|
|Existence of a global closed actual mixed cycle|missing proof|Neither old A004 nor B002 establishes it; neither claims a proved general existence theorem in its precise scope.|
|I (7.2)-(7.7); C001 §§2-3 full Hermitian matrix|confirmed calculation within stated hypotheses|Full skew and cross terms, far-field constant and strict positive definiteness checked in §7.|
|I (7.8)-(7.9), double-wall matrix/source identities|standard/reused consequence|Trace is old pressure identity. Both actual walls have the same full F and same entire H; boundary densities are their respective actual traces, not literally identical functions.|
|I (7.10)-(7.11); C001 §4 transverse current|confirmed calculation within stated hypotheses|Complex bilinear mixed pullback and negative physical period signs checked explicitly.|
|C001 §5 zero-winding boundary algebra example|confirmed calculation within stated hypotheses|It tests a boundary-algebra implication only; no original source realization is established.|
|I §8.1; C002 §2 stream function|confirmed calculation within stated hypotheses|Zero flux on the physical generator, not simple connectedness of the plane exterior. Separate wall constants remain.|
|I §8.2; C002 §3 strict phase energy|confirmed calculation within stated hypotheses|Finite by gradient bound, strictly positive by actual plane asymptotic and unique continuation.|
|I §8.3; C002 §4 all level-set contours|confirmed calculation within stated hypotheses|Stokes on compact regular superlevel sets, followed by monotone convergence, retains every boundary component.|
|I §8.4; C002 §5 zero-free subcase|confirmed calculation within stated hypotheses|No interior zeros AND nowhere-zero wall q are added conditions; m=0 is a further condition. None is proved for general N2.|
|C002 §6 retained resonant mode and opposite vortex signs|confirmed calculation within stated hypotheses|Exact diagnostic Helmholtz fields, not actual obstacle-pair/source constructions.|
|R005 C entire nineteen-input proof chain|not covered|Only its existing scoped adjudication is retained; this report is not a new certification of C.|
|M / general N2 closure|missing proof|No source-specific sign or global relation excludes the same positive-mass mixed witness.|
|General X2 / full original CB2D proof / whole-target service / Lean|not covered|No complete candidate or nonnested hidden-fluid argument is supplied or verified.|

## 3. Decisive correction: fixed source cut versus a variable upper endpoint

Sources: I §6.2, lines 427-435, (6.5); B002 §4, lines 145-158, (9); `R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md` §1 lines 21-23, §3 (8),(13)-(14), §5 (21)-(24), and §4 (17). These are direct reads, not catalog descriptions.

Write the fixed perimeter parameter as T0 to avoid ambiguity. N2b fixes gamma:[0,T0]->Gamma, gamma(0)=gamma(T0)=a_*. For either density f=q or f=bar(q), let

    J_s(z,w)=J((z-gamma(s))(w-conj(gamma(s)))),
    A_f(t;z,w)=integral_t^T0 J_s(z,w) f(s) ds.

For compatible reference branches on a source arc away from a_*, the exact relation is

    U_f^ee(b(t),w)=U_f^ie(b(t),w)-(i/2) A_f(t;b(t),w),

where U_q is U and U_bar(q) is U#. An actual additional full-wall sheet term, if not absorbed into the reference, must be added to both phases with the SAME integer. At fixed w, tau=gamma'(t), J_t(b(t),w)=1, so

    d_t A_f(t;b(t),w)=-f(t)+tau integral_t^T0 (J_s)_z f(s)ds,
    (U_f^ee)_z=(U_f^ie)_z+i f(t)/(2 tau)
                         -(i/2) integral_t^T0 (J_s)_z f(s)ds.

On a regular common-zero graph, omega_f=-2i(U_f^ee)_z dz. Multiplication by `-2i tau` yields precisely archived B002 (9):

    q_mix,f=f(t)-tau integral_t^T0 (J_s)_z f(s)ds
                       -2i tau (U_f^ie)_z.

Thus the lower endpoint term is indispensable and has the printed positive sign. No variable upper endpoint appears in this derivation.

Now genuinely set the upper endpoint to a differentiable sigma(t), keeping the same unwrapped source parameter. Then, at fixed w,

    d_t integral_t^sigma(t) J_s(b(t),w) f(s)ds
      =-f(t)+sigma'(t) J_sigma(b(t),w) f(sigma(t))
              +tau integral_t^sigma(t) (J_s)_z(b(t),w) f(s)ds.       (E1)

If a boundary identity with this upper endpoint and a reference F_f(t;z,w) is asserted, its derivative is

    (U_f^ee)_z=(1/tau) d_t F_f(t;b(t),w)+i f(t)/(2 tau)
      -(i/2) integral_t^sigma(t) (J_s)_z f(s)ds
      -i sigma'(t) J_sigma(b(t),w) f(sigma(t))/(2 tau).              (E2)

The upper-endpoint contribution to `-2i tau (U_f^ee)_z` is therefore

    -sigma'(t) J_sigma(b(t),w) f(sigma(t)).                          (E3)

For f=q this contains q(sigma); for f=bar(q) it contains bar(q(sigma)), with the SAME minus sign. Off the physical diagonal these two equations are not a modulus-square cancellation. J_sigma is generally not 1 or 0. Neither an endpoint zero nor a vanishing density has been established. If sigma is only continuous, differentiating it is itself unjustified; a weak formula would need its own regularity and boundary terms.

There is an earlier value-level issue as well. Let

    C_f(sigma;z,w)=integral_T0^sigma J_s(z,w) f(s)ds.

Replacing A_f by A_f+C_f while leaving the old U_f^ie unchanged changes U_f^ee by `-(i/2)C_f`. To keep the original actual field, one must replace the mixed reference by

    F_f(t;z,w)=U_f,old^ie(z,w)+(i/2)C_f(sigma(t);z,w).               (E4)

For this FAMILY of references,

    d_t F_f(t;b(t),w)
      =tau[(U_f,old^ie)_z+(i/2) integral_T0^sigma(t) (J_s)_z f(s)ds]
         +(i/2)sigma'(t) J_sigma f(sigma(t)).

The last term cancels (E2)'s endpoint term exactly, and the remaining field derivatives reduce to the original fixed-T0 formula. This explains when variable-cut notation can be harmless: the reference must actually be transformed by (E4), partial differentiation at fixed cut must be distinguished from total differentiation, and overlap conventions must be specified. A reference family with a varying real cut is not automatically one fixed holomorphic `U^ie` on a neighborhood. I (6.5) specifies none of this; saying “moving endpoints retained” does not supply it.

Full turns require equal care. Put `B_f=integral_0^T0 J_s f(s)ds=-H_f`, so a positive actual deck increment n adds `(i n/2)B_f=-(i n/2)H_f` to the field. For a locally constant integer m, changing an unwrapped upper endpoint from T0 to T0+m T0 adds m B_f to the arc. With the OLD mixed reference and relative n fixed, that changes the field by `-(i m/2)B_f`, i.e. it selects relative sheet n-m. To represent the SAME actual lift, either increase the relative label in the new formula from n to n+m, or shift the mixed reference by `(i m/2)B_f` while keeping n. The geometric canonical R has not changed. The same change must be made for both f=q and f=bar(q). Nonintegral endpoint motion is a partial arc correction, not an integer deck adjustment. Piecewise changes of cuts also require the transition terms at the cut boundaries.

On a mixed source face the other coordinate is strictly in G*, so it does not itself define another source parameter sigma(t). Reinterpreting T(t) as a second source-wall endpoint would move to a corner configuration and require N2b's corner identities, not silently preserve the mixed formula.

**Assessment:** as frozen, I (6.5) is an unsupported change of source endpoint. The minimal repair is to state T=T0 is the fixed cut endpoint on each compatible chart (including matched reference fields and actual integer transitions), and write `integral_t^T0`. Under that explicit convention sigma'=0 locally and archived B002 is recovered. If a genuinely moving cut is intended, (E1)-(E4) and the sheet bookkeeping are required. These displayed repair diagnostics are this checker's algebraic explanation; they are not a new independently reviewed research theorem. No historical original has been edited.

## 4. A: full source, nonconstant ratio, and both jets

Use c=k^2/4, lambda eta=-c, p=exp(lambda z+eta w), K=E-J L/(4 pi), Kc=K-iJ/2, H#=-integral J bar(q). Then

    U#-hU = p^-1-hp-(i/2)H#-integral K[bar(q)-h(z)q].

The sign of H# follows from `+(i/2) integral J bar(q)=-(i/2)H#`. Differentiating before restricting to S gives

    (partial_z partial_w+c)(U#-hU)=-h' U_w.

For w=phi(z), r=phi', A=U_w, B=U#_w, h=B/A, the identities V=V_w=0 imply V_z=0 and

    0=d_z(V_w|S)=V_zw+r V_ww=-h'A+r V_ww.

Hence V_ww=h'A/r and the coefficient of `(w-phi(z))^2` is h'A/(2r). This is a compatible forced quadratic zero, not a homogeneous Cauchy contradiction. These calculations check A001 §§2-3 and I (3.1)-(3.3).

The nonconstant-ratio argument in old A002 §3 is valid on the actual noncharacteristic wall germ. Since U_zw=U#_zw=0 on S,

    h'=r(A U#_ww-B U_ww)/A^2.

If that holomorphic numerator vanished identically on S, h would be constant kappa near a physical wall point with A r nonzero. The homogeneous field U#-kappa U would have zero value and first Cauchy jets on a noncharacteristic analytic graph. In coordinates t=w-phi(z), the coefficient of the second transverse derivative is -r; the analytic recurrence kills all transverse Taylor coefficients. Continuation on connected X would force `p^-1-kappa p=O(r_phys^-1/2)` at physical infinity. Averaging its two distinct frequencies along x=t d forces both coefficients 1 and -kappa to vanish, impossible. Thus the numerator is not identically zero. The almost-everywhere conclusion additionally uses finite ANGULAR limits, not merely radial zero traces. The R003 angular proof and the one-sided actual source traces supply that conditional bridge; no assertion that every point is good is justified.

The fixed-real-phase finite-order input was also read in `R001/results/math/B/BOUNDARY_JET_PROOF_001.md`. Its Fourier multiplier obeys `|(i xi+tau)^2-m^2|^2 >= (tau^2-m^2)^2 >= tau^2/4` at positive half-integer tau. The reflected bounded potential is absorbed by tau/4; the inner cutoff vanishes for each fixed tau under infinite-order flatness, and the remaining estimate decays as 2^-tau. The first nonzero planar harmonic jet then gives a nonflat one-dimensional normal trace. Old A002 §2 uses smooth division at q zeros and applies this fixed-phase conclusion to a hypothetically flat phase derivative. This is reused support, not new coverage of the mismatch qB-bar(q)A.

On the physical source wall, grad U=nu q and U_w=nu q/2 in complex normal notation. For v=bar(U)-h(z)U,

    (Delta+k^2)v=-4h'U_w,  v|Gamma=0,
    v_nu=bar(q)-hq.

At a mismatch-zero point where h is smooth and A,q nonzero, v_nu=v_tau=0. Twice differentiating the zero boundary trace gives `D^2v[tau,tau]+grad(v) dot gamma''=0`, and the second term vanishes at that point. Thus

    v_nunu=-2h' nu q,
    v(b+t nu)=-h' nu q t^2+o(t^2).

No derivative of a measurable-set indicator was used. Conversely, qB-bar(q)A is not a holomorphic disk function just because B/A is holomorphic. The report confirms the jet conditional on mismatch zero; it does not supply that missing premise or exclude it.

## 5. The test ph: exterior derivative, Green balance and common domains

For T=ph(z),

    T_zw=lambda eta ph+eta ph'=-cT+eta ph',
    (Delta+k^2)T=4 eta ph'.

For `alpha(U,T)=(T U_z-U T_z)dz+(U T_w-T U_w)dw`, differentiating its two coefficients gives

    d alpha=2(U T_zw-T U_zw) dz wedge dw
           =2 eta ph'U dz wedge dw.

On the physical slice `dz wedge dw=-2i dx wedge dy`, and for a counterclockwise curve with outward normal nu,

    alpha=i(T U_nu-U T_nu)ds,
    d alpha=-4i eta ph'U dA.

These signs agree with I (4.3)-(4.4). A logarithmic period correction has zero exterior derivative and cannot remove this forcing.

For a legitimate compact oriented chain Sigma in a common single-valued domain of U,p,h, Stokes gives the integral of this 2-form over Sigma, with EVERY boundary/cut/end component included. If `boundary Sigma=gamma1-gamma0+sum delta_j`, then all `integral_delta_j alpha` remain. Restricting a holomorphic 2-form to the complex curve S makes it zero for dimensional reasons; this establishes closedness only on the portion of S where h is single-valued and regular. It does not provide a filling in X or extend h to the physical source generator.

Take the legitimate physical test H=chi h, smooth and compactly supported on cl(G), with chi supported away from artificial source-chart exits. Set

    L_H=Delta H+2ik d dot grad H
       =4 eta chi h'+h Delta chi+2h'(chi_x+i chi_y)
                            +2ik h d dot grad chi.

Green on a large truncated exterior yields `integral_G pU L_H=integral_Gamma pHq`: the outer term is zero by support, and the inner fluid normal is -nu. Since `integral p bar(q)=-bar(F(d))`,

    -bar(F(d))=integral_Gamma p[bar(q)-chi hq]
                +4 eta integral_G chi h'pU
                +integral_G pU[h Delta chi+2h'(chi_x+i chi_y)
                                      +2ik h d dot grad chi].

The integrals have their original ds or dA measures. Substitution U=p-Sq produces

    integral_G pU L_H=integral_G p^2 L_H
      -integral_Gamma q(a) integral_G p(x)L_H(x)Phi_k(x,a) dx ds_a.

The full outgoing Hankel kernel, including its regular part, stays present. Compact support and local logarithmic integrability justify Fubini. A positive-measure E need not support a nonzero smooth cutoff supported entirely in E. Its indicator would add uncontrolled distributional derivatives.

The physical optical relation is checked independently by reciprocity:

    integral[p bar(q)-p^-1 q]
      =(i/2) double_integral bar(q(a))J0(k|a-b|)q(b)
      =i norm(F)^2/(4 pi).

The left side is F(d)-bar(F(d)), so Im F(d)=norm(F)^2/(8 pi)>0. This is a total identity and assigns no sign to the separate cutoff or volume terms.

If one ADDS single-valued holomorphic descent of this same h throughout the physical annulus and matching `h q_±=bar(q_±)` on both walls, Green gives

    integral_Gamma- phq_- - integral_Gamma+ phq_+
        =4 eta integral_A h'pU.

Both boundary integrals equal -bar(F(d)); they cancel. The complex volume moment is zero, not a positive norm contradiction. Without the added descent/matching assumptions this simplification is not available.

**Which periods can actually be combined?** B002's homogeneous tests T_theta and H# are entire and single-valued; alpha(U,T) is closed on the SAME connected logarithm cover X. For the same actual closed loop gamma with winding pair (m,-m), their periods are `integral T_theta omega=-mF(theta)` and `integral H# omega=-m norm(F)^2/(2 pi)`. The transverse C001 form alpha(v,v#) is also single-valued and homogeneous/closed on X, although its second field is not an entire test on C^2. Its period can therefore be compared on that SAME loop with the physical generator period computed in §7. These are compatible signed periods. They do not construct gamma or put its integrands in a positive cone. Local ph belongs to none of these ambient homogeneous period arguments. Only an explicitly provided common domain and chain, with its forcing/cut terms, would permit its comparison. This is a domain check of the existing formulas, not a new global cycle theorem.

## 6. B: local continuation, primitive regularity and old A004

I §5 is correct in limiting the local R005 results. In `R005/.../A/MIXED_FINITE_FIBERS_003.md` §§2-5 and `R005/.../B/M006_MIXED_HIGH_SHEET_COMPACTNESS.md` §§1-2, an unbounded actual local integer forces H=H#=0. At a z-mixed base with H_w nonzero, the full equations `H+2i u0/n=0` give graphs over one common fluid half-chart; the second phase continues on the actual component. Evaluation at a fixed interior z contradicts bounded canonical R over a compact ambient set. If H_w=0, repeated-factor Helmholtz differentiation makes any curve component of the exceptional entire set characteristic; reflection gives a perpendicular zero axis and the Taylor recurrence forces H=0, impossible. The remaining exceptional set is locally discrete, and a constant-integer first-exit path to an anchor reduces it to the preceding regular/interior alternatives. This is local boundedness, not global compactness of S.

For a fixed legal finite sheet, the complete source correction has square-root exponential growth along a chosen w-ray, whereas the original exp(eta w) has linear exponential growth. Thus the boundary-z fiber is not identically zero. A w-contour away from its roots and from Gamma* gives finite power sums and a finite polynomial of roots. It continues the actual common component through collisions, not a preferred new root. Other-coordinate infinity, source corners and compact return/permutation remain possible. The exact old A004 §2 source-product eliminant argument is also consistent: expanding all fixed-fiber deck translates of LM-1 forces HH#=0 and HM+H#L=0 under an alleged identity, hence both characteristic fibers vanish and the cross-axis recurrence contradicts H nonzero. Its lower growth bound does not imply globally finitely many roots; old A004 §3's entire cos(sqrt(-i pi w)) test confirms that limitation.

The physical outer wall is analytic by the signed-radius proof in `R002/.../I/INTERFACE_CHECK.md` §I, including critical field zeros. Overlaps of the actual analytic germs identify their normalized branches and close the physical oval. It has windings (1,-1). The holomorphic form dz/(z-a0) has integral 2 pi i on it, so that oval cannot be the entire boundary of a relatively compact region of S. A surface with other boundary components is not excluded. The torus with period tau=1/2+ib has one nonseparating conjugation-fixed circle, so an antiholomorphic involution alone proves no separation. This abstract test has no actual source representation and is not a CB2D counterexample.

For B002, pi_1(X) is the kernel of `(m,n)->m+n`, with physical generator (1,-1). The homogeneous form has generator period i I_T. Hence

    beta_T=alpha(U,T)-(I_T/(2 pi)) dz/(z-a0)

is closed with all periods zero. It has a single-valued primitive K_T; on S with W_T=-iK_T,

    T omega=dW_T-(i I_T/(2 pi))dz/(z-a0).

The logarithmic term integrates to m I_T, confirming the sign. It cannot be dropped even though K_T is single-valued.

The primitive trace argument needs bounded coefficients of beta_T on a slightly larger one-sided product chart and a controlled actual sheet. Source-log derivatives split into a Cauchy term, integrable logarithmic terms, and regular terms. For example `J(t_a)/(z-a)=1/(z-a)+(w-bar(a))(J(t_a)-1)/t_a`; subtraction of the smooth source value controls the Cauchy trace. Smooth tubular half-charts have short internal paths, so integrating beta_T bounds primitive differences by C times Euclidean distance. Fixing one reference value supplies an absolute finite bound. No uniformity over arbitrary sheet indices or infinity is obtained. A continuous closed lifted path in finitely many compatible charts therefore has a well-defined generalized period by endpoint/log increments; open paths keep both endpoints. A continuous base path with unknown branch changes is insufficient.

Old A004 §4 (4.1)-(4.3) performs a DIFFERENT integral: a finite sum of pointwise full source equations integrated in original source arclength dt. There is no w_j' and no dw_j. With w_j(t) in a fixed compact K inside G*, finite actual log control, and measurable/continuous finite labels satisfying both phase equations, its kernels satisfy

    |K_j(t,s)|+|K_j^c(t,s)| <= C(1+|log dist_circle(t,s)|).

Smooth embedded compact Gamma is locally bi-Lipschitz in arclength, while disjoint compact parameter sets have separated images. The other coordinate is away from its source wall. The bound is integrable on the parameter torus, and q is smooth bounded; Fubini is valid without label differentiability. If labels permute, the sum is unaffected. If lifts or their integer parts are uncontrolled, C0 base labels alone do not provide this bound.

Thus I §6.3 correctly reduces the novelty claim: B002's trace representation does not newly pay a derivative debt actually needed by old A004's kernel pairing. The old residual

    D_Sigma(t,s)=K_Sigma(t,s)-K_Sigma^c(s,t)
                          -(i d_br/2)J0(k|gamma(t)-gamma(s)|)

is retained. The transposed mixed kernel evaluates roots over the other source parameter, so physical reciprocity cannot turn it into a Hermitian square. Both results remain conditional on a global mixed continuation that neither establishes.

## 7. C001: all matrix entries, both sources and the transverse sign

Set tau=J nu, nu_s=kappa tau, tau_s=-kappa nu, Q=|q|^2, j_q=Im(bar(q)q_s). On a zero wall,

    D^2U[tau,nu]=q_s, D^2U[tau,tau]=kappa q,
    D^2U[nu,nu]=-kappa q.

Thus for a_j=(partial_j-ikd_j)U, which is outgoing because it annihilates the original p,

    a_j=nu_j q,
    partial_nu a_j=-kappa nu_j q+tau_j q_s-ikd_j q.

In the Hermitian pairing `(bar(a_i)partial_nu a_j-a_j partial_nu bar(a_i))/(2i)`, curvature cancels. Writing R_q=Re(bar(q)q_s)=Q_s/2 gives exactly

    -(i/2)(nu_i tau_j-nu_j tau_i)R_q
      +(1/2)(nu_i tau_j+nu_j tau_i)j_q
      -(k/2)(nu_i d_j+nu_j d_i)Q.

For i=1,j=2 the skew coefficient is 1; its integral is proportional to integral Q_s=0. This verifies the cross terms rather than replacing the full pairing by an entrywise imaginary part. The outgoing far field is F_j=ik(theta_j-d_j)F. The leading radial flux has factor `k/(8 pi k)=1/(8 pi)` after multiplying by r, so

    B_Gamma=integral_Gamma[(nu tensor tau+tau tensor nu)j_q/2
                           -k(nu tensor d+d tensor nu)Q/2]
      =k^2/(8 pi) integral_S1 (theta-d) tensor (theta-d)|F|^2.

F is nonzero by exterior uniqueness and the impossible boundary requirement p=0 if s=0. Its continuity gives a nonzero open observation arc. A nonzero complex vector cannot have v dot(theta-d)=0 on an open circle arc. Hence the matrix is strictly Hermitian positive definite. Its boundary integrand need not be positive.

For d=(1,0), nu=(c,b), the entries are

    B22=integral cb j_q,
    B11=-integral cb j_q-k integral c Q,
    B12=(1/2)integral(c^2-b^2)j_q-(k/2)integral b Q.

The trace is the reused pressure identity. For BOTH actual equal-data walls,

    F(theta)=-integral_Gamma± exp(-ik theta dot a)q_±(a)ds,
    integral_Gamma± p bar(q_±)ds=-bar(F(d)),
    integral_Gamma± q_± H# ds=-norm(F)^2/(2 pi),
    B_Gamma-=B_Gamma+.

Here H is the same entire angular average of the common F. The q_± are the actual normal traces of the same continued physical field on different walls; no equality q_-=q_+ as functions is asserted. On the annulus the inner outward normal is reversed. The matrices cancel, consistently with Green conservation. No resonant mode has been deleted and no positive difference is available.

For the off-physical transverse current, v=i(U_z-U_w), v#=i(U#_z-U#_w). On S,

    v=-i(r+1)A, v#=-i(r+1)B,
    v_z=-i(rA)', v_w=-i A'/r,

and likewise for B. The dz contribution to alpha(v,v#) is `r(r+1)(AB'-BA')`; the dw contribution after dw=r dz is `-(r+1)(AB'-BA')`. Their sum is

    alpha(v,v#)|S=(r^2-1)(AB'-BA')dz=(r^2-1)A^2 h'dz.

On a physical positive loop v#=bar(v) and

    alpha(v,v#)=-2 Im(bar(v)partial_nu v)ds,
    integral alpha=-k^2/(4 pi) integral theta_2^2 |F|^2 <0.

These signs confirm I (7.10)-(7.11). The mixed expression is not |A|^2 or |h'|^2. For an actual closed S loop with winding m its ambient closed-form period is m times the displayed physical period, but no positive-mass arrival set has thereby become such a loop.

The circular algebra test in C001 §5 also checks: j_q ds=Q a sin(2theta)dtheta, integral `2cos^2(theta)sin^2(theta)=pi/2`, the odd epsilon contributions vanish, `-k integral cQ=a pi`, and B12=0. Thus B=(a pi/2)I with zero phase winding. It is not known to satisfy Sq=p and cannot replace actual q.

## 8. C002: strict energy, topology and every contour

In the actual physical annulus, div j=Im(bar(U)Delta U)=0 and j=0 on each zero wall. The form `j_y dx-j_x dy` is closed. Its period on the generator of the Jordan exterior is minus the flux of j; the divergence theorem moves that flux to the inner zero wall where it is zero. Consequently a global stream function exists with dpsi=j_y dx-j_xdy and j=J grad psi. This uses the actual generator, not a false simple-connectedness claim. Each wall has its own constant psi_±.

Where U is nonzero, |j|^2/|U|^2<=|grad U|^2, so the phase energy is finite. If it were zero, continuity would make j=0 on a nonempty disk where U is nonzero. A local logarithm then makes arg U constant there. The real Helmholtz solution Im(exp(-i beta)U) would vanish on connected G by interior analyticity, contradicting `sin(kt-beta)=O(t^-1/2)` along x=t d. Thus E_phase>0. The ordinary resonant Dirichlet identity `integral(|grad U|^2-k^2|U|^2)=0` still holds and is not contradicted by this different positive energy.

On A minus Z set `a=Im(dU/U)=(j_x dx+j_y dy)/|U|^2`. It is closed but can have periods. Direct wedge multiplication gives

    d(psi a)=(j_y dx-j_x dy) wedge (j_x dx+j_y dy)/|U|^2
            =|j|^2/|U|^2 dx wedge dy.

For every regular positive epsilon^2, Omega_epsilon={|U|>epsilon} is compactly contained in A; its boundary is a compact smooth one-manifold with finitely many components. Stokes includes ALL of those components with domain-boundary orientation. Monotone convergence along decreasing regular values gives the full positive energy. It supplies convergence of the total boundary expression, not separate vanishing of contours around isolated zeros, common-zero arcs, or degeneracies near wall-q zeros. Cutting the domain to name a phase introduces paired cut integrals; nonzero circulation may survive that representation. No such cuts or endpoints may be silently removed.

Only if U is zero-free in A and both wall q's are nowhere zero do small positive level contours reduce to the two smooth wall collars. The expansion U=tq+O(t^2) (with the outer signed-normal convention) controls the tangential phase differential. The two counterclockwise generator periods are the same 2 pi m, while the inner domain boundary is clockwise. Hence

    E_phase=2 pi m(psi_+-psi_-)>0.

The outer collar's constant minus sign does not change winding. A large physical circle has winding zero because U/p is close to 1, but the intervening zero set can change degree; this does not prove m=0. Nor does j=0 at both walls prove equal stream constants.

The resonant diagnostic is exact: for U=f(r)e^(im theta), `f''+f'/r+(k^2-m^2/r^2)f=0`, two consecutive simple zeros enclose a zero-free annulus with nonzero wall normal derivatives. With g=sqrt(r)f and V=k^2-(m^2-1/4)/r^2>=omega^2, the angle derivative of (g',omega g) is `omega(g'^2+Vg^2)/(g'^2+omega^2g^2)>=omega`; consecutive zeros exist. Then j=m f^2 e_theta/r, psi'=m f^2/r and E=2 pi m^2 integral f^2/r>0. This proves compatibility with retained nonzero circulation, not original scattering realizability. The Jacobian at zeros of cos(kx)+i sin(ky) is `-k^2 sin(kx)cos(ky)`, with both signs. Neither diagnostic furnishes a physical counterexample or justifies new source searches.

## 9. Same-object discipline, remaining proof boundary and reproducibility

Throughout the mixed calculation q means the actual INNER density of the fixed unit plane. Its full reflected phase uses bar(q), not another experiment. The graph is on the connected normalized component carrying the physical outer-wall germ, with canonical R; any local integer is its inherited integer. M001 restricts original disk angular mu to a measurable E of positive original mass. It does not select a new component or renormalize the measure for a mean-value identity. H, H#, full E/J/log kernels, and the original p remain in the chain. Physical q_+ is used only as the actual trace of that same field for the second wall identities.

I reconstructed the local computations and dependency passages explicitly discussed above. I did NOT reconstruct all nineteen R005 C inputs or its full final weighted contradiction; the old adjudication is retained solely at its existing `AUDIT_FINDING_ONLY` scope. It says positive mixed mass under a hypothetical original strictly nested pair. It does not say zero corner mass. I also do not independently certify the external proofs of uniformization/normalization/Rellich or every historical action theorem mentioned in the read files. The relevant classical statements and actual-source boundaries are treated at their stated existing scope. Reading a complete file is not certification of every downstream theorem in it. No external theorem search, whole-problem verifier, formalization, numerical experiment or model-backed helper was invoked.

|Obligation|State after this finite review|
|---|---|
|R005 C|Existing scoped audit level retained; no new independent full-chain certification.|
|M|UNPROVED: none of these identities excludes the required same-source positive mixed mass.|
|General N2|UNPROVED: C is insufficient, M remains open, and this is not a fresh complete N2 reduction audit.|
|General X2|NOT_COVERED in this review; no full nonnested/hidden-fluid proof is supplied.|
|Original CB2D|UNPROVED; no complete original-target blueprint is present.|

**Exactly one first open mathematical arrow:** the complete original fixed unit-plane source, on the SAME q, normalized S and original mu, excludes C's forced positive-mass mixed witness while retaining forcing, full mixed-source remainders, actual cut/end/sheet terms, and zero-set/circulation contributions.

The source-endpoint error in the new integration is a correctable representation defect before using that formula; correcting it does not close this arrow. Missing proof is not evidence that M, N2 or CB2D is false. Conversely, checked algebra and compatible signed periods are not an exclusion theorem.

Reproduction is symbolic: verify both hash manifests; replay the product derivatives in §4; expand d-alpha and the Green normal signs in §5; differentiate the fixed-cut N2b formula before any endpoint reinterpretation using §3; check finite-sheet bounds and logarithmic domination in §6; expand all Hermitian entries and physical/mixed signs in §7; apply full-boundary Stokes to regular superlevel sets in §8. `READ_LEDGER.json` records the exact local texts used. Native memory calls wrote only inside this checker copy; their actual interface returns are saved alongside this report. No canonical/control or historical author file was changed.

The recommended single next decision is in `NEXT_DECISION.md`: preserve a correction-required recovery checkpoint, require an integration-only fixed-cut erratum before treating (6.5) as source-complete, and keep the original Goal paused without automatic R007 or new M research.
