# Complete second-order reduction at the complex dipole base

This is a scoped auxiliary theorem, not a solution of original single-plane
inverse uniqueness. Fix k=1 and let a,b be the first two positive zeros
of j1, namely the roots isolated in (4.493,4.494) and (7.725,7.726).
Write t=theta_z, s=sqrt(1-t^2), Psi=theta_x+i theta_y,
U0=j1(r)Psi, kappa_R=j1'(R), h_l=j_l+i y_l,
tau_l=h_l(b)/h_l(a), and sigma_l=Im(tau_l).
All outgoing solutions are genuine smooth Helmholtz solutions for r>=a;
no imaginary part of such a solution is presumed outgoing.

The explicitly constructed particular first-order plane direction is

    W_p=exp(iz)+V,
    V=sum X_l h_l(r)/h_l(a)P_l(t)
       +exp(2i phi)sum_{l>=2}Y_l h_l(r)/h_l(a)(1-t^2)P_l''(t),
    K_R(t)=sum_{l>=2}Y_l h_l(R)/h_l(a)P_l''(t),
    f_R=-2 Re(Psi K_R)/kappa_R.

Here X,Y are the unique supergeometrically decreasing m=0/2 solution
given by the complete accompanying first-order construction and its
finite Arb plus infinite-tail certificate. In particular
W_p(R)=-kappa_R Psi f_R on both whole spheres, including the poles.
For the interpolating incident path (1-epsilon)U0+epsilon exp(iz), its
Eulerian first derivative is W_*=W_p-U0 with these same f_R.

The following assertions hold.

1. The annular Dirichlet kernel of Delta+1 on a<r<b has complex dimension
   three and equals span_C{j1(r)theta_x,j1(r)theta_y,j1(r)theta_z}.
   Moreover sigma_0<0, sigma_1=0 and sigma_l>0 for every l>=2.
   The all-degree associated-Legendre identity is

       P_n^3=-(n-1)(n-2)P_n^1
               +4 sum_{1<=j<=n-2, j=n mod 2}(2j+1)P_j^1,

   in the Condon--Shortley convention, for every n>=3.

2. The FULL real phase kernel is one dimensional: if W is outgoing,
   smooth for r>=a, and W(R)=Psi rho_R for real smooth rho_a,rho_b,
   then W=c h1(r)Psi/h1(a) for one real constant c; conversely every
   such c works. This classifies all azimuthal sectors, not merely a
   prescribed finite ansatz. The m=0/2 injectivity used here is discharged
   by the complete first-order infinite proof and certificate supplied
   with this input, not by a prior verifier verdict.

3. For a twice differentiable radial graph/field family

       r_R=R+epsilon f_R+epsilon^2 g_R+o(epsilon^2),
       U_epsilon=U0+epsilon W+epsilon^2 Z+o(epsilon^2),

   with real smooth displacements, Taylor expansion of the full complex
   Dirichlet trace gives

       W_R+kappa_R Psi f_R=0,
       Z_R+Q_R+kappa_R Psi(g_R-f_R^2/R)=0,
       Q_R=f_R partial_r W_R.

   For a linear incident path Z is outgoing. For the particular additive
   W_p above, Q has azimuthal sectors -1,1,3. After allowing arbitrary
   real second displacements in sectors 0,2,-2, all bounded-annulus
   Fredholm conditions reduce to the single real condition

       Im integral bar(Psi)[b^2 kappa_b Q_b-a^2 kappa_a Q_a] dOmega=0.

   It is automatically satisfied by the first-order annular conserved
   current Im(bar(W_p)grad W_p). This is bounded-annulus solvability,
   not an outgoing extension theorem.

4. Define the positive harmonics T_l(t)=s P_l'(t), l>=1, so that
   exp(i phi)T_1=Psi and N_l=4*pi*l*(l+1)/(2*l+1) is the squared
   spherical norm. For arbitrary smooth divisible central data
   Q_R^(1)=Psi F_R(t), F_R in C-infinity([-1,1]), let q_R,l be the
   imaginary coefficient in the basis exp(i phi)T_l. The isolated
   central m=1 second-order phase equation admits an outgoing smooth
   Z^(1) and real smooth axisymmetric second displacements if and only if

       q_b,1=tau_1 q_a,1,
       C_l=[Re(tau_l)q_a,l-q_b,l]/sigma_l,

   is rapidly decreasing for l>=2. Rapid decrease means bounded after
   multiplication by every fixed power of 1+l. The inner-normalized
   outgoing coefficients are exactly c_l=C_l-i q_a,l for l>=2;
   Re c_1 is free and Im c_1=-q_a,1. Sufficiency includes smooth pole
   division. This is a necessary condition for the whole second-order
   problem, and is sufficient only for this isolated central block.

5. For the ACTUAL particular plane direction, put

       A_R=partial_r[exp(irt)+sum X_l h_l(r)/h_l(a)P_l(t)] at r=R,
       L_R=sum Y_l h_l'(R)/h_l(a)P_l''(t).

   Then the central forcing is exactly

       Q_R^(1)=-Psi [K_R A_R+(1-t^2)K_R^# L_R]/kappa_R,

   where K_R^#(t)=overline(K_R(overline(t))) is entire conjugation.
   Its exact coefficients also satisfy

       q_R,l=-Im integral P_l'(t)bar(W_p(R))partial_r W_p(R)dOmega
                       /(kappa_R N_l).

   The weighted annular current identity has bulk term

       integral_{a<r<b} [P_l''(t)/r](e_z-t e_r)
                                  dot Im(bar(W_p)grad W_p) dx.

   It vanishes automatically at l=1, without asserting that the higher
   weighted bulk terms vanish or are nonzero.

   The defect function

       N(t)=sum_{l>=2}n_l P_l'(t),
       n_l=Re(tau_l)q_a,l-q_b,l,

   is entire. If the actual central second-order problem has a smooth
   outgoing solution, finite constants C0,C1 exist such that

       |N(t)|<=C0 exp(C1 sqrt(1+|t|)) for every complex t.

   Every other full first-order solution for the same incident derivative
   differs by the one-real-dimensional kernel in point 2. Such additions
   leave all q_R,l for l>=2 and therefore this N unchanged. Passing from
   the additive to the interpolating incident derivative also leaves
   these imaginary coefficients unchanged.

6. Smooth analytic forcing and all shell compatibilities do not suffice
   for the outgoing phase problem. An exact example is Q_a=0 and

       Q_b=i Psi sum_{l>=2}P_l'(t)/l!.

   Its quotient is entire and it satisfies the resonance compatibility;
   all finite central systems are solvable. But its forced |C_l| is at
   least (l+1)!/[C(a,b)(ab)^l], so there is no smooth outgoing solution
   to the central block. This forcing is NOT claimed to be the actual
   quadratic forcing of the plane direction.

7. The kernel has an exact auxiliary Herglotz realization. With
   C(delta)=(exp(2i delta)-1)/2, the field

       U_delta=[j1(r)+C(delta)h1(r)]Psi
              =exp(i delta)[cos(delta)j1(r)-sin(delta)y1(r)]Psi

   vanishes on two real smooth spherical boundaries near a,b for small
   real delta. For their unchanged incident U0 the scattered field is
   C(delta)h1(r)Psi and is outgoing. The first derivative is i h1 Psi,
   with radial speeds y1(R)/kappa_R. This is an auxiliary Herglotz pair,
   not a pair for the prescribed coefficient-one plane.

8. For the actual infinite first-order coefficients, put xi=a/b,
   beta=b*b/a and A=xi/[2*b*b*(1-xi*xi)]. Then

       Y_l=A*(-i)^l*beta^l/(2*l-3)!!*(1+O(1/l)).

   With C_l(R)=Re[h_l'(R)/h_l(R)] (a DtN eigenvalue, distinct from the
   outgoing range coefficient C_l in point 4), define the real operator

       D_R(P_l'')=2 sum_{0<=j<l, j=l mod 2}
                         (2*j+1)*(C_j(R)-C_l(R))*P_j.

   Set (A_a,z_a)=(A,beta) and (A_b,z_b)=(A*xi,b). For each R=a,b,

       K_R(iT)=-2*A_R*z_R^3*T*exp(z_R*T)*(1+O(1/T)),
       D_R K_R(iT)=-4*A_R*z_R^2/R*exp(z_R*T)*(1+O(1/T)).

   The exact C/J/G decomposition of the actual central load in the
   accompanying product proof holds, including cancellation of its
   symmetric real DtN part. Its remaining real part is exactly

       q_R^C=-(K_R D_R K_R^#-K_R^# D_R K_R)/(2*i*kappa_R).

   The independent all-index summation supplement supplies the full
   uniform tail proof and corrects the abbreviated source ratio: relative
   to full P_l''(iT), the highest j=l-2 term's exact ratio includes
   E_(l-2)^0(T)/E_l^2(T). No estimate for the reflected factors or full
   bracket, nor a two-radius noncancellation claim, follows from these
   individual forward-carrier asymptotics.

Rotation and scaling give the same implications at any fixed k>0,d in S2,
with radii and speeds divided by k. No assertion that the ACTUAL sequence
C_l fails rapid decrease is made. No positive growth lower bound for the
ACTUAL N, full nonlinear family, continuation to the pure-plane endpoint,
or original inverse-uniqueness conclusion is asserted. Finite large
coefficients and finite complex-direction probes are not proof premises.
