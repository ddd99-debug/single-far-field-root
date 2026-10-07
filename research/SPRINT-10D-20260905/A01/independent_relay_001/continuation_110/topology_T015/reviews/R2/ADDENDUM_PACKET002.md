# Independent addendum — packet002 mathematical repair

Terminal verdict: **CHECKPOINT**

R2-01 is resolved for the new packet002 object at its declared finite researched-boundary scope. I found no further error in the center-frame repair after reconstructing its first and second moments, full kernel-coordinate change, source/field transformation and cost implications. This is an independent check of the lead-authored repair, not a reviewer-authored carrying repair. Packet001 and my FIRST_REPORT remain unchanged; this conclusion does not retroactively accept their literal mathematical bytes.

No rank-one result, new real inverse, transverse nonlinear step, protected state range, original-plane endpoint, CB/SC conclusion or service acceptance follows. The single first open arrow remains the actual permitted-real source/core response and strong cost for nonlinear residuals transverse to the known C105 arc on a protected region beyond OLD SECTION.

## Identity, exact binding and preservation

Same independent NONAUTHOR R2 context; finite C110 / c018_topology/T015; lead/Goal reference 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra / ultra unchanged; fork_context=false, backend UNKNOWN. No model test or new context was used.

Packet002:

- BINDING.json: 18602b5db68e2f23cc97c6bddcd3dd34e65da01f278b8f8a5c7a0c63ac32efe9.
- CHECKSUMS.sha256: 879dc9a599375bb00bf9b7d16f2e1f2081534c41b77268d03bb7d19aca90b633.
- REVIEW_PACKET.md: cda977edaf18911efa4a6ca17775c3248a614bb251a66ab195e1a8597ed9a599.
- ERRATA.md: 33a2777f2fc619f95b0af580be15e0d413ff6f76d4cae417eb9701c52c4a990c.
- MATHEMATICAL_DIFF.json: 39e45f3c276d246e538d2b07f10341c9caab0bcd82507660d9fcc3de786839da.
- math/CENTER_FRAME_MATH_REPAIR_007.md: 99dddead5ccf5cf7c110ad12e713ac820a3f1b937a91d1c75a48bf38d3774ca4.
- Corrected math/B001.md: ffa35dbfadf6d8b1b6dcfe78382e3b13c5a711de05f5cce9dd370250c4049b04.
- Corrected math/C002.md: a9658a02fd1a5bb5083cad88d726adcff70aaf0dfe476cee503beb20d035e823.

All 58 files matched their bound hashes and sizes. The checksum list has 59 entries, including BINDING.json, and all matched. Literal byte comparisons against packet001 give 52 unchanged files, three changed existing files (REVIEW_PACKET, B001, C002), and three new files (ERRATA, MATHEMATICAL_DIFF, repair007); no old packet file is missing. Each B001/C002 change is exactly one occurrence of the declared replacement, with no other text change.

All 55 original packet001 file hashes still match their original binding. All 29 files listed in my original review-output checksum manifest remain unchanged. In particular FIRST_REPORT.md is still SHA256 22d970aa2ab12b66b7598152116af315acf84e97443330734434a255ab71ff54. Both the prior findings and the existing reproduction/receipt records are preserved.

Machine evidence: PACKET002_HASH_AND_DIFF_CHECK.json and PACKET002_PRIOR_OUTPUT_PRESERVATION.json. No mathematical program was rerun. Hashing, literal byte comparison and reading files are the only new executable operations.

## Read and exposure scope

Fresh FULL reads: the entire revised REVIEW_PACKET.md, ERRATA.md, MATHEMATICAL_DIFF.json, repair007 (all 121 lines), corrected B001 (all 121 lines), and corrected C002 (all 182 lines). BINDING was read and all checksum entries were consumed for validation.

The unchanged mathematical corpus was compared against my prior reading through exact bytes. This is not a claim that it was all reread this round. The prior FULL scopes carry only because those exact source bytes are unchanged. The combined C105_PROOF remains PARTIAL as a whole file: its complete main proof, lines 1–1440, was read for FIRST_REPORT; its appended corpus was not exhaustively read. This round I additionally reread its lines 1067–1086, 1228–1246 and 1256–1287, which explicitly distinguish the two center frames. Required separate C095 sources retain their prior FULL read scope. The public BM1988 source retains only the prior partial local scope; no public paper or new reference was consulted this round.

No peer report or peer mathematical verdict was read or supplied. I used no verifier/reviewer service, native-memory/search retry, model identity test, descendant, Goal/Git/API/account/config/service/DB operation or discovery branch. Historical classifications remain exposure rather than premises. The repair refers to an accepted C109 forward object; I checked unchanged mathematical bytes and the relevant independence of its forward argument, not that label as evidence.

## 1. Correct first moment and synchronized physical frame

Repair007:7–31 now fixes hats to the uncentered material and y coordinates:

    x=y-z e3,    A=Ahat-z e3,    barycenter(A)=0,
    U(x)=exp(-iz) Uhat(x+z e3).

Spatial translation has unit volume/area Jacobian and preserves material-outward normals. The field's normal derivative receives exactly the same constant phase. The incident transforms to (1-t)q_z+t p because exp(-iz)p(x+z e3)=p(x). The translated scattered field remains outgoing. These statements use only the same fluid points under translation.

Differentiating M/V gives on a body with barycenter b

    Db[h]=V^-1 integral (coordinate_3-b)h dS.

After translation, y_3-z=x_3 and the speed is pulled back to the corresponding wall. Hence ell_hat and ell_c are equal on those corresponding pre-centering speeds, with

    ell_c(h)=V^-1 integral_boundaryA x_3 h dS.

The distinction between a transported pre-centering speed h and the actual centered speed X is now explicit. The erroneous additional -z V'(h)/V term is absent. Divergence gives integral tau=0 and integral x_3 tau=V, so ell_c(tau)=1, but the repair does not use this identity alone to validate a barycenter formula.

I compared this directly with C105_PROOF:1069–1086: its current centered equation has x_3, while 1230–1239 explicitly refers to the uncentered material when using coordinate minus barycenter. Corrected B001:112 and C002:66 now agree with that distinction. The original R2-01 objection is therefore mathematically addressed, not merely renamed.

## 2. Actual field identity, complete high kernel and all low rows

In repair007:35–47, a and b in L denote the actual physical normal derivatives. If using B001/C002's phase-normalized operators, all sources are phase-normalized by the same factor before the scalar projection. These are the two already-declared equivalent conventions.

Since U vanishes on both whole walls, DU=(partial_3-i)U has boundary traces a tau_A and b tau_B. Its scattered part is outgoing. Therefore the actual inner solver gives

    DU=DI+P_A[a tau_A-(DI)|A],
    L(tau_A,tau_B)=M(DI),    DI=(1-t)Dq_z,

with the displayed positive sign and Dp=0. Starting from L(h,k)+Mf0=0, the prescribed

    s=ell_c(h),  X=(h,k)-s(tau_A,tau_B),  f_true=f0+s DI

satisfies both ell_c(X_A)=0 and L(X)+Mf_true=0. The outgoing derivative remains P_A[-f_true|A-a X_A]. There is no extra incident direction; s is fixed by the complete response.

I checked C4 with all kernel coordinates retained. Its premise is the actual fixed-state Fredholm/high-complement setting of corrected B001:91 and C002:46, including tau_A in the declared domain. It is not an assertion of Fredholmness everywhere. Projection of the same translation identity yields

    q_c=-B tau_A,    l_c=-L_low tau_A,
    Pi q_c=0,       Gamma q_c=-tau_A+P_K tau_A.

Thus its residual low column is L_low P_K tau_A. If h=Gamma q0+J n', then

    Gamma(q0+s q_c)+J n
      =Gamma q0+J n+s P_K tau_A-s tau_A
      =h-s tau_A

exactly when J n'=J n+s P_K tau_A, the sign stated in C4. Substitution into the low equation gives

    L_low Gamma q0-l0+s L_low P_K tau_A+L_low Jn
       =L_low Gamma q0-l0+L_low Jn'.

So no high-cokernel coordinate or low image of a kernel vector is dropped. Recovering s from ell_c(h) then enforces the centered row. This is valid at each admitted fixed state and does not assume constant kernel dimension or differentiable projections through a degeneracy. On the old invertible high block P_K=0 it specializes to the familiar core-null translation column.

## 3. Both Laurent means and modulus

Repair007:64–71 retains the exact reconstruction formulas and both A0 and B0. For a unit axial translation Xi_tau=1, so

    f_tau(w)=1/(w Phi'(w)).

The actual chart has nonzero Phi' on its paid annulus, and this Laurent function is real-symmetric. Its real restriction at radius r is the translation normal divided by r sqrt(J_r). The mean of that restriction is the same Laurent constant coefficient on both circles. Consequently A0_tau=B0_tau and Qdot_tau=0.

Subtracting s times this entire function changes the coefficients used to reconstruct the two normal traces, including both means, consistently. Their difference stays fixed; Qdot and the modulus are unchanged. The resulting meridian velocity is Xi-s, with no added Q_j incidence control. This also validates the corrected finite-rank translation used in the fixed-lens countertest: ell_c is bounded on the relevant actual real domain, so the subtraction cannot remove its growing high Laurent component.

## 4. Second moments and an independent check of C7

For a normal graph with speed eta and graph acceleration jhat over a fixed uncentered base,

    V''=integral(jhat+H eta^2)dS,
    M''=integral[y_3 jhat+(nu_3+H y_3)eta^2]dS.

Twice differentiating M=zV gives exactly C6, including the necessary quotient cross term -2(V'/V)z'. On the centered path M_c is identically zero, so C5 is

    integral[x_3 j+(nu_3+H x_3)X^2]dS=0.

These are distinct frame equations; neither needs a fixed-volume assumption.

I independently derived the graph-conversion sign rather than inferring it from C5. For a parametrized surface with vector velocity X nu+V_T and vector acceleration A, reparametrize at first order by -V_T to make it a normal graph. The normal component of its second derivative is

    A.nu - 2 V_T.grad_surface X + II(V_T,V_T),

with II(V,V)=D_V nu.V. For the translated uncentered graph,
V_T=-z'T, A.nu=jhat-z''tau, X=eta-z'tau, and
T.grad tau=II(T,T). Substitution yields exactly

    j=jhat-z''tau+2z'T.grad eta-(z')^2 II(T,T).

The curvature term in C7 is negative with the stated outward-sphere-positive convention. The speed/acceleration is that of a normal graph; it is not the bare normal component of a conformal second derivative.

There is also a useful independent internal consistency check. On the centered base put f=x_3, s=z', tau=nu_3 and T=e3-tau nu. Then

    grad_surface f=T,
    div_surface T=-H tau,
    T.grad_surface tau=II(T,T).

Insert C7 and X=eta-s tau into C5. Its coefficient linear in s is

    2s integral[f T.grad eta-(tau+Hf)eta tau]
       =-2s integral eta=-2s V',

by surface integration by parts. Its quadratic coefficient is

    integral[-f II(T,T)+(tau+Hf)tau^2]=0,

because the integrand equals tau-div_surface(f tau T), and integral tau=0. The remaining identity is

    0=integral[f jhat+(tau+Hf)eta^2]-z''V-2z'V',

which is precisely C6 after the actual translation. Thus C5, C6 and C7 are consistent without an omitted volume or tangential term. This is a verification of the supplied repair, not an additional carrying construction.

## 5. C8 and actual cost scope

At fixed centered spatial coordinate define
T_z F(x)=exp(-iz)F(x+z e3). Its time derivative is
T_z F_dot+z'D(T_z F). Applying this twice gives

    U_ddot=T_z Uhat_ddot+2z'D(T_z Uhat_dot)
                    +z''DU+(z')^2D^2U,

and the stated first derivative. This proves both the factor 2 and the signs in C8. Applying it separately to the entire incident and scattered response retains every first/second center and mixed source term in B002. Normal and area pullbacks remain the actual ones. The formulas concern derivatives obtained on pulled-back fluid domains; they do not justify evaluating a nonzero-parameter field in a moving solid.

The cost assertions in repair007:104–115 have the appropriate finite, old-chart scope. Cauchy–Schwarz gives

    |ell_c(h)| <= V^-1 ||x_3||_(L2(dS)) ||h||_(L2(dS)).

The input analytic norm controls this physical L2 norm through the actual area density. Positive volume, finite area/chart constants and the paid analytic norm of tau_i are supplied by A004's compact early-arc margins. The three first-order displayed estimates then follow directly from the triangle inequality; they are response reconstruction bounds, not inverse estimates.

For second order, C6 includes a bound using the actual norms of f=y_3-z, tau+Hf, jhat, eta and 2|z'| |V'|/V. C7 additionally costs one paid surface derivative of eta and the actual curvature/tangent multipliers. C8 costs the indicated first spatial derivatives on its mixed terms and second spatial derivative on D^2U. On the fixed smaller domains with positive reserve already used in B002, these are finite ordinary derivative/product bounds. No same-width derivative estimate without a reserve is asserted.

These substitutions do not suppress the possible old-arc singularity of parameter/source accelerations at t=0. The old geometry estimate G=Gseed+t W_G and its finite positive-t/integrable geometry costs derive from C105's correctly centered analytic section. They are not inferred from the old erroneous ell. There is still no new uniform source-relative inverse, new residual solve or new step beyond that section.

## 6. Affected scope and the seven boundary claims

The precise historical C109_HFULL002 centered-functional paragraph, lines 131–141, remains byte-identical historical evidence and is explicitly excluded as a carrying center recovery by ERRATA:7. Repair007 supplies the replacement argument for this current object only. Its complete other operator/source formulas remain subject to the hypotheses and read scope recorded in FIRST_REPORT. C109_STATEMENT, C109_PROOF, all old C105 sources and the original packet are unchanged. The repaired formulas do not alter the C109 forward propagation/DtN proof.

I checked the impact against every finite claim in the revised packet:

1. A002/A004 still select the same kind of sufficiently early point on the actual C105 arc. The correct C105 centering was the basis of that state construction; no new S0 certification or range gain occurs.
2. The Laurent annulus proof, true nonconstant phase and ordered reflected operator are unchanged. C4 now supplies consistent center recovery in the admitted complete high kernel/cokernel setting.
3. The fixed-lens countersequence remains an operator-domain test, not a compatible source solution. Its bounded centering uses ell_c. The shrinking-domain schedule stays conditional on actual residual solves.
4. B002/C002's centered second moment was already correct; C5–C8 now reconcile it with the first moment, straight/curved path accelerations and full physical field. The old-arc identity k2=-t K_Q D²d[v,v] stays source-specific, with its original cost limitations.
5. B004's code, inputs and outputs are unchanged. Its finite raw source R calibration and complete endpoint feedback have their prior exact reproduction and archived full-tail provenance. No new inverse computation is implied.
6. B005's controlling corrected numerator, its uncomputed signed full-inverse target, and B006's narrowly failed unsigned majorant are unchanged.
7. C003/C004 and the seed have z=0; their rank criterion, exact quadratic pairings, cancellation and conditional root-specific Puiseux argument are unchanged. This does not imply that derivatives z' or z'' may be deleted: the existing C004 representative transformation and the checked C8 preserve them. Rank one and the signed low-adjoint value remain uncomputed.

No new mathematical execution was necessary. Prior reproduction evidence remains scoped exactly as before: 003 matched bytes; 004 matched expected.output against the actual payload, not the wrapper bytes; pencil matched parsed JSON values despite different bytes. The full C095 numerical solver was not independently rerun in either review. Its archived enclosures and the audited full-tail/source code remain explicit dependencies with the same limitation; byte identity alone is not a new proof of those numerical values.

## Conclusion and owned requests

The lead-authored mathematical repair closes the specific finite center-frame finding for packet002. There is no remaining unsupported center/graph/source implication identified within C1–C8 and the paid old-chart reconstruction bounds. This scoped audit does not assign correctness to packet001, infer acceptance from a prior label, or promote the deliberately open source/core calculations.

Exactly one first open arrow: obtain an actual permitted-real solution and strong cost for the complete nonlinear source/core residuals transverse to the known C105 arc on a protected region beyond OLD SECTION.

All owned requests returned, no child/context was created, and pending=0. No service submission occurred. This addendum and its new binding are additive; the original report, its hash, errors, raw returns and receipt scopes are retained.

