# Full second-order repair by a genuine entire incident correction

This is a new author construction. It uses the same physical first-order field as phase 002, not a new seed or a changed original target. The theorem is universal over the explicitly assumed smooth m=0,2 first fields, so existence and a finite inverse certificate for that field are not hidden hypotheses of the conditional assertion. Its nonempty phase-002 application is separate, preserved evidence. The proof does not use the M46 lower bound or any verifier verdict.

## 1. Radial facts and factorial regularity of the actual first jet

Put h_l=j_l+i y_l, t_l=h_l(b)/h_l(a), kappa_R=j_1'(R), xi=a/b. The spherical radial equation, j_0=sin r/r, y_0=-cos r/r and recurrence imply

    j_l y_l'-j_l' y_l=r^-2,
    j_l(R)=R^l/(2l+1)!![1+O(1/l)],
    y_l(R)=-(2l-1)!! R^(-l-1)[1+O(1/l)].                 (1)

The series giving these estimates are

    j_l(R)=R^l/(2l+1)!! sum_(n>=0) (-R²/4)^n/[n!(l+3/2)_n],
    -R^(l+1)y_l(R)/(2l-1)!!=sum_(n>=0) (-R²/4)^n/[n!(1/2-l)_n].

For the first series the leading correction is O(1/l) and subsequent absolute ratios are bounded by C/l. For the normalized second series its first l terms after the leading term are positive, its first correction is R²/[2(2l-1)], and the finite-part successive ratios are <=R²/(2l) for large l. The remaining terms have a factorial tail O(C^l/(l!)²), as seen by writing n=l+s and |(1/2-l)_(l+s)|=(1/2)_l(1/2)_s. Thus (1) is proved at each fixed positive R, uniformly on compact radial intervals. Exact normalization source: NIST DLMF, paper_id=DLMF, formula_ids 10.53.1–2,10.51.2, no arXiv, https://dlmf.nist.gov/10.53 and https://dlmf.nist.gov/10.51. The proof uses the displayed formulas, not an external inverse theorem.

For completeness the radial shell determinant vanishes exactly at l=1. On (a,b), -rj_1(r)>0 is the Dirichlet ground state of -partial_r²+2/r² at eigenvalue one: its ground-state transform gives nonnegative integral of |u'|²+(2/r²-1)|u|² for u in H_0^1. For l>=2 add the strictly positive potential [l(l+1)-2]/r². For l=0 a resonance requires b-a an integer multiple of pi. The root intervals imply pi/2<b-a<3pi/2; equality b-a=pi contradicts tan a=a, tan b=b. Hence

    d_l:=j_l(b)-t_l j_l(a) !=0 for l!=1,
    t_1=a² kappa_a/(b² kappa_b) is real.                (2)

Also by (1), d_l=j_l(b)[1+O(xi^(2l+1))] in modulus-relative form, so |d_l|>=c b^l/(2l+1)!! at large l. None of the finitely many other denominators is divided out without (2).

We need stronger regularity than arbitrary analytic boundary data. Here it follows from the exact first-plane equations, not an assumption. Set K=(1-mu²)partial_mu² and bar(f_a)=KG with G_0=G_1=0. Smooth G has rapid Legendre coefficients and bounded parity tails H_j. Using

    KP_l=-l(l-1)P_l+2 sum_(j<l,l-j even)(2j+1)P_j

and the complete plane expansion gives exactly

    sum_(l>=j+2,l-j even)(t_l-bar(t_j))G_l-i c_j I_jG_j=F_j,
    c_j=j(j-1)/(2j+1), I_j=Im t_j,
    F_j=(i/2)(-i)^j I_j h_j(a).

After differencing, the coefficient of H_(j+2) is

    D_j=t_(j+2)-bar(t_j)+i c_j I_j+i c_(j+2)I_(j+2),

and the other coefficients are -i c_j I_j and -i(2+c_(j+2))I_(j+2). By (1), |D_j|>=c xi^(j+1) eventually, I_j has a bound CB^j/(j!)², and |F_j|<=CB^j/j!. Divide by D_j and use boundedness of H. The row immediately yields |H_(j+2)|<=CB^j/j!. Fixed finite rows and shifts are harmless. Thus G_l and all first boundary coefficients have bounds CA^l/l! times fixed powers of l. The same holds for radial derivatives since h_l'/h_l=O(l+1) at each fixed radius and the plane radial derivative has factorial coefficients.

Consequently f_R/s², A'_R and B'_R/s² are entire functions of mu of finite exponential type. The explicit Legendre coefficients imply this by bounding the sum of absolute coefficients of P_l and its derivatives by a polynomial times 3^l. Products of finitely many such entire functions are again of finite exponential type. Conversely a fixed-order associated-Legendre expansion of s^m times an entire function of finite exponential type has coefficients CA^l/l!: subtract a Taylor polynomial of degree l-m-1 before projection with weight (1-mu²)^m, estimate its remainder by Cauchy's formula on a circle of radius proportional to l, and use the polynomial norm of P_l^(m). These elementary estimates justify every factorial assertion below.

## 2. The exact real moment correction at resonance

Write D_R=A'_R+B'_R exp(2i phi), and set

    H_R=-2v_R D_R.

It has only azimuthal sectors -1,1,3. Its quotients by s in sectors +/-1 and by s³ in sector 3 are entire in mu of finite exponential type, by Section 1. We will prescribe V_a=H_a and V_b=H_b-kappa_b Psi u, where u is a real quadratic polynomial on S² chosen below. Set

    C=integral_(S²) theta [b² kappa_b H_b-a² kappa_a H_a] dOmega,
    c=C/(b² kappa_b²).

Its third component is zero by azimuthal integration. Further

    Im C_x-Re C_y=0.                                 (3)

To prove (3), use the actual shell Helmholtz field W. Its current Im(bar(W)grad W) is divergence-free, so b² Im integral bar(W_b)W'_b=a² Im integral bar(W_a)W'_a. Since W_R=-kappa_R Psi v_R and D_R=W'_R+kappa_R Psi, with v_R real,

    kappa_R Im integral bar(Psi)H_R
                    =2 Im integral bar(W_R)W'_R.

The extra term involving |Psi|²v_R is real. This proves (3) including every Fourier order, with no assumption that a variable complex normal phase is constant.

Write A0=Re c_x, B0=Im c_x=Re c_y, C0=Im c_y, all real. Define

    alpha=15(3A0-C0)/(32pi),
    beta=15B0/(4pi),
    gamma=15(3C0-A0)/(32pi),
    u(theta)=alpha theta_x²+beta theta_x theta_y+gamma theta_y². (4)

The exact sphere moments integral theta_x^4=4pi/5, integral theta_x²theta_y²=4pi/15 and vanishing odd moments give

    integral theta Psi u=(A0+iB0, B0+iC0,0)=c.          (5)

These moments follow directly by polar integration or rotational symmetry and (theta_x²+theta_y²+theta_z²)²=1. Thus the complete chosen boundary data

    F_a=H_a, F_b=H_b-kappa_b Psi u                    (6)

satisfy b² kappa_b integral theta F_b=a² kappa_a integral theta F_a. In the l=1 spherical harmonic space this is exactly F_b,1m=t_1 F_a,1m for all m, by (2). It removes the complete shell resonance, not merely an individual projected equation. Subtracting the polynomial term in (6) preserves the factorial coefficient bounds and the pole factors.

## 3. Full radial interpolation, entire incidence and outgoing remainder

Use the finite azimuthal set m=-1,1,3, with the negative mode represented as P_l^1 exp(-i phi), not as a negatively indexed Ferrers function. Let F_(R,lm) be the complete coefficients of (6) in these bases. Their normalization differs from orthonormal harmonics only by polynomial factors in l, so they obey |F_(R,lm)|<=CA^l/l! after adjusting constants.

For l!=1 define exactly

    a_lm=[F_(b,lm)-t_l F_(a,lm)]/[j_l(b)-t_l j_l(a)],
    b_lm=[F_(a,lm)-a_lm j_l(a)]/h_l(a).              (7)

For l=1 set a_1m=0 and b_1m=F_(a,1m)/h_1(a). The compatibility in Section 2 gives the correct outer l=1 trace automatically. The m=3 series starts at l=3. Define, using the corresponding fixed-order angular basis Y_lm,

    q2(x)=sum_(l,m) a_lm j_l(r)Y_lm(theta),
    V(x)=q2(x)+sum_(l,m) b_lm h_l(r)Y_lm(theta).      (8)

The second sum is denoted V^s. By (1),(2),(7), |a_lm|<=CB^l times a polynomial in l. Indeed division by the lower bound b^l/(2l+1)!! changes CA^l/l! by at most a geometric factor and a polynomial, since (2l+1)!!/l! has that growth. Thus q2 is an ACTUAL entire Helmholtz solution: j_l(r)Y_lm is a homogeneous harmonic polynomial of degree l times an entire power series in x dot x whose leading factor is 1/(2l+1)!!. On each compact subset of C³ this factorial dominates the geometric coefficient and solid-harmonic bounds, with every derivative. The series converges normally, including at zero, and solves the equation termwise. This proves more than convergence near the two spheres.

The numerator of b_lm h_l(a) in (7) has a factorial bound. For r on any compact positive radial interval, |h_l(r)/h_l(a)|<=C(a/r)^(l+1) for all sufficiently large l, by (1); radial derivatives add polynomial factors by recurrence. Hence the V^s series and all derivatives converge for every r>0, in particular on r>=a and at both whole walls. Radiation follows from the exact finite formula

    h_l(r)=(-i)^(l+1)e^(ir)/r sum_(n=0)^l (l+n)!/[n!(l-n)!](i/(2r))^n.

After multiplying b_lm by (2l-1)!! the coefficients are still factorially decreasing up to a geometric factor; for r>=1 the finite polynomial and its derivative are bounded by C(l+1)(2l-1)!! and C(l+1)(2l-1)!!/r² respectively. Absolute summation gives the uniform Sommerfeld condition and its smooth far field. Formula (7) now proves V_R=F_R on the complete spheres, with all limits legitimate. Nothing was inferred from a truncated matrix.

## 4. Complete real accelerations and both source reproductions

Set

    eta_a=2v_a+2v_a²/a,
    eta_b=2v_b+2v_b²/b+u.                           (9)

These are real analytic real functions on S². Since q_R=partial_r q0=kappa_R Psi, partial_r²q0=-2q_R/R and W'_R=D_R-q_R, (6),(9) give exactly

    V_R+2v_R W'_R+eta_R q_R-(2/R)v_R²q_R=0.        (10)

The entire functions and explicit pole factors make (10) a full sphere identity, including the critical poles. It is not just pointwise phase compatibility away from the zeros of q_R.

For clarity the source equations also hold. Use Phi(x,y)=exp(i|x-y|)/(4pi|x-y|), and let S be its single layer and D its derivative in the outward source normal, on each fixed radius-R sphere. If m_R(t) is the material normal flux times the surface-area Jacobian, its required derivatives are

    rho_R=W'_R,
    sigma_R=V'_R+(1+Delta_Gamma)(v_R²q_R).           (11)

Here Delta_Gamma=R^-2 Delta_S. For an exact zero trace on a radial graph rho(theta), differentiating that trace gives grad_S U(rho,theta)=-U_r(rho,theta)grad_S rho. Consequently its obstacle normal flux is exactly U_r(rho,theta)sqrt(1+|grad_S rho|²/rho²); this identity also holds through the orders of the constructed zero trace. The area derivatives are J'=2v/R and J''=2eta/R+2v²/R²+|grad_Sv|²/R². Differentiating the displayed normal flux gives q_normal'=W'_R+v q0'' and q_normal''=V'_R+2v W''_R+eta q0''+v² q0'''+q_R|grad_Sv|²/R². Use q0''=-2q_R/R, q0'''=6q_R/R²-q_R-Delta_Gamma q_R and W_R=-v q_R. Multiplication by J and the radial PDE combine the remaining terms into (11).

Green's formula on the full sphere then yields throughout its WHOLE ball

    S rho_R+D(v_Rq_R)=p-q0,
    S sigma_R+D(2v_Rrho_R+eta_Rq_R)
          +integral partial_(n_y)² Phi v_R²q_R dS_y=q2. (12)

For the second equation, integration by parts in Delta_Gamma and (Delta_Gamma,y+1)Phi+partial_(n_y)²Phi+(2/R)partial_(n_y)Phi=0 reduce its left side using (10),(11) to S V'_R-D V_R. An entire-plus-outgoing field has this expression equal to its entire part inside and minus its outgoing part outside. This follows separately by the interior Green formula for q2 and the exterior outgoing Green formula for V^s. Thus the second right side is exactly q2 and the exterior value is -V^s for BOTH spheres. The first equation is the same calculation for W. Taking full far fields proves equality of the first two source derivatives for every observation direction; no angular density has been substituted for the prescribed incidence.

## 5. Actual local obstacles and their actual far-field Taylor expansion

The radial graphs in the statement are real analytic, positive and strictly separated for sufficiently small |t|, by boundedness of v,eta and b-a>0. They bound actual admissible open balls deformed radially, with connected exteriors. The polynomial entire incidence has q'_0=p-q0 and q''_0=q2, and q_1=p exactly.

We supply the direct-problem differentiability argument rather than importing a second-order theorem. Fix S>b+1. On the annulus R<r<S the exact exterior spherical DtN has multipliers lambda_l=h_l'(S)/h_l(S), with |lambda_l|<=C(l+1), Im lambda_l=1/[S²|h_l(S)|²]>0, and Re lambda_l<=-1/S. The last inequality follows from the exact positive finite identity

    |h_l(r)|²=sum_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)²(l-n)!)] r^(-2n-2),

by logarithmic differentiation. Its normalization is DLMF 10.49.17–18 (paper_id=DLMF, https://dlmf.nist.gov/10.49.E18), read directly; it also follows by multiplying the displayed finite h_l formula and its conjugate and collecting powers. The leading and last coefficients are 1 and ((2l-1)!!)² respectively.

On X={u in H^1(annulus):inner trace zero}, the form integral(grad u dot grad bar(w)-u bar(w)) minus the outer pairing with T is a bounded Fredholm operator X->X*: adding twice the L² mass makes its real part coercive, and removing that compact mass is Fredholm of index zero. Its kernel is zero because the imaginary part forces zero outer trace, the equation forces zero outer normal trace, and radial ODE uniqueness and interior unique continuation give zero. Thus it has a bounded inverse. These use standard Lax-Milgram, compact Sobolev embedding, weak elliptic regularity and unique continuation on a smooth bounded annulus, not inverse uniqueness.

Pull the moving annulus back by r theta -> [r+chi(r)(t v_R+t²eta_R/2)]theta, chi=1 near R and zero near S. Its Jacobian and transformed elliptic coefficients depend smoothly (in fact analytically) on t in every fixed spatial norm. The outer DtN stays fixed. The exact incident forcing on S is partial_r q_t-Tq_t, smooth in t. The operator inverse is smooth by a convergent Neumann series around t=0. The actual material solution therefore has a third-order bounded remainder in H^1 after its degree-two Taylor polynomial. Differentiated coefficients are smooth to the inner boundary by ordinary smooth Dirichlet regularity; near S they glue to q_t plus the outgoing Poisson solution by equality of both weak Cauchy traces, so ordinary interior regularity applies there. The chain rule gives the Eulerian equations with traces (10). Exterior uniqueness identifies their first derivative with W and second derivative with V for each obstacle, because these have the correct entire parts and complete boundary traces.

The outgoing far-field map on the fixed outer sphere is

    f -> (1/(4pi)) integral_(r=S) [f partial_n e^(-i hat(x) dot y)
                                      -(Tf)e^(-i hat(x) dot y)] dS_y.

It is bounded from H^(1/2) into every fixed C^m(S²), since all observation derivatives of its kernels are smooth on the compact product. Hence the H^1 material Taylor remainder gives an O(t³) far-field remainder in every fixed C^m. The first and second outgoing parts are the SAME W-(p-q0) and V-q2 for the two obstacles, proving the stated difference estimate. For the full source reproductions at each actual t, exterior Green representation and the single-layer jump give S_(partial D_R(t))partial_n U_R(t)=q_t throughout D_R(t); alternatively the zero extension solves (Delta+1)T=q delta_boundary and T=q_t-Sq. Thus (12) are their actual derivatives, not free source conditions.

Primary proof grounding: Andreas Kirsch, 'The domain derivative and two applications in inverse scattering theory', Inverse Problems 9 (1993) 81–96, paper_id=Kirsch-1993, theorem_id=2.1, no arXiv identified, https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf. The paper and the full printed pp.82–88 proof were downloaded/extracted/read in this phase. Its exact theorem assumes a C² sound-soft boundary, a real C² deformation and fixed incident plane at fixed k; its first derivative is the outgoing field with trace -(a dot n)partial_n U, and its far field is the derivative. Here only its fixed-domain method is adapted: our smooth polynomial incidence supplies its own right-side derivatives, and repeated differentiation is justified by the displayed bounded inverse. The source does not assert a second-order nonlinear equal-data branch, and no later special inverse-map lemma is used.

## 6. Scope, reproducibility and first unresolved implication

Equations (4),(7),(8),(9) are explicit complete formulas; integrals and series are convergent, with the complete tail estimates above. check2.py independently checks the real moment inverse and the radial two-wall interpolation by exact Fraction arithmetic; those finite algebra tests are not the all-tail proof. No sampled coefficient or approximate field supplies a theorem premise.

The repaired incidence is generally an infinite harmonic series. Exclusion of finite-degree curvature does not forbid it. Conversely q_1=p is only an incidence identity: (10) and O(t³) do not establish exact equality for any nonzero t or admissibility at t=1. The first unresolved physical implication is convergence of a corrected equal-data construction to an actual global entire-plus-outgoing field and smooth zero walls on a nonzero interval. Its continuation to pure p would remain after that. The original problem is UNRESOLVED.


# An all-order formal repair, with the actual convergence obstruction retained

This proof uses the radial interpolation and direct smooth-dependence arguments of P2.md, supplied in full in the same verification input. It does not use a local pass, a numerical cutoff, or the M46 nonrange result as a premise. Coefficients here are Taylor coefficients, not unscaled derivatives.

## 1. Function class and induction data

Call a function on a sphere admissible for this construction if it is a finite sum of azimuthal modes s^|m| g_m(mu) exp(i m phi), with each g_m entire in mu of finite exponential type. This is a property of the constructed jets, not a restriction on the original obstacles. Such functions have factorial harmonic coefficient bounds, as proved in P2 Section 1. The class is closed under sums and products: the extra power |m_1|+|m_2|-|m_1+m_2| of s is nonnegative and even. It is closed under restriction of fixed radial derivatives of the entire-plus-outgoing interpolants of P2, since radial derivatives multiply harmonic coefficients by polynomial factors at each fixed radius. Reality is preserved when imposed on wall coefficients.

The first field W and first real velocities v_R belong to this class by the COMPLETE first-plane bootstrap in P2. Suppose inductively that u_0,...,u_(n-1) are Helmholtz fields on r>0, each an entire solution plus an outgoing field, and that the real wall coefficients f_(R,j), j<n, make all boundary coefficients of orders below n vanish. This is true for n=2 by the assumed first-order equations. The induction will only use finite Taylor operations at each step.

Put

    U^<(t,x)=sum_(j=0)^(n-1)t^j u_j(x),
    rho_R^<(t,theta)=R+sum_(j=1)^(n-1)t^j f_(R,j)(theta),
    R_(R,n)(theta)=[t^n] U^<(t,rho_R^<(t,theta)theta),
    F_(R,n)=-R_(R,n).

The coefficient extraction is a finite sum of radial derivatives and products of earlier coefficients. Thus F_(R,n) belongs to the stated factorial angular class. The new boundary condition is exactly

    u_n(R,theta)+kappa_R Psi f_(R,n)(theta)=F_(R,n)(theta). (1)

## 2. The missing real shell condition follows at every order from exact flux

For every fixed sufficiently small real t, U^< is an ACTUAL Helmholtz solution throughout the region between the two temporary graphs rho_a^< and rho_b^<: it is a finite sum of fields solving the same real equation, and these graphs remain away from r=0. Therefore its exact current has zero net flux across that actual shell. On each temporary graph the trace is

    U^<=t^n R_(R,n)+O(t^(n+1)),

because every lower trace coefficient vanished inductively. Its outward radial-obstacle normal derivative is kappa_R Psi+O(t), and its area Jacobian relative to the radius-R sphere is 1+O(t), in every fixed smooth norm. The coefficient of t^n in the EXACT flux identity is consequently

    Im integral [b² kappa_b conjugate(R_(b,n))Psi
                         -a² kappa_a conjugate(R_(a,n))Psi] dOmega=0.

Since kappa_R is real and F=-R, this is equivalently

    Im integral conjugate(Psi)
               [b² kappa_b F_(b,n)-a² kappa_a F_(a,n)]dOmega=0. (2)

There are no omitted lower boundary terms: their traces are identically zero through order n-1, which is why area and normal variations first contribute only at order n+1. This proves the compatibility directly rather than extrapolating a second-order identity.

## 3. Exact rank-five real correction and full interpolation

Set

    c=(b² kappa_b²)^(-1) integral theta
                   [b² kappa_b F_(b,n)-a² kappa_a F_(a,n)]dOmega.

Equation (2) says Im c_x=Re c_y. Write A=Re c_x, B=Im c_x=Re c_y, C=Im c_y, D=Re c_z, E=Im c_z. Choose f_(a,n)=0 and

    f_(b,n)=15(3A-C)theta_x²/(32pi)
              +15B theta_x theta_y/(4pi)
              +15(3C-A)theta_y²/(32pi)
              +15D theta_x theta_z/(4pi)
              +15E theta_y theta_z/(4pi).                 (3)

The exact fourth moments of the sphere give integral theta Psi f_(b,n)=c. Thus the two target traces T_(R,n)=F_(R,n)-kappa_R Psi f_(R,n) satisfy the FULL l=1 shell compatibility. P2 Section 3 applies to all their finitely many azimuthal modes, with the identical denominator j_l(b)-t_l j_l(a) and its complete lower bound. For l!=1 use

    a_(n,lm)=[T_(b,n,lm)-t_l T_(a,n,lm)]/[j_l(b)-t_l j_l(a)],
    b_(n,lm)=[T_(a,n,lm)-a_(n,lm)j_l(a)]/h_l(a).

For l=1 take the regular coefficient zero and the outgoing coefficient T_(a,n,1m)/h_1(a). This applies also to m=0 if it occurs. The resulting field u_n is the sum of a genuinely entire Helmholtz solution e_n and an outgoing field, has both complete target traces, and has factorial angular bounds with every fixed radial derivative. The estimates of P2 are independent of the finite choice of azimuthal orders, after allowing their constants to depend on n. In particular the induction remains in the same function class.

This constructs one compatible infinite sequence recursively. There is no limit or convergence assertion in this induction. Equations (1)–(3) prove vanishing of the complete formal trace at the next order and complete the induction.

## 4. Actual finite-order physical realizations with the exact incidence endpoint

Fix a finite N. Let the actual wall radii be R+sum_(j=1)^N t^j f_(R,j); they are positive and strictly nested for all sufficiently small |t|. Put e_0=q0, e_1=p-q0, and let e_j be the entire incident part of u_j for j>=2. Define b_1=0 and b_j=sum_(q=2)^j e_q. The polynomial entire incident path

    q_t=q0+t(p-q0)+(1-t)sum_(j=2)^N t^j b_j             (4)

has Taylor coefficients e_0,...,e_N at zero and endpoint q_1=p EXACTLY. Formula (4) does not identify an infinite series at t=1.

The direct fixed-annulus bounded inverse and smooth pullback argument in P2 applies to any finite polynomial degree. Its actual physical solutions depend smoothly on t. Differentiating to order N and using (1) identifies their Eulerian Taylor coefficients with u_0,...,u_N: at each step the difference is an outgoing homogeneous solution with zero entire boundary trace, so exterior uniqueness gives zero. On the fixed outer sphere the far-field map is bounded into every fixed C^m; hence the Taylor remainder is O(t^(N+1)) there. Both physical obstacles have the same outgoing Taylor coefficients, so their full far-field difference has this order. Their full source reproductions hold for every sufficiently small actual t by the same exterior Green formula as in P2.

The small interval and constants may depend on N. No uniformity in N or common nonzero equal-data interval is inferred.

## 5. Why this does not complete nonlinear realization

Each e_n is entire, but its geometric coefficient bound may depend on n. Even compact-local convergence of sum t^n e_n would not by itself ensure an entire incidence for a fixed nonzero t. The exact example

    E(t,x)=exp(i[sqrt(1+2t d.dot.x+t² x.dot.x)-1]/t)
                         /sqrt(1+2t d.dot.x+t² x.dot.x)

has E(0,x)=exp(i d.dot.x), every Taylor coefficient a globally entire Helmholtz solution, and compact-local analytic dependence near zero. Nevertheless for every real t>0 it equals exp(-i/t)exp(i|x+d/t|)/(t|x+d/t|) and has a nonremovable point singularity at x=-d/t. Indeed the Taylor coefficients are polynomials times the plane; the Helmholtz equation follows coefficientwise on arbitrary fixed compact sets. This proves the precise failed convergence implication. It is a countertest of an analytic argument, not an obstacle counterpair.

The first remaining physical arrow is a uniform nonlinear construction that retains global entire incidence, an outgoing scattered field, and both complete admissible zero walls at a NONZERO parameter. Its continuation to the fixed coefficient-one plane is not furnished by any finite-order agreement above. Original uniqueness and an exact original counterpair remain unresolved.


# Smooth realization and the precise remaining nonlinear equation

Dependencies: the complete P2 and P3 proofs supplied before this text construct one compatible sequence (e_n,f_(a,n),f_(b,n)) and prove smooth dependence of the actual direct scattering problem. No historical verdict is a premise. This construction changes the parameter regularity used to sum the jets: the original target permits C-infinity obstacles, so analyticity in the deformation parameter is unnecessary.

## 1. A complete cutoff construction in the correct function space

Let E be the real Frechet space consisting of triples (e,f_a,f_b), where e is holomorphic on C³ and solves (Delta+1)e=0, and f_a,f_b are real C-infinity functions on S². Complex e is regarded as two real components. Give it increasing seminorms

    p_m(e,f_a,f_b)=sup_(|z_j|<=m)|e(z)|+||f_a||_(C^m)+||f_b||_(C^m), m>=1.

Here the sphere norms can be defined by the first m products of the three rotation vector fields, including order zero. This is a complete locally convex metric space: compact uniform limits of holomorphic functions are holomorphic, their derivatives converge on smaller polydiscs by the Cauchy integral formula, the Helmholtz equation is closed under those limits, and the usual smooth sphere spaces are complete. These observations also show that restrictions of e and all its spatial derivatives to any fixed real compact set are continuous maps from E.

Take the compatible Taylor coefficients z_n=(e_n,f_(a,n),f_(b,n)), n>=2, of P3. Define eta(u)=exp(-1/u) for u>0 and zero for u<=0, and

    chi(s)=eta(1-s²)/[eta(1-s²)+eta(s²-1/4)].

The denominator is positive for all real s. Direct repeated differentiation proves eta is smooth and flat at zero; hence chi is real smooth, equals one for |s|<=1/2 and zero for |s|>=1. Put

    A_n=max_(0<=j<=n-1) sum_(r=0)^j binom(j,r)
                           n!/(n-j+r)! ||chi^(r)||_infinity,
    epsilon_n=min(2^(-n), 2^(-n)/(1+A_n p_n(z_n))).          (1)

Each number is strictly positive and epsilon_n tends to zero. Leibniz' rule and the support |t|<=epsilon_n imply, for j<=n-1 and m<=n,

    sup_t p_m(partial_t^j[chi(t/epsilon_n)t^n z_n])
                       <= A_n p_n(z_n)epsilon_n^(n-j)
                       <= 2^(-n).                        (2)

All factors, including those differentiating the cutoff, are in (2); it is not a merely formal estimate. Thus for any fixed derivative order j and seminorm m the tails with n>max(j,m) converge uniformly on the whole real t line. Completeness and the fundamental theorem of calculus prove that

    Z(t)=sum_(n>=2) chi(t/epsilon_n)t^n z_n                (3)

is an E-valued C-infinity function, with termwise derivatives of every order. Since each cutoff equals one on a neighborhood of zero, its j-th derivative at zero is j! z_j when j>=2, and zero for j=0,1. This proves the required Borel realization directly, including the vector-valued and globally entire conditions.

For every fixed t!=0 only finitely many summands occur: if 2^(-n)<|t|, the n-th cutoff is zero. Therefore the incident component in (3) is, even without appealing to Frechet completeness, a finite sum of entire Helmholtz fields for each nonzero real t. This avoids the incident singularity entering from infinity in the analytic countertest of P3.

## 2. Actual incidences, actual obstacles and complete data

Write Z=(Z_e,Z_a,Z_b), and set for all real t

    q(t)=q0+t(p-q0)+Z_e(t),
    rho_R(t,theta)=R+t v_R(theta)+Z_R(t,theta).            (4)

All correction cutoffs vanish at t=1 because epsilon_n<=1/4. Hence q(1)=p exactly. At t=0 these functions have precisely the prescribed Taylor sequence of P3, to every order. Continuity in C² and the strict base separation b-a give one delta>0 for which both real radial graphs are positive, smooth, strictly nested, and bound admissible distinct obstacles with connected exteriors. For each t!=0 they are finite sums of the real analytic first velocity and quadratic higher corrections, so are spatially real analytic; at zero they are spheres. This spatial assertion does not require analyticity in t.

Apply P2's fixed outer-sphere DtN and smooth pullback proof to this single C-infinity path. It gives actual solutions for all |t|<delta and smooth dependence in every finite parameter order, with far fields smooth into each C^m(S²). For any finite order N the Taylor coefficients depend only on the first N coefficients of (4), and hence coincide with those of P3's finite polynomial realization. All their outgoing coefficients are common to the two obstacles. Thus every derivative at zero of the full mismatch is zero.

Taylor's formula with integral remainder in the Banach space C^m(S²) gives the displayed estimate in S4 for each M,m. Equivalently, for M>=1 its norm is bounded by |t|^M/(M-1)! times the supremum of the M-th mismatch derivative divided by M on a fixed compact small interval. The constants may depend on M,m; the underlying families and delta do not. For M=0 boundedness suffices. Every actual obstacle obeys the exact entire interior source reproduction by the Green identity already proved in P2, not just its Taylor expansion.

## 3. Grounding and limits of the construction

The classical shrinking-cutoff technique was checked against the primary proof in Denny H. Leung and Wee-Kee Tang, 'Banach-Stone Theorems for maps preserving common zeros', arXiv:0906.0219, paper_id=Leung-Tang-2009, Proposition 18, printed pp.14–16. The local definition is a smooth bump equal to one on the half-unit ball, supported in the unit ball. Its complete proposition states: if E is a Hausdorff topological vector space, u_n is bounded in E, centers x_n tend to x_0 with |x_(n+1)-x_0|<|x_n-x_0|/3<1, r_n=|x_n-x_0|, and c_n/r_n^m tends to zero for a fixed integer m, then sum c_n chi(2(x-x_n)/r_n)u_n is C^m. Its proof uses disjoint supports away from x_0 and derivative estimates at x_0. The primary PDF was downloaded, extracted and this proof read in this phase (B09.pdf/B09.txt/bsource.json).

That proposition itself is NOT applied as a black box: our unbounded sequence, common support center and all-order Frechet conclusion differ. Equations (1)–(3) give the needed complete proof and explain precisely which cutoff estimates are adapted. No theorem about nonlinear scattering follows from the cited proposition.

Flatness cannot be promoted to equality by smoothness. The exact scalar function beta(t)=exp(-1/t²) for t!=0 and beta(0)=0 has every Taylor coefficient zero and is strictly positive for every t!=0. Multiplying it by a fixed nonzero smooth angular function gives the same countertest in the far-field function space. This is a counterexample only to that analytic implication, not an assertion that the constructed physical mismatch equals beta or that no further correction can make it vanish.

The new first physical equation is now concrete: find corrections to (4), flat in t at zero and with globally entire incident part and admissible real walls, for which the actual full far-field mismatch is IDENTICALLY zero at some nonzero t or on an interval. P4 realizes the jets and preserves global incidence; it does not solve this residual nonlinear equation. Reaching the original fixed-plane endpoint with admissible equal-data obstacles remains downstream. Neither local flatness nor the exact algebraic endpoint q(1)=p meets the original problem.


# Exact attack on removal of the remaining flat physical mismatch

This is an exact range countertest, not a counterpair and not a proof that the particular P4 residual is uncorrectable. It tests the next tempting implication: an arbitrarily flat smooth residual can always be removed by the base two-sphere entire-plus-outgoing inverse. That implication is false.

## Statement and assumptions

Use the same a<b, k=1 and spherical radial functions as P2. Let beta(t)=exp(-1/t²) for t!=0 and beta(0)=0, and |t|<b/2. On the outer angular sphere put

    g_t(mu)=exp(i(b+t mu))/(b+t mu),
    F_a(t,mu)=0,
    F_b(t,mu)=beta(t)[g_t(mu)-Pi_1 g_t(mu)],              (1)

where Pi_1 is orthogonal projection onto the degree-one spherical harmonic subspace; for this axisymmetric function it is just its P_1 component. The real-parameter boundary data are C-infinity, spatially real analytic, and flat at t=0 in every C^m sphere norm. They satisfy the complete l=1 two-wall compatibility. Every Taylor coefficient is zero and hence is interpolable by an entire-plus-outgoing field. Yet for EVERY real nonzero |t|<b/2 no Helmholtz field U=e+s with globally entire e and outgoing s on r>=a has these two traces.

The factor g_t is an actual outgoing monopole evaluated on the actual positive smooth radial graph r=b+t mu. Thus the loss of the analytic angular class in this test comes from an elementary physical boundary composition, not from an arbitrary nonsmooth load. The prescribed inner zero and outer data are only a range test, not two physical zero walls.

## Complete proof

All parameter and angular derivatives of g_t are bounded on |t|<=b/3, |mu|<=1. The elementary flatness of beta and Leibniz' rule prove the first assertion. Subtraction of the l=1 projection enforces the exact shell condition because the inner trace is zero.

Suppose such U=e+s existed for some fixed nonzero t. Average under rotations about e_z; this preserves the entire and outgoing properties and both traces. In the resulting axisymmetric expansion write

    U(r,mu)=sum_l [A_l j_l(r)+B_l h_l(r)]P_l(mu).

These are the usual complete separation coefficients: project the smooth solution onto P_l on each sphere, solve the radial ODE, and use regularity of e at the origin and the outgoing condition for s to identify j_l and h_l. The inner zero gives B_l=-A_l j_l(a)/h_l(a). Therefore for l!=1

    F_(b,l)=A_l d_l,  d_l=j_l(b)-t_l j_l(a).             (2)

For every fixed large radius R, the coefficients of e on that sphere obey |A_l j_l(R)|<=C_R(2l+1), for example by the L² projection bound and the norm of P_l. At large l, the exact fixed-radius estimates proved in P2 imply

    |d_l/j_l(R)| <= C_R (b/R)^l.                       (3)

There is no resonance issue in this estimate: j_l(R) is nonzero for all sufficiently large l at any fixed R, while d_l/j_l(b) tends to one. Combining (2),(3) yields

    limsup_(l->infinity) |F_(b,l)|^(1/l) <= b/R.

Since R is arbitrary, that limsup is zero. The Legendre series then converges normally for every complex mu: on each complex compact the Legendre polynomial bounds are exponential in l. Consequently F_b is the restriction of an ENTIRE function of mu.

But (1), analytically continued in mu, has a simple pole at mu=-b/t. Its numerator there is beta(t), which is nonzero, and Pi_1 g_t is a polynomial. No polynomial can remove this pole. The identity theorem therefore contradicts the entire extension deduced from (2),(3). This proves exact nonrange for every nonzero parameter, with all low angular rows already treated.

## Consequence for the current nonlinear attack

A base inverse on arbitrary smooth or fixed-width analytic boundary errors cannot be the missing theorem, even for errors flat in the deformation parameter. For each such fixed norm (1) is as small as desired near zero and still lies outside the exact image. Additional structure of P4's actual residual, or a different geometry/source correction, is necessary. This does not prove nonexistence of a suitable correction for P4 and does not extend the affine obstruction to the original obstacle class.

First still-unproved route arrow: a flat correction of the actual P4 geometry and entire incidence producing EXACT zero full far-field mismatch at a nonzero parameter. The fixed-plane endpoint remains downstream. No increase in cutoff degree, precision or Taylor order settles this image condition.

Reproducibility: equations (1)–(3) and P2's complete radial estimates constitute the proof; no numerical calculation or library is required. All data include their full infinite harmonic tails.


# A substantive repair: nonvanishing logarithmic walls restore the full residual tail class

The preceding flat-load countertest has a specific defect mechanism: the complexified radius b+t mu reaches zero, so composition with an outgoing monopole develops an angular pole. The original task does not require the radial graph to be polynomial in t. We now change that representation, preserving its complete compatible formal jet and all physical constraints.

Dependencies supplied in full in the same verification input: P2's radial facts and direct scattering argument, P3's compatible sequence, and P4 Section 1's complete shrinking-cutoff proof. No M46 estimate or old verdict is a premise.

## 1. The full angular and outgoing spaces

Let Y_lm be orthonormal spherical harmonics, extended as homogeneous harmonic polynomials of degree l in a variable z in C³. Write X for the complete coefficient space with seminorms

    ||F||_A=sum_(l,m) A^l |F_lm|, A=1,2,3,... .          (1)

Every restriction to S² of a holomorphic function on all C³ belongs to X. Indeed subtract its Taylor polynomial of total degree l-1 before projecting onto Y_lm. Orthogonality holds because each lower-degree polynomial decomposes into harmonics of degrees at most its degree. If the function is bounded by M_B on the complex polydisc of radius B>2, the uniform Taylor remainder on the real sphere is at most C_B M_B (l+1)² B^-l. Projection and summation over the 2l+1 values of m add only polynomial factors. Since B is arbitrary, every seminorm (1) is finite.

Conversely coefficients satisfying (1) define a holomorphic polynomial-harmonic series on all C³. To see the requisite uniform polynomial bound, the addition formula gives |Y_lm(x)|<=sqrt((2l+1)/(4pi)) |x|^l for real x. Expand the polynomial on the real cube in tensor Chebyshev polynomials. Each coefficient is bounded by 8 times its real-cube supremum, the total degrees do not exceed l, and there are at most (l+1)^3 terms. The elementary bound |T_j(z)|<=(|z|+sqrt(|z|²+1))^j therefore bounds Y_lm on every complex polydisc by C(l+1)^4 C_B^l. Condition (1) proves normal convergence, and derivatives converge by the Cauchy formula. The extension is not required to be unique off the complex quadric; existence is sufficient.

Let O be the centered outgoing coefficient space with seminorms

    ||b||_A=sum_(l,m) A^l (2l-1)!! |b_lm|,              (2)

where (-1)!!=1. Its series

    s_tilde(r,z)=sum_(l,m) b_lm h_l(r)Y_lm(z)            (3)

is holomorphic on C* times C³. The exact finite h_l formula from P2 proves this directly. Relative to its highest inverse-power coefficient (2l-1)!!, the coefficient l-k is bounded by 1/k! times the highest coefficient. Thus on epsilon<=|r|<=B,

    |h_l(r)|<=C_(epsilon,B)(2l-1)!! epsilon^-l,

and fixed derivatives introduce only fixed powers of l and epsilon^-1. Combine this with the polynomial bounds above and (2). On the physical real domain r>0, theta in S², (3) solves Helmholtz, is smooth, and is outgoing. The uniform Sommerfeld proof is the absolutely convergent finite-h_l estimate already given in P2; its far-field series is smooth. It is important that this conclusion concerns the centered outgoing class explicitly constructed here, not arbitrary outgoing fields on arbitrary obstacles.

## 2. Base interpolation in the COMPLETE supergeometric class

For F_a,F_b in X with F_(b,1m)=t_1 F_(a,1m), use the exact formulas

    A_lm=[F_(b,lm)-t_l F_(a,lm)]/d_l,
    B_lm=[F_(a,lm)-A_lm j_l(a)]/h_l(a), l!=1,
    d_l=j_l(b)-t_l j_l(a).

At l=1 set A_1m=0 and B_1m=F_(a,1m)/h_1(a). The proof in P2 establishes d_l!=0 for l!=1, d_l/j_l(b)->1, and the fixed-radius j_l,y_l estimates. Those estimates show that the regular solid-harmonic series sum A_lm j_l(r)Y_lm(theta) converges normally on every complex spatial compact: after division by d_l, its large-l bound is a geometric factor times |F_(a,lm)|+|F_(b,lm)|, and (1) absorbs every such factor. Explicitly the regular solid harmonic includes 1/(2l+1)!!, canceling that factor in d_l^-1; its remaining radial power series is uniformly bounded on each compact.

Similarly (2l-1)!! |B_lm| is bounded by a geometric factor times |F_(a,lm)|+|F_(b,lm)|, since h_l(a) has magnitude comparable to (2l-1)!! a^-l-1 and |t_l|<=C(a/b)^l. Hence B belongs to O. These are full series bounds, summed over all 2l+1 angular orders; polynomial factors are absorbed by a slightly larger geometric weight. They prove the claimed entire-plus-outgoing interpolation and all derivatives, without any finite-mode premise. Its degree-one ambiguity is fixed by the displayed gauge.

## 3. Logarithmic formal walls and one actual smooth realization

P2–P3 give e_n entire and s_n in O: their boundary coefficients are factorially bounded and the preceding B coefficient estimate implies (2). Each wall coefficient f_(R,n) has an entire extension in the angular variables. For the first coefficient, the explicit pole factors give a linear combination of (theta_x+i theta_y)g(theta_z) and its real counterpart with entire g; for higher coefficients P3 gives quadratic polynomials. All are real on the real sphere.

Define the formal logarithmic coefficients gamma_(R,n) by

    sum_(n>=1)t^n gamma_(R,n)
             =log(1+R^-1 sum_(n>=1)t^n f_(R,n)).        (4)

Each coefficient is a FINITE real polynomial in the preceding f_(R,j), so it extends holomorphically to C³ and is real on S². Gamma_(R,1)=v_R/R. Formal exponentiation of (4) returns the exact original radial jet; this follows either by formal differentiation and matching the constant term, or by the mutually inverse scalar power series log(1+z) and exp(z)-1, whose coefficient at each order is a finite algebraic identity.

Apply the complete cutoff construction of P4 Section 1 simultaneously to

    (e_n, b_n, gamma_(a,n), gamma_(b,n)), n>=2.         (5)

Here the Frechet seminorms include compact polydisc norms of the three entire components, and the first m outgoing seminorms (2); all are finite and form a complete space. Reality on S² and the Helmholtz condition are closed linear conditions. Use the SAME explicitly chosen epsilon_n for all components in (5). Equation (2) of P4 then proves smoothness of all sums and their exact Taylor coefficients, with every complex compact and outgoing seminorm included.

Set

    q(t)=q0+t(p-q0)+sum_(n>=2)chi(t/epsilon_n)t^n e_n,
    s(t)=t s_1+sum_(n>=2)chi(t/epsilon_n)t^n s_n,
    g_R(t)=t v_R/R+sum_(n>=2)chi(t/epsilon_n)t^n gamma_(R,n),
    rho_R(t)=R exp(g_R(t)), U(t)=q(t)+s(t).            (6)

The first field satisfies s_1=W-(p-q0). All sums are finite at each nonzero real t and smooth at zero in the stated Frechet spaces. The incidence is globally entire and q(1)=p because every cutoff vanishes there. The trial U is an ACTUAL entire-plus-outgoing Helmholtz field on r>0 for every t. Positivity of rho_R on the real sphere is automatic. Continuity and b-a>0 give one interval on which the two radial walls are strictly nested and admissible. All spatial boundary functions are real analytic.

The formal jets of U and rho agree exactly with P3. Therefore every Taylor coefficient of the COMPLETE boundary trace is zero. The smooth compact-topology composition in (6) proves that these actual residuals are flat in every C^m real-sphere norm.

## 4. The actual nonlinear residual has no lost angular tail

Fix ANY real t in the constructed interval. Extend g_R(t,z) holomorphically to C³, and put r_R(z)=R exp(g_R(t,z)). It is nonzero at EVERY finite complex z. Thus

    R_R(t,z)=q(t,r_R(z)z)+s_tilde(t,r_R(z),z)           (7)

is holomorphic on all C³. Composition is legitimate on each compact because |r_R(z)| has a positive minimum there and a finite maximum. Formula (7) equals the actual physical trace for z=theta on S². Section 1 consequently proves its complete supergeometric harmonic bounds (1). No estimate uniformly bounded in all complex z is asserted or needed for this membership result.

The critical poles are retained exactly. All f_(R,n) vanish at theta=+/-e_z: f_(R,1)=v_R does by its explicit s factor, and all higher quadratics in P3 have a theta_x or theta_y factor. Hence every gamma_(R,n) vanishes there, rho_R=R at those points, and induction in the formal boundary equation gives u_n(R,+/-e_z)=0 for all n. Formula (6), being a finite sum off zero, has U(t,R,+/-e_z)=0 exactly; the same holds at zero. Thus (7) vanishes at both critical poles for every t.

Deleting degree one from each trace leaves X data satisfying the exact base resonance condition. Section 2 constructs an actual entire-plus-outgoing interpolant of BOTH full remaining traces, with the entire infinite high tail. This closes the angular-membership defect exhibited by FLAT.md for the ACTUAL logarithmic trial residual. It does not impose or silently assert the full unprojected degree-one compatibility at a nonzero parameter; that is a separate finite component of the nonlinear equation.

Finally apply the direct smooth-dependence argument from P2 to the actual graphs and q(t). Their Taylor coefficients through any fixed order are those of P3, hence the actual physical far-field mismatch is flat. Their source reproductions hold exactly at each actual parameter, by Green's formula. The common trial field U and the two exact physical fields need not be equal away from t=0, since the trial residual is not asserted zero.

## 5. The next unproved line is a deformed-operator inverse, not angular membership

Let I denote the canonical complete base interpolator of Section 2. For fixed actual logarithmic graphs define B_t(F)=((I F)(rho_a(t,theta),theta),(I F)(rho_b(t,theta),theta)). It maps into the entire angular class by (7). At t=0 it is the identity on its compatible domain. After projecting out degree one it remains the identity at zero on that subspace. For any fixed data, B_t tends to B_0 in every fixed complex-compact seminorm as t tends to zero. These facts do NOT prove that the full deformed operator has an inverse preserving every entire seminorm at one common nonzero parameter.

For clarity an exact general holomorphic countertest is C_t f(z)=f(z+t z²) on the space of entire functions. It tends to the identity on each fixed compact for each fixed f, and its formal inverse on the target z has polynomial (hence entire) Taylor coefficients. But no entire f can satisfy f(z+t z²)=z for t!=0: the left side has the same value at z=0 and z=-1/t, whereas the right side does not. This refutes the general compactwise-near-identity inference; it is not a PDE counterexample and does not show B_t fails.

The actual first open physical arrow is to invert or otherwise correct the full nonlinear residual of the logarithmic family, including its finite resonance component, while preserving entire incidence and both real admissible walls, to obtain exact zero at a nonzero parameter. Global angular membership of all actual high modes is now proved. A convergent correction on the deformed walls, and then an admissible equal-data continuation to pure p, are still not established. The original problem remains unresolved.

Reproducibility: (1)–(7), P2's exact radial formulas and P4's explicit epsilon_n determine the construction. All estimates concern full infinite coefficient sequences. The native theorem search returned unrelated toric/asymptotic/harmonic-manifold statements; none is used. The radial normalization and cutoff primary-proof grounding remain exactly those read and recorded in the supplied carrying proofs.
