# Actual error and correction to CENTER_ACCELERATION_SCOPE_002

AUTHOR_RESEARCH correction, diagnosed by author B in CENTER_SIGN_CHECK.md and
independently checked here from the complete field. The original 002 file is
preserved literally and MUST NOT be cited as correct as written.

With the definitions actually used in ACTUAL_SECOND_VARIATION_001.md,

 L(hA,hB)=-E(a hA)+b hB, q_z=e^(-iz)q0(y+ze3), D=partial_3-i,
 tau_i=nu_i.e3,

the correct identity is

                    L tau=+epsilon M R_z.                    (C1)

Proof: Dg=epsilon R_z, Dw is outgoing, and DU has inner trace a tau_A.
Hence DU=epsilon(R_z-P_A[R_z|A])+P_A[a tau_A]. On B its trace is b tau_B.
Subtract E(a tau_A) to obtain (C1). Independently, translating both materials
by +s e3 preserves the complete zero pair when its source coordinate changes
to z-s, so its differentiated zero equation is L tau-epsilon MR_z=0.

The minus sign in the positive-inner scalar projected operator is a DIFFERENT
convention. Transferring it to L=-E+b caused the error in 002.

The second normal-wall equation (V1), source Hessian (V3), and barycenter
constraint (V4) in 001 are unchanged. Write ell(k_A)=-B_h and
k=k0-B_h tau. Then their combined acceleration terms are

 Lk+epsilon MR_z z_ss=Lk0+epsilon MR_z(z_ss-B_h).                (C2)

If y solves the uncentered acceleration equation with z_ss omitted, recover

              k=y-tau z_ss,  z_ss=ell(y_A)+B_h.                (C3)

Equations (C1) and (C2) replace equations (1),(2) of 002, respectively. Its
phrase 'z_ss+B_h' must read 'z_ss-B_h' for the combined coefficient. The core
cancellation and geometry-versus-coordinate scope survive: the true quotient
annihilates the source-center column after the complete high solve, while the
actual source-coordinate cost still needs (C3). At epsilon=0 do not divide.

This is an actual author-side mathematical sign error, not a tool error,
reviewer verdict, service rejection, or correction to frozen historical files.
No service submission or independent acceptance had occurred for 002.
