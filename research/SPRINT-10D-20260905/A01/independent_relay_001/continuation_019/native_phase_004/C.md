# Carrying proof: the particular LOG trial has all formal boundary coefficients zero

This is supplied to repair the missing dependency reported in resp2. It is the existing phase003 P3/P4/LOG mechanism, restated with its complete needed proof. It is NOT a new finite-order or all-order contribution; M47/M48 overlap remains as recorded in RESEARCH_MAP. Arbitrary choices of higher quadratics in A2's universal obstruction need not have this formal field compatibility. The particular recursively chosen coefficients below do.

## 1. The full interpolation and its function class

Use the first field W, real velocities v_R, q0, a,b and radial functions proved in F.md. Consider finite sums of angular functions s^|m| g_m(mu)exp(i m phi), where each g_m is entire of finite exponential type. This class is closed under products: the difference |m_1|+|m_2|-|m_1+m_2| is a nonnegative even integer, so extra powers of s are polynomials in mu. It is closed under complex conjugation on the real sphere.

In a fixed azimuthal order, this class is equivalently factorially bounded associated-Legendre coefficients, up to changing constants and fixed polynomial factors of l. One direction follows from the explicit coefficients of Legendre polynomials, whose absolute sum is bounded by a polynomial times 3^l: a series with coefficients C A^l/l! and its fixed derivatives defines an entire finite-type function of mu after removal of the pole factor. For the other direction, project after subtracting the Taylor polynomial of g_m of degree l-|m|-1. With the associated-Legendre weight (1-mu²)^|m|, this polynomial is orthogonal to the lth term. Cauchy's estimate on a circle of radius proportional to l bounds the Taylor remainder by C B^l/l!, after enlarging B to absorb the fixed projection normalization and polynomial factors. The elementary estimate follows from |g(z)|<=C exp(A|z|) and optimizing exp(AR)R^-l at R proportional to l. All normalizations at a fixed m contribute only factorial ratios of fixed order, hence polynomial factors in l. This also proves smoothness at the poles.

The first W and all its fixed radial derivatives at either sphere belong to this class: F.md gives |G_l|<=C A^l/l!, the exact K coefficient formula, the complete plane expansion, and the radial h_l recurrence. Fixed radial derivatives of the constructed fields below multiply their boundary estimates by at most a fixed polynomial and a fixed geometric factor in l, so they stay in this class as well.

For two such angular traces T_a,T_b, the only shell resonance is l=1. For l>=2 this is proved by the ground-state transform in G.md Section 2. For l=0, the one-dimensional Dirichlet solution requires b-a in pi Z. The first root is in (pi,3pi/2), the second in (2pi,5pi/2), so pi/2<b-a<3pi/2; the only possibility is b-a=pi. But tan a=a, tan b=b and periodicity of tan would then give a=b, a contradiction. At l=1 the root Wronskian gives

    t_1=h_1(b)/h_1(a)=a² kappa_a/(b² kappa_b) in R.

Thus when T_(b,1m)=t_1 T_(a,1m), full interpolation is

    a_lm=[T_(b,lm)-t_l T_(a,lm)]/[j_l(b)-t_l j_l(a)],
    b_lm=[T_(a,lm)-a_lm j_l(a)]/h_l(a), l!=1;
    a_1m=0, b_1m=T_(a,1m)/h_1(a).                   (C1)

Every denominator in (C1) is nonzero by the preceding argument. F.md's radial series give j_l(R)=R^l/(2l+1)!!(1+O(1/l)), y_l(R)=-(2l-1)!! R^(-l-1)(1+O(1/l)), and consequently j_l(b)-t_l j_l(a)=j_l(b)(1+O((a/b)^(2l+1))). For clarity these asymptotics also follow directly from the displayed series in F.md: the first correction to the normalized j series is O(1/l), with subsequent ratios O(1/l); in the normalized y series the positive finite part has the same estimate and the remaining factorial tail tends to zero faster than a geometric sequence. Hence the regular coefficients a_lm in (C1) have at most geometric growth. Their solid-harmonic j_l expansion is entire on C³, because its leading factor 1/(2l+1)!! dominates that growth on every spatial compact and its remaining radial power series is locally uniformly bounded.

The outgoing coefficients b_lm multiplied by (2l-1)!! are factorially bounded up to a geometric factor. The exact finite h_l formula in F.md then proves normal convergence on C* times Q: on epsilon<=|r|<=M, |h_l(r)|<=C_(epsilon,M)(2l-1)!! epsilon^-l, and each fixed angular order has a polynomial-harmonic bound C_M^l times a fixed polynomial in l on each angular compact. Every derivative converges by the same estimates or Cauchy's formula. On the real domain it is a smooth Helmholtz field for r>0 and outgoing, using the uniform finite-h_l Sommerfeld estimate already proved in F.md. Thus (C1) supplies an ACTUAL entire part e and an ACTUAL outgoing part s, with both full boundary traces and all fixed radial derivative estimates. This is not an interpolation of finitely many harmonics.

## 2. Exact all-order recursion

Let u_0=q0,u_1=W and f_(R,1)=v_R. Suppose u_j=e_j+s_j, j<n, and real wall coefficients f_(R,j), j<n, have made every boundary coefficient of order below n zero. Define the finite actual fields and temporary walls

    U^<=sum_(j=0)^(n-1)t^j u_j,
    rho_R^<=R+sum_(j=1)^(n-1)t^j f_(R,j),
    F_(R,n)=-[t^n]U^<(rho_R^< theta).               (C2)

These coefficient extractions are finite products of the preceding fields' radial derivatives and wall coefficients. They belong to the class in Section 1. On the real shell between the temporary graphs U^< is an actual Helmholtz solution for each small real t. Its conserved current Im(conjugate(U^<)grad U^<) has zero total flux across that shell. On either graph its trace first occurs at order t^n, its normal derivative is kappa_R Psi+O(t), and its area factor is R²+O(t) relative to dOmega. The t^n coefficient of the exact flux identity is therefore

    Im integral conjugate(Psi)
               [b² kappa_b F_(b,n)-a² kappa_a F_(a,n)]dOmega=0. (C3)

No variation of normal or area contributes at this order because it multiplies a trace with all lower coefficients zero.

Set c=(b² kappa_b²)^(-1)integral theta[b² kappa_b F_(b,n)-a² kappa_a F_(a,n)]. Equation (C3) is Im c_x=Re c_y. Take f_(a,n)=0 and

    f_(b,n)=15(3 Re c_x-Im c_y)x²/(32pi)+15 Im c_x xy/(4pi)
      +15(3 Im c_y-Re c_x)y²/(32pi)+15 Re c_z xz/(4pi)+15 Im c_z yz/(4pi).

The exact fourth sphere moments, evaluated explicitly in G.md (14), show integral theta Psi f_(b,n)=c. Consequently

    T_(R,n)=F_(R,n)-kappa_R Psi f_(R,n)

satisfies the COMPLETE l=1 compatibility for (C1). Apply (C1) to define u_n=e_n+s_n. Then u_n(R)+kappa_R Psi f_(R,n)=F_(R,n), precisely the next full Taylor boundary equation. Its function class is preserved by Section 1. This proves induction for every n, yielding one compatible formal sequence with all f_(a,n)=0 and f_(b,n) real quadratic, n>=2. At n=2, (C2) is exactly the F_R and quadratic (19) in A2, including the scale of Taylor coefficients.

Every coefficient f_(R,n) vanishes at both poles: this is explicit in v_R and the five quadratic monomials. Inductively u_n(R,+/-e_z)=0 as well, since evaluating (C2) at a pole simply evaluates a polynomial of degree n-1 at the fixed radius R and gives zero nth coefficient. These are full-sphere identities with no deleted poles.

## 3. Simultaneous smooth LOG realization and its full formal trace

Let gamma_(R,n) be the formal coefficients (20). At each order they are finite real polynomials in the previous f_(R,j), so they are entire angular and vanish at the poles. Formal exp and log are inverse power series about their constant terms; hence R exp(sum t^n gamma_(R,n)) has precisely the radius coefficients f_(R,n).

Take the real Frechet space of tuples z_n=(e_n,b_n,gamma_(a,n),gamma_(b,n)), n>=2. Use increasing seminorms p_m including uniform norms of the entire components on polydiscs of radius m and the first m outgoing coefficient norms sum A^l(2l-1)!!|b_lm|, with A=1,...,m. This is complete: compact-uniform holomorphic limits are holomorphic, derivatives converge on smaller compacts by Cauchy's formula, the Helmholtz equation and reality conditions are closed, and weighted l1 spaces are complete. All z_n have finite seminorms by Section 1.

For an explicit cutoff, let eta(x)=exp(-1/x) for x>0 and 0 otherwise, and chi(s)=eta(1-s²)/[eta(1-s²)+eta(s²-1/4)]. It is smooth, equal to 1 for |s|<=1/2 and 0 for |s|>=1; the denominator is positive and repeated derivatives of eta vanish at zero. Define

    M_n=max_(0<=j<=n-1) sum_(r=0)^j binom(j,r)
                         n!/(n-j+r)! ||chi^(r)||_infinity,
    epsilon_n=min(2^-n,2^-n/(1+M_n p_n(z_n))).        (C4)

Leibniz' rule on |t|<=epsilon_n gives, for j<=n-1,m<=n,

    sup_t p_m(partial_t^j[chi(t/epsilon_n)t^n z_n])
                 <=M_n p_n(z_n)epsilon_n^(n-j)<=2^-n. (C5)

For each fixed derivative and seminorm the tail thus converges uniformly. Completeness and integration of the derivative series show the sum is C-infinity and has Taylor coefficients z_n, since chi equals 1 near zero. This proves the Frechet Borel realization directly; no external summation theorem is assumed. Any smaller positive epsilon_n also satisfies these bounds. At each t!=0 only finitely many terms are present, since epsilon_n<=2^-n.

Set

    q(t)=q0+t(p-q0)+sum_(n>=2)chi(t/epsilon_n)t^n e_n,
    s(t)=t[W-(p-q0)]+sum_(n>=2)chi(t/epsilon_n)t^n s_n,
    g_R(t)=t v_R/R+sum_(n>=2)chi(t/epsilon_n)t^n gamma_(R,n),
    rho_R(t)=R exp(g_R(t)), U_trial=q+s.             (C6)

All components have their exact formal jets. The q component is globally entire, the s component is outgoing on r>0 and holomorphic on C* times Q, and the graph radii are nonzero entire-angular functions. On the real sphere positivity and strict nesting hold on one small interval, by continuity and the base gap. The chain rule in smooth compact topologies now shows that EVERY Taylor coefficient of U_trial(rho_R theta) is the coefficient constructed in Section 2 and hence is zero. At every actual t its residual is holomorphic on Q by composition; the radius has a positive minimum in modulus and finite maximum on each compact. It is flat in every real-sphere smooth norm. The pole radii and exact pole trace zeros hold term by term even away from zero.

This proves the precise contextual statement needed in A2: the particular actual LOG realization has a compatible full formal boundary jet. It does not claim compatibility for arbitrary higher quadratics, which A2's separate obstruction is free to quantify over. It does not assert exact nonzero-parameter zero walls, a nonlinear inverse, or original single-plane equality. The cutoff proof also gives q(1)=p because epsilon_n<=1/4; it supplies no admissible equal-data endpoint. Reproduction of physical obstacle sources and direct scattering remainders are unnecessary for this formal-trace dependency and are not used as unstated premises here.

The normalization respects the original fixed k,d exactly. Choose an orthogonal O with O e_z=d and put y=k O^T x. Pull back every field by this map and scale each radial obstacle by 1/k and O. Then (Delta_x+k²)U(y)=k²(Delta_y+1)U(y), the plane is exp(i y_z)=exp(i k x.dot.d) with coefficient one, and all zero-wall identities and admissibility are preserved. If s(y)=exp(i|y|)F(hat y)/|y|+O(|y|^-2), its physical far field is F(O^T hat x)/k. Thus all auxiliary assertions can be interpreted at the original fixed k,d, without asserting an original counterpair or uniqueness theorem.
