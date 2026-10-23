# Frozen-output phase calculation — working notes

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No gate is authorized.

The actual complete source field S=W0-U_D*=E_delta Xi_h is smooth in
the paid collar and outgoing outside B0. On the executed straight graph
Y_u=Y0+u f nu0, write omega_u=dS_u/dS0, qtilde_u=q_u composed with Y_u.
The ACTUAL pulled phase density is j_u=Im((S(Y_u)-W0(Y_u)) conjugate(qtilde_u)) omega_u.
This is an algebraic splitting of the actual pair, not a new inner body.

At u=0 let z0=S|Sigma0, q=q0, Lambda=Lambda0, H=div nu0,
q1=-Lambda(q f)-H f q. Then

 j_0=Im(z0 conjugate(q)),
 j_source'(0)=Im(f Lambda(z0) conjugate(q)-z0 conjugate(Lambda(q f))),
 j_oldfield(0)=j_oldfield'(0)=0,
 j_oldfield''(0)/2=-f Im(conjugate(q) Lambda(q f))=:c_f.

The integral of c_f is -k ||F_E0(qf)||_L2^2/(16 pi^2)<0.
The integral of the source-linear first coefficient is
2k Re <F_R0,F_E0(qf)>/(16 pi^2). All full FF4 terms remain.

For r_lambda(q)=i q/(|q|^2+lambda^2), K_u maps a pulled density j to
Obs E_u[r_lambda(q_u) (j/omega_u) composed with Y_u inverse].
At u=0, K'_0 j=Obs E0[(D r_lambda(q)[q1]-H f r_lambda(q))j
                                      -f Lambda(r_lambda(q)j)].
Thus T_a=T_0+a T_1+a^2 T_2+Remainder, where
T_1=K0 j_source'(0)+K'_0 j0 and T_2=K0 c_f.
Exact integral Taylor remainders give a^2 C_source(lambda) e0/2
+a^3 C_oldfield(lambda)/6, using the full finite-source collar bound.
No new delta,n,h selection. Constants are not in the original e_star.

For the actual new wall, m_lambda=Re(z_a conjugate(q_a))/(|q_a|^2+lambda^2),
H_lambda=Obs E_a(q_a m_lambda), and the signed derivative of half the
master-X squared residual under +m_lambda nu_a is -Pi_lambda, with
Pi_lambda=int m_lambda Re(q_a <R_a,Obs P_a,x>_X) dS_a.
Boundary L2 positivity alone does not determine this correlation.

The exact optical functional on outgoing observations is
ell_B(w)=Im F_w(d)-2 k Re <F_B,F_w>_L2/(16 pi^2)
         =Im int trace(w) conjugate(q_B).
For the quadratic coefficient,
ell_B0(T_2)=int |q|^2 c_f/(|q|^2+lambda^2).
Its difference from int c_f is at most
(lambda/2) int |f| |Lambda(q f)|.
For lambda <= k ||F_E0(qf)||^2 / ((16 pi^2) int |f||Lambda(qf)|),
ell_B0(T_2) <= -k ||F_E0(qf)||^2/(32 pi^2).
This lower-bounds this coefficient's norm, never the full signed discrepancy.

Canonical-path necessary price: if the full forward remainder is at most
N_lambda theta^2 on a fixed admissible collar segment, then
||R_next|| >= sqrt(e_a^2-2 theta Pi_lambda+theta^2||H_lambda||^2)
                  -N_lambda theta^2.
A requested factor gamma<1 therefore requires
(1-gamma^2)e_a^2-2theta Pi_lambda
+theta^2(||H_lambda||^2-2gamma e_a N_lambda)-N_lambda^2 theta^4 <=0.
This follows from reverse triangle and is a genuine restricted-path
necessary condition. It is not an exclusion of general controls.
