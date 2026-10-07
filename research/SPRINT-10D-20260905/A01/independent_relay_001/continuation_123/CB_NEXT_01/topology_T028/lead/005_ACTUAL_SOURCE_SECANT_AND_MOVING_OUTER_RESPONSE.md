# M005: exact source secant test and moving-B correction
AUTHOR_RESEARCH / OLD optical-curvature mechanism applied to the present object. No new theorem or state is claimed. Far-field convention here is s=e^(ikr)f/r+O(r^-2), with Phi=e^(ikr)/(4pi r).

Suppose the actual B response V_B has a paid single-valued homogeneous continuation throughout G_A (as for the enclosing-origin sphere calibration). Let W=V_B-U_A, which is outgoing on G_A, and R=f_B-f_A. On A, W=V_B, U_A=0, a=partial_nuA U_A. Define Wronskian W_S(v,h)=int_S(v partial_r h-h partial_r v). Green's identity with actual fluid normal -nu_A gives
int_A conjugate(a)V_B = W_S(W,conjugate(U_A))
 =4pi R(d)-2ik int_S2 R conjugate(f_A).
The first equality uses the COMPLETE exterior, not an artificial free source. The plane term is the exact full far-field representation; the scattered term follows from the two outgoing asymptotics.

For each physical field, applying the same identity to U and conjugate(U) gives
8pi i Im f(d)-2ik ||f||^2=0,
hence Im f(d)=k||f||^2/(4pi).
Subtracting the two physical identities therefore yields the exact actual-source relation
Im int_A conjugate(a)V_B = k ||f_B-f_A||^2.             (M5.1)

Consequently, if the full complex preimage -V_B|A is to be realized as an EXACT A-only real linear correction toward the other physical field, one needs V_B=-a h with real h; (M5.1) then forces R=0. This rejects exact physical secant cancellation by one real tangent at a nonmatch. It is NOT a nonlinear impossibility and does not exclude approximate or quadratic-error correction. The exact predecessor inputs/c099/continuation_089/root_checks/USER_ATTACHMENT.md AppendixA3 already states this chord obstruction (and credits C064). Current reading covers AppendixA2-A5; no novelty claim. Its project far-field convention must be rescaled rather than silently copied.

A separate off-zero issue matters when BOTH walls move. Set F=U_A|B, a=nu_A U_A, b=nu_B U_B, tilde_b=nu_B U_A, E=Tr_B P_A, and G_B the outgoing B-Dirichlet-to-far-field map. Then f_A-f_B=G_B F and tilde_b-b=Lambda_B^out F. For real normal speeds,
dot F=-E(a h_A)+tilde_b h_B,
but the actual full far-field derivative is
dot(f_A-f_B)=G_B[-E(a h_A)+b h_B]
             =G_B[dot F-h_B Lambda_B^out F].           (M5.2)
To derive it, differentiate the complete outgoing difference on the moving B: its new boundary derivative is dot F-h_B partial_nuB(U_A-U_B). This is the actual moving trace term. Both physical responses and all modes remain.

Thus even dot F=-F produces
dot(f_A-f_B)=-(f_A-f_B)-G_B[h_B Lambda_B^out F],
not a certified full far-field contraction unless this ACTUAL mixed term is paid. If h_B and F are controlled in strong compatible norms, the product can be second-order; neither such a bound nor a non-diagonal small residual is present here. No change from a trace norm to far-field norm is assumed uniformly invertible.

This identifies a real joint follow-through rather than importing a generic inverse. The unresolved quantity is the source-coherent achievable pair (h_A,h_B) together with the full mixed correction and geometric/analytic margins. A scalar optical identity, a complex preimage or generic smoothing does not provide it. One bounded attempt may test it; if only the same unestimated full operator remains, stop this mechanism accurately.
