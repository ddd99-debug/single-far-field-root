# Complete REAL including-c response on the old actual chart

Author reconstruction. No new inverse is claimed. All notation below is uncentered, k=1, d=e3; original coordinates are x=Oy/k with Oe3=d_original. Restore speeds by O/k and retain every outgoing/far-field degree. The actual A,B are the unchanged whole, strictly nested, ball-like materials of the shared old section. Each has connected material, boundary and exterior. The whole B lies in A-fluid.

## 1. Actual field and two real slots

Put v=1/10, zeta=u+iv, epsilon=1-t, I=epsilon exp(i chi)(m+zeta h)+tp+exp(i chi)zeta sum c_j r_j. All c_j,u,chi are real. Set U=I+P_A[-I|A], E=Tr_B P_A, M f=f|B-E(f|A). At an exact state U|A=U|B=0. Define phase-normalized normals a=exp(-i chi)partial_nuA U and b=exp(-i chi)partial_nuB U, both material-outward.

Their full dependence is retained, for example

    a=exp(-i chi)[epsilon partial_nuA W[q0]+t partial_nuA W[p]
                                +sum c_j partial_nuA W[Q_j]],
    b=exp(-i chi)[epsilon partial_nuB W[q0]+t partial_nuB W[p]
                                +sum c_j partial_nuB W[Q_j]],
    W[f]=f+P_A[-f|A].

For a complex real-slice trace F, define R F=Re F-(u/v)Im F, S F=Im F/v, so F=R F+zeta S F with R F,S F real. Let b_R=R b, b_I=S b, J F=S F-(b_I/b_R)R F and c0=v alpha/gamma. Thus J(b h_B)=0 for REAL h_B. These operations are real-linear, not complex-linear.

Only on the OLD proved neighborhood, b_R has a bounded reciprocal on the entire declared complex ellipse. No division by a or b is used. If b has a real zero, this particular b_R chart is unavailable; nonzero b alone would not prove b_R invertible. Analytic zeros of a or b away from the real wall are not silently excluded. The old b_R margin excludes b=0 on this chart; outside it we claim no inverse or recovery.

For complexified estimates the minus slot is coefficient reflection of the plus slot on the real slice; its solver is incoming. Continue the SAME real geometry, controls and parameters holomorphically in both slots. Do not create two independent physical fields or free complex controls. C105 III.1--4 supplies the full paired construction.

## 2. Full source columns and unique augmented solve

Set A_S h=c0 J E(a h), e_S(f)=c0 J M(exp(-i chi)f). Define the complete normalized high map H=N_Q P_ge3 A_S. Its precise OLD domain is the real analytic Hilbert space with unnormalized Legendre norm squared sum exp(2 sigma n)(n+1)^(-1/2)|h_n|^2, sigma=Hwidth-log(1/Q)>sigma_min>0. The corresponding outer width is Hwidth. Row n+3 is divided by D_n(Q,u)=(Q/qbar)^(n+1)D_n(u); rows 1,2 are retained. Both modulus and positive widths remain within the actual old compact domain. There is no finite truncation and no new-domain inverse.

For a genuine entire source f,

    h(f)=H^-1 N_Q P_ge3 e_S(f),
    C_S(f)=(A_S h(f)-e_S(f))_(1,2),
    K_Q=[C_S(Q_1),C_S(Q_2)],
    Pi_S(f)=K_Q^-1 C_S(f).                              (R1)

The full old estimate proves H and K_Q invertible; at the seed K_Q=-Id. The C105 deformed estimate controls ALL off-diagonal contributions. In particular neither e_S(Q_j) nor its high response is reset to P_j away from the seed.

For the tangent with source f0+sum dot c_j Q_j, every high and low equation gives exactly

    dot c=-Pi_S(f0),
    h_A=h(f0)-sum Pi_S(f0)_j h(Q_j),
    h_B=-R[M(exp(-i chi)(f0+sum dot c_j Q_j))-E(a h_A)]/b_R. (R2)

This displays both high-to-low and low-to-high return. Equivalently, for an augmented matrix [H B_H; L B_L], its finite Schur block is B_L-L H^-1 B_H; the term L H^-1 B_H is never dropped. All H^-1 operations are infinite and use the actual current source/normals/domain. Pi_S(Q_j)=e_j in the original control order. It is not a complex-linear extractor.

The actual explicit source before control rates is

    f0=dot t(p-q0)+[epsilon exp(i chi)h+exp(i chi)sum c_j r_j]dot u
          +i[epsilon q0+sum c_j Q_j]dot chi.              (R3)

This contains every c-dependent column. At a full zero, derivatives of the current output projection/row normalization multiply the ZERO residual. That fact does not remove derivatives of Q_j or the including-c normals, and it does not apply unchanged off zero.

## 3. Weighted constant and physical field

Write exp(-i chi)U=U_R+zeta U_I in the actual shell, with real U_R,U_I. Both vanish on both walls. For W_f=exp(-i chi)W[f], Green's identity with U_R and U_I implies the appropriate complete boundary pairings. For E(a h), its inner trace is a h; the inner determinant (a_R a_I-a_I a_R)h vanishes. Therefore

    integral_B b_R e_S(f)dS=0,
    integral_B b_R A_S h dS=0.                           (R4)

Here dS is ACTUAL area. If high rows alone have been solved, their real residual has the form C0+C1 P1+C2 P2 in the same transported meridian coordinates. Put omega_j=integral_B b_R Pj dS / integral_B b_R dS. The nonzero old flux margin gives C0=-omega_1 C1-omega_2 C2. With h_B from R2 the entire physical residual is

    M f+L(h_A,h_B)
        =-exp(i chi)zeta/c0 sum C_j(Pj-omega_j),
    L(h_A,h_B)=-E(partial_nuA U h_A)+partial_nuB U h_B.    (R5)

Thus once the two ACTUAL low rows vanish, the weighted constant vanishes too. This is not deletion of the constant coefficient. Formula R4 uses genuine source variations; no claim of arbitrary-complex-trace surjectivity is made.

The outgoing Eulerian correction is P_A[-f|A-partial_nuA U h_A]; total correction is this plus f. On an enclosing sphere it satisfies the complete inhomogeneous incident DtN relation. Every evaluation remains in A-fluid. Off-zero Newton solves require actual transported trace, normal/area changes and nonlinear residual terms; no off-zero recovery is asserted here.

## 4. Meridian, both means and actual center

Use the shared M_r,J_r,X_r with partial_log(r)X_r=r sqrt(J_r)nu_r and dS_r=r^2 M_r sqrt(J_r)dOmega. The inner and outer normal profiles give g_a=h_A/(Q sqrt(J_Q)), g_b=h_B/sqrt(J_1). If their even real Fourier coefficients are A_n,B_n, then

    dot Q=Q(A_0-B_0), f_0=B_0,
    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)), n>=1,
    Xi(w)=w Phi'(w)sum_(n in Z) f_n w^n.                (R6)

Both Laurent means and the modulus are recovered. Pole singularities are removable using the old real-symmetric charts. The old proof pays the positive-width loss ||Xi||_(12,Hwidth-3delta)<=C delta^-15 e. This is a local correction estimate; repeatedly assigning fresh width is not permitted.

Let z be the true uncentered inner volume barycenter and s_c=Vol(A)^-1 integral_Awall (y3-z)h_A dS. After translating BOTH walls by -z e3 and multiplying the entire field/source by exp(-iz), the centered source is I_z=epsilon q_z+tp+sum c_j Q_j,z. Its extra source derivative is

    s_c (partial3-i)I_z
      =s_c[epsilon (partial3-i)q_z+sum c_j(partial3-i)Q_j,z]. (R7)

At a centered wall ell(h_A)=Vol(A)^-1 integral_Awall x3 h_A dS, and ell(e3.nu_A)=1. Subtract s_c e3.nu from BOTH wall speeds. The exact translation identity L(tau_A,tau_B)=M[(partial3-i)I_z] makes this centered formulation agree with R2. The source center is recovered once; no independent source control or second source-center term appears.

For a later derivative, actual variation of a has the term exp(-i chi)partial_nu W[f]-i dot chi a, and the material terms H_A partial_nunu U+V_T dot grad_surface(partial_nu U), with corresponding geometry pullback. For the outer normal, the Eulerian field includes -P_A[partial_nuA U h_A] as well. Surface-density differentiation is div_surface V times the actual density. None can be frozen when attempting to estimate D Pi_S. This document only takes the first tangent at a full zero; it supplies no unproved second-derivative estimate.

## 5. Source-specific drift and first missing estimate

At a complete zero, C_S(I)=0. Thus with fixed lambda and t_s=epsilon, R1--R3 imply

    c_s=-c-Pi_S(p).                                    (R8)

In the lead's trace-extractor notation this is K_S Mp=Pi_S(p). Its true radial contribution, not only its norm, is the next object to test. For lambda variation add -Pi_S(I_u)u_s-Pi_S(I_chi)chi_s, applying the complex scalar INSIDE each Pi_S. The full zero identities in draft001 are exact simplifications of these physical source columns.

First unproved arrow beyond this reconstruction: a paid signed/relative bound on Pi_S(p), or a real feedback compensation with paid geometry/source costs, on an actual region beyond the WHOLE old sufficient coverage. R8 alone supplies none. The old complete inverse is used only where its proof applies.

## Dependencies / reproducibility

Full used originals: C095 infinite_inverse (seed, all-degree tail, complete inverse, Hilbert completion and exact controls); C095 analytic_foundations normal-bounds through conformal-correction; C105 PROOF III.1--4, III.6--7, IV.1--2 and VII; C111 proof5. Compare signs directly in C105 C1--C7. Substitute R2 in the full physical tangent; apply J to verify every high/low row, then R4 to verify the weighted constant, then R6 to verify both wall speeds. No computation/service/independent review occurred. Subsequent source hashes and exact read scopes are recorded separately.
