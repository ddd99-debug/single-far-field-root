# S2/001 — transverse disk: exact full kernel before an inverse

AUTHOR S2, not reviewer. Same T033 / CB-7H-01. Written only in the assigned S2 directory. No current Q report read, no descendant, search, memory, verifier, numerical scattering, Git, Goal or account action. Requested role settings in the existing spawn receipt are gpt-6-astra / ultra, fork_context=false; backend identity is UNKNOWN. This is a first calculation, not an accepted theorem or a CB result.

## 1. Fixed physical objects and conventions

Fix the two actual smooth bounded sound-soft backgrounds D_j, their connected own exteriors, k>0, d in S^2 and p(x)=exp(ik d.x), with coefficient one. Write U_j=p+s_j, with s_j=exp(ikr)F_j/(4 pi r)+O(r^-2). Let F(theta)=F_1(theta;d)-F_2(theta;d); F need not vanish. Constants below belong to these fixed actual problems, not to ||F|| alone.

Let Phi(x)=exp(ik|x|)/(4 pi |x|), and let G_j(y,z)=Phi(y-z)+R_j(y,z) be the complete outgoing Dirichlet Green kernel of D_j. All added objects lie in genuine common remote fluid. Every old wall is included in R_j. The auxiliary response family U_j(.;-theta) occurs only in a reciprocity representation; it is not an extra physical incident control.

Take centers x_i=-R d+z_i, z_i perpendicular d. Positive radii b_i are smaller than a quarter of the center separation. Use y_i(xi)=x_i+b_i xi (PLUS parametrization here). On the whole sphere use X=H^(-1/2), Y=H^(1/2), with squared harmonic weights (2l+1)^(-1), (2l+1). The Laplace sphere layer S_0 is an isometry X->Y. Pair [f,v]=integral f conjugate(v), linear in f.

## 2. Exact finite physical system: no assumed inverse

The full representation and its boundary equations are

    U_j,new(y)=U_j(y)-sum_i b_i integral G_j(y,y_i(eta)) tau_j,i(eta) dS_eta,
    K_j tau_j=f_j,   f_j,i(xi)=U_j(y_i(xi)),
    (K_j)_ii=S_(k b_i)+b_i R_j(y_i(.),y_i(.)),
    (K_j)_il=b_l G_j(y_i(.),y_l(.)), i != l.

The surface Jacobian is b_i^2 and the physical layer density is tau_j,i/b_i. Set v_i=sqrt(b_i) tau_i, g_j,i=sqrt(b_i)f_j,i and A_j=diag(sqrt(b_i))K_j diag(1/sqrt(b_i)). The free cross kernel is sqrt(b_i b_l) Phi(y_i-y_l), without any axial sign cancellation. All density harmonics remain.

Mixed reciprocity in this normalization gives

    (Q_j v)(theta)=sum_i sqrt(b_i) integral U_j(y_i(eta);-theta) v_i(eta) dS_eta,
    F_new=F-Q_1(v_1-v_2)-(Q_1-Q_2)v_2,
    A_1(v_1-v_2)=g_1-g_2-(A_1-A_2)v_2.                 (2.1)

The complete free blocks cancel in A_1-A_2, but the two reflected kernels do not. The identities require solved densities; neither an assigned monopole charge nor an isolated-ball density is substituted.

## 3. Off-axis source and angular-family cost

Put r_i=|x_i|, omega_i=x_i/r_i. At a remote center,

    U_1(x_i;-theta)-U_2(x_i;-theta)
       =exp(ikr_i)/(4 pi r_i) [F_1(omega_i;-theta)-F_2(omega_i;-theta)]
         +O_(L2_theta)(r_i^-2).                         (3.1)

Reciprocity identifies the square bracket with F(theta) only at omega_i=-d. If |z_i|<=L, its replacement error is bounded by

    C_ang |z_i|/R,
    C_ang = a fixed L2_theta norm bound on observation-direction derivatives
            of the ACTUAL two auxiliary far-field families near omega=-d.

This constant is not declared proportional to ||F||. The source/radiation phase for a density following the original plane is EXACTLY

    exp(ik(r_i+d.x_i))=exp(ik(sqrt(R^2+|z_i|^2)-R)).   (3.2)

For z=sqrt(R) zeta and |zeta|<=A it converges uniformly to exp(ik|zeta|^2/2), with phase error O_(k,A)(R^-1). Thus |z|/R->0 does not remove this phase.

## 4. Actual leading sheet equation, with the area factor

Use a square cell spacing h, common sphere radius b=sigma h^2 with a fixed REAL sigma>0, and retain cells contained in the disk |z|<L=A sqrt(R). Then sum_i b_i/R tends to sigma pi A^2 as h->0. The Laplace self-layer has S_0 1=1 and integral 1 dS=4 pi. Accordingly the scalar continuum diagnostic is

    a_j(z)+4 pi sigma integral_(|z'|<L) G_j(-Rd+z,-Rd+z') a_j(z') dz'
         =U_j(-Rd+z),                                  (4.1)

not an equation with freely chosen charges. Its free kernel is exactly

    sigma exp(ik|z-z'|)/|z-z'|,

and its leading source is the constant exp(-ikR). The full old reflected operator and the actual old scattered source remain in (4.1). The sheet is a diagnostic mathematical source, not a sound-soft zero-thickness CB material.

For comparison only, the outgoing whole-plane constant response would have

    gamma=2 pi sigma/k,   c=i gamma,   T=1/(1+c),

since the Abel integral of exp(ik|z|)/|z| over R^2 is 2 pi i/k. If the finite-disk solved source approaches exp(-ikR)T in area-normalized L2, then the leading return is

    t_infty=sigma T integral_(|zeta|<A) exp(ik|zeta|^2/2) dzeta
            = c/(1+c) [1-exp(ik A^2/2)],
    1-t_infty=[1+c exp(ik A^2/2)]/(1+c).                (4.2)

The integral uses 2 pi r dr and is evaluated exactly, not by a phase-one substitution. For sigma=k/(2 pi) and A^2=pi/k, the expression on the right for 1-t_infty is zero. THIS IS NOT YET A PHYSICAL ROOT: it is a conditional calculation requiring the actual solved source, all-angle error, and positive-radius realization.

## 5. First unpaid arrow at this saved calculation

Prove that the complete original-plane solved disk response, including the old return, has the stated area-normalized source limit and is realized by finite positive-radius spheres with full density/output error control. A bounded follow-through will test this one arrow. No radius/layout proliferation is proposed.

Even if this arrow closes, L=A sqrt(R) and the distance R grow. A finite controlled gain on disconnected additions would still need a separate connected-material/new-wall realization with bounded cumulative support and reach. This file does not supply it.

## 6. Read and dependency scope

Read TASK.md, ROOT_NEW_INPUT_STEER_002.md, ROOT_EARLY_REVIEW_CORRECTION_001.md, NEW_INPUT_COMPARISON_001.md, and the existing S2 spawn args/receipt. The comparison file contains no explicit D2 pathname list; the actual route_D/second_author paths were located locally. D2_001 through D2_004 were read as mathematical source for the full Green representation, trace spaces, fixed-background bounds, reciprocity and flux identity. D2_002 was reread separately after aggregate output truncation. D2_005–007 were additionally requested during source navigation; their combined output was truncated, so no full-read claim or dependency on those three is made. Their axial radius-mode argument is not reproved or imported. No frozen candidate or current Q verdict is used.

Reproducibility: start from (2.1), use the full free kernel, replace each cell capacity b by sigma h^2, and compute (3.2) and the polar integral in (4.2). The derivation is analytic; no numerical certificate is asserted.
