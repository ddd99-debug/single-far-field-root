# Proof of the scoped all-scale reflected-curvature exclusion

This author proof concerns exactly STATEMENT.md. No independent reviewer or verifier was called by the author. Prior unshifted proof bytes are preserved in evidence/unshifted_candidate/. The fixed coefficient-one plane, actual zero walls, all modes, and every possible leading order are retained.

# Lemma R1: actual controlled geometry and topology

## statement

For every a>0, tau in[1/40,1/20], and smooth real eta supported in {|omega1|>=1/4} with sup norm at most1/10, the two materials in STATEMENT.md are legal nonnested SC and CB, have connected common fluid, and meet only on the stated right-angle circle. For eta=0 neither body has a continuous rotation axis.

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

# Final scoped theorem

## statement

Fix k>0,d in S2 and p(x)=exp(i*k*d.x), coefficient one. Choose e3=d, e1 perpendicular to d, any finite a>0, real tau in[1/40,1/20], and smooth real eta on S2 with support in {|omega1|>=1/4} and sup norm at most1/10. Define R omega by negating omega1 and

    F±(omega)=1±omega1+omega1^2/2-(2/5)omega1^2(1-omega1^2)
                                    +tau*omega1^2*omega2*omega3,
    rho+=a(F++eta), rho-=a(F-+eta composed with R).

Let D± be the corresponding open radial materials, including the origin, and U± their actual sound-soft exterior fields with this p, zero on every actual wall and with scattered remainders alone outgoing. Their complete complex farfields differ. Both are smooth nonnested SC and CB with connected own exteriors and full boundaries, no shared open wall, connected common fluid and one exposed crossing circle of constant normal angle pi/2. For eta=0 neither body has a continuous rotation axis.

## proof

Lemma R1 supplies all geometric assertions for the full controlled family. Suppose equal full data. Lemma R2 supplies a nonzero smooth periodic A at some finite N=2mod4. Lemma R3 forces its exact curved-edge equation using the unchanged local wall jets. Lemma R4 forbids that A for every possible N and every lambda=(ka)^2>0. This contradiction proves the theorem. It treats the changed geometry's actual response, not a frozen response or shape derivative.

## Physical bookkeeping and limits

ORIGINAL_PLANE_MATCHING.md specifies all common and difference fluids, the actual zero traces on both faces of each lobe, and the full affine outer-sphere relation with every angular mode and every resonant kernel. Only true own-fluid jets and their common-fluid limits are used. Neither material intersection nor union is promoted to a smooth admissible competitor.

This is a family exclusion and a local obstruction, not a resolution of general CB/SC or a matching construction. No unproved mathematical arrow is intended in the scoped author theorem; fresh independent reconstruction remains pending. Exactly one continuing mathematical open arrow is identified in STATEMENT.md. The first packet and all superseded attempts, including arithmetic/tool errors, are preserved.

