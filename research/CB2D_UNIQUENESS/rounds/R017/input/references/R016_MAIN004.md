# R016 MAIN004 — source event, complete mismatch, and the finite escape budget

2026-10-21 UTC. SAME main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf, problem cb2d/CB2D-R001-20261016. RH_MODE=RETHLAS_ONLY, TERMINAL_DUAL_TRACK. Requested gpt-6-astra/ultra; backend weights UNKNOWN. Original T0 01:27:25Z and hard end 07:27:25Z remain. Verdict: **CHECKPOINT**. This is mathematical disposition, not a control or publication action.

## 1. Statement, objects, and exact evidence boundary

The newly supplied source-event calculation and the complete missing-character exclusion are compatible. The former concerns a point of the actual original outer source. The latter concerns the entire source, complete annular kernel and complete physical far-field difference. I reconstruct their connection and derive below an exact finite-deformation identity showing the terms a symmetry-breaking matching would still have to pay.

Use normalized coordinates y=k O^T x, Oe1=d. This keeps the ORIGINAL coefficient-one plane p=e^{iy1}; it is not new illumination. Let b=j_(1,2),

    Omega_t={r<b-t cos(4theta)}, D_t=B_(A(t)), 0<=t<=1.61,
    V_t=Omega_t minus closure(D_t).

A(t) is the exact mixed-ground variational radius in C002, not a fitted shell radius. The full real energy-one kernel is K_t, its complete complexified outer normal space is N_t. Set Q=Pi_2, the rotation-by-pi/2 character -1 projector. The inherited MAIN003 statement, now supported by one scoped R004 reconstruction, is

    Q K_t=0, Q N_t=0,
    Qp=(cos x-cos y)/2,
    ||Qq_t||L2(ds)>0, Q(F_Dt-F_Omegat)!=0.                 (1.1)

This holds across ALL retained NN crossings. Cyclic C4 symmetry here is distinct from the C^4 topology of graph perturbations. The latter supplies only a qualitative neighborhood, restricted to legal C-infinity endpoints. No numerical tube or eta=.05 conclusion follows.

Full new carrying versions read in this stage:

| Object | SHA256 | Evidence level |
|---|---|---|
| C003 PERSONAL_CONSTRUCTION_003 | 98b7c4fb0c0e1ae0f142a3f8e8d8fd055dc64aa2516ef599029ee6d1c8c8db54 | Author continuum/arithmetic certificate; R005 not supplied |
| C003 ARITHMETIC_DERIVATION_003 | 70c8e11e739fb9cbe1ab908b48325e3a064b5d4ff471bd4e76e4b4b48833f902 | Explicit arithmetic-model proof, not independent acceptance |
| R003 TARGETED_REVIEW_003 | 967d57ea1e4bc484d07aca7d5aee383c10a9a962144b5466cac5be918ab78379 | One scoped continuing nonauthor reconstruction |
| R004 TARGETED_REVIEW_004 | 45a1033cea565675c671cb9371a9b6f0203b8432f581e82ff22f0c0eb5f12bc6 | One scoped reconstruction of MAIN003 and qualified auxiliary estimates |
| Coordinator012 source floor | d78712a6bc9bb8bca09c6f51f576bb6fd6ea07e57da496af68dda48d22fbf069 | Author supporting corollary; R005 check pending |
| Coordinator013 direct inverse | 78a4503bf01b0dcfffa3b1e8204f4f5ec373f87f5d6188cde70f4a237d3f75c0 | Separate author alternative; not substituted into C003 |

The 288 supplied manifest entries all match. MAIN002/003 and previously fully read C002/P002 are reused at exact hashes; this does not invent new historical reading or extend a review. The full C003 final code relevant to geometry, special functions, finite approximant, residual calculation, all error budgets and final degree test was read. My smaller executed check parses all supplied coefficients and recomputes the final integer-budget join; it does NOT replay the 39-million-pair range calculation or the 1280-by-24 physical kernel calculation. Their original evidence remains C's, with R005 independently checking it. No favorable R005 report is anticipated.

## 2. The actual continuum source estimate, reconstructed independently of the disputed inverse

All formulas in this section use normalized k=1, material normal nu pointing into exterior fluid, and physical arclength ds. Write S v for the outgoing single layer with Phi=i H0^(1)/4, V for its trace and K' for its average normal derivative. The original field U=p-Sq gives

    Vq=p, (.5I+K')q=partial_nu p,
    A q=(.5I+K'-iV)q=partial_nu p-ip.                    (2.1)

These are complete operators, with both phases and all resonances. They do not make q a free load.

### 2.1 Direct star-combined identity

For a smooth density v let u=Sv and alpha=x.nu. Define

    Bstar v=alpha(.5I+K')v+x.grad_Gamma(Vv)+(.5-i|x|)Vv.

For a Helmholtz solution let j=Im(conjugate(u)grad u), r=|x| and

    F=2 Re[(x.grad conjugate(u)+(.5+ir)conjugate(u))grad u]
                    +( |u|^2-|grad u|^2 )x.

Expanding the divergence in two dimensions gives

    div F=|u_r-iu|^2+|grad u|^2-|u_r|^2 >=0.             (2.2)

For clarity, the ordinary Rellich part contributes 2|u|^2; the added real gradient contributes |grad u|^2-|u|^2; and -2rj contributes -2 Im(conjugate(u)u_r). Their sum is (2.2). This verifies the sign and factor without importing the ordinary-CFIE inverse constant.

Integrate in the material and its exterior. A small circle at the origin has vanishing flux. The full outgoing expansion gives O(1/r) integrated flux at infinity. On the material wall the combined flux is F^- .nu-F^+ .nu. Since u and its tangential derivative agree, n_- -n_+=v and (n_-+n_+)/2=K'v, the wall term is

    2 Re integral [alpha K'v+x.grad_Gamma(Vv)+(.5-ir)Vv] conjugate(v) ds.

Thus

    Re <Bstar v,v> >= .5 min(alpha)||v||_2^2.            (2.3)

This is the smooth two-dimensional identity C identifies with SCWGS11 Theorem 4.4. The stated specialization and its complete local/jump/infinity proof are present here; no broader theorem about arbitrary A is used. In particular the apparent factor discrepancy in the extracted CW--Monk ordinary inverse proof, the separate R004 specialization, and coordinator013 are not dependencies of (2.3).

### 2.2 Three residuals and the full pointwise conversion

Let qapp be C's EXACT frozen Fourier--Chebyshev function. Put

    rV=Vqapp-p, rA=Aqapp-(partial_nu p-ip), rD=partial_theta rV.

For e=qapp-q, on x=R(theta)e_r and s=sqrt(R^2+R'^2),

    Bstar e=alpha rA+(RR'/s^2)rD+[.5+i(alpha-R)]rV.      (2.4)

The source integration speed belongs to its integration variable; the normal is at the evaluation variable. Since length<68, alpha>2.70, alpha<8.63, |RR'/s^2|<=.5, and |.5+i(alpha-R)|<9.13, (2.3) yields

    ||e||_2 <=sqrt(68)/1.35 (8.63 deltaA+9.13 deltaV+.5 deltaD). (2.5)

The entire ordinary kernel satisfies

    sup_x int |K'(x,y)-iPhi(x,y)|^2 ds_y <324.            (2.6)

I checked the argument: the global chord lower bound is 3.44 times shortest angular separation; Taylor's integral remainder gives |nu_x.(x-y)|/|x-y|^2<2. Small-argument Bessel series give r|H1|<2 and |Phi|<=1+log^-(r). For r>=1, the stated Bessel ODE energy gives |H1|<=sqrt(10/r), |Phi|<.5. Hence the whole kernel is bounded by 2+log^-(r). Its squared row integral is bounded by 10.8[8pi+12/3.44]<324. The logarithmic diagonal is integrated, not sampled or discarded.

Using .5e=rA-(K'-iV)e gives

    ||e||C0 <=1901 deltaA+2009 deltaV+110 deltaD.          (2.7)

The factor follows from 36sqrt(68)/1.35<220: 2+220*8.63<1901 and 220*9.13<2009. This promotion is a full-kernel estimate on smooth e, not point evaluation on bare L2. No interior Dirichlet eigenvalue has been removed.

## 3. What the finite computation actually pays

### 3.1 Exact approximant and complete tails

The seed file SHA256 is dab27b55b12740fad1fd03ed78db4077638d49670085d1b628d58289d7a11df8. It defines exact dyadic coefficients, including the split +/-128 Nyquist mode:

    qapp(t,theta)=sum_(l=0)^6 sum_(n=-128)^128
        c_(l,n) T_l((t-t0)/.001) exp(in theta),
    t0=1.603939303, theta0=.306698093.                    (3.1)

The correctness of a floating seed solve is not assumed. The object in (3.1) is checked by its complete residual. Its finite Taylor/polynomial bound includes the absolute center value, both exact rational J slopes, all coefficient terms and the fifth-order exponential tail. It does not subtract an approximate base source for free.

The complete source kernels split as aV L+bV and aK L+bK, with L=log(4sin^2((theta-s)/2)), zero mean and nonzero coefficients -1/|n|. Here

    aV=-J0(r)s(s)/(4pi), aK=J1(r)[(x-y).nu_x]s(s)/(4pi r).

All regular Hankel terms in the displayed bV,bK were retained and checked against the J/Y series. The divided difference D of Z(theta)=R(theta)e^(i theta), and its reflected polynomial Dsharp, give W=DDsharp=r^2/[4sin^2((theta-s)/2)]. On the .14 angle strips and rho=64 parameter ellipse the proved perturbation is less than the real |D|, giving |D|>.35 and |D|<19 with analytic logarithms. The tangent term in d/r^2 cancels before division, making its analytic extension legitimate. With the actual complex speed/normal bounds, the entire split integrands and residuals have common majorant 10^18. To continue the output variable, the source contour is shifted with theta; L then stays a fixed integrable real-variable factor. It is not treated as a bounded holomorphic kernel.

The Fourier/product-rule alias allowance at N=1280, theta interpolation and differentiated theta tails, and rho=64/24-node Chebyshev tails are all included. Lebesgue constants are bounded by 18 and 10. The theta derivative amplification is 640*180, so the derivative allowance is the largest contribution to the final bound. No agreement of node counts is used as a tail estimate.

### 3.2 Arithmetic and actual check performed by main

C's arithmetic model is binary64 round-to-nearest basic operations and exact BigInt/bit operations. Twofold local errors are charged at 256*2^-106 times positive operation majorants; underflow is charged separately. Host transcendental values are not presumed exact. Actual sqrt seeds/log2 exponents and all angle ranges are audited, and source/geometry/transforms are explicitly charged. The data/code cover 39,290,880 off-diagonal chord pairs and 1,637,120 angle differences. This is not a formal hardware/engine proof.

I read the complete operation lemma, the implementations and the final range/budget objects. The positive forward budget is 1.2346707541e-16 per complex residual sample, enlarged to 1e-14. The complete finite residual arrays and finite coefficients were parsed; all 249,358 stored twofold words checked by my script are finite and normalized. I recomputed the final coefficient sums and their exact 224-bit interval arithmetic join. They agree with C's saved endpoints. The 12MB residual array was processed in full by this check, not claimed as a human line-by-line reading or a fresh kernel execution.

The separate actual exit-zero return is CERTIFICATE_JOIN_EXEC_RETURN_004.json. In particular it reproduces

    deltaV <1.880595e-12,
    deltaA <3.170305e-12,
    deltaD <1.163223e-9,
    ||q-qapp||C0 <1.377594e-7.                            (3.2)

Combining (3.2) with the finite approximant remainder gives

    |Re q-(J Delta)_1| <1.550048e-7,
    |Im q-(J Delta)_2| <1.569437e-7,
    J=[[-.0043806,.0148852],[.0052681,-.0896631]].          (3.3)

All displayed bounds are rounded upward from the exact endpoints. The lower endpoints of an error-budget interval are NOT lower bounds on the true error. My check did not rerun the large residual/range computations, and does not certify the JS arithmetic model independently. I found no new defect in the analytic join or final-budget reconstruction. C003 remains AUTHOR_CERTIFICATE_PENDING_R005; the pending independent executable reconstruction is not replaced by my confluence.

### 3.3 Exact degree consequence and what it cannot say

det J=.00031436145374>0. The inverse absolute row sums are <333 and <31. The reproduced bounds after J^-1 are <.00005220 and <.000004818, strictly smaller than the rectangle half-widths .001 and .0001. The straight boundary homotopy to the displacement therefore has no zero, and its degree is +1. Conditional on the full certificate just identified, the SAME original source has an actual simultaneous zero in that rectangle. Reflection q(t,-theta)=q(t,theta) gives the reflected event rectangle with degree -1. The existence statement uses continuity and absolute error, not derivative closeness.

It does not prove an invertible actual source Jacobian, uniqueness of a zero, a winding jump in t, or nondegenerate splitting under eta. This distinction is substantive. For example the analytic map G(x1,x2)=(x1-rho sin(x1/rho),x2) stays uniformly within rho of the identity and has degree one on a sufficiently larger box, but its Jacobian is singular at zero. Multiplication by the fixed J gives the same countertest for a proposed inference from a C0 comparison to derivative invertibility. This is only a nonphysical inference test; no new source is substituted.

If the event claim survives R005, it refutes the UNCONDITIONAL assertion that every original unit-plane source is everywhere nonzero for every legal obstacle. It does not refute a statement additionally conditioned on the obstacle belonging to an actual equal-data pair: the present symmetric pair is already unequal-data by (1.1).

## 4. Explicit complete source floor and a separately labeled elementary check

Coordinator012's floor can be checked without changing the actual source or importing a freely chosen test load. On the whole t interval, symmetry gives

    V Qq=Qp=g, g=(cos x-cos y)/2 on Sigma_t.               (4.1)

At theta*=pi/8 the radius is exactly b. The exact half-angle brackets give 0<b cos(pi/8)-2pi<.2 and 0<pi-b sin(pi/8)<.47. Therefore g(theta*)>.934775. Since |grad g|<=1 and |gamma'|<10.77, on the fixed arc |theta-pi/8|<=.01, g>.8. With ds>=5.4dtheta,

    ||g||_2^2 >.8^2*.02*5.4=.06912>.26^2.               (4.2)

This is a full fixed-arc statement about the ORIGINAL plane, not the source-event point or a sampled value. It is unchanged as t passes through the proposed event.

Here is a NEW MAIN author check of the needed real-axis H0 bound, distinct from the externally cited amplitude premise in coordinator012/R004. For 0<r<=1, the absolutely convergent series and log2-gamma<.117 give |J0|<=1 and |Y0|<.28+.65 log^-(r), using sum H_j(r^2/4)^j/(j!)^2<=(r^2/4)e^(r^2/4). Thus |Phi|<.325+.1625 log^-(r). For r>=1 set w=sqrt(r)H0^(1)(r), Q0=1+1/(4r^2). Then

    E=|w'|^2+Q0|w|^2, E'=-|w|^2/(2r^3)<=0.

The exact at-one J/Y series already used by the C interval code give

    E(1)=|H0(1)/2-H1(1)|^2+(5/4)|H0(1)|^2
         <1.5<1.3^2.                                   (4.3)

My new exact computation encloses E(1) at 1.4261349588815893. Hence |H0(r)|<sqrt(1.5/r)<1.3 for r>=1. This proves the same global Phi bound by a direct ODE identity, with no Watson monotonicity import. It is new author supporting work, not retroactive R004 or R005 acceptance.

The global chord lower bound 3.44 delta and speed<10.77 yield

    int log^-(|x-y|)^2 ds_y <4*10.77/3.44<3.54^2,
    sqrt(length)<8.23,
    sup_x ||Phi(x,.)||_2 <.325*8.23+.1625*3.54=3.25.

The numerical sum is EXACTLY 3.25; strictness comes from its geometric factors, not a fabricated smaller rounded sum. Kernel symmetry gives the column bound too. Cauchy--Schwarz and Schur give ||V||_2<3.25*8.23=26.7475<27. Therefore

    dist_L2(q,N)>=||Qq||_2>.26/27=13/1350>.009.            (4.4)

All finite scalar comparisons were separately checked in CERTIFICATE_JOIN_CHECK_004.js. This is an explicit complete wall-source floor on the SAME symmetric family, including all NN crossings. In original physical units it is >.009 sqrt(k), because q scales by k and ds by 1/k. It is NOT a numerical far-field floor or an asymmetric neighborhood radius. The complete surface-response map is not given a bounded inverse by (4.4).

The source event has q(theta_e)=0; (4.4) controls its nonlocal four-point character projection on the whole wall. There is no contradiction. None of (4.1)--(4.4) divides by q or assumes its nonvanishing.

## 5. The three different zero statements and the corrected old phase line

C002's selected mixed-ground pair Psi=(partial_nu phi_c,partial_nu phi_s) is nowhere zero and has degree one. Its complete-rank-two status at the source event is not proved. At a retained NN crossing additional real normals are not omitted, but none can create character 2 by MAIN003/R004.

MAIN002 assumed a COMPLETE isolated doublet with a common conormal zero and a generic nonzero determinant of jets. Its local cap dominance and crossing are now supported only at those assumptions by R003. The actual C003 q zero does not instantiate that hypothesis: the selected pair here is nonzero, and the full NN complement is still unresolved. Conversely the conditional conormal event did not establish a q zero. At a hypothetical rank-two matching, independent real phases would make the real coefficient matrix invertible, giving q=matrix times Psi and identical zero sets. Such matching is absent here.

R003 correctly rejects MAIN002's literal claim that the plane/conjugate combination is outgoing. The present-dated replacement is:

    U=e^(2i alpha) conjugate(U) would give
    p-e^(2i alpha)conjugate(p)=-s+e^(2i alpha)conjugate(s).

The right side DECAYS as O(r^-1/2); it includes an incoming conjugate term, so Sommerfeld outgoing is not asserted. A nontrivial real combination a cos(kd.x)+b sin(kd.x) has positive limiting squared mean along the d ray and cannot decay. This proves phase independence in the connected OWN exterior after genuine open-set continuation. It does not identify hidden X2 fields. This is the already R002-checked decay argument, explicitly replacing the flawed wording only in this new note; MAIN002 bytes remain unchanged.

P002 retains the whole-wall phase-shear density omega=Im(conjugate(q)q_s), normal zeros and the regularized-current boundary contributions. At a q zero, omega vanishes at that point; no whole-wall signed integral is thereby forced to zero. An argument/phase at the zero is undefined, so its boundary index or limiting concentration cannot be deleted. P's positive transverse far-field moment is paired across both complete walls and retains its mixed term. The checked MAIN003 algebraic countertest still blocks extracting a positive discrepancy from it. Nothing in the new point event supplies the missing sign or a general N2/X2 implication.

## 6. A new complete finite-deformation accounting of the unpaid arrow

The following is a MAIN author calculation, not a new exclusion of arbitrary asymmetric pairs or a certified finite step. Its purpose is to test exactly what a source event could remove from the old obstruction. It removes none of the displayed complete terms.

### 6.1 Full source equation on a fixed reference wall

Fix any base t in the family and let Phi_epsilon be a real orientation-preserving C^3 diffeomorphism of the closed base annulus to a genuinely deformed annulus, carrying BOTH walls to legal separated C-infinity endpoints. It can be extended in collars as needed. All traces below are scalar pullbacks to the base wall; V_epsilon includes the FULL source arclength Jacobian. No unitary pullback factor is silently omitted. q_epsilon is the actual outer source for the original p, and p_epsilon=p composed with Phi_epsilon on the outer wall. Then

    V_epsilon q_epsilon=p_epsilon.

Q and V0 commute only on the reference geometry. Therefore the exact nonlinear relation is

    V0 Qq_epsilon=Qp0+Q(p_epsilon-p0)
                         -Q(V_epsilon-V0)q_epsilon.      (6.1)

All regular/logarithmic and moving-source terms live in the actual difference of operators. In particular changing coefficients in a spectral representation at fixed geometry does not alter q_epsilon or either side of this equation.

### 6.2 Complete character resolvent and both-wall physical field

Write J_epsilon=det D Phi_epsilon and a_epsilon=J_epsilon D Phi_epsilon^-1 D Phi_epsilon^-T. The pulled-back volume operator is

    L_epsilon=-div(a_epsilon grad)-J_epsilon,
    L0=-Delta-1, DeltaL=L_epsilon-L0.

This includes the mass Jacobian. Let B_epsilon w be the pulled-back ACTUAL outer normal derivative, namely (nu_epsilon composed with Phi_epsilon).D Phi_epsilon^-T grad w. It is not confused with an unweighted variational conormal. Set DeltaB=B_epsilon-B0. The full operator is allowed every resonance. Only the reference character-2 Dirichlet resolvent R2=(L0 restricted to Q)^-1 is used; MAIN003 proves its gap through all NN crossings. On the smooth base annulus it maps L2 into H2 intersection H0^1, with finite geometry-dependent norm C_R. No numerical value is supplied.

For the ACTUAL inner total field set w=U_(D_epsilon) composed with Phi_epsilon. It obeys L_epsilon w=0, has inner trace zero, and has actual outer trace T. Its inner normal is the actual inner source, not a free loading. If an equal-data pair existed, T would be zero. In that case Qw=-R2 Q DeltaL w and outer source continuity would give

    Qq_epsilon=-B0 R2 Q DeltaL w+Q DeltaB w.             (6.2)

No rank-two hypothesis or selected-mode ansatz has been used. Every other cluster component stays inside the ACTUAL w. The whole complementary source is not replaced by a coefficient norm.

Combine (6.1)--(6.2) and use (4.2), ||V0||<27. A matching in such a chart must satisfy

    .26 < ||Q(p_epsilon-p0)||_2
          +||Q(V_epsilon-V0)q_epsilon||_2
          +27[ ||B0 R2 Q DeltaL w||_2+||Q DeltaB w||_2 ]. (6.3)

The quantities are all on the reference complete outer wall, with volume terms over the complete reference annulus. The right side is not known to be small at eta=.05. For a SMALL specified chart, bounded trace/elliptic maps give a bound of the last bracket by a geometry constant times ||Phi_epsilon-id||C3 ||w||H2. This is an actual-field norm, not a shrunken core probe or far-field norm. The terms involving V and p have their own full boundary/source costs. Neither the event degree nor a source zero supplies their constants or values. Equation (6.3) is a necessary finite escape budget, not an assertion that any controls realize it.

### 6.3 The full off-root formula retains the lift and outgoing trace

Away from matching, T must NOT be set to zero. Choose a smooth full trace lift ell, with inner trace zero and outer trace T, and put v=w-ell in H0^1. Then

    L0 Qv=-Q DeltaL v-Q L_epsilon ell,
    Qv=-R2 Q DeltaL v-R2 Q L_epsilon ell.

The exterior difference U_D-U_Omega is outgoing and has trace T on the actual outer wall, so with the same physical normal

    q_epsilon=B_epsilon(v+ell)-Lambda_out,epsilon T.

Consequently the complete relation is

    Qq_epsilon=-B0 R2 Q DeltaL v+Q DeltaB v+E_T,
    E_T=-B0 R2 Q L_epsilon ell+Q B_epsilon ell
                                    -Q Lambda_out,epsilon T. (6.4)

The term L_epsilon ell is the volume forcing, not zero because a trace is a Helmholtz product. In original two-complex-coordinate notation a lift of the form ph retains L(ph)=4 eta p h'. All modes of the outgoing trace response and both original sources remain. Substitution into (6.1) retains V0 E_T in the full budget; setting it to zero at a nonroot would be the same unpaid source deletion the earlier stages rejected.

The physical difference is the complete outgoing far-field map of T. Its nonzero reference character is established by actual projected Rellich, not by dividing (4.4) by an unbounded inverse. There is no paid conversion of (6.3) or a C0 point event into a physical contraction. Differentiating any part of (6.1) or (6.4) along a path also differentiates the complete moving operators on the existing defect. That transport and cumulative geometry cost cannot be suppressed.

### 6.4 What the calculation decides

At the symmetric base DeltaL=DeltaB=DeltaV=Deltap=0, so (6.3) fails, as it must. At a source event q(theta_e)=0, no complete term in (6.1)--(6.4) vanishes. An asymmetric candidate needs a finite change that pays the reference .26 plane trace, with the original complete source and actual annular field, not merely a local zero. NN isolation is not needed for this necessary accounting, but a construction claiming an exact full lock must still control every cluster. No such finite source/shape correction, quantitative real inverse, or response contraction has emerged from the supplied evidence. The eta=.05 rows remain unlocked discovery, not a numerical counterexample to this budget or the qualitative tube.

This is the precise failed terminal implication: C0 source-event existence does not give a realizable finite complete-response cancellation of the right sides in (6.1)--(6.4). The failure is supported by the retained actual source and volume/trace terms, not by the absence of a supervisor formula. I do not request a generic inverse theorem or start another derivative/radius campaign to rename it.

## 7. Review adjudication and the single next decision

R003 is one scoped nonauthor support for the exact at-least-double family, selected nonzero pair, local rank and conditional cap/crossing claims, with all complete-rank/generic-event hypotheses retained. The phase-wording qualification above is real. Its present-dated provenance clarification confirms all 39 supplied R002 entries were present/matching; old missing-log prose stays unchanged. I do not backdate new reading.

R004 supports MAIN003's exact missing-character theorem, source obstruction, physical projected mismatch, and qualitative legal graph neighborhood. It gives no numerical tube radius. The disputed ordinary inverse transcription, R004's new specialization and coordinator013 remain distinct: C003 instead uses (2.2)--(2.7). My direct H0 energy supplement and finite-deformation accounting are new MAIN author work and inherit neither review. R005 has not been supplied/read here; C003 and coordinator012's new numerical floor are not promoted to independent acceptance by this confluence. No two-fresh complete branch gate has been met.

**One next decision: recommend a bounded mathematical CHECKPOINT, freezing the current construction/escape lines after the already running R005 scoped check and delivery are recorded.** Do not reopen the symmetric family, enlarge eta/radius scans or launch derivative certification merely because the source point event is now supported author-side. The different original-source, spectrum, local crossing, nonlocal event, phase/current and full finite-deformation attacks have been executed. Their strongest surviving connection is the coexistence of a possible/author-certified point event with a complete positive source floor and nonzero physical mismatch; the necessary finite escape budget is still unpaid. This is not a proof that future mathematics cannot find a different mechanism, and it does not redirect independent P general research or operate any process/Goal.

The first unpaid terminal arrow is a finite legal symmetry-breaking mechanism with COMPLETE actual source, spectral cluster and physical-output control that pays (6.1)--(6.4). No new original physical input capable of doing that has been supplied or derived here. General N2 is not assumed rank two; X2 hidden fields are not identified.

U unproved; B not constructed; certified near-root none; general N2/X2/X0/M and original CB2D remain unresolved. A source zero, if independently upheld, is a scoped counterexample only to unconditional source nonvanishing. The exact symmetric family is still excluded by its one scoped nonauthor reconstruction. R005 C and all older limited scopes remain unchanged. No whole verifier, Lean, native-memory success, publication, Goal pause or process stop is claimed. No automatic R017.

## 8. Reproducibility

Run only the new own script `node results/cb2d/CB2D-R001-20261016/CERTIFICATE_JOIN_CHECK_004.js` in this cwd, with its already-written output moved aside only in an explicitly new reproduction directory. It exclusively creates its own output and reads the fixed source modules/data. The current actual return is saved separately; it is not a future-execution claim. This main check confirms the final exact join, stored coefficient normalization and supporting scalar/ODE comparisons. It does not replay C's expensive forward or range program, certify a C1 source derivative, or replace R005.

READ_LEDGER_004 distinguishes complete proof/code reads, parsed finite data, and prior exact-hash reuse. INPUT_BINDING_004 binds all 288 packet entries. The current source/refusal/provenance histories and every earlier 001--003 artifact remain immutable. All new outputs carry current-stage dates and their own checksum manifest.
