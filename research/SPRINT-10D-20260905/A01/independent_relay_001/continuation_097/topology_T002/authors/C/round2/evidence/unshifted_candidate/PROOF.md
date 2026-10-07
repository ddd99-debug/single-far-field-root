# Proof of the round2 scoped author candidate

This proof concerns exactly STATEMENT.md, not general CB/SC uniqueness. No independent review or service verification has been performed by this author. The finite geometry, actual fixed incident wave, all angular modes and every material wall are retained.

# Lemma R1: finite geometry, discrete symmetry, and common fluid

## statement

For a>0 and tau in[1/16,1/8], the two radial materials in STATEMENT.md are legal SC and CB, reflected and nonnested, and their whole common fluid is connected. Their boundary crossing is a circle with normal angle pi/2 and no shared open wall. They have no continuous rotation axis.

## proof

Write w=omega1. Since |omega2*omega3|<=(1-w^2)/2, one has |w^2*omega2*omega3|<=1/8. Hence

    rho±/a>=1-|w|+(1/2)w^2-1/64>=31/64,
    rho±/a<=1+1+1/2+1/64=161/64.

Both walls are positive C-infinity radial graphs. Their angular parameterizations are smooth embeddings, because the tangential component of the derivative is rho times the corresponding angular vector. The radial inside/outside is one-sided. Each material contracts to the origin along radial segments; it is path connected and simply connected. Each boundary is a parameterized sphere. Each own exterior, and also the common exterior

    E={r*omega:r>max(rho+(omega),rho-(omega))},

has radial escape to the sphere of radius3a; thus each is connected and E is precisely the unbounded common-fluid component. There is no hidden common fluid.

Reflection R negates w and fixes omega2,omega3, so D-=R D+. The difference rho+-rho-=2aw changes sign and vanishes exactly at w=0. This proves nonnesting and identifies the only intersection as the circle of radius a in the plane x1=0; there is no shared open wall. At that circle the spherical gradients of rho± are ±a e1. The outward normals are (omega∓e1)/sqrt2, with dot product0. The crossing is transverse with normal angle pi/2, and every common exterior sector is accessible by the already proved radial escape.

For completeness, absence of any continuous rotation axis is checked without guessing the axis. Reflection swapping x2,x3 and simultaneous negation of x2,x3 are exact symmetries of either individual body. Its centroid is therefore on the e1 axis, and its centered second-moment tensor is diagonal in the frame e1,(e2+e3)/sqrt2,(e2-e3)/sqrt2.

Set a=1 for this sign calculation and divide integrals by4pi. If rho=rho+, the normalized volume, first moment and uncentered second moments are

    V=(1/3)average_S2 rho^3, M1=(1/4)average_S2 omega1*rho^4,
    T_ij=(1/5)average_S2 omega_i*omega_j*rho^5.

Here average_S2 is the usual sphere average (so these formulae define the integrals divided by4pi). The exact even monomial average is

    average omega1^(2i)omega2^(2j)omega3^(2l)
        =(2i-1)!!(2j-1)!!(2l-1)!!/[2(i+j+l)+1]!!,

and an odd exponent gives zero; (-1)!!=1. This follows by integrating Cartesian Gaussian monomials and then separating the radial integral. It permits a finite rational expansion of every displayed moment.

geometry_moments.js performs those expansions exactly. The raw final output is evidence/geometry_moments_final.json. It proves uniformly for tau in[1/16,1/8] that

    T23>0,
    V*(T11-T22-T23)-M1^2>0,
    V*(T11-T22+T23)-M1^2>0.

For example T23=(35149/720720)tau+(2419/9699690)tau^3+tau^5/7436429, positive throughout the interval. The other two exact polynomials and rational lower bounds are in the raw output. Their signs are checked by bounding each monomial at the two rational endpoints, not by sampled floating-point evaluation. Thus all three centered eigenvalues are distinct. A body invariant under a nontrivial continuous rotation group has its centroid fixed and a centered second-moment tensor with equal eigenvalues on the plane perpendicular to its rotation axis. This contradicts the three distinct values, whatever the alleged axis. Reflection gives the same conclusion for D-.

# Lemma R2: actual reflection-even jets and their nonzero finite order

## statement

If the actual full far fields agree, the field U+ has reflection-even jets at every point of the crossing circle. After the change W=sqrt(1+T)U+ in the dimensionless cylindrical coordinates of JET_COMPATIBILITY.md, there exist N=2mod4, N>=2, and a nonzero smooth periodic complex A(psi) with leading transverse term

    W_N=A(psi)Re(T+iX)^N.

## dependencies

Imported finite-boundary-order statement: let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to it and zero on it. At every graph point at least one finite-order derivative of u is nonzero; there is no uniform order claim. This is Lemma1 in inputs/continuation_076/phase070/dependencies/C033.md, exact SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c. Its complete signed-frequency proof was read. It uses a harmonic lift in dimension4, centers shifted by A*r^2 to obtain a nonnegative graph boundary term, and iterated weighted doubling to contradict a flat jet. The imported object is that complete local lemma and its hypotheses, not C033's old verdict or novelty text. C033 assertion3's rational-angle conclusion alone is not used to infer the present higher-order condition.

## proof

The original plane is invariant under R because e1 is perpendicular to d. Pulling the actual plus field back by R gives a field on the actual minus exterior with the same incident p, zero on the complete minus wall and an outgoing scattered remainder. Exterior Dirichlet uniqueness therefore gives

    U-(x)=U+(Rx), x in G-.

At infinity this gives f-(theta)=f+(Rtheta). Equal full farfields imply U+=U- throughout E. To see the latter without a finite-mode assumption, expand the outgoing difference outside the sphere of radius3a in every spherical harmonic; its coefficients multiply the outgoing h_l^(1)(kr). Vanishing of the complete farfield forces every coefficient to zero. Interior continuation extends zero throughout connected E. Thus U+(Rx)=U+(x) on E, which is itself R-invariant.

The field is smooth to its own wall. Derivatives of the reflection identity on the open common sector have limits at every seam point, so all its seam jets are even in X. A smooth extension can be used to name the ambient derivatives, but its values and PDE in material are never used. The actual one-sided PDE and own-wall trace give all formal identities. In particular the plus wall alone provides W(X,g(X,psi),psi)=0 at the level of its jets; reflection supplies the minus-wall symmetry.

Re U+ is nonzero on every actual open fluid set: otherwise interior continuation would give Re U+=0 in its connected exterior, contradicting Re U+(2pi n*d/k)=1+O(1/n) at infinity. The imported lemma applies at every seam point. Thus not all transverse Taylor coefficient functions can vanish identically on the entire circle; if they did, all psi derivatives of all these coefficients would also vanish, giving a flat full boundary jet. Choose the least transverse degree N with a coefficient function not identically zero. It is finite; no bound on its size is assumed.

The transformed actual PDE is(J1) in JET_COMPATIBILITY.md. All lower transverse terms and their psi derivatives vanish identically. Its lowest-degree equation says the leading transverse polynomial is harmonic in X,T. Evenness in X makes it A(psi)Re(T+iX)^N. Zero on the tangent wall T=X requires cos(N*pi/4)=0. Degree0 is zero by the boundary condition, and degree1 is incompatible with that line. Consequently N=2mod4 and A is nonzero, smooth and2pi-periodic.

# Lemma R3: exact curved-wall necessary equation

## statement

For N and A of Lemma R2, define

    b=tau*cos psi*sin psi, v=b', lambda=(ka)^2, M=(N+1)(N+3),
    a0=b(1+2b), c=1-b+2b^2,
    V_N=-M/8+(8N+9)b/4+(N^2/2+10N+10)b^2
                     -5M b^3-2M b^4+(N^2-1)v^2/2.

Then, on the whole circle,

    a0*A''-(N+1)*a0'*A'+(lambda*c+V_N)A=0.             (R3)

## proof and exact-computation boundary

JET_COMPATIBILITY.md derives the exact wall graph through fifth order from its radial parameter, gives the actual transformed PDE, and states an explicit harmonic-basis recurrence through the first resonant degree N+4. The recurrence preserves the free harmonic part at every order. At orderN+4 that free part vanishes on the tangent wall and cannot change the required compatibility. The computed boundary coefficient equals N*L_N A/[(N+1)(N+3)] after a nonzero normalization, which proves(R3).

The complete recurrence and its exact polynomial-identity check are provided in edge_identity.js and evidence/edge_identity.json. The proof that this is an arbitrary-N certificate, rather than finite-mode evidence, is explicit in JET_COMPATIBILITY.md: after clearing (N+1)(N+2)(N+3), the normalized coefficient difference is a polynomial in N of degree at most12, and it vanishes exactly at13 distinct integers2,6,...,50. The direct Cartesian recurrence in edge_compatibility.js supplies a second formulation at N=2,6,10. No claim about the PDE rests on a small numerical residual. The analytic parts below use only the exact equation(R3), with no bound or cutoff on N.

# Lemma R4: a finite smooth-jet resonance at each b=0

## statement

Fix a rational tau!=0 and an integer N>=2. If a smooth A solves(R3) near a point where b=0 and lambda is transcendental, then A has a zero of order at least N+2 there. The quotient A/a0^(N+2) is smooth across that point.

## proof

At b=0 one has v=±tau!=0, so b is a smooth local coordinate. Write A=F(b). Since v^2=tau^2-4b^2 and b''=-4b, equation(R3) becomes

    b(1+2b)(tau^2-4b^2) F_bb
    +[-4b^2(1+2b)-(N+1)(1+4b)(tau^2-4b^2)] F_b
    +[lambda*(1-b+2b^2)+V_N(b,tau^2-4b^2)]F=0.       (R4)

Every coefficient is a polynomial in b with rational coefficients except for its displayed polynomial dependence on lambda. For finite Taylor coefficients F(b)=sum_j f_j b^j, the coefficient multiplying f_(j+1) in the equation of order b^j is

    tau^2*(j+1)*(j-N-1).

For j=0,...,N it is nonzero. Hence f_j=f_0 P_j(lambda) for j<=N+1, with rational polynomials P_j. Inducting on j shows P_j has degree j and leading coefficient

    1/[tau^(2j)*j!*(N+1)!/(N+1-j)!].

Indeed the only term of highest lambda degree at the next step is lambda*f_j; all other contributions involve lower-index coefficients and have lower degree. At order j=N+1 the coefficient of f_(N+2) is zero. The remaining equation is

    f_0 P_N^res(lambda)=0,

where P_N^res is a rational polynomial of degree N+2 with nonzero leading coefficient

    1/[tau^(2N+2)*((N+1)!)^2].

The notation P_N^res distinguishes this obstruction polynomial from the preceding sequence P_j. Since lambda is transcendental, this nonzero rational polynomial does not vanish. Therefore f_0=0, and the nonresonant recurrences give f_1=...=f_(N+1)=0. This argument requires only finitely many derivatives of the smooth solution, not convergence of its Taylor series and not a black-box Frobenius theorem.

Repeated smooth division by the coordinate b now gives A=b^(N+2) times a smooth function. Since a0=b(1+2b) with 1+2b nonzero nearby, A/a0^(N+2) is smooth. The same argument applies at all four zeros of b around the circle.

# Lemma R5: incompatible global energy bounds

## statement

Let N>=2, 0<tau<=1/8, and suppose A is a nonzero smooth periodic solution of(R3) with a zero of order at least N+2 at all four zeros of b. Then a contradiction follows, for every real lambda. In particular no such A exists.

## proof

Throughout the circle |b|<=tau/2<=1/16, so 1+2b and c=1-b+2b^2 are positive. Set a0=b(1+2b) and define

    B=A/a0^(N+2),
    T_N=M/8-(N+3)(N+5)*tau^2/2.

B is smooth and periodic by the assumed vanishing and smooth division. N+2 is even in the actual application, so a0^(N+2)=|a0|^(N+2); the following computation also works interval by interval. Differentiating gives

    a0*B''+(N+3)*a0'*B'+[lambda*c+Z_N]B=0,
    Z_N=V_N+(N+2)*a0''.

Using b''=-4b, v^2=tau^2-4b^2 and a0''=-4b(1+4b)+4v^2 simplifies this to

    Z_N=-T_N-(8N+23)b/4-(3N^2/2+22N+52)b^2
                         -5M b^3-2M b^4.

Put H_N=-Z_N/c. We claim

    H_N(b)>T_N if b>0, and H_N(b)<T_N if b<0.       (S)

Indeed H_N-T_N=b*J_N(b)/c, where

    J_N(b)=C1+C2*b+5M*b^2+2M*b^3,
    C1=(8N+23)/4+T_N,
    C2=3N^2/2+22N+52-2T_N.

Since tau<=1/8,

    T_N>=(N+3)(15N+11)/128>0,
    C1>=(15N^2+312N+769)/128,
    0<C2<=(81N^2+1352N+3295)/64.

The lower positivity of C2 follows also from T_N<=M/8. Thus J_N>0 for b>=0. For -1/16<=b<=0, dropping the nonnegative quadratic term gives the exact lower bound

    J_N >= C1-C2/16-2M/4096
         >=(77N^2+2284N+5711)/2048>0.

This proves(S) at every order N without an asymptotic estimate.

On each interval between successive zeros of b, the equation for B is exactly

    sign(a0) (|a0|^(N+3)*B')'
       +|a0|^(N+2)*c*(lambda-H_N)*B=0.            (D)

B is not identically zero on any such interval. To justify this across a degenerate endpoint, suppose it vanishes on one interval. Its endpoint value is zero. On the neighboring interval use a coordinate s>=0 measured from the endpoint. There |a0| is comparable to s, B is smooth, and (D) gives

    |B'(s)| <= C*s^(-N-3) integral_0^s t^(N+2)|B(t)|dt
             <= C' sup_(0<=t<=s)|B(t)|.

The boundary term at0 vanishes because |a0|^(N+3)B' tends to zero. Since B(0)=0, taking the supremum in the integrated estimate yields sup|B|<=C's sup|B|. For small s this forces B=0. Ordinary uniqueness away from the endpoint propagates zero across the interval. Repeating would give B=0 everywhere, contradicting A!=0. Thus every positive and negative interval has a nonzero B.

Multiply(D) by conjugate(B), integrate over one interval, and take real parts. All boundary terms vanish: B and B' are bounded while |a0|^(N+3) tends to zero. Both weighted integrals are finite and the weighted |B|^2 denominator is positive. On a positive-a0 interval one obtains

    lambda = [integral |a0|^(N+3)|B'|^2
               +integral |a0|^(N+2)c*H_N|B|^2]
              / integral |a0|^(N+2)c|B|^2 > T_N.

On a negative-a0 interval the kinetic term changes sign, giving

    lambda = [-integral |a0|^(N+3)|B'|^2
               +integral |a0|^(N+2)c*H_N|B|^2]
              / integral |a0|^(N+2)c|B|^2 < T_N.

Strictness follows from(S), positivity of the weight and nonzero B on the interval. The two inequalities contradict each other. This proves the lemma. No lobe eigenvalue was assumed simple, and no modes or resonant kernel were removed.

# Lemma R6: an explicit finite transcendental scale

## statement

The number L=sum_(m>=1)10^(-m!) is transcendental. Therefore lambda=100+L is transcendental and a=sqrt(lambda)/k is a positive finite exact scale, with ka>10.

## proof

The decimal expansion has infinitely many1 digits at factorial positions and unbounded zero gaps, so it is not eventually periodic and L is irrational. Let q_n=10^(n!) and let p_n/q_n be the sum through n. For n>=2 the tail is positive and less than2*10^(-(n+1)!)=2*q_n^(-(n+1)).

If L were algebraic of degree d, take its nonzero irreducible integer polynomial P. For every rational approximation p_n/q_n different from L, P(p_n/q_n) is nonzero and has absolute value at least q_n^(-d). On a fixed bounded interval containing L and all these approximants, the polynomial derivative is bounded by some finite C. The mean value estimate then gives |L-p_n/q_n|>=C^-1*q_n^(-d). This contradicts the displayed upper bound for large n. Thus L is transcendental. A rational translation preserves transcendence, proving the statement without relying on an unverified numerical constant.

# Final scoped theorem

## statement

Fix the original k>0,d in S2 and p(x)=exp(i*k*d.x), coefficient one. Choose an orthonormal frame with e1 perpendicular to d and e3=d. For a>0 and rational tau in[1/16,1/8], let D± be the radial materials with

    rho±(omega)=a[1±omega1+(1/2)omega1^2+tau*omega1^2*omega2*omega3].

Let U±=p+s± be their actual sound-soft fields on their whole own connected exteriors, zero on all actual walls, with s± alone outgoing and complete complex far fields. If those far fields are equal, then (ka)^2 is algebraic over Q. In particular, at tau=1/8 and a=sqrt(100+sum_(m>=1)10^(-m!))/k they are unequal. Both materials are finite nonnested SC and CB with no shared open wall, a constant pi/2 normal-angle crossing circle, connected common fluid and no continuous rotation symmetry.

## proof

Lemma R1 supplies every geometric and topological assertion. Assume equal data and that lambda=(ka)^2 is transcendental. Lemma R2 gives a nonzero smooth periodic leading amplitude A at some finite N=2mod4. Lemma R3 gives its exact curved-edge equation at every point of the circle, with all possible N covered. Lemma R4, applied at each of the four simple zeros of b, forces vanishing of order N+2 there. Lemma R5 contradicts existence of that nonzero A. Therefore equality implies lambda is algebraic. Lemma R6 supplies the explicit transcendental finite scale, completing the exclusion.

## Actual-domain bookkeeping and scope

The two physical fields can, under the hypothesized equality, be glued on G+ union G-, because they agree on their connected overlap. This union is the exterior of the closed material intersection. The two bounded radial difference lobes are mirror images; on either lobe the corresponding actual field is defined in its own exterior and has zero trace on both curved faces by limits from the common fluid. The lobes are bounded Lipschitz domains with a pi/2 edge, and the glued field lies in the corresponding Dirichlet energy class. This is PDE bookkeeping only. The intersection/union is not promoted to a legal smooth SC/CB competitor and no simple lobe spectrum is invoked.

At the enclosing whole sphere of radius3a, the complete original affine condition is (dr-Lambda_out)U=(dr-Lambda_out)p. Its all-mode multipliers and the full resonant relations are written in ORIGINAL_PLANE_MATCHING.md. They are never replaced by homogeneous outgoing total-field data or a freely prescribed even field.

This proof excludes a defined family; it does not solve CB or SC and does not create a matched pair. Algebraic lambda, nonrational tau and other geometries are outside the conclusion. The first open arrow is whether the algebraic-lambda cases can meet the remaining higher-order and actual exterior original-plane Cauchy conditions. All exact source statements and computation artifacts must accompany this proof in any review.
