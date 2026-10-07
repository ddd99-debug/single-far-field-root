

<!-- COMPLETE SUPPLIED FILE: F.md -->

Imported carrying derivation with artifact paths remapped to the freshly executed phase004 core. Source phase002 FIRST_ORDER_PROOF.md, through Lemma4; no historical verdict imported. The higher homogeneous-sector certificate is not used.

# Complete first-order plane insertion at two complex-dipole zero spheres

Author candidate, phase 002. RH_MODE=RETHLAS_ONLY. Effective backend identity UNVERIFIED. This is a complete selected auxiliary statement directly relevant to the physical continuation problem. It is not an original single-plane counterexample or uniqueness theorem. Independent verification is pending.

## Hypotheses, conventions, dependencies and reproducibility

Work first at k=1 with d=e_z. Write mu=cos(theta), s=(1-mu^2)^(1/2), and use P_l^m=(-1)^m(1-mu^2)^(m/2) d_mu^m P_l. The spherical Hankel function is h_l=j_l+i y_l. Let a and b be the first two positive roots of j_1, and gamma_R=j_1'(R) for R=a,b. Put q_0(r,mu,phi)=j_1(r)s exp(i phi) and p=exp(i r mu). Both balls are genuine smooth physical auxiliary obstacles with total field q_0 and zero scattered field for the same entire auxiliary incidence q_0. The outward normal is increasing r.

The finite computation in this proof is `core.py`, with actual output `core.json` and raw log `angle.log`, in this same directory. It uses Python's standard-library Decimal directed rounding and Fraction exact rational arithmetic; no numerical library or external model. Run with the already installed interpreter:

```
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe results/c018_original/C018_NATIVE_LEAD_001/phase_004/core.py
```

The source and actual output are appended to the verifier submission, so the finite certificate is part of the proof rather than an unspecified computation. Root locations are certified by interval signs, not accepted from numerical seeds. Every complex division excludes zero. All infinite-tail bounds below are uniform analytic estimates, not fitted residuals.

External formula sources (no external research theorem is imported): NIST Digital Library of Mathematical Functions, paper_id=DLMF, arXiv id=not applicable, formula_ids=10.53.1, 10.53.2, 10.49.1, 10.49.6, https://dlmf.nist.gov/10.53 and https://dlmf.nist.gov/10.49. The complete formulas used are

    j_l(z)=z^l/(2l+1)!! sum_(n>=0) (-z^2/2)^n/[n!(2l+3)(2l+5)...(2l+2n+1)],
    y_l(z)=-z^(-l-1) sum_(n=0)^l (2l-2n-1)!! (z^2/2)^n/n!
           +(-1)^(l+1)z^(-l-1) sum_(n>=l+1) (-z^2/2)^n/[n!(2n-2l-1)!!],
    h_l(z)=(-i)^(l+1)e^(iz)/z sum_(n=0)^l (l+n)!/[n!(l-n)!] (i/(2z))^n.

Negative odd double factorials are defined by (-1)!!=1 and m!!=m(m-2)!!; equivalently (-2v-1)!!=(-1)^v/(2v-1)!!. The formulas concern the same spherical Bessel functions solving z^2 u''+2z u'+[z^2-l(l+1)]u=0, with j_0=sin(z)/z, y_0=-cos(z)/z, and recurrence u_(l+1)=(2l+1)u_l/z-u_(l-1). They follow also by substitution and this recurrence. There is no cylindrical/spherical normalization change. The finite h_l identity follows from the same recurrence and h_0=-i e^(iz)/z. We use these formulas only for positive real z. Thus no complex-sector asymptotic assumption is involved.

# Lemma 1: exact range reduction, including the endpoints

## statement

Let T_m denote outgoing continuation from r=a to r=b in azimuthal order m, so T_m P_l^m=t_l P_l^m, t_l=h_l(b)/h_l(a). Set I_l=Im(t_l). A function W with only orders 0,1,2, order-1 part -q_0, and W-(p-q_0) outgoing satisfies both first-order wall conditions W(R)=-v_R gamma_R s e^(i phi), with smooth real velocities of orders +/-1, if and only if its order-0 inner trace f has the form f=(1-mu^2)g, g smooth on [-1,1], and

    (T_2-conjugate(T_0)) conjugate(f)
       =conjugate(p_b)-conjugate(T_0)conjugate(p_a).                 (1)

Here conjugate(T_0) conjugates the multipliers; it is not T_0. For G smooth modulo degree 0 and 1, put conjugate(f)=K G, K=(1-mu^2)d_mu^2. The complete equation (1) is equivalent, subject to rapid decay, to

    -i c_j I_j H_j + D_j H_(j+2)
       -i(2+c_(j+2))I_(j+2)H_(j+4)=F_j-F_(j+2), j>=0,           (2)
    c_j=j(j-1)/(2j+1),
    D_j=t_(j+2)-conjugate(t_j)+i c_j I_j+i c_(j+2)I_(j+2),
    F_j=(i/2)(-i)^j I_j h_j(a),
    H_j=sum_(l>=j,l=j mod 2)G_l.

The gauge is G_0=G_1=0, or H_0=H_2,H_1=H_3.

## proof

Write the order-0 and order-2 amplitudes as A and B. The wall quotient (A+B e^(2i phi))/(s e^(i phi)) is real exactly when B=conjugate(A). Smooth real velocities of these azimuthal orders have the form s times a smooth function of mu, so A must vanish as s^2 at each pole. Conversely this divisibility makes the velocity smooth as a function of the Cartesian unit vector. At r=b, outgoing propagation gives A_b=p_b+T_0(f-p_a) and B_b=T_2 conjugate(f), which proves (1). There is no gamma_b/gamma_a factor: realness pairs the amplitudes separately on each sphere, and gamma_R is real and nonzero.

Every smooth g has a smooth twice antiderivative G with KG=conjugate(f), unique modulo linear polynomials. KP_l=P_l^2, hence T_2K=KT_0. The Legendre differential equation and the derivative expansion give

    K P_l=-l(l-1)P_l+2 sum_(j<l,l-j even)(2j+1)P_j.              (3)

For completeness, P_l'=sum_(j<l,l-j odd)(2j+1)P_j follows by telescoping P_(j+1)'-P_(j-1)'=(2j+1)P_j. Using mu P_j=[(j+1)P_(j+1)+jP_(j-1)]/(2j+1) yields mu P_l'=l P_l+sum_(j<l,l-j even)(2j+1)P_j. Substitute into KP_l=2mu P_l'-l(l+1)P_l. All operations extend termwise to smooth functions by rapid coefficient decay.

The coefficient-one plane is p_R=sum_(j>=0)(2j+1)i^j j_j(R)P_j, with every j retained. This expansion follows by integrating exp(iR mu) against Rodrigues' formula for P_j and the above convergent j_j series. Direct multiplication gives

    j_j(b)-conjugate(t_j)j_j(a)=i I_j h_j(a).

Indeed multiplying both sides by conjugate(h_j(a)) reduces both to i[y_j(b)j_j(a)-j_j(b)y_j(a)]. Expanding (1) using (3) and dividing by 2(2j+1) gives

    sum_(l>=j+2,l=j mod2)(t_l-conjugate(t_j))G_l
           -i c_j I_j G_j=F_j.                                 (4)

Subtract row j+2 from row j and set G_j=H_j-H_(j+2), obtaining (2). Conversely a rapidly decreasing solution of (2) defines a smooth G this way. The residual of (4) is constant on each parity. It tends to zero because H,G,F tend rapidly to zero and t_j is bounded and tends to zero. Thus both constants vanish. This last step excludes formal nondecaying solutions of the recurrence.

# Lemma 2: complete analytic tail estimates

## statement

For j>=64, the diagonal D_j is nonzero. After setting w_l=16^l/l!, x_j=H_(j+2)/w_(j+2), and dividing row (2) by D_j w_(j+2), the sum of the complex L1 norms of its two offdiagonal coefficients is less than 4*10^(-96). The L1 norm of its right side is less than 10^(-12). These bounds apply to every tail row, without a terminal truncation.

## proof

The bracket signs in the finite certificate give 4<a<4.5 and 7.7<b<8. The roots are uniquely the first two: F(z)=sin(z)-z cos(z) has derivative z sin(z), is positive on (0,pi], is strictly decreasing between pi and 2pi with one zero, and strictly increasing between 2pi and 3pi with one zero. The displayed brackets locate these zeros before 3pi/2 and 5pi/2, respectively. In particular rho=a/b<45/77 and rho>1/2.

Put eta=99/100, U=8/5. For l>=64 and 0<z<=8, the j_l series is alternating with term ratios at most 32/(2l+3)<1, hence

    0<j_l(z)<=z^l/(2l+1)!!.

Normalize -y_l(z) by (2l-1)!! z^(-l-1). Its terms through n=l are positive. The first is 1, the next is at most 32/(2l-1), and all subsequent ratios in this finite part are at most 32/l<=1/2: n(2l+1-2n)>=l for 1<=n<=l. Thus their sum is at most 1+64/(2l-1). The absolute value of the remaining tail is at most

    delta_l = [32^(l+1)/((l+1)!(2l-1)!!)]/[1-64/(6(l+2))].

This follows by bounding its first term and the ratios from the next term onward by 64/[6(l+2)]. Both factors decrease with l, and the certificate verifies delta_64<1/100 by exact fractions. Consequently

    eta(2l-1)!! z^(-l-1) <= N_l(z):=-y_l(z)
                              <= U(2l-1)!! z^(-l-1).            (5)

The upper constant is valid since 1+64/127+1/100<8/5.

Let epsilon_l=(100/99)8^(2l+1)/[(2l-1)!!(2l+1)!!]. Then 0<j_l(z)/N_l(z)<=epsilon_l and epsilon_(l+1)/epsilon_l=64/[(2l+1)(2l+3)]. The exact fraction check gives epsilon_64<10^(-90) and, more sharply, 40000 epsilon_64<4*10^(-96).

Writing u=j_l(a)/N_l(a), v=j_l(b)/N_l(b) yields

    t_l=[N_l(b)/N_l(a)] [(1+uv)+i(v-u)]/(1+u^2).

Thus R_l=Re(t_l)>0, |I_l|<=epsilon_l R_l, and

    R_(l+2)/R_l <= (U/eta)^2 (45/77)^2(1+epsilon_64^2)^2<9/10.

The last strict rational inequality is checked in the script. Also R_l>rho^(l+1)/2. Since the real part of D_l is R_(l+2)-R_l, we have |D_l|>=R_l/10>rho^(l+1)/20. For a complex number |z|_1<=2|z|. Therefore the lower and upper weighted offdiagonal coefficients have L1 norms bounded respectively by

    10 l(l+1)(l+2)epsilon_l/256,
    10(l+6)256 epsilon_(l+2)/[(l+3)(l+4)].                       (6)

Each bound decreases for l>=64, as follows directly on dividing the expression at l+1 by that at l and using the epsilon ratio. Their sum at 64 is less than 40000 epsilon_64. This proves the asserted all-row tail norm bound.

For the forcing, |I_l h_l(a)|<=j_l(b)+[N_l(b)/N_l(a)]j_l(a)<4 b^l/(2l+1)!!, and hence |F_l|<=2b^l/(2l+1)!!. Using (5), rho>1/2, b^2/a<16, and (2l+1)!!>=2^l l! gives

    |(F_l-F_(l+2))/D_l| <=160*8^l/l!.

Convert to complex L1 norm and divide by w_(l+2). The resulting bound is (5/4)(l+1)(l+2)2^(-l), decreasing for l>=64 and less than 10^(-12) there. This proves the lemma.

# Lemma 3: finite core certificate and infinite inverse

## statement

Equation (2) has a solution with sup_(j>=0)|H_(j+2)/w_(j+2)|_1 finite. It is unique in that weighted space. All coefficients in Lemma 1 therefore solve the complete range equation.

## proof

Use the complex L1 norm and the supremum norm on sequences. Split rows and unknowns at J=64. Let B be the normalized finite tridiagonal block on rows 0,...,63, separately on the two parities; C its coupling to the tail; L the tail coupling to this core; and E the offdiagonal operator within the tail. The first lower coefficients vanish because c_0=c_1=0. The normalized operator is

    [ B  C ]
    [ L I+E].

The certificate isolates a,b with signed interval endpoints of width 2*10^(-75). Approximate Newton values are used only to select the intervals; acceptance uses interval evaluation of sin(z)-z cos(z). The sin/cos Taylor polynomials have 180 terms and remainder intervals +/-10^(-250), justified by 8^361/361! and 8^360/360! <10^(-250). The j_l series has 300 terms and relative remainder +/-10^(-280), justified by 2(32/3)^300/300!<10^(-280). The y_l values use the exact three-term recurrence from y_0,y_1. At l=1 the exact root condition sets j_1=0. All other arithmetic is directed interval arithmetic. For complex reciprocal z^-1=conjugate(z)/(Re(z)^2+Im(z)^2), the squared modulus interval must have positive lower endpoint.

The Thomas elimination is performed on each parity block. If ell_j,u_j are the normalized offdiagonals, the pivot is 1-ell_j c_previous, c_j=u_j/pivot. Every pivot excludes zero. For arbitrary unit sup-norm right side, a forward upper bound obeys beta_j=|pivot^-1|_1(1+|ell_j|_1 beta_previous), and backward bounds obey xi_j=beta_j+|c_j|_1 xi_next. Taking the largest xi gives a rigorous operator norm bound for B^-1. The script applies these inequalities with outward rounding; it does not infer invertibility from a residual.

The actual output certifies

    ||B^-1|| <20324,
    ||C|| <7*10^(-103),
    ||L|| <5*10^(-100),
    ||E|| <=40000 epsilon_64 <4*10^(-96),
    max(||B^-1||||C||, ||L||+40000 epsilon_64) <4*10^(-96).

The last bound is also computed with exact fraction/interval values, so it is not a sum of rounded displayed caps. Preconditioning by diag(B^-1,I) produces identity plus an operator of norm less than 4*10^(-96), invertible by the convergent geometric series in the bounded-sequence Banach space. Lemma 2 places the full forcing in that space, and the finite forcing is finite. Thus the solution exists and is unique.

The actual solution of the finite block is interval enclosed as well. If M=||B^-1||, C0=||C||, L0=||L||, q=40000 epsilon_64, and z0 is the finite solution, then

    ||x_core|| <=[||z0||+M C0*10^(-12)/(1-q)]/[1-M C0 L0/(1-q)],
    ||x_tail|| <=[10^(-12)+L0||x_core||]/(1-q),
    ||x_core-z0|| <=M C0||x_tail||.

The output includes enclosures for every H_2 through H_65 with this last correction. Their detailed values are not needed for existence. Factorial decay gives rapid decay of H,G and of all differentiated angular expansions. Lemma 1 then recovers the original infinite equations, not merely the differenced ones.

# Lemma 4: reconstruction of both whole physical boundary traces

## statement

The solution of Lemma 3 reconstructs smooth real velocities on both complete spheres and a Helmholtz field W with W-(p-q_0) outgoing, satisfying both full first-order wall equations including the two critical poles on each sphere.

## proof

Set G_j=H_j-H_(j+2) for j>=2, G_0=G_1=0, G=sum G_j P_j, and f=conjugate(KG). Define

    A(r,mu)=p(r,mu)+sum_(l>=0) [(f_l-(2l+1)i^l j_l(a))/h_l(a)] h_l(r)P_l(mu),
    B(r,mu)=sum_(l>=2) G_l [h_l(r)/h_l(a)]P_l^2(mu),
    W=-q_0+A+B exp(2i phi).                                    (7)

Here f_l=conjugate(-l(l-1)(H_l-H_(l+2))+2(2l+1)H_(l+2)). The formulas retain the full coefficient-one plane. By the exact range equation, A_a=f, B_a=conjugate(f) and A_b=conjugate(B_b). Let f_R=A_R. At a, f_a=s^2 conjugate(G''); at b, B_b=K(T_0G), so f_b=s^2 conjugate((T_0G)''). Both g_R=f_R/s^2 extend smoothly to the endpoints.

The required real velocities are

    v_R=-2 Re(f_R exp(-i phi))/(gamma_R s)
       =-2[theta_1 Re(g_R)+theta_2 Im(g_R)]/gamma_R.             (8)

The second expression is a smooth function of the Cartesian unit vector and proves pole regularity without deleting the critical poles. It gives W_R=-v_R gamma_R s exp(i phi) on the whole sphere. Both root derivatives are nonzero by the strict derivative of sin(z)-z cos(z) at the roots.

We verify the field, not just its formal trace. Lemma 3 implies |G_l| and |f_l| are bounded by a polynomial in l times 16^l/l!. The plane coefficients have factorial decay by the j_l series. The exact finite h_l polynomial gives, for fixed r>0,

    |h_l(r)|<= e^r(2l-1)!! r^(-l-1).

Indeed reverse its coefficient order: the coefficient at n-1 divided by that at n, after the factor r, is at most r/(l-n+1); summing yields e^r times the last coefficient. Divide by the lower bound (5) for |h_l(a)| to obtain |h_l(r)/h_l(a)|<=C(a/r)^(l+1) on each compact positive radial interval. Derivatives add only polynomial and fixed exponential factors. Angular polynomial derivatives likewise have at most polynomial factors of l on the sphere. Thus all series in (7) and all their derivatives converge on every compact subset of r>0, in particular up to both whole walls. Each is a Helmholtz series, hence solves the equation there.

For radiation, write h_l(r)=(-i)^(l+1)e^(ir)Q_l(r)/r. For r>=1 the same reversed-coefficient argument gives |Q_l(r)|<=e(2l-1)!! and |Q_l'(r)|<=e l(2l-1)!!/r^2. The outgoing coefficients in (7) multiplied by (2l-1)!!, any fixed exponential in l, and any polynomial in l are summable, by the factorial coefficient bounds and (5). The spherical angular harmonics and their derivatives can be bounded by such factors. We may consequently sum the r^-1 outgoing far fields uniformly, and sum (partial_r-i) of the series with bound O(r^-2). This is the outgoing Sommerfeld condition, with its usual uniform angular meaning. The outgoing correction is therefore an actual smooth Helmholtz field, not a finite expansion or formal germ.



<!-- COMPLETE SUPPLIED FILE: G.md -->

# The paired complex domain of the actual logarithmic-wall correction

This is a conditional theorem about the actual representation used in phase003 LOG, not a theorem for all original obstacles. It assumes a smooth first plane field explicitly; its existence is not imported from a historical verdict. All assertions below have proofs here. The prescribed plane is p=exp(i z), with k=1 and d=e_z; rotation and scaling restore the original fixed k,d without changing its coefficient.

## 1. Hypotheses and notation

Let a<b be the first two positive zeros of j_1(r)=sin(r)/r²-cos(r)/r, and kappa_R=j_1'(R). Write Q={theta in C³: theta.dot.theta=1}, Psi=theta_x+i theta_y, mu=theta_z, and s=sqrt(1-mu²) on the real sphere. Products and gradients on Q use the complex bilinear metric, not conjugate products. Complex conjugation is used only for reality on the real sphere and explicitly indicated coefficients.

Assume the first field W=-q0+A(r,mu)+B(r,mu)exp(2i phi), q0=j_1(r)Psi, solves Helmholtz on r>0. Assume A-p and B exp(2i phi) are outgoing, smooth through the two whole spheres, and

    A(R,mu)=f_R(mu), B(R,mu)=conjugate(f_R(mu)),
    f_R=(1-mu²)k_R(mu),
    v_R=-2 Re(f_R exp(-i phi))/(kappa_R s).             (1)

Assume k_R is entire in mu; its conjugate on the real line extends by k_R#(z)=conjugate(k_R(conjugate z)). Thus v_R extends holomorphically to C³ as a linear combination of Psi k_R#(mu) and Psi_- k_R(mu). It is real on S² and has only azimuthal orders +/-1. These are the actual first-field properties proved in phase003 P2 from its smooth first-field hypothesis; here they are explicit hypotheses, not hidden certificate premises.

Let g_a(t),g_b(t) be real-on-S² entire angular functions, smooth in real t in the topology of uniform convergence with all derivatives on each complex compact, with

    g_R(0)=0, partial_t g_R(0)=v_R/R.                 (2)

Assume each g_R(t), for t!=0, has finitely many azimuthal orders, with entire mu coefficients and the usual smooth pole factors. Define

    rho_R(t,theta)=R exp(g_R(t,theta)),
    delta=rho_b-rho_a.                               (3)

For small real t these are positive, strictly nested real analytic radial walls. The phase003 LOG realization satisfies every hypothesis: its fixed-n gamma_R,n is a finite polynomial in the entire first velocity and the quadratic higher wall coefficients; at each t!=0 its cutoff sum has finitely many n. Finiteness here concerns only the azimuthal orders of the walls at a fixed parameter, not the incident plane or field harmonics.

Let U_t(r,theta)=q_t(r theta)+s_tilde_t(r,theta), where q_t is globally entire and solves Helmholtz and s_tilde is holomorphic on C* times Q and represents a centered outgoing Helmholtz field on the real r>0 domain. Smooth dependence in these compact topologies is assumed where a parameter derivative is used. The actual common trial field in LOG has these properties. For the rank calculation below also assume U_0=q0. Define the ACTUAL residuals

    R_R(theta)=U_t(rho_R(theta),theta).               (4)

No vanishing of these residuals at t!=0 is assumed. Write A(Q) for all holomorphic functions on Q. The smaller complete harmonic space X used in LOG consists of coefficients with sum A^l |F_lm| finite for every A>0; all actual quantities in (3),(4) have the entire C³ extensions asserted there. We do not need a general extension theorem identifying A(Q) with restrictions from C³.

## 2. The first relative logarithmic velocity is nonzero

Put h_l=j_l+i y_l and t_l=h_l(b)/h_l(a). There is no real zero of h_l, since the Wronskian j_l y_l'-j_l' y_l=r^-2 is nonzero. For every l>=2, Im t_l!=0. Here is a direct radial proof sufficient for this assertion. If Im t_l=0, the real determinant j_l(b)y_l(a)-y_l(b)j_l(a) vanishes, so a nonzero real radial solution gives a Dirichlet solution w=r u of

    -w''+l(l+1)w/r²=w, w(a)=w(b)=0.

The function w_1=-r j_1(r) is positive on (a,b), solves the same equation for l=1 and vanishes simply at both ends. The identity

    integral [|w'|²+(2/r²-1)|w|²]
        = integral w_1² |(w/w_1)'|² >=0

holds first for compactly supported smooth w and then for H_0^1(a,b) by density (or by the boundary limits for a radial Dirichlet solution). Adding [l(l+1)-2]/r² gives a strictly positive quadratic form on any nonzero w when l>=2, a contradiction. This also proves d_l=j_l(b)-t_l j_l(a)!=0 for l>=2. The Wronskian follows directly from the radial equation and the displayed j_1 formulas/standard initial j_0,y_0 formulas; no numerical sign is used.

Suppose v_b/b=v_a/a. Comparing the exp(-i phi) coefficients of (1) gives

    f_b=C f_a, C=b kappa_b/(a kappa_a) in R.

Reality gives the same relation for B. The outgoing m=2 field has radial transfer B_b,l=t_l B_a,l for every l>=2. Since t_l is nonreal, (t_l-C)B_a,l=0 implies B=0 at a and b, and hence f_a=f_b=0. Now the zonal A=p+outgoing would vanish on both spheres. In its degree-two Legendre coefficient the regular plane coefficient is 5 i², nonzero; imposing the inner zero fixes its outgoing coefficient, and the outer zero would require 5 i² d_2=0. This contradicts the preceding nonresonance proof. The complete plane expansion used for this one coefficient is p=sum_l (2l+1)i^l j_l(r)P_l(mu), obtained by projecting exp(i r mu); all its other modes remain present. Therefore

    w:=v_b/b-v_a/a is not identically zero.            (5)

In particular some real mu_0 in (-1,1) has a nonzero order-one azimuthal coefficient of w. No finite approximation of the first field enters this argument.

## 3. Infinitely many intersections of the ACTUAL two complex walls

Fix such a mu_0 and c=1-mu_0²>0. The complex latitude is

    theta(z)=((z+c/z)/2,(z-c/z)/(2i),mu_0), z in C*.  (6)

Here Psi=z and Psi_-=c/z; the real latitude is |z|=sqrt(c). Let L_t(z)=(g_b-g_a)(t,theta(z)). By (2),(5) its order-one Laurent coefficient is t times a fixed nonzero coefficient plus O(t²), uniformly in this real-circle coefficient norm. Thus it is nonzero for every sufficiently small nonzero real t. By the finite-azimuth hypothesis L_t is a Laurent polynomial. Reality on the real latitude implies its coefficients satisfy c_-m=c^m conjugate(c_m). Consequently it has both a strictly positive and a strictly negative degree; it is not a one-sided polynomial with a missing pole.

Every nonconstant Laurent polynomial with both such degrees takes every complex value on C*. Indeed, multiplying L_t(z)-v by z^M, where -M is its lowest degree, yields a nonconstant polynomial with nonzero constant term and nonzero leading term; the fundamental theorem of algebra supplies a nonzero root. Apply this to each of the distinct values

    log(a/b)+2pi i n, n in Z.                        (7)

Choose one root z_n for each n. They are distinct, and (3),(7) give rho_b(theta(z_n))=rho_a(theta(z_n))!=0. These are intersections in C* times Q of the ACTUAL two logarithmic graphs at the fixed parameter t. This holds for every sufficiently small nonzero real t. The number of terms in L_t may depend on t, and no limit interchanging that number with n was used.

## 4. Complete paired holomorphic gluing and the actual residual

At every intersection, traces F_R=V(rho_R,theta) of one holomorphic V on C* times Q satisfy F_b=F_a. If a trace vanishes on the whole real sphere it vanishes on Q: use local real analytic coordinates on S² and their complexification, apply the one-variable identity theorem successively to the two coordinates, and then continue on connected Q. For connectedness, its dense open chart Psi!=0 has coordinates (mu,Psi) in C times C*, and points of the complementary divisor are limits in their smooth local charts. Thus an exact physical zero trace in this representation also vanishes on the complete complex graph. More strongly, for arbitrary traces,

    (F_b-F_a)/delta belongs to A(Q).                 (8)

Away from delta=0 the quotient is holomorphic. Near any zero, both radii are close to their common nonzero value. The identity

    V(rho_b,theta)-V(rho_a,theta)
      =delta integral_0^1 V_r(rho_a+u delta,theta)du

is valid there on a radial disc avoiding zero and proves extension across zeros of every multiplicity. These local extensions agree with the quotient wherever delta!=0, hence glue globally. Conversely, if F_a,F_b are holomorphic and (8) holds with quotient H, the function

    V(r,theta)=F_a(theta)+(r-rho_a(theta))H(theta)

is holomorphic on C* times Q and has both traces. This converse is about holomorphic interpolation only; it asserts neither Helmholtz nor outgoingness.

In particular (8) holds for the ACTUAL residual pair (4). Thus the following obstruction is not a claim that this residual fails the paired domain.

There are infinitely many independent continuous linear constraints on the paired trace space even if the input is restricted to X times X and its individual degree-one projections are zero. At N distinct points (6),(7), take F_a=0 and F_b=Psi² P(Psi), with degree(P)<N. The N values are z_n² P(z_n); the Vandermonde matrix is invertible since the z_n are distinct and nonzero. Each monomial Psi^j, j>=2, is a homogeneous harmonic polynomial of degree j, so these test functions have no degree-one component and belong to X. This proves independence of the N evaluation differences on that projected input space for arbitrary N. If the outputs themselves are projected by deleting degree one, their evaluation differences differ from zero by evaluations of a member of the three-complex-dimensional degree-one space. Quotienting the N evaluations by that at-most-three-dimensional range still leaves at least N-3 independent restrictions. Thus projecting away resonance does not supply an inverse on an open product of arbitrary high-mode data.

The same argument excludes an inverse after any fixed finite set of harmonic degrees is deleted: start the test monomials at a degree larger than all deleted degrees, and quotient the evaluations by the finite-dimensional range of the deleted functions. The rank deficiency still tends to infinity with N.

## 5. Geometry corrections in the actual paired domain

Linearize the full residual map in a common field increment dot U and real logarithmic graph increments h_a,h_b. Its exact derivative is

    dot R_R=dot U(rho_R,theta)+rho_R U_r(rho_R,theta) h_R. (9)

At a complex intersection r*, subtraction gives

    dot R_b-dot R_a=r* U_r(r*,theta)(h_b-h_a).        (10)

The actual Newton target -R has zero difference there. Hence (10) is a necessary condition on its geometry increments. There is no premise that U_r is nonzero at every intersection, and no division by it is performed.

A sufficient holomorphic-domain repair is

    h_b-h_a=delta H, H in A(Q).                     (11)

Indeed the difference of r U_r at the two radii is divisible by delta by Section 4. Consequently the difference of the two geometry terms in (9) is divisible by delta; the common-field terms already are. This places the full derivative in the same paired domain as the ACTUAL target. In particular h_a=0, h_b=delta H with H an entire real-on-S² polynomial is allowed.

There is also an exact finite update, not just its linearization:

    rho_a^new=rho_a,
    rho_b^new=rho_b exp(delta H).                    (12)

It preserves every old complex intersection, has nonzero complex radius everywhere, and remains positive and strictly nested on the real sphere for a sufficiently small real H. Its new difference is divisible by delta, since

    rho_b^new-rho_a
       =delta [1+rho_b H E(delta H)], E(z)=(exp(z)-1)/z, E(0)=1.

New complex intersections can appear; the bracket is not claimed to be a unit. If H vanishes at the two poles, their radii also remain fixed.

This repair retains the five real low-mode controls near the physical base. Let V_5=span_R{x²,xy,y²,xz,yz} on S² and let

    ell(c_x,c_y,c_z)=(Re c_x,(Im c_x+Re c_y)/2,Im c_y,Re c_z,Im c_z).

For H in V_5 the real linear map

    H -> ell(integral theta rho_b U_r(rho_b,theta) delta H dOmega) (13)

is invertible onto R^5 for all sufficiently small real t. At zero its nonzero real scalar factor is b kappa_b(b-a); the remaining map is H -> ell(integral theta Psi H). For H=alpha x²+beta xy+gamma y²+d xz+e yz the vector integral equals

    ((4pi/15)(3alpha+gamma+i beta),
     (4pi/15)(beta+i(alpha+3gamma)),
     (4pi/15)(d+i e)).                              (14)

These five coordinates have an invertible real matrix (the alpha,gamma block is [[3,1],[1,3]]). Formula (14) follows from integral x^4=4pi/5 and integral x²y²=4pi/15, with every odd monomial integrating to zero. Compact smooth dependence in (2),(4) implies continuity of the matrix (13), so its determinant remains nonzero. This proves actual rank five, not a formal claim of a full nonlinear inverse. At nonzero residual the sixth real moment need not be the same simple base hyperplane; its physical flux condition remains to be solved together with the PDE.

## 6. The additional Helmholtz constraint at a complex crossing

This section proves, rather than imports, the needed complex curved-surface version of the nodal-angle test. Near a transverse intersection of two holomorphic hypersurfaces S_a,S_b in a complex Euclidean three-fold, take local defining functions F_a,F_b with independent differentials. Put

    A=grad F_a.dot.grad F_a,
    B=grad F_a.dot.grad F_b,
    C=grad F_b.dot.grad F_b

on their intersection curve. On a connected patch assume A C (A C-B²)!=0. If a nonzero holomorphic Helmholtz solution vanishes on both hypersurfaces, then on that patch

    B²/(A C)=cos²(pi q/m)                           (15)

for some integers m>=2 and 1<=q<=m-1, constant on the patch. In particular a nonreal value at a single point excludes every such nonzero solution in a neighborhood.

Proof. Use holomorphic coordinates s=F_a,t=F_b,w along the curve. A function vanishing on s=0 and t=0 is divisible by st, by its convergent power series. Write its expansion by total transverse degree as sum_(j>=2) p_j(s,t;w). Some first p_m is not identically zero as a function of w, otherwise the solution is identically zero on the coordinate neighborhood. All coefficients of transverse degrees below m vanish identically. The terms of transverse degree m-2 in the transformed Helmholtz equation therefore give

    (A(w) partial_s²+2B(w) partial_s partial_t+C(w) partial_t²)p_m=0. (16)

Mixed derivatives in w, lower-order terms, coefficient variations in s,t and the zeroth-order Helmholtz term have larger transverse degree. At each w where p_m is nonzero, let lambda_+,lambda_- be the two distinct nonzero roots of C lambda²-2B lambda+A=0. The homogeneous solutions of (16) of degree m are exactly

    a(s-lambda_+ t)^m+b(s-lambda_- t)^m.

To justify completeness, use the invertible coordinates u=s-lambda_+t,v=s-lambda_-t; (16) is a nonzero multiple of partial_u partial_v. Its homogeneous kernel is span{u^m,v^m}. Vanishing on both s=0 and t=0 gives a+b=0 and lambda_+^m=lambda_-^m. Thus their ratio is a nontrivial mth root of unity, and

    B²/(AC)=(lambda_+/lambda_-+2+lambda_-/lambda_+)/4,

which is exactly (15). The nonzero coefficient set of p_m is open and dense on the curve patch. There are only finitely many values in (15) for this m; holomorphy and connectedness force one constant value, which extends over its exceptional zeros. This proves the assertion. The argument is local and also works in the radial complex cover: (r,theta)->r theta is a local biholomorphism when r!=0 and theta in Q, as its derivative has trivial kernel.

For the actual log walls take F_R=r-rho_R(theta). At a crossing, their Euclidean gradients are theta-grad_Q g_R. Hence the exact test is

    A=1+grad_Q g_a.dot.grad_Q g_a,
    B=1+grad_Q g_a.dot.grad_Q g_b,
    C=1+grad_Q g_b.dot.grad_Q g_b.                    (17)

All terms, including the constant 1, are retained. They cannot be replaced by real-sphere Hermitian norms. Formula (17) provides an executable test at the actual intersections from Section 3. We have NOT proved that it has a forbidden value for the frozen LOG walls.

Literature grounding, not a black-box dependency: Cao–Diao–Liu–Zou, arXiv:1902.05798, paper_id=1902.05798, Theorem 2.1, states that a Laplacian eigenfunction on an open real planar domain with two straight nodal line segments meeting at an irrational multiple of 2pi has infinite vanishing order there. Definition 1.1 specifies straight line segments. Its full reflection proof and Lemma 6.3's Bessel coefficient proof were read in local N19.txt. Straight real reflections do not apply to our curved complex hypersurfaces. Only the leading-harmonic idea is reused, with the complete transverse proof above; no claim about the original arbitrary C-infinity obstacles is inferred from the planar theorem.

## 7. Main scoped conclusion and first unproved implication

Under the explicit first-field and LOG-representation hypotheses of Section 1, every sufficiently small nonzero real parameter has infinitely many actual complex wall intersections. Common-field traces satisfy the exact global divisibility (8), and the ACTUAL complete residual satisfies it. These constraints remain infinite after deleting finitely many modes. The corrections (11),(12) respect this domain and retain actual rank-five real moment control. Exact common zero walls would additionally satisfy the complex Helmholtz condition (15),(17) wherever its nondegeneracy hypotheses hold.

This repairs the domain of the proposed deformed-wall inverse and supplies an additional PDE test; it does not construct that inverse. The first unproved implication is a small, nontrivial, globally entire-incidence/outgoing solution of the full corrected PDE and both real wall equations at a nonzero parameter, including finite resonance. In particular dot U=-U_t formally removes all traces but also removes the entire trial field and its prescribed seed/plane direction; it is not the required correction. A common field outside arbitrary obstacles need not have the global radial complex continuation assumed here. Neither an obstruction for this representation nor a local pass proves original uniqueness. Reaching the fixed coefficient-one plane remains downstream.

Reproducibility: equations (1)–(17) are exact. The only algebraic existence step is the fundamental theorem of algebra applied separately to each full finite Laurent polynomial (not a field truncation). All moment identities are exact sphere integrals. No residual or numerical cutoff is used as a theorem.


<!-- COMPLETE SUPPLIED FILE: C.md -->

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


<!-- COMPLETE SUPPLIED FILE: core.py -->

```python
"""Directed-rounding finite core and exact-rational tail certificate.
Python standard library only. This is NOT an original-obstacle solution.
All Decimal interval operations enclose their exact real operations.
"""
from decimal import Decimal as D, localcontext, getcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
getcontext().prec=110
BASE=Path(__file__).resolve().parent
if not str(BASE).startswith(chr(92)*2+'?'+chr(92)): BASE=Path(chr(92)*2+'?'+chr(92)+str(BASE))
def down(fn):
    with localcontext() as c:c.rounding=ROUND_FLOOR; return +fn()
def up(fn):
    with localcontext() as c:c.rounding=ROUND_CEILING; return +fn()
class R:
    def __init__(self,lo=0,hi=None):
        if isinstance(lo,R):self.lo,self.hi=lo.lo,lo.hi;return
        self.lo=D(lo);self.hi=D(lo if hi is None else hi)
        assert self.lo<=self.hi
    def __add__(self,o):
        o=R(o);return R(down(lambda:self.lo+o.lo),up(lambda:self.hi+o.hi))
    __radd__=__add__
    def __neg__(self):return R(self.hi.copy_negate(),self.lo.copy_negate())
    def __sub__(self,o):return self+-R(o)
    def __rsub__(self,o):return R(o)+-self
    def __mul__(self,o):
        o=R(o)
        return R(min(down(lambda:a*b) for a in (self.lo,self.hi) for b in (o.lo,o.hi)),
                 max(up(lambda:a*b) for a in (self.lo,self.hi) for b in (o.lo,o.hi)))
    __rmul__=__mul__
    def inv(self):
        assert self.lo>0 or self.hi<0,("division contains zero",self.ser())
        return R(down(lambda:1/self.hi),up(lambda:1/self.lo))
    def __truediv__(self,o):return self*R(o).inv()
    def __rtruediv__(self,o):return R(o)*self.inv()
    def sq(self):
        lo=D(0) if self.lo<=0<=self.hi else min(down(lambda:self.lo*self.lo),down(lambda:self.hi*self.hi))
        return R(lo,max(up(lambda:self.lo*self.lo),up(lambda:self.hi*self.hi)))
    def norm(self):return max(abs(self.lo),abs(self.hi))
    def ser(self):return [str(self.lo),str(self.hi)]
class C:
    def __init__(self,re=0,im=0):
        if isinstance(re,C):self.re,self.im=re.re,re.im;return
        self.re,self.im=R(re),R(im)
    def __add__(self,o):
        o=C(o);return C(self.re+o.re,self.im+o.im)
    __radd__=__add__
    def __neg__(self):return C(-self.re,-self.im)
    def __sub__(self,o):return self+-C(o)
    def __rsub__(self,o):return C(o)+-self
    def __mul__(self,o):
        o=C(o);return C(self.re*o.re-self.im*o.im,self.re*o.im+self.im*o.re)
    __rmul__=__mul__
    def conj(self):return C(self.re,-self.im)
    def inv(self):
        den=self.re.sq()+self.im.sq()
        assert den.lo>0,("complex zero denominator",self.ser())
        return C(self.re/den,-self.im/den)
    def __truediv__(self,o):return self*C(o).inv()
    def norm(self):return up(lambda:self.re.norm()+self.im.norm())
    def ser(self):return {"re":self.re.ser(),"im":self.im.ser()}
I=C(0,1)
def rat(f):
    f=F(f);return R(f.numerator)/f.denominator
def df(n):
    ans=1
    for j in range(n,0,-2):ans*=j
    return ans
def sincos(x):
    x=R(x);sx=st=x;cx=ct=R(1);xx=x*x
    for m in range(1,180):
        st=st*(-xx)/((2*m)*(2*m+1))
        ct=ct*(-xx)/((2*m-1)*(2*m))
        sx=sx+st;cx=cx+ct
    rem=R("-1e-250","1e-250")
    return sx+rem,cx+rem
assert F(8**361,factorial(361))<F(1,10**250)
assert F(8**360,factorial(360))<F(1,10**250)
def point_sincos(x):
    sx=st=x;cx=ct=D(1)
    for m in range(1,220):
        st*=-x*x/D(2*m*(2*m+1));ct*=-x*x/D((2*m-1)*2*m)
        sx+=st;cx+=ct
    return sx,cx
def root(seed):
    x=D(seed)
    for _ in range(15):
        s,c=point_sincos(x);x-=(s-x*c)/(x*s)
    eps=D("1e-75")
    lo=down(lambda:x-eps);hi=up(lambda:x+eps)
    def val(y):
        s,c=sincos(R(y));return s-R(y)*c
    fl,fh=val(lo),val(hi)
    assert (fl.lo>0 and fh.hi<0) or (fl.hi<0 and fh.lo>0)
    return R(lo,hi),{"bracket":[str(lo),str(hi)],"F_left":fl.ser(),"F_right":fh.ser()}
a,ar=root("4.49");b,br=root("7.725")
assert D(4)<a.lo<a.hi<D("4.5")
assert D("7.7")<b.lo<b.hi<D(8)
def jy(x,nmax):
    s,c=sincos(x)
    ys=[-c/x,-c/(x*x)-s/x]
    for n in range(1,nmax):ys.append((2*n+1)*ys[-1]/x-ys[-2])
    js=[];pref=R(1)
    for n in range(nmax+1):
        if n:pref=pref*x/(2*n+1)
        term=total=R(1)
        for m in range(1,300):
            term=term*(-x*x)/(2*m*(2*n+2*m+1));total=total+term
        js.append(pref*(total+R("-1e-280","1e-280")))
    js[1]=R(0) # exactly sin(x)-x cos(x)=0 by definition of both isolated roots
    return js,ys
assert F(32**300,factorial(300)*3**300)*2<F(1,10**280)
J=64
ja,ya=jy(a,J+5);jb,yb=jy(b,J+5)
t=[C(jb[l],yb[l])/C(ja[l],ya[l]) for l in range(J+6)]
t[1]=C(yb[1]/ya[1],0)
cj=lambda j:rat(F(j*(j-1),2*j+1))
fj=[I/2*[C(1),-I,C(-1),I][j%4]*C(t[j].im)*C(ja[j],ya[j]) for j in range(J+6)]
w=[rat(F(16**l,factorial(l))) for l in range(J+8)]
lo=[];upper=[];rhs=[];diag=[]
for j in range(J+2):
    dj=t[j+2]-t[j].conj()+I*cj(j)*C(t[j].im)+I*cj(j+2)*C(t[j+2].im)
    dj.inv() # certified nonzero
    diag.append(dj)
    lo.append((-I*cj(j)*C(t[j].im)/dj)*C(w[j]/w[j+2]))
    upper.append((-I*(2+cj(j+2))*C(t[j+2].im)/dj)*C(w[j+4]/w[j+2]))
    rhs.append((fj[j]-fj[j+2])/dj/C(w[j+2]))
core=[C() for _ in range(J)];inv_norm=D(0);pivots=[]
for parity in (0,1):
    rows=list(range(parity,J,2));cp=[];yp=[];ybounds=[]
    for n,j in enumerate(rows):
        pivot=C(1) if n==0 else C(1)-lo[j]*cp[-1]
        ip=pivot.inv()
        yp.append((rhs[j] if n==0 else rhs[j]-lo[j]*yp[-1])*ip)
        cp.append(upper[j]*ip if n+1<len(rows) else C(0))
        bound=ip.norm() if n==0 else up(lambda:(1+lo[j].norm()*ybounds[-1])*ip.norm())
        ybounds.append(bound)
        pivots.append({"row":j,"pivot":pivot.ser(),"inverse_l1_bound":str(ip.norm())})
    xx=C();xn=D(0)
    for n in range(len(rows)-1,-1,-1):
        xx=yp[n]-cp[n]*xx;core[rows[n]]=xx
        xn=up(lambda:ybounds[n]+cp[n].norm()*xn)
        inv_norm=max(inv_norm,xn)
Cnorm=max(upper[J-2].norm(),upper[J-1].norm())
Lnorm=max(lo[J].norm(),lo[J+1].norm())
# Exact all-order analytic constants, proved in the accompanying markdown.
eta,U=F(99,100),F(8,5)
deltaY=F(32**(J+1),factorial(J+1)*df(2*J-1))/(1-F(64,6*(J+2)))
eps=F(100,99)*F(8**(2*J+1),df(2*J-1)*df(2*J+1))
assert deltaY<F(1,100)
assert 1+F(64,127)+F(1,100)<U
assert eps<F(1,10**90)
rho_upper=F(45,77)
Re_ratio=(U/eta)**2*rho_upper**2*(1+eps*eps)**2
assert Re_ratio<F(9,10)
q=F(40000)*eps # L1 norm upper for every factorially weighted tail row
assert q<F(1,10**85)
Btail=F(1,10**12)
source_at_J=F(5,4)*(J+1)*(J+2)*F(1,2**J) # complex L1 norm, not just modulus
assert source_at_J<Btail
qD=rat(q).hi;Bt=rat(Btail).hi
MC=up(lambda:inv_norm*Cnorm)
block_delta=max(MC,up(lambda:Lnorm+qD))
assert block_delta<D("0.01")
x0=max(z.norm() for z in core)
den_interval=R(1)-R(MC)*R(Lnorm)/(R(1)-R(qD))
den=den_interval.lo
assert den>0
xcore=((R(x0)+R(MC)*R(Bt)/(R(1)-R(qD)))/R(den)).hi
xtail=((R(Bt)+R(Lnorm)*R(xcore))/(R(1)-R(qD))).hi
core_error=(R(MC)*R(xtail)).hi
core_exact=[]
for j,z in enumerate(core):
    err=R(-core_error,core_error)
    core_exact.append(C(z.re+err,z.im+err)*C(w[j+2]))
assert inv_norm<D(20324) and Cnorm<D('7e-103') and Lnorm<D('5e-100')
assert qD<D('4e-96') and block_delta<D('4e-96')
assert xtail<D('2e-12')
report={'scope':'Fresh finite-core and analytic-tail computation supporting the NEW nodal-angle invariant; no new first-order theorem is claimed','a':ar,'b':br,'J':J,'core_inverse_l1_bound':str(inv_norm),'core_to_tail':str(Cnorm),'tail_to_core':str(Lnorm),'tail_row_bound':str(qD),'block_bound':str(block_delta),'weighted_tail_solution_bound':str(xtail),'core_correction_bound':str(core_error),'H':[{'l':j+2,'enclosure':z.ser()} for j,z in enumerate(core_exact)],'pivots':pivots,'all_assertions_passed':True}
(BASE/'core.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print('fresh core and analytic tail: all assertions passed')

```

<!-- COMPLETE SUPPLIED FILE: core.json -->

```json
{
  "scope": "Fresh finite-core and analytic-tail computation supporting the NEW nodal-angle invariant; no new first-order theorem is claimed",
  "a": {
    "bracket": [
      "4.4934094579090641753078809272803220822155838722900408028958239619269503145961040987290578094558796915217692197",
      "4.4934094579090641753078809272803220822155838722900408028958239619269503145981040987290578094558796915217692197"
    ],
    "F_left": [
      "4.38610522054047869514830270354050274E-75",
      "4.38610522054047869514830270354059055E-75"
    ],
    "F_right": [
      "-4.38610522054047869514830270354058498E-75",
      "-4.38610522054047869514830270354050388E-75"
    ]
  },
  "b": {
    "bracket": [
      "7.7252518369377071641950689330629866263781593046107911866493282167296450016816888161845048457406957869727777167",
      "7.7252518369377071641950689330629866263781593046107911866493282167296450016836888161845048457406957869727777167"
    ],
    "F_left": [
      "-7.66133121396682554514366744402314331E-75",
      "-7.66133121396682554514366744401870014E-75"
    ],
    "F_right": [
      "7.66133121396682554514366744401925044E-75",
      "7.66133121396682554514366744402293800E-75"
    ]
  },
  "J": 64,
  "core_inverse_l1_bound": "20323.503481850152941088035726390523170813076301267735351044457990142013367881389433615322733880016016077587383",
  "core_to_tail": "6.2827967435904836294060189009475094239263146573107893628116434981347190370253853568195866914835688615515220989E-103",
  "tail_to_core": "4.9272705994499725477285507444965155598112815816844184709961787986831385088687512794419066491373569743951772432E-100",
  "tail_row_bound": "3.6374452150708317985573796657624572757839990512066769160874489070382618480708654459579241756170576926835767816E-96",
  "block_bound": "3.6379379421307767958121525208369069273399801793648453579345485249181301619217523210858683662819714283810162994E-96",
  "weighted_tail_solution_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005140843605852750469E-12",
  "core_correction_bound": "1.2768844149411799661052852222799638480607577325813222436535419190028326906059309205528500291287684751787673521E-110",
  "H": [
    {
      "l": 2,
      "enclosure": {
        "re": [
          "0.054360237142534001449678818131628253257617999649000371428914988604207761046990682994789353441988782311588938745",
          "0.054360237142534001449678818131628253257617999649000371428914988604210463742711598380049855919273245476108498791"
        ],
        "im": [
          "0.079186989935420964160924378724421955378620213739343803791559930807233999720952965398909298420064528103172686890",
          "0.079186989935420964160924378724421955378620213739343803791559930807236719004130875988780350450590682423190820116"
        ]
      }
    },
    {
      "l": 3,
      "enclosure": {
        "re": [
          "0.020710409606540376153053305111765962409224569964665045320539085753401605756227700928887212168964701689717491300",
          "0.020710409606540376153053305111765962409224569964665045320539085753402309562129178921211535178342385962515353003"
        ],
        "im": [
          "-0.024402235956030593019443066512984138638875267537310810552859016233400270222116196734710036133203683788188702089",
          "-0.024402235956030593019443066512984138638875267537310810552859016233399586494298084309348357704645964398142837557"
        ]
      }
    },
    {
      "l": 4,
      "enclosure": {
        "re": [
          "-0.036317793746471614798319608775572029465254189944460652682817906524345845236515235323470810168103392631808434020",
          "-0.036317793746471614798319608775572029465254189944460652682817906524345038546770651897940290960585085352215780979"
        ],
        "im": [
          "0.0045614718952098120501431169588965487190221798077073404311563039015250122575878302296416075149888274456243374982",
          "0.0045614718952098120501431169588965487190221798077073404311563039015258437455688750397511249375629508134002665363"
        ]
      }
    },
    {
      "l": 5,
      "enclosure": {
        "re": [
          "0.028879524156158321125005391184465740094564953389377090891424972245401413137248625498764747020991032779407260578",
          "0.028879524156158321125005391184465740094564953389377090891424972245401801589975549384130519369598243088292346610"
        ],
        "im": [
          "0.022830141190763399521392001001820809318281270635077575835290512104866310904095333611367626373276126139384053177",
          "0.022830141190763399521392001001820809318281270635077575835290512104866679648105935445394399679824857925822204868"
        ]
      }
    },
    {
      "l": 6,
      "enclosure": {
        "re": [
          "0.0027053462492322521510613780625278602130437550439274790138356272042634034144710725047371822313866433129531113191",
          "0.0027053462492322521510613780625278602130437550439274790138356272042638860632065368533763613884208906466692180367"
        ],
        "im": [
          "-0.027963190415240266158058241073083702947137914144044387825627176530107332601524106723755559507715772463719404573",
          "-0.027963190415240266158058241073083702947137914144044387825627176530106819200213027971186658846894412652314625154"
        ]
      }
    },
    {
      "l": 7,
      "enclosure": {
        "re": [
          "-0.033579087540356289234135913682055626874530891126406720851755413550738182255639982298285026257034793141466558825",
          "-0.033579087540356289234135913682055626874530891126406720851755413550737904209703633164739062551959970180276530802"
        ],
        "im": [
          "-0.013369740473515386744637274961475668843993391854384538037593116188557346265425729987482619081812425678442201606",
          "-0.013369740473515386744637274961475668843993391854384538037593116188557101487035606068175712617620682645835091143"
        ]
      }
    },
    {
      "l": 8,
      "enclosure": {
        "re": [
          "-0.025117209178905908544117359327274800059798106564968511349786531352796228194611738456159669973464811364391936615",
          "-0.025117209178905908544117359327274800059798106564968511349786531352795845479189430219843097941365820827083746116"
        ],
        "im": [
          "0.10148618328169343645594201854284740113707416787079458766631828955354322392812446963311265894801035355270455433",
          "0.10148618328169343645594201854284740113707416787079458766631828955354366838440429543879660153932245444981140097"
        ]
      }
    },
    {
      "l": 9,
      "enclosure": {
        "re": [
          "0.25566598468328865207831096785494915872062472849529740541538905611208432395476170037918369539334082990802127207",
          "0.25566598468328865207831096785494915872062472849529740541538905611208464882235777427931367213698645561577783254"
        ],
        "im": [
          "-0.041967629444938212356787134585999173898291137273390600182551691321882019864980612523538976666170135712504250256",
          "-0.041967629444938212356787134585999173898291137273390600182551691321881727046414142474261134785971118602411899232"
        ]
      }
    },
    {
      "l": 10,
      "enclosure": {
        "re": [
          "-0.31272374446275622763551344666569410827697188983231564522000022968055853806443983405028187727758090598145224077",
          "-0.31272374446275622763551344666569410827697188983231564522000022968055797809153551351720850822820058068983384401"
        ],
        "im": [
          "-0.48037594681158065469131814815704118168270952481912064131171334843132919058202371999012595230981303431733398321",
          "-0.48037594681158065469131814815704118168270952481912064131171334843132862611940846352539958396413546329941155981"
        ]
      }
    },
    {
      "l": 11,
      "enclosure": {
        "re": [
          "-0.50058041922706902173940553097895602533899135505346047184997394953780625490547928187030734293466189954460631286",
          "-0.50058041922706902173940553097895602533899135505346047184997394953780579485580067153425262591222824570218434037"
        ],
        "im": [
          "0.87057620544922318068414751152584867824816305589646296824113051991551529596949104150676554515582721357580726915",
          "0.87057620544922318068414751152584867824816305589646296824113051991551621388274925066740229879914735816274026686"
        ]
      }
    },
    {
      "l": 12,
      "enclosure": {
        "re": [
          "1.0880021811312907831724490994896722538623361279152813296274169912935691580036260776089758620873313172142952061",
          "1.0880021811312907831724490994896722538623361279152813296274169912935707007094768746787412845591192860796688935"
        ],
        "im": [
          "0.19770637910671498540082351912335091947377523636439107023389499202770183045604108986707211654009166755688971319",
          "0.19770637910671498540082351912335091947377523636439107023389499202770210178397244012759522236532937040433800416"
        ]
      }
    },
    {
      "l": 13,
      "enclosure": {
        "re": [
          "0.046825152118246039241489968559843225109420564089634656330076047155870651073342927412553259568594706435287512163",
          "0.046825152118246039241489968559843225109420564089634656330076047155870741185887259567431650537961704695572267674"
        ],
        "im": [
          "-0.90188858733697478003204212241107717154237154639111965460595622113831565360557821198141422869073783678731922992",
          "-0.90188858733697478003204212241107717154237154639111965460595622113831402601505496025550159107113138766217599640"
        ]
      }
    },
    {
      "l": 14,
      "enclosure": {
        "re": [
          "-0.60974563710384776451853530851830231367095402747374859264202507989014167547233335587270398438731248702995803053",
          "-0.60974563710384776451853530851830231367095402747374859264202507989014027307106432657032531991126238273756570337"
        ],
        "im": [
          "-0.0066070727200860974618697177626917769528113497057403868802537209707681598011874834904684617749446560272382222495",
          "-0.0066070727200860974618697177626917769528113497057403868802537209707681410129545418583789500880396951009832587086"
        ]
      }
    },
    {
      "l": 15,
      "enclosure": {
        "re": [
          "-0.00058670581579169648063301450602939719361961080072691925224237554143904141070608465416237367874260309143768989988",
          "-0.00058670581579169648063301450602939719361961080072691925224237554143903918971620520238451373154434038291928621565"
        ],
        "im": [
          "0.35956013702625004611324862637495202667254140487925725836268175410175761082000789453818371090589288904443787080",
          "0.35956013702625004611324862637495202667254140487925725836268175410175863847184590214723559421886040619633702189"
        ]
      }
    },
    {
      "l": 16,
      "enclosure": {
        "re": [
          "0.19096206453876306180530316809156136868208925820922659334939677620044261735173883911191196792652374150333711472",
          "0.19096206453876306180530316809156136868208925820922659334939677620044327280944222036374047534923525861966404744"
        ],
        "im": [
          "0.000036840646039093113620548093333321589241861131089783229719180533201912260149823379610154220731939025572839510091",
          "0.000036840646039093113620548093333321589241861131089783229719180533201912437562855658231014225455103500378140780793"
        ]
      }
    },
    {
      "l": 17,
      "enclosure": {
        "re": [
          "0.0000017358144104822916239879386624792872211011450624693970932964143436061416889108847784741516785515151666093751160",
          "0.0000017358144104822916239879386624792872211011450624693970932964143436061519504576716474202096309472553063819270261"
        ],
        "im": [
          "-0.092697738281882117940131018715881717875620425910537563436947409418610560133993295241513398624364640299095164851",
          "-0.092697738281882117940131018715881717875620425910537563436947409418610188289826608128232433920811195194642534426"
        ]
      }
    },
    {
      "l": 18,
      "enclosure": {
        "re": [
          "-0.041531372388582308536467399382568141408321948140981454168522116631143785206494002153538989111149236933929546028",
          "-0.041531372388582308536467399382568141408321948140981454168522116631143594598394396811425447676539139605303893364"
        ],
        "im": [
          "-6.3733780303889700331351895973570541483140858319046388417194096325752457636727721259698932539800779838315041031E-8",
          "-6.3733780303889700331351895973570541483140858319046388417194096325752009125074973256031007123343386918758114375E-8"
        ]
      }
    },
    {
      "l": 19,
      "enclosure": {
        "re": [
          "-1.8675101724917929342992137782902281079622056351485034034635825616130934026412130645221961941948583343414183822E-9",
          "-1.8675101724917929342992137782902281079622056351485034034635825616130781346485155440893410683950958252710763575E-9"
        ],
        "im": [
          "0.017301883947278514610161419666378994639714507585286590234599598692037173315546673651904004129170846298291142016",
          "0.017301883947278514610161419666378994639714507585286590234599598692037262638675808759477490849017246877826345042"
        ]
      }
    },
    {
      "l": 20,
      "enclosure": {
        "re": [
          "0.0067422658498856912927672069256962589872392868776443703873852596667249938708909222249924794526578143345219361507",
          "0.0067422658498856912927672069256962589872392868776443703873852596667250324873010738738516252175962224283256854353"
        ],
        "im": [
          "4.4479194131447434046287278538110092762968453236307179286307914722564664989683649058029975738940074496133577923E-11",
          "4.4479194131447434046287278538110092762968453236307179286307914722565079320601182061743027296053092466892096041E-11"
        ]
      }
    },
    {
      "l": 21,
      "enclosure": {
        "re": [
          "8.7423971488368672239389306655010928203233071030046072991869194571739616372054547103939933388118502145287722407E-13",
          "8.7423971488368672239389306655010928203233071030046072991869194571740529694262974709030683180114792682349273754E-13"
        ],
        "im": [
          "-0.0024697429709789893604937491228965700879392055481811375977356302523454650318834127682406467988054202711975670209",
          "-0.0024697429709789893604937491228965700879392055481811375977356302523454495175966962871435882660816444388623147640"
        ]
      }
    },
    {
      "l": 22,
      "enclosure": {
        "re": [
          "-0.00085396197766607470520066493950902265295996677963605747740030872167555614372563934961178328854083083018267167993",
          "-0.00085396197766607470520066493950902265295996677963605747740030872167555031666256803855847188497307970953786883022"
        ],
        "im": [
          "-1.4363573677876529659165736283324125277189548483039831250283984707192817721244887523148458483292714836982505604E-14",
          "-1.4363573677876529659165736283324125277189548483039831250283984707192651615785677264857516528479677341554550842E-14"
        ]
      }
    },
    {
      "l": 23,
      "enclosure": {
        "re": [
          "-1.9946488709727102440292178329103057971062458370733967294942224280684162716297890614363884724276457921067163682E-16",
          "-1.9946488709727102440292178329103057971062458370733967294942224280683910155098333106541436337777219863076958419E-16"
        ],
        "im": [
          "0.00027971783911038293945373691553815481160263242696938871533891984325300414508402314652858629718331403666424595157",
          "0.00027971783911038293945373691553815481160263242696938871533891984325300620150313424250376435149982620927363142470"
        ]
      }
    },
    {
      "l": 24,
      "enclosure": {
        "re": [
          "0.000087066418887715752781980222562894668577510036856555812452914735638703510765065410072890831856995268318508913301",
          "0.000087066418887715752781980222562894668577510036856555812452914735638704195590291194787945245554412738053444520664"
        ],
        "im": [
          "2.3640170438366956462463783710990052664021936614460464556492148768898821490634036121238526600181235832685140335E-18",
          "2.3640170438366956462463783710990052664021936614460464556492148768899146213145820027429076210116594019849665953E-18"
        ]
      }
    },
    {
      "l": 25,
      "enclosure": {
        "re": [
          "2.4117519291203503111229723068651348924961602028590145603181703142897123521251177838796195756885912977740139157E-20",
          "2.4117519291203503111229723068651348924961602028590145603181703142897480076007142484580045434253358539108769531E-20"
        ],
        "im": [
          "-0.000025823966931996373274116640808323553847384729328104094516214001495184735385184178038958161809107886125956979681",
          "-0.000025823966931996373274116640808323553847384729328104094516214001495184519381614096184618437823114380328743210879"
        ]
      }
    },
    {
      "l": 26,
      "enclosure": {
        "re": [
          "-0.0000073164027888954691681418852478034368838875712971315450071242056879793356455285614801088304794770099468840486037",
          "-0.0000073164027888954691681418852478034368838875712971315450071242056879792709078833613963505191304050344574154871026"
        ],
        "im": [
          "-2.1341528005796921285554409694871201520862623828332042501606821241211626016828153431901575996697913864823968437E-22",
          "-2.1341528005796921285554409694871201520862623828332042501606821241211288730755875431765258871675342702454598933E-22"
        ]
      }
    },
    {
      "l": 27,
      "enclosure": {
        "re": [
          "-1.6493141350505448792547499250750881155996157749642157954205585860119316462638692837542266400133001015873423556E-24",
          "-1.6493141350505448792547499250750881155996157749642157954205585860119039452765030303730618752856353680152500664E-24"
        ],
        "im": [
          "0.0000019843811412112461423596152357133862971639201644218045328619461386668154782020850741898202289279909150315674316",
          "0.0000019843811412112461423596152357133862971639201644218045328619461386668339667151627282440638865198626355857811063"
        ]
      }
    },
    {
      "l": 28,
      "enclosure": {
        "re": [
          "5.1625343081569018448674286736577873939104753621279374079442103582606861871513057364743318581456136951587801012E-7",
          "5.1625343081569018448674286736577873939104753621279374079442103582607366291227301392170105981602912511589889395E-7"
        ],
        "im": [
          "1.1200909939177855741515410146478346233438076813630854521167318810400657133669706759591316549706790198002320541E-26",
          "1.1200909939177855741515410146478346233438076813630854521167318810400856031112870280562686848182975521654475401E-26"
        ]
      }
    },
    {
      "l": 29,
      "enclosure": {
        "re": [
          "6.7222794216874149684164547193521235033378720029031406883473256711889012386227535000533163339793942831319349396E-29",
          "6.7222794216874149684164547193521235033378720029031406883473256711890268745526506390473601836535232022559062887E-29"
        ],
        "im": [
          "-1.2905935504896935213055624597229244674692852999872659246551885698528959566762236515496241231890372769786306180E-7",
          "-1.2905935504896935213055624597229244674692852999872659246551885698528827799637220816704114285089243510618579539E-7"
        ]
      }
    },
    {
      "l": 30,
      "enclosure": {
        "re": [
          "-3.1053803650092560035065505765304013480302608973412183225924361251412072255125929866541996153463699608590824392E-8",
          "-3.1053803650092560035065505765304013480302608973412183225924361251411742015637609522711488759840563267639200848E-8"
        ],
        "im": [
          "-3.5836213660999022356381137838073062769712045394709380453032743630524048194396025910444689807358254711501769624E-31",
          "-3.5836213660999022356381137838073062769712045394709380453032743630523346079952859689166726720170177607875891300E-31"
        ]
      }
    },
    {
      "l": 31,
      "enclosure": {
        "re": [
          "-1.7049596776795104457360944513284179549801462728769486270377480472982806296148844502439545063995709593182393891E-33",
          "-1.7049596776795104457360944513284179549801462728769486270377480472982457355611152954693977496343058007429648859E-33"
        ],
        "im": [
          "7.2026078035861159321792292634109819824646114237762000963642193570881364882814752893825561033364182149580282938E-9",
          "7.2026078035861159321792292634109819824646114237762000963642193570882160412070971608289106934765337181679443460E-9"
        ]
      }
    },
    {
      "l": 32,
      "enclosure": {
        "re": [
          "1.6125510799966735080775994886149818742155354974720522331885165052411931998453998531421833258403410649315304143E-9",
          "1.6125510799966735080775994886149818742155354974720522331885165052412116506299960061938406401326260933111371608E-9"
        ],
        "im": [
          "7.2706735456744258393614063649624325788272541844833411630964059413780623246915474233548928482116349187202355625E-36",
          "7.2706735456744258393614063649624325788272541844833411630964059413782173074886287139049145934147100127273450124E-36"
        ]
      }
    },
    {
      "l": 33,
      "enclosure": {
        "re": [
          "2.7902484384950347274058108778040024599489791694032906076020875613096807288852596493984506157390223940911559940E-38",
          "2.7902484384950347274058108778040024599489791694032906076020875613097440765171004944814390195614247242462596588E-38"
        ],
        "im": [
          "-3.4893091716617292230834890174315402839391415634482127474026591382182546338871327175211799590189905172267927795E-10",
          "-3.4893091716617292230834890174315402839391415634482127474026591382182133701145434674518921957779495325569370964E-10"
        ]
      }
    },
    {
      "l": 34,
      "enclosure": {
        "re": [
          "-7.3060193793235774942544195606144512066116465297217358274433652264198678036245256126109462394850175836346662672E-11",
          "-7.3060193793235774942544195606144512066116465297217358274433652264197786933435323600198830708685076516681120872E-11"
        ],
        "im": [
          "-9.6723310217133012409575761112744833496347924129408458277802091891397495081737057220709139071828298767066280500E-41",
          "-9.6723310217133012409575761112744833496347924129408458277802091891387742938374265417515285829700393343461947272E-41"
        ]
      }
    },
    {
      "l": 35,
      "enclosure": {
        "re": [
          "-3.0390564409764526104014553941566360803283068740251997540639716239923194337604660478910679245404244722946790677E-43",
          "-3.0390564409764526104014553941566360803283068740251997540639716239578006981187463562255394091401702891637047910E-43"
        ],
        "im": [
          "1.4818859341929085956058673723505847602288509188116973571058650491002342684124071780053611414216485430824726858E-11",
          "1.4818859341929085956058673723505847602288509188116973571058650491002528744112701002671389081527025922814615671E-11"
        ]
      }
    },
    {
      "l": 36,
      "enclosure": {
        "re": [
          "2.9146495793385425264938507960792679346199356358033389657586690282914350937325997731971880570610371950309990698E-12",
          "2.9146495793385425264938507960792679346199356358033389657586690282914727002985385842038775193537644675510789471E-12"
        ],
        "im": [
          "8.6828784695707723510678117030663545839300282942708849744444377566824646288907957742661832641354445924206984204E-46",
          "8.6828784695707723510678117030663545839300282942708849744444377719923459556150973273650851314639439405725799540E-46"
        ]
      }
    },
    {
      "l": 37,
      "enclosure": {
        "re": [
          "2.2626267058833889649920249612866842693177562350896549339039814356772294671403287126538001467989658873003577162E-48",
          "2.2626267058833889649920249612866842693177562350896549339039820977170377880219536487709063054240293252833851786E-48"
        ],
        "im": [
          "-5.5643143504000693591943806363231120195457743444058870685507335249820183249541871702956232319121084111088534209E-13",
          "-5.5643143504000693591943806363231120195457743444058870685507335249819446632881980118798535770572983765557919071E-13"
        ]
      }
    },
    {
      "l": 38,
      "enclosure": {
        "re": [
          "-1.0320024616763205831189227243513741567077866997724226351866955160553126160118890475719322108374048969295162997E-13",
          "-1.0320024616763205831189227243513741567077866997724226351866955160552986190195933967996903511929285320749796631E-13"
        ],
        "im": [
          "-5.3927578424934063376369169945382569538040540244283062381507445470846755894596402289862241607720691861007591209E-51",
          "-5.3927578424934063376369169945382569538040540244283062381504657935049829701245394654942168825791761385418334896E-51"
        ]
      }
    },
    {
      "l": 39,
      "enclosure": {
        "re": [
          "-1.1787121295634774494887723731623211986482936441355219503457258959528846015641190561625102246775680737451211365E-53",
          "-1.1787121295634774494887723731623211986482936441355219503342898516634865441599392073680539983136771408168502552E-53"
        ],
        "im": [
          "1.8610582752569923985683689929646441644476280715764750026397536927703403436098726950862070248838665246397949973E-14",
          "1.8610582752569923985683689929646441644476280715764750026397536927703661698606042293113231657719026406177784367E-14"
        ]
      }
    },
    {
      "l": 40,
      "enclosure": {
        "re": [
          "3.2658353337740060674100177775272809040410175760209091917887588217158104585877444196061066667438005668687699042E-15",
          "3.2658353337740060674100177775272809040410175760209091917887588217158567726162283359969004720771811620468304052E-15"
        ],
        "im": [
          "2.3685664056596948551365848392357877301511392296803696769672369409302964172989248134972310061567159711504751421E-56",
          "2.3685664056596948551365848392357877301511392296803696815416546566770889608758172311910017382372537796696779996E-56"
        ]
      }
    },
    {
      "l": 41,
      "enclosure": {
        "re": [
          "4.3859594782498027203215441177670618275957653765084747801406041292117806556834498714096300113098906014532548801E-59",
          "4.3859594782498027203215441177670618275957653765084765652792249084229232643240602255812048318062553183107761194E-59"
        ],
        "im": [
          "-5.5809608750994059383732437321724464716987762675956518086487355239508490405362743769791767549178510692240454826E-16",
          "-5.5809608750994059383732437321724464716987762675956518086487355239507682510210064152634953496251888423256590386E-16"
        ]
      }
    },
    {
      "l": 42,
      "enclosure": {
        "re": [
          "-9.2941877016284395172358650133943791010502699830976226460511197838232730437042123970955715500266904971247846078E-17",
          "-9.2941877016284395172358650133943791010502699830976226460511197838231358502917738656444818855912642274368567761E-17"
        ],
        "im": [
          "-7.5008161848963730495668560285394729295197490410662174928807523605451276316268271055715951518625524466702532721E-62",
          "-7.5008161848963730495668560285394729295197490410655374400728364706322337340933726188383173693921751196915263663E-62"
        ]
      }
    },
    {
      "l": 43,
      "enclosure": {
        "re": [
          "-1.1872138208724534144172283787511549981341556642512982710401494945415445057818289234512816752474041288597112353E-64",
          "-1.1872138208724534144172283787511549981341556642259939805130466140696586166033636115471192998324240629564030227E-64"
        ],
        "im": [
          "1.5093591862125421615112108931958579233450972226433837637894478565466495122695038878966257011697104736568300215E-17",
          "1.5093591862125421615112108931958579233450972226433837637894478565466722094422300950287642609316843398285112746E-17"
        ]
      }
    },
    {
      "l": 44,
      "enclosure": {
        "re": [
          "2.3918187919249782752170757066072641594801270477542013863067449504955553043950253705744202820424562833065459251E-18",
          "2.3918187919249782752170757066072641594801270477542013863067449504955919124442253570153888752689785319859964747E-18"
        ],
        "im": [
          "1.7425679854682520504913286919959391935118877460620465152774735067217518258982327238391669888847433891063859701E-67",
          "1.7425679854682520504913286919959391935118877552636067069512482237587109108017330132553819782328930063665406397E-67"
        ]
      }
    },
    {
      "l": 45,
      "enclosure": {
        "re": [
          "2.3763513857150846553128326376577060487035252034208836654141446273401881764315312119591757196732359940767316861E-70",
          "2.3763513857150846553128326376577060487035284750867295938673773515740770064714081486680185514962675419247323972E-70"
        ],
        "im": [
          "-3.7006695644962646981809648731444933510491894931961131780050465462380994618562476166884456808358877963582040471E-19",
          "-3.7006695644962646981809648731444933510491894931961131780050465462380418599312365594769782880827606594563554488E-19"
        ]
      }
    },
    {
      "l": 46,
      "enclosure": {
        "re": [
          "-5.5936806289605806132960624120869489930549754871994976244502423350490637194139503125140493108143458791312464580E-20",
          "-5.5936806289605806132960624120869489930549754871994976244502423350489752431359537272581578546647126966749696080E-20"
        ],
        "im": [
          "-3.0162738419217927432949823091561812135177752156480772953806439043769388329010268675468478391243522059956155377E-73",
          "-3.0162738419217927432949823091561812135166372449190587029518702578316902067011011390414209236200958782791943309E-73"
        ]
      }
    },
    {
      "l": 47,
      "enclosure": {
        "re": [
          "-3.5695327231551815781474769437395693005145671811446506247909061354720756828219434551141245500091483456464063555E-76",
          "-3.5695327231551815781474769437395693001271728904149170320168988009506872347272370613838892790120998136578662008E-76"
        ],
        "im": [
          "8.2645148655461658214888445743007031674580172435367434641301254420159869256938407081052500725047145010383247616E-21",
          "8.2645148655461658214888445743007031674580172435367434641301254420161196669101358593210377499068911569364129430E-21"
        ]
      }
    },
    {
      "l": 48,
      "enclosure": {
        "re": [
          "1.1941677369108170544642932539862993125224915480327682868182329163703203068589481795191644073610026554132728400E-21",
          "1.1941677369108170544642932539862993125224915480327682868182329163703397703360019616594195457583012323760446337E-21"
        ],
        "im": [
          "3.9449250540772774143735851104147257423894119168158783704872271896372036405415957089900845211983512035214661001E-79",
          "3.9449250540772774143735851104147258715208421600604092951563386967297550335727407415166411728947279489264976301E-79"
        ]
      }
    },
    {
      "l": 49,
      "enclosure": {
        "re": [
          "4.0778071041340730451879637523482550031902405988019797028473904492758990023281042089446134068931297027897457593E-82",
          "4.0778071041340730451879637523482971685552179847712612274552294998642912011766675376778940931422807658996114475E-82"
        ],
        "im": [
          "-1.6883294304364096676576697393756094461085003567086718409235294903618730920605204680635874118921829423507083296E-22",
          "-1.6883294304364096676576697393756094461085003567086718409235294903618451855686314568966975657513937122296648558E-22"
        ]
      }
    },
    {
      "l": 50,
      "enclosure": {
        "re": [
          "-2.3366784311624875722043193477485928877965285905105421002142110501392762062093583532429005892557723136061417179E-23",
          "-2.3366784311624875722043193477485928877965285905105421002142110501392370605561719603994457899373347262401285633E-23"
        ],
        "im": [
          "-3.9483764124318393067516106410731287310292778531094968452147895584945455008865967864401596020283540630609725312E-85",
          "-3.9483764124318393067516106410596358142365143429394089707062933702508452755405931260292988135303330834928416812E-85"
        ]
      }
    },
    {
      "l": 51,
      "enclosure": {
        "re": [
          "-3.5861585733453336744779034399286064384518326117734953779936827597865048564574082748391756672970231761511121513E-88",
          "-3.5861585733453336744779034356955345034672019701772994537595844872933739189320697369810457130044717806137911899E-88"
        ],
        "im": [
          "3.1672887301503052846070413610646743184029213265054327818150356489755166978027374717705462984702608222727734357E-24",
          "3.1672887301503052846070413610646743184029213265054327818150356489755704465356248582349867876433539106859219425E-24"
        ]
      }
    },
    {
      "l": 52,
      "enclosure": {
        "re": [
          "4.2064135765985191685899623168193286074990477093659442522487864011430306977816319336655919522087601116322612176E-25",
          "4.2064135765985191685899623168193286074990477093659442522487864011431029685286380032483003309372567789417482061E-25"
        ],
        "im": [
          "3.0594839084164275985537185439454588076622047276747770394781683615770510081759543923378299722934097871663038186E-91",
          "3.0594839084164275985537198464291311106254790649658306499699445132732616974387314391099878475749552670143477740E-91"
        ]
      }
    },
    {
      "l": 53,
      "enclosure": {
        "re": [
          "2.4549266309870793818188933112368112251406445957011557038287312933559024378074102781756249133564450003924334282E-94",
          "2.4549266309870793818192865138548649499027086835663966070064374657659942424675639588610347808429454345897602358E-94"
        ],
        "im": [
          "-5.4758646808240037151698444584429316427001255673268085240738217382986097575601079762184894451969903496156715903E-26",
          "-5.4758646808240037151698444584429316427001255673268085240738217382985145523492380098270400716484313217003685994E-26"
        ]
      }
    },
    {
      "l": 54,
      "enclosure": {
        "re": [
          "-6.9900988415786891832699044875934559967225407569564500796120284105892156535170824053128703352607132804122589186E-27",
          "-6.9900988415786891832699044875934559967225407569564500796120284105890927261478019018808310784111712533249028250E-27"
        ],
        "im": [
          "-1.8549885266410410239660101145012773269817763987693877714768322900000154423274986618880273520310946327653058008E-97",
          "-1.8549885266410410238495056350779514715553799942535646077120404648122584346016529108411244737412300853466783123E-97"
        ]
      }
    },
    {
      "l": 55,
      "enclosure": {
        "re": [
          "-1.3215245117163770585593148444099263938118664115176599872197095972174358437136738778544141733359719936707984248E-100",
          "-1.3215245117163770246671026485333139061329123705509214374620877244338982630967493674918890744272344389549565289E-100"
        ],
        "im": [
          "8.7532702254196588522574230120955125897254545914014310071288797535401846491314539898168081644607108579519209764E-28",
          "8.7532702254196588522574230120955125897254545914014310071288797535403402830032495461586736477658484624311850273E-28"
        ]
      }
    },
    {
      "l": 56,
      "enclosure": {
        "re": [
          "1.0756569802235054846560227532153451486157595328493825720060705090718547511837773724877354561597807701758573445E-28",
          "1.0756569802235054846560227532153451486157595328493825720060705090718740796742737594151924410069774543593465144E-28"
        ],
        "im": [
          "8.8866675965373491714780027119569807445612246013604571712776738142902347112606434672297553798517534584548047683E-104",
          "8.8866675965374460063699909308498026844299130777563136216258817671237434294161764780770464563001577478046978166E-104"
        ]
      }
    },
    {
      "l": 57,
      "enclosure": {
        "re": [
          "5.6469184772442097209957087644265587965562023808836547045642193604474531727575501666596880187698768084433780479E-107",
          "5.6469184772713914450625772255695594614512132990187986619559254188886650815072607135176733997511926398554828561E-107"
        ],
        "im": [
          "-1.2976202697014378837530172933341019064668016851420217092411232556422815615445606716111622915224901139865616477E-29",
          "-1.2976202697014378837530172933341019064668016851420217092411232556422580059672096567121701590752700771895476449E-29"
        ]
      }
    },
    {
      "l": 58,
      "enclosure": {
        "re": [
          "-1.5372338492914095091234920199063855067956891452005262435537831820557745072122249929112219883224123782248346349E-30",
          "-1.5372338492914095091234920199063855067956891452005262435537831820557463267050581367439096858420247068827710309E-30"
        ],
        "im": [
          "-3.3943291072866777264032195271414306296949497858975414444590962068474453565354037112866624169869357778190493871E-110",
          "-3.3943290997882710872670923152791782448643516796509325088160456024304761371122301877222790231959706180594933200E-110"
        ]
      }
    },
    {
      "l": 59,
      "enclosure": {
        "re": [
          "-1.9320140660875108295797440402801449783169768563014529494374875125530043341403330412098864013219291198327332113E-113",
          "-1.9320120326213036062232120098388202784937616029837754869152897045943670344367685302645116460992343258145676983E-113"
        ],
        "im": [
          "1.7889304000362281413979514535701607651906102360613103840898183926752142752202238435448313609217993203732710757E-31",
          "1.7889304000362281413979514535701607651906102360613103840898183926752473817939364484347103225510731432133444564E-31"
        ]
      }
    },
    {
      "l": 60,
      "enclosure": {
        "re": [
          "2.0457175813535655301869211548555629414360089130237005982586773837799037322563070273961999037661349336407020291E-32",
          "2.0457175813535655301869211548555629414360089130237005982586773837799419385979773676310810357506125245065445385E-32"
        ],
        "im": [
          "1.0420642314556978087141442985184762116921414618518672506254662674129320627981597603472591557233585943165816258E-116",
          "1.0426064891109573704560190828717294978828756798991905898782150563642095732069419200466600280242178574930361660E-116"
        ]
      }
    },
    {
      "l": 61,
      "enclosure": {
        "re": [
          "4.6241382423461472619691250134130176728161404701411798512618175570481810814479562213222917900064481822237565199E-120",
          "6.0464534036827026504931495465363912878567123975466598584717557898071717677482510283045484109394627517476327100E-120"
        ],
        "im": [
          "-2.2994782556740173696007180434457279106374592724898896268470471710473316402920514105437607030071729049147949618E-33",
          "-2.2994782556740173696007180434457279106374592724898896268470471710472883139069059709822918677236574737584641409E-33"
        ]
      }
    },
    {
      "l": 62,
      "enclosure": {
        "re": [
          "-2.5413962610709861466856241606252723357688706226995934049975557827100462766645579966340731776616838795920719982E-34",
          "-2.5413962610709861466856241606252723357688706226995934049975557827099979818916533320572972103344931281941378747E-34"
        ],
        "im": [
          "-1.8611788591825775633357590775667935880992610615686576577355934201072192174257835226624499751871387268955803326E-121",
          "1.8093118797504686005972074595257834829731826220583875221610213741090222478066912437488752714467444275081524799E-121"
        ]
      }
    },
    {
      "l": 63,
      "enclosure": {
        "re": [
          "-4.6610604324764304106413913331951313021336969320529542920374353128365475849101207853774760083382366933561626406E-122",
          "4.6608208092582900056963014594209374497963187723966842600809514661253330455459478337542264887716076317090384039E-122"
        ],
        "im": [
          "2.7624765171990035919652450160380332836148356364679740493583970837704831068859361058321601647629854855274570286E-35",
          "2.7624765171990035919652450160380332836148356364679740493583970837705360376951974250164289569538040846264549388E-35"
        ]
      }
    },
    {
      "l": 64,
      "enclosure": {
        "re": [
          "2.9541154168939723698388894459197410769829988391120281194028145678519555828995376464630717084625513066199716173E-36",
          "2.9541154168939723698388894459197410769829988391120281194028145678520126391422038113821298387587566938024042918E-36"
        ],
        "im": [
          "-1.1652351025613882260414714705399509813388439098319026524453883472644468467989015823927443813547438379066956886E-122",
          "1.1652352078722918780429517276140662066436600162805069855842083474760233096882926968578580533811704072293026632E-122"
        ]
      }
    },
    {
      "l": 65,
      "enclosure": {
        "re": [
          "-2.8682711510826714009204555763610155886123209272357804507120028587099466591198698251449987565177783727898513630E-123",
          "2.8682711515233103937488938344796421048830733524255355813608505437281337260744595871208018495297053428762175033E-123"
        ],
        "im": [
          "-3.1086695753370443599241387757028801732451499528399371106150175155524612375239454758316889368862788887655094078E-37",
          "-3.1086695753370443599241387757028801732451499528399371106150175155524007305822985077657596201888737094017241205E-37"
        ]
      }
    }
  ],
  "pivots": [
    {
      "row": 0,
      "pivot": {
        "re": [
          "1",
          "1"
        ],
        "im": [
          "0",
          "0"
        ]
      },
      "inverse_l1_bound": "1"
    },
    {
      "row": 2,
      "pivot": {
        "re": [
          "0.91847481491083348186082296250589574961607791370305490386214537267386315522662721997021684760414170093073258205",
          "0.91847481491083348186082296250589574961607791370305490386214537267386317772701875218944768755065213148756530662"
        ],
        "im": [
          "-0.063428112405649003277774267485386916260272807832354712223168304903778877528048694754296670708671270894551562664",
          "-0.063428112405649003277774267485386916260272807832354712223168304903778862487929796937754372770206981585134460795"
        ]
      },
      "inverse_l1_bound": "1.1584247151746252865727539371660945234794746510645873287077897357199675767468921562403604490818605493748023170"
    },
    {
      "row": 4,
      "pivot": {
        "re": [
          "0.66738549813273751685305124062639099632291631480760622825402237718385436950466669454368518182657138689575679485",
          "0.66738549813273751685305124062639099632291631480760622825402237718385442599626121250729030346223466441560854700"
        ],
        "im": [
          "-0.22369081448404507317585723278856902483467518944296819009392289447649776941016860957010629792189283124527880967",
          "-0.22369081448404507317585723278856902483467518944296819009392289447649773196202289655254958346199493627851660790"
        ]
      },
      "inverse_l1_bound": "1.7985518802615955040802716207110451930062982428633175921661563972192313608787235104881501529145904488700264122"
    },
    {
      "row": 6,
      "pivot": {
        "re": [
          "0.56683450566540572984322424842562984067218438279367999951953233922890205263172770972269350872158748061922436409",
          "0.56683450566540572984322424842562984067218438279367999951953233922890221906486754158134544189701713237781881306"
        ],
        "im": [
          "-0.23959257290294450507419189736260527174439110924553467685445707941185556384703085146735602190773705459127815452",
          "-0.23959257290294450507419189736260527174439110924553467685445707941185544964076215206599245912701254137204734368"
        ]
      },
      "inverse_l1_bound": "2.1294280217989774981131773233043142725067948197740713983140454660908412720459927683028485657204352235986888459"
    },
    {
      "row": 8,
      "pivot": {
        "re": [
          "0.90661226801383545267136725979082132436617496318489702751966920734055846529970044259375985436705278511113870048",
          "0.90661226801383545267136725979082132436617496318489702751966920734055857997389054323977644043988800162945392659"
        ],
        "im": [
          "0.024329434237605158645127824650122980149498697111722576942299170883908252034104524552167754180446020513661394883",
          "0.024329434237605158645127824650122980149498697111722576942299170883908358824179349743658267836366757086066185120"
        ]
      },
      "inverse_l1_bound": "1.1317921026071941842538862191113014787168374284583281468469452730290032285897019423160465274351585789135775009"
    },
    {
      "row": 10,
      "pivot": {
        "re": [
          "1.0010813185887926719378830570294977309386311279948405841549539510410390443036666316073980352817686102580131654",
          "1.0010813185887926719378830570294977309386311279948405841549539510410390474736715124813590899560195221653316799"
        ],
        "im": [
          "0.0021485422900017708011070592912902623380960969471526606338332669764029686411082021243763435511395953865922506131",
          "0.0021485422900017708011070592912902623380960969471526606338332669764029724941099548096260405748325232428457021081"
        ]
      },
      "inverse_l1_bound": "1.0010591415508062550495717502199380493158542774575796481723919615325397637600471249497187813561717860758791400"
    },
    {
      "row": 12,
      "pivot": {
        "re": [
          "1.0000042899418518670518755561706544038716146096204243581510839462534591469118152846085764201810142843513781054",
          "1.0000042899418518670518755561706544038716146096204243581510839462534591469268847832638133056757354575679564722"
        ],
        "im": [
          "6.4031413479871514176381002396147950225819682705138772189154482533474960506131345195500399672632527894314730985E-7",
          "6.4031413479871514176381002396147950225819682705138772189154482533475162609119921112299756224490051013419547686E-7"
        ]
      },
      "inverse_l1_bound": "0.99999635038478267117011513367897097693093980554825925001909887841970982676063615981505244853384974262856164685"
    },
    {
      "row": 14,
      "pivot": {
        "re": [
          "1.0000000007231869125671668586186968051169632152019841625085305906176379224157829054928230093989343255464946720",
          "1.0000000007231869125671668586186968051169632152019841625085305906176379224157870415562895381843204624684628299"
        ],
        "im": [
          "3.1757350057119912544804410180505949635729659352798003592213438614403652861648275268134787310688394352213718556E-12",
          "3.1757350057119912544804410180505949635729659352798003592213438614403810571921778930859407698556472362643283350E-12"
        ]
      },
      "inverse_l1_bound": "0.99999999927998882295694105749034182981014870919425869004796591841765265910244752264357417620827093037573214901"
    },
    {
      "row": 16,
      "pivot": {
        "re": [
          "1.0000000000000271855113923037693076639232400271011150167174416971970721595806754601422758865518455788210125048",
          "1.0000000000000271855113923037693076639232400271011150167174416971970721595806754603601641708981202013902036063"
        ],
        "im": [
          "1.4069525601947633257946684258364652770544914307875701868837495013396737042001833670204895982362059181037674125E-18",
          "1.4069525601947633257946684258364652770544914307875701868837495013396833911438036272106903731480511964680209910E-18"
        ]
      },
      "inverse_l1_bound": "0.99999999999997281589556025716443119210326361793486698999247144040698413696437630010053210577367069959050602176"
    },
    {
      "row": 18,
      "pivot": {
        "re": [
          "1.0000000000000000003145325711564198909617041603798526310620105883998863198337651345016160904433074694730034318",
          "1.0000000000000000003145325711564198909617041603798526310620105883998863198337651345016193330067974182291664608"
        ],
        "im": [
          "9.6122833697288289288188642552595030505264465874152891560722070108227657496448081287798565002640279738733170673E-26",
          "9.6122833697288289288188642552595030505264465874152891560722070108228503022077731979785174767808543119094993277E-26"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999968546752496641380642551580565952496454857208813102835312017871903796130969042776206640202674"
    },
    {
      "row": 20,
      "pivot": {
        "re": [
          "1.0000000000000000000000013380827503442382621661822965338033159697027669895200770463057318405515535304841382616",
          "1.0000000000000000000000013380827503442382621661822965338033159697027669895200770463057318405683364313690198935"
        ],
        "im": [
          "1.3625220844363696016064695510746542767663234322362446808057293191937055912602060711039321858752022154091639968E-33",
          "1.3625220844363696016064695510746542767663234322362446808057293191937201051669341292419685766779472753038703333E-33"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999866191725101828382227018909553810935757141446613654473434689659202543352958756509715922"
    },
    {
      "row": 22,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000023701288025115185587339545396644985749379915263356318370715056883758959363754884",
          "1.0000000000000000000000000000023701288025115185587339545396644985749379915263356318370715056883759307296868382"
        ],
        "im": [
          "4.9139430766532051336994271427379527266860807530838979837208060933420158952752533431348667540612184054007358298E-42",
          "4.9139430766532051336994271427379527266860807530838979837208060933420769549126123072412539965126054038892110932E-42"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999762987119749339538434269866547481836274521781797690186373362602464539751773501593"
    },
    {
      "row": 24,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000019204334736517578556116436436324301224421267805667258118214901310500875205",
          "1.0000000000000000000000000000000000019204334736517578556116436436324301224421267805667258118214901310501195997"
        ],
        "im": [
          "5.2531177767966727371271304529674977410827653544274998417653146528189012332390403351157134363179127832859919888E-51",
          "5.2531177767966727371271304529674977410827653544274998417653146528189753224681641851600315508296599294694417424E-51"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999807956652634824739750613315304030700837639091365315202825681609146484965363"
    },
    {
      "row": 26,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000007668507186949267839128643749557838097245102656071041957097423649665",
          "1.0000000000000000000000000000000000000000007668507186949267839128643749557838097245102656071041957097423649666"
        ],
        "im": [
          "1.8765265745023953786648366144185338451211986174388866715080630423895515593565438994964532534829435141191416890E-60",
          "1.8765265745023953786648366144185338451211986174388866715080630423895809871290083947688966584677680524556764845E-60"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999923314928130507321796366219954661156894032693687145441233718425938605"
    },
    {
      "row": 28,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000001603581438202769906151731171915462305542111538938343657415707",
          "1.0000000000000000000000000000000000000000000000001603581438202769906151731171915462305542111538938343657415708"
        ],
        "im": [
          "2.4683534733795904713260295228975824496879341173802175486387280186353443752691267623033561448590873318495808184E-70",
          "2.4683534733795904713260295228975824496879341173802175486387280186353867350193235708980274823546932703673729339E-70"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999983964185617972300938507371815579172849292144905848110723768778"
    },
    {
      "row": 30,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000184733758890719688239385015034092208430577707614988786",
          "1.0000000000000000000000000000000000000000000000000000000184733758890719688239385015034092208430577707614988787"
        ],
        "im": [
          "1.2958189217983738651196323109160953743736771368399231894160507186825519950356797412174884769851392736941205309E-80",
          "1.2958189217983738651196323109160953743736771368399231894160507186825760257914075016142132862908069108457898407E-80"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999998152662411092803117606151145477999714068088043482423068"
    },
    {
      "row": 32,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000012239196720943556618525282843847353355771107816",
          "1.0000000000000000000000000000000000000000000000000000000000000012239196720943556618525282843847353355771107817"
        ],
        "im": [
          "2.9060502128190944055248196717916186734660224040513906124038739323744610997377101669650046456704691163308844935E-91",
          "2.9060502128190944055248196717916186734660224040513906124038739323745187510888076238917044774774729756603039409E-91"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999877608032790564433814747171590586968570479865907"
    },
    {
      "row": 34,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000483932586119276725681233717776629809627",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000483932586119276725681233717776629809628"
        ],
        "im": [
          "2.9512340079666608665751460416712028464191964030156644700908497094844952956626738428022723325535674945777738968E-102",
          "2.9512340079666608665751460416712028464191964030156644700908497094845574122971950092574904282489609356875379694E-102"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999995160674138807232743187662822233997027142"
    },
    {
      "row": 36,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000011793365537559223544430897736267",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000011793365537559223544430897736268"
        ],
        "im": [
          "1.4276324770865986116896237912192581514795421311404052280294651136050182282478694825298374605130824629948148066E-113",
          "1.4276324770865986116896237912192581514795421311404052280294651136050498914195877184491127151723442053938248675E-113"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999882066344624407764555691022637342"
    },
    {
      "row": 38,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000182229123801511651742494",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000182229123801511651742495"
        ],
        "im": [
          "3.4387634458772431163377068203940988818281053715079855954867988587579299600508519030204578726143659880224657227E-125",
          "3.4387634458772431163377068203940988818281053715079855954867988587580098689566757580827028174812905606288663430E-125"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999999998177708761984883482575072"
    },
    {
      "row": 40,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001830783948132101",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001830783948132102"
        ],
        "im": [
          "4.2893922330426912611532108004973751805000207376622191853052693417427726390356274219810465540115072184490437921E-137",
          "4.2893922330426912611532108004973751805000207376622191853052693417428765710710755916208202627273059769920127403E-137"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999981692160518679002"
    },
    {
      "row": 42,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000012230459",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000012230460"
        ],
        "im": [
          "2.8693101022670620449231119680318632774840424236934807627353883563378091101528369799224544546939456998637949776E-149",
          "2.8693101022670620449231119680318632774840424236934807627353883563378813051033775927662551033561269670022649967E-149"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999877695422"
    },
    {
      "row": 44,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "1.0621035053411683536771745899546030183217286008359576994241019599036443021025705740361567567976798949458794302E-161",
          "1.0621035053411683536771745899546030183217286008359576994241019599036719548134602173403482424485697413675687451E-161"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 46,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "2.2379733297517878806744301682550365714130089837714530957627511343163498181353233565383537244895229155315344977E-174",
          "2.2379733297517878806744301682550365714130089837714530957627511343164099270941526242595789818551391704776730843E-174"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 48,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "2.7541822979274685704115020891362529712878186620109790073228533225565677863204758297240002916441064610490063322E-187",
          "2.7541822979274685704115020891362529712878186620109790073228533225566438947915825575617032751097080129810015961E-187"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 50,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "2.0264919005217081372513586229391834571101959599625937159891111486140024888966913399830472556523727317781992626E-200",
          "2.0264919005217081372513586229391834571101959599625937159891111486140599701762188474909150572296151115017033090E-200"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 52,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "9.1078706471700480705196409437445668745283837125580080628742856068890422029886724920890634966841541156213243557E-214",
          "9.1078706471700480705196409437445668745283837125580080628742856068893068365893041784994822608286896660030071264E-214"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 54,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "2.5501193787487600081912072258576939914206983849868640688990917471960981502051026789669695819562868962011553254E-227",
          "2.5501193787487600081912072258576939914206983849868640688990917471961739106350858422410474300098882856568295178E-227"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 56,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "4.5296347966430341863529503936106457755120269907949318399878329262402360374451141301808848504752857504147624881E-241",
          "4.5296347966430341863529503936106457755120269907949318399878329262403734078166646428239182780919423073944256289E-241"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 58,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "5.1906653705379505654139744241574095731794332789691687515895373855534300945119023756369352151277648594007517202E-255",
          "5.1906653705379505654139744241574095731794332789691687515895373855535905556074680566003085686804939804667039584E-255"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 60,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "3.8977435303700654365445981807898300430815182857851866805216743041660490008579929374998701836952797713062990748E-269",
          "3.8977435303700654365445981807898300430815182857851866805216743041661716629026675890234739706640678720008310677E-269"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 62,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "1.9459753011561429426828310239902591021958021272732321990137033942216022028474154323456881853307301314251781080E-283",
          "1.9459753011561429426828310239902591021958021272732321990137033942216644721316189310027557189552507654702922818E-283"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 1,
      "pivot": {
        "re": [
          "1",
          "1"
        ],
        "im": [
          "0",
          "0"
        ]
      },
      "inverse_l1_bound": "1"
    },
    {
      "row": 3,
      "pivot": {
        "re": [
          "0.82066956100048955226303904556382695561779149637199410929040321438895099238045253486252504289787272647003971931",
          "0.82066956100048955226303904556382695561779149637199410929040321438895100772916029787186158810244743367938523769"
        ],
        "im": [
          "-0.11014628412823903387319305485344275712431158480113211666087112102563609862014029285783339219464062472662876051",
          "-0.11014628412823903387319305485344275712431158480113211666087112102563608956553436810872803321236035603305938421"
        ]
      },
      "inverse_l1_bound": "1.3576051966931931765641531046751666264472971431866633334890648514597204443094014465853458147320840018463378064"
    },
    {
      "row": 5,
      "pivot": {
        "re": [
          "0.52428240385825105773452619014473852458936700729602493163789528896895181034580642714867271649498020895667110396",
          "0.52428240385825105773452619014473852458936700729602493163789528896895187069799294796524025188392984737545331824"
        ],
        "im": [
          "-0.28025638361331218024521740400987338103003356681873213968510315393188544013599865201574301333749990274102827752",
          "-0.28025638361331218024521740400987338103003356681873213968510315393188540218794256081017133365256151578365620696"
        ]
      },
      "inverse_l1_bound": "2.2764660257654381923429916056687819372539459799400804586216175475464696750565444355953584181859623374878117927"
    },
    {
      "row": 7,
      "pivot": {
        "re": [
          "0.73650604534437150252442167914209023855474606759586634741605553416010261704049391849792453469277554987385445847",
          "0.73650604534437150252442167914209023855474606759586634741605553416010274245306271369285015079935151511254291348"
        ],
        "im": [
          "-0.090551075039891133254829668017273802893024039353028968209445547270590877915776541712655769498313599687020828444",
          "-0.090551075039891133254829668017273802893024039353028968209445547270590776578090583101397510703665127492880955416"
        ]
      },
      "inverse_l1_bound": "1.5019906673267111751501824973348058502199679316197797585157737960315744579942893170880669170502394287323095411"
    },
    {
      "row": 9,
      "pivot": {
        "re": [
          "0.99282931953709632003283699394643892871150251556878065637710404408475888001688885613115907665026983911553544750",
          "0.99282931953709632003283699394643892871150251556878065637710404408475889847932803533353333229379563747196401018"
        ],
        "im": [
          "0.019478601375544545541034680119858864159809913541236759815900194655662631693998070031964542398463528636449652674",
          "0.019478601375544545541034680119858864159809913541236759815900194655662658913131061257411719098556238139360721219"
        ]
      },
      "inverse_l1_bound": "1.0265883045802232500483828587096219315631694244278469047820199477542301571962811004705704983552645965374989866"
    },
    {
      "row": 11,
      "pivot": {
        "re": [
          "1.0001309726180418004443799623183390693129899566619384061486543706136019338293757743493946758590332186801130071",
          "1.0001309726180418004443799623183390693129899566619384061486543706136019341622893159771556375616567247032268342"
        ],
        "im": [
          "0.000073217877830015718084759678839783116963381319259673412620888104670885726848634052266856255998334715521368237810",
          "0.000073217877830015718084759678839783116963381319259673412620888104670885894480591503300295793281851318044772387752"
        ]
      },
      "inverse_l1_bound": "0.99994223787691736815557576720069530385930280657567756900236887966025582970726827139527739117677022639470737040"
    },
    {
      "row": 13,
      "pivot": {
        "re": [
          "1.0000000695587226131226396537265650057160533675808778054323400220953598319550569589948639669559060011346182130",
          "1.0000000695587226131226396537265650057160533675808778054323400220953598319553767223392169629803845231613354389"
        ],
        "im": [
          "2.0411368204955683184468320291320876625481909165039573093443755420987530650242978203645459545432610666130777623E-9",
          "2.0411368204955683184468320291320876625481909165039573093443755420987613014628345777020282419140431802925809585E-9"
        ]
      },
      "inverse_l1_bound": "0.99999993248241875766453482400087907370257224901638537782347485116614707626473901745460451107868618118663765755"
    },
    {
      "row": 15,
      "pivot": {
        "re": [
          "1.0000000000052126500714837407571912086188581121860566250737442098446577873000361764024136240425501398510692399",
          "1.0000000000052126500714837407571912086188581121860566250737442098446577873000362121740575790135146330797497479"
        ],
        "im": [
          "2.7364330294997200180071780930637163284597031198118789865507843289453214039574234126765272736268838689620230486E-15",
          "2.7364330294997200180071780930637163284597031198118789865507843289453376103565849136896368206626746852465665413E-15"
        ]
      },
      "inverse_l1_bound": "0.99999999999479008636157290214797067720405980107034349407082898175421462627051952404404026727550578519785423211"
    },
    {
      "row": 17,
      "pivot": {
        "re": [
          "1.0000000000000001057807514341542891720080387942324243515474852979549436114887807719218504185060360991263639466",
          "1.0000000000000001057807514341542891720080387942324243515474852979549436114887807719228200612532068022856145815"
        ],
        "im": [
          "4.5467255692478279598086295808377961208867747202836604887801171273690036815284287366832992416119839511644253310E-22",
          "4.5467255692478279598086295808377961208867747202836604887801171273690393514346699871350191147054138390151419415E-22"
        ]
      },
      "inverse_l1_bound": "0.99999999999999989421970323840264680025912462687606361340952449629216606763851949765370568158695092616390115211"
    },
    {
      "row": 19,
      "pivot": {
        "re": [
          "1.0000000000000000000007288372422357176882877092493883858376563998232045898475783347945047871716731508659451436",
          "1.0000000000000000000007288372422357176882877092493883858376563998232045898475783347945047955067531875219268840"
        ],
        "im": [
          "1.3733175664680200668126341751268404279957816002041758074792139971147833638216258996448957490649898029480833701E-29",
          "1.3733175664680200668126341751268404279957816002041758074792139971147967306990518389259964687525570739839210154E-29"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999927116277149745797639302262244360717988993560463245862609269429860469797523201860931979988"
    },
    {
      "row": 21,
      "pivot": {
        "re": [
          "1.0000000000000000000000000019742393772221339504007164578635736974311493685282058130748983383615340505648993093",
          "1.0000000000000000000000000019742393772221339504007164578635736974311493685282058130748983383615609488061443604"
        ],
        "im": [
          "9.6081880040367433137998561715988132797535342608501495764600460021169390427751603563392955382782982641207292473E-38",
          "9.6081880040367433137998561715988132797535342608501495764600460021170500210749210696050027073024248027187725583E-38"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999802576062287394792963965097917204598247990081498230643909026743818448757474407361492"
    },
    {
      "row": 23,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000023407676850348724049864058318119062223821582685804500760951018915963249340808",
          "1.0000000000000000000000000000000023407676850348724049864058318119062223821582685804500760951018915963616999652"
        ],
        "im": [
          "1.8552858999217429828536137287743099549895859691773274759338560839652333585302039464568111273510916468642435166E-46",
          "1.8552858999217429828536137287743099549895859691773274759338560839652579915164640687744263735718975281415322329E-46"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999765923231496531312360358634248638461818407446506211260833360519464546723774042"
    },
    {
      "row": 25,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000013203913565938862233951915846546867706937281654991286121892540790063143",
          "1.0000000000000000000000000000000000000013203913565938862233951915846546867706937281654991286121892540790063377"
        ],
        "im": [
          "1.1312601037953795093289599362951822822030894795076376677604895255388559723975980019688028595026486948403170937E-55",
          "1.1312601037953795093289599362951822822030894795076376677604895255388728343688407958760398894945615101717829569E-55"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999867960864340611388973081879488326416220400889735366745102894235186231422"
    },
    {
      "row": 27,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000003789252630081619416631155280191086989099106030630252622389738500",
          "1.0000000000000000000000000000000000000000000003789252630081619416631155280191086989099106030630252622389738501"
        ],
        "im": [
          "2.4254171756477548795765161597710066024962514649845756263251424170304091217312556639300275771905305417990464671E-65",
          "2.4254171756477548795765161597710066024962514649845756263251424170304489805374402259920453224619093165665625195E-65"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999962107473699183805836113864373736884988585455867826915873179336562"
    },
    {
      "row": 29,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000584720981713875375822571174417956079140327252778381356503",
          "1.0000000000000000000000000000000000000000000000000000584720981713875375822571174417956079140327252778381356504"
        ],
        "im": [
          "1.9970235409066200013814092194936449690177995255169539234534714052077175499959306111806422483627084452320843141E-75",
          "1.9970235409066200013814092194936449690177995255169539234534714052077532260402978766309347742304642865829364058E-75"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999994152790182861246241774487958174529870596865613138136141385"
    },
    {
      "row": 31,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000050830219621349817012867030193355126010008000120220",
          "1.0000000000000000000000000000000000000000000000000000000000050830219621349817012867030193355126010008000120221"
        ],
        "im": [
          "6.7987043556314170569858717586047024400354461243409150580896888263919384500022176932808208085181612981915199927E-86",
          "6.7987043556314170569858717586047024400354461243409150580896888263920690022831686363495336024497643378802197140E-86"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999491697803786501829871329704865153095531337055783683"
    },
    {
      "row": 33,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000002590433132280980805746191331029844665310546",
          "1.0000000000000000000000000000000000000000000000000000000000000000002590433132280980805746191331029844665310547"
        ],
        "im": [
          "1.0191014212545202667015943730767238483543410684623690950336549640411270990765441386273845107856916662525106058E-96",
          "1.0191014212545202667015943730767238483543410684623690950336549640411479429480060193565427562946059862712501413E-96"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999974095668677190191942538086689803463489020004"
    },
    {
      "row": 35,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000080108537328735176782614791796793046",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000080108537328735176782614791796793047"
        ],
        "im": [
          "7.1008442336203994816890396621045692328806662239564431680497302098344582949999025333280526930883670678018013923E-108",
          "7.1008442336203994816890396621045692328806662239564431680497302098346118339614719922956043880645820476073750684E-108"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999198914626712648232173852082032070262"
    },
    {
      "row": 37,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000001549352209284864703672535274",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000001549352209284864703672535275"
        ],
        "im": [
          "2.4112970002123758019424843116582978409736582698223125167381901604003324948866563747223003580305607330810502770E-119",
          "2.4112970002123758019424843116582978409736582698223125167381901604003872720992087453116670610793094480674411788E-119"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999984506477907151352963274647272"
    },
    {
      "row": 39,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000019247013459151661021",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000019247013459151661022"
        ],
        "im": [
          "4.1603953565569903876365217334941588171508086133879091743545617338238596906369951829796230366297048147722755474E-131",
          "4.1603953565569903876365217334941588171508086133879091743545617338239584660358090029943777912386552529143500537E-131"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999807529865408483389802"
    },
    {
      "row": 41,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000157261619868",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000157261619869"
        ],
        "im": [
          "3.7846721762276986211734615219837959176486574906655140948556229339268410196158025327979758612092318140915219578E-143",
          "3.7846721762276986211734615219837959176486574906655140948556229339269345119574373847734608082496651004857922660E-143"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998427383801332"
    },
    {
      "row": 43,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000863",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000864"
        ],
        "im": [
          "1.8762870560870315074037195833692068484105173814601475561903363186439614773445033649690444024963414238162744713E-155",
          "1.8762870560870315074037195833692068484105173814601475561903363186440095200380277202648669377916948720600362473E-155"
        ]
      },
      "inverse_l1_bound": "0.99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999991382"
    },
    {
      "row": 45,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "5.2224804946349473620428407573563376530561343029694363658510339480379444984369640921872681978850655180061650602E-168",
          "5.2224804946349473620428407573563376530561343029694363658510339480380826510244564628051429302130963233409860757E-168"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 47,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "8.3841834776057472158108767863355201293119073437089609358908835758787502471655189550074009804860233666153939311E-181",
          "8.3841834776057472158108767863355201293119073437089609358908835758789787324616549705386084202392450297367325872E-181"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 49,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "7.9559414973225283823263797912769386078908026324494258234243621059671746616999985417247601284380937696063782488E-194",
          "7.9559414973225283823263797912769386078908026324494258234243621059673974648791176271659695001329315939630777332E-194"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 51,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "4.5634138098171121357699318548415705276523670523501004457883951051966159439604524026124457503455927424061567646E-207",
          "4.5634138098171121357699318548415705276523670523501004457883951051967469827210760244608654880888223206081790526E-207"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 53,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "1.6149985312984713158828464385267500158348007190043483480138180314405504606607827766678288925187141637374027410E-220",
          "1.6149985312984713158828464385267500158348007190043483480138180314405979198708181971039328501850107260133952552E-220"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 55,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "3.5937497421525033583509740802794739423819523447391034472680776094470897837614704939350238140673768341823435772E-234",
          "3.5937497421525033583509740802794739423819523447391034472680776094471976752118661386383163611496177989674205752E-234"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 57,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "5.1168303941851659175572003484396451150804559365926428215333923838139452152694074830427017196628104005901275628E-248",
          "5.1168303941851659175572003484396451150804559365926428215333923838141019134545747156837292146140839105741514945E-248"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 59,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "4.7376171630986642804073771354545070519795861454122768703041442063908405011356788340847323668702318263442298207E-262",
          "4.7376171630986642804073771354545070519795861454122768703041442063909882924593475848232832037882035081277792462E-262"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 61,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "2.8957202162664806845071837496256666090925068012224917356147580683051649015607642419105523515873458268837113138E-276",
          "2.8957202162664806845071837496256666090925068012224917356147580683052568054651687110031423825484458569184606744E-276"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    },
    {
      "row": 63,
      "pivot": {
        "re": [
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
          "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001"
        ],
        "im": [
          "1.1848893043433028193459781292547166595255355056597190015233998227797371721846368799395615048213150293820210602E-290",
          "1.1848893043433028193459781292547166595255355056597190015233998227797753893235750099831477112794015791478779466E-290"
        ]
      },
      "inverse_l1_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002"
    }
  ],
  "all_assertions_passed": true
}
```

<!-- COMPLETE SUPPLIED FILE: alln.py -->

```python
"""Signed interval certificate for ALL logarithmic cutoff orders N>=1.
Finite orders 1..2047 are checked; N>=2048 has an analytic geometric bound.
The first-field harmonic tail l>=66 is enclosed analytically in every input.
"""
from pathlib import Path
import json
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
ns={'__file__':str(p/'core.py'),'__name__':'core_for_alln'}
exec(compile((p/'core.py').read_text(),str(p/'core.py'),'exec'),ns)
R,C,F,rat,D=map(ns.get,['R','C','F','rat','D'])
fact=ns['factorial'];a,b=ns['a'],ns['b'];X=ns['xtail'];T=ns['t'];up=ns['up'];down=ns['down']
def sqrtR(x):
 x=R(x);assert x.lo>=0
 lo=x.lo.sqrt().next_minus();hi=x.hi.sqrt().next_plus()
 if x.lo==0:lo=D(0)
 assert lo>=0 and R(lo).sq().hi<=x.lo and R(hi).sq().lo>=x.hi
 return R(lo,hi)
def absR(z):return sqrtR(z.re.sq()+z.im.sq())
H={l:ns['core_exact'][l-2] for l in range(2,66)}
for l in [66,67]:
 e=(R(X)*rat(F(16**l,fact(l)))).hi;H[l]=C(R(-e,e),R(-e,e))
G={l:H[l]-H[l+2] for l in range(2,66)}
w66=rat(F(16**66,fact(66)))
# The tail of sum_(j>=66) t_j G_j in either parity has L1 bound 9 X w66.
Et=(9*R(X)*w66).hi
gr={l:T[l]*G[l] for l in G}
Hb={}
for l in range(2,68):
 z=sum((gr[j] for j in range(l,66,2)),C())
 Hb[l]=C(z.re+R(-Et,Et),z.im+R(-Et,Et))
fa=[(-l*(l-1)*G.get(l,C())+2*(2*l+1)*H[l+2]).conj() for l in range(66)]
fb=[(-l*(l-1)*gr.get(l,C())+2*(2*l+1)*Hb[l+2]).conj() for l in range(66)]
ha=[C(ns['ja'][l],ns['ya'][l]) for l in range(70)]
hb=[C(ns['jb'][l],ns['yb'][l]) for l in range(70)]
J=[]
# For l>=66, |f_R,l|_1<=12 X(l+1)^2 w_l and |A'_R,l|_1<=100 X(l+1)^3 w_l.
# Each J_R tail is bounded by 110000 X^2*67^5*w66^2.
assert F(16,67)**2*F(68,67)**5<F(1,4)
assert F(133,4**66)<F(1,10**30)
assert D('1e-12')<X<D('2e-12')
EJ=(110000*R(X)*R(X)*67**5*w66*w66).hi
for r,hs,ff in [(a,ha,fa),(b,hb,fb)]:
 hp=[-hs[1]]+[hs[l-1]-C((l+1)/r)*hs[l] for l in range(1,66)]
 ap=[(2*l+1)*[C(1),C(0,1),C(-1),C(0,-1)][l%4]*C(hp[l].re)+(fa[l]-(2*l+1)*[C(1),C(0,1),C(-1),C(0,-1)][l%4]*C(ha[l].re))*hp[l]/ha[l] for l in range(66)]
 jj=sum((C(rat(F(2,2*l+1)))*(C(r*r)*ff[l]*ap[l]+C(r)*ff[l]*ff[l]) for l in range(66)),C())
 J.append(C(jj.re+R(-EJ,EJ),jj.im+R(-EJ,EJ)))
sa,ca=ns['sincos'](a);sb,cb=ns['sincos'](b)
beta=(C(15/(16*b*b*b*cb*cb))*(J[1]-J[0])).conj()
def deriv(l,m):
 if l<m or (l-m)%2:return F(0)
 return F((-1)**((l-m)//2)*fact(l+m),2**l*fact((l-m)//2)*fact((l+m)//2))
assert F(16,67)*F(70,69)**6<F(1,3)
Ev=(20*R(X)*rat(F(16**66*69**6,fact(66)))).hi
vals={}
for label,den,tt in [('a',a*ca,[C(1)]*70),('b',b*cb,T)]:
 assert den.sq().lo>D('.81')
 for m in [2,3]:
  z=-sum((tt[l]*G[l]*C(rat(deriv(l,m))) for l in G),C())/C(den)
  vals[label+str(m)]=C(z.re+R(-Ev,Ev),z.im+R(-Ev,Ev))
aa,ap,bb,bp=[vals[k] for k in ['a2','a3','b2','b3']]
disc=bb*bb-4*beta
assert disc.im.lo>0
mag=absR(disc)
root=C(sqrtR((mag+disc.re)/2),sqrtR((mag-disc.re)/2))
u=(bb+root)/2;v=(bb-root)/2
assert absR(aa).lo>150 and absR(u).hi<60 and absR(v).hi<60
ratio=v/u;rho=D('.99')
assert absR(ratio).hi<rho
L=ap/aa;Tlim=bp/(u-v)
K=lambda z:(L*z-1)*(L*z-1)/((L*L-1)*(z*z-1))
Klim=K(Tlim)
assert Klim.im.lo>D('.001') and Klim.im.hi<D('.002')
assert absR(L).hi<13 and absR(L*L-1).lo>150 and absR(Tlim).hi<D('.075')
power=C(1);rows=[];min_gap=D(1);worst=None;positive=negative=0
for n in range(1,2048):
 power=power*ratio
 zn=Tlim*(1-power)/(1+power)
 kn=K(zn)
 if kn.im.lo>0:gap=kn.im.lo;positive+=1
 else:assert kn.im.hi<0;gap=-kn.im.hi;negative+=1
 assert gap>D('.000005')
 if gap<min_gap:min_gap=gap;worst=n
 rows.append({'N':n,'ImK':kn.im.ser()})
# Tail: |T_N-Tlim| <= 2*.075*rho^2048/(1-rho^2048).
rp=R(1)
for n in range(2048):rp=rp*R(rho)
ET=(2*R('.075')*rp/(1-rp)).hi
assert ET<D('1e-8')
# On this disk |K'| <=2*2.04*13.08/(150*(1-.08^2)^2)<1.
derivative_bound=rat(F(2)*F(204,100)*F(1308,100)/(F(150)*(1-F(8,100)**2)**2))
assert derivative_bound.hi<1
assert Klim.im.lo-ET>D('.0009')
out={'scope':'All-order highest-azimuth invariant for the ACTUAL finite-at-each-nonzero-parameter LOG walls with P3 quadratic outer controls; not original uniqueness.','first_field_l_tail_start':66,'tail_X':str(X),'tail_Hb_cap':str(Et),'tail_J_each_cap':str(EJ),'tail_velocity_each_component':str(Ev),'J':[z.ser() for z in J],'beta':beta.ser(),'values':{k:v.ser() for k,v in vals.items()},'u':u.ser(),'v':v.ser(),'root_ratio_modulus':absR(ratio).ser(),'Alog':L.ser(),'Tlimit':Tlim.ser(),'Klimit':Klim.ser(),'finite_orders':[1,2047],'finite_positive_count':positive,'finite_negative_count':negative,'finite_minimum_abs_imag_lower':str(min_gap),'worst_order':worst,'worst_enclosure':rows[worst-1],'tail_orders':'N>=2048','tail_T_error':str(ET),'tail_K_derivative_bound':derivative_bound.ser(),'tail_imag_lower':str(down(lambda:Klim.im.lo-ET)),'all_assertions_passed':True}
(p/'alln_rows.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
(p/'alln.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))

```

<!-- COMPLETE SUPPLIED FILE: alln.json -->

```json
{
  "scope": "All-order highest-azimuth invariant for the ACTUAL finite-at-each-nonzero-parameter LOG walls with P3 quadratic outer controls; not original uniqueness.",
  "first_field_l_tail_start": 66,
  "tail_X": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005140843605852750469E-12",
  "tail_Hb_cap": "4.9010279043821780161272767735257831238292032444382459850260993457206338623124786927966753525157874888821202093E-25",
  "tail_J_each_cap": "4.4040884257920198074474231589739391414865917584874841576240582295599883118884565856998046712968389649170374500E-37",
  "tail_velocity_each_component": "1.1753553969992168037653255619950643700347501620524020809903112738506372547105088341123762459275820396718224959E-13",
  "J": [
    {
      "re": [
        "-6239.7109291347038469519017548267898259351571925798141518473986556249574072482417900134872203823367556758956085",
        "-6239.7109291347038469519017548267898259342763738326745652531706349367757030813647500063160072821504413593284819"
      ],
      "im": [
        "-25164.915708890551757209723953788443446629557224228798215263598151149746919258111757927346681815402741788780063",
        "-25164.915708890551757209723953788443446628676405481658628643161599059854092812731013691321839023746421682666376"
      ]
    },
    {
      "re": [
        "2.9991644697100912482705719305231883880036106236688234797647597947074431068512138664572040855782461992272311870",
        "2.9991644697100912482752407558642066585115709816129872708185625125335326807542877362856017520301977221276644586"
      ],
      "im": [
        "-1.6468525811729517093295654937974939558146325326321188530596232205203954668898627681700689607309132633064572303",
        "-1.6468525811729517093248966684564756853066721408442474934875634781987605708062741706511648527357026918341838826"
      ]
    }
  ],
  "beta": {
    "re": [
      "770.27998494115597732320289299110171417277803118879478834342523940577538800293510617452758215653154651342098074",
      "770.27998494115597732320346907146736447152614435409725330461244078115437267034092735286666780692489945368737003"
    ],
    "im": [
      "-3104.8634431327619809141655022808831042690400859365964975524971358030418283852267488738592858569829391726858903",
      "-3104.8634431327619809141649262005174539702919727671181009549639559496121886378753885999591575723087006612113165"
    ]
  },
  "values": {
    "a2": {
      "re": [
        "-157.51369696207982118755807622376297596206202711684338086669332009453064850283233795756200830524900265172367198",
        "-157.51369696207958611647863026790714760167975256500593467646140256391399584293731764699815803820624673203607534"
      ],
      "im": [
        "-39.969184954158567267493317817210714159854402312107343470256153516822745644473037231240970588370631494766492061",
        "-39.969184954158332196413871861354885799472127760269897280024235986206377937185348939224620048813198846037867352"
      ]
    },
    "a3": {
      "re": [
        "-429.71390341291966192040152898250528932736234021975059549700999507191376952055565399799459992576631868022737009",
        "-429.71390341291942684932139133922333153793193258346156070378547178829573129889732966733636650399806358715487472"
      ],
      "im": [
        "2017.8062731073399125485483527279055558958420358896551002368307651035502697901086047815669493049950820781137264",
        "2017.8062731073401476196284903711875136852724435259441350300552883871722277233719438685758959484496363279421829"
      ]
    },
    "b2": {
      "re": [
        "0.42875910861346269390853905956018914327489539970022572917841244706255211597724785121948356373229497192485685975",
        "0.42875910861369776498793890292094220841406989591672170689426377688820054758174164524175805871762816988422343940"
      ],
      "im": [
        "0.76799970549406199098240582542076842921793995304430485187744009824950061901858743554856326938243412171199781453",
        "0.76799970549429706206180566878152149435711444926080082959329142807514836200342469306640092146694214282066324799"
      ]
    },
    "b3": {
      "re": [
        "6.5161190300452597965462121740838598426368239537848800547898864493378465344706982757529595871724823684819485285",
        "6.5161190300454948676256120174446129079978028377365022550640125327988686004704633390821287660592364269152657904"
      ],
      "im": [
        "-4.8320468975192362552171686535512022483932714986944345739460041542362161320029281876245120379741500334097575094",
        "-4.8320468975190011841377688101904491830322926147428123736718780707751858942887282189785300951697972424861932364"
      ]
    }
  },
  "u": {
    "re": [
      "35.062537763028813017072766086341431020754687590672924266329038238983944029364117051464735649368173598320326528",
      "35.062537763028932784125137647843063307479249812077889905219417218177395672629586336804476684726569922804670105"
    ],
    "im": [
      "44.934820415054131892924728737779731290995605549721917740117531628825109425454352175300915737006330115242777056",
      "44.934820415054251173979003802125067838146509138378511714443263091360632796641414448851173454867692419791804823"
    ]
  },
  "v": {
    "re": [
      "-34.633778654415352554676898666602497631634767164269416187183079106202019340850091588573855873501608351900129956",
      "-34.633778654415232787624527105100865344910204942864450548292700127008567697584622303234114838143212027415786378"
    ],
    "im": [
      "-44.166820709560071647456898055023922876358981937225958873707897328198308306130408384543691359443004287525474292",
      "-44.166820709559952366402622990678586329208078348569364899382165865662784934943346110993433641581641982976446525"
    ]
  },
  "root_ratio_modulus": [
    "0.98475178189952424406413809459964608455133636384506490767608270638011189270609281639740650612180406329191222346",
    "0.98475178189953590827873884311465929983161090846347337184708089637871567261656651132948608916563777689156759499"
  ],
  "Alog": {
    "re": [
      "-0.4909193139590016241360519370961058866632374668951583031427783542022959735473020199357366446885920123796124898",
      "-0.4909193139589583313643570082838034385097776375128254417544361998168393620704064590000722630163675447113904757"
    ],
    "im": [
      "-12.685783311474169822833164152327627717097977442330183231861930817426604124618164548042652462112058370442097484",
      "-12.685783311474101677998655473158207462965338769583433857984426978676930499700415682929706242435795098888793550"
    ]
  },
  "Tlimit": {
    "re": [
      "0.001844711836643154124347769882216510759665019223647652345457605983843363333312810048225340100026894332632598268",
      "0.001844711836646693310095569951883967901540776998222600305616058492168758195543688007018271195914154105928533545"
    ],
    "im": [
      "-0.071688347482246036003547927364149010180382070739872418896675658625358381791437016799592813960598840345688651567",
      "-0.071688347482242481798272920855672563482194559133000549802984126008892977291850820447235329738858436662581253253"
    ]
  },
  "Klimit": {
    "re": [
      "0.022343302774726697637670344911819572488644817267470633962509585762307780391677252648318524357935658757979733282",
      "0.022343302774728802657343925719552765847248003320242331999483635372736692594020848998972653104301684249645307235"
    ],
    "im": [
      "0.0014380642763359312631729486329167535208359897639055363770538322775864339307213948939914755690063629974641244078",
      "0.0014380642763374222253714364944386620796756286577846562854714811647716205755151196589712973576243036492219538725"
    ]
  },
  "finite_orders": [
    1,
    2047
  ],
  "finite_positive_count": 1965,
  "finite_negative_count": 82,
  "finite_minimum_abs_imag_lower": "0.0000065930200343837883682715673302370355266829899092112249973208430363393192655599224504762858955177040202299467",
  "worst_order": 163,
  "worst_enclosure": {
    "N": 163,
    "ImK": [
      "-0.0000065930200533990183165630839724120594634347582593474757740993736695206691884710604399825975393089463909649773",
      "-0.0000065930200343837883682715673302370355266829899092112249973208430363393192655599224504762858955177040202299467"
    ]
  },
  "tail_orders": "N>=2048",
  "tail_T_error": "1.7257178662002263074481231538495573303970979114626171959214585202738856175746828244905422287688331712669560120E-10",
  "tail_K_derivative_bound": [
    "0.36037402662061347211525745447190521754688946455382078150404132340700288610391529946245342170567963468614592327",
    "0.36037402662061347211525745447190521754688946455382078150404132340700288610391529946245342170567963468614592329"
  ],
  "tail_imag_lower": "0.0014380641037641446431503178881044381358802567241957452307921126854405819033328331365231931199521401205808072811",
  "all_assertions_passed": true
}
```

<!-- COMPLETE SUPPLIED FILE: A2.md -->

# The actual finite-cutoff LOG walls have no nonzero global common Helmholtz field

Revision after resp2: A.md is retained unchanged as the rejected version. The degree-one sensitivity sentence is corrected below and complete C.md supplies the formal-compatibility dependency. No computation changed.

This is an obstruction for the actual phase003 finite-cutoff logarithmic representation, with its prescribed first field and quadratic higher outer-wall coefficients. It does not exclude geometry corrections outside that representation, arbitrary physical outgoing fields, or an original single-plane counterpair. The first failed physical condition here is a complex nodal-angle identity, not a residual fitted at finitely many modes.

All carrying proofs are supplied in this submission: G.md (paired complex geometry and the complex curved nodal-angle lemma), F.md (complete first-field range, analytic tail inverse and reconstruction), core.py/core.json (fresh directed finite-core calculation), alln.py/alln.json (the new signed invariant with BOTH infinite tails), and C.md (the complete formal recursion and simultaneous cutoff realization). No old verifier verdict is a premise. The first-field proof is old mathematical input recomputed only because it is load bearing for the new invariant; no new first-order result is counted.

## 1. Precisely the walls being tested

Use a,b,kappa_R,Psi and the canonical full first field W=-q0+A+B exp(2i phi) reconstructed in F.md. Its Legendre function G=sum_(l>=2)G_l P_l obeys

    conjugate(f_a)=(1-mu²)G'',
    conjugate(f_b)=(1-mu²)(T_0G)'',
    v_R/R=Psi alpha_R(mu)+Psi_- alpha_R#(mu),
    alpha_a=-G''/(a kappa_a),
    alpha_b=-(T_0G)''/(b kappa_b).                    (18)

The # operation is conjugation on the real mu line followed by entire extension. It does not conjugate the variable of a holomorphic identity. The plane component in W is exactly exp(i r mu), with every Legendre mode retained.

Set f_(R,1)=v_R and f_(a,n)=0 for all n>=2. The coefficient f_(b,2) is precisely the real quadratic selected by the phase003 P3 recursion at order two, as follows. Put

    F_R=-v_R W'_R+(kappa_R/R)Psi v_R²,
    c=(b² kappa_b²)^(-1) integral theta
                       [b² kappa_b F_b-a² kappa_a F_a]dOmega.

The shell flux identity for W gives Im c_x=Re c_y, as in G.md's complete moment proof. If A0=Re c_x, B0=Im c_x=Re c_y, C0=Im c_y, D0=Re c_z, E0=Im c_z, define

    f_(b,2)=15(3A0-C0)x²/(32pi)+15B0 xy/(4pi)
             +15(3C0-A0)y²/(32pi)+15D0 xz/(4pi)+15E0 yz/(4pi). (19)

Here F_R is the Taylor coefficient load, not the unscaled second derivative. It follows by expanding U=q0+tW+t²u_2 at rho_R=R+t v_R+t² f_(R,2), using q0''(R)=-2 kappa_R Psi/R. Thus the factor in (19) is not the differently gauged second derivative in P2.

For n>=3 permit ANY real quadratic f_(b,n). This includes the actual P3 coefficients, and the conclusion will not require evaluating them or assuming they vanish. Define the formal logarithm coefficients by the finite coefficient identities

    gamma_(R,n)=[tau^n] log(1+R^-1 sum_(j>=1) tau^j f_(R,j)). (20)

For any finite real sequence eta_1,...,eta_N with eta_N!=0, put

    g_R=sum_(n=1)^N eta_n gamma_(R,n),
    rho_R=R exp(g_R).                               (21)

The same eta_n are used for both radii. The actual LOG family has eta_1=t and eta_n=chi(t/epsilon_n)t^n: at each t!=0 some largest active N exists. Formula (21) consequently includes the ACTUAL walls for every such parameter, regardless of the cutoff sizes and of which higher coefficients are active. Its first radius and all formal coefficient choices are retained. Positivity on the real sphere is automatic; the actual sufficiently small parameters are strictly nested and C-infinity admissible. The assertion below is valid even when a different finite choice in (21) does not have physical nesting.

We prove that no nonzero function holomorphic on C* times Q, solving the pulled-back Helmholtz equation, vanishes on both complete real walls (21). In particular no globally entire incident field plus a centered outgoing field holomorphic on this entire radial cover can do so. This is exactly the field class used to establish LOG's global angular residual membership.

## 2. The full signed second coefficient

Let beta be the coefficient of Psi² in f_(b,2)/b; it is independent of mu, since f_(b,2) is quadratic. From (19),

    beta=15/(32pi b) conjugate(c_x+i c_y).            (22)

This keeps all real and imaginary terms. To evaluate it without an angular truncation, write K_a=G'', K_b=(T_0G)'', so f_R=(1-mu²)conjugate(K_R). The azimuthal order -1 in F_R comes only from -v_R A'_R and (kappa_R/R)Psi v_R²: the -q0 part of W' and the B' exp(2i phi) part cannot contribute at that order. Since v_R=-(Psi K_R+Psi_- K_R#)/kappa_R, direct integration gives

    integral Psi [R² kappa_R F_R] dOmega
        =2pi J_R,
    J_R=integral_(-1)^1 [R² f_R A'_R+R f_R²]dmu,
    beta=15/(16 b³ kappa_b²) conjugate(J_b-J_a).      (23)

Both products in J_R are BILINEAR, with no extra conjugation. In complete Legendre coefficients,

    J_R=sum_(l>=0) 2/(2l+1)
                  [R² f_(R,l) A'_(R,l)+R f_(R,l)²]. (24)

Orthogonality proves (24); factorial bounds from F.md justify termwise integration and all products. If h_l=j_l+i y_l and p_(a,l)=(2l+1)i^l j_l(a), the exact derivative is

    A'_(R,l)=(2l+1)i^l j_l'(R)
                  +(f_(a,l)-p_(a,l)) h_l'(R)/h_l(a). (25)

In particular the degree-one regular plane derivative is included, though j_1(a)=j_1(b)=0. Its contribution to each J_R is 2i R² kappa_R f_(R,1), but it CANCELS EXACTLY in J_b-J_a. Indeed f_(b,1)=t_1 f_(a,1) because the incident j_1 trace is zero at both radii, and R² kappa_R h_1(R)=-i gives b² kappa_b t_1=a² kappa_a. Thus omission of this particular regular derivative from the difference would not change beta. The full derivative formula is retained unchanged in the executable. Equations (22)–(25) are its complete signed calculation.

## 3. Why one formula covers every active cutoff order

On the latitude chart Psi=z, Psi_-=(1-mu²)/z, any quadratic coefficient has highest Laurent degree at most two. An order-j radius coefficient can contribute to Laurent degree j in a coefficient of (20) only if j=1 or j=2: every j>=3 coefficient is quadratic and has a strict deficit of at least one between its parameter order and its largest possible azimuthal order. Degrees add in a product, so a strict deficit cannot disappear. Thus the coefficient of z^n in gamma_(R,n) is

    c_(a,n)=(-1)^(n+1) alpha_a^n/n,
    c_(b,n)=[w^n]log(1+alpha_b w+beta w²).            (26)

The lower Laurent powers include ALL other terms; none is being set to zero. Their values do not affect the leading coefficient at z=infinity for a fixed finite N.

Near mu=0 factor 1+alpha_b w+beta w²=(1+u w)(1+v w), choosing the two distinct analytic roots with u+v=alpha_b, uv=beta and |v/u|<1 at zero. The interval certificate below proves these properties. Write

    L=alpha_a'(0)/alpha_a(0), r=v(0)/u(0),
    T_infinity=alpha_b'(0)/(u(0)-v(0)),
    T_n=T_infinity (1-r^n)/(1+r^n).                 (27)

Because beta is constant in mu, differentiation of u+v=alpha_b, uv=beta gives u'=alpha_b' u/(u-v), v'=-alpha_b' v/(u-v). Consequently

    c_(b,n)=(-1)^(n+1)(u^n+v^n)/n,
    c'_(a,n)/c_(a,n)=n L,
    c'_(b,n)/c_(b,n)=n T_n                         (28)

at mu=0. All denominators are nonzero by the bounds below.

For the actual g_R in (21), its leading Laurent term is eta_N c_(R,N)(mu)z^N. At mu=0 the bilinear angular metric is

    grad_Q g.dot.grad_Q h = g_mu|phi h_mu|phi +g_phi h_phi.

Here z=s exp(i phi), and partial_mu z at fixed phi is zero at mu=0, while partial_phi z=i z. Hence the leading terms of the three Gram expressions (17) in G.md are, respectively,

    eta_N² N² c_a² (L²-1) z^(2N),
    eta_N² N² c_a c_b (L T_N-1) z^(2N),
    eta_N² N² c_b² (T_N²-1) z^(2N).                 (29)

Every lower Laurent term and the constant 1 in each exact expression are retained before taking this limit. The exact invariant therefore tends as z->infinity to

    K_N=(L T_N-1)²/[(L²-1)(T_N²-1)].                (30)

This is a limit along complex latitude points for a FIXED actual N; the proof below handles all possible N uniformly by a separate analytic sequence estimate. It is not an interchange of the cutoff and angular limits.

## 4. Both infinite tails are rigorously enclosed

The new executable alln.py first runs core.py, which is the finite-core/analytic-tail argument supplied in F.md, with directed Decimal rounding and exact Fraction bounds. It encloses H_2,...,H_65 and

    |H_l|_1 <= X w_l for l>=66,
    w_l=16^l/l!, 10^-12<X<2*10^-12.                 (31)

Here |z|_1=|Re z|+|Im z|. The first-field sequence is the unique solution in its weighted space, not a finite terminal solve. Root brackets, every nonzero pivot and the all-tail contraction are checked afresh. The script is fully supplied; the previous numerical output is not a premise.

For clarity we prove every new omitted-tail bound used after that solve. For l>=66, w_(l+2)<w_l and

    |G_l|_1<=X(w_l+w_(l+2))<=2X w_l,
    |t_l|_1<3.                                     (32)

The transfer bound follows from F.md's eta=99/100,U=8/5 and epsilon_l bounds: writing t_l=(N_l(b)/N_l(a))[(1+uv)+i(v-u)]/(1+u²), with 0<u,v<=epsilon_l, gives |t_l|_1< (U/eta)(a/b)^(l+1)(1+epsilon_l)^2<3. Since w_(l+1)/w_l<=16/67, each parity tail of sum t_l G_l beyond degree 65 has |.|_1 <=9 X w_66. This bound, denoted E_t, is inserted into EVERY low outer tail H^b_l, not only into high rows.

The exact derivatives at zero are

    P_l^(m)(0)=0 if l-m is odd or negative,
    P_l^(m)(0)=(-1)^((l-m)/2)(l+m)!
                     /[2^l((l-m)/2)!((l+m)/2)!] otherwise.

For m=2,3 their absolute values are <=(l+3)^6: factor the displayed expression as (l+m)!/l! times a binomial coefficient divided by 2^l. The ratio of consecutive w_l(l+3)^6 at l>=66 is at most (16/67)(70/69)^6<1/3. The root intervals give |R kappa_R|>.9. Equations (31),(32) then bound the uncomputed parts of each alpha_a,alpha_a',alpha_b,alpha_b' by

    E_v=20 X w_66 69^6 <1.176*10^-13.               (33)

The finitely used G_64,G_65 also contain the enclosed H_66,H_67 from (31), so no first omitted terms are lost.

For the bilinear sums (24), both trace coefficients have the safe bounds

    |f_(R,l)|_1 <=12 X(l+1)² w_l,
    |A'_(R,l)|_1 <=100 X(l+1)³ w_l, l>=66.           (34)

For the first bound use f_(a,l)=conjugate(-l(l-1)G_l+2(2l+1)H_(l+2)) and its outer version with G^b_l=t_l G_l, H^b_l=sum_(j>=l,same parity)t_jG_j. The geometric tail bound just proved gives |H^b_(l+2)|_1<=9X w_(l+2); substitution implies the deliberately loose bound in (34).

For the second, the exact recurrence h_l'=h_(l-1)-(l+1)h_l/R and the same j,y bounds show |h_l'/h_l|_1<l+1 at both radii for l>=66. Indeed in modulus the first ratio is at most 4R/(2l-1), while the second term is (l+1)/R; twice their sum is <l+1 for 4<R<8 and l>=66. Multiplication by |h_l(R)/h_l(a)|_1<=3 yields |h_l'(R)/h_l(a)|_1<=3(l+1). Also |p_(a,l)|_1<10^-30 w_l and |p'_(R,l)|_1<10^-30(l+1)w_l: use j_l(R)<=8^l/(2l+1)!!, (2l+1)!!>=2^l l!, j_l'=l j_l/R-j_(l+1), and (2l+1)4^-l<=133*4^-66<10^-30. Inserting these in (25), using X>10^-12, proves the second bound in (34).

Since R<=8, each summand of (24) is bounded in |.|_1 by 80000 X²(l+1)^5 w_l². Its consecutive ratio is <=(16/67)^2(68/67)^5<1/4. Therefore each complete omitted J_R tail is bounded by

    E_J=110000 X² 67^5 w_66² <4.405*10^-37.          (35)

The sum (24) through l=65 uses every finite signed term, the actual full low-head outer-tail error E_t, and the exact plane derivative (25); (35) encloses all remaining high terms. There is no use of a cutoff residual as a certificate.

The fresh output yields beta near 770.279984941156-3104.863443132762 i and the full intervals in alln.json. The exact acceptance inequalities, proved by the executable with outward intervals, are

    |alpha_a(0)|>150, |u(0)|<60, |v(0)|<60,
    |r|<.99, |L|<13, |L²-1|>150, |T_infinity|<.075,
    .001<Im K_infinity<.002,
    K_infinity=(L T_infinity-1)²/[(L²-1)(T_infinity²-1)]. (36)

Complex square roots in alln.py are enclosed by the formula using sqrt((|D|+Re D)/2) and sqrt((|D|-Re D)/2) for D=alpha_b²-4 beta with positive imaginary part. Each real square-root endpoint is independently checked by directed squaring, so a rounding convention for Decimal.sqrt is not assumed to be outward. Every complex division excludes zero.

For 1<=N<=2047 the complete interval computation of (27),(30) proves

    |Im K_N|>0.000005.                              (37)

The smallest certified lower bound is 0.00000659302003438..., at N=163; 1965 intervals are positive and 82 negative. alln_rows.json retains each exact interval. This finite calculation is accompanied by the following uniform analytic tail for ALL N>=2048. From (27),(36),

    |T_N-T_infinity|
        <=2*.075*.99^2048/(1-.99^2048)
        <1.726*10^-10.                              (38)

On that disc |T|<.08 and

    K'(T)=2(LT-1)(T-L)/[(L²-1)(T²-1)²],
    |K'(T)| <=2*2.04*13.08/[150*(1-.08²)²]<1.        (39)

Integrating along the segment and using (36) proves Im K_N>.0009 for all N>=2048. Thus EVERY integer N>=1 has a nonreal K_N; no growth in a tested cutoff substitutes for an infinite-N statement.

## 5. Intersections at infinity and the exact PDE contradiction

The bounds |alpha_a|>150, |u|,|v|<60 imply

    |u^N+v^N|<=2*60^N<150^N<|alpha_a|^N

for every N>=1. Hence c_(b,N)-c_(a,N)!=0 at mu=0. For the fixed actual finite combination (21), the Laurent polynomial D(z)=g_b(z,0)-g_a(z,0) therefore has positive degree exactly N. Reality gives negative degree exactly -N, as in G.md. For each integer n, its equation

    D(z)=log(a/b)+2pi i n                            (40)

has nonzero roots. Moreover one can select roots z_n with |z_n|->infinity as |n|->infinity. Indeed multiply (40) by z^N. The polynomial of degree 2N has a fixed nonzero leading coefficient while its middle coefficient grows unboundedly with |n|. If all roots had uniformly bounded modulus, the elementary symmetric formula for that coefficient would be bounded. More quantitatively the largest root has modulus at least the Nth root of that middle-coefficient magnitude divided by binomial(2N,N) times the leading magnitude. This tends to infinity.

At theta(z_n,0) the two actual radii coincide and are nonzero. The leading terms (29), with (36)–(39), imply that for sufficiently large n the exact Gram entries have A C (A C-B²)!=0 and the exact ratio B²/(A C) has nonzero imaginary part: its limit is the nonreal K_N. This is an actual complex intersection of the fixed pair, not a freely prescribed boundary value.

If a nonzero global holomorphic Helmholtz field vanished on both real walls, its traces would vanish on both full complex graphs by G.md's identity theorem argument. The complex nodal-angle lemma proved there would require B²/(A C)=cos²(pi q/m), a real number, at this nondegenerate crossing. Contradiction. Vanishing locally instead forces the field to vanish throughout connected C* times Q. This proves the asserted triviality of the full common-field kernel for (21).

## 6. Main conclusion, application, and scope

For the canonical exact first plane direction and the second quadratic outer correction (19), EVERY finite common linear combination (21) of the formal logarithmic coefficients, with arbitrary quadratic higher outer coefficients and zero higher inner radius coefficients, has no nonzero global holomorphic Helmholtz field vanishing on its two real walls. Therefore the ACTUAL unmodified phase003 LOG walls have this property at every sufficiently small nonzero parameter, even though their particular actual common trial residual is entire angular and their formal boundary jet vanishes at every order, as proved in supplied C.md. This contextual compatibility applies to that recursive choice, not to arbitrary higher quadratics.

This is a new obstruction to correcting the field alone on those walls. It is stronger than failure of an inverse on arbitrary residuals: for the ACTUAL residual the only global Helmholtz correction making both traces zero is -U_trial, which destroys the prescribed nonzero seed and plane insertion. Its angular membership and paired gluing remain true. This is also distinct from a finite-order incompatibility: all formal orders can be compatible while the exact complex nodal condition fails for each nonzero parameter.

The obstruction is not to arbitrary geometry corrections. G.md's weighted update rho_b -> rho_b exp((rho_b-rho_a)H) generally creates infinitely many azimuthal orders and changes the nodal-angle geometry; it exits hypothesis (21). Nor is this a general physical uniqueness theorem: an arbitrary outgoing field exterior to a smooth obstacle need not extend to all C* times Q. The original admissible class imposes no such global complex continuation. The first remaining physical implication is an exact COUPLED geometry/field correction, or a different physical construction, retaining entire incidence and the actual outgoing domain. Reaching the fixed coefficient-one plane remains unproved. Original target UNRESOLVED.

Reproducibility: run mat.py once to materialize the exact first-field prefix and F.md within phase004, then run alln.py with the installed interpreter. core.json, alln.json, alln_rows.json and alln.log preserve the executed interval calculation. Source mat0.py/core0.py and FAIL.md preserve the rejected path implementation. No packages, model fallback or altered services were used. G.md's arXiv:1902.05798 primary grounding remains contextual; its planar theorem is not used as a black box.


<!-- COMPLETE SUPPLIED FILE: proof3.md -->

# Complete proof for S3

Use the notation and explicit crossing hypotheses in S3. The proof below needs no numerical certificate or previously verified theorem. In the text, mentions of the crossings certified in A.md are replaced by the explicit crossing hypothesis of S3.

If the trace of a holomorphic radial-cover field vanishes on a whole real wall, it vanishes on its complex graph: use complexifications of two real local coordinates on the sphere and the one-variable identity theorem successively, then analytic continuation on connected Q. Q is connected because its dense chart Psi!=0 is C times C*, with coordinates mu,Psi; its complementary points are limits in smooth local charts. The radial map (r,theta)->r theta is locally biholomorphic for r!=0, so the complexified Euclidean equation and its noncharacteristic tangent-plane condition are meaningful there. The domain C* times Q is connected.

A global flat geometry repair exists, but fails the next PDE test

Consider the following explicit global update; its exact effect is proved below. Put d0=b-a and for every sufficiently small nonzero real t define

    P(t,theta)=1-delta(t,theta)²/d0²,
    H_t(theta)=-P(t,theta) exp(-delta(t,theta)²/t²)/rho_a(t,theta),
    rho_a^new=rho_a,
    rho_b^new=rho_b exp(delta H_t),                  (R5)

and set H_0=0. All functions in (R5) are entire angular at t!=0; 1/rho_a exists globally. They are real on S² and the new radii are nonzero at every finite complex angular point. No finite angular support is assumed or needed.

The change is C-infinity and flat at t=0 in every complex-compact seminorm. On each fixed compact, delta(t) tends smoothly to d0>0. Thus Re(delta(t)^2)>d0²/2 for all sufficiently small real t on that compact, while each fixed number of parameter/spatial derivatives of delta and 1/rho_a stays bounded. Differentiating exp(-delta²/t²) gives only fixed powers of 1/t times bounded factors for each fixed derivative order. Its bound by C |t|^-M exp(-d0²/(2t²)) tends to zero faster than every power. This proves flatness including all derivatives; it is not pointwise parameter convergence. The same argument on the real sphere shows that the actual graphs stay arbitrarily close to the old strictly nested graphs for small t, hence remain admissible. At both poles delta=d0, so P=0: their radii are preserved EXACTLY. All conclusions about the wall parameter jets and pole radii follow directly.

At every old crossing delta=0, however, H_t=-1/rho_a. The following expansion shows that the two new normals agree there. More precisely, with x=delta/rho_a and treating the nonzero rho_a as a holomorphic coefficient,

    delta H_t=-x+O(delta³),
    rho_b^new-rho_a
      =rho_a[(1+x)exp(-x+O(delta³))-1]
      =-delta²/(2rho_a)+O(delta³).                  (R6)

The P factor and exponential in H_t are both 1+O(delta²), which is why no quadratic term was omitted in the first equation. Hence near an old simple crossing, the new two graph hypersurfaces are distinct and tangent, with exactly a second-order gap along its old divisor. They have a common NONCHARACTERISTIC normal at the crossings assumed in S3.

Two distinct holomorphic zero hypersurfaces tangent at a point with the same noncharacteristic tangent plane cannot belong to a nonzero holomorphic Helmholtz solution. Here is the complete local proof. If F_1,F_2 are their defining functions, each has a nonzero linear part proportional to the same noncharacteristic linear form ell. Vanishing on F_1=0 divides the convergent power series U by F_1. Restricting to the distinct second smooth sheet then shows the quotient also vanishes there: F_1 is nonzero on a dense open subset of that sheet, and the identity theorem extends the quotient's zero. Thus U=F_1 F_2 V. If U is not identically zero, its lowest homogeneous Taylor polynomial p is nonzero and divisible by ell². The lowest-degree part of (Delta+1)U=0 gives Delta p=0. Since ell has nonisotropic normal, complex orthogonal coordinates make ell a nonzero multiple of x_1. A polynomial harmonic function divisible by x_1² must vanish: write its lowest x_1 power as x_1^j q(x_2,x_3), j>=2; in the Laplacian the coefficient of x_1^(j-2) is j(j-1)q, with no possible contribution from tangential derivatives or higher x_1 powers, a contradiction. Therefore U is identically zero locally and hence globally on the connected analytic domain.

Applying this argument to (R6) proves that the actual flat update (R5) still cannot support a nonzero common field in the global radial holomorphic class. The decisive PDE condition is repeated noncharacteristic tangency. The update retains the complete old formal jet, so no additional Taylor-order check can detect this failure. This proves the selected conditional statement and makes no assertion beyond its stated field domain.

