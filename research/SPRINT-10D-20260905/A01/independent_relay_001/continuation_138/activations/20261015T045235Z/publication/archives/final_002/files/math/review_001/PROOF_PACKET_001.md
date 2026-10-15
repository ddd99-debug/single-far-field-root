# C138 restricted algebraic-patch theorem — proof packet 001

Status at freeze: AUTHOR_CANDIDATE. The exact statement is STATEMENT_PACKET_001.md. This proof does not resolve arbitrary smooth T_sph. All estimates apply to the full coefficient-one sphere field, including every outgoing mode. Dependencies and source bindings are listed separately in DEPENDENCIES_PACKET_001.md.

## 1. Radial normalization and the complete field

Write h_l=j_l+i y_l. The radial equation is

    u''+(2/t)u'+[1-l(l+1)/t^2]u=0.

The regular solution and the finite outgoing solution are

    j_l(t)=t^l/(2l+1)!! sum_(m>=0)
      (-1)^m t^(2m)/[2^m m! product_(r=1)^m(2l+2r+1)],            (1)

    h_l(t)=(-i)^(l+1) exp(it) Q_l(i/t)/t.                         (2)

The exact Wronskian j_l y_l'-j_l' y_l=t^-2 implies h_l(A)!=0 for every real A>0. Formula (1) follows by substitution in the radial equation, and (2) follows from h_0=-i exp(it)/t, h_1=-exp(it)(t+i)/t^2 and h_(l+1)=(2l+1)h_l/t-h_(l-1). The plane-wave identity is

    exp(it mu)=sum_(l>=0)(2l+1)i^l j_l(t)P_l(mu).                  (3)

For example, Rodrigues' formula, l integrations by parts and (1) give its Legendre coefficients; the factorial bound in (1) gives uniform convergence on bounded real t intervals. Consequently the whole-boundary-zero outgoing sphere field is

    exp(it mu)-sum_l (2l+1)i^l [j_l(A)/h_l(A)] h_l(t)P_l(mu).     (4)

The accepted C059 complete proof supplies the termwise PDE, radiation condition, uniqueness of (4) as the physical sphere field, and convergence with every finite derivative on compact punctured real sets. It also supplies the direct estimates behind these assertions, rather than merely a verdict. With z=t mu, equations (2) and (4) give precisely V_A in the statement: -i^l(-i)^(l+1)=i. Translation restores exp(ik d dot c), so the original incident coefficient remains one.

## 2. An all-degree bound with explicit constants

For real A>0 put L=l(l+1) and u(A)=A h_l(A). Then u''+(1-L/A^2)u=0. The finite formula (2) shows that w=|u|^2 is an even polynomial in A^-1 with constant coefficient 1. Its equation is

    w'''+4(1-L/A^2)w'+4L w/A^3=0.

If w=sum_m b_m A^-2m, comparison of coefficients gives

    b_0=1,
    b_m=[(2m-1)(L-m(m-1))/(2m)] b_(m-1).

Therefore, as an exact finite identity,

    |h_l(A)|^2=sum_(m=0)^l
       [(2m)!(l+m)!/(4^m(m!)^2(l-m)!)] A^(-2m-2).                (5)

All these coefficients are positive, and the top coefficient is ((2l-1)!!)^2. In particular

    |h_l(A)| >= (2l-1)!! A^(-l-1).

The absolute sum in (1) is bounded by exp[A^2/(2(2l+3))]. Hence, for all l>=0,

    |a_l(A)| <= exp(A^2/6) A^(2l+1)/((2l-1)!!)^2
             <= A exp(A^2/6) (A^2)^l/(l!)^2.                    (6)

The convention is (-1)!!=1. The last inequality uses 2j-1>=j for every j>=1. Thus (6) includes low modes and all nonzero high modes; it is not a cutoff estimate.

Let t!=0 and z be complex, T=|t|, M=2|z/t|+1. The Legendre recurrence gives

    |P_l(z/t)|<=M^l.                                           (7)

Indeed P_0=1, |P_1|<=M and the recurrence is bounded by 2|z/t|M^l+M^(l-1)<=M^(l+1). For Q_l, rewriting its mth coefficient gives

    [(l+m)!/(m!(l-m)!)](2T)^(-m)
       =binom(l,m)[(l+m)!/l!](2T)^(-m)
       <=binom(l,m)(l/T)^m.

Therefore |Q_l(i/t)|<=(1+l/T)^l. For l>=1 this is at most 2^l[1+(l/T)^l]; treating l=0 separately only makes the following bound looser. The elementary inequalities

    sum_l x^l/(l!)^2<=exp(2 sqrt(x)),
    sum_l x^l l^l/(l!)^2<=exp(e x),  x>=0,

follow respectively from binom(2l,l)<=4^l and l!>=(l/e)^l (with the l=0 term set to 1). Applying them to (6)-(7) proves that the scattered part s_A=V_A-exp(iz) obeys

    |s_A(t,z)| <= [A exp(A^2/6-Im(t))/T]
       {exp(2 sqrt(2) A sqrt(M))+exp(2 e A^2 M/T)}.              (8)

On every compact subset of C* x C these same summable majorants apply uniformly. Thus the full series is holomorphic there, with locally uniform holomorphic derivatives. No angular mode or infinite tail is omitted. Along real rays with |z/t|<=1, (8) also gives s_A=O_A(1/t), so V_A is not identically zero.

## 3. Meromorphic escape is impossible for a zero branch

Suppose t(w),z(w) are meromorphic near w=0 and t has a pole there. We prove that V_A(t(w),z(w)) cannot be identically zero on a punctured disk.

Let m>0 be the pole order of t, and let n be the pole order of z if it has a pole, otherwise n=0. Divide (8) by |exp(iz)|:

    |s_A/exp(iz)| <= [A exp(A^2/6+Im(z-t))/T]
       {exp(2 sqrt(2) A sqrt(M))+exp(2 e A^2 M/T)}.              (9)

If z-t has a pole, choose a fixed ray w=r exp(i theta) along which its leading Laurent coefficient has strictly negative imaginary part. If n>m, that negative term has order r^-n. The positive exponents on the right of (9) have orders at most

    sqrt(M)=O(1+r^(-(n-m)/2)),
    M/T=O(r^m+r^(-(n-2m))).

Both are lower than r^-n. If n<=m, M is bounded and M/T tends to zero. Any pole that remains in z-t, including one of lower order after cancellation, therefore still dominates these bounded terms along the chosen ray. In both cases (9) tends to zero.

If z-t has no pole, it is bounded, z/t tends to 1, M is bounded, and 1/T tends to zero; again (9) tends to zero. Identical vanishing of V_A would instead give s_A/exp(iz)=-1 everywhere. This contradiction proves the escape assertion. Both the outgoing exponential exp(it) and the incoming exp(iz) were retained in (9).

## 4. Elementary algebraic continuation to such an escape

We first establish the needed finite-cover fact without importing a compact-normalization theorem. Let Q(t,z) be irreducible over C, and let a holomorphic zero germ of V_A be contained in Q=0 at a point where t!=0. Suppose t is nonconstant on this algebraic component.

Then Q has positive degree d in z: if it had degree zero in z, irreducibility over C would make it a constant multiple of t-b. Write Q=sum_(j=0)^d q_j(t)z^j, with q_d nonzero. Irreducibility and characteristic zero imply that Q and Q_z are relatively prime over C(t); the Euclidean algorithm, after clearing denominators, gives a nonzero polynomial in t that vanishes at every finite multiple-root exceptional value. Let E be its finite zero set together with the zeros of q_d and t=0. Away from E the d distinct roots are locally holomorphic by the implicit function theorem. These roots form a finite unramified covering of C minus E: on any compact base path they remain bounded by the polynomial root bound below and cannot collide, so local continuation extends along the path.

Start at a point of the zero germ outside E and continue its sheet along a path to |t|>R, with all E inside |t|<R. The holomorphic identity V_A=0 continues on that sheet by the one-variable identity theorem. Monodromy of the finite root set around |t|=R is a permutation. The chosen sheet lies in a cycle of some length m>=1. The substitution t=w^-m kills this sheet's monodromy; consequently its root z(w) is single-valued holomorphic on a sufficiently small punctured disk. The identity V_A(w^-m,z(w))=0 holds throughout that disk by the same analytic continuation.

For completeness, every root of Q at a point q_d(t)!=0 satisfies

    |z|<=1+max_(j<d)|q_j(t)/q_d(t)|.                            (10)

If |z| exceeded this bound, the sum of all lower-degree terms would have modulus strictly less than |z|^d after division by q_d, which is impossible at a root. For large |t| the right side is bounded by C(1+|t|^N) for some finite N, since all q_j are polynomials and the leading term of q_d bounds its modulus below uniformly outside a large disk. Thus |z(w)|<=C'|w|^-N' for some integer N'. The bounded holomorphic function w^N' z(w) extends across zero by the removable-singularity theorem. Hence z(w) is meromorphic there, while t=w^-m has a pole. Section 3 rules out the continued zero identity.

It follows that every irreducible algebraic component carrying a zero germ has constant t. No assertion about an arbitrary transcendental analytic curve is contained in this fact.

## 5. A smooth algebraic meridian arc supplies the zero germ

Let gamma be an arc in the statement, and suppose first that a subarc lies where t!=A. The real change of coordinates

    (rho,z) -> (t,z),  t=sqrt(rho^2+z^2),

is a local analytic diffeomorphism for rho>0, since partial t/partial rho=rho/t>0. It takes the arc to a smooth regular arc in the real (t,z) plane, with t>0.

There is a nonzero polynomial in (t,z) that vanishes on its image. Explicitly write the given polynomial as

    P(rho,z)=E(rho^2,z)+rho O(rho^2,z)

and use

    Q_0(t,z)=E(t^2-z^2,z)^2-(t^2-z^2)O(t^2-z^2,z)^2.            (11)

This polynomial is nonzero. Indeed substitution s=t^2-z^2 is injective on C[s,z]; and t^2-z^2=(t-z)(t+z) is not a square in C(t,z), since its distinct linear factors have odd valuations. Thus equality of the two squares in (11) would force E=O=0 and P=0. Equation (11) vanishes on the image arc.

Factor Q_0 into finitely many irreducible polynomials over C. Some factor vanishes on an open subarc: the inverse images of their zero sets are closed and form a finite cover of an interval; finitely many closed sets with empty interior cannot cover an interval. Call this factor Q.

If Q is nonconstant in t on its component, choose a point of this subarc with t outside the finite exceptional set E in Section 4. Such a point exists: otherwise the continuous t coordinate on a connected subarc would be constant, while z varies on an interval, forcing Q to be divisible by t-b and hence to be that constant-t component. At the chosen point Q_z!=0. Its local root z=z(t) is holomorphic, and the smooth real arc lies on it with a nontrivial interval of real t values. The field V_A(t,z(t)) vanishes on those values, so the one-variable identity theorem gives a holomorphic zero germ. Section 4 excludes it.

Therefore the component is t=b for some b>0. The arc's z coordinate contains an interval, and V_A(b,z) is entire in z by Section 2. Its zero trace on that interval implies V_A(b,z)=0 for every complex z. In particular the whole concentric real sphere t=b has zero trace.

## 6. The constant-radius exception is exactly the original sphere

At b=A equation (4) vanishes on the full sphere, as it must. For b!=A we reproduce the large-degree test from the complete C059 proof. At fixed positive t,

    j_l(t)=t^l/(2l+1)!! [1+O_t(1/l)],
    y_l(t)=-(2l-1)!! t^(-l-1)[1+O_t(1/l)].                      (12)

The first estimate follows directly from (1), since the absolute remainder after 1 is at most exp[t^2/(2(2l+3))]-1. For the second, the singular Frobenius series is

    y_l(t)=-(2l-1)!! t^(-l-1)
       sum_(m>=0) (-1)^m(t^2/4)^m/[m!(1/2-l)_m].                (13)

It is verified by the radial equation and the initial l=0,1 solutions. For 1<=m<=floor(l/2), the absolute rising product is at least (l/2)^m, giving an O_t(1/l) remainder. Every half-integer factor has modulus at least 1/2, so the remaining tail is bounded by sum_(m>floor(l/2))(t^2/2)^m/m!=o_t(1/l). This proves (12) with every tail retained.

For all sufficiently large l the two j_l/h_l ratios at A and b are nonzero, and

    [j_l(A)/h_l(A)]/[j_l(b)/h_l(b)]
       =(A/b)^(2l+1)[1+O_(A,b)(1/l)].                          (14)

Its modulus tends to infinity or zero if A!=b. Thus the lth Legendre coefficient of the total trace,

    (2l+1)i^l h_l(b)[j_l(b)/h_l(b)-j_l(A)/h_l(A)],               (15)

cannot vanish for all large l. Uniform convergence on the real sphere and Legendre orthogonality show that the whole trace cannot vanish. This contradicts Section 5 whenever b!=A.

If any point of the original arc had t!=A, continuity would have supplied the subarc used in Section 5 and the contradiction just obtained. Hence every point of the arc has t=A. This proves the restricted theorem, including its open-patch formulation.

## 7. Physical comparison and entire-wall axisymmetry

Assume for contradiction equal complete complex far fields for D and B_a(c) under the stated original plane. Their outgoing scattered fields agree outside an enclosing ball: the zero far-field difference has zero outgoing spherical coefficients by spherical-harmonic expansion and orthogonality. The continued sphere field and the physical field of D solve Helmholtz throughout G_D=R^3 minus closure(D), because c is in D. Their difference is real analytic and vanishes on an exterior open set, hence is zero on connected G_D. Smooth traces imply U_B=0 on every component of boundary(D). This comparison takes place only in G_D. The explicit continued sphere formula is not called a physical field through a solid.

Let X(x)=d cross (x-c), let nu point from D into G_D, and let q=partial_nu U_B. The zero boundary trace gives grad U_B=q nu. Axisymmetry of the complete sphere series gives XU_B=0; hence on the entire boundary

    q (X dot nu)=0.                                            (16)

The continuous q cannot vanish on an open boundary patch. If it did, both Cauchy traces would be zero there. Restrict U_B to one side of a smaller smooth patch and extend by zero to the other. Green's formula shows that this extension solves Helmholtz distributionally, since both interface terms vanish. Interior elliptic regularity makes it smooth, and the harmonic lift w(x)exp(ks) makes it real analytic. It vanishes on one side, hence on the whole local neighborhood. Unique continuation in connected punctured space would make U_B identically zero, contradicting its incident plane plus O(1/r) scattered field. Thus q!=0 is dense on each boundary component. Equation (16) and continuity give X dot nu=0 everywhere, including q zeros; on the axis X=0 already.

The intrinsic flow of this tangent smooth field on the compact boundary is complete and, by uniqueness of the ambient ODE, equals rotations about c+R d. Rotations preserve the whole boundary. An orbit starting outside the boundary cannot cross it, since inverse rotation would then place its starting point on the boundary. Membership in D is constant along the orbit. Therefore D is axisymmetric. No division by q on its zero set, no radial graph, and no omitted boundary component is used.

## 8. An algebraic surface patch gives an algebraic meridian arc

Suppose now that a nonzero real Cartesian polynomial P vanishes on some relatively open patch of boundary(D). Translation, rotation and positive scaling preserve nonzero polynomials, so work in dimensionless coordinates about c with d the z axis. Choose an off-axis point in the patch; a two-dimensional open patch cannot lie entirely on the axis. The rotationally invariant smooth boundary is locally a product of a smooth meridian arc and an angular interval. This follows also from transversality: its tangent plane contains the nonzero azimuthal vector X, which is transverse to the meridian plane.

For an azimuth phi in that interval restrict P to the meridian half-plane:

    P_phi(rho,z)=P(rho cos(phi),rho sin(phi),z).

At least one such restriction is a nonzero polynomial in (rho,z). Otherwise P would vanish for all rho,z and every phi in an open interval, hence on an open subset of R^3, forcing P to be the zero polynomial. For that phi, the corresponding nonempty open meridian arc in the boundary patch has P_phi=0 and U_B=0. Compact inclusion in the ball gives 0<t<A throughout it. The restricted theorem excludes precisely this algebraic zero arc. This contradiction proves the physical consequence.

## 9. Scope, first open arrow and reproducibility

The carrying new step is the full-tail estimate (8), followed by the Laurent comparison (9) and the explicit finite-cover bridge. The finite-cover method and classical exponential-dominance idea are not claimed globally novel. C041's finite-source note was mentioned by the coordinator as method ancestry only and is not a premise, was not imported by hash, and does not pay the infinite outgoing tail here.

For general smooth T_sph, the first unmet arrow is exclusion of a nonalgebraic closed simultaneous real/imaginary zero wall of this exact field. A regular real wall patch has a local complex zero germ, but the proof does not show that its global analytic continuation has finite monodromy, polynomial root growth, or a meromorphic radial pole. Substituting “analytic” for “algebraic” in Section 4 is unsupported. The stream and axial-current signs remain independent unproved sufficient mechanisms and are not hypotheses of this packet.

All formulas and inequalities required for the restricted theorem are displayed above. Reproduction consists of checking the radial recurrences, the polynomial modulus identity, uniform series bounds, root continuation, Laurent orders, and the physical Cauchy/rotation argument. No floating-point computation, finite scattering truncation, new parameter search, or numerical certificate is used. No verifier has been invoked by the author; actual independent review remains the coordinator's separate action.
