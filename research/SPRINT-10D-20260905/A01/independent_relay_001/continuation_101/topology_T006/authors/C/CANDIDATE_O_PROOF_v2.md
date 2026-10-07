# Proof of local finite-inner/all-outer exclusion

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

Let V_N be the complete real space spanned by spherical harmonics of degrees 0 through N on S^2. Fix a finite N>=1. The inner radius has all real harmonics through degree N; the outer radius is an unrestricted smooth real graph. In particular N=3 allows sixteen real inner coefficients, including nonaxisymmetric ones. Set

    X_A(theta)=(a+rho_A(theta))*theta,
    X_B(theta)=(b+rho_B(theta))*theta,    rho_A in V_N, rho_B an unrestricted smooth real function.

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


# lemma R: complete fixed-radius radial estimates

## statement

For H_l=j_l+i y_l at every fixed positive radius, H_l is nonzero. On compact complex sets avoiding zero, as l tends to infinity,

    j_l(r)=r^l/(2l+1)!! [1+O(1/l)],
    y_l(r)=-(2l-1)!!r^(-l-1)[1+O(1/l)],
    H_l'(r)/H_l(r)=-(l+1)/r+O(1/l).

Every fixed derivative has the corresponding compact-set bound. For fixed 0<a<b, H_l(b)/H_l(a)=(a/b)^(l+1)[1+O(1/l)].

## proof

The radial equation r^2 v''+2r v'+(r^2-l(l+1))v=0 gives the convergent Frobenius series

    j_l(r)=r^l/(2l+1)!! sum_(m>=0)
       (-r^2/2)^m/[m! product_(h=1)^m(2l+2h+1)],
    y_l(r)=-(2l-1)!!r^(-l-1) sum_(m>=0)
       (-r^2/2)^m/[m! product_(h=1)^m(-2l+2h-1)].

Empty products and (-1)!! are one. The l=0 trigonometric formulas and the degree recurrence identify both normalizations, including the absence of an extra regular term in y_l. On |r|<=R the regular sum's successive absolute ratios are at most R^2/[2(2l+3)]. For the irregular sum, l>=1 and m>=1 imply m|2l-2m+1|>=l, giving ratio at most R^2/(2l). For large l, a geometric-series estimate bounds the remainder after the initial term by O(1/l). The logarithmic derivative remainder is controlled by sum m q_l^m=O(1/l), and higher fixed derivatives follow on a larger compact set by Cauchy's estimate. The ratio j_l/y_l is factorially small, so the Hankel derivative and two-radius quotient follow. The Wronskian j_l y_l'-j_l' y_l=r^(-2), obtained from the radial equation and the normalizations, excludes simultaneous real zeros of j_l and y_l. Thus H_l never vanishes at a positive real radius. Low degrees are handled by this Wronskian, not by an asymptotic cutoff. QED.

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

Let xi denote ONLY the finite-dimensional parameters of rho_A in V_N and the actual source coordinates (t,z,c,lambda). There is a fixed separated collar C_b={y:||y|-b|<epsilon_b} of the reference outer sphere such that the actual inner field (xi,y)->U_xi(y) is jointly real analytic there and has a holomorphic extension on fixed smaller complex neighborhoods. Its pulled inner combined-field density is analytic into L2(S2).

For any finite-dimensional jointly real-analytic observation family X_sigma(theta) with image in C_b, defined on the compact sphere and having a common small complex extension, the COMPLETE trace

    F(xi,sigma)(theta)=U_xi(X_sigma(theta))

is analytic into the fixed real Hilbert space L2(S2;C). Hence

    J(xi,sigma)=integral_S2 |F(xi,sigma)(theta)|^2 dOmega        (3)

is real analytic and is zero exactly when the entire observed wall is zero, the inner wall already being imposed by the actual forward solver. The arbitrary outer graph space is NOT declared finite-dimensional or parametrized by sigma. O1 later forces every sufficiently close outer zero wall to be its unique analytic graph r_xi, and only after that elimination is the exact residual Z a function of finite-dimensional xi alone. The L2 norm here detects exact zero only; it is not an analytic control dual or inverse estimate.

## proof

Here is the specific local forward argument, reconstructed from the C095 lemma `an:cfie`, using only the forward exterior Dirichlet construction. For a complex C2 radial graph r near a, set X(theta)=r(theta)theta, N=r^2 theta-r grad_S r and J_r=sqrt(N dot N), using the branch near a^2. In the reference measure the single- and double-layer kernels of G(x,y)=e^(i sqrt((x-y) dot (x-y)))/(4*pi*sqrt((x-y) dot (x-y))) are G(X(theta),X(omega))J_r(omega) and N(omega) dot grad_y G(X(theta),X(omega)). Complex dot products here are bilinear.

Small C2 graph size fixes the square-root branches uniformly. The squared interpoint distance is a^2|theta-omega|^2 times 1+O(||r-a||C1). The exact tangency relation N(omega) dot dX_omega=0 makes the double-layer numerator O(|theta-omega|^2); its difference from the spherical numerator has an additional graph-size factor. Thus the pulled kernels and their differences are controlled by C/|theta-omega| and C||r-a||C2/|theta-omega|. Integrating this bound in either variable gives the L2 operator norm bound by Schur's inequality. Removing a strip |theta-omega|<h changes the operator by O(h) uniformly on a fixed complex parameter neighborhood. The cut-off operators are holomorphic; their uniform norm limit is holomorphic.

For T_r=1/2 I+K_r-i V_r, the spherical eigenvalues are

    tau_l=i a^2 H_l(a)[j_l'(a)-i j_l(a)].

They never vanish: j_l,j_l' cannot vanish simultaneously, and H_l(a)!=0. The fixed-radius radial series give tau_l -> 1/2, so T_a has a bounded inverse on the complete L2 space. For small complex graph size,

    T_r^(-1)=[I+T_a^(-1)(T_r-T_a)]^(-1)T_a^(-1)

is a convergent Neumann series. This is a FORWARD exterior inverse, not the real-wall inverse under investigation. The density -T_r^(-1)(g composed with X_A) gives the actual outgoing solution by its exterior trace, outgoing fundamental solution and uniqueness. All source traces in (1) depend holomorphically on xi locally. At every observation point in the fixed separated collar C_b, the layer kernels are nonsingular and jointly analytic in xi and that point, with a uniform positive real separation and a fixed complex extension margin. Integration against the analytic L2 density proves joint analyticity of U_xi in this collar. Composition with any observation family X_sigma as stated, on its common compact complex charts, gives uniform holomorphic bounds into L2 and hence the claimed trace analyticity. This proof first concerns the inner/source parameters and observation points, not a finite-dimensional parametrization of all possible outer walls.

The squared real Hilbert norm is a continuous quadratic polynomial, giving (3). The observed true trace is smooth, so L2-zero means pointwise zero everywhere on that whole observed surface. The exact inner trace was imposed by T_r. QED.

For the radial series just used, the fixed-positive-r large-l leading terms are j_l(r)=r^l/(2l+1)!!*(1+O(1/l)), y_l(r)=-(2l-1)!!r^(-l-1)*(1+O(1/l)), and j_l'/j_l=l/r+O(1/l). They follow by inserting power series in the radial ODE and bounding successive remainder ratios by C/l; substitution gives tau_l=l/(2l+1)+O(1/l). Only finitely many low degrees then remain, all nonzero by the Wronskian argument. This forward proof does not use the historical infinite real inverse, winding or interval payload.

# lemma C3: finite angular support of source and wall jets

## statement

Let eta(s) be any real analytic arc through a base point. Every coefficient of rho_A(s) belongs to V_N; no such restriction is imposed on the outer graph. The s^n coefficient of H(s) in (1) is a finite regular spherical-mode sum with angular degree <=3+n. If t has first nonzero coefficient beta*s^m, then for n<m the incident g_n has this finite support; at n=m it has the form beta p plus a finite regular-mode sum.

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


The boundary recurrence referred to as (4), for R=a,b and n>=1, is explicitly

    U_n(R,theta)=-sum_(j=0)^(n-1) sum_(h=1)^(n-j)
       [rho_R(s,theta)^h]_(n-j)/h! * partial_r^h U_j(R,theta).    (4)

Here rho_a=rho_A, rho_b=rho_B and [ ]_q denotes the s^q coefficient. At the inner wall it is the one-sided pulled trace identity just proved; at the outer wall it is ordinary differentiation inside the actual inner fluid domain. At either wall rho_R(0)=0. The order-n term involving the new radius coefficient is q_R rho_(R,n), where q_R=partial_r U0(R); all remaining terms involve earlier radius coefficients.

The full finite-degree induction needed later uses ONLY recurrence (4) at the INNER wall. Suppose t(s) first has a nonzero term at order m and put K=max(N,1). The field U0 has angular degree at most 3. Suppose U_j has degree <=3+Kj for all j<n<m. Each [rho_A^h]_(n-j) is a finite sum of products of h functions in V_N, so has degree <=Nh<=K(n-j), because h<=n-j. Radial derivatives leave angular degree unchanged. Every product on the right side of (4) at a therefore has degree <=3+Kj+K(n-j)=3+Kn. C3 gives incident g_n degree <=3+n<=3+Kn. The exact exterior solution with these data on the reference sphere has no other harmonic degrees: outside their support the incoming regular coefficient and the Dirichlet boundary value both vanish, and H_l(a)!=0 forces the outgoing coefficient to vanish. Consequently U_n has degree <=3+Kn on the whole reference exterior. This proves the induction for EVERY n<m, with every azimuthal order retained. No finite-support claim about a nonzero-parameter field or an unrestricted outer graph has been made.

At n=m the same inner recurrence gives U_m(a) degree <=3+Km. Subtracting kappa U_p, whose entire inner trace is zero, leaves finite incident and boundary data, so U_m-kappa U_p is also finite angular. The independent O1 real-root recursion will supply the needed finite outer coefficients for orders below m; the order-m outer coefficient is allowed to have arbitrarily many angular modes.

# lemma C5: analytic arcs in the complete finite-parameter zero set

## statement

Let M be a finite-dimensional real analytic parameter manifold, and J,t real analytic scalar functions on M. If eta0 is a limit of S={eta:J(eta)=0,t(eta)>0}, then there is a real analytic arc eta(s), defined at s=0, with eta(0)=eta0 and eta(s) in S for all sufficiently small positive s.

## external dependency and definitions

The imported result is Bierstone–Milman, *Semianalytic and subanalytic sets*, Publications Mathématiques de l'IHÉS 67 (1988), pp.5–42, DOI 10.1007/BF02699126, paper_id=PMIHES_1988__67__5_0, theorem_id=Theorem 0.2, arXiv id=not applicable. Its complete statement, paraphrased: for a subanalytic subset X of a pure m-dimensional real analytic manifold M and compact K in M, finitely many real analytic maps phi_i:R^m->M and compact L_i in R^m exist such that the union of phi_i(L_i) contains a neighborhood of K and each phi_i^(-1)(X) is a union of coordinate quadrants. A quadrant fixes each coordinate to zero, positive or negative. Semianalytic means locally a finite Boolean combination of analytic equalities/inequalities; subanalytic means locally a projection of a relatively compact semianalytic set. Definitions 2.1,3.1,5.4, the statement, and the proof in section 5 were read from the local full source. The proof reduces analytic distance functions to normal crossings; its supporting normal-crossing proof was also read. This finite-dimensional theorem does not apply directly to an infinite-dimensional wall space.

Primary source: https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf . The full PDF and extracted text remain LOCAL_ONLY under this role's downloads/.


## proof

The set S is semianalytic and hence subanalytic. Apply the stated rectilinearization theorem with K={eta0}. Given eta_n in S tending to eta0, for all sufficiently large n select lifts y_n in the finitely many compact L_i with phi_i(y_n)=eta_n. Pass to one i, a convergent subsequence y_n->y*, and one fixed coordinate quadrant Q in phi_i^(-1)(S). Then y* is in the closure of Q and phi_i(y*)=eta0. Choose any v in Q. The segment (1-s)y*+s v belongs to Q for 0<s<1 because each strict sign is preserved and each zero coordinate stays zero. Its image under phi_i is the required analytic arc; shrink s to remain in the chosen parameter chart. Positivity of its analytic t implies a finite first nonzero Taylor coefficient. This is an assertion about the actual complete zero set, not about a preselected regular root path. QED.

# lemma O1: exact all-angular outer-wall elimination

## statement

Near any seed parameter lambda0, the actual inner field determines a unique real radius r_eta(theta) near b satisfying one real component of the outer zero equation. This radius is jointly real analytic in the finite parameters eta=(rho_A,t,z,c,lambda) and theta. Every sufficiently close smooth outer radial zero wall must be this graph. The remaining full equation is a real-analytic Hilbert-valued residual in eta, involving every angular mode.

## proof

Remove only the seed's specified source phase by writing W_eta(r,theta)=e^(-i chi)U_eta(r theta). With zeta=u+iv, v=1/10 fixed, define the real-linear scalar maps

    R_lambda f=(zeta*conj(f)-conj(zeta)*f)/(zeta-conj(zeta)),
    S_lambda f=(f-conj(f))/(zeta-conj(zeta)).

For real parameters they take real values and f=R_lambda f+zeta S_lambda f. The denominator 2iv is a fixed nonzero source constant, not a normal trace; this operation does not divide by a zero of the physical normal.

At the actual seed W0=phi0+zeta phi3 P3, so

    R_lambda W0(r,theta)=phi0(r),
    partial_r R_lambda W0(b,theta)=alpha0=-1/(ab)!=0.            (O1)

The actual inner outgoing field is jointly analytic on a fixed real/complex neighborhood of r=b, because that neighborhood is strictly separated from A and its layer kernels are analytic. Complexification of the real-linear maps is by reflecting coefficient Taylor series, not by treating moving complex arguments as complex conjugates. Thus R_lambda W_eta is real analytic in all finite parameters, r and sphere charts. Its radial derivative stays away from zero uniformly on S2 in a small neighborhood of (b,eta0).

For an explicit scalar construction, iterate

    r -> b-[R_lambda W_eta(r,theta)-alpha0*(r-b)]/alpha0.

After shrinking the neighborhood, this is a contraction in a fixed small r-disk, with derivative modulus at most 1/2 and image in that disk. The same bounds hold on slightly smaller complex parameter/angular charts. Uniform convergence of the analytic iterates gives the analytic root r_eta(theta). Compactness of S2 supplies common margins and uniqueness glues the chart constructions. This is an exact scalar implicit solution, not a finite-mode fit. In general r_eta has infinitely many angular coefficients.

Set

    Z(eta)(theta)=S_lambda W_eta(r_eta(theta),theta).             (O2)

It is real analytic into real L2(S2), by uniform analytic continuation on the chosen compact charts, or differentiation of the bounded analytic kernels and the scalar root. Every outer radial graph sufficiently close to b which is a full zero wall must solve its R equation, hence must equal r_eta by uniqueness; it is a full zero wall exactly when Z=0. The scalar ||Z||L2^2 is real analytic and vanishes exactly for the full remaining wall equation. This Hilbert norm encodes exact zero only and is not used as the weighted analytic adjoint. QED.

# lemma O2: the actual plane response has an unavoidable infinite phase tail

## statement

Let U_p be the ACTUAL total field for the inner ball B_a under p=e^(ix3), and let q_b=partial_r U0(b)=e^(i chi)(alpha0+beta0 zeta P3), beta0=-1/(b^2 E_3), a real nonzero constant. Then

    D(theta)=Im[conj(q_b(theta))*U_p(b,theta)]                   (O3)

has infinitely many nonzero spherical harmonic coefficients. Consequently no finite angular function can cancel this phase forcing, even after allowing an arbitrary real outer normal velocity.

## proof

Exterior Dirichlet uniqueness gives the complete expansion

    U_p(r,mu)=sum_(l>=0) (2l+1)i^l
          [j_l(r)-j_l(a)H_l(r)/H_l(a)]P_l(mu),
    F_l:=(U_p(b))_l=(2l+1)i^l[j_l(b)-E_l j_l(a)].               (O4)

The same inner field supplies the outer trace; it is not the outer ball's own scattering density. All l occur. At fixed positive a<b, the radial power-series estimates give, with D_l=(2l-1)!! and A_l=b^l/D_l,

    F_l=i^l A_l(1+O(1/l)),
    |E_l j_l(a)/j_l(b)|=O((a/b)^(2l+1)).                       (O5)

The first O term may be treated as complex; it tends to zero. These are exact asymptotic estimates proved by factoring the leading terms in the convergent radial series. No truncated numerical tail or sign at a sampled l is used.

Multiplication by P3 has only shifts -3,-1,+1,+3. Write

    (P3 F)_l = d_l F_(l-3) + e_l F_(l-1)
                               +f_l F_(l+1)+g_l F_(l+3).

The four real coefficients are uniformly bounded by the Legendre three-term recurrence. The upward coefficient satisfies

    d_l = leading(P3)*leading(P_(l-3))/leading(P_l) -> 5/16>0,
    leading(P_j)=2^(-j) binomial(2j,j).

Meanwhile A_l/A_(l-3)=b^3/[(2l-1)(2l-3)(2l-5)]=O(l^(-3)) and A_(l-1)/A_(l-3)=O(l^(-2)); the other ratios are smaller. Put C=e^(-i chi)*beta0*conj(zeta), which is nonzero. Taking the l-th coefficient of (O3) therefore gives

    D_l^(phase)=d_l A_(l-3) Im[C i^(l-3)]+o(A_(l-3)).          (O6)

The alpha0 F_l contribution is lower by O(l^(-3)). Among the four residue classes of l modulo four, at least one has |Im[C i^(l-3)]|>=|C|/sqrt(2). Along that infinite class, (O6) is nonzero for all sufficiently large l. This proves the assertion without assuming any phase sign or shell simplicity. The normalization is the P_l expansion; orthonormal harmonic coefficients differ by a nonzero real factor, so nonvanishing is unchanged.

For a real outer normal velocity h, Im[conj(q_b)*q_b*h]=0 identically. Thus an arbitrary all-angular real h cannot affect (O3). No division by q_b occurs. QED.

# lemma O3: nonlinear and delayed activation cannot evade the phase test

## statement

There is no analytic exact-state arc in the parameters of O1 with t(s)>0, starting from a seed, even with the unrestricted outer graph r_eta from O1.

## proof

Let t(s)=kappa s^m+O(s^(m+1)), kappa>0, be its first nonzero plane coefficient. By C3 and the genuine inner-fluid pullback C3b, the Eulerian U_n for n<m have finite angular support: the incident jets are finite and the inner boundary is a finite-harmonic radial graph. For clarity, start with the finite-degree U0. At each n<m, recurrence (4) at a contains products of finite inner-radius coefficients and radial derivatives of earlier finite-degree U_j, hence gives finite angular boundary data for U_n. Its incident g_n is finite by C3. The exact spherical outgoing Dirichlet solver therefore has no coefficients outside the union of those finite supports, since H_l(a) is nonzero and outgoing uniqueness fixes each coefficient. This proves the induction using ONLY the inner geometry and physical outgoing solver; the outer geometry has not been truncated.

For n<m, the coefficients of r_eta(s)-b are also finite angular sums. To see this, differentiate the EXACT real root equation R_lambda[e^(-i chi)U_s(r_s theta)]=0. At order n the only new radius coefficient is multiplied by the nonzero CONSTANT alpha0 in (O1). The other terms involve finite angular U_j, j<=n, finite prior radius coefficients, and scalar lambda derivatives. Induction proves finite support. Division here is only by alpha0, not by a variable complex normal or one of its zeros.

At order m, C3b shows the inner boundary value U_m(a) is finite angular: its moving-wall remainder uses finite inner-radius coefficients and U_j with j<m. Since U_p(a)=0 and g_m=kappa p+finite regular modes, outgoing spherical Dirichlet uniqueness gives

    U_m=kappa U_p+V_m,

where V_m has finite angular support on the entire reference exterior. The complete order-m OUTER zero equation is

    kappa U_p(b)+q_b h_m+G_m=0,                               (O7)

where h_m is the real order-m coefficient of its radius (not assumed finite angular), and G_m is finite angular from V_m and the previously determined moving-wall/source/parameter jets. Every derivative of t,z,lambda,c in C3.1 is retained; center speed is not treated as a free source column. At the spherical base a radial velocity is the true normal velocity.

Multiply (O7) by conj(q_b) and take imaginary parts. The arbitrary h_m disappears by REALITY, while Im[conj(q_b)G_m] still has finite angular support because q_b has degrees 0,3. The remaining term kappa D from (O3) has infinitely many nonzero coefficients by O2. This is impossible. QED.


# theorem O: local exclusion with unrestricted outer wall

## statement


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

## proof

O1 identifies every possible nearby smooth outer wall with its unique exact real-component graph; no regular root selection is assumed. Its remaining exact zero set Z=0,t>0 is semianalytic in the finite parameters (inner geometry plus the actual source coordinates). The primary rectilinearization theorem stated and checked in C5 therefore supplies an analytic positive-t arc if such exact states accumulate at a seed. O3 excludes that arc. The absence of an accumulating zero sequence gives an open finite-parameter exclusion neighborhood at each seed. Cover the compact lambda cylinder by finitely many such neighborhoods and choose a sufficiently small tubular neighborhood contained in their union. Simultaneously shrink the scalar-root strip from O1. This supplies delta_N in (S2), further reduced below min(1/2,a/4,(b-a)/4). A C2-small outer graph is pointwise inside this strip and so must be the unique O1 graph if it were a full zero wall. All geometries used in this neighborhood have distinct, positively separated complete SC walls and connected exteriors. The actual inner outgoing solution, both complete traces and every angular mode are retained throughout. The inverse similarity x=Oy/k preserves both complete zero walls and the outgoing condition and restores the fixed original k,d. QED.

