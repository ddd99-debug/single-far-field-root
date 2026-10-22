# Candidate: finite atomic illumination with nested convex zero loops

Status: ACCEPTED by native fact_submit in continuation round 3 as fact_id d485c004149d13c6, including the exact consecutive-pair kernel. The exact accepted payload is atomic_kernel_submission_round3.json; it clarifies parameter ranges and the Sobolev/kernel definitions without changing the theorem. No predecessors. The original single-plane-wave target remains open.

## Statement

Fix k>0. Write e(alpha)=(cos(alpha),sin(alpha)) for alpha in R/(2*pi*Z). For a distribution g on this circle define its entire incident field
    H_g(x)=<g(alpha), exp(i*k*e(alpha).x)>,
where the pairing is complex-linear, without conjugation. Identify a function g with the distribution g(alpha)dalpha. Let J_0(t)=sum_(q>=0) (-1)^q(t^2/4)^q/(q!)^2, and choose any m>=2 distinct positive zeros t_1<...<t_m of J_0. Put r_j=t_j/k.

For an admissible sound-soft obstacle D, let s_D(x;alpha) be its outgoing scattered field for the coefficient-one incident plane wave exp(i*k*e(alpha).x), let
    K_D(beta,alpha)=lim_(r->infinity) sqrt(r) exp(-i*k*r) s_D(r*e(beta);alpha),
and define the full far-field operator by
    (F_D g)(beta)=<g(alpha),K_D(beta,alpha)>.
Here admissible means nonempty, bounded, connected, open, with connected complete C-infinity one-sided embedded boundary and connected complete exterior R^2\closure(D). The distributional action uses the smooth far-field kernel. For a real number s, use the Fourier definition of H^(-s)(S^1), with Fourier coefficients hat(g)(n)=<g,exp(-i*n*alpha)>; fixed normalization constants in its norm are immaterial. Embed L^2(S^1,dalpha) into H^(-s) in the usual way.

For every epsilon>0 there is an integer M_0 such that, for every even M>=M_0, the positive antipodally symmetric atomic probability measure
    mu_M=(1/M) sum_(ell=0)^(M-1) delta_(2*pi*ell/M)
and its field
    v_M(x)=H_(mu_M)(x)
          =(2/M) sum_(ell=0)^(M/2-1) cos(k*e(2*pi*ell/M).x)
have the following properties.

There exist positive real-analytic 2*pi-periodic functions rho_(j,M), j=1,...,m, satisfying
    max_(0<=a<=2) sup_theta |d^a/dtheta^a (rho_(j,M)(theta)-r_j)| < epsilon.
Each Gamma_(j,M)={rho_(j,M)(theta)e(theta):theta in S^1} is a connected component of the zero set of v_M, is a real-analytic embedded Jordan curve of everywhere positive curvature, and has nonzero gradient of v_M along it. The radial interiors
    D_(j,M)={0} union {r*e(theta):0<r<rho_(j,M)(theta)}
are admissible strictly convex obstacles, and closure(D_(j,M)) is contained in D_(j+1,M).

The same real entire Helmholtz field v_M, with v_M(0)=1, is the actual total field for incident density mu_M at every D_(j,M), and its scattered field is identically zero. Consequently F_(D_(j,M))mu_M=0. For every s>1/2, simultaneously,
    0 != mu_M in H^(-s)(S^1)\L^2(S^1).
Thus for every 1<=i<j<=m,
    ker_(L^2)(F_(D_(j,M))-F_(D_(i,M)))
      is a proper subset of
    ker_(H^(-s))(F_(D_(j,M))-F_(D_(i,M))).
Every annulus D_(j,M)\closure(D_(i,M)) is resonant at k^2: the restriction of v_M is a nonzero smooth Dirichlet eigenfunction.

Moreover, if t_j and t_(j+1) are consecutive positive zeros of J_0, M_0 can be chosen so that the exact kernels for that adjacent pair satisfy
    ker_(H^(-s))(F_(D_(j+1,M))-F_(D_(j,M)))=span_C{mu_M},
    ker_(L^2)(F_(D_(j+1,M))-F_(D_(j,M)))={0}
for every s>1/2. In particular this stronger conclusion applies to every adjacent pair when t_1,...,t_m are the first m positive zeros.

This is a statement about correlated multi-plane-wave illumination and the full distributional operator kernel. It asserts no counterexample to uniqueness for one coefficient-one complex plane wave.

## Proof

1. Radial field and simple zeros.

Define B(x)=(2*pi)^(-1) integral_0^(2*pi) exp(i*k*e(alpha).x) dalpha. Differentiation under the integral shows (Delta+k^2)B=0. Rotation invariance shows B(x)=f(|x|); pairing alpha and alpha+pi shows B is real. Expanding the exponential and integrating powers of cos(alpha) gives
    f(r)=sum_(q>=0) (-1)^q(k^2*r^2/4)^q/(q!)^2=J_0(k*r).
Indeed, the mean of cos(alpha)^(2q) is (2q)!/(2^(2q)(q!)^2), by taking the constant term in ((exp(i*alpha)+exp(-i*alpha))/2)^(2q); odd powers have zero mean. These convergent series also prove real analyticity at the origin and f(0)=1. This agrees with NIST DLMF 10.9.1 and 10.2.2.

For completeness, the required zero statements follow directly. The radial PDE gives J_0''(t)+t^(-1)J_0'(t)+J_0(t)=0 for t>0. A positive zero and a zero derivative at the same point would force this nontrivial solution to vanish by uniqueness for the nonsingular second-order ODE. Thus every positive zero is simple. There are infinitely many: y(t)=sqrt(t)J_0(t) solves
    y''+(1+1/(4*t^2))y=0.
The vector (y'(t),y(t)) never vanishes on t>0. On any half-line t>=t_0>0 choose its continuous argument psi(t), so y=A*sin(psi), y'=A*cos(psi), where A=sqrt(y^2+y'^2)>0. Direct differentiation gives
    psi'=(y'^2+(1+1/(4*t^2))*y^2)/(y^2+y'^2)>=1.
Hence psi crosses infinitely many integer multiples of pi and y has infinitely many positive zeros. At each such zero y' is nonzero. The chosen finite list therefore exists, and f'(r_j)=k*J_0'(t_j) is nonzero. This argument proves precisely the radial simplicity and oscillation used below; it does not assume an asymptotic approximation for a Bessel zero. The result agrees with DLMF 10.21(i).

2. Exact real quadrature and uniform C2 control.

Set alpha_ell=2*pi*ell/M and v_M=M^(-1) sum_ell exp(i*k*e(alpha_ell).x). Evenness of M pairs alpha_ell with alpha_ell+pi and gives the cosine formula in the statement, exactly. Each summand is entire on C^2 and satisfies the real-plane Helmholtz equation, so v_M is real on R^2, entire, and v_M(0)=1.

Here is an explicit quadrature estimate. For a Cartesian multi-index gamma of length p<=2, the alpha derivative of
    D_x^gamma exp(i*k*e(alpha).x)
has absolute value at most k^p(p+k*R) for |x|<=R: differentiating the product of p direction components contributes at most p*k^p, and differentiating the phase contributes at most k^(p+1)*R. Divide the circle into the M intervals [alpha_ell,alpha_ell+2*pi/M]. Integrating the Lipschitz error on each interval proves
    sup_(|x|<=R) |D_x^gamma(v_M-B)(x)|
       <= (pi/M) k^p(p+k*R).
Consequently, with
    C_(k,R)=pi*max_(p=0,1,2) k^p(p+k*R),
the maximum of these Cartesian C2 errors is at most C_(k,R)/M. This is a bound for the complete finite exponential sum against the complete circular integral; there is no truncated scattering calculation.

For use in polar coordinates write V_M(r,theta)=v_M(r*e(theta)). With t(theta)=(-sin(theta),cos(theta)), the first and second polar derivatives of an error E(x) obey
    E_r=e.grad(E),                         E_theta=r*t.grad(E),
    E_rr=e^T Hess(E)e,
    E_rtheta=t.grad(E)+r*e^T Hess(E)t,
    E_thetatheta=-r*e.grad(E)+r^2*t^T Hess(E)t.
Thus, for 0<r<=R, the maximum error in all polar partial derivatives of total order at most two is at most
    eta_M=4*(1+R)^2*C_(k,R)/M.
The numerical factor is a harmless upper bound obtained from |grad(E)|<=sqrt(2) times the Cartesian maximum and ||Hess(E)||<=2 times that maximum. In particular V_M converges to f(r) in polar C2 uniformly on any fixed finite union of radial collars.

3. Complete analytic zero curves and their C2 estimates.

Choose delta>0 so small that the closed intervals
    I_j=[r_j-delta,r_j+delta]
lie in (0,infinity), are pairwise disjoint with positive gaps, and f' has no zero in any I_j. Let R>r_m+delta and put
    c=min_(j,r in I_j)|f'(r)|>0,
    B_2=max_(j,r in I_j)|f''(r)|<infinity.
The derivative f' has a constant sign on each I_j, and f(r_j)=0. The two endpoint values of f on I_j have opposite signs and absolute value at least c*delta.

For sufficiently large even M, eta_M<min(c/2,c*delta/2). On every I_j and every theta, V_(M,r) has the same sign as f' and absolute value at least c/2; V_M has opposite signs at the two endpoints. The intermediate value theorem and strict radial monotonicity therefore give exactly one root
    r=rho_(j,M)(theta) in I_j
for every theta. The real-analytic implicit-function theorem applies because V_(M,r) is nonzero. The unique local functions coincide on overlaps, and uniqueness also identifies the values at theta and theta+2*pi. Hence rho_(j,M) is a globally defined real-analytic periodic function. This proves an entire closed loop, not a family of unrelated local arcs.

At a root, |f(rho)|<=eta_M, so the mean value theorem gives
    |rho-r_j|<=eta_M/c.
Implicit differentiation gives
    rho'=-V_theta/V_r,
    rho''=-(V_thetatheta+2*V_rtheta*rho'+V_rr*(rho')^2)/V_r,
with all V derivatives evaluated at (rho(theta),theta). Because f is independent of theta,
    |rho'|<=2*eta_M/c,
    |rho''|<=(2/c)[eta_M+4*eta_M^2/c
                          +4*(B_2+eta_M)*eta_M^2/c^2].
These bounds hold uniformly for all the finitely many j. They tend to zero and prove the asserted C2 approximation for any prescribed epsilon.

Within the open collar r_j-delta<r<r_j+delta the entire zero set of v_M is precisely this graph; neither boundary circle of the collar contains a zero. The graph has nonzero radial derivative of v_M everywhere, so grad(v_M) is nonzero. The graph is a closed, isolated connected component of the global zero set: a connected subset of the zero set meeting it cannot leave the collar across its zero-free boundary. No condition is placed on other zero components outside these collars.

4. Curvature, nesting, and complete connected geometry.

Suppress j,M and parameterize one graph by gamma(theta)=rho(theta)e(theta). It is injective modulo 2*pi because rho>0 and different angles give different rays. Its velocity has squared norm rho'^2+rho^2>0. It is therefore an embedded Jordan curve. Its signed curvature in this counterclockwise parameterization is
    kappa=(rho^2+2*rho'^2-rho*rho'')/(rho^2+rho'^2)^(3/2).
Enlarge M_0 until |rho-r_j|<r_1/4 and |rho''|<r_1/4 for every j. Then rho>=3*r_1/4 and rho-|rho''|>=r_1/2, so the numerator is at least rho*(rho-|rho''|)>0.

For clarity, positive curvature here gives global strict convexity, not just a local condition. The tangent angle has the continuous lift
    beta(theta)=theta+arg(rho'(theta)+i*rho(theta)),
where the second argument lies in (0,pi) and is periodic. The curvature inequality makes beta strictly increasing, and beta(theta+2*pi)=beta(theta)+2*pi. Each directional projection gamma(theta).a, |a|=1, consequently has exactly one maximum and one minimum: its derivative is |gamma'|cos(beta-arg(a)), whose two zeros have opposite sign changes. At a boundary point the outward-normal projection has a strict local maximum, since the second projection derivative is negative there; it is therefore its unique global maximum. Every tangent line supports the whole curve.

The closed radial interior is the intersection of these supporting half-planes. It is contained in each half-plane because a nonconstant linear function on the closed interior attains its maximum on the boundary. To verify the reverse containment, any point outside the closed interior has a nearest point on its compact boundary; the displacement is normal and points outward (an inward displacement would have points of the interior closer to it). It is excluded by that boundary point's supporting half-plane. Thus the closed interior is convex. The unique maximizing boundary point for every direction excludes boundary line segments, establishing strict convexity.

The set D={0} union {0<r<rho(theta)} is open because it contains a ball about zero; it is bounded and path connected by radial segments. Its complete boundary is exactly the graph, with a smooth one-sided collar, and no other boundary component occurs. Its complete exterior is {r*e(theta):r>rho(theta)}. Any two exterior points can be connected by radial paths to a common sufficiently large circle and an arc of that circle. Thus the full exterior is connected. The separated collars give
    rho_(j,M)(theta)<rho_(j+1,M)(theta)
with a uniform positive gap. Every point of closure(D_(j,M)) is therefore inside D_(j+1,M); compactness also gives positive Euclidean separation between their boundaries. Every intervening annulus is connected: for i<j the map (theta,t)->[(1-t)*rho_(i,M)(theta)+t*rho_(j,M)(theta)]e(theta), with 0<t<1, is a homeomorphism from S^1 times (0,1) onto that annulus.

5. The physical forward operator and radiation uniqueness.

We use the following standard exterior forward statement, in its precise scope: for any bounded Lipschitz D in R^2 with connected exterior, any real k>0, and boundary data f in H^(1/2)(partial D), there is a unique outgoing Helmholtz solution w with trace f. Its boundary-data-to-far-field map
    G_D:H^(1/2)(partial D)->L^2(S^1)
is bounded and injective. This is Albicker--Griesmaier (2020), Monotonicity in inverse obstacle scattering on unbounded domains, Lemma 2.1 specialized to an empty Neumann part, and Theorem 3.2(b); DOI 10.1088/1361-6420/ab98a3. Their radiation condition is sqrt(r)(partial_r w-i*k*w)->0 uniformly in direction. Their far field differs from the one here by the fixed factor c_k=exp(i*pi/4)/sqrt(8*pi*k); this does not change boundedness, injectivity, or any zero. All D_(j,M) have the required connected exterior and smooth boundary. Neither this statement nor its use requires nonresonance in D or in an annulus. We use no monotonicity inequality or inverse single-layer claim.

Here is also the relevant radiation-uniqueness argument, to keep the resonance issue explicit. If an outgoing smooth w has zero Dirichlet trace on partial D, Green's identity on B_R\closure(D) gives
    Im integral_(partial B_R) conjugate(w)*partial_r w ds=0
for every sufficiently large R. In the full Fourier expansion outside a circle, each coefficient w_n(r) solves
    w_n''+r^(-1)w_n'+(k^2-n^2/r^2)w_n=0.
The Sommerfeld condition excludes the incoming solution and gives
    w_n(r)=a_n H_(|n|)^(1)(k*r).
For real t>0, H_n^(1)=J_n+iY_n and
    J_n(t)Y_n'(t)-J_n'(t)Y_n(t)=2/(pi*t).
Hence the displayed imaginary flux is
    2*pi*R*sum_n Im(conjugate(w_n(R))*w_n'(R))
      =4*sum_n |a_n|^2.
The sum identity is justified by Parseval on the two smooth circle traces w and partial_r w; their Fourier product is absolutely summable. All terms are nonnegative, so all a_n vanish. Unique continuation then makes w vanish in the connected exterior. For the constant-coefficient Helmholtz equation this continuation follows, for example, by applying real analyticity of harmonic functions to exp(k*t)w(x) on the connected product domain in R^3. The same flux argument without an inner boundary shows that an entire outgoing Helmholtz solution is zero.

The special-function inputs in this paragraph are exactly DLMF 10.4.3, 10.5.2, and the fixed-integer-order outgoing/incoming asymptotics 10.17.5--6 and 10.17.11--12. On the positive real axis those asymptotics say
    H_n^(1)(t)=(2/(pi*t))^(1/2)exp(i*(t-n*pi/2-pi/4))(1+O(t^(-1))),
    (H_n^(1))'(t)=i*(2/(pi*t))^(1/2)exp(i*(t-n*pi/2-pi/4))(1+O(t^(-1))),
and their complex conjugates for H_n^(2). These are used separately for each fixed n to exclude incoming coefficients; no uniform large-n asymptotic is assumed. The Wronskian is exact for every mode.

Since v_M is an entire Helmholtz solution and vanishes on partial D_(j,M), the total field v_M with scattered field zero solves the actual sound-soft problem for incident field v_M. Alternatively, sum the M actual coefficient-one plane-wave solutions with weights 1/M. Their incident part is v_M, their scattered sum is outgoing, and the total sum has zero trace. Since v_M itself has zero trace, the scattered sum has zero trace and the uniqueness argument makes it identically zero. Taking its full far field gives
    (F_(D_(j,M))mu_M)(beta)=(1/M)sum_ell K_(D_(j,M))(beta,alpha_ell)=0
for every beta. This is the exact action of the distributional extension at the finite atomic measure, not an inference from a finite angular sample of the output.

We also record the operator identity for later use with general g in H^(-s). The map g->H_g is continuous into C^q of every compact set for every fixed q: each x-derivative is pairing against a smooth angular function, whose H^s norm is uniformly bounded when x ranges over a compact set. Therefore the trace map T_D:g->H_g|_(partial D) is bounded H^(-s)->H^(1/2)(partial D). For smooth g, superposition of the forward solutions gives
    F_D g=-G_D T_D g.
The boundedness just established, boundedness of G_D, and smooth-kernel continuity of F_D extend this identity by density to every g in H^(-s). Thus F_D g is the actual scattered far field for incident H_g. Here H_g is also entire: the exponential is an entire function of x with values in every angular Sobolev space, and the distributional pairing preserves that analyticity.

6. Singular input, strict kernel inclusion, and annular resonance.

The Fourier coefficients of mu_M are given by an exact finite geometric sum:
    hat(mu_M)(n)=(1/M)sum_ell exp(-2*pi*i*n*ell/M)
                =1 if M divides n, and 0 otherwise.
Consequently its H^(-s) norm squared is, up to the fixed Fourier normalization,
    sum_(q in Z)(1+M^2*q^2)^(-s),
which is finite for every s>1/2. The L2 Fourier sum instead contains infinitely many terms equal to 1 and diverges. Thus mu_M is a nonzero element of every indicated H^(-s) and is not in L2. The L2 kernel of each operator difference embeds into its H^(-s) kernel because both use the same smooth kernel. The additional vector mu_M proves that the inclusion is strict.

For i<j, v_M vanishes on both complete boundaries of A=D_(j,M)\closure(D_(i,M)), so its restriction is a smooth member of H^1_0(A) satisfying -Delta v_M=k^2 v_M. It is not zero: its nonzero normal derivative at either boundary gives nonzero values on an interior collar of A. Thus k^2 is an actual Dirichlet eigenvalue of each such annulus. These resonances have been retained, not excluded by an inverse.

7. Exact kernel when the chosen zeros are consecutive.

Suppose t_j and t_(j+1) are consecutive positive zeros. In the radial interval (r_j,r_(j+1)), f has a fixed nonzero sign. On the closed middle subinterval [r_j+delta,r_(j+1)-delta] its absolute value has a positive minimum. Increase M_0 so the uniform quadrature error is less than half this minimum for each of the finitely many consecutive pairs considered. In the two collars, the strict radial monotonicity and the unique roots from step 3 give exactly the same interior sign. Therefore v_M has one fixed sign throughout
    A=D_(j+1,M)\closure(D_(j,M)),
and has nonzero normal derivative on both boundary components.

Let s>1/2 and let g in H^(-s) satisfy (F_(D_(j+1,M))-F_(D_(j,M)))g=0. By step 5 it represents actual incidence H_g. Denote the two scattered fields by s_1,s_2. Their far fields agree. On the larger obstacle's exterior, s_1-s_2 is outgoing with zero far field, so the injectivity of its boundary-data-to-far-field map G_(D_(j+1,M)) makes s_1=s_2 there. The smaller obstacle's total field
    U=H_g+s_1
therefore vanishes on both boundaries of A. It is smooth up to these boundaries, by smooth-boundary elliptic regularity for the smooth incident trace, and solves the same Helmholtz equation as v_M in A.

The quotient z=U/v_M is smooth on closure(A). To see this at each boundary, take a smooth inward collar coordinate t>=0. Both U and v_M have zero trace, so
    U=t*a,    v_M=t*b,
with smooth a,b, and b nonzero at t=0 because the normal derivative of v_M is nonzero. Compactness preserves nonvanishing of b on a smaller collar. In the interior v_M never vanishes. These local descriptions give the asserted global smooth quotient.

A direct calculation using the two Helmholtz equations gives
    div(v_M^2 grad(z))=v_M Delta U-U Delta v_M=0.
Multiply by conjugate(z), integrate over A, and integrate by parts. The boundary term is zero because v_M=0 and z,grad(z) are bounded. Thus
    integral_A v_M^2 |grad(z)|^2 dx=0.
The weight is positive in A and A is connected, so z is one complex constant c and U=c*v_M on A. Unique continuation extends this equality to the smaller obstacle's connected exterior. Hence
    H_g-c*v_M=-s_1
there; the left side is an entire Helmholtz solution and the right side is outgoing. The entire outgoing uniqueness argument in step 5 gives H_g=c*v_M throughout R^2.

Finally the distributional Herglotz map is injective, with an elementary proof needing no large-order expansion. If H_a is identically zero, its derivatives at x=0 give <a,e_1(alpha)^p e_2(alpha)^q>=0 for every p,q>=0, since k>0. Each exp(i*n*alpha) is a polynomial in cos(alpha),sin(alpha) for n>=0, and each exp(-i*n*alpha) is also such a polynomial. Thus every Fourier coefficient of a is zero. Smooth Fourier series converge in C-infinity, so a=0 as a distribution. Applying this to a=g-c*mu_M gives g=c*mu_M.

Conversely mu_M is already in the matching kernel. This proves the exact H^(-s) kernel formula. Since no nonzero multiple of mu_M lies in L2, its L2 kernel is zero. All estimates and geometries were chosen independently of s, so these conclusions hold simultaneously for all s>1/2.

## External reference metadata for eventual submission

```json
[
  {
    "key": "NIST-DLMF-Bessel",
    "authors": [
      "NIST Digital Library of Mathematical Functions"
    ],
    "title": "Chapter 10: Bessel Functions",
    "year": 2026,
    "cited_for": "10.2.1–2, 10.9.1, 10.21(i): normalization and simple positive zeros of J_0 (also derived in proof); 10.4.3, 10.5.2, 10.17.5–6, 10.17.11–12: Hankel identities, exact Wronskian and fixed-order radiation asymptotics.",
    "url": "https://dlmf.nist.gov/10",
    "accessed": "2026-10-21",
    "source_status": "Primary online reference read; arXiv theorem queries returned no exact useful hit."
  },
  {
    "key": "AG2020-forward",
    "authors": [
      "Annalena Albicker",
      "Roland Griesmaier"
    ],
    "title": "Monotonicity in inverse obstacle scattering on unbounded domains",
    "year": 2020,
    "doi": "10.1088/1361-6420/ab98a3",
    "cited_for": "Lemma 2.1 with empty Neumann part and Theorem 3.2(b): exterior Dirichlet wellposedness and bounded injective boundary-data-to-far-field map, at every k>0 in dimensions 2 and 3. Applied only in dimension 2; normalization F_current=c_k*F_AG.",
    "url": "https://ianm.math.kit.edu/downloads/rg-ip/griesmaier/monotonicityhelmholtzobstacle.pdf",
    "local_source": "literature/papers/albicker-griesmaier-2020-monotonicity.pdf",
    "read_scope": "Section 2 and Theorem 3.2 with its proof reference; radiation uniqueness also derived in the candidate.",
    "source_status": "Exact primary paper already supplied and read; no exact Matlas hit."
  }
]
```
