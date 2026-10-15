# C138 full sphere-versus-inner-obstacle candidate — proof packet 002

Status: AUTHOR_CANDIDATE, requiring fresh independent native review. Packet 001 and its correct review concern a restricted algebraic-patch theorem only. They are unchanged. This proof addresses precisely T_sph and does not assert general N/CB uniqueness. RH_MODE=RETHLAS_ONLY.

## 1. Definitions and complete radial field

Fix A>0. Write j_l,y_l for the real spherical Bessel functions, h_l=j_l+i y_l, and P_l for the Legendre polynomial of degree l. Put

    a_l=(2l+1)j_l(A)/h_l(A),
    Q_l(w)=sum_(m=0)^l (l+m)!/[m!(l-m)!] (w/2)^m,
    B(t,z)=sum_(l>=0) a_l Q_l(i/t)P_l(z/t),
    V(t,z)=exp(iz)+i exp(it) B(t,z)/t,       t!=0.

All sums over l in this proof include every nonnegative integer. The real physical normalization is A=ka, t=k|x-c|, z=k(x-c) dot d and mu=z/t. The continued sphere total field equals exp(ik d dot c)V(t,z). Only this nonzero constant is removed; the physical incident coefficient stays one.

The radial equation and solutions are

    u''+(2/t)u'+[1-l(l+1)/t^2]u=0,
    j_l(t)=t^l/(2l+1)!! sum_(m>=0)
      (-1)^m t^(2m)/[2^m m! product_(r=1)^m(2l+2r+1)],          (1.1)
    h_l(t)=(-i)^(l+1)exp(it)Q_l(i/t)/t.                         (1.2)

Formula (1.1) follows by substitution. Formula (1.2) follows from h_0=-i exp(it)/t, h_1=-exp(it)(t+i)/t^2 and the recurrence h_(l+1)=(2l+1)h_l/t-h_(l-1). The Wronskian j_l y_l'-j_l' y_l=t^-2 shows h_l(A)!=0. Rodrigues' formula and l integrations by parts give the plane-wave expansion

    exp(it mu)=sum_l (2l+1)i^l j_l(t)P_l(mu).

Thus the complete sphere field is

    sum_l (2l+1)i^l [j_l(t)-j_l(A)h_l(t)/h_l(A)]P_l(mu),       (1.3)

which equals V(t,t mu), since -i^l(-i)^(l+1)=i. The complete accepted C059 proof supplies convergence with every finite derivative on compact punctured real sets, the termwise Helmholtz equation, radiation condition and uniqueness as the physical sphere response. The complex estimates below independently supply convergence and every local holomorphic derivative on the larger domain used here. No extension of a physical field through a solid, or through t=0, is asserted.

## 2. Full-mode complex growth with explicit constants

Set L_l=l(l+1) and u(A)=A h_l(A). Then u''+(1-L_l/A^2)u=0. The finite formula (1.2) makes w(A)=|u(A)|^2 an even polynomial in A^-1 with constant coefficient 1. Direct differentiation gives

    w'''+4(1-L_l/A^2)w'+4L_l w/A^3=0.

Writing w=sum_m b_m A^-2m and comparing powers yields

    b_0=1,
    b_m=(2m-1)[L_l-m(m-1)]b_(m-1)/(2m).

Consequently

    |h_l(A)|^2=sum_(m=0)^l
      (2m)!(l+m)!/[4^m(m!)^2(l-m)!] A^(-2m-2).                (2.1)

All coefficients are positive; the last is ((2l-1)!!)^2. The absolute sum in (1.1) is at most exp[A^2/(2(2l+3))]. With (-1)!!=1,

    |a_l| <= exp(A^2/6) A^(2l+1)/((2l-1)!!)^2
           <= A exp(A^2/6)(A^2)^l/(l!)^2.                     (2.2)

For complex t!=0,z, put T=|t| and M=2|z/t|+1. The Legendre recurrence proves |P_l(z/t)|<=M^l: after the initial l=0,1 cases its two terms are bounded by 2|z/t|M^l+M^(l-1)<=M^(l+1). Also

    (l+m)!/[m!(l-m)!](2T)^(-m)
       =binom(l,m)[(l+m)!/l!](2T)^(-m)
       <=binom(l,m)(l/T)^m,

so |Q_l(i/t)|<=(1+l/T)^l<=2^l[1+(l/T)^l] for l>=1. The l=0 term causes no difficulty. For x>=0,

    sum_l x^l/(l!)^2<=exp(2 sqrt(x)),
    sum_l x^l l^l/(l!)^2<=exp(e x),

where 0^0=1. The first follows by comparing with the even terms of the exponential and binom(2l,l)<=4^l; the second follows from l!>=(l/e)^l. Summing the two majorants gives

    |B(t,z)|<=K_A(T,M),
    K_A(T,M)=A exp(A^2/6)
       [exp(2 sqrt(2)A sqrt(M))+exp(2e A^2 M/T)].               (2.3)

In particular

    |V(t,z)-exp(iz)|<=exp(-Im t)K_A(T,M)/T.                    (2.4)

The same summable majorants apply uniformly on every compact subset of C* x C. Hence B and V are holomorphic there and have locally uniformly convergent holomorphic derivatives (by Cauchy's integral formula). This controls the complete nonzero tail rather than a finite truncation. For real t tending to infinity and |z/t|<=1, (2.4) gives the scattered field O_A(1/t). Taking z=0 shows that V, and hence W below, is not identically zero.

## 3. The two correlated phase equations

Work on the complex manifold M=C_mu x C*_t, with

    W(t,mu)=V(t,t mu),
    Bsharp(t,z)=sum_l conjugate(a_l) Q_l(-i/t)P_l(z/t),
    Vsharp(t,z)=exp(-iz)-i exp(-it)Bsharp(t,z)/t,
    Wsharp(t,mu)=Vsharp(t,t mu).

The word sharp denotes holomorphic conjugation of coefficients and variables: Wsharp(t,mu)=conjugate(W(conjugate(t),conjugate(mu))). It equals the complex conjugate of W on real arguments. Equation (2.3) also bounds Bsharp, with the same constants. At any common zero of W and Wsharp, putting z=t mu and g=(mu-1)t gives the exact identities

    exp(i g)=-i B(t,t mu)/t,
    exp(-i g)= i Bsharp(t,t mu)/t.                             (3.1)

No division by W, Wsharp, their derivatives or an angular coefficient is used. Both B and Bsharp are nonzero at these common zeros, and B Bsharp=t^2. Taking the larger modulus of the two equations proves

    T exp(|Im g|)<=K_A(T,2|mu|+1).                            (3.2)

Two consequences hold at every such zero. First, for |mu|<=R,

    |t|<=H_A(R):=max{1,A exp(A^2/6)
      [exp(2 sqrt(2)A sqrt(2R+1))+exp(2e A^2(2R+1))]}.          (3.3)

Indeed for T>=1 use (3.2), exp(|Im g|)>=1 and 1/T<=1; for T<1 the bound is immediate. Second set

    L=1+|log(2A)|+A^2/6+4A+4e A^2>0.

Then

    |Im((mu-1)t)|<=L(1+|mu|).                                 (3.4)

For T>=1 take logarithms in (3.2), use log(e^x+e^y)<=log 2+max(x,y), discard -log T, and use sqrt(2|mu|+1)<=sqrt(2)(1+|mu|) and 2|mu|+1<=2(1+|mu|). Bounding the maximum by the sum yields (3.4) with the displayed L. For T<1 use |Im g|<=|mu-1|T<=1+|mu|. No lower bound on |t| is part of either conclusion.

## 4. Analytic-curve facts needed for the maximum argument

An analytic set here means a locally common zero set of finitely many holomorphic functions. A curve is pure one-dimensional if every local irreducible component has complex dimension one; singularities and intersections of branches are allowed.

We record the local facts and their construction in two complex variables. Near a point p of a proper analytic zero set with a curve germ, take a nonzero holomorphic defining function f. After translation and a nonsingular linear coordinate change (u,v), choose the line u=0 so that f(0,v) is not identically zero. This is possible by taking a direction on which the first nonzero homogeneous Taylor polynomial of f is nonzero. Choose a small v-circle containing only the zero v=0 of f(0,v). For small u, f has no zeros on that circle and has a fixed finite number N of roots inside, counted with multiplicity, by the argument principle. The power sums of the roots are the holomorphic functions

    (1/(2pi i)) integral_(|v|=r) v^j f_v(u,v)/f(u,v) dv.

Newton's identities give a monic degree N polynomial with holomorphic u coefficients and precisely these roots. Remove repeated factors over the field of meromorphic u germs. On a sufficiently small punctured u-disk its distinct roots have no collisions: the finitely many poles and zeros of its coefficients, leading coefficient and discriminant have no accumulation at u=0, and after shrinking only u=0 can be exceptional. These roots form a finite covering of the punctured disk. The roots are uniformly bounded by r, and tend to 0 as u tends to 0 after the v-disk and u-disk are shrunk. Each finite monodromy cycle becomes single-valued after u=w^m. Its root v(w) is bounded holomorphic on a punctured w-disk, extends across 0, and satisfies v(0)=0. Thus the zero set of f near p has finitely many local parametrized branches

    w -> (w^m,v(w)),                                         (4.1)

up to the coordinate change, all passing through p; each map is nonconstant. The existence of a monic polynomial and the finite root description ensure these branches exhaust the local zero set. Equivalently a single cycle's polynomial product over its roots is holomorphic in u, so each branch image is an analytic germ.

For a common zero set of f and further holomorphic functions, restrict each further function to the finitely many disks (4.1). On a branch it either vanishes identically or has isolated zeros. After shrinking, a nonidentically zero restriction has no zero except possibly w=0. Therefore the common zero germ consists of a union of some of these full curve branches and possibly an isolated point. In particular a point on its one-dimensional part has a neighborhood where that part is exactly a finite union of analytic branches through it. A point outside the one-dimensional part has a neighborhood with no such branches. This proves the following facts used below without a hypothesis on a global sheet number:

* The union Z_1 of the one-dimensional components of a proper analytic subset Z of a complex surface is relatively closed and analytic, and is pure one-dimensional if nonempty.
* At each point of Z_1 there is a nonconstant holomorphic disk through the point lying in Z_1. More precisely the finitely many local branch disks exhaust its germ.
* Z_1 is locally connected: sufficiently small branch representatives through a point form a connected relative neighborhood. Connected components of Z_1 are therefore relatively open as well as closed in Z_1. Each is analytic, closed in the ambient manifold, and pure one-dimensional, because locally at any of its points it contains all the branch representatives through that point and no other local component is accumulating there.

For the last assertion one can shrink the representatives as in the preceding finite-root construction; points not on these representatives cannot accumulate at the point under consideration. Connected components are always closed in the underlying topological space, and Z_1 is closed in the ambient manifold. Hence their global closedness does not assert compactness or properness of a coordinate projection. One may instead use the usual global irreducible components, obtained by continuation of these locally finite irreducible germs; they are closed pure analytic curves. We will use a connected component, which already has all the properties needed. No irreducibility assumption is necessary for the argument below.

## 5. Disk maximum principle allowing arbitrary center ends

Let C be a closed pure one-dimensional analytic subset of M=C_mu x C*_t. Assume for every R<infinity that |t| is bounded on C over |mu|<=R. Let Omega be a bounded disk in the mu-plane and let

    K=closure in C^2 of { (mu,t) in C : mu in closure(Omega) }.

Then K is compact: mu is bounded and the stated local bound bounds t. Every point of K with t!=0 belongs to C by relative closedness in M. Thus the only added points are at t=0. No analytic structure is required on that added set.

Suppose F is holomorphic on an ambient open neighborhood of C over closure(Omega), extends continuously to K, and is zero on K intersect {t=0}. Suppose |F|<=b on C over boundary(Omega), where b>=0. Then |F|<=b on C over Omega.

Proof. If |F(p)|>b, choose b'>b with 0<b'<|F(p)|. Let N be a finite upper bound for |mu|^2+|t|^2 on K. Choose epsilon>0 so small that epsilon N<log(|F(p)|/b'). On K set log|F|=-infinity where F=0, including all added center points. Continuity of F makes

    Phi=log|F|+epsilon(|mu|^2+|t|^2)

upper semicontinuous with these extended values. It attains a finite maximum on compact K because it has a finite value at p. At every base-boundary point with F!=0 its value is at most log b'+epsilon N<log|F(p)|<=Phi(p). At a center point, or a zero of F, it is minus infinity. Thus a maximizing point p_* has mu strictly inside Omega, t!=0 and F!=0. Relative closedness places p_* in C, so it has a nonconstant local branch disk as in Section 4, lying over Omega after restriction.

Pull back Phi to that disk. Near its origin the nonvanishing holomorphic F makes log|F| harmonic. The remaining term is epsilon times the squared Euclidean norm of the holomorphic branch. Its Laplacian equals 4epsilon times the sum of the squared moduli of the coordinate derivatives; this is nonnegative and is not identically zero because the branch is nonconstant. The pullback is subharmonic with a local maximum, which would make it constant. Its nonzero Laplacian contradicts that conclusion. This proves the comparison principle.

All possible boundary limits have been included: a point over the base circle, a center point with t=0 (possibly also over that circle), or a nonzero point of C over the interior. A sequence cannot escape to infinite t over this disk. The comparison does not follow a connected piece of a disk preimage to a boundary, assume finite covering degree, or extend the field across t=0. It uses only a local branch at the attained nonzero maximum.

## 6. A strip estimate forces a uniform radius bound

Let C be as in Section 5 and suppose additionally that

    |Im((mu-1)t)|<=L(1+|mu|) on C                              (6.1)

for a fixed finite L>0. For the disk |mu-1|<R put L_R=L(R+2), g=(mu-1)t and

    h_R=tanh(pi g/(8L_R)),
    F_R=h_R/(mu-1),
    F_R(1,t)=pi t/(8L_R).                                    (6.2)

The last value removes the apparent singularity. Indeed F_R=t psi_R((mu-1)t), where psi_R is holomorphic near 0 with value pi/(8L_R). On C over the closed disk, (6.1) gives |Im g|<=L_R; hence the argument of tanh has imaginary part of modulus at most pi/8. There are no tanh poles in a neighborhood of these points. Also |tanh(x+iy)|<=1 for real x and |y|<=pi/8, as follows from

    |tanh(x+iy)|^2=(sinh(x)^2+sin(y)^2)/(sinh(x)^2+cos(y)^2).

Thus F_R is holomorphic on a neighborhood of the relevant nonzero curve set and has |F_R|<=1/R over the base circle. At added t=0 points, g tends to zero and F_R=t psi_R(g) tends to zero, uniformly on this bounded disk, including at mu=1. It extends continuously by zero there. Section 5 gives

    |F_R|<=1/R throughout C over |mu-1|<R.                    (6.3)

Fix a point of C and let R tend to infinity. For mu!=1 multiply (6.3) by |mu-1|, use tanh(w)=w+O(w^3) at w=0 and L_R=L(R+2), and then cancel |mu-1|. For mu=1 use the removable value in (6.2) directly. In either case

    |t|<=8L/pi on all of C.                                  (6.4)

This is a global bound despite arbitrary branching or infinitely many sheets. Center ends were handled by the zero limit of F_R, not excluded by an assumption.

## 7. The fiber envelope and common-curve rigidity

Assume C is also nonempty and connected. Define on the whole mu-plane

    r(mu)=sup({ |t| : (mu,t) in C } union {0}),
    u(mu)=log r(mu), with log 0=-infinity.                     (7.1)

Whenever r(mu)>0 the supremum is attained. A maximizing sequence lies in a bounded t-disk by (6.4), and a subsequence has a nonzero limit of modulus r(mu); closedness in M puts it in C. The function r is upper semicontinuous: for any mu_n->mu_0 with positive limsup r(mu_n), choose a subsequence converging to that limsup and almost-maximizing fiber points. A nonzero convergent subsequence of their t coordinates belongs to C over mu_0, so the limsup is at most r(mu_0). A zero limsup is automatic. This also proves that at an empty fiber r tends to zero. Consequently u is upper semicontinuous in the extended sense, including its value -infinity at empty fibers. It is bounded above by log(8L/pi), and is not identically -infinity since C is nonempty.

We prove the harmonic comparison property with care about boundary regularity. Let Omega be a disk and first suppose h is real harmonic on a neighborhood of its closed disk and u<=h on its boundary. On a slightly larger disk choose a harmonic conjugate, so H is holomorphic there and Re H=h. Apply Section 5 to

    F(mu,t)=t exp(-H(mu)).

It is holomorphic near the closed-disk part of C, continuous on K and zero at every added center point. At a base-boundary point its modulus is at most exp(u(mu)-h(mu))<=1. Therefore |t|<=exp(h(mu)) inside; taking the supremum over each fiber gives u<=h there, including empty fibers.

Now let h only be harmonic on Omega and continuous on its closure. If mu_0 is the center, set h_s(mu)=h(mu_0+s(mu-mu_0)) for 0<s<1. It is harmonic on a neighborhood of the closed original disk. Uniform continuity of h on that closed disk gives delta_s=sup_closed(Omega)|h_s-h|->0 as s tends to 1. The function h_s+delta_s majorizes h, hence u, on the original boundary. The preceding comparison gives u<=h_s+delta_s inside. Taking s to 1 gives u<=h. This proves the full disk harmonic-comparison property, without assuming any projection is proper.

For clarity, the standard subharmonic comparison characterization applies to an upper-semicontinuous, locally upper-bounded function with values in [-infinity,infinity), not identically -infinity on the connected plane. One can see its mean inequality directly here: on any boundary circle approximate the upper-semicontinuous boundary values u from above by decreasing continuous functions, take their Poisson harmonic extensions, and apply the just-proved comparison. At the center, monotone convergence gives u(center)<=the boundary mean. For this approximation, truncate below first and use continuous decreasing majorants of a bounded upper-semicontinuous function on the compact circle; a diagonal sequence also handles -infinity values. If a boundary mean were -infinity, the same comparison gives the corresponding inequality. This is the usual sub-mean characterization; a nonidentically -infinity function satisfying it is locally integrable and subharmonic. Thus u is subharmonic on C.

A subharmonic function bounded above on the entire complex plane is constant. Here is the precise elementary Liouville argument. Its distributional Laplacian is a nonnegative measure. If this measure had positive mass in some fixed disk, the Jensen/Riesz circle-mean formula about an interior point where u is finite would force its means on growing circles to increase by at least a positive multiple of log R, contradicting the uniform upper bound. Hence its Laplacian is zero. The distributional harmonic representative is a harmonic function; the sub-mean property and upper semicontinuity identify u with this representative. A harmonic function bounded above on the plane is constant, for instance by applying the holomorphic Liouville theorem to the exponential of an entire holomorphic function whose real part is that harmonic function. Since u is finite somewhere, its constant value is finite. Let r_0=exp(u)>0.

Choose an attained fiber maximum, say (mu_*,t_*) in C with |t_*|=r_0. The coordinate t has global modulus at most r_0 on C. On every local branch through that point its holomorphic pullback attains its maximum, hence is constant equal to t_*. The set E={p in C:t(p)=t_*} is closed and is also relatively open: at each of its points the same maximum argument applies to all of the finitely many local branches, which exhaust a relative neighborhood. It is nonempty, so connectedness of C gives E=C. We have proved:

**Common-curve rigidity lemma.** A nonempty closed connected pure one-dimensional analytic subset C of C_mu x C*_t satisfying local boundedness of t over bounded mu disks and (6.1) has constant t.

No finite global sheet number, proper coordinate projection, meromorphic radius graph or analytic extension at a center end is in the lemma's hypotheses or proof.

## 8. Application to the actual simultaneous zero set

Let Z={W=Wsharp=0} in M. It is closed analytic. Since W is not identically zero on the connected manifold M (Section 2), it has no two-dimensional component; its local dimensions are at most one. If a nonconstant holomorphic common-zero germ is present, the one-dimensional part Z_1 is nonempty. Section 4 gives a closed connected pure one-dimensional analytic component C containing the germ (or its representative after restriction). More explicitly, the connected component of Z_1 meeting that germ contains its connected representative; closedness and purity follow from the locally finite branch construction, and are not inferred from proper projection.

Every point of C obeys (3.3) and (3.4), since both equations vanish there. Sections 5-7 therefore make t constant on C. If the initial germ passes through real t=b>0, the constant is b. A nonconstant branch in the slice t=b must have nonconstant mu, so by the open mapping theorem its mu image contains an open subset. The entire function mu -> W(b,mu) vanishes there, hence vanishes identically. The corresponding entire V(b,z) is identically zero as well. This last one-variable propagation does not need every point of the whole slice to be assigned to C.

## 9. The only positive constant zero radius is A

We give the all-degree test, also present in the complete accepted C059 proof. At each fixed real s>0,

    j_l(s)=s^l/(2l+1)!! [1+O_s(1/l)],
    y_l(s)=-(2l-1)!! s^(-l-1)[1+O_s(1/l)].                    (9.1)

For j_l this follows from (1.1), whose remainder after 1 has absolute value at most exp[s^2/(2(2l+3))]-1. For y_l the exact singular Frobenius series is

    y_l(s)=-(2l-1)!! s^(-l-1)
      sum_(m>=0) (-1)^m(s^2/4)^m/[m!(1/2-l)_m].                (9.2)

It follows from the radial equation and the initial l=0,1 solutions. For 1<=m<=floor(l/2), the absolute rising product is at least (l/2)^m, giving O_s(1/l). For m>floor(l/2), every half-integer factor has modulus at least 1/2, so the tail is bounded by sum_(m>floor(l/2))(s^2/2)^m/m!=o_s(1/l). This proves (9.1), including the infinite tail. It also shows j_l(s)/y_l(s) tends to zero. For fixed A,b>0 and all sufficiently large l the ratios below are nonzero, and

    [j_l(A)/h_l(A)]/[j_l(b)/h_l(b)]
      =(A/b)^(2l+1)[1+O_(A,b)(1/l)].                          (9.3)

If b!=A its modulus tends to infinity or zero. The lth Legendre coefficient of W(b,mu) is

    (2l+1)i^l h_l(b)[j_l(b)/h_l(b)-j_l(A)/h_l(A)],              (9.4)

which cannot vanish for all large l. Uniform convergence on mu in [-1,1] and Legendre orthogonality therefore exclude W(b,mu) identically zero. At b=A it is identically zero by the sphere boundary condition. Thus Section 8 forces b=A whenever its initial common-zero germ has positive real radius.

## 10. Equal far fields imply the entire-wall zero trace and symmetry

Let k>0, d in S^2, a>0, c in R^3 be arbitrary. Let D be a bounded C-infinity sound-soft obstacle in the specified CB class, with connected own exterior G_D=R^3 minus closure(D), c in D and closure(D) compactly contained in B_a(c). Assume the complete complex far fields of D and B_a(c), for precisely exp(ik d dot x), are equal.

Their outgoing scattered-field difference has zero far field. The exterior outgoing spherical-harmonic expansion, whose leading coefficients are the far-field coefficients, and orthogonality show that it vanishes outside an enclosing ball. This is the usual Rellich conclusion in this setting. The continued sphere field and the physical field of D both solve Helmholtz on all of G_D, since its excluded solid contains c. Their difference is analytic there, vanishes on an exterior open set and hence vanishes on connected G_D. Smooth boundary traces give U_B=0 on every component of boundary(D). No point inside D was used for comparing these physical fields. U_B elsewhere denotes only the specified mathematical punctured-space continuation.

Let X(x)=d cross (x-c), nu be the unit normal from D into G_D, and q=partial_nu U_B. The smooth zero boundary trace gives grad U_B=q nu. The full sphere series is axisymmetric, so XU_B=0 and on every boundary component

    0=q (X dot nu).                                           (10.1)

The function q cannot vanish on a nonempty open boundary patch. Otherwise both Cauchy data vanish there. On a small ball meeting only that smooth patch, extend the restriction of U_B on one side by zero to the other. Green's formula, with both interface terms zero, shows that this extension solves Helmholtz distributionally. Interior elliptic regularity makes it smooth. Its lift w(x)exp(ks) is harmonic in one additional real variable and therefore real analytic. The extension vanishes on one side, so vanishes throughout this local ball. Unique continuation of the analytic U_B in connected punctured R^3 makes U_B identically zero there. That contradicts its incident plane plus O(1/r) scattered field on rays at infinity. Thus q!=0 is dense on every boundary component. Continuity in (10.1) now gives X dot nu=0 everywhere, including q zeros; on the rotation axis X itself is zero.

The smooth vector field X is tangent to the compact boundary, so its intrinsic flow is complete and coincides, by uniqueness for the ambient ODE, with rotations about c+R d. All these rotations preserve the entire boundary. An orbit starting away from the boundary cannot meet it, since inverse rotation would then put its starting point on the boundary. Membership in the open set D is consequently constant along each orbit. Thus D is axisymmetric. This is an entire-wall conclusion, with all components and critical points retained. It does not assert a radial graph or star-shapedness.

## 11. A smooth wall supplies the actual complex common-zero germ

Select an off-axis boundary point at which q!=0. Such a point exists: a nonempty smooth two-dimensional boundary patch cannot be contained in a line, and q!=0 is dense. Work in dimensionless cylindrical coordinates (rho,z,phi) about c and axis d. Tangency of X means the nonzero azimuthal direction is in the tangent plane. The meridian half-plane through the selected point meets the surface transversely. Their intersection is a smooth regular meridian arc, and the full rotational invariance identifies the boundary locally with its rotations. No assertion at an axis endpoint is needed to select this off-axis patch; the preceding symmetry proof already included those endpoints.

Let u(rho,z)=exp(-ik d dot c)U_B on that half-plane, where rho>0. It is complex real analytic by Section 2 and t=sqrt(rho^2+z^2)>0. Its meridian gradient is a nonzero complex scalar times the real meridian normal, since q!=0 and nu has no azimuthal component. Choose a constant phase theta so that the real analytic scalar function f=Re(exp(-i theta)u) has nonzero meridian gradient at the point. The real analytic implicit function theorem makes {f=0} near this point a regular real analytic curve. The smooth wall arc is contained in it and is itself regular of the same dimension, hence is a relatively open subarc after restriction. For example, projecting onto a nonzero tangent coordinate makes each curve a graph, so containment forces equality of the two graph functions on an interval. This proves local analyticity of this particular wall arc from the field; it is not an initial hypothesis on D.

Parametrize this analytic zero arc by a nonconstant real analytic parameter s. The map

    (rho,z) -> (t,mu)=(sqrt(rho^2+z^2), z/sqrt(rho^2+z^2))

is a local real analytic diffeomorphism at rho>0: its Jacobian is rho/t^2, which is nonzero. Both component functions therefore extend holomorphically in s to a small complex disk, with t!=0 and nonconstant image. On the real interval, W(t(s),mu(s))=0; also Wsharp=0 because it is the complex conjugate there. The one-variable identity theorem gives both zero identities on the entire small complex disk. This is the nonconstant common-zero germ required in Section 8. It does not require mu to be a local parameter, t to be a function of mu, simplicity of a radial zero, or any assumption about other zeros of the field.

Its original real radius b satisfies 0<b<A: c lies in the interior of D and the selected boundary is strictly within B_a(c). Sections 8-9 instead give b=A. This contradiction proves the target assertion.

## 12. Scope, reproducibility and review boundary

The new carrying argument is Sections 3-8: both phases provide the bounds, the strict subharmonic disk comparison suppresses arbitrary center-end escape of its comparison functions, tanh gives a uniform radius bound, and the fiber envelope forces the connected common curve to have constant radius. It uses the actual fixed plane-wave coefficients in all degrees and preserves the outgoing exponential. It permits branching, infinitely many global sheets and accumulation at t=0 over bounded mu. The field itself is never extended there.

Every analytic-curve, maximum, boundary-limit and envelope step used by the proof has been stated above. The foundational one-variable, subharmonic and elliptic facts are listed with exact scope in the accompanying dependencies packet. No numerical claim, float search, finite-tail approximation, modal-current sign hypothesis, properness assumption or helper calibration is a premise. Packet 001's accepted algebraic restriction is not silently promoted; this separate argument requires separate actual review.

Reproduction consists of checking (1.1)-(2.4), the two equations (3.1), the local branch construction, the compact maximum argument with its t=0 limits, (6.2)-(6.4), the extended-value envelope comparison, and the physical germ chain (10.1)-Section 11. The first pending validation at freeze is the independent audit of that complete chain, particularly Sections 4-7. No author verification call is made. Even a correct T_sph review would not establish general N/CB uniqueness, a Lean theorem, or a final nonauthor project adjudication.

# theorem T_sph

## Mathematical statement

For every k>0, d in S^2, a>0 and c in R^3, and every bounded C-infinity admissible CB sound-soft obstacle D with connected own exterior, c in D and closure(D) compactly contained in B_a(c), the complete complex far fields of D and B_a(c) for the same coefficient-one incident plane exp(ik d dot x) are unequal. No star-shapedness, convexity, analyticity, low-frequency, spectral simplicity, near-sphere or radial-graph hypothesis is imposed.

## proof

Assuming equality, Sections 10-11 construct a nonconstant common-zero germ of the exact W,Wsharp at a real radius b strictly between 0 and A=ka. Sections 2-3 and 4-8 force its radius to be constant; Section 9 forces that constant to be A. This contradicts b<A. The contradiction establishes precisely the mathematical statement above, subject to the fresh independent review of this candidate.

## statement

The following is the original complete input text, reproduced verbatim for task binding. Its operational Git/Horizon provisions are superseded for this native author lane by the outer coordinator's subsequent explicit native no-Git/no-Horizon dispatch restrictions; the mathematical T_sph statement is unchanged.

执行一次新的 Rethlas C138 非微扰困难研究。先把本条完整指令
保存为本轮 TASK.md，上传私有仓库
ddd99-debug/single-far-field-root 的独立 author/* 分支，
固定提交并远端回读。网页侧没有声称已上传。
检查C138是否已存在，避免覆盖、回滚和重复启动。

前件：
C137最终99e34bc1c748dda09f0130ed9220dc87be4813da；
数学包2dfff15a748aa5edb03ecf25a8441615b9790d42。

读取数学包中
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_137/activations/20261015T031630Z/publication/archives/final_001/files/math/
下的FINAL_RESULT.md、STATEMENT_PACKET_002.md、
DEPENDENCIES_PACKET_002.md、ACCEPTANCE.json及RESULT_INDEX.md；
只对实际使用的前件读取完整证明，不重复验收C137。

唯一主目标T_sph：
固定任意k>0、d∈S²、a>0、c∈R³和原p=e^(ikd·x)，
证明球B_a(c)与任何满足c∈D、closure(D) compactly contained
in B_a(c)的合法CB内障碍D，不具有相同完整复远场。
D不假设共焦、近球、星形、凸、解析、低频或简单谱。
这是一般N中的非微扰子类，不是一般N/CB的等价替代。

复用并核对旧C059的完整球响应与去中心解析延拓：
ref=e033c81f139f572fd8e09969dd8c5fcd89bba31f；
目录
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/。
读取S.md、P.md、必要时P_BODY.md及真实接受/依赖记录。
旧结果只排除不同同心球整迹，未排除任意非同心整壁。

令r=|x-c|、mu=(x-c)·d/r，完整球总场为
U_a=e^(ikd·c) Σ_l≥0 (2l+1)i^l
[j_l(kr)-j_l(ka)h_l^(1)(kr)/h_l^(1)(ka)]P_l(mu)。
保留全级数、所有出射项及导数尾控制。
同远场时，Rellich及G_D内唯一延拓给U_D=U_a，
因此U_a必须在整张内壁为零。
c∈D保证所用延拓区域不含中心奇点，不删除这一前提。

先核对几何约化：
U_a绕d轴不变，在假想零壁上
0=X_dU_a=q(X_d,vec·nu)。
q不在任何开壁片恒零，故旋转场处处切于完整壁，
内壁轴对称。保留临界点、轴端点和非径向图；
不能进一步假设壁是球、星形或零模简单。

真正主攻：
利用这一指定全模态场的径向系数及角相位相关性，
排除0<r<a中的共同实零集合产生包围c的完整闭壁。
可研究共同解析因子、完整闭合零曲线，或独立的非零配对。
不把级数重建、轴对称约化、同心迹非零、定性开放性
或一般光学恒等式计作新增排除。
不预设点点非零、所有零点横截；孤立零点不是反例。
不把有权轴对称方程当作二维无权Helmholtz，不改入射。

使用简化Rethlas证明—原生独立验证—修补循环。
最多三个活动模型角色，包含ops、helper、verifier和Horizon；
最多一个原生核验在途。
新承重定理冻结且本机权限实际允许时，可调用已有
Archon Horizon；不升级重装，不用隐藏假设形式化困难目标。

本轮最多四小时，从首次处理本授权、上传准备或阅读之前
登记唯一T0。约90分钟合流具体公式和首缺口；
没有定理不默认停机，继续处理有依据的具体难点。
约180分钟优先冻结成熟对象；240分钟停止全部模型活动。
同轮已活动则继承时钟；旧Goal、Pharos和旧定时任务不恢复。
遵守真实额度、权限和更早硬限制，不以耗尽额度为目标。

实质成果和终场增量上传GitHub，给固定证明、依赖、
真实审查状态、全索引、哈希及远端回读，不只给本机路径。
保护main、C064、canonical/control、原分叉、PR91和旧冻结包。
截止后仅非模型工具处理已有字节，不自动开启C139。

先给真实启动回执和任务固定链接，再开始本轮推导。
