# Explicit controller amendment: actual derivative versus shifted field

Status: preflight correction to the exact M79 statement, before its first
fresh submission. This is not a verifier finding, a silent repair of frozen
author text, or acceptance of the other assertions. The verifier must check
the complete normalized statement, the complete unchanged original proof,
and this explicit amendment together, including whether the original
derivation actually supports the corrected interpretation.

The unchanged original statement has SHA256
`d9c9c77fd751681b104efd222153c696dbc3db00757e20b4a697d5f275df9a95`.
The unchanged complete author proof has SHA256
`0b8d9ab0d12713a46851c03c15f761c480cc333b82074449e88a69ac403b274d`.
Its Objects section correctly defines the actual first total derivative W
to have incident part p-U0, and writes W=Wp-U0. Conclusion 1 nevertheless
calls the shifted field Wp_beta a first tangent. CORE sections 1 and 4 use
the same shorthand. Taken literally with the Objects definition, those
phrases conflict. The separate NORMALIZED_STATEMENT replaces precisely the
Conclusion 1 paragraph; its diff and raw-source binding are preserved.

Throughout the affine classification the consistent definitions are

    v_epsilon=(1-epsilon)U0+epsilon p,
    W_beta=(Wp-U0)+i beta h1 Psi,
    Wp_beta:=W_beta+U0=Wp+i beta h1 Psi,
    f_beta,R=f_R+beta y1(R)/kappa_R.

Here W_beta is the actual total first derivative, with incident derivative
p-U0, whereas Wp_beta has the incident-plus-outgoing form p+outgoing. The
whole prescribed linear incident path is fixed, so v''=0. Specifying only
v' while allowing other second incident derivatives would be a different
problem and is not covered by the normalized theorem.

The affine consequence of the homogeneous classification is elementary
and is supplied explicitly. If W and Wp-U0 are two admissible actual first
derivatives, their difference H is outgoing, and on each radius it equals
-kappa_R Psi times the real difference of their boundary speeds. If the
complete homogeneous theorem in the author proof holds, H=i beta h1 Psi
for one real beta. Since j1(R)=0, i beta h1(R)=-beta y1(R), giving the stated
speed difference. Conversely addition of any such H preserves the incident
derivative, Helmholtz equation, radiation condition and both real-speed
boundary identities. This explanation invokes the full homogeneous
classification as a claim to be checked, not as an unverified premise to
be accepted without reading its complete all-azimuth proof.

The distinction matters in the exterior and in the radial derivative:
U0(R)=0 but partial_r U0(R)=kappa_R Psi. The second expansion must be

    U_epsilon=U0+epsilon (Wp_beta-U0)+epsilon^2 Z_beta/2,
    r_R=R+epsilon f_beta,R+epsilon^2 g_beta,R/2.

Because v''=0, Z_beta is outgoing. Twice differentiating the zero trace gives

    Z_beta(R)+2 f_beta,R partial_r(Wp_beta-U0)(R)
      +g_beta,R kappa_R Psi+f_beta,R^2 j1''(R)Psi=0.

The radial ODE at j1(R)=0 gives j1''(R)=-2 kappa_R/R. Consequently, with

    F_beta=-2 f_beta,R partial_r Wp_beta(R),
    gamma_beta,R=g_beta,R-2 f_beta,R-2 f_beta,R^2/R,

the equation is exactly Z_beta(R)=F_beta-kappa_R Psi gamma_beta,R. These are
the interpolation adjustments retained in CORE section 6 and the complete
M78 proof. No claim based on replacing the actual derivative by Wp_beta
without the -U0 term is submitted for acceptance. The fresh verifier must
check every subsequent F, gamma, side-sector and projected lower-bound
identity under these definitions; this amendment does not assume their
correctness.

All other quantifiers and mathematical claims in the source statement are
preserved. In particular the result is at the specified two-sphere auxiliary
base with its specified linear incident interpolation. The global eta
family uses fixed auxiliary U0; the two balls have matching data at each eta,
but their common coefficient may vary with eta. No original fixed-plane
counterexample, unrestricted uniqueness theorem, actual normalized-residual
asymptotic, nonlinear continuation, or epsilon=1 endpoint is asserted.

The original statement's paragraph about the M78 request being pending is
historical author-input context; the controller has separately completed
M78 verification. Its status does not replace checking the complete M78
argument reproduced inside this new complete proof.
