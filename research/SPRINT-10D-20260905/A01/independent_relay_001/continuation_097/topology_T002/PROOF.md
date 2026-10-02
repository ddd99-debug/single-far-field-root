# Complete proof of the submitted reflected-curvature obstruction

This object proves exactly the accompanying scoped statement. General CB and SC remain unresolved. No old verdict, author consensus, finite physical mode truncation, or formalization is a premise. The exact source, algorithm and outputs needed for the algebraic certificates are included below.

# Dependency D0: complete smooth-wall finite-order lemma

Source paper_id=local:C033/phase070, theorem_id=Lemma1, arXiv id=not applicable. The complete source SHA256 is afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c. The following source extract includes the exact finite-order statement and full signed-frequency proof, plus its elementary PDE context. Only the PDE-context far-field normalization sentence has been restated to make the present 4pi convention explicit; the complete original source is retained unchanged in C033_COMPLETE_SOURCE.md. C033's global exposed-contact theorem is not the submitted claim.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The coefficient of exp(ikr)/r is (-i)^(l+1)a_lm/k in every mode; under the present convention s=exp(ikr)f/(4pi r)+O(r^-2), the corresponding coefficient of f is 4pi*(-i)^(l+1)a_lm/k. Thus zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.




# Geometric and physical lemmas for the new family

# Proof of the scoped all-scale reflected-curvature exclusion

This author proof concerns exactly STATEMENT.md. No independent reviewer or verifier was called by the author. Prior unshifted proof bytes are preserved in evidence/unshifted_candidate/. The fixed coefficient-one plane, actual zero walls, all modes, and every possible leading order are retained.

# Lemma R1: actual controlled geometry and topology

## statement

For every a>0, tau in[1/40,1/20], and smooth real eta supported in {|omega1|>=1/4} with sup norm at most1/10, the two materials in STATEMENT.md are legal nonnested SC and CB and have connected common fluid. Their boundaries intersect exactly on the stated right-angle circle; both materials contain the open ball B_(47a/160)(0). For eta=0 neither body has a continuous rotation axis.

## proof

Put w=omega1 and t=|w|<=1. The elementary bounds are

    1-t+t^2/2>=1/2,
    0<=w^2(1-w^2)<=1/4,
    |w^2*omega2*omega3|<=w^2(1-w^2)/2<=1/8.

Thus without eta the radii lie between63a/160 and401a/160; with the controls,

    47a/160<=rho±<=417a/160<3a.

The profiles are positive and smooth. The radial maps omega->rho±(omega)omega are injective immersions: radial projection is an inverse, and the tangential derivative has component rho times the corresponding spherical tangent vector. Each wall is a smooth embedded sphere. Radial inside and outside give actual one-sided charts. Radial contraction contracts each material to the origin, proving path and simple connectivity. Radial escape to the enclosing sphere r=3a proves connectivity of both own exteriors and of the whole common fluid

    E={r*omega:r>max(rho+(omega),rho-(omega))}.

It is precisely the unbounded common-fluid component. There is no hidden common-fluid component. No general topological rule about the union or intersection of simply connected materials has been used.

Reflection R negates w and leaves omega2,omega3 fixed, so rho-(omega)=rho+(R omega) and R D+=D-. Their radial difference is

    (rho+-rho-)/a=2w+eta(omega)-eta(R omega).

For |w|<1/4 both controls are zero. For |w|>=1/4 the error has absolute value at most1/5, strictly below2|w|. The difference therefore has exactly the sign of w and vanishes only at w=0. The sole boundary intersection is the circle r=a,w=0, with no common relatively open wall. At ±e1 the plus/minus radii differ as5a/2 and a/2, with individual errors at most a/10. Hence a e1 lies in D+ and outside closure(D-), while -a e1 gives the converse: the materials are nonnested for every control.

In the belt |w|<1/4 the controls vanish identically, so every local wall jet near the entire seam is the explicit uncontrolled one. At w=0 the spherical gradients are ±a e1, and outward normals are (omega∓e1)/sqrt2. Their dot product is zero. This proves transversality and normal angle pi/2 at every seam point. The unoriented tangent-plane angle is also pi/2; a supplement in another normal convention would not change rationality relative to pi.

For eta=0, exact symmetries swapping x2,x3 and jointly negating x2,x3 put the centroid on e1 and diagonalize the centered second-moment tensor in e1,(e2+e3)/sqrt2,(e2-e3)/sqrt2. Set a=1 and divide volume integrals by4pi. With spherical average denoted by brackets, define

    V=<rho+^3>/3, M1=<omega1*rho+^4>/4,
    T_ij=<omega_i*omega_j*rho+^5>/5.

Odd monomials average to zero, and

    <omega1^(2i)*omega2^(2j)*omega3^(2l)>
      =(2i-1)!!(2j-1)!!(2l-1)!!/[2(i+j+l)+1]!!,

with (-1)!!=1. This follows by integrating a Cartesian Gaussian monomial first as a product and then in polar coordinates. Here rho+=1+w+w^2/10+2w^4/5+tau*w^2*omega2*omega3. Its finite polynomial powers give exact rational moment polynomials. geometry_moments_shifted.js and evidence/geometry_moments_shifted.json contain their complete expansions and coefficientwise interval bounds for all real tau in[1/40,1/20]. In particular,

    T23=(27217337437/669278610000)*tau
          +(248057/1115464350)*tau^3+tau^5/7436429>0,
    V*(T11-T22-T23)-M1^2
      >=443830293823774516073/11225890438963200000000>0,
    V*(T11-T22+T23)-M1^2
      >=5963506600023045965729/141125479804108800000000>0.

These are exact rational interval bounds, not sampled numerical signs. They prove three distinct centered eigenvalues. A continuous rotation group fixing a bounded body fixes its centroid and forces equal centered eigenvalues in the plane perpendicular to its axis. Thus neither explicit eta=0 material has a continuous rotation axis. This claim is not imposed on arbitrary eta.

# Lemma R2: actual equality gives even nonzero seam jets

## statement

If the complete actual farfields agree, the least globally nonzero transverse Taylor term of W=sqrt(1+T)U+ along the seam is

    W_N=A(psi)H_N(T,X), H_m(T,X)=Re(T+iX)^m,

for some finite N>=2, N=2mod4, and nonzero smooth complex 2pi-periodic A. The coordinates are X=x1/a, T=sqrt(x2^2+x3^2)/a-1, and (x2,x3)=a(1+T)(cos psi,sin psi). Every lower transverse coefficient function vanishes identically.

## exact dependency

A real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to that graph and zero on it, has a nonzero derivative of some finite order at every graph point. No uniform order is asserted. This is Lemma1 of the full pinned proof inputs/continuation_076/phase070/dependencies/C033.md, SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c. The complete signed-frequency proof was read. It uses a local harmonic lift, a geometrically signed boundary frequency term and doubling; it does not extend the physical PDE into material. Its exact statement and proof dependency, not its historical verdict, are imported.

## proof

The original plane is invariant under R. Pullback U+(Rx) is defined on exactly G-, vanishes on its complete actual wall, solves Helmholtz with incident p, and has an outgoing scattered remainder. Exterior Dirichlet uniqueness gives

    U-(x)=U+(Rx) on G-,  f-(theta)=f+(R theta).

If f+=f-, expand the outgoing difference outside r=3a in every spherical harmonic, with each radial coefficient multiplying h_l^(1)(kr). Zero full farfield kills every coefficient. Interior Helmholtz continuation then gives U+=U- throughout connected E. Since E is R-invariant, U+(Rx)=U+(x) on E.

All differentiation is on actual common fluid. Each field is smooth to its own wall. Limits of the differentiated reflection identity from the open common sector show that every seam jet is even in X. A smooth extension can name these jets; its values and PDE inside material are never used. Its boundary derivatives are uniquely fixed by the true-side derivatives. The plus-wall identity W(X,g(X,psi),psi)=0 is the actual own zero trace. This does not evaluate U+ in its own solid.

Re U+ is nonzero on every true fluid open set. Otherwise continuation in connected G+ makes it zero everywhere, whereas for large n, x_n=(2pi n/k)d lies in G+ and Re U+(x_n)=1+O(1/n). The finite-order lemma applies on each own-wall chart.

Transverse coefficient functions are smooth periodic in psi. If all were identically zero, every psi derivative would also vanish, so the full boundary jet of Re U+ would be flat. This contradicts the imported lemma. Choose the least transverse degree N having a coefficient not identically zero. This is a global minimum over coefficient functions, not an assumption of constant pointwise vanishing order.

The transformed true-side PDE is

    Delta_XT W+[lambda+(1+T)^(-2)(partial_psi^2+1/4)]W=0,
    lambda=(ka)^2.

All lower transverse terms and their psi derivatives vanish identically. Thus the leading transverse polynomial is harmonic in X,T. Its evenness in X leaves precisely the basis H_N with a complex coefficient A. The tangent wall is T=X. Its zero trace requires cos(N*pi/4)=0. The constant term is zero, and an even degree1 harmonic term, a multiple of T, is also killed by that trace. Thus N>=2 and N=2mod4. A is nonzero as a function, smooth and periodic. Nothing requires A to be nonzero at each point.

# Lemma R3: exact generalized curved-edge compatibility

## statement

For the N,A in Lemma R2, put

    b=-2/5+tau*cos(psi)*sin(psi), M=(N+1)(N+3),
    a0=b(1+2b), c=1-b+2b^2.
    
Then on the entire circle,

    a0*A''-(N+1)*a0'*A'+[lambda*c+V_N]*A=0,              (R3)
    V_N=-M/8+b/4+(N+2)^2*b^2/2-5M*b^3-2M*b^4
            +(N^2-1)*(b')^2/2-(N+1)*(1+4b)*b''/2.

## proof and computation boundary

This is the first nonautomatic calculation. It is derived for arbitrary smooth b before making the shifted trigonometric substitution. The controls vanish in a full seam collar. Parameterize the actual plus wall there by w=omega1:

    r/a=1+w+(1/2+b)w^2-bw^4,
    X=w+w^2+(1/2+b)w^3-bw^5,
    1+T=(r/a)*sqrt(1-w^2).

Taylor inversion at dX/dw=1 gives

    g=X+(b-1)X^2+(1-3b)X^3
       +(-11/8+15b/2-2b^2)X^4
       +(15/8-35b/2+15b^2)X^5+O(X^6).

JET_COMPATIBILITY.md states the complete harmonic-basis recurrence from the true-side PDE through degree N+4 and its own-wall trace substitution. Every free harmonic coefficient is kept. At degrees N+1,N+2,N+3 the wall trace fixes it; at N+4 its tangent trace is zero and it cannot repair that compatibility. With h=H_(N-1)(1,1)!=0, the residual coefficient is exactly h*N/[(N+1)(N+3)] times(R3).

Two independent exact rational-polynomial implementations are retained. edge_compatibility_general.js uses Cartesian monomials for U, while edge_identity_general.js uses the conjugated equation and harmonic basis for W. Independent derivatives b',b'',b''',b'''' are retained; the latter two are absent from the first compatibility. No substitution b''=-4b is used in the general calculation.

The harmonic implementation is an arbitrary-N algebraic identity certificate. After division by h, denominators divide Q=(N+1)(N+2)(N+3); clearing Q yields coefficient polynomials in N of degree at most7, with12 used conservatively. The explicit denominator/degree proof is in JET_COMPATIBILITY.md. Exact equality at13 distinct integers2,6,...,50 proves the coefficient identity for every allowed N. This is not extrapolation from finitely many physical modes. The separate Cartesian checks at2,6,10 provide an additional formulation.

In particular the b'' coefficient is -(N+1)(1+4b)/2. Substituting b''=-4b recovers the prior unshifted equation. For constant b this derivative term is zero. For this actual shifted family it is b''=-4(b+2/5). Those substitutions are not interchangeable. This proves(R3), with no physical PDE extension.

# Lemma R4: positive potential and periodic energy contradiction

## statement

For every N>=2, tau in[1/40,1/20] and lambda>0, equation(R3) has no nonzero smooth complex periodic solution.

## proof

Put t=-b. Then 3/8<=t<=17/40, |b''|<=2tau<=1/10, and |1+4b|<=7/10. The function5t^3-2t^4 increases on that interval, because its derivative is t^2(15-8t)>0. Consequently

    -1/8+5t^3-2t^4>=203/2048,
    t^2/2>=9/128, -t/4>=-17/160.

The (b')^2 term is nonnegative for N>=2. The remaining derivative term is at least -7(N+1)/200. Hence

    V_N >=(203/2048)M+(9/128)(N+2)^2-17/160-7(N+1)/200
         =(347/2048)M-23/640-7(N+1)/200.

Use (N+2)^2=M+1 and n=N-2>=0. The last expression equals

    (347/2048)n^2+(347/256-7/200)n+12/5+29/51200>12/5.

This directly checks the lead's independent conditional sign estimate; the estimate is not taken as an unexamined premise. Also c=1+t+2t^2>1 and

    -3/32<=a0<=-51/800<0.

The smooth positive periodic weight mu=(-a0)^(-(N+2)) satisfies

    (mu*a0)'=-(N+1)*mu*a0'.

Multiply(R3) by mu, then by conjugate(A), integrate over a complete period and take real parts. Periodicity cancels the endpoint term. The result is

    0=integral_0^(2pi) (-mu*a0)|A'|^2
        +integral_0^(2pi) mu*(lambda*c+V_N)|A|^2.

The first integrand is nonnegative, while the second has positive coefficient everywhere and positive integral if A is nonzero. Contradiction. This holds for complex A and all possible orders, with no phase assumption, upper cutoff, simple spectrum or nonresonance hypothesis.

# Local five-jet corollary

## statement and proof

The contradiction of Lemmas R2-R4 applies to any two reflected smooth bounded materials with connected own exteriors and original p preserved by R, provided the entire circle X=T=0 is approached by their unbounded common fluid, their local zero walls have the same five-jets g(X,psi) and g(-X,psi), and their true-side fields are smooth up to those walls. Here b and its tau interval are exactly as above. Equality of farfields gives equality on the unbounded common fluid by Rellich, and its R-invariance gives even seam jets. The finite-order lemma, the recurrence through N+4 and periodic energy apply unchanged. An O(X^6) smooth wall remainder first contributes at degree N+5, so it cannot affect this obstruction. No connectedness or regularity of the nonsmooth material intersection is assumed. This is a local necessary-response obstruction, not a converse existence theorem.



# Complete generalized jet derivation and algebraic degree certificate

# Exact generalized curved-face compatibility for every leading order

This is a necessary condition on actual same-data fields. It is neither a finite angular truncation nor a sufficient local-to-global construction. Its use in a complete scoped exclusion is in PROOF.md. The earlier unshifted version remains in evidence/unshifted_candidate/.

## Actual local geometry and one-sided jets

Use X=x1/a, T=sqrt(x2^2+x3^2)/a-1 and (x2,x3)=a(1+T)(cos psi,sin psi). Reflection is X->-X. The crossing circle is X=T=0. Temporarily let b(psi) be an arbitrary smooth periodic real function. The actual plus wall in the unchanged contact belt is parameterized by w=omega1:

    r/a=1+w+(1/2+b)w^2-bw^4,
    X=w+w^2+(1/2+b)w^3-bw^5,
    1+T=(1+w+(1/2+b)w^2-bw^4)*sqrt(1-w^2).

Inversion at dX/dw=1 gives T=g(X,psi), where

    g=X+(b-1)X^2+(1-3b)X^3
       +(-11/8+15b/2-2b^2)X^4
       +(15/8-35b/2+15b^2)X^5+O(X^6).                 (J0)

Each coefficient is a smooth periodic function; the remainder is smooth near the compact circle. The shifted family uses b=-2/5+tau*cos(psi)*sin(psi). Thus b''=-4(b+2/5), whereas b'=tau*cos(2psi). The calculation below keeps b'',b''',b'''' independent, so it does not make the unshifted substitution b''=-4b.

The actual field U obeys on its true side

    U_XX+U_TT+(1+T)^(-1)U_T+(1+T)^(-2)U_psipsi+lambda*U=0,
    lambda=(ka)^2.

Set W=sqrt(1+T)*U. Direct differentiation gives

    Delta_XT W+[lambda+(1+T)^(-2)D]W=0,
    D=partial_psi^2+1/4.                              (J1)

These are changes of coordinates and dependent variable in a physical collar. No PDE extension into material is used. Smooth own-side boundary derivatives determine the formal jets; each identity follows from true-side derivatives and their limits. Farfield equality and actual reflection covariance give even X-jets as proved in PROOF.md.

Let N be the least transverse degree with a coefficient function not identically zero on the circle. The finite-order boundary lemma ensures it exists; every lower coefficient and all its psi derivatives vanish identically. The leading term of(J1) is harmonic in X,T, even in X, and zero on T=X. Therefore

    N>=2, N=2mod4,
    W_N=A(psi)H_N(T,X), H_m=Re(T+iX)^m,

with A smooth periodic and not identically zero. No upper bound on N or nonzero derivative at every seam point is imposed.

## Complete recurrence through first resonance

Put R2=T^2+X^2. Every even homogeneous polynomial has a basis R2^s H_m with 2s+m its degree. The elementary identities are

    Delta_XT(R2^(s+1)H_m)=4(s+1)(m+s+1)R2^s H_m,
    T H_m=(H_(m+1)+R2 H_(m-1))/2 for m>=1,
    T H_0=H_1.

Let I send R2^s H_m to R2^(s+1)H_m/[4(s+1)(m+s+1)]. This is a particular inverse of Delta; the homogeneous harmonic part is retained separately. For j=1,2,3,4 define

    Q_(N+j)=I[-lambda*W_(N+j-2)
       -sum_(h=N)^(N+j-2) (-1)^(N+j-2-h)(N+j-1-h)
                              T^(N+j-2-h)*D W_h],             (J2)
    W_(N+j)=Q_(N+j)+B_j(psi)H_(N+j).

Missing lower-index terms are zero. This is exactly the homogeneous-degree equation from(J1), using (1+T)^(-2)=sum_(r>=0)(-1)^r(r+1)T^r. The coefficient of X^(N+j) in the actual wall identity W(X,g(X,psi),psi)=0 determines B_j for j=1,2,3. At j=4 the coefficient H_(N+4)(1,1) is zero, so B_4 remains free but cannot alter that compatibility.

For h0=H_(N-1)(1,1)!=0, the ratios H_(N+s)(1,1)/h0 for s=-4,...,4 are

    0, 1/2, 1, 1, 0, -2, -4, -4, 0.

Only nonnegative harmonic indices actually enter; for N=2 a binomial factor zero removes any formal negative-index occurrence. Write z=g/X-1. The wall substitution of R2^s H_m divided by h0 is obtained from

    (2+2z+z^2)^s *
       sum_q binomial(m,q)[H_(m-q)(1,1)/h0]z^q,

times X^(m+2s). Only q<=4 is required. Equations(J0)-(J2) are a fully specified finite algebraic derivation for arbitrary N. They keep every harmonic freedom and every possible leading order. There is no assumption about vanishing of physical modes or lobe eigenspaces.

## Exact resulting identity

Define

    M=(N+1)(N+3), a0=b(1+2b), c=1-b+2b^2,
    V_N=-M/8+b/4+(N+2)^2*b^2/2-5M*b^3-2M*b^4
            +(N^2-1)*(b')^2/2-(N+1)*(1+4b)*b''/2.

The degree N+4 wall residual divided by h0 is

    N/M * L_N A,
    L_N A=a0*A''-(N+1)*(1+4b)*b'*A'+[lambda*c+V_N]*A.       (J3)

Since a0'=(1+4b)b', this is precisely the equation used in PROOF.md.

For N=2 the normalized operator, displayed independently by both implementations, is

    (b+2b^2)A''-3(1+4b)b'A'
    +[lambda*(1-b+2b^2)-15/8+b/4+8b^2-75b^3-30b^4
                    +(3/2)(b')^2-(3/2)(1+4b)b'']A.

In particular a constant b is not evaluated using the formula that has already substituted b''=-4b. Setting b''=-4b in the general expression gives the earlier unshifted coefficients (8N+9)b/4 and (N^2/2+10N+10)b^2, as a consistency check only.

## Exact identity certificate and its all-order justification

edge_compatibility_general.js derives the condition directly in Cartesian monomials X^(2i)T^(n-2i) using the original U equation. Its outputs for N=2,6,10 are evidence/general_edge_compatibility.json. These checks alone are diagnostic, not a proof for all orders.

edge_identity_general.js independently implements(J1)-(J2) for W in the harmonic basis. It uses exact BigInt rational polynomial arithmetic, with independent formal variables b,b',b'',b''',b'''',lambda,A,A',... . Its psi derivative obeys the complete needed chain rule. Derivatives above b'' vanish from the final operator; they were not set equal to zero in advance. No higher b derivative is generated through this order because the highest relevant input to D is W_(N+2). The underlying common arithmetic engine is edge_compatibility_general.js; the two PDE recurrences and bases are different.

Here is why the finite algebraic checks certify the universal identity. The discrete parameter N enters as an indeterminate after fixing its residue2mod4, because the displayed harmonic ratios are constants and all wall binomials have degree at most4 in N.

1. The particular bases at orders N+2,N+3,N+4 are respectively
   R2 H_N;
   R2 H_(N+1), R2^2 H_(N-1);
   R2 H_(N+2), R2^2 H_N, R2^3 H_(N-2).
   They follow by applying I and the displayed T multiplication to(J2). At orderN+1 only the free harmonic term appears.
2. Single inverse-Laplacian factors are among N+1,N+2,N+3. The only iterated inversion through this order acts on R2 H_N and contributes (N+1)(N+2). The degreeN+4 forcing can also use the earlier harmonic coefficient B_2, whose possible denominator is N+1, followed by a factor N+3. No repeated factor is introduced. B_1 is polynomial; B_2 has at worst N+1; B_3 at worst (N+1)(N+2). B_3 is only wall-substituted at the final order, not differentiated and inverted again. Therefore every denominator divides Q=(N+1)(N+2)(N+3), up to a nonzero rational constant.
3. A coefficient at offset j has rational growth degree at most j in N. Inductively, a wall substitution from offset i uses at most j-i derivatives, each binomial polynomial of degree at most j-i. Particular inversions divide by a linear factor and T multiplication has constant coefficients; D does not change N-degree. Harmonic wall solves divide by the nonzero constants -2,-4,-4. These operations preserve the asserted bound. Thus, after multiplying by cubic Q, the final coefficient has polynomial degree at most4+3=7. The predicted expression N*L_N/M has no higher degree. Bounding the difference by12 is conservative.
4. There are no exceptional positive allowed N: all N+1,N+2,N+3 and h0 are nonzero. At N=2 the only index reaching0 is H_(N-2); the recurrence never multiplies this term by T afterward. Thus the same symbolic rules apply at the smallest degree as well.

The script checks equality of every formal-variable coefficient at13 distinct integers N=2,6,...,50. All differences are exactly zero in evidence/edge_identity_general.json. A polynomial of degree at most12 with13 distinct roots is zero. The independently proved finite-degree bound therefore turns these checks into an exact algebraic identity certificate for all allowed N. This is distinct from truncating the physical angular or Taylor expansion.

For a hand reconstruction one can use(J2) and the four-term wall substitution directly, avoiding interpolation. The exact scripts, raw outputs, and degree argument are included so reviewers can choose either reconstruction.

## Five-jet scope and limits

A smooth O(X^6) change to g affects the leading wall term only at degree at least(N-1)+6=N+5. Thus the degreeN+4 obstruction depends only on the displayed five-jet along the entire circle. The real controls in STATEMENT.md vanish in a whole seam belt and preserve those jets exactly, while fully changing the actual exterior response.

Equation(J3) is necessary, not sufficient. For unshifted b, its degeneracy at b=0 led to the separate preserved arithmetic-scale attempt. No such degeneracy is present in the final shifted interval. For the shifted family, all possible finite leading orders are excluded by the full-circle positive energy in PROOF.md; there is no need to assert convergence of a formal series or solve a local matching problem.


For a closed symbolic reconstruction of the same recurrence, see CLOSED_FORM_IDENTITY.md and edge_closed_form.js. The lead supplied those expanded coefficient formulas; the author independently checked them against the derived operator. This supplements the full recurrence and does not replace the all-order denominator/degree proof.


# Closed coefficient form for independent reconstruction

This is an algebraic expansion of JET_COMPATIBILITY.md(J2), not an additional physical assumption. The lead supplied a closed-form reconstruction; the author independently checked its residual against the already derived general-b operator with exact rational polynomial arithmetic. The full harmonic recurrence remains the primary derivation.

Use H_m=Re(T+iX)^m, R2=T^2+X^2, h0=H_(N-1)(1,1), D=partial_psi^2+1/4, Eop=lambda+D, and

    c_g=b-1, d_g=1-3b,
    e_g=-11/8+15b/2-2b^2,
    f_g=15/8-35b/2+15b^2.

The symbol c_g here is the quadratic wall coefficient, not c=1-b+2b^2 in the potential. For every N=2mod4,

    W_N=A H_N,
    B1=N*c_g*A/2,
    W_(N+1)=B1 H_(N+1),
    q2=-Eop(A)/[4(N+1)],
    B2=N*[d_g+(N-1)*c_g^2/2]*A/4,
    W_(N+2)=q2*R2*H_N+B2*H_(N+2),
    alpha=[D(A)-Eop(B1)]/[4(N+2)],
    beta=D(A)/[8(N+1)],
    Q_(N+3)=alpha*R2*H_(N+1)+beta*R2^2*H_(N-1),

and

    B3={A*[N*e_g+N(N-1)*c_g*d_g+N(N-1)(N-2)*c_g^3/12]
         +B1*N(N+1)*c_g^2/2
         -2(N+2)*c_g*B2+2N*c_g*q2-4alpha+4beta}/4.

Set W_(N+3)=Q_(N+3)+B3 H_(N+3). The degreeN+4 particular trace divided by h0 is

    traceQ=-2[-Eop(B2)+D(B1)-3D(A)/4]/(N+3)
                -D(A)/[2(N+1)].

The R2^2 H_N term has zero trace, so its possible A'''' contribution cancels at this order. Adding the lower-degree wall corrections gives the complete residual/h0:

    traceQ
    +A*[N*f_g+N(N-1)*(c_g*e_g+d_g^2/2)
                    +N(N-1)(N-2)*c_g^2*d_g/4]
    +B1*[N(N+1)*c_g*d_g+N(N+1)(N-1)*c_g^3/6]
    -2(N+2)*d_g*B2
    +q2*[2N*d_g+N(N+1)*c_g^2]
    -4(N+3)*c_g*B3
    +c_g*[-4alpha+4(N+1)*beta].

Substitution and the product rule yield N/[(N+1)(N+3)] times the general L_N A in JET_COMPATIBILITY.md. The displayed formula also makes the universal denominator and degree bounds transparent: denominators divide (N+1)(N+2)(N+3), and after clearing them the numerator degree is at most7. No residue-dependent exponential of N remains after normalization by h0.

edge_closed_form.js implements exactly these expressions, retaining b'',b''',b'''' independently. evidence/edge_closed_form.json reports exact coefficient equality at13 values2,6,...,50. Together with the proved degree bound this is another complete algebraic-identity certificate, not sampled scattering evidence. It agrees with the separate direct harmonic recurrence and the original Cartesian U recurrence.



# Full original-plane relation, gluing, and resonance bookkeeping

# Actual original-plane matching and every physical fluid region

This document applies to exactly the controlled shifted family in STATEMENT.md. It derives the whole-response consequence of PROOF.md, with every wall, mode and resonance retained. It does not prescribe a free even field. R0=3a encloses every allowed material, since rho±<=417a/160.

## Actual response and common fluid

For each sign U±=p+s± is the unique full exterior Dirichlet solution with the same fixed coefficient-one p(x)=exp(i*k*d.x), zero on its whole actual wall. The covariance

    U-(x)=U+(Rx), x in G-,
    f-(theta)=f+(R theta)

follows because the entire controlled minus geometry is the reflection of the plus geometry, p is unchanged, and outgoingness of s is preserved. Thus equal full data are equivalent to the actual complete response f+ being R-even. This equivalence does not supply such a response. PROOF.md excludes it by the curved-edge compatibility of these actual fields.

The full common fluid is E={r omega:r>max(rho+,rho-)}. Radial escape proves it connected, so all-mode Rellich equality propagates there and nowhere else without an additional argument. There is no hidden common-fluid component. No physical field is evaluated in its own solid.

## Difference lobes, actual zero faces, and gluing

Because rho+-rho- has the sign of omega1, the two bounded difference lobes are

    L+=D+ minus closure(D-)={r omega:omega1>0, rho-<r<rho+},
    L-=D- minus closure(D+)={r omega:omega1<0, rho+<r<rho-}.

They are reflected by R. They are open connected radial strips, since each open hemisphere is connected and each radial interval has positive length. Their two smooth faces meet transversely with angle pi/2 at the circle, making bounded Lipschitz domains. The field defined on L+ is U-, since L+ is in G-; the field on L- is U+.

Under hypothesized equal data, U- vanishes on the inner face of L+ by its own minus-wall condition. At its outer plus face, U- is an interior fluid field whose limit from E equals U+'s own zero trace, so it also vanishes there. The analogous statement holds for U+ on L-. Thus each actual lobe restriction is a Dirichlet Helmholtz solution with zero on both curved faces, in H0^1 of the Lipschitz lobe. No generic-simple-spectrum premise is used; all possible lobe eigenspaces remain.

Equality on the overlap E permits U+ and U- to glue on G+ union G-. This is the exterior of the closed material intersection; the glued field is a genuine Helmholtz solution with no inserted interface source. Its boundary is the radial minimum profile, generally nonsmooth at the seam. The wall of the radial union is also a zero set of the glued field, by the same actual limits. This is PDE bookkeeping only. Neither nonsmooth intersection nor union is substituted for a legal smooth CB/SC material. The proof uses the original smooth own-wall jets and needs no extension into the intersection.

## Complete whole-sphere Cauchy relations

Put Sigma={r=R0}, X=H^(1/2)(Sigma), and Omega_j=B_R0 minus closure(D_j), for j=+,-. The entire Sigma lies in actual fluid; it is not a cut aperture. Define

    V_j={u in H^1(Omega_j):trace u=0 on the entire Gamma_j},
    a_j(u,v)=integral_Omega_j (grad u.grad conjugate(v)-k^2*u*conjugate(v)).

Define C_j as all (g,t) in X times H^(-1/2)(Sigma) for which a u in V_j has trace g, satisfies a_j(u,z)=0 for every z in H0^1(Omega_j), and has outer conormal t. In energy notation, for any lift R_j phi with zero inner-wall trace and outer trace phi,

    <t,phi>=a_j(u,R_j phi).

This is independent of the lift, since the difference is in H0^1. The radial normal on Sigma points outward from Omega_j. A zero outer-trace interior mode h is retained as (0,N_j h), where

    H_j={h in H0^1(Omega_j):a_j(h,z)=0 for all z in H0^1(Omega_j)},
    <N_j h,phi>=a_j(h,R_j phi).

No Dirichlet inverse is assumed. Equivalently the complete relation includes the Fredholm annihilation conditions against every N_j h and every free conormal contribution of H_j. The direct relation definition above is sufficient at all resonances and does not require choosing a regular part.

## True affine sphere forcing in all modes

In the complete orthonormal spherical harmonic basis Y_lm on S2, let h_l=j_l+i*y_l denote the outgoing spherical Hankel function. Its positive-real values are nonzero: the Wronskian j_l*y_l'-j_l'*y_l=1/t^2 prevents simultaneous zeros of the real factors. The outgoing exterior-sphere DtN is

    Lambda_out Y_lm=k*h_l'(kR0)/h_l(kR0)*Y_lm, for every l,m.

The full plane expansion is

    p(r theta)=4pi sum_lm i^l*j_l(kr)*Y_lm(theta)*conjugate(Y_lm(d)).

Consequently the true total-field load is

    b_p=(partial_r-Lambda_out)p,
    (b_p)_lm=-4pi*i^(l+1)*conjugate(Y_lm(d))
                         /[k*R0^2*h_l(kR0)].

The sign follows from j_l*h_l'-j_l'*h_l=i/(kR0)^2. The l=0 coefficient is already nonzero. No homogeneous outgoing condition is imposed on U itself.

Define the full matching set of traces and realizing fields by

    M={ (g,u+,u-):
          (g,Lambda_out*g+b_p) in C+ intersection C-,
          u± realize the respective complete relation elements }.

There is no angular cutoff, kernel deletion, artificial incident phase or adjustable source.

## Exact equivalence and emptiness

Equal actual farfields imply equal outside fields by full Rellich. Restricting each actual field inside Sigma produces an element of M.

Conversely, from an element of M solve the unique outgoing exterior-sphere problem for s with trace g-p, and set U=p+s outside Sigma. Its radial derivative is Lambda_out*g+b_p. Equal H^(1/2) traces glue this field to each respective inside witness in H1. The equal conormals cancel the interface distribution in Green's formula, so each glued field solves Helmholtz weakly on its whole actual own exterior, is zero on all its material walls and has incident p with an outgoing remainder. Exterior uniqueness identifies it with the actual U_j. Their shared exterior field gives equal complete farfields. Thus

    M nonempty if and only if f+=f-.

This proof remains valid at every interior resonance. If two witnesses had the same g and conormal, their difference would glue to zero outside Sigma; interior continuation would then make that difference zero. This checks why a kernel cannot evade matching without having been discarded.

PROOF.md now excludes equal actual data for every finite a>0, real tau in[1/40,1/20], and every stated real eta. Therefore M is empty throughout this family, including all scales and every interior resonance. The nonlinear dependence of C_j on geometry is fully retained: this is not a frozen-domain inverse estimate or a residual calculation.

## Source and scope

The whole-sphere relation and gluing argument reconstruct the exact C096 energy/Rellich framework in this geometry. The lead integration document lead/SHIFTED_COMPLETE_MATCHING.md was read and its claimed implication checked by the reconstruction above. The emptiness conclusion comes from the new generalized curved-wall equation and positive periodic energy, not from the mere definition of C_j or the old shared-wall port theorem.

General CB/SC remain unresolved. No local jet condition is declared sufficient for a physical match, and no lobe is promoted to a separate admissible competitor.



# Exact computation source and raw outputs

The following scripts use only built-in Node facilities and exact BigInt rational arithmetic. The original edge_compatibility.js is included because the moment program imports its arithmetic class; its separate unshifted diagnostic is not an additional submitted theorem. The general Cartesian and harmonic recurrences are different, but share the displayed arithmetic engine. Their exact finite checks become an arbitrary-order certificate only together with the proved polynomial degree bound. Moment bounds are coefficientwise rational interval bounds.

## Source: edge_compatibility.js

```javascript
// Exact formal jet calculation. No floating-point scattering or external modules.
// b=tau*cos(psi)*sin(psi), v=b'=tau*cos(2psi), L=(ka)^2.
// Psi differentiation uses b'=v, v'=-4b. Ai denotes ith derivative of A(psi).
'use strict';
class Rat {
  constructor(n,d=1n) { n=BigInt(n); d=BigInt(d); if(d===0n)throw Error('zero denominator'); if(d<0n){n=-n;d=-d;} let a=n<0n?-n:n,bb=d; while(bb){let c=a%bb;a=bb;bb=c;} this.n=n/a;this.d=d/a; }
  add(x){return new Rat(this.n*x.d+x.n*this.d,this.d*x.d);}
  mul(x){return new Rat(this.n*x.n,this.d*x.d);}
  neg(){return new Rat(-this.n,this.d);}
  div(x){return new Rat(this.n*x.d,this.d*x.n);}
  str(){return this.d===1n?`${this.n}`:`${this.n}/${this.d}`;}
}
const vars=['b','v','L',...Array.from({length:10},(_,j)=>`A${j}`)];
const zkey=()=>Array(vars.length).fill(0);
class Poly {
  constructor(map=new Map()){this.m=map;}
  static c(n,d=1){let q=new Rat(n,d);return q.n===0n?new Poly():new Poly(new Map([[zkey().join(','),q]]));}
  static variable(name){let e=zkey();e[vars.indexOf(name)]=1;return new Poly(new Map([[e.join(','),new Rat(1)]]));}
  add(x){let r=new Map(this.m);for(let[k,a]of x.m){let v=(r.get(k)||new Rat(0)).add(a);if(v.n===0n)r.delete(k);else r.set(k,v);}return new Poly(r);}
  neg(){return new Poly(new Map([...this.m].map(([k,a])=>[k,a.neg()])));}
  sub(x){return this.add(x.neg());}
  mul(x){let r=new Poly();for(let[k,a]of this.m)for(let[l,b]of x.m){let ee=k.split(',').map(Number),ff=l.split(',').map(Number);let kk=ee.map((v,j)=>v+ff[j]).join(',');let val=(r.m.get(kk)||new Rat(0)).add(a.mul(b));if(val.n===0n)r.m.delete(kk);else r.m.set(kk,val);}return r;}
  scale(q){q=q instanceof Rat?q:new Rat(q);return new Poly(new Map([...this.m].map(([k,a])=>[k,a.mul(q)]).filter(([k,a])=>a.n!==0n)));}
  derivative(index){let r=new Map();for(let[k,a]of this.m){let e=k.split(',').map(Number),v=e[index];if(v){e[index]--;r.set(e.join(','),a.mul(new Rat(v)));}}return new Poly(r);}
  psi(){let r=this.derivative(0).mul(Poly.variable('v')).add(this.derivative(1).mul(Poly.variable('b')).scale(-4));for(let j=0;j<9;j++)r=r.add(this.derivative(j+3).mul(Poly.variable(`A${j+1}`)));return r;}
  str(){if(!this.m.size)return '0';return [...this.m].sort(([a],[b])=>a.localeCompare(b)).map(([k,c])=>{let e=k.split(',').map(Number);let term=e.map((v,j)=>v===0?'':v===1?vars[j]:`${vars[j]}^${v}`).filter(Boolean).join('*');return `${c.str()}${term?'*'+term:''}`;}).join(' + ');}
}
const C=(n,d=1)=>Poly.c(n,d), V=n=>Poly.variable(n), zero=()=>new Poly();
function sadd(a,b,M){return Array.from({length:M+1},(_,i)=>(a[i]||zero()).add(b[i]||zero()));}
function smul(a,b,M){let r=Array.from({length:M+1},zero);for(let i=0;i<=M;i++)if(a[i])for(let j=0;j+i<=M;j++)if(b[j])r[i+j]=r[i+j].add(a[i].mul(b[j]));return r;}
function spow(a,n,M){let r=[C(1)];for(let i=0;i<n;i++)r=smul(r,a,M);return r;}
function scomp(a,b,M){let r=Array.from({length:M+1},zero);for(let n=0;n<a.length;n++){if(!a[n])continue;let t=spow(b,n,M).map(x=>x.mul(a[n]));r=sadd(r,t,M);}return r;}
function geometry(M){
  // X(w)=w+w^2+(1/2+b)w^3-bw^5; invert by coefficient recursion.
  let Xofw=[C(0),C(1),C(1),C(1,2).add(V('b')),C(0),V('b').neg()];
  let w=[C(0),C(1)];
  for(let n=2;n<=M;n++){w[n]=C(0);w[n]=scomp(Xofw,w,n)[n].neg();}
  let rOfw=[C(1),C(1),C(1,2).add(V('b')),C(0),V('b').neg()];
  let sqrt=[C(1)];let coeff=new Rat(1);
  for(let j=1;2*j<=M;j++){coeff=coeff.mul(new Rat(1-2*(j-1),2*j)).neg();sqrt[2*j]=C(1).scale(coeff);}
  let y=scomp(smul(rOfw,sqrt,M),w,M);y[0]=y[0].sub(C(1));return y;
}
function choose(n,j){let r=1n;for(let i=1;i<=j;i++)r=r*BigInt(n-i+1)/BigInt(i);return r;}
function solve(matrix,rhs){
  let a=matrix.map(row=>row.map(v=>new Rat(v))),b=rhs.slice(),pivots=[],r=0;
  const n=matrix[0].length;
  for(let col=0;col<n;col++){
    let pivot=r;while(pivot<a.length&&a[pivot][col].n===0n)pivot++;if(pivot===a.length)continue;
    [a[r],a[pivot]]=[a[pivot],a[r]];[b[r],b[pivot]]=[b[pivot],b[r]];
    let div=a[r][col];a[r]=a[r].map(q=>q.div(div));b[r]=b[r].scale(new Rat(div.d,div.n));
    for(let i=0;i<a.length;i++)if(i!==r&&a[i][col].n!==0n){let f=a[i][col];a[i]=a[i].map((q,j)=>q.add(a[r][j].mul(f).neg()));b[i]=b[i].sub(b[r].scale(f));}
    pivots.push(col);r++;
  }
  let residuals=[];for(let i=r;i<a.length;i++)if(b[i].m.size)residuals.push(b[i]);
  let solution=Array.from({length:n},zero);for(let i=0;i<r;i++)solution[pivots[i]]=b[i];
  return {solution,residuals,rank:r};
}
function run(N){
  const M=N+4,g=geometry(M);let homogeneous={};
  homogeneous[N]=Array.from({length:Math.floor(N/2)+1},(_,i)=>V('A0').scale(new Rat((i%2?-1n:1n)*choose(N,2*i))));
  const rec=[];
  for(let degree=N+1;degree<=M;degree++){
    let source=Array.from({length:Math.floor((degree-2)/2)+1},zero);
    for(let h=N;h<degree;h++)for(let i=0;i<homogeneous[h].length;i++){
      let p=2*i,q=h-p,u=homogeneous[h][i];
      let shift=degree-2-(h-1);
      if(q>0&&shift>=0)source[i]=source[i].add(u.scale(q*(shift%2?-1:1)));
      shift=degree-2-h;
      if(shift>=0){source[i]=source[i].add(u.psi().psi().scale((shift+1)*(shift%2?-1:1)));if(shift===0)source[i]=source[i].add(u.mul(V('L')));}
    }
    let bc=zero();
    for(let h=N;h<degree;h++)for(let i=0;i<homogeneous[h].length;i++){
      let p=2*i,q=h-p;
      bc=bc.add((spow(g,q,degree)[degree-p]||zero()).mul(homogeneous[h][i]));
    }
    const count=Math.floor(degree/2)+1;
    let matrix=source.map((_,i)=>Array.from({length:count},(_,j)=>j===i?(degree-2*i)*(degree-2*i-1):j===i+1?(2*i+2)*(2*i+1):0));
    matrix.push(Array(count).fill(1));let rhs=source.map(x=>x.neg());rhs.push(bc.neg());
    let sol=solve(matrix,rhs);
    rec.push({degree,rank:sol.rank,unknown_count:count,compatibility:sol.residuals.map(x=>x.str())});
    homogeneous[degree]=sol.solution;
    if(sol.residuals.length)break;
  }
  return {leading_degree:N,boundary_graph_coefficients:g.slice(1,6).map(p=>p.str()),recurrence:rec,
    first_corrections:Object.fromEntries(Object.entries(homogeneous).filter(([n])=>Number(n)<=N+2).map(([n,cs])=>[n,cs.map(c=>c.str())]))};
}
module.exports={Rat,Poly,C,V,zero,sadd,smul,spow,scomp,choose,geometry};
if(require.main===module){const Ns=process.argv.slice(2).map(Number);console.log(JSON.stringify({exact:true,variables:vars,results:(Ns.length?Ns:[2,6,10]).map(run)},null,2));}

```

## Source: edge_compatibility_general.js

```javascript
// Exact formal jet calculation. No floating-point scattering or external modules.
// b(psi) is arbitrary; v=b', s=b'', t=b''', u=b''''; L=(ka)^2.
// General psi differentiation retains independent b derivatives through order four. Ai denotes ith derivative of A.
'use strict';
class Rat {
  constructor(n,d=1n) { n=BigInt(n); d=BigInt(d); if(d===0n)throw Error('zero denominator'); if(d<0n){n=-n;d=-d;} let a=n<0n?-n:n,bb=d; while(bb){let c=a%bb;a=bb;bb=c;} this.n=n/a;this.d=d/a; }
  add(x){return new Rat(this.n*x.d+x.n*this.d,this.d*x.d);}
  mul(x){return new Rat(this.n*x.n,this.d*x.d);}
  neg(){return new Rat(-this.n,this.d);}
  div(x){return new Rat(this.n*x.d,this.d*x.n);}
  str(){return this.d===1n?`${this.n}`:`${this.n}/${this.d}`;}
}
const vars=['b','v','L','s','t','u',...Array.from({length:10},(_,j)=>`A${j}`)];
const zkey=()=>Array(vars.length).fill(0);
class Poly {
  constructor(map=new Map()){this.m=map;}
  static c(n,d=1){let q=new Rat(n,d);return q.n===0n?new Poly():new Poly(new Map([[zkey().join(','),q]]));}
  static variable(name){let e=zkey();e[vars.indexOf(name)]=1;return new Poly(new Map([[e.join(','),new Rat(1)]]));}
  add(x){let r=new Map(this.m);for(let[k,a]of x.m){let v=(r.get(k)||new Rat(0)).add(a);if(v.n===0n)r.delete(k);else r.set(k,v);}return new Poly(r);}
  neg(){return new Poly(new Map([...this.m].map(([k,a])=>[k,a.neg()])));}
  sub(x){return this.add(x.neg());}
  mul(x){let r=new Poly();for(let[k,a]of this.m)for(let[l,b]of x.m){let ee=k.split(',').map(Number),ff=l.split(',').map(Number);let kk=ee.map((v,j)=>v+ff[j]).join(',');let val=(r.m.get(kk)||new Rat(0)).add(a.mul(b));if(val.n===0n)r.m.delete(kk);else r.m.set(kk,val);}return r;}
  scale(q){q=q instanceof Rat?q:new Rat(q);return new Poly(new Map([...this.m].map(([k,a])=>[k,a.mul(q)]).filter(([k,a])=>a.n!==0n)));}
  derivative(index){let r=new Map();for(let[k,a]of this.m){let e=k.split(',').map(Number),v=e[index];if(v){e[index]--;r.set(e.join(','),a.mul(new Rat(v)));}}return new Poly(r);}
  psi(){let r=this.derivative(0).mul(Poly.variable('v')).add(this.derivative(1).mul(Poly.variable('s'))).add(this.derivative(3).mul(Poly.variable('t'))).add(this.derivative(4).mul(Poly.variable('u')));for(let j=0;j<9;j++)r=r.add(this.derivative(j+6).mul(Poly.variable(`A${j+1}`)));return r;}
  str(){if(!this.m.size)return '0';return [...this.m].sort(([a],[b])=>a.localeCompare(b)).map(([k,c])=>{let e=k.split(',').map(Number);let term=e.map((v,j)=>v===0?'':v===1?vars[j]:`${vars[j]}^${v}`).filter(Boolean).join('*');return `${c.str()}${term?'*'+term:''}`;}).join(' + ');}
}
const C=(n,d=1)=>Poly.c(n,d), V=n=>Poly.variable(n), zero=()=>new Poly();
function sadd(a,b,M){return Array.from({length:M+1},(_,i)=>(a[i]||zero()).add(b[i]||zero()));}
function smul(a,b,M){let r=Array.from({length:M+1},zero);for(let i=0;i<=M;i++)if(a[i])for(let j=0;j+i<=M;j++)if(b[j])r[i+j]=r[i+j].add(a[i].mul(b[j]));return r;}
function spow(a,n,M){let r=[C(1)];for(let i=0;i<n;i++)r=smul(r,a,M);return r;}
function scomp(a,b,M){let r=Array.from({length:M+1},zero);for(let n=0;n<a.length;n++){if(!a[n])continue;let t=spow(b,n,M).map(x=>x.mul(a[n]));r=sadd(r,t,M);}return r;}
function geometry(M){
  // X(w)=w+w^2+(1/2+b)w^3-bw^5; invert by coefficient recursion.
  let Xofw=[C(0),C(1),C(1),C(1,2).add(V('b')),C(0),V('b').neg()];
  let w=[C(0),C(1)];
  for(let n=2;n<=M;n++){w[n]=C(0);w[n]=scomp(Xofw,w,n)[n].neg();}
  let rOfw=[C(1),C(1),C(1,2).add(V('b')),C(0),V('b').neg()];
  let sqrt=[C(1)];let coeff=new Rat(1);
  for(let j=1;2*j<=M;j++){coeff=coeff.mul(new Rat(1-2*(j-1),2*j)).neg();sqrt[2*j]=C(1).scale(coeff);}
  let y=scomp(smul(rOfw,sqrt,M),w,M);y[0]=y[0].sub(C(1));return y;
}
function choose(n,j){let r=1n;for(let i=1;i<=j;i++)r=r*BigInt(n-i+1)/BigInt(i);return r;}
function solve(matrix,rhs){
  let a=matrix.map(row=>row.map(v=>new Rat(v))),b=rhs.slice(),pivots=[],r=0;
  const n=matrix[0].length;
  for(let col=0;col<n;col++){
    let pivot=r;while(pivot<a.length&&a[pivot][col].n===0n)pivot++;if(pivot===a.length)continue;
    [a[r],a[pivot]]=[a[pivot],a[r]];[b[r],b[pivot]]=[b[pivot],b[r]];
    let div=a[r][col];a[r]=a[r].map(q=>q.div(div));b[r]=b[r].scale(new Rat(div.d,div.n));
    for(let i=0;i<a.length;i++)if(i!==r&&a[i][col].n!==0n){let f=a[i][col];a[i]=a[i].map((q,j)=>q.add(a[r][j].mul(f).neg()));b[i]=b[i].sub(b[r].scale(f));}
    pivots.push(col);r++;
  }
  let residuals=[];for(let i=r;i<a.length;i++)if(b[i].m.size)residuals.push(b[i]);
  let solution=Array.from({length:n},zero);for(let i=0;i<r;i++)solution[pivots[i]]=b[i];
  return {solution,residuals,rank:r};
}
function run(N){
  const M=N+4,g=geometry(M);let homogeneous={};
  homogeneous[N]=Array.from({length:Math.floor(N/2)+1},(_,i)=>V('A0').scale(new Rat((i%2?-1n:1n)*choose(N,2*i))));
  const rec=[];
  for(let degree=N+1;degree<=M;degree++){
    let source=Array.from({length:Math.floor((degree-2)/2)+1},zero);
    for(let h=N;h<degree;h++)for(let i=0;i<homogeneous[h].length;i++){
      let p=2*i,q=h-p,u=homogeneous[h][i];
      let shift=degree-2-(h-1);
      if(q>0&&shift>=0)source[i]=source[i].add(u.scale(q*(shift%2?-1:1)));
      shift=degree-2-h;
      if(shift>=0){source[i]=source[i].add(u.psi().psi().scale((shift+1)*(shift%2?-1:1)));if(shift===0)source[i]=source[i].add(u.mul(V('L')));}
    }
    let bc=zero();
    for(let h=N;h<degree;h++)for(let i=0;i<homogeneous[h].length;i++){
      let p=2*i,q=h-p;
      bc=bc.add((spow(g,q,degree)[degree-p]||zero()).mul(homogeneous[h][i]));
    }
    const count=Math.floor(degree/2)+1;
    let matrix=source.map((_,i)=>Array.from({length:count},(_,j)=>j===i?(degree-2*i)*(degree-2*i-1):j===i+1?(2*i+2)*(2*i+1):0));
    matrix.push(Array(count).fill(1));let rhs=source.map(x=>x.neg());rhs.push(bc.neg());
    let sol=solve(matrix,rhs);
    rec.push({degree,rank:sol.rank,unknown_count:count,compatibility:sol.residuals.map(x=>x.str())});
    homogeneous[degree]=sol.solution;
    if(sol.residuals.length)break;
  }
  return {leading_degree:N,boundary_graph_coefficients:g.slice(1,6).map(p=>p.str()),recurrence:rec,
    first_corrections:Object.fromEntries(Object.entries(homogeneous).filter(([n])=>Number(n)<=N+2).map(([n,cs])=>[n,cs.map(c=>c.str())]))};
}
module.exports={Rat,Poly,C,V,zero,sadd,smul,spow,scomp,choose,geometry};
if(require.main===module){const Ns=process.argv.slice(2).map(Number);console.log(JSON.stringify({exact:true,variables:vars,results:(Ns.length?Ns:[2,6,10]).map(run)},null,2));}



```

## Source: edge_identity_general.js

```javascript
// Independent harmonic-basis recurrence for W=sqrt(1+T)U.
// Exact algebra, with a polynomial-degree bound stated in JET_COMPATIBILITY.md.
'use strict';
const {Rat,Poly,C,V,zero,sadd,smul,spow,scomp,choose,geometry}=require('./edge_compatibility_general.js');
const ratio={ '-4':0,'-3':new Rat(1,2),'-2':1,'-1':1,'0':0,'1':-2,'2':-4,'3':-4,'4':0};
function basis(){return new Map();}
function addTerm(b,s,m,c){let key=`${s},${m}`;let q=(b.get(key)||zero()).add(c);if(q.m.size)b.set(key,q);else b.delete(key);return b;}
function plus(a,b){let r=new Map(a);for(let[k,v]of b){let[s,m]=k.split(',').map(Number);addTerm(r,s,m,v);}return r;}
function scale(a,q){return new Map([...a].map(([k,c])=>[k,c.scale(q)]));}
function multT(a){let r=basis();for(let[k,c]of a){let[s,m]=k.split(',').map(Number);if(m===0)addTerm(r,s,1,c);else{addTerm(r,s,m+1,c.scale(new Rat(1,2)));addTerm(r,s+1,m-1,c.scale(new Rat(1,2)));}}return r;}
function invDelta(a){let r=basis();for(let[k,c]of a){let[s,m]=k.split(',').map(Number);addTerm(r,s+1,m,c.scale(new Rat(1,4*(s+1)*(m+s+1))));}return r;}
function opD(a){return new Map([...a].map(([k,c])=>[k,c.psi().psi().add(c.scale(new Rat(1,4)))]));}
function opL(a){return new Map([...a].map(([k,c])=>[k,c.mul(V('L'))]));}
function wallCoeff(a,N,total){
  let delta=geometry(5).slice(1);delta[0]=delta[0].sub(C(1));let r=zero();
  for(let[k,c]of a){let[s,m]=k.split(',').map(Number),gap=total-m-2*s;if(gap<0)continue;
    let hm=[];for(let j=0;j<=gap;j++){let bin=j<=m?choose(m,j):0n;let h=ratio[String(m-j-N)];if(h===undefined&&bin!==0n)throw Error('ratio range');hm[j]=C(bin).scale(h===undefined?new Rat(0):h);}
    let radial=spow([C(2),C(2),C(1)],s,gap);
    let composed=scomp(smul(radial,hm,gap),delta,gap);
    r=r.add((composed[gap]||zero()).mul(c));
  }return r;
}
function recurrence(N){let ws={};ws[N]=addTerm(basis(),0,N,V('A0'));let checkpoints=[];
  for(let degree=N+1;degree<=N+4;degree++){
    let forcing=basis();
    for(let h=N;h<=degree-2;h++){
      let r=degree-2-h,q=opD(ws[h]);for(let j=0;j<r;j++)q=multT(q);
      forcing=plus(forcing,scale(q,(r%2?-1:1)*(-r-1)));
      if(r===0)forcing=plus(forcing,scale(opL(ws[h]),-1));
    }
    let current=invDelta(forcing),bc=wallCoeff(current,N,degree);
    for(let h=N;h<degree;h++)bc=bc.add(wallCoeff(ws[h],N,degree));
    const trace=ratio[String(degree-N)];
    if(trace!==0){let rr=trace instanceof Rat?trace:new Rat(trace);addTerm(current,0,degree,bc.scale(new Rat(-rr.d,rr.n)));}
    else return {N,compatibility_over_h:bc};
    ws[degree]=current;
  }
}
function expected(N){
  let b=V('b'),v=V('v'),L=V('L'),A=V('A0'),A1=V('A1'),A2=V('A2');
  let M=(N+1)*(N+3);
  let p=b.mul(C(1).add(b.scale(2))).mul(A2)
    .sub(C(N+1).mul(C(1).add(b.scale(4))).mul(v).mul(A1));
  let pot=L.mul(C(1).sub(b).add(b.mul(b).scale(2)))
    .sub(C(M,8)).add(b.scale(new Rat(1,4)))
    .add(b.mul(b).scale(new Rat((N+2)*(N+2),2)))
    .sub(b.mul(b).mul(b).scale(5*M)).sub(b.mul(b).mul(b).mul(b).scale(2*M))
    .add(v.mul(v).scale(new Rat(N*N-1,2))).sub(C(1).add(b.scale(4)).mul(V('s')).scale(new Rat(N+1,2)));
  return p.add(pot.mul(A));
}
const rows=[];
for(let j=0;j<13;j++){
  const N=2+4*j,r=recurrence(N),e=expected(N);
  // The earlier Cartesian elimination residual is minus the boundary residual.
  const predicted=e.scale(new Rat(N,(N+1)*(N+3)));
  const difference=r.compatibility_over_h.sub(predicted);
  rows.push({N,identity_verified:difference.m.size===0,difference:difference.str(),...(j===0?{compatibility_over_h:r.compatibility_over_h.str(),normalized_operator:e.str()}:{})});
}
if(rows.some(r=>!r.identity_verified))process.exitCode=1;
console.log(JSON.stringify({method:'independent harmonic-basis exact rational polynomial algebra',checks:rows,
  interpolation_bound:'After dividing h_(N-1)(1), denominators divide (N+1)(N+2)(N+3); clearing them gives degree at most 12 in N (conservative bound). Thirteen distinct samples certify the universal coefficient identity on N=2 mod4.',
  scope:'Necessary first resonant wall compatibility for every leading degree, not sufficient for an actual scattering field'},null,2));


```

## Source: edge_closed_form.js

```javascript
// Closed finite symbolic-in-N formula, independently checked against the derived operator.
// Exact rational polynomial arithmetic; no physical mode truncation.
'use strict';
const {Rat,C,V}=require('./edge_compatibility_general.js');
const D=p=>p.psi().psi().add(p.scale(new Rat(1,4)));
const E=p=>D(p).add(V('L').mul(p));
const rows=[];
for(let j=0;j<13;j++){
 const N=2+4*j,M=(N+1)*(N+3),b=V('b'),v=V('v'),s=V('s'),A=V('A0');
 const c=b.sub(C(1)),d=C(1).sub(b.scale(3));
 const e=C(-11,8).add(b.scale(new Rat(15,2))).sub(b.mul(b).scale(2));
 const f=C(15,8).sub(b.scale(new Rat(35,2))).add(b.mul(b).scale(15));
 const B1=c.mul(A).scale(new Rat(N,2)),q2=E(A).scale(new Rat(-1,4*(N+1)));
 const B2=d.add(c.mul(c).scale(new Rat(N-1,2))).mul(A).scale(new Rat(N,4));
 const alpha=D(A).sub(E(B1)).scale(new Rat(1,4*(N+2)));
 const beta=D(A).scale(new Rat(1,8*(N+1)));
 const B3=A.mul(e.scale(N).add(c.mul(d).scale(N*(N-1))).add(c.mul(c).mul(c).scale(new Rat(N*(N-1)*(N-2),12))))
  .add(B1.mul(c.mul(c)).scale(new Rat(N*(N+1),2))).sub(c.mul(B2).scale(2*(N+2)))
  .add(c.mul(q2).scale(2*N)).sub(alpha.scale(4)).add(beta.scale(4)).scale(new Rat(1,4));
 const traceQ=E(B2).neg().add(D(B1)).sub(D(A).scale(new Rat(3,4))).scale(new Rat(-2,N+3))
  .add(D(A).scale(new Rat(-1,2*(N+1))));
 const residual=traceQ
  .add(A.mul(f.scale(N).add(c.mul(e).add(d.mul(d).scale(new Rat(1,2))).scale(N*(N-1)))
    .add(c.mul(c).mul(d).scale(new Rat(N*(N-1)*(N-2),4)))))
  .add(B1.mul(c.mul(d).scale(N*(N+1)).add(c.mul(c).mul(c).scale(new Rat(N*(N+1)*(N-1),6)))))
  .sub(d.mul(B2).scale(2*(N+2))).add(q2.mul(d.scale(2*N).add(c.mul(c).scale(N*(N+1)))))
  .sub(c.mul(B3).scale(4*(N+3))).add(c.mul(alpha.scale(-4).add(beta.scale(4*(N+1)))));
 const pot=V('L').mul(C(1).sub(b).add(b.mul(b).scale(2))).sub(C(M,8)).add(b.scale(new Rat(1,4)))
  .add(b.mul(b).scale(new Rat((N+2)*(N+2),2))).sub(b.mul(b).mul(b).scale(5*M))
  .sub(b.mul(b).mul(b).mul(b).scale(2*M)).add(v.mul(v).scale(new Rat(N*N-1,2)))
  .sub(C(1).add(b.scale(4)).mul(s).scale(new Rat(N+1,2)));
 const op=b.mul(C(1).add(b.scale(2))).mul(V('A2'))
  .sub(C(1).add(b.scale(4)).mul(v).mul(V('A1')).scale(N+1)).add(pot.mul(A));
 const diff=residual.sub(op.scale(new Rat(N,M)));
 rows.push({N,identity_verified:diff.m.size===0,difference:diff.str()});
}
if(rows.some(r=>!r.identity_verified))process.exitCode=1;
console.log(JSON.stringify({method:'exact closed-form coefficient reconstruction from the full harmonic recurrence',checks:rows,
scope:'The arbitrary-N certificate requires the denominator and degree proof in JET_COMPATIBILITY.md; finite physical modes are not used.'},null,2));


```

## Source: geometry_moments_shifted.js

```javascript
// Exact sphere moments prove distinct centered second moments for the finite family.
'use strict';
const {Rat,Poly,C,V,zero}=require('./edge_compatibility.js');
// Reuse formal variable slots: b=x, v=y, L=z, A0=tau. No psi operator is used.
const x=V('b'),y=V('v'),z=V('L'),tau=V('A0');
function pow(p,n){let r=C(1);while(n--)r=r.mul(p);return r;}
function df(n){let p=1n;for(let j=n;j>0;j-=2)p*=BigInt(j);return p;}
function average(p){let out=zero();for(let[k,c]of p.m){let e=k.split(',').map(Number);if(e[0]%2||e[1]%2||e[2]%2)continue;let factor=new Rat(df(e[0]-1)*df(e[1]-1)*df(e[2]-1),df(e[0]+e[1]+e[2]+1));e[0]=e[1]=e[2]=0;let term=new Poly(new Map([[e.join(','),c.mul(factor)]]));out=out.add(term);}return out;}
function interval(p,lo,hi){let lower=new Rat(0),upper=new Rat(0);for(let[k,c]of p.m){let e=k.split(',').map(Number);if(e.some((n,i)=>i!==3&&n))throw Error('non-tau variable');let l=new Rat(1),u=new Rat(1);for(let j=0;j<e[3];j++){l=l.mul(lo);u=u.mul(hi);}if(c.n>=0n){lower=lower.add(c.mul(l));upper=upper.add(c.mul(u));}else{lower=lower.add(c.mul(u));upper=upper.add(c.mul(l));}}return {lower:lower.str(),upper:upper.str(),strict_positive:lower.n>0n,strict_negative:upper.n<0n};}
const rho=C(1).add(x).add(pow(x,2).scale(new Rat(1,10))).add(pow(x,4).scale(new Rat(2,5))).add(tau.mul(pow(x,2)).mul(y).mul(z));
const volume=average(pow(rho,3)).scale(new Rat(1,3));
const first=average(x.mul(pow(rho,4))).scale(new Rat(1,4));
const xx=average(pow(x,2).mul(pow(rho,5))).scale(new Rat(1,5));
const yy=average(pow(y,2).mul(pow(rho,5))).scale(new Rat(1,5));
const yz=average(y.mul(z).mul(pow(rho,5))).scale(new Rat(1,5));
const diffPlus=volume.mul(xx.sub(yy).sub(yz)).sub(first.mul(first));
const diffMinus=volume.mul(xx.sub(yy).add(yz)).sub(first.mul(first));
const lo=new Rat(1,40),hi=new Rat(1,20);
const items={volume,first_x:first,second_xx:xx,second_yy:yy,second_yz:yz,
  volume_times_centered_x_minus_plus:diffPlus,volume_times_centered_x_minus_minus:diffMinus};
console.log(JSON.stringify({method:'exact polynomial sphere moments with rational interval bounds',normalization:'integrals divided by4pi; a=1, without loss for sign tests; A0=tau',tau_interval:['1/40','1/20'],
  moments:Object.fromEntries(Object.entries(items).map(([n,p])=>[n,{polynomial:p.str(),interval:interval(p,lo,hi)}])),
  interpretation:'The centroid lies on e1. Covariance is diagonal in(e1,(e2+e3)/sqrt2,(e2-e3)/sqrt2). Positive second_yz separates the latter two; nonzero signed differences separate the first. Three distinct centered second moments rule out any continuous rotation axis.'},null,2));


```

## Raw exact output: evidence/general_edge_compatibility.json

```json
{
  "exact": true,
  "variables": [
    "b",
    "v",
    "L",
    "s",
    "t",
    "u",
    "A0",
    "A1",
    "A2",
    "A3",
    "A4",
    "A5",
    "A6",
    "A7",
    "A8",
    "A9"
  ],
  "results": [
    {
      "leading_degree": 2,
      "boundary_graph_coefficients": [
        "1",
        "-1 + 1*b",
        "1 + -3*b",
        "-11/8 + 15/2*b + -2*b^2",
        "15/8 + -35/2*b + 15*b^2"
      ],
      "recurrence": [
        {
          "degree": 3,
          "rank": 2,
          "unknown_count": 2,
          "compatibility": []
        },
        {
          "degree": 4,
          "rank": 3,
          "unknown_count": 3,
          "compatibility": []
        },
        {
          "degree": 5,
          "rank": 3,
          "unknown_count": 3,
          "compatibility": []
        },
        {
          "degree": 6,
          "rank": 3,
          "unknown_count": 4,
          "compatibility": [
            "1/4*A0 + 1/5*s*A0 + -2/15*L*A0 + 2/5*v*A1 + -1/5*v^2*A0 + -2/15*b*A2 + -1/30*b*A0 + 4/5*b*s*A0 + 2/15*b*L*A0 + 8/5*b*v*A1 + -4/15*b^2*A2 + -16/15*b^2*A0 + -4/15*b^2*L*A0 + 10*b^3*A0 + 4*b^4*A0"
          ]
        }
      ],
      "first_corrections": {
        "2": [
          "1*A0",
          "-1*A0"
        ],
        "3": [
          "-3/2*A0 + 1*b*A0",
          "7/2*A0 + -3*b*A0"
        ],
        "4": [
          "-1/12*A2 + 77/48*A0 + -1/12*L*A0 + -5/2*b*A0 + 1/4*b^2*A0",
          "-51/8*A0 + 27/2*b*A0 + -3/2*b^2*A0",
          "1/12*A2 + 37/48*A0 + 1/12*L*A0 + -2*b*A0 + 1/4*b^2*A0"
        ]
      }
    },
    {
      "leading_degree": 6,
      "boundary_graph_coefficients": [
        "1",
        "-1 + 1*b",
        "1 + -3*b",
        "-11/8 + 15/2*b + -2*b^2",
        "15/8 + -35/2*b + 15*b^2"
      ],
      "recurrence": [
        {
          "degree": 7,
          "rank": 4,
          "unknown_count": 4,
          "compatibility": []
        },
        {
          "degree": 8,
          "rank": 5,
          "unknown_count": 5,
          "compatibility": []
        },
        {
          "degree": 9,
          "rank": 5,
          "unknown_count": 5,
          "compatibility": []
        },
        {
          "degree": 10,
          "rank": 5,
          "unknown_count": 6,
          "compatibility": [
            "-3*A0 + -4/3*s*A0 + 8/21*L*A0 + -8/3*v*A1 + 20/3*v^2*A0 + 8/21*b*A2 + 2/21*b*A0 + -16/3*b*s*A0 + -8/21*b*L*A0 + -32/3*b*v*A1 + 16/21*b^2*A2 + 256/21*b^2*A0 + 16/21*b^2*L*A0 + -120*b^3*A0 + -48*b^4*A0"
          ]
        }
      ],
      "first_corrections": {
        "6": [
          "1*A0",
          "-15*A0",
          "15*A0",
          "-1*A0"
        ],
        "7": [
          "-7/2*A0 + 3*b*A0",
          "141/2*A0 + -63*b*A0",
          "-225/2*A0 + 105*b*A0",
          "43/2*A0 + -21*b*A0"
        ],
        "8": [
          "-1/28*A2 + 797/112*A0 + -1/28*L*A0 + -27/2*b*A0 + 15/4*b^2*A0",
          "1/2*A2 + -184*A0 + 1/2*L*A0 + 735/2*b*A0 + -105*b^2*A0",
          "3405/8*A0 + -1785/2*b*A0 + 525/2*b^2*A0",
          "-1/2*A2 + -158*A0 + -1/2*L*A0 + 693/2*b*A0 + -105*b^2*A0",
          "1/28*A2 + 589/112*A0 + 1/28*L*A0 + -12*b*A0 + 15/4*b^2*A0"
        ]
      }
    },
    {
      "leading_degree": 10,
      "boundary_graph_coefficients": [
        "1",
        "-1 + 1*b",
        "1 + -3*b",
        "-11/8 + 15/2*b + -2*b^2",
        "15/8 + -35/2*b + 15*b^2"
      ],
      "recurrence": [
        {
          "degree": 11,
          "rank": 6,
          "unknown_count": 6,
          "compatibility": []
        },
        {
          "degree": 12,
          "rank": 7,
          "unknown_count": 7,
          "compatibility": []
        },
        {
          "degree": 13,
          "rank": 7,
          "unknown_count": 7,
          "compatibility": []
        },
        {
          "degree": 14,
          "rank": 7,
          "unknown_count": 8,
          "compatibility": [
            "20*A0 + 80/13*s*A0 + -160/143*L*A0 + 160/13*v*A1 + -720/13*v^2*A0 + -160/143*b*A2 + -40/143*b*A0 + 320/13*b*s*A0 + 160/143*b*L*A0 + 640/13*b*v*A1 + -320/143*b^2*A2 + -11520/143*b^2*A0 + -320/143*b^2*L*A0 + 800*b^3*A0 + 320*b^4*A0"
          ]
        }
      ],
      "first_corrections": {
        "10": [
          "1*A0",
          "-45*A0",
          "210*A0",
          "-210*A0",
          "45*A0",
          "-1*A0"
        ],
        "11": [
          "-11/2*A0 + 5*b*A0",
          "595/2*A0 + -275*b*A0",
          "-1755*A0 + 1650*b*A0",
          "2415*A0 + -2310*b*A0",
          "-1695/2*A0 + 825*b*A0",
          "111/2*A0 + -55*b*A0"
        ],
        "12": [
          "-1/44*A2 + 2925/176*A0 + -1/44*L*A0 + -65/2*b*A0 + 45/4*b^2*A0",
          "1*A2 + -8493/8*A0 + 1*L*A0 + 4235/2*b*A0 + -1485/2*b^2*A0",
          "-15/4*A2 + 123345/16*A0 + -15/4*L*A0 + -15675*b*A0 + 22275/4*b^2*A0",
          "-55755/4*A0 + 28875*b*A0 + -10395*b^2*A0",
          "15/4*A2 + 115785/16*A0 + 15/4*L*A0 + -30525/2*b*A0 + 22275/4*b^2*A0",
          "-1*A2 + -7485/8*A0 + -1*L*A0 + 4015/2*b*A0 + -1485/2*b^2*A0",
          "1/44*A2 + 2421/176*A0 + 1/44*L*A0 + -30*b*A0 + 45/4*b^2*A0"
        ]
      }
    }
  ]
}

```

## Raw exact output: evidence/edge_identity_general.json

```json
{
  "method": "independent harmonic-basis exact rational polynomial algebra",
  "checks": [
    {
      "N": 2,
      "identity_verified": true,
      "difference": "0",
      "compatibility_over_h": "-1/4*A0 + -1/5*s*A0 + 2/15*L*A0 + -2/5*v*A1 + 1/5*v^2*A0 + 2/15*b*A2 + 1/30*b*A0 + -4/5*b*s*A0 + -2/15*b*L*A0 + -8/5*b*v*A1 + 4/15*b^2*A2 + 16/15*b^2*A0 + 4/15*b^2*L*A0 + -10*b^3*A0 + -4*b^4*A0",
      "normalized_operator": "-15/8*A0 + -3/2*s*A0 + 1*L*A0 + -3*v*A1 + 3/2*v^2*A0 + 1*b*A2 + 1/4*b*A0 + -6*b*s*A0 + -1*b*L*A0 + -12*b*v*A1 + 2*b^2*A2 + 8*b^2*A0 + 2*b^2*L*A0 + -75*b^3*A0 + -30*b^4*A0"
    },
    {
      "N": 6,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 10,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 14,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 18,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 22,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 26,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 30,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 34,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 38,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 42,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 46,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 50,
      "identity_verified": true,
      "difference": "0"
    }
  ],
  "interpolation_bound": "After dividing h_(N-1)(1), denominators divide (N+1)(N+2)(N+3); clearing them gives degree at most 12 in N (conservative bound). Thirteen distinct samples certify the universal coefficient identity on N=2 mod4.",
  "scope": "Necessary first resonant wall compatibility for every leading degree, not sufficient for an actual scattering field"
}

```

## Raw exact output: evidence/edge_closed_form.json

```json
{
  "method": "exact closed-form coefficient reconstruction from the full harmonic recurrence",
  "checks": [
    {
      "N": 2,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 6,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 10,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 14,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 18,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 22,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 26,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 30,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 34,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 38,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 42,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 46,
      "identity_verified": true,
      "difference": "0"
    },
    {
      "N": 50,
      "identity_verified": true,
      "difference": "0"
    }
  ],
  "scope": "The arbitrary-N certificate requires the denominator and degree proof in JET_COMPATIBILITY.md; finite physical modes are not used."
}

```

## Raw exact output: evidence/geometry_moments_shifted.json

```json
{
  "method": "exact polynomial sphere moments with rational interval bounds",
  "normalization": "integrals divided by4pi; a=1, without loss for sign tests; A0=tau",
  "tau_interval": [
    "1/40",
    "1/20"
  ],
  "moments": {
    "volume": {
      "polynomial": "8035459/9009000 + 109/30030*A0^2",
      "interval": {
        "lower": "128567671/144144000",
        "upper": "32142163/36036000",
        "strict_positive": true,
        "strict_negative": false
      }
    },
    "first_x": {
      "polynomial": "5838101/6435000 + 769/150150*A0^2",
      "interval": {
        "lower": "50297663/55440000",
        "upper": "32693827/36036000",
        "strict_positive": true,
        "strict_negative": false
      }
    },
    "second_xx": {
      "polynomial": "6208047359029/4780561500000 + 32068667/3042175500*A0^2 + 87/5720330*A0^4",
      "interval": {
        "lower": "11124877308284783/8566766208000000",
        "upper": "30231104977201/23279256000000",
        "strict_positive": true,
        "strict_negative": false
      }
    },
    "second_yy": {
      "polynomial": "82887750001/251608500000 + 52362047/11154643500*A0^2 + 1811/223092870*A0^4",
      "interval": {
        "lower": "2822187245843773/8566766208000000",
        "upper": "403641683009/1225224000000",
        "strict_positive": true,
        "strict_negative": false
      }
    },
    "second_yz": {
      "polynomial": "27217337437/669278610000*A0 + 248057/1115464350*A0^3 + 1/7436429*A0^5",
      "interval": {
        "lower": "48724910471/47925964800000",
        "upper": "33498719413/16474550400000",
        "strict_positive": true,
        "strict_negative": false
      }
    },
    "volume_times_centered_x_minus_plus": {
      "polynomial": "178092358251917353/4306807855350000000 + -218703799064178583/6029530997490000000*A0 + -168782686470731/301476549874500000*A0^2 + -6953193486959/20098436658300000*A0^3 + 441555073/334973944305000*A0^4 + -1129307/1218087070200*A0^5 + 12317/478534206150*A0^6 + -109/223315962870*A0^7",
      "interval": {
        "lower": "443830293823774516073/11225890438963200000000",
        "upper": "8968339170945146023/221745983979520000000",
        "strict_positive": true,
        "strict_negative": false
      }
    },
    "volume_times_centered_x_minus_minus": {
      "polynomial": "178092358251917353/4306807855350000000 + 218703799064178583/6029530997490000000*A0 + -168782686470731/301476549874500000*A0^2 + 6953193486959/20098436658300000*A0^3 + 441555073/334973944305000*A0^4 + 1129307/1218087070200*A0^5 + 12317/478534206150*A0^6 + 109/223315962870*A0^7",
      "interval": {
        "lower": "5963506600023045965729/141125479804108800000000",
        "upper": "111045394141223411141/2572599892262400000000",
        "strict_positive": true,
        "strict_negative": false
      }
    }
  },
  "interpretation": "The centroid lies on e1. Covariance is diagonal in(e1,(e2+e3)/sqrt2,(e2-e3)/sqrt2). Positive second_yz separates the latter two; nonzero signed differences separate the first. Three distinct centered second moments rule out any continuous rotation axis."
}

```

# Main submitted scoped theorem

## statement

# Submitted scoped theorem: all-scale reflected-curvature obstruction

Fix k>0 and d in S^2. The incident field is the unchanged coefficient-one plane p(x)=exp(i*k*d.x). Choose an orthonormal frame e1,e2,e3 with e3=d and e1 perpendicular to d. Let R be reflection negating the e1 coordinate. For any finite a>0, real tau in[1/40,1/20], and real eta in C-infinity(S^2) with support in {|omega1|>=1/4} and ||eta||_infinity<=1/10, define

    F_plus/minus(omega)=1 +/- omega1+omega1^2/2
        -(2/5)*omega1^2*(1-omega1^2)+tau*omega1^2*omega2*omega3,
    rho_plus=a*(F_plus+eta),
    rho_minus=a*(F_minus+eta composed with R),
    D_plus/minus={r*omega:omega in S^2, 0<=r<rho_plus/minus(omega)}.

The radial notation includes the origin. Let U_j=p+s_j be the actual Helmholtz solution on the whole own exterior G_j=R^3 minus closure(D_j), zero on every actual material wall, with s_j alone outgoing and s_j(r theta)=exp(ikr)f_j(theta)/(4pi r)+O(r^-2).

Then f_plus is not equal to f_minus. This holds at every scale k*a>0, for every allowed smooth control eta, with no derivative-size restriction on eta, no simple-eigenvalue or nonresonance assumption, and no angular truncation.

Both materials are finite, smooth and one-sided, path connected and simply connected, with connected full boundaries and own exteriors: they satisfy SC and CB. They are nonnested and have no common relatively open wall. Their boundaries intersect exactly on x1=0, x2^2+x3^2=a^2, at constant normal angle pi/2. The materials themselves overlap and both contain the open ball B_(47a/160)(0). Their entire common fluid is connected. The points a*e1 and -a*e1 are opposite non-diagonal witnesses. When eta=0, each body has no continuous rotation axis.

Equivalently, on the whole fluid sphere Sigma={|x|=3a}, let C_j be the complete interior Helmholtz Cauchy relation of H^1 fields in B_(3a) minus closure(D_j), with zero trace on every material wall. The relation includes all zero-outer-trace Dirichlet modes. Let Lambda_out be the complete outgoing exterior-sphere DtN and b_p=(partial_r-Lambda_out)p. There is no common trace g with realizing fields such that (g,Lambda_out*g+b_p) belongs to both C_plus and C_minus. The full affine same-data matching set is empty, including at every interior resonance.

This is a scoped family obstruction. It does not prove general CB/SC uniqueness and does not construct an equal-data pair. Historical E, common-wall propagation, and constant-rational-angle conclusions are not resubmitted as new claims.


## proof

Lemma R1 establishes the actual positive finite materials, their SC/CB topology, witnesses, contact circle, common fluid and the eta=0 moment assertion. If their actual complete farfields agreed, Lemma R2 and dependency D0 would give a nonzero smooth periodic leading amplitude A at some finite N=2 mod4. Lemma R3 and the complete generalized jet derivation force its exact differential equation. Lemma R4 gives a strictly positive periodic energy for every such N and every lambda=(ka)^2>0, a contradiction. This proves unequal complete actual farfields for the entire allowed controlled family. The full Cauchy-relation construction and gluing proof above are equivalent to equal actual data without discarding interior kernels; therefore the affine matching set is empty even at resonance. No broader target resolution follows.
