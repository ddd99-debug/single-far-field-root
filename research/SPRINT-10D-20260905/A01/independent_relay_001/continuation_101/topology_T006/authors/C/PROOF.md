# A complete-equation test of a finite nonlinear wall block

AUTHOR C / C101 / c018_topology/T006. This is a restricted mechanism obstruction, not a proof of either original CB/SC target. The mathematical derivation below has not received an independent nonauthor audit or verifier acceptance. The sole terminal verdict for this lane is CHECKPOINT.

## Definitions: actual geometry, source and forward residual

Use y=k O^T x with Oe3=d to normalize the fixed original data to k=1,d=e3. This changes coordinates, not the physical wavenumber or plane amplitude. Let

    T=(-15+sqrt(160*pi^2-375))/4,
    a=-pi+sqrt(pi^2+T), b=a+2*pi,
    H_l=j_l+i*y_l, phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a),
    zeta=u+i/10, lambda=(u,chi),
    q0=e^(i*chi)[-i H_0(a)j_0-i zeta H_3(a)j_3 P_3],
    U0=e^(i*chi)[phi_0+zeta phi_3 P_3],
    w0=e^(i*chi)[i j_0(a)H_0+i zeta j_3(a)H_3 P_3].

Here u is in [2/25,9/100], chi is a real local coordinate modulo 2*pi, and P_l(1)=1. All regular modes are entire, including the origin. Since T>0, a>0. We only require that b is finite, not the historical numerical enclosures.

Let V_N be the complete real space spanned by spherical harmonics of degrees 0 through N on S^2. Fix a finite N>=1. The definite competitor tested first is N=3: sixteen real harmonic coefficients per wall, including nonaxisymmetric ones. Set

    X_A(theta)=(a+rho_A(theta))*theta,
    X_B(theta)=(b+rho_B(theta))*theta,    rho_A,rho_B in V_N.

The materials are the bounded radial interiors. Work in a sufficiently small parameter neighborhood that a+rho_A>0 and b+rho_B>a+rho_A with positive separation. These are two distinct nested smooth embedded balls; each whole boundary and material is connected, each material is simply connected, and each full exterior is connected. The outer wall lies in the actual fluid exterior of A. There is no shared wall.

Put gamma=-a^(-2), alpha0=-(ab)^(-1), v=1/10, E_j=H_j(b)/H_j(a) and

    Q_j(lambda;x)= e^(i*chi)*gamma*zeta /
       [alpha0*v*(j_j(b)-E_j*j_j(a))] * j_j(r)P_j(mu), j=1,2.

Use exactly the task's permitted source family, with real controls c_1,c_2 (these are its alpha_j):

    q_z(lambda;x)=e^(-iz)q0(lambda;x+z e3),
    Q_j,z(lambda;x)=e^(-iz)Q_j(lambda;x+z e3),
    H=q_z+c_1 Q_1,z+c_2 Q_2,z,
    g=(1-t)H+t p,                       p=e^(ix3).                 (1)

The letter H without a subscript in (1) denotes the auxiliary regular source, not a Hankel function. All parameters are real; there is no added phase knob or free chamber load. The base point has rho_A=rho_B=0,t=z=c_1=c_2=0 and lambda=lambda0. Lambda variation is retained, without assuming that a zero determines it uniquely, simply or continuously.

For every nearby real parameter point eta, let w_eta be the unique physical outgoing solution in R^3\closure(A_eta) with trace -g_eta on the whole inner wall. Define

    U_eta=g_eta+w_eta,
    F(eta)(theta)=U_eta(X_B(theta)).                              (2)

This is the COMPLETE complex outer trace. Inner data have already been solved exactly. F=0 is therefore the complete two-zero-wall condition, and the SAME outgoing w restricted to the exterior of B solves its Dirichlet problem. No field is evaluated in the opponent's solid. No angular component of F is dropped.

# lemma C1: exact seed and finite regular controls

## statement

At every base point, (2) is zero, U0=q0+w0 is the actual common total field, and both Q_j are well-defined real-analytic functions of the real parameters with regular angular degree j.

## proof

The three-term Bessel recurrence gives

    r^4 j_3(r)=(15-6r^2)sin r+(r^3-15r)cos r,
    r^4 y_3(r)=-(15-6r^2)cos r+(r^3-15r)sin r.

Since b-a=2*pi and ab=T, the degree-three double-Dirichlet determinant has factor

    15(a^2+b^2)-75ab-225-6a^2b^2
      =-3(2T^2+15T+75-20*pi^2)=0.

The degree-zero determinant vanishes because b-a=2*pi. The Wronskian is j_l y_l'-j_l' y_l=r^(-2); hence H_l has no positive real zero and j_l,H_l are linearly independent. Expanding their definitions gives phi_l=-i H_l(a)j_l+i j_l(a)H_l. This proves both full walls, the source decomposition, and outgoingness. The only singular point of w0 is the origin, inside both materials. Exterior uniqueness identifies it with the actual inner and outer scattered fields.

For completeness the two control denominators require no finite certificate. The exact Hankel formulas are

    H_1(r)=-e^(ir)(1+i/r)/r,
    H_2(r)= i e^(ir)(1+3i/r-3/r^2)/r.

After using e^(i(b-a))=1, the imaginary numerators of H_j(b)conj(H_j(a)), apart from the nonzero real prefactor 1/(ab), are respectively

    (a-b)/(ab),
    3(a-b)(ab+3)/(a^2 b^2).

Both are nonzero. Thus j_j(b)-E_j j_j(a) is nonzero for j=1,2. All other factors in Q_j are fixed nonzero constants or analytic functions of u,chi. No assertion about the complete low-degree shell spectrum is needed. QED.

# lemma C2: analyticity of the actual complete residual

## statement

In a finite-dimensional open neighborhood of each base point, eta -> F(eta) is real analytic into the fixed real Hilbert space L2(S^2;C). Consequently

    J(eta)=integral_S2 |F(eta)(theta)|^2 dOmega                 (3)

is a real analytic scalar and J=0 if and only if BOTH complete wall equations hold. This use of L2 only encodes exact zero; it is not an analytic dual or an inverse estimate.

## proof

Here is the specific local forward argument, reconstructed from the C095 lemma `an:cfie`, not from SECTION or a historical verdict. For a complex C2 radial graph r near a, set X(theta)=r(theta)theta, N=r^2 theta-r grad_S r and J_r=sqrt(N dot N), using the branch near a^2. In the reference measure the single- and double-layer kernels of G(x,y)=e^(i sqrt((x-y) dot (x-y)))/(4*pi*sqrt((x-y) dot (x-y))) are G(X(theta),X(omega))J_r(omega) and N(omega) dot grad_y G(X(theta),X(omega)). Complex dot products here are bilinear.

Small C2 graph size fixes the square-root branches uniformly. The squared interpoint distance is a^2|theta-omega|^2 times 1+O(||r-a||C1). The exact tangency relation N(omega) dot dX_omega=0 makes the double-layer numerator O(|theta-omega|^2); its difference from the spherical numerator has an additional graph-size factor. Thus the pulled kernels and their differences are controlled by C/|theta-omega| and C||r-a||C2/|theta-omega|. Integrating this bound in either variable gives the L2 operator norm bound by Schur's inequality. Removing a strip |theta-omega|<h changes the operator by O(h) uniformly on a fixed complex parameter neighborhood. The cut-off operators are holomorphic; their uniform norm limit is holomorphic.

For T_r=1/2 I+K_r-i V_r, the spherical eigenvalues are

    tau_l=i a^2 H_l(a)[j_l'(a)-i j_l(a)].

They never vanish: j_l,j_l' cannot vanish simultaneously, and H_l(a)!=0. The fixed-radius radial series give tau_l -> 1/2, so T_a has a bounded inverse on the complete L2 space. For small complex graph size,

    T_r^(-1)=[I+T_a^(-1)(T_r-T_a)]^(-1)T_a^(-1)

is a convergent Neumann series. This is a FORWARD exterior inverse, not the real-wall inverse under investigation. The density -T_r^(-1)(g composed with X_A) gives the actual outgoing solution by its exterior trace, outgoing fundamental solution and uniqueness. All source traces in (1) depend holomorphically on the finite parameters locally. The separated evaluation of its layer potential on X_B has nonsingular analytic kernels, with a uniform positive real separation and a fixed complex extension margin. Hence (2) is real analytic into L2.

The squared real Hilbert norm is a continuous quadratic polynomial, giving (3). The true trace is smooth, so L2-zero means pointwise zero everywhere on the whole outer surface. The exact inner trace was imposed by T_r. QED.

For the radial series just used, the fixed-positive-r large-l leading terms are j_l(r)=r^l/(2l+1)!!*(1+O(1/l)), y_l(r)=-(2l-1)!!r^(-l-1)*(1+O(1/l)), and j_l'/j_l=l/r+O(1/l). They follow by inserting power series in the radial ODE and bounding successive remainder ratios by C/l; substitution gives tau_l=l/(2l+1)+O(1/l). Only finitely many low degrees then remain, all nonzero by the Wronskian argument. This forward proof does not use the historical infinite real inverse, winding or interval payload.

# lemma C3: finite angular support of source and wall jets

## statement

Let eta(s) be any real analytic arc through a base point. Every coefficient of rho_A(s),rho_B(s) belongs to V_N. The s^n coefficient of H(s) in (1) is a finite regular spherical-mode sum with angular degree <=3+n. If t has first nonzero coefficient beta*s^m, then for n<m the incident g_n has this finite support; at n=m it has the form beta p plus a finite regular-mode sum.

## proof

The only angular degrees of the unshifted q0,Q1,Q2 are 0,3,1,2. Their coefficients are analytic in u,chi,c. At every finite order in s, the exact translation e^(-iz(s))f(x+z(s)e3), z(0)=0, has only finitely many spatial derivatives partial_3^r f with r<=n. Each such derivative increases the maximum regular angular degree by at most r, by the exact recurrence

    partial_3(j_l P_l)= l/(2l+1) j_(l-1)P_(l-1)
                       -(l+1)/(2l+1) j_(l+1)P_(l+1),

with the first term absent at l=0. This follows by differentiating in r,mu and using the Bessel and Legendre recurrences. It is an identity of entire fields. Products of scalar parameter series retain the order bound. The factor 1-t has been included, so at order m it also supplies -beta H(0), a finite mode. In particular the FULL first derivative, whose iterations are all included by Taylor composition, is

    g' = t'(p-H) +(1-t){
          z'[R_z+sum_j c_j partial_z Q_j,z]
          + sum_k lambda_k'[partial_lambda_k q_z
                            +sum_j c_j partial_lambda_k Q_j,z]
          +sum_j c_j' Q_j,z },
    R_z=partial_z q_z.                                        (C3.1)

There is no independently variable center-response column. Wherever t is a valid path parameter its task coordinate satisfies exactly

    dz/dt=z'/t',    s_center=(1-t)z'/t',
    dz/dt=s_center/(1-t).                                     (C3.2)

For a hypothetical analytic positive-t arc, t'>0 for sufficiently small s>0, even when t'(0)=0. All derivatives of u,chi, both REAL c_j and the real center are retained. No hidden amplitude control has been inserted. QED.

# lemma C3b: one-sided actual-field jets at the inner wall

## statement

For any analytic parameter arc through the seed, the Eulerian field coefficients U_n are well-defined on the fixed open exterior r>a, solve (Delta+1)U_n=0 there, are smooth up to r=a from the fluid side, and U_n-g_n is outgoing. If the actual outer wall also vanishes along the arc, both boundary recurrences (4) below hold. No value of U_eta inside A_eta is used.

## proof

Choose 0<d<min(a/4,pi/2,(b-a)/4) and put R=a+d. Shrink the parameter interval until sup|rho_A|<d/4. On the FIXED sphere r=R the actual combined potential has strictly separated kernels from X_A, so its total trace f_s=U_s|_(r=R) is analytic into every H^q(S2). This follows directly by differentiating the smooth observation kernels in angular variables under their integrals against the analytic L2 density from C2. No second-wall information is needed for this fact.

On the fixed collar C={a<r<R}, take a smooth radial cutoff chi with chi=1 near a and chi=0 near R, and set

    Psi_s(r theta)=[r+chi(r)rho_A(s,theta)]theta.

For small real s this is a smooth diffeomorphism from C onto the actual fluid collar between the inner wall and the fixed sphere R. It is radial on each ray and equals identity near R. Define V_s=U_s composed with Psi_s on C. The physical boundary values are V_s|a=0 and V_s|R=f_s. The pulled operator L_s=Psi_s^*(Delta+1)(Psi_s^*)^(-1) has coefficients analytic in s with values in every fixed C^q norm, since rho_A is a finite harmonic sum and its parameter coefficients are analytic. These operators act on the same fixed collar. Their complexifications are used only for parameter analyticity, not as physical solids.

We justify the all-order regularity/inverse needed here without a shell resonance assumption. The reference Dirichlet operator -Delta-1 on C is coercive. Indeed for any zero-boundary test v, putting w=r v gives, on each ray,

    integral_a^R r^2 |partial_r v|^2 dr
        =integral_a^R |partial_r w|^2 dr
        >=(pi/d)^2 integral_a^R |w|^2 dr.

The equality uses the zero endpoint values to integrate the cross term; angular energy is nonnegative. Since d<pi/2, this bounds the H1_0 energy of -Delta-1 from below. The reference solution operator is bounded H^q(C)->H^(q+2)(C) cap H1_0(C) for every integer q>=0. An explicit regularity argument on this spherical collar is as follows. Spherical rotations commute with Delta and are tangent to both boundaries. Energy estimates for their difference quotients control one angular derivative of grad v from L2 forcing (a rotation of an L2 function is bounded in H^(-1)). The equation

    partial_r^2 v = -2/r partial_r v -r^(-2)Delta_S v-v-f

for (-Delta-1)v=f then supplies the second radial derivative. Iterating the rotation estimates and this equation supplies all mixed derivatives through q+2, with estimate ||v||H^(q+2)<=C_q||f||H^q. One first proves these estimates for smooth forcing by regularization, then takes the coercive weak-solution limit. On a collar with a>0 the rotation/radial derivative norms are equivalent to the usual Sobolev norms, so no coordinate singularity at an axis is introduced.

Lift f_s by a fixed smooth radial cutoff, zero near a and one near R; f_s is analytic in as high an angular Sobolev norm as needed, so this lift is analytic into H^(q+2). Subtracting it reduces the pulled problem to zero Dirichlet data. As operators H^(q+2) cap H1_0 -> H^q, L_s-L_0 has norm O_q(|s|). A Neumann inverse therefore shows that V_s is analytic into H^(q+2), for each fixed q after possibly shrinking the parameter interval. For real s it is the actual pulled field: that field has these boundary data and, on the thin actual collar, the pulled Dirichlet problem remains invertible. We need only finitely many derivatives at each induction order; no uniform radius in q is claimed.

On every compact subset of r>a the actual U_s is defined for all sufficiently small real s, and the complete forward formula makes it analytic there. Its coefficients U_n solve the unchanged Helmholtz equation. On an interior subcollar the exact equality V_s=U_s composed with Psi_s gives

    V_n(r,theta)=U_n(r,theta)
       +sum_(j=0)^(n-1) sum_(h=1)^(n-j)
          [chi(r)^h rho_A(s,theta)^h]_(n-j)/h!
                     *partial_r^h U_j(r,theta).                (C3b.1)

For n=0, U0 is smooth up to a. Inductively the already obtained U_j, j<n, have all one-sided derivatives. The right side excluding U_n therefore extends smoothly to a, and V_n does too by its Sobolev analyticity for every fixed q. Formula (C3b.1) hence extends U_n smoothly to a from the fluid side. At a, V_n=0 and chi=1, giving (4). This establishes the recurrence rather than assuming that nonzero-s fields are available on a fixed boundary inside their solids.

Near b the actual inner solution already has a common fluid neighborhood; differentiating U_s((b+rho_B(s,theta))theta)=0 there gives its version of (4) directly. Finally, outside a fixed sphere containing every A_s, the scattered fields have the complete outgoing Hankel expansion with boundary coefficients analytic in s. Each derivative is the outgoing solution of its differentiated trace on that sphere. Thus U_n-g_n is outgoing, and uniqueness continues it on the fixed exterior r>a. QED.

# lemma C4: the all-order physical obstruction

## statement

There is no real analytic arc eta(s) through any base point for which F(eta(s))=0 and t(s)>0 for every sufficiently small s>0.

## proof

If such an arc existed, its analytic scalar t would have a finite first nonzero coefficient t(s)=beta s^m+O(s^(m+1)), with m>=1 and beta>0. Define U_n as the coefficient of s^n in the Eulerian total field on the FIXED open region r>a. For each fixed point r>a a common fluid neighborhood exists for sufficiently small s; the actual forward solver defines these derivatives there. They solve the homogeneous Helmholtz equation, and U_n-g_n is outgoing.

Lemma C3b proves the smooth one-sided jets and the actual pulled trace differentiation. Thus, for R=a,b and n>=1,

    U_n(R,theta) = - sum_(j=0)^(n-1) sum_(h=1)^(n-j)
       [rho_R(s,theta)^h]_(n-j)/h! * partial_r^h U_j(R,theta).   (4)

Here [ ]_q is the coefficient of s^q, rho_a=rho_A and rho_b=rho_B. At the outer wall there is already a common real fluid neighborhood because the walls are separated. At the inner wall (4) means the differentiated trace just described, not an assumed physical continuation through material. This keeps all higher boundary-motion and parameter couplings.

Set K=max(N,1). The initial U0 has degree at most 3. We prove by induction that U_n has finite angular degree <=3+Kn for n<m. Assume this for j<n. A coefficient [rho_R^h]_(n-j) is a sum of products of h harmonics in V_N; it has degree <=Nh<=K(n-j). Radial derivatives do not increase angular degree. Thus every product on the right of (4) has degree <=3+Kj+K(n-j)=3+Kn. The incident g_n also has degree <=3+n<=3+Kn by C3. The complete spherical exterior Dirichlet solution for this finite boundary datum has exactly the same finite angular support, since H_l(a)!=0 and outgoing uniqueness fixes each coefficient. Thus U_n has the claimed support on the whole exterior r>a. This step uses the actual inner problem; it does not assign outgoing coefficients freely.

At n=m the right side of (4) still has degree <=D:=3+Km on BOTH spheres, since it uses only j<m. By C3 the incident part of U_m equals beta p plus a finite regular sum of degree <=D. Choose any integer l>D with l(l+1)>b^2. The zonal harmonic coefficient of U_m in the P_l normalization must be

    v_l(r)=beta(2l+1)i^l j_l(r)+C_l H_l(r),                    (5)

with v_l(a)=v_l(b)=0. This uses the complete plane expansion, with its nonzero coefficient at every l. Nonaxisymmetric lower jets are all retained; taking this one high zonal coefficient is a necessary consequence of the complete equality, not a projected substitute.

Multiply (r^2 v_l')'+(r^2-l(l+1))v_l=0 by conj(v_l), integrate and use both zero endpoints. One obtains

    integral_a^b [r^2 |v_l'|^2+(l(l+1)-r^2)|v_l|^2] dr=0.    (6)

Its terms are nonnegative and the second coefficient is strictly positive. Thus v_l=0 on [a,b], and radial ODE uniqueness makes it identically zero. But j_l,H_l are independent and beta(2l+1)i^l!=0, contradicting (5). No use is made of simple shell eigenvalues, constant phase, normal division, or the elimination of any low resonant mode. QED.

This argument treats all nonlinear orders, including a delayed plane activation of arbitrarily high finite order. It does not assert that U_eta has finite support when eta is nonzero. Nonlinear geometry and source translation generate infinitely many harmonics in the full field.

# lemma C5: turning the arc obstruction into a finite nonlinear neighborhood test

## statement

If eta0 is any base point, it is not in the closure of the set of nearby exact states with t>0. Thus there is a finite-parameter neighborhood of eta0 containing no such exact state, even if no smooth choice of roots or inverse exists.

## external dependency and definitions

The imported result is Bierstone–Milman, *Semianalytic and subanalytic sets*, Publications Mathématiques de l'IHÉS 67 (1988), pp.5–42, DOI 10.1007/BF02699126, paper_id=PMIHES_1988__67__5_0, theorem_id=Theorem 0.2, arXiv id=not applicable. Its complete statement, paraphrased: for a subanalytic subset X of a pure m-dimensional real analytic manifold M and compact K in M, finitely many real analytic maps phi_i:R^m->M and compact L_i in R^m exist such that the union of phi_i(L_i) contains a neighborhood of K and each phi_i^(-1)(X) is a union of coordinate quadrants. A quadrant fixes each coordinate to zero, positive or negative. Semianalytic means locally a finite Boolean combination of analytic equalities/inequalities; subanalytic means locally a projection of a relatively compact semianalytic set. Definitions 2.1,3.1,5.4, the statement, and the proof in section 5 were read from the local full source. The proof reduces analytic distance functions to normal crossings; its supporting normal-crossing proof was also read. This finite-dimensional theorem does not apply directly to an infinite-dimensional wall space.

Primary source: https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf . The full PDF and extracted text remain LOCAL_ONLY under this role's downloads/.

## proof

In the finite-dimensional open parameter manifold from C2 let S={eta:J(eta)=0,t(eta)>0}. It is semianalytic by (3), hence subanalytic. Suppose eta0 were a limit of points eta_n in S. Apply the imported theorem with K={eta0}. For all large n choose lifts y_n in one of the finitely many compact L_i with phi_i(y_n)=eta_n. Pass to one i and a convergent subsequence y_n->y*. Also pass to one fixed quadrant Q of phi_i^(-1)(S). Then y* is in closure(Q) and phi_i(y*)=eta0.

Choose a fixed v in Q. The line y(s)=(1-s)y*+s v belongs to Q for 0<s<1: zero coordinates remain zero; the strictly signed coordinates retain their required sign. Therefore eta(s)=phi_i(y(s)) is a real analytic arc with eta(0)=eta0 and eta(s) in S for small s>0. Shrink s so it lies inside our parameter chart. This contradicts C4. Notice that t(s)>0 forces the chosen analytic t to have finite nonzero order; a flat C-infinity choice of an alleged root path cannot evade this argument. QED.

# theorem C: local exclusion of the tested finite nonlinear return block

## statement

Fix any finite N>=1, the exact two-sphere auxiliary seed and the task source (1). Let both real radial wall functions belong to V_N and retain the complete physical outgoing inner solution and the complete outer zero wall as in (2). For every lambda0 in [2/25,9/100] x (R/2*pi Z), there is an open neighborhood of

    (rho_A,rho_B,t,z,c,lambda)=(0,0,0,0,0,lambda0)

in this finite real parameter family which contains no exact state with t>0. A neighborhood of the compact whole seed cylinder may be chosen. In particular for fixed z=c=0 there is a number delta_N>0 such that, for 0<t<delta_N, no exact state with lambda anywhere in that cylinder and ||rho_A||V_N+||rho_B||V_N<delta_N exists. Here any fixed norm on V_N may be used after adjusting delta_N. No value for delta_N, bound uniform in N, arbitrary-geometry exclusion, positive-t starting state or original-plane endpoint is asserted.

## proof

C1 supplies the actual base states and analytic permitted sources. C2 makes the full equation an analytic scalar zero set without deleting any wall or mode. C3 and C4 rule out an analytic positive-t arc by the true high-degree radial energy identity. C5 rules out arbitrary accumulating exact positive-t zeros, without any inverse, unique branch or chosen degree solution. Cover the compact lambda cylinder by finitely many of these neighborhoods. The union is an open neighborhood of the compact set of base states; a sufficiently small tubular neighborhood lies in the union. With z=c=0 this gives the stated delta_N after shrinking to preserve geometry margins. The inverse similarity x=Oy/k restores the originally fixed k,d and multiplies physical radii/displacements by 1/k. QED.
