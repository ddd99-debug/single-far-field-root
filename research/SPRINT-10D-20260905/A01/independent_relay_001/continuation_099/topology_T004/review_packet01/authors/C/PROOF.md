# Author C proof candidate, version 1

Evidence level: AUTHOR_PROOF_ONLY. This document concerns exactly STATEMENT.md's C-CN and explicit family. It is not a verified blueprint of T004 or a resolution of CB/SC.

## Definitions and physical foundation

Fix the original k,d,p and physical fields as in STATEMENT.md. A rotation acts by pullback T_j v(x)=v(Q^j x). Let alpha=2 pi/N and

P_l v=(1/N) sum_(j=0)^(N-1) exp(-i l j alpha) T_j v,
q_l=min{|l+jN|:j integer}, 0<=l<N.

These are finite-group projections of infinite rank. They retain all angular Fourier orders congruent to l modulo N; they are not a finite-rank approximation of a physical field.

We use the following fixed-obstacle facts, with their precise scope.

1. On its own connected smooth exterior G_D, the actual U_D is C-infinity in the fluid and smooth up to every fixed Dirichlet wall on compact sets. Its scattered part has the uniform outgoing expansion stated in the problem. No continuation through the material is asserted. Smoothness follows from local interior estimates and, at a flattened homogeneous Dirichlet wall, tangential difference quotients followed by solving the equation for normal derivatives; iteration yields all orders. The exact full outer-DtN realization is in REAL_PAIR_AND_FIELDS.md.
2. If an outgoing homogeneous Helmholtz field outside a ball has zero complete far field, it is zero there. Expand its smooth trace on an enclosing sphere in the full spherical harmonic basis. Outgoing radial solutions are h_l^(1)(kr); every far-field harmonic coefficient is a nonzero constant times its outgoing radial coefficient. A zero far field sets every coefficient to zero, so the entire exterior expansion is zero. There is no angular truncation.
3. If a Helmholtz solution is zero on a nonempty open subset of a connected open domain, it is zero throughout that domain. Indeed exp(kt)w(x) is harmonic in (x,t); local harmonic mean-value derivative estimates give analyticity, and overlapping balls propagate the zero. The domain must be one on which that same field solves the equation.
4. Rotations about the origin preserve the Helmholtz operator and radius. Therefore finite rotational projections of a physical outgoing scattered field are again outgoing, with uniform O(1/r) decay on their domain. If the obstacle is Q-invariant, every rotated evaluation stays in the same actual fluid and each projected total field has zero trace on its whole actual wall.

These are also supplied in the full appended foundation F of inputs/c099/continuation_065/phase059/SUBMITTED_PROOF.md, read completely. They are mathematical statements with the above justifications, not consequences of its old acceptance label. No moving-domain inverse or uniform estimate is imported.

## Lemma C1: the bounded physical comparison domain includes hidden fluid

### Statement

Suppose D_1 and D_2 satisfy the fixed physical hypotheses and have equal complete complex far fields. Let E be the unbounded component of G_1 intersection G_2, and set Omega=int(R^3\E). If D_1!=D_2, interchange their indices if needed so that

V=Omega\closure(D_1)

is nonempty. Then V is a bounded open subset of the ACTUAL G_1, U_1 extends continuously to closure(V), and U_1=0 on all partial V. If both materials are Q-invariant, so are E, Omega and V. If both lie in rho<=B, so does V.

### Proof

Equal far fields give zero outgoing difference outside an enclosing ball. Facts 2 and 3 give U_1=U_2 throughout E only. There is no assertion on bounded components of the common fluid.

Since both materials are bounded, E contains the outside of a sufficiently large ball. Its complement and Omega are bounded. Distinct smooth regular-open materials have an open difference in at least one direction. After interchange D_2\closure(D_1) is nonempty; it lies in Omega, so V is nonempty. This use concerns the topology of sets. On V only the physical U_1 is used.

The elementary boundary inclusion is

partial V subset partial Omega union partial D_1,
partial Omega subset partial E subset partial D_1 union partial D_2.

For the last inclusion, a point strictly outside both closed materials has a connected small fluid ball and cannot be a boundary point between E and another fluid component. At points of partial V on partial D_1, U_1 has its actual zero Dirichlet trace. A remaining point lies in G_1 on partial D_2 and is approached through E. Equality in E and continuity of U_2 to its actual zero wall yield the limiting value U_1=0. Points on both walls are already included in the first case.

U_1 and its first derivatives are bounded on the compact closure(V) from its own fluid side: smoothness up to partial D_1 and interior smoothness elsewhere give a finite cover. Thus U_1 belongs to H^1(V) and is continuous on closure(V), even if partial V has seams.

The unique unbounded common-fluid component is preserved by Q, so all the stated sets are invariant. A point with rho>B has a path radially outward to infinity that avoids both materials. Hence such a point is in E and cannot belong to V.

In particular, every hidden bounded common-fluid component that lies behind the envelope remains in Omega and in V unless removed by D_1; genuine common fluid is not removed. Its U_1 values need not agree with U_2. No hidden-facing opponent wall is assigned an unjustified zero condition. This is why using only a raw obstacle difference would not suffice.

## Lemma C2: zero boundary values give a legitimate energy test

### Statement

Let V be bounded and open, with no boundary regularity assumed. Suppose w is smooth in V, lies in H^1(V), is continuous on closure(V), and is zero at every boundary point. Then w belongs to H_0^1(V). If (Delta+k^2)w=0 in V, then

integral_V |grad w|^2 = k^2 integral_V |w|^2.

### Proof

Treat the real and imaginary parts separately. For a real component v, let v_epsilon=sgn(v)(|v|-epsilon)_+. Its support is a compact subset of V, by continuity, boundedness of V and zero boundary values. It is H^1 and can be approximated by smooth functions compactly supported in V via mollification at less than its support's boundary distance.

The functions v_epsilon tend to v in L^2, and their gradients tend to grad v in L^2 by dominated convergence. Here grad v vanishes almost everywhere on {v=0}: at a zero with nonzero gradient the implicit-function theorem makes the zero set a smooth hypersurface locally, of measure zero; a countable cover suffices. Thus v_epsilon tends to v in H^1. This proves v in H_0^1, and hence the complex assertion. The weak Helmholtz equation, first tested on compactly supported functions and then on w by this density, gives the energy identity.

The zero extension used below is therefore H^1. It is an auxiliary function for norm estimates only. It is NOT asserted to satisfy a source-free Helmholtz equation across partial V; its distributional boundary sources are not erased.

## Lemma C3: exact all-tail angular inequality for finite symmetry

### Statement

Let V be bounded, Q-invariant and contained in rho<=B. If w in H_0^1(V) satisfies w(Qx)=exp(i l alpha)w(x), then

integral_V |grad w|^2 >= (q_l^2/B^2) integral_V |w|^2.

### Proof

Extend w by zero to all of R^3, obtaining W in H^1(R^3). The extension obeys the same transformation law because V is Q-invariant. For almost every (rho,z), expand W(rho,phi,z) in its full L^2 Fourier series in phi. Its only possible coefficients are those with integer m congruent to l modulo N. Thus Parseval gives

integral_0^(2 pi) |partial_phi W|^2 dphi
 =2 pi sum_(m congruent l) m^2 |W_m|^2
 >=q_l^2 integral_0^(2 pi) |W|^2 dphi.

Integrate in rho,z. Since rho<=B on the support,

integral |grad W|^2
 >=integral rho^-2 |partial_phi W|^2
 >=(q_l^2/B^2) integral |W|^2.

The polar expression is understood almost everywhere off the axis. Equivalently, angular differentiation is the smooth Cartesian vector field L=(e cross x).grad, with |L W|<=rho|grad W|; this avoids any additional boundary at the axis. Approximation by smooth H^1 functions justifies the displayed identities. The zero extension has exactly the same gradient and mass integrals as w on V.

No individual mode is assumed to be a solution on V. In a nonaxisymmetric V that assertion would be false. Only the entire congruence class and its exact inequality are used.

## Lemma C4: every finite character of a nonaxial plane is nonzero and nonoutgoing

### Statement

Let beta=sqrt(1-(e.d)^2)>0. For any 0<=l<N, P_l p is not identically zero. There is a fixed transverse point y perpendicular e for which

|P_l p(y+ze)| is a fixed positive number for every real z.

Consequently it cannot equal an O(1/|x|) outgoing field at infinity.

### Proof

Write d=beta v+gamma e, |v|=1, v perpendicular e. In cylindrical coordinates with phi measured from v,

p=exp(ik gamma z) exp(ik beta rho cos phi).

Expanding the exponential and collecting powers of exp(i phi) gives the absolutely convergent Jacobi-Anger series

exp(i t cos phi)=sum_(m in Z) i^m J_m(t) exp(i m phi),
J_n(t)=sum_(j>=0) (-1)^j (t/2)^(n+2j)/(j!(n+j)!), n>=0,
J_(-n)=(-1)^n J_n.

This follows directly from expanding exp[(it/2)(exp(i phi)+exp(-i phi))]; no scattering mode is discarded. Projection retains every m congruent to l. The coefficient with m=l is i^l J_l(k beta rho), which is nonzero for sufficiently small positive rho by its first nonzero power-series coefficient. Hence the projected transverse analytic function is not identically zero; choose y where its value is nonzero. The z dependence is exactly exp(ik gamma z), of modulus one. Along y+ze its magnitude is fixed, proving the assertion.

If beta=0 all nontrivial characters of p vanish. This is an exact failure of the mechanism, not an excluded nuisance case.

## Lemma C5: geometry of the nonnested corrugated bowls

### Statement

The explicit family in STATEMENT.md consists of distinct finite smooth SC and CB materials, with connected individual exteriors, no common open walls, and exactly two common-fluid components, one bounded.

### Proof

First use epsilon=0. A material boundary is the level set

(r-R)^2-a^2(c-sigma t)=0, r>0.

It stays away from the origin because r>=R-a sqrt(1+c)>0. If its radial derivative vanishes, r=R and t=sigma c; since |c|<1, the angular derivative of t is nonzero there. Thus the level is regular and the material is one-sided smooth.

For sigma=+, use stereographic angular coordinates y from the north pole e. They give t=(|y|^2-1)/(1+|y|^2). Put h=(r-R)/a, v=sqrt(1-c)y and w=sqrt(1+|y|^2)h. The defining inequality is equivalent to

|v|^2+w^2<1+c.

The map and its inverse are smooth up to the closed boundaries, and r stays strictly positive. This supplies an actual diffeomorphism from a round closed ball to the closed material. Reflection through e.x=0 gives the sigma=- certificate. Both entire boundaries are connected spheres and both materials are path connected with trivial fundamental group.

Their individual exteriors are connected. An inner-fluid point can move radially to a sufficiently small sphere, then to the missing angular cap (t>=c for sigma=+), and then outward to infinity. An outer-fluid point can move directly outward; a point in the missing cap can also do so. Boundary avoidance is preserved by small adjustments of paths. Reflection gives the other exterior.

Set A(t)=a sqrt(c+|t|). Along each ray, the union of the two closed radial material intervals is the single interval [R-A(t),R+A(t)]. The common fluid therefore consists of

E_0={r>R+A(t)}, H_0={r<R-A(t)},

including the origin in H_0. Both sets are connected, and H_0 is bounded. The two material boundaries intersect only where t=0 and r=R+-a sqrt(c), two circles. Neither material contains the other: their omitted caps face opposite directions.

Now b_N is a real smooth function on S^2 with |b_N|<=1. The factor s(omega)=1+epsilon b_N(omega) is positive. The radial map T_epsilon is a global homeomorphism (its inverse divides the radius by s); it is a smooth diffeomorphism on R^3\{0}. It is therefore smooth on neighborhoods of both closed materials. Their smooth ball certificates, connected exteriors, nonnesting, and common-fluid component count are preserved. The two intersection circles become two closed curves and still no open common wall occurs.

The map commutes with Q, because b_N(Qomega)=b_N(omega). Thus D_sigma are C_N-invariant. On the equator, their radial endpoints contain the factor 1+epsilon cos(N phi), which is nonconstant for epsilon!=0. They are not continuously axisymmetric about e and are not spheres. The union's maximum radius, hence maximum rho, is at most B=(1+|epsilon|)(R+a sqrt(1+c)).

No assertion that either physical response is a reflected radial field has been used. These are actual nonspherical materials, not the retired radial scattering family.

## Lemma C6: exact nonautomatic source bound for the explicit N=12 family

### Statement

For e perpendicular d, N=12 and l=6, on rho=1/k, phi=0,

P_6 p=-2 sum_(j>=0) J_(6+12j)(1) <= -3/71680.

For a=1/k,R=4/k,c=1/2,epsilon=1/10, one has 6>kB.

### Proof

The surviving integer orders are exactly 6 modulo 12. Pair positive and negative orders in Lemma C4; every positive survivor n=6+12j is even and i^n=-1. At phi=0,z arbitrary this gives the displayed sum, with all orders included.

For n>=6, the defining alternating series for J_n(1) has positive first term and strictly decreasing term magnitudes, because the ratio of consecutive magnitudes is

1/[4(j+1)(n+j+1)]<1.

Hence J_n(1)>0. In particular,

J_6(1)>[1/(2^6 6!)] [1-1/28],

so 2J_6(1)>3/71680. Every omitted positive-order term contributes with the same negative sign in P_6 p. The series is absolutely convergent by the exponential expansion. This proves the bound without sampling or a floating-point tail.

Finally sqrt(3/2)<5/4, so

kB=(11/10)(4+sqrt(3/2))<231/40<6.

All constants are exact. This is not a certificate of a near-root; it is a strict contradiction to a projected source being outgoing.

## Main theorem C-CN

### Statement

Fix k>0, d in S^2 and the coefficient-one original plane p=exp(ik d.x). Let e be a unit vector with d not parallel to e. Let N>=3 and Q be rotation about R e through 2 pi/N. Let D_1,D_2 be bounded nonempty open one-sided C-infinity materials whose individual exteriors are connected. Assume QD_j=D_j, both closed materials lie in the cylinder |x-(e.x)e|<=B, and floor(N/2)>kB. For their actual sound-soft responses U_j=p+s_j with zero trace on every physical wall and only s_j outgoing, equality of their full complex far fields implies D_1=D_2.

In particular the two distinct smooth SC/CB nonnested corrugated materials of Lemma C5 with a=1/k,R=4/k,c=1/2,epsilon=1/10,N=12 have unequal full complex far fields for the same prescribed p.

### Proof

Suppose otherwise. Lemma C1 supplies a nonempty bounded invariant physical comparison domain V, after relabeling, on which U_1 has complete zero boundary values. Set l=floor(N/2), q_l=l and w=P_l U_1. The projection is legal throughout actual G_1 because that entire material is Q-invariant. It is a homogeneous Helmholtz solution there, and on V it is continuous up to the boundary with zero complete trace. Lemma C2 puts it in H_0^1(V) and gives

integral_V |grad w|^2=k^2 integral_V |w|^2.

Lemma C3 gives the incompatible lower bound q_l^2/B^2>k^2 unless w=0 in V. Thus w=0 there. Unique continuation on the actual connected G_1 gives P_l U_1=0 throughout G_1.

Outside a sufficiently large ball this says P_l s_1=-P_l p. The left side is O(1/r) uniformly by the outgoing expansion and finite averaging. Lemma C4 supplies a fixed transverse y such that the right side has a strictly positive constant modulus along y+ze as |z| tends to infinity. These points eventually all belong to G_1. This is impossible.

For the explicit family, Lemma C5 verifies every geometry and topology hypothesis, and Lemma C6 checks the strict threshold and even supplies a definite nonzero actual-source projection. Its two materials are distinct, hence their far fields differ.

This concludes the scoped author proof. It proves neither an exact equal-data pair nor all-class CB/SC uniqueness. The first open arrow outside its hypotheses is the actual control of symmetry-breaking sector coupling; see ATTEMPTS_AND_FAILURES.md. Reproduction consists of Lemmas C1--C6 and this argument, with no numerical scattering computation or extra incident field.

