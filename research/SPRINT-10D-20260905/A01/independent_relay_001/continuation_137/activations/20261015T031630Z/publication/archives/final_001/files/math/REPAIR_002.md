# C137 repair 002: explicit normalization of the special spherical reference

Evidence status: REPAIRED AUTHOR CANDIDATE, pending a second actual independent return. Terminal verdict remains CHECKPOINT. RUN_ID=C137_20261015T031630Z; the original clock is unchanged. This report is a mathematical definition repair and a record of the actual rejection, not acceptance of any part of the revised theorem.

## Actual first return and exact scope

The complete results/c137/review_001/ACTUAL_RESPONSE.json and its NATIVE_REQUEST_BINDING.json, NATIVE_RETURN_BINDING.json and FINAL_PACKET_BINDING.json were read. The actual independent native run is 20261015T034829Z_009ff7db7299 and its verdict is **wrong**. This is a mathematical rejection, not the earlier native-memory/search tool rejection. The request binding records exact prompt agreement after Windows newline translation, not exact logical byte identity. The return binding records semantic agreement between the native verification and API response.

The request SHA-256 is 62e75dc7b9b2c903e2d5184e649dd0443156f7bb45649ea896789ba4ccad2537. The native verification SHA-256 is e28db458bef3bdfef530dbe188a779530a6c3fb6c1c14dd38a36acef8ebcf7fe; the API response SHA-256 is f2f316649fb78f84ba9541839905b34ca0594fd43a851b6b4395ff1dafdbe038. The binding confirms the original three packet001 hashes are unchanged. Client launch metadata names gpt-6-astra/ultra; independently exposed backend identity remains UNKNOWN. The review's statement that it identified no other gaps is not acceptance of a subtheorem and is not a premise of packet002.

The coordinator reports the first mature archive was remotely read back at commit fbbb680578eb1a5c8709cd6c412f25a2866b316c. This is an attributed publication fact; the author performed no Git operation or independent remote readback.

## The old false inference and independent countercheck

Packet001 specified D_-^0=B_rho and D_+^0=B_(2rho), then inferred K_0=Delta_S2, K_0|E_0=-2I and P_0(z)=(z+2)^3 in its special-family statement and Lemma 7, equation (7.1c). The operator K_0 had already been defined using the confocal parameters, but this specialization had not fixed those parameters. The implication from these two balls alone to that operator identity is false.

Indeed, for every real scalar A, choose

    c=0, alpha_1=alpha_2=alpha_3=A,
    s_-=rho^2-A, s_+=4rho^2-A.

Then s_-+alpha_i=rho^2>0, s_+>s_-, and the defining ellipsoid denominators are exactly rho^2 and 4rho^2. Hence these parameters describe the very same two balls and obey the original general hypotheses. Yet the defined operator is

    K_A=sum_(i<j)(x_i partial_j-x_j partial_i)^2+A Delta
       =Delta_S2+A Delta.

On the full reference E_0 the established angular/radial spectrum gives l=1 and Delta e=-k^2 e. Thus

    K_A|E_0=(-2-Ak^2)I,
    det(zI-K_A|E_0)=(z+2+Ak^2)^3.

At the explicit allowed value A=k^(-2), K_A|E_0=-3I and the characteristic polynomial is (z+3)^3. For every nonzero e in E_0,

    (K_A+2)^3 e=(-1)^3 e=-e != 0.

This directly falsifies the old characteristic-polynomial identification and its Cayley-Hamilton use before the transverse derivative. The displayed special Q_0=partial_v^6(K_A+2)^3 also fails to match the previously defined Q_0=partial_v^6 P_0(K_A). The defect is mathematical, not typography. No assertion about every possible later derivative of a particular e is needed for this countercheck.

## Exact repaired choice and affected formulas

Packet002 makes the following additional choice explicitly and only for the special spherical calibration:

    c=0, alpha_1=alpha_2=alpha_3=0,
    s_-=rho^2, s_+=4rho^2,
    rho=sqrt(mu)/k, B=B_(rho/4), x0=0, R=4rho.

This fixes the operator as well as the actual balls. The general confocal statement, Lemma 3 and arbitrary-parameter characteristic-polynomial construction retain their original parameters and quantifiers.

The full special E_0 remains exactly the l=1 first radial eigenspace, of complex dimension three; the existing all-degree comparison and fixed gap do not depend on the common-alpha representation. With the new explicit choice the complete special identities are

    K_0=Delta_S2, K_0|E_0=-2I,
    P_0(z)=(z+2)^3, Q_0=partial_v^6(K_0+2)^3,
    gamma=(6)!(-k^2)^3=-720k^6, p(0)=1,
    ell_0(h)=-[partial_v^6(K_0+2)^3 h](0)/(720k^6),
    Psi(z)=-[partial_v^6(K_0+2)^3 Phi_k(.-z)](0)/(720k^6).

Q_0 has order at most 12; Psi and its z-gradient require at most 13 derivatives of the fundamental solution away from its singularity. The special source and threshold constants mean exactly

    delta_geom=min(1/2,dist(0,Gamma_+^0)/2),
    T_test={z:dist(z,Gamma_+^0)<=delta_geom},
    M0=max_T_test |Psi|, M1=max_T_test |grad_z Psi|,
    C_src=C_reg C_tr sqrt(S0)[14M1+26M0+128M0 C_R],
    epsilon_src(F)=C_reg C_tr [||Psi(F.)a_F-Psi||L2(Gamma_+^0)
                              +||Psi||L2(Gamma_+^0)C_R d_A(F)],
    C_hat=max(1,C_src), L_hat=max(1,L_p), C_ext=26+5k^2,
    delta_*=min(delta_geom,1/(256C_ell),1/(2M_ext C_ext),
                 1/(4C_hat M_ext L_hat)),
    t_*=min(rho/4,1/(4L_1),delta_*/(2C_F)).

Here a_F=nu_+^0 dot T_F nu_+^0 is the already defined normal/area factor, distinct from the spectral scaling a(t). Every occurrence uses this one Psi and this one normalized reference. The complete two-term source identity, its bound, the actual original-plane response A_*(F)=M_ext L_p/(1-M_ext C_ext delta), and their products <=1/2 and <=1/4 retain their formulas with these definitions. This report does not identify constants for an unspecified old A with the new normalized kernel maxima.

The domain spectrum, g0>=1/(2rho^2), C_R<=C_ell[1+2rho^2(1+k^2)], trace/geometry constants, and exterior M_ext depend on the same fixed actual domains. Their definitions and estimates are unchanged. M_ext is still the proved-finite fixed full-DtN inverse norm, symbolic and unevaluated. The cutoffs, full weighted min-max bounds, C_F, full actual kernels and nonconfocal geometry likewise retain their existing definitions. The positive range 0<|t|<=t_* uses the now explicitly normalized downstream constants. No numeric threshold or Lean claim is made.

## Edit and preservation boundary

Before changing mutable text, ten complete working artifacts were copied byte-for-byte into snapshots/pre_repair_002/. PRE_REPAIR_BINDING_002.json records their original bytes/SHA-256 and the protected original files. STATEMENT.md, Lemma 7 and the complete embedded statement in PROOF.md, and DEPENDENCIES.md now state the normalization and its constant chain. blueprint.md is only a synchronized working copy. RESULT.md, STATE_DELTA.json, DEPENDENCY_GRAPH.mmd and the correction/run notes record the rejection and pending repair status.

All packet001 and review_001 bytes, the original REVIEW_READY.json, the original freeze/check files, and the four original derivation checkpoints are preserved. CHECKPOINT_004_REFERENCE_FULL_KERNEL.md and pre-repair correction item 5 are historical author derivations: their unqualified special K/P identification is superseded by this repair, not retrospectively accepted. The full spectral comparison itself is retained inside the repaired proof and is pending review with the whole packet. The old notes saying no new actual verdict described the first handoff time; the current record is the bound wrong return.

The complete revised submission is STATEMENT_PACKET_002.md, PROOF_PACKET_002.md and DEPENDENCIES_PACKET_002.md, bound by REVIEW_READY_002.json. The full revised mathematical statement is copied into the proof; ORIGINAL_TASK.md remains the complete original input. PACKET_CHECK_002.json records the source/packet matches, statement embedding, original-input match and preservation check. No immutable original is rewritten to conceal its rejection.

## Execution metadata clarification and remaining scope

3600 seconds is the run's **verification scheduling reserve**. The effective timeout of the installed verification service has not independently been exposed in this workspace and was not changed by the author. In particular the field native_timeout_seconds=3600 in the preserved packet001 REVIEW_READY.json and its old handoff wording must not be read as independent evidence of the service's effective timeout. New metadata uses verification_scheduling_reserve_seconds=3600, installed_service_effective_timeout_seconds=null and an explicit NOT_INDEPENDENTLY_EXPOSED status. Frozen originals remain unchanged.

No new verifier request, model activity, subagent, Horizon, Git, Goal, service, permission, account or timer operation was initiated by the author. The coordinator remains the sole native verification/publication owner, with at most one verification in flight. Packet002 is pending a second actual independently bound return; no part is labelled accepted/correct on the strength of the first return. General N and CB remain OPEN.

The single first open general arrow remains: for an arbitrary original admissible strictly nested pair outside this paid neighborhood, exclude e in the entire Dirichlet shell kernel with S_+partial_nu+e=p throughout D_+. The local revised candidate and its independent evidence gate remain distinct from that unresolved general arrow.
