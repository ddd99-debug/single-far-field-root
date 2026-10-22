# Exact moving-state obstruction at critical analytic propagation width

This is a scoped theorem, not the original terminal uniqueness or counterexample statement. Every scalar input gauge below is a continuous real-linear functional ell on the real input Hilbert space, imposed by ell(h)=0. No assertion is made for arbitrary nonlinear scalar constraints.

At wavenumber one use the outgoing spherical Hankel functions

    h_l(r)=(-i)^(l+1) exp(ir)/r sum_(m=0)^l [(l+m)!/(m!(l-m)!)] [i/(2r)]^m,

with j_l=Re h_l and y_l=Im h_l on positive real radii. Let psi_l=sqrt(2l+1)P_l(mu), orthonormal for normalized spherical area with mu=hat x dot d, and Y=P_3. For real s,sigma define the real or complex sequence space H^s_sigma by squared norm sum_l (1+l)^(2s)exp(2sigma l)|f_l|^2. Let

    P=(-15+sqrt(160pi^2-375))/4,
    a=-pi+sqrt(pi^2+P), b=a+2pi,
    f_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
    U_0=f_0+i v f_3Y,             v in R, v!=0,
    q_0=-i h_0(a)j_0+v h_3(a)j_3Y.

Then 0<a<1, b>6, f_0 and f_3 vanish on both spheres. The incident part of U_0 is the regular field q_0 and its remainder is outgoing. There is epsilon>0 such that for |delta|<epsilon, setting

    A_delta=a+delta, B_delta=b+delta,
    e_delta=[cos a-sin a cot(a+delta)]/a,
    U_delta=U_0+e_delta h_0,
    C_delta=sin a/[a sin(a+delta)],
    c_(a,delta)=-C_delta/A_delta, c_(b,delta)=-C_delta/B_delta,
    r_a=A_delta, r_b=B_delta,
    Q_(j,delta)=u_(j,delta)+w_(j,delta)Y,
    u_(j,delta)=e_delta y_0'(r_j)/c_(j,delta),
    w_(j,delta)=v f_3'(r_j)/c_(j,delta),
    g_(j,delta)=c_(j,delta)(1+iQ_(j,delta)),
    rho_delta=A_delta/B_delta, eta_delta=log(B_delta/A_delta),
    p_(l,delta)=h_l(B_delta)/h_l(A_delta),

has the following properties.

1. U_delta is an actual Helmholtz field on r>0 with exactly unchanged auxiliary regular incidence q_0 and an outgoing remainder. Its two real-root spheres near a,b are exactly r=A_delta,B_delta. They are positive, strictly nested and bound admissible analytic balls. The imaginary residuals on them need not vanish. The moving width eta_delta is strictly decreasing. Every outgoing transfer P_delta=diag(p_(l,delta)) is an isomorphism H^s_sigma -> H^s_(sigma+eta_delta) on complex sequences, with upper and lower bounds by positive constant multiples of rho_delta.

2. Locate the two real roots of a nearby field on fixed finite complex radial and angular neighborhoods and evaluate its imaginary component there. These roots exist as actual analytic field maps. On real polynomial inputs h, take the actual outgoing variation with trace -g_(a,delta)h on r=A_delta and zero incident derivative. Its inner phase derivative vanishes and its outer phase derivative is

    L_delta h=-Im P_delta(g_(a,delta)h)
                         +Q_(b,delta) Re P_delta(g_(a,delta)h).

Its matrix has bandwidth at most six, entries bounded by a constant times rho_delta^n in column n, and

    (L_delta)_(n+3,n)/rho_delta^(n+1)
       -> K_delta=(5/16)c_(a,delta)[w_(b,delta)-w_(a,delta)rho_delta^3]!=0.

The bounds and nonzero limiting coefficient can be made uniform on a smaller compact delta interval.

3. For any real s,t,sigma,tau and lambda=tau-sigma, L_delta:H^s_sigma -> H^t_tau is compact if lambda<eta_delta, has no bounded extension from its polynomial restriction if lambda>eta_delta, and is bounded if lambda=eta_delta and s=t. In the compact case there is no bounded left inverse even after imposing any fixed finite number of continuous real-linear scalar input gauges; adjoining finite target-space control columns cannot give a bounded right inverse onto the infinite-dimensional target. In the unbounded case the restriction to the common kernel of any fixed finite number of continuous real-linear scalar gauges is still unbounded. These strict-inequality conclusions survive fixed finite Sobolev losses and bounded invertible linear coordinate changes of the specified norms. No inverse at the moving critical threshold is asserted.

4. At the frozen seed gain eta_0, delta>0 gives unboundedness and delta<0 gives compactness. No fixed gain lambda supplies both boundedness and a bounded left-inverse estimate with fixed finite gauges at every state of a two-sided interval about zero. For Pi_N the projection to degrees 0,...,N, the frozen diagonal corrector R_N=P_0^(-1)Pi_N has relative defect exactly |1-p_(N,delta)/p_(N,0)| on a normalized degree-N output vector. At fixed delta>0 it tends to infinity with N, and at fixed delta<0 it tends to one. A constant C on a fixed small delta interval satisfies

    sup_(0<=l<=N)|p_(l,delta)/p_(l,0)-1|
          <=C|delta|(N+1) exp[C|delta|(N+1)].

These defect statements are about actual outgoing trace transfer on polynomial data, not a claim that those data are the actual nonlinear residual of a proposed iteration.

5. Pullback by y=kx gives the identical conclusions at the originally fixed k>0,d, with candidate radii A_delta/k,B_delta/k, unchanged logarithmic widths, incidence q_0(kx), and the outgoing Sommerfeld condition at k. These candidate balls have smooth boundaries and connected exteriors. The theorem tests a fixed critical-width continuation implementation. It does not assert that U_delta satisfies both sound-soft boundary conditions, exclude geometry-dependent nonlinear inversion, or establish either original pure-plane alternative A or B.
