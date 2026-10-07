# Local exclusion with finite-harmonic inner geometry and an unrestricted outer wall

Fix k>0 and d in S2, and fix O in SO(3) with Oe3=d. Write y=k O^T x. All radii, source-center coordinates and formulas below are in y coordinates; the original physical incident plane is p_d(x)=exp(ik d.dot(x)), with fixed k,d. Its normalized version is p(y)=exp(iy3).

Let j_l,y_l be the spherical Bessel functions normalized by j_0(r)=sin(r)/r and y_0(r)=-cos(r)/r, and put H_l=j_l+i y_l. Let P_l be the Legendre polynomial with P_l(1)=1. Set

    T=(-15+sqrt(160*pi^2-375))/4,
    a=-pi+sqrt(pi^2+T), b=a+2*pi,
    E_l=H_l(b)/H_l(a), gamma=-a^(-2), alpha0=-(ab)^(-1),
    v=1/10, zeta=u+iv,
    lambda=(u,chi) in [2/25,9/100] x (R/2*pi Z).

For r=|y| and mu=y3/r define the entire regular fields

    q0(lambda;y)=e^(i chi)[-i H_0(a)j_0(r)
                           -i zeta H_3(a)j_3(r)P_3(mu)],
    Q_j(lambda;y)=e^(i chi)gamma*zeta /
       [alpha0*v*(j_j(b)-E_j*j_j(a))] *j_j(r)P_j(mu), j=1,2.

Their regular solid-mode expressions define them also at r=0. The two displayed Q_j denominators are nonzero. For real source center z and real controls c=(c1,c2), set

    q_z(lambda;y)=e^(-iz)q0(lambda;y+ze3),
    Q_j,z(lambda;y)=e^(-iz)Q_j(lambda;y+ze3),
    g_(t,z,c,lambda)(y)
       =(1-t)[q_z(lambda;y)+c1 Q_1,z(lambda;y)+c2 Q_2,z(lambda;y)]
          +t exp(iy3).                                       (S1)

No additional incident amplitude, phase parameter or freely chosen load is allowed. The physical incident is g_(t,z,c,lambda)(k O^T x); its plane contribution has exactly coefficient t relative to the fixed original unit plane.

Let N>=1 be any fixed integer, and let V_N be the real span of ALL real spherical harmonics on S2 of degrees 0 through N, including all azimuthal orders. The case N=3 is included. For real functions rho_A in V_N and rho_B in C-infinity(S2), define the normalized materials

    A={r theta:theta in S2, 0<=r<a+rho_A(theta)},
    B={r theta:theta in S2, 0<=r<b+rho_B(theta)}.

The origin is included in both sets. Their physical versions are O A/k and O B/k. On functions on S2 use any fixed C2 norm controlling the function and its first two covariant derivatives. There is a number

    0<delta_N<min(1/2,a/4,(b-a)/4)

such that the following assertion holds uniformly for every lambda in its specified compact cylinder. If

    0<t<delta_N,
    ||rho_A||C2+||rho_B||C2+|z|+|c1|+|c2|<delta_N,              (S2)

let w be the unique outgoing solution of

    (Delta_y+1)w=0 in R3\closure(A),
    w=-g_(t,z,c,lambda) on the ENTIRE boundary of A,

with the Sommerfeld radiation condition imposed on w only. Define the actual inner total field U=g_(t,z,c,lambda)+w in that fluid exterior. Then

    U restricted to the ENTIRE boundary of B is not identically zero.  (S3)

Thus no such parameters and real materials give two complete zero walls for this one actual outgoing field. There is NO angular restriction on rho_B or on any field or residual. Restricting the geometry further by exact inner-barycenter centering leaves the conclusion valid. The bounds imply that A and B are distinct strictly nested smooth embedded balls with positive separation, connected entire boundaries and connected exteriors; boundary B lies in the actual fluid exterior of A.

The assertion is a local source-and-geometry exclusion. It does not assume an existing positive-t pair, a simple eigenvalue, a selected lambda branch, a regular exact-state path or a bounded full real-wall inverse. It gives no value for delta_N, no bound uniform in N, and no conclusion for an unrestricted inner angular graph, a nonlocal outer geometry or t=1.
