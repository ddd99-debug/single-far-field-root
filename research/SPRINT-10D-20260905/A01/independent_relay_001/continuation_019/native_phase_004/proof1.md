# The paired complex domain of the actual logarithmic-wall correction

This is a conditional theorem about the actual representation used in phase003 LOG, not a theorem for all original obstacles. It assumes a smooth first plane field explicitly; its existence is not imported from a historical verdict. All assertions below have proofs here. The prescribed plane is p=exp(i z), with k=1 and d=e_z; rotation and scaling restore the original fixed k,d without changing its coefficient.

## 1. Hypotheses and notation

Let a<b be the first two positive zeros of j_1(r)=sin(r)/r²-cos(r)/r, and kappa_R=j_1'(R). Write Q={theta in C³: theta.dot.theta=1}, Psi=theta_x+i theta_y, mu=theta_z, and s=sqrt(1-mu²) on the real sphere. Products and gradients on Q use the complex bilinear metric, not conjugate products. Complex conjugation is used only for reality on the real sphere and explicitly indicated coefficients.

Assume the first field W=-q0+A(r,mu)+B(r,mu)exp(2i phi), q0=j_1(r)Psi, solves Helmholtz on r>0. Assume A-p and B exp(2i phi) are outgoing, smooth through the two whole spheres, and

    A(R,mu)=f_R(mu), B(R,mu)=conjugate(f_R(mu)),
    f_R=(1-mu²)k_R(mu),
    v_R=-2 Re(f_R exp(-i phi))/(kappa_R s).             (1)

Assume k_R is entire in mu; its conjugate on the real line extends by k_R#(z)=conjugate(k_R(conjugate z)). Thus v_R extends holomorphically to C³ as a linear combination of Psi k_R#(mu) and Psi_- k_R(mu). It is real on S² and has only azimuthal orders +/-1. These are the actual first-field properties proved in phase003 P2 from its smooth first-field hypothesis; here they are explicit hypotheses, not hidden certificate premises.

Let g_a(t),g_b(t) be real-on-S² entire angular functions, smooth in real t in the topology of uniform convergence with all derivatives on each complex compact, with

    g_R(0)=0, partial_t g_R(0)=v_R/R.                 (2)

Assume each g_R(t), for t!=0, has finitely many azimuthal orders, with entire mu coefficients and the usual smooth pole factors. Define

    rho_R(t,theta)=R exp(g_R(t,theta)),
    delta=rho_b-rho_a.                               (3)

For small real t these are positive, strictly nested real analytic radial walls. The phase003 LOG realization satisfies every hypothesis: its fixed-n gamma_R,n is a finite polynomial in the entire first velocity and the quadratic higher wall coefficients; at each t!=0 its cutoff sum has finitely many n. Finiteness here concerns only the azimuthal orders of the walls at a fixed parameter, not the incident plane or field harmonics.

Let U_t(r,theta)=q_t(r theta)+s_tilde_t(r,theta), where q_t is globally entire and solves Helmholtz and s_tilde is holomorphic on C* times Q and represents a centered outgoing Helmholtz field on the real r>0 domain. Smooth dependence in these compact topologies is assumed where a parameter derivative is used. The actual common trial field in LOG has these properties. For the rank calculation below also assume U_0=q0. Define the ACTUAL residuals

    R_R(theta)=U_t(rho_R(theta),theta).               (4)

No vanishing of these residuals at t!=0 is assumed. Write A(Q) for all holomorphic functions on Q. The smaller complete harmonic space X used in LOG consists of coefficients with sum A^l |F_lm| finite for every A>0; all actual quantities in (3),(4) have the entire C³ extensions asserted there. We do not need a general extension theorem identifying A(Q) with restrictions from C³.

## 2. The first relative logarithmic velocity is nonzero

Put h_l=j_l+i y_l and t_l=h_l(b)/h_l(a). There is no real zero of h_l, since the Wronskian j_l y_l'-j_l' y_l=r^-2 is nonzero. For every l>=2, Im t_l!=0. Here is a direct radial proof sufficient for this assertion. If Im t_l=0, the real determinant j_l(b)y_l(a)-y_l(b)j_l(a) vanishes, so a nonzero real radial solution gives a Dirichlet solution w=r u of

    -w''+l(l+1)w/r²=w, w(a)=w(b)=0.

The function w_1=-r j_1(r) is positive on (a,b), solves the same equation for l=1 and vanishes simply at both ends. The identity

    integral [|w'|²+(2/r²-1)|w|²]
        = integral w_1² |(w/w_1)'|² >=0

holds first for compactly supported smooth w and then for H_0^1(a,b) by density (or by the boundary limits for a radial Dirichlet solution). Adding [l(l+1)-2]/r² gives a strictly positive quadratic form on any nonzero w when l>=2, a contradiction. This also proves d_l=j_l(b)-t_l j_l(a)!=0 for l>=2. The Wronskian follows directly from the radial equation and the displayed j_1 formulas/standard initial j_0,y_0 formulas; no numerical sign is used.

Suppose v_b/b=v_a/a. Comparing the exp(-i phi) coefficients of (1) gives

    f_b=C f_a, C=b kappa_b/(a kappa_a) in R.

Reality gives the same relation for B. The outgoing m=2 field has radial transfer B_b,l=t_l B_a,l for every l>=2. Since t_l is nonreal, (t_l-C)B_a,l=0 implies B=0 at a and b, and hence f_a=f_b=0. Now the zonal A=p+outgoing would vanish on both spheres. In its degree-two Legendre coefficient the regular plane coefficient is 5 i², nonzero; imposing the inner zero fixes its outgoing coefficient, and the outer zero would require 5 i² d_2=0. This contradicts the preceding nonresonance proof. The complete plane expansion used for this one coefficient is p=sum_l (2l+1)i^l j_l(r)P_l(mu), obtained by projecting exp(i r mu); all its other modes remain present. Therefore

    w:=v_b/b-v_a/a is not identically zero.            (5)

In particular some real mu_0 in (-1,1) has a nonzero order-one azimuthal coefficient of w. No finite approximation of the first field enters this argument.

## 3. Infinitely many intersections of the ACTUAL two complex walls

Fix such a mu_0 and c=1-mu_0²>0. The complex latitude is

    theta(z)=((z+c/z)/2,(z-c/z)/(2i),mu_0), z in C*.  (6)

Here Psi=z and Psi_-=c/z; the real latitude is |z|=sqrt(c). Let L_t(z)=(g_b-g_a)(t,theta(z)). By (2),(5) its order-one Laurent coefficient is t times a fixed nonzero coefficient plus O(t²), uniformly in this real-circle coefficient norm. Thus it is nonzero for every sufficiently small nonzero real t. By the finite-azimuth hypothesis L_t is a Laurent polynomial. Reality on the real latitude implies its coefficients satisfy c_-m=c^m conjugate(c_m). Consequently it has both a strictly positive and a strictly negative degree; it is not a one-sided polynomial with a missing pole.

Every nonconstant Laurent polynomial with both such degrees takes every complex value on C*. Indeed, multiplying L_t(z)-v by z^M, where -M is its lowest degree, yields a nonconstant polynomial with nonzero constant term and nonzero leading term; the fundamental theorem of algebra supplies a nonzero root. Apply this to each of the distinct values

    log(a/b)+2pi i n, n in Z.                        (7)

Choose one root z_n for each n. They are distinct, and (3),(7) give rho_b(theta(z_n))=rho_a(theta(z_n))!=0. These are intersections in C* times Q of the ACTUAL two logarithmic graphs at the fixed parameter t. This holds for every sufficiently small nonzero real t. The number of terms in L_t may depend on t, and no limit interchanging that number with n was used.

## 4. Complete paired holomorphic gluing and the actual residual

At every intersection, traces F_R=V(rho_R,theta) of one holomorphic V on C* times Q satisfy F_b=F_a. If a trace vanishes on the whole real sphere it vanishes on Q: use local real analytic coordinates on S² and their complexification, apply the one-variable identity theorem successively to the two coordinates, and then continue on connected Q. For connectedness, its dense open chart Psi!=0 has coordinates (mu,Psi) in C times C*, and points of the complementary divisor are limits in their smooth local charts. Thus an exact physical zero trace in this representation also vanishes on the complete complex graph. More strongly, for arbitrary traces,

    (F_b-F_a)/delta belongs to A(Q).                 (8)

Away from delta=0 the quotient is holomorphic. Near any zero, both radii are close to their common nonzero value. The identity

    V(rho_b,theta)-V(rho_a,theta)
      =delta integral_0^1 V_r(rho_a+u delta,theta)du

is valid there on a radial disc avoiding zero and proves extension across zeros of every multiplicity. These local extensions agree with the quotient wherever delta!=0, hence glue globally. Conversely, if F_a,F_b are holomorphic and (8) holds with quotient H, the function

    V(r,theta)=F_a(theta)+(r-rho_a(theta))H(theta)

is holomorphic on C* times Q and has both traces. This converse is about holomorphic interpolation only; it asserts neither Helmholtz nor outgoingness.

In particular (8) holds for the ACTUAL residual pair (4). Thus the following obstruction is not a claim that this residual fails the paired domain.

There are infinitely many independent continuous linear constraints on the paired trace space even if the input is restricted to X times X and its individual degree-one projections are zero. At N distinct points (6),(7), take F_a=0 and F_b=Psi² P(Psi), with degree(P)<N. The N values are z_n² P(z_n); the Vandermonde matrix is invertible since the z_n are distinct and nonzero. Each monomial Psi^j, j>=2, is a homogeneous harmonic polynomial of degree j, so these test functions have no degree-one component and belong to X. This proves independence of the N evaluation differences on that projected input space for arbitrary N. If the outputs themselves are projected by deleting degree one, their evaluation differences differ from zero by evaluations of a member of the three-complex-dimensional degree-one space. Quotienting the N evaluations by that at-most-three-dimensional range still leaves at least N-3 independent restrictions. Thus projecting away resonance does not supply an inverse on an open product of arbitrary high-mode data.

The same argument excludes an inverse after any fixed finite set of harmonic degrees is deleted: start the test monomials at a degree larger than all deleted degrees, and quotient the evaluations by the finite-dimensional range of the deleted functions. The rank deficiency still tends to infinity with N.

## 5. Geometry corrections in the actual paired domain

Linearize the full residual map in a common field increment dot U and real logarithmic graph increments h_a,h_b. Its exact derivative is

    dot R_R=dot U(rho_R,theta)+rho_R U_r(rho_R,theta) h_R. (9)

At a complex intersection r*, subtraction gives

    dot R_b-dot R_a=r* U_r(r*,theta)(h_b-h_a).        (10)

The actual Newton target -R has zero difference there. Hence (10) is a necessary condition on its geometry increments. There is no premise that U_r is nonzero at every intersection, and no division by it is performed.

A sufficient holomorphic-domain repair is

    h_b-h_a=delta H, H in A(Q).                     (11)

Indeed the difference of r U_r at the two radii is divisible by delta by Section 4. Consequently the difference of the two geometry terms in (9) is divisible by delta; the common-field terms already are. This places the full derivative in the same paired domain as the ACTUAL target. In particular h_a=0, h_b=delta H with H an entire real-on-S² polynomial is allowed.

There is also an exact finite update, not just its linearization:

    rho_a^new=rho_a,
    rho_b^new=rho_b exp(delta H).                    (12)

It preserves every old complex intersection, has nonzero complex radius everywhere, and remains positive and strictly nested on the real sphere for a sufficiently small real H. Its new difference is divisible by delta, since

    rho_b^new-rho_a
       =delta [1+rho_b H E(delta H)], E(z)=(exp(z)-1)/z, E(0)=1.

New complex intersections can appear; the bracket is not claimed to be a unit. If H vanishes at the two poles, their radii also remain fixed.

This repair retains the five real low-mode controls near the physical base. Let V_5=span_R{x²,xy,y²,xz,yz} on S² and let

    ell(c_x,c_y,c_z)=(Re c_x,(Im c_x+Re c_y)/2,Im c_y,Re c_z,Im c_z).

For H in V_5 the real linear map

    H -> ell(integral theta rho_b U_r(rho_b,theta) delta H dOmega) (13)

is invertible onto R^5 for all sufficiently small real t. At zero its nonzero real scalar factor is b kappa_b(b-a); the remaining map is H -> ell(integral theta Psi H). For H=alpha x²+beta xy+gamma y²+d xz+e yz the vector integral equals

    ((4pi/15)(3alpha+gamma+i beta),
     (4pi/15)(beta+i(alpha+3gamma)),
     (4pi/15)(d+i e)).                              (14)

These five coordinates have an invertible real matrix (the alpha,gamma block is [[3,1],[1,3]]). Formula (14) follows from integral x^4=4pi/5 and integral x²y²=4pi/15, with every odd monomial integrating to zero. Compact smooth dependence in (2),(4) implies continuity of the matrix (13), so its determinant remains nonzero. This proves actual rank five, not a formal claim of a full nonlinear inverse. At nonzero residual the sixth real moment need not be the same simple base hyperplane; its physical flux condition remains to be solved together with the PDE.

## 6. The additional Helmholtz constraint at a complex crossing

This section proves, rather than imports, the needed complex curved-surface version of the nodal-angle test. Near a transverse intersection of two holomorphic hypersurfaces S_a,S_b in a complex Euclidean three-fold, take local defining functions F_a,F_b with independent differentials. Put

    A=grad F_a.dot.grad F_a,
    B=grad F_a.dot.grad F_b,
    C=grad F_b.dot.grad F_b

on their intersection curve. On a connected patch assume A C (A C-B²)!=0. If a nonzero holomorphic Helmholtz solution vanishes on both hypersurfaces, then on that patch

    B²/(A C)=cos²(pi q/m)                           (15)

for some integers m>=2 and 1<=q<=m-1, constant on the patch. In particular a nonreal value at a single point excludes every such nonzero solution in a neighborhood.

Proof. Use holomorphic coordinates s=F_a,t=F_b,w along the curve. A function vanishing on s=0 and t=0 is divisible by st, by its convergent power series. Write its expansion by total transverse degree as sum_(j>=2) p_j(s,t;w). Some first p_m is not identically zero as a function of w, otherwise the solution is identically zero on the coordinate neighborhood. All coefficients of transverse degrees below m vanish identically. The terms of transverse degree m-2 in the transformed Helmholtz equation therefore give

    (A(w) partial_s²+2B(w) partial_s partial_t+C(w) partial_t²)p_m=0. (16)

Mixed derivatives in w, lower-order terms, coefficient variations in s,t and the zeroth-order Helmholtz term have larger transverse degree. At each w where p_m is nonzero, let lambda_+,lambda_- be the two distinct nonzero roots of C lambda²-2B lambda+A=0. The homogeneous solutions of (16) of degree m are exactly

    a(s-lambda_+ t)^m+b(s-lambda_- t)^m.

To justify completeness, use the invertible coordinates u=s-lambda_+t,v=s-lambda_-t; (16) is a nonzero multiple of partial_u partial_v. Its homogeneous kernel is span{u^m,v^m}. Vanishing on both s=0 and t=0 gives a+b=0 and lambda_+^m=lambda_-^m. Thus their ratio is a nontrivial mth root of unity, and

    B²/(AC)=(lambda_+/lambda_-+2+lambda_-/lambda_+)/4,

which is exactly (15). The nonzero coefficient set of p_m is open and dense on the curve patch. There are only finitely many values in (15) for this m; holomorphy and connectedness force one constant value, which extends over its exceptional zeros. This proves the assertion. The argument is local and also works in the radial complex cover: (r,theta)->r theta is a local biholomorphism when r!=0 and theta in Q, as its derivative has trivial kernel.

For the actual log walls take F_R=r-rho_R(theta). At a crossing, their Euclidean gradients are theta-grad_Q g_R. Hence the exact test is

    A=1+grad_Q g_a.dot.grad_Q g_a,
    B=1+grad_Q g_a.dot.grad_Q g_b,
    C=1+grad_Q g_b.dot.grad_Q g_b.                    (17)

All terms, including the constant 1, are retained. They cannot be replaced by real-sphere Hermitian norms. Formula (17) provides an executable test at the actual intersections from Section 3. We have NOT proved that it has a forbidden value for the frozen LOG walls.

Literature grounding, not a black-box dependency: Cao–Diao–Liu–Zou, arXiv:1902.05798, paper_id=1902.05798, Theorem 2.1, states that a Laplacian eigenfunction on an open real planar domain with two straight nodal line segments meeting at an irrational multiple of 2pi has infinite vanishing order there. Definition 1.1 specifies straight line segments. Its full reflection proof and Lemma 6.3's Bessel coefficient proof were read in local N19.txt. Straight real reflections do not apply to our curved complex hypersurfaces. Only the leading-harmonic idea is reused, with the complete transverse proof above; no claim about the original arbitrary C-infinity obstacles is inferred from the planar theorem.

## 7. Main scoped conclusion and first unproved implication

Under the explicit first-field and LOG-representation hypotheses of Section 1, every sufficiently small nonzero real parameter has infinitely many actual complex wall intersections. Common-field traces satisfy the exact global divisibility (8), and the ACTUAL complete residual satisfies it. These constraints remain infinite after deleting finitely many modes. The corrections (11),(12) respect this domain and retain actual rank-five real moment control. Exact common zero walls would additionally satisfy the complex Helmholtz condition (15),(17) wherever its nondegeneracy hypotheses hold.

This repairs the domain of the proposed deformed-wall inverse and supplies an additional PDE test; it does not construct that inverse. The first unproved implication is a small, nontrivial, globally entire-incidence/outgoing solution of the full corrected PDE and both real wall equations at a nonzero parameter, including finite resonance. In particular dot U=-U_t formally removes all traces but also removes the entire trial field and its prescribed seed/plane direction; it is not the required correction. A common field outside arbitrary obstacles need not have the global radial complex continuation assumed here. Neither an obstruction for this representation nor a local pass proves original uniqueness. Reaching the fixed coefficient-one plane remains downstream.

Reproducibility: equations (1)–(17) are exact. The only algebraic existence step is the fundamental theorem of algebra applied separately to each full finite Laurent polynomial (not a field truncation). All moment identities are exact sphere integrals. No residual or numerical cutoff is used as a theorem.
