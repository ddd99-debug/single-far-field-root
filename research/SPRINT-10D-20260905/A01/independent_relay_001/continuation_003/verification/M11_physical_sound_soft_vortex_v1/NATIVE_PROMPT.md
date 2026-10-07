Run_id: 20260908T143359Z_eb01fcf36175. Statement: # A physical sound-soft obstacle with an exterior phase vortex

AUTHOR_CANDIDATE_UNVERIFIED. The following is a one-obstacle existence theorem. It does not construct two equal-data obstacles and does not resolve original single-far-field uniqueness.

For every fixed k>0 and d in S^2 there is a bounded open C-infinity one-sided obstacle D in R^3, with connected exterior, such that its physical sound-soft total field

    U(x)=exp(ik x dot d)+u^s(x)

has a regular complex zero x_* in the exterior. Here (Delta+k^2)U=0 throughout that exterior, U=0 on the entire obstacle boundary, and u^s is outgoing. Regular complex zero means that the real 2-by-3 Jacobian of (Re U, Im U) has rank two at x_*.

Consequently the zero set is a smooth curve near x_*, and a sufficiently small oriented closed curve gamma in the exterior, linking that local zero curve once, satisfies

    integral_gamma Im(conjugate(U) grad U)/|U|^2 dot dx = 2 pi.

The obstacle can be obtained by smoothing a sufficiently thin solid neighborhood of a sphere with two small circular windows removed. Its cavity remains connected to infinity through the windows. The proof specifies sequential small-parameter choices by proved convergence, rather than furnishing a numerical radius or a floating-point root.

The complete construction uses these two intermediate assertions, proved in PROOF.md:

1. For a sphere of nonresonant radius R and two geodesic windows of radius epsilon centered at q_j=R omega_j, the physical Dirichlet-screen field in the ball obeys, on every compact interior set and in every C^m norm,

   epsilon^(-3) U_(R,epsilon)(x)
      -> kappa sum_(j=1)^2 g_R(q_j) K_R(x,q_j),

   as epsilon ->0. Here g_R is the exterior normal derivative of the physical closed-sphere field, K_R is the interior Dirichlet Poisson kernel at the same real frequency, and kappa>0 is the integral over the unit disk of the unique finite-energy solution of 2|D|psi=1 with zero exterior value. R is held fixed in this limit.

2. For each fixed such two-window screen, physical fields of smooth solid thickenings converge in C^m on compact subsets away from the screen. The thickenings are bounded open C-infinity obstacles with connected exteriors. The coefficient-one incident plane and outgoing condition are unchanged in this passage.

A radius R is then chosen close to alpha/k, where alpha is the first positive zero of spherical j_1, but is never chosen at an interior eigenfrequency. The simple degree-one pole of K_R and two non-collinear complex normal derivatives produce a transverse zero. Epsilon and the solid thickness are chosen afterwards; no interchange or uniformity of the three limits is assumed.

This result, if accepted after independent verification, refutes the broad assertion that a complete admissible single-plane-wave sound-soft scattering field has no exterior phase vortices. It does not refute the narrower possibility that the vortices required by a second equal-data obstacle cannot lie in a bounded domain with zero total field on its entire boundary. No such second boundary is constructed here, and a globally closed zero curve is not claimed.
. Proof:
# Complete candidate proof: physical exterior phase vortex

Status: AUTHOR_CANDIDATE_UNVERIFIED. This file is the complete mathematical input, including the window and thickening limits. No numerical root, native verification, or original-goal completion is asserted.

Throughout, k>0 and d in S^2 are the originally fixed values, p(x)=exp(ik x dot d) has coefficient one, and outgoing spherical waves use exp(ikr)/r. All surfaces and auxiliary parameters below are chosen in these physical coordinates. Standard variational pairings are linear in the first entry and conjugate-linear in the second.

## 1. The spherical interface operator

Write S_R={|x|=R}. Initially fix R such that k^2 is not a Dirichlet eigenvalue of B_R. If h in H^(1/2)(S_R), denote by P_int h the regular interior Helmholtz solution with trace h, and by P_ext h the outgoing exterior Helmholtz solution with trace h. Both maps and their normal traces are defined by spherical harmonic expansion and extend continuously to the usual trace spaces. Normals in both normal traces point in the increasing-r direction. Set

    B_k h = partial_r P_int h - partial_r P_ext h.

On a degree-l spherical harmonic this operator has eigenvalue

    b_l(k,R)=k[j_l'(kR)/j_l(kR)-h_l^(1)'(kR)/h_l^(1)(kR)].       (1.1)

The real positive argument has h_l^(1)!=0: its real and imaginary parts j_l,y_l cannot vanish together, by their nonzero Wronskian. Nonresonance supplies j_l(kR)!=0.

At zero frequency the interior and decaying exterior eigenvalues are l/R and -(l+1)/R. Consequently

    B_0 Y_lm=(2l+1)Y_lm/R.

The fixed-positive-argument large-order expansions give

    j_l'(z)/j_l(z)=l/z+O(1/l),
    h_l^(1)'(z)/h_l^(1)(z)=-(l+1)/z+O(1/l).                    (1.2)

For clarity, these follow by inserting the leading fixed-z power series for j_l and y_l into their logarithmic derivatives; equivalently use their order recurrences and the ratios j_(l+1)/j_l=O(1/l), h_(l-1)^(1)/h_l^(1)=O(1/l). In particular the exact recurrence gives

    b_l(k,R)=(2l+1)/R-k j_(l+1)(kR)/j_l(kR)
                         -k h_(l-1)^(1)(kR)/h_l^(1)(kR)

for l>=1. The leading terms are j_l(z)=z^l/(2l+1)!![1+O(1/l)] and y_l(z)=-(2l-1)!!z^(-l-1)[1+O(1/l)]. The power-series remainders are uniform on each compact positive z interval, so the two displayed ratios are O(1/l); the finite remaining l are covered by nonresonance and the Hankel Wronskian. These are the ordinary fixed-argument, large-order expansions, not a high-frequency approximation.

Thus, for this fixed nonresonant R,

    B_k=B_0+E_R,      ||E_R||_(L2 -> L2) < infinity.            (1.3)

The constant may diverge as R approaches an interior resonance; we never assume otherwise.

The exact Laplace interface quadratic form is

    q_0(h,h)=<B_0 h,h>
      = (1/(2pi)) integral_(S_R) integral_(S_R)
            |h(x)-h(y)|^2/|x-y|^3 dS_x dS_y
        +(1/R) integral_(S_R)|h|^2 dS.                         (1.4)

One way to verify the constant is to differentiate the ball's Poisson kernel: the interior Laplace normal map is

    Lambda_int,0 h(x)=(1/(2pi)) PV integral_(S_R)
                       (h(x)-h(y))/|x-y|^3 dS_y.

The Kelvin transform gives Lambda_ext,0=-Lambda_int,0-1/R. Symmetrizing the displayed integral proves (1.4). This also proves the equivalence of q_0 with the H^(1/2)(S_R) norm. All formulas first hold for smooth h and extend by completion.

## 2. Two small windows: exact equation and uniform estimates

Fix two different, non-antipodal directions omega_1,omega_2, and let q_j=R omega_j. Let W_(epsilon,j) be the geodesic disk of radius epsilon around q_j; epsilon is sufficiently small that their closures are disjoint. Let W_epsilon be their union and

    Sigma_(R,epsilon)=S_R\W_epsilon.

This auxiliary screen is compact and has two smooth boundary circles. Its complement is connected. Let V_epsilon be the closure of C_c^infinity(W_epsilon) in H^(1/2)(S_R), extended by zero outside W_epsilon.

Let U_R^closed be the physical field for the solid closed sphere B_R, and put g_R=partial_r U_R^closed on S_R. The two-window screen solution is given exactly by

    U_in=P_int h_epsilon,
    U_out=U_R^closed+P_ext h_epsilon,                           (2.1)

where h_epsilon in V_epsilon solves

    <B_k h_epsilon,v>=integral_(W_epsilon) g_R conjugate(v)dS
                         for every v in V_epsilon.            (2.2)

Indeed, the traces from the two sides coincide with h_epsilon, both vanish on the screen, and (2.2) imposes equality of the normal derivatives across the open windows. The resulting global H1_loc field is a weak Helmholtz solution off the screen. It has exactly incident p and an outgoing remainder. Uniqueness follows from Green's identity, the outgoing flux identity, Rellich and continuation on the connected screen complement. The variational formulation below proves existence at sufficiently small epsilon.

For h supported in W_epsilon,

    ||h||_L2^2 <= C epsilon q_0(h,h).                          (2.3)

This estimate follows directly from (1.4): for x in a window take y outside both windows in a fixed-multiple-epsilon annular region around that window. It has area bounded below by c epsilon^2, its distances to x are bounded above by C epsilon, and h(y)=0. Integrating this portion of the nonnegative double integral gives q_0>=c epsilon^(-1)||h||_L2^2. The constants depend on the fixed sphere and separated window centers, not epsilon.

By (1.3) and (2.3), for sufficiently small epsilon (with R fixed),

    Re <B_k h,h> >= (1-C_R C epsilon)q_0(h,h)
                  >= q_0(h,h)/2.                             (2.4)

Lax--Milgram on V_epsilon therefore gives the unique h_epsilon. Since g_R is smooth, its L2 norm on the windows is O(epsilon). Testing by h_epsilon and using (2.3) proves

    q_0(h_epsilon,h_epsilon)<=C epsilon^3,
    ||h_epsilon||_L2^2<=C epsilon^4.                          (2.5)

These are estimates for the exact solution of (2.2). No point-interaction model is substituted for the windows.

## 3. The epsilon^3 transmission limit

Use geodesic coordinates x_(epsilon,j)(y)=exp_(q_j)(epsilon y) for |y|<1, with orthonormal tangent coordinates, and define

    H_(epsilon,j)(y)=h_epsilon(x_(epsilon,j)(y))/epsilon,

extended by zero outside the unit disk D in R^2. The estimates (2.5), the exact kernel (1.4), and the uniformly smooth coordinate maps give boundedness of H_(epsilon,j) in H^(1/2)(R^2). The zero extension has support in closure(D).

Here is a detailed account of this localization, including the tails. In a fixed coordinate neighborhood of q_j the metric and distance are uniformly comparable to their planar counterparts. Rescaling its double integral in (1.4) divides q_0 by epsilon^3 and bounds the planar seminorm on every fixed disk |y|<M. The omitted planar tail outside a fixed M>2 is bounded by C||H_(epsilon,j)||_L2^2/M, because H is supported in D and the kernel is |x-y|^(-3). The rescaled L2 norm is bounded by epsilon^(-4)||h_epsilon||_L2^2. These facts give the full uniform H^(1/2) bound.

The space of H^(1/2)(R^2) functions supported in closure(D) equals the closure of C_c^infinity(D). For this disk, no delicate edge trace assertion is needed: first contract a supported function by H(y)->H(y/rho), rho<1, which converges in H^(1/2) as rho increases to one; then mollify while keeping support inside D. Thus each weak limit belongs to this closed space, denoted V_D.

Take a weakly convergent subsequence H_(epsilon,j) -> H_j. In (2.2) test with a function supported in one window and equal to epsilon psi(y) in its coordinates, with psi in C_c^infinity(D). After dividing by epsilon^3, (1.4) converges to

    a_flat(H_j,psi)
      = (1/(2pi)) integral_(R2) integral_(R2)
           (H_j(x)-H_j(y)) conjugate(psi(x)-psi(y))
                           /|x-y|^3 dxdy
      = g_R(q_j) integral_D conjugate(psi).                    (3.1)

The bilinear limit can be justified without postulating convergence of an unknown strong profile. On every fixed rescaled disk the metric coefficients and the rescaled kernel approach the flat ones uniformly relative to |x-y|^(-3). Cauchy--Schwarz in the uniformly bounded fractional seminorm controls the resulting error. Pairing the limiting flat form with the fixed smooth psi then passes through weak H^(1/2) convergence. For points outside radius M the preceding tail bound, applied bilinearly, is uniform and tends to zero as M tends to infinity. Contributions from the other window are O(epsilon^6) before normalization (the centers remain a positive distance apart and each L1 trace is O(epsilon^3)); the remaining far-sphere and (1/R)L2 terms are O(epsilon^4). Finally the E_R term in (1.3) is bounded by C_R||h_epsilon||_L2||v_epsilon||_L2=O(epsilon^4). All vanish after division by epsilon^3. The right side converges by smoothness of g_R and the area Jacobian. This proves (3.1).

The form a_flat is exactly the form of 2|D| and is coercive on V_D, by the same outside-support argument used in (2.3). Let psi_0 in V_D solve

    a_flat(psi_0,psi)=integral_D conjugate(psi),   psi in V_D.

It is real, by uniqueness, and

    kappa:=integral_D psi_0=a_flat(psi_0,psi_0)>0.              (3.2)

Strict positivity follows because the right-hand-side functional is nonzero and hence psi_0!=0. Therefore H_j=g_R(q_j)psi_0. Uniqueness of each weak limit gives convergence of the whole family, and in particular convergence of its integral moments.

For x in a fixed compact subset K of B_R the interior Poisson representation is

    U_in(x)=sum_j integral_(W_(epsilon,j)) K_R(x,y)h_epsilon(y)dS_y.

Every x derivative of K_R is smooth as a function of y in these windows. Also ||h_epsilon||_L1=O(epsilon^3). Replacing y by q_j in any fixed x derivative thus has O(epsilon^4) error, uniformly on K. Using the weak integral-moment convergence proves, for every finite m,

    epsilon^(-3) U_(R,epsilon)|_K
      -> kappa sum_j g_R(q_j)K_R(.,q_j) in C^m(K).             (3.3)

R has been fixed throughout sections 1--3. No estimate uniform through an interior pole was invoked.

## 4. A resonant pole with two independent complex coefficients

Let alpha be the first positive zero of j_1, equivalently the unique root of tan alpha=alpha in (pi,3pi/2), and put R_0=alpha/k. This zero is simple: j_1'(alpha)=j_0(alpha)!=0. No other angular degree has a zero at alpha. For l=0 its zeros are positive multiples of pi. For l>=2 the first radial Dirichlet eigenvalue is strictly larger than that for l=1, by the one-dimensional Rayleigh quotient with centrifugal potential l(l+1)/r^2; subsequent zeros are larger still. Thus the degree-one pole is isolated, with its three angular modes.

Although the interior ball is resonant at R_0, the exterior physical closed-sphere field and g_R are regular there. In fact its normal derivative has the convergent spherical expansion

    g_R(R omega) = -i/(kR^2) sum_(l>=0)
                       (2l+1)i^l P_l(omega dot d)/h_l^(1)(kR), (4.1)

obtained from the spherical Bessel Wronskian. The reciprocal Hankel coefficients decay faster than exponentially in l, uniformly for R near R_0; all angular derivatives and R derivatives therefore converge locally uniformly.

There are directions omega_1,omega_2, not parallel to one another, for which

    Im(conjugate(g_(R_0)(R_0 omega_1))
                         g_(R_0)(R_0 omega_2)) !=0.           (4.2)

To prove existence, suppose all values of g_(R_0) lay in a single real line in C. For a suitable phase beta, Im(exp(-i beta)U_(R_0)^closed) would have zero Dirichlet and normal data on the sphere. Extend it by zero across the sphere. The zero Cauchy data give a weak Helmholtz solution across it; its harmonic lift exp(kt) times that solution is real analytic. Continuation would force the imaginary part to vanish throughout the connected exterior. But along x=t_l d with kt_l=beta+pi/2+2pi l, its value is 1+O(1/t_l), a contradiction. The identically zero g case has the same contradiction. Hence a pair with (4.2) exists. By continuity, its directions can also be chosen nonparallel; (4.2) persists under small directional perturbations.

Fix such directions. Write c_j=g_(R_0)(R_0 omega_j). The interior Poisson kernel is

    K_R(x,R omega)= (1/(4pi R^2)) sum_(l>=0)
       (2l+1) j_l(kr)/j_l(kR) P_l((x/r) dot omega).            (4.3)

For R approaching R_0 through nonresonant radii,

    j_1(kR) K_R(x,R omega)
      -> (3/(4pi R_0^2)) j_1(kr) (x/r) dot omega              (4.4)

in every C^m norm on compact interior sets, uniformly in omega. At x=0 the right side has its smooth limiting value. To justify (4.4), separate the l=1 terms. The other finite-degree denominators stay nonzero. The remaining large-degree series and each of its derivatives converge geometrically on any ball strictly smaller than B_(R_0), since j_l(kr)/j_l(kR)=(r/R)^l[1+O(1/l)] uniformly there. This proves a uniformly bounded remainder after removing the pole, not a formal mode truncation.

Combining (4.1) and (4.4), define the exact limit

    F(x)= (3 kappa/(4pi R_0^2))
                 [j_1(kr)/r] (c_1 omega_1+c_2 omega_2) dot x. (4.5)

The real and imaginary parts of A=c_1 omega_1+c_2 omega_2 are linearly independent over R by (4.2) and independence of omega_1,omega_2. On the plane P spanned by these directions, the map x -> A dot x is an invertible real-linear map from P to C. Since j_1(kr)/r -> k/3 as r->0, F has a regular complex zero at the origin. On a sufficiently small oriented circle gamma_0 in P, F is nonzero and its winding is +1 after choosing the orientation. Its transverse real Jacobian remains invertible on a sufficiently small disk bounded by that circle.

## 5. Sequential choices produce an exact screen vortex

Choose a closed ball K centered at the origin, strictly inside B_(R_0), containing the preceding disk and a neighborhood of it. Choose a C1 tolerance tau>0 so small that every complex C1 field within tau of F on K is nonzero on gamma_0, has winding +1 there, and has rank-two real derivative at every zero in that disk. Such a tolerance exists by the positive boundary minimum and the positive minimum transverse singular value of F on a sufficiently small disk. Winding gives a zero in the disk; the derivative condition makes it regular.

First choose a nonresonant R sufficiently close to R_0 that

    j_1(kR) kappa sum_j g_R(R omega_j)K_R(.,R omega_j)

is within tau/3 of F in C1(K). This follows from section 4. Now hold that R fixed and choose epsilon sufficiently small that (3.3), multiplied by the fixed nonzero j_1(kR), has error less than tau/3. The normalized exact screen field

    F_screen = j_1(kR) epsilon^(-3) U_(R,epsilon)

is then within 2tau/3 of F. Thus it has a regular interior vortex near the origin and winding +1 on gamma_0. Its normalization is a nonzero spatial constant used only to compare fields; it does not change zero sets or phase circulation. The underlying screen scattering problem still has exactly incident p.

The screen itself is not an admissible open obstacle. The remaining section supplies an actual smooth thickening and proves persistence, rather than declaring screen realizability by assumption.

## 6. Smooth thickenings and density of the limiting energy space

For this now fixed R and epsilon, write Sigma for the compact two-window screen. It is a smooth sphere with two disks removed, hence a compact smooth annulus with two boundary circles E. Here is an explicit smooth solid thickening; no regular-neighborhood theorem is required.

Put a_w=epsilon/R and, on the unit sphere, set

    f_j(theta)=cos(a_w)-theta dot omega_j,    F(theta)=f_1(theta)f_2(theta).

The windows have disjoint closures. Thus F>=0 precisely on the screen directions, F<0 inside either window, and grad_(S2)F is nonzero at F=0. Define the C-infinity real function

    q(s)=0 for s<=0,      q(s)=s exp(-1/s) for s>0.

It is strictly increasing on positive s and tends to infinity. Let b>0 be its unique value with q(b)=1. For small dimensionless eta>0 define

    D_eta={x!=0:
       (|x|-R)^2+(R eta)^2 q(-F(x/|x|)/eta)^2 < (R eta)^2}.   (6.1)

This set lies in R(1-eta)<|x|<R(1+eta), so the missing coordinate at x=0 causes no issue. It contains every point of Sigma. Its boundary is smooth and one-sided: at a boundary point with r!=R the radial derivative of the defining function is 2(r-R)!=0; at r=R its equation is F=-b eta and its angular derivative is a nonzero multiple of grad F. This gradient stays nonzero on that small negative level, since grad F!=0 on the compact zero level. Hence the implicit function theorem applies everywhere on the compact boundary.

Only directions with F>-b eta occur in D_eta. Directions newly entering a window are therefore within O(eta) of its edge, by the nonzero angular gradient. Consequently

    Sigma subset D_eta subset {dist(x,Sigma)<C eta}.          (6.2)

The constant may depend on this fixed R and epsilon. For each direction the intersection with D_eta is either empty or one open radial interval centered at R. A point in the exterior of its closure can move radially either to the inner ball r<R(1-eta) or to the outer region r>R(1+eta), without crossing the obstacle. Each window center has F<0 fixed, so for sufficiently small eta its entire radial cone misses closure(D_eta). The inner ball connects to infinity through either such cone. This proves connectedness of the full exterior, not merely connectedness of the two named regions. All sufficiently small eta leave K and gamma_0 in this exterior. Thus (6.1) supplies actual bounded open C-infinity admissible geometries.

Fix an outer ball B_L containing all these neighborhoods. Work in H1(B_L), with fields extended by zero through the solid obstacles. Set

    V_eta={v in H1(B_L):v=0 almost everywhere in D_eta},
    V_0={v in H1(B_L):the trace of v on Sigma is zero}.

The spaces converge in the following two precise senses:

    (i) if v_eta in V_eta is weakly convergent in H1, its limit is in V_0;
    (ii) every v in V_0 has approximants v_eta in V_eta converging in H1.

For (i), trace on the fixed smooth sphere is continuous, and every v_eta has zero trace on Sigma because Sigma is contained in D_eta.

Here is a proof of (ii) including the screen edges. A finite union of smooth curves in R3 has zero H1 capacity. In a tube around each curve, a cutoff rising logarithmically from zero at transverse distance delta^2 to one at distance delta has gradient-square integral O(1/|log delta|) and is supported in a shrinking tube. First truncate v in modulus to a bounded H1 function (this converges in H1 and preserves its zero trace). Multiplying this bounded function by the edge cutoffs changes its H1 norm by a quantity tending to zero: the v times cutoff-gradient term is controlled by the capacity estimate, and the remaining derivative term by absolute continuity of the gradient integral. Thus it suffices to approximate functions vanishing near the edges.

Away from the edges, Sigma is a complete smooth surface in each local chart. Zero trace on it gives the one-dimensional Hardy estimate on each side in the normal coordinate t:

    integral |v|^2/t^2 <= C integral (|grad v|^2+|v|^2)

after localization. Remove a shrinking strip |t|<eta by a normal cutoff. Its derivative error is bounded by the integral of |v|^2/t^2 on that shrinking strip and hence tends to zero. The remaining H1 error also tends to zero. A finite chart cover and partition of unity therefore approximate v by H1 functions vanishing in an open neighborhood of the entire screen. Such a function belongs to V_eta for all sufficiently small eta. A diagonal choice proves (ii). Mollification away from the screen, if desired, preserves this construction. No unproved trace regularity of an edge domain is used.

## 7. Scattering convergence for the thickenings

Let T be the exact outgoing exterior Dirichlet-to-Neumann operator on the outer sphere S_L, with outward radial normal. Define on H1(B_L)

    a(u,v)= integral_(B_L)(grad u dot conjugate(grad v)-k^2 u conjugate(v))
                         -<T trace(u),trace(v)>,
    f(v)=<partial_r p-Tp,trace(v)>_(S_L).                     (7.1)

This is the same bounded form and forcing for every eta. It satisfies a uniform Garding inequality, for which an exact sphere calculation suffices. Write z=kL and

    |h_l^(1)(z)|^2=z^(-2)Q_l(z),
    Q_l(z)=sum_(j=0)^l A_lj z^(-2j),
    A_lj=(l+j)!/(l-j)! * (2j)!/[2^(2j)(j!)^2] >0.

For completeness, the exact finite expression (obtained from h_0=-i exp(iz)/z and the order recurrence) is

    h_l^(1)(z)=(-i)^(l+1) exp(iz)/z
          * sum_(m=0)^l i^m (l+m)!/[m!(l-m)!(2z)^m].

Its product with its complex conjugate shows that Q_l is a real even polynomial in 1/z with constant term one. If w=z h_l^(1)(z), its ODE is w''+[1-l(l+1)/z^2]w=0. Differentiating |w|^2 gives

    Q_l'''+4[1-l(l+1)/z^2]Q_l'+4l(l+1)Q_l/z^3=0.

Matching its coefficients yields

    A_(l,j+1)=[(2j+1)(l-j)(l+j+1)/(2(j+1))] A_lj,

which proves the displayed positive formula from A_l0=1. The Wronskian and logarithmic derivative then give, for the eigenvalue t_l=k h_l^(1)'(kL)/h_l^(1)(kL),

    Re t_l=-(1/L)(1+ sum_j j A_lj z^(-2j)/Q_l(z))
                       in [-(l+1)/L,-1/L],
    Im t_l=k/Q_l(z) in (0,k].

In particular T is bounded from H^(1/2) to H^(-1/2), and Re<Tphi,phi><=0. Thus directly

    Re a(v,v)+(k^2+1)||v||_L2^2 >= ||v||_H1^2.               (7.2)

There is no hidden obstacle-dependent resolvent constant in this inequality.

On V_eta, (7.1) is precisely the physical sound-soft scattering problem with incident p, after zero extension; on V_0 it is the finite-energy two-window screen problem already constructed in (2.1). The latter equivalence can also be checked from the matching traces and normal derivatives across each open window. Smooth test functions supported away from the screen are dense among the admissible energy tests after the cutoffs of section 6, so no extra condition at an edge is imposed. All homogeneous problems are unique by the outgoing flux identity, Rellich and continuation on the relevant connected complements.

The Garding inequality and compact embedding H1(B_L) into L2(B_L) give the Fredholm alternative on these closed subspaces, hence existence as well as uniqueness. Their solution norms are uniformly bounded for small eta. To prove this assertion rather than assume it, if they were unbounded, normalize solutions to norm one. A weak H1 and strong L2 subsequence has limit w in V_0 by (i). Approximate each test v in V_0 by v_eta in V_eta using (ii). Passing to the equation gives a(w,v)=0, so w=0 by uniqueness. The normalized equations tested with themselves and (7.2) then force their H1 norms to zero, a contradiction.

The same argument shows convergence of the actual solutions U_eta to U_screen. A weak H1 subsequential limit solves the unique V_0 problem, so it is U_screen, and compactness gives strong L2 convergence. To obtain strong H1 convergence, select v_eta in V_eta converging strongly to U_screen. The difference e_eta=U_eta-v_eta is in V_eta and satisfies

    a(e_eta,e_eta)=f(e_eta)-a(v_eta,e_eta).

The right side tends to zero by weak convergence of e_eta to zero and strong convergence of v_eta. Since e_eta tends to zero in L2, (7.2) gives e_eta->0 in H1. Therefore U_eta->U_screen in H1(B_L).

On every compact set away from Sigma the fields solve the same homogeneous Helmholtz equation for all small eta. The outer sphere may initially be chosen large enough to contain any such compact set and its neighborhood. Interior elliptic estimates and Sobolev embedding then upgrade the convergence to every C^m norm there. This proves the asserted exact physical thickening limit. It does not exchange eta with the previously chosen epsilon or R.

## 8. Final physical field and scope

Choose eta so small that the C1 difference between

    j_1(kR)epsilon^(-3) U_eta

and F_screen on K is below tau/3. The resulting field is within tau of F, and therefore has a regular complex zero x_* in the disk and phase winding +1 on gamma_0. For a nonzero smooth complex field along a loop, the integral of Im(conjugate(U)dU)/|U|^2 equals 2pi times that winding. Multiplication by the fixed nonzero comparison constant leaves this one-form unchanged. Thus the actual unnormalized physical U_eta has the claimed period +2pi and a local smooth vortex curve by the real implicit function theorem.

Take D=D_eta. It is bounded, open, has a C-infinity one-sided boundary and connected exterior. Its full physical total field obeys the Helmholtz equation everywhere in the exterior, zero Dirichlet data on every boundary component, the same fixed coefficient-one p, and an outgoing scattered part. The vortex disk lies inside the cavity but is connected to infinity through the two apertures; it is in the exterior as defined in the original problem.

The comparison limits establish existence for sequentially sufficiently small exact geometric parameters. They are not residual-based numerical certificates and do not provide an explicit numerical threshold. The construction yields one admissible obstacle with a phase vortex. It supplies no second equal-data obstacle and no entire additional closed zero surface. In particular it does not contradict single-far-field uniqueness, and it does not eliminate the narrower pair-level obstruction involving a bounded domain whose entire boundary is a zero set.


# Primary-source and dependency audit

This candidate is a quantified existence construction. It has no numerical-root premise. The two-window transmission estimate and the smooth-thickening argument are proved in PROOF.md rather than imported from a narrow-neck asymptotic theorem.

## Spherical functions and the exact interface spectrum

The [NIST DLMF definitions, Section 10.47](https://dlmf.nist.gov/10.47), equations 10.47.1 and 10.47.3–10.47.5, fix the spherical ODE and its regular and outgoing solutions. [Section 10.51](https://dlmf.nist.gov/10.51) supplies the derivative/order recurrences used to express b_l-(2l+1)/R through adjacent-order ratios. [Section 10.19(i)](https://dlmf.nist.gov/10.19) gives the fixed-argument, large-order Bessel/Hankel behavior; translating the half-integer order yields the ratios O(1/l). These pages were opened in this subtask. No large-k uniform approximation is inferred from them.

The Wronskian sign and the closed-sphere derivative can also be checked directly from j_l y_l'-j_l' y_l=1/z^2. This yields j_l' h_l-j_l h_l'=-i/z^2, hence the minus-i sign in equation (4.1). The ball Poisson kernel, its spherical addition formula, and the Kelvin transform produce the exact Laplace quadratic form in section 1. The surface measure is dS on S_R, explaining the 1/(4pi R^2) factor in the interior Helmholtz Poisson kernel.

The isolated l=1 pole is justified by the radial variational problem and the explicit j_0,j_1 formulas in the proof. No source asserting generic multiplicity or accidental spectral simplicity is used.

## Sobolev spaces, energy and regularity

[Hunter, Notes on Partial Differential Equations](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorem 2.10 and Corollary 2.11, printed pp.24–25, provide harmonic analyticity and continuation. The lift H(x,t)=e^(kt)U(x) converts our constant-coefficient Helmholtz equation into a harmonic equation in four dimensions. The same author-hosted notes' Chapter 3 provides trace/compactness facts, and Theorems 4.30–4.31 provide the smooth-boundary and interior elliptic regularity used after the variational limits. No rough-domain regularity theorem is applied to the window edges.

The Garding inequality in (7.2) has an exact proof from the positive finite polynomial for |h_l^(1)|^2; its coefficient recurrence is derived from the radial ODE in the proof. The compact embedding H1(B_L) into L2(B_L), complex Lax--Milgram, and the compact-perturbation Fredholm alternative are the classical bounded-domain versions. Their domains and closed subspaces are stated explicitly.

The relevant edge density is not presumed from general screen terminology. For the flat disk it is proved by contraction and mollification. For the curved screen it is proved using a logarithmic cutoff around its finite edge circles, bounded H1 truncation, and a localized one-dimensional Hardy inequality. Thus the critical trace index 1/2 and the codimension-two edge both have explicit arguments. Formula (6.1) supplies a global C-infinity defining function for the solid obstacles and an explicit radial-path proof of exterior connectedness.

## Screen literature checked without substituting a different problem

[Chandler-Wilde and Hewett, arXiv:1407.6863](https://arxiv.org/pdf/1407.6863) was opened as a primary account of finite-energy Dirichlet screen formulations and Sobolev layer-potential spaces. Its setting and estimates are not used as a shortcut to the curved two-window transmission limit or to three-dimensional smooth-obstacle thickening; those are established directly here.

The [author-hosted Gadyl'shin publication list](https://gadylshin.narod.ru/publications.html) and the [Duyckaerts–Martinez resonator manuscript](https://cris.unibo.it/retrieve/e1dcb338-9216-7715-e053-1705fe0a6cc9/DuMa2016-165.pdf) identified rigorous resonator literature during route selection. Their resonance-width statements do not directly furnish the two independent complex driving coefficients required here. No theorem from those references is imported as an accepted missing bridge. The proof instead keeps R nonresonant during each window limit.

## Scattering and topological conventions

Every exact finite-parameter field has incident e^(ik x dot d) with coefficient one. The auxiliary normalization j_1(kR)epsilon^(-3) multiplies an already defined field only to compare it with the limiting profile; it is removed when identifying the physical field and has no effect on zeros or the phase one-form.

The outer DtN formulation imposes the ordinary outgoing solution for the difference from this plane. Homogeneous uniqueness follows from the imaginary boundary-flux identity and Rellich on the exterior sphere, followed by continuation through the connected complement. The [Stefanov–Uhlmann author manuscript, proof of Proposition 1, p.3](https://www.math.purdue.edu/~stefanov/publications/obst.pdf) is one direct primary instance of precisely that Rellich/continuation implication for the fixed-plane sound-soft problem. Its local-volume uniqueness theorem is not used.

On the transverse disk, nonzero boundary winding forces an interior zero because a zero-free field on a disk has a real phase lift. The rank-two Jacobian gives a local smooth zero curve by the real implicit function theorem. This is a local vortex; no assertion about a globally closed vortex curve or an additional two-dimensional zero boundary is made.

## Unresolved original step

Even a verified physical one-obstacle vortex does not furnish the second obstacle required for an exact equal-data counterexample. The bounded discrepancy domain in the pair-level theorem has zero field on its entire boundary. The perforated cavity here does not: its windows transmit the field. Confusing these two statements would falsely complete the original goal. The present result only defeats an unrestricted physical no-vortex assertion.


Use AGENTS.md to verify the above proof for the statement.