# Complete selected second-order range-and-magnitude theorem

This is a complete selected auxiliary theorem. Please independently reconstruct its dependencies, check the complete infinite systems, and execute the interval certificates when possible. It is not a submission of an incomplete original proof. The original problem remains unresolved. The first-order theorem was previously verified, but its entire proof and corrected arithmetic source are included here and must not be accepted merely from that previous verdict. The v1 scalar correction expressions were replaced by full interval operations; v1 and its real verifier response are preserved separately. All source below uses only the permitted installed interpreter and standard library.

# Complete first-order plane insertion at two complex-dipole zero spheres

Author candidate, phase 002. RH_MODE=RETHLAS_ONLY. Effective backend identity UNVERIFIED. This is a complete selected auxiliary statement directly relevant to the physical continuation problem. It is not an original single-plane counterexample or uniqueness theorem. Independent verification is pending.

## Hypotheses, conventions, dependencies and reproducibility

Work first at k=1 with d=e_z. Write mu=cos(theta), s=(1-mu^2)^(1/2), and use P_l^m=(-1)^m(1-mu^2)^(m/2) d_mu^m P_l. The spherical Hankel function is h_l=j_l+i y_l. Let a and b be the first two positive roots of j_1, and gamma_R=j_1'(R) for R=a,b. Put q_0(r,mu,phi)=j_1(r)s exp(i phi) and p=exp(i r mu). Both balls are genuine smooth physical auxiliary obstacles with total field q_0 and zero scattered field for the same entire auxiliary incidence q_0. The outward normal is increasing r.

The finite computation in this proof is `certify_tail_core.py`, with actual output `TAIL_CORE_CERTIFICATE.json` and raw log `certify_tail_core.stdout.log`, in this same directory. It uses Python's standard-library Decimal directed rounding and Fraction exact rational arithmetic; no numerical library or external model. Run with the already installed interpreter:

```
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe results/c018_original/C018_NATIVE_LEAD_001/phase_002_complex_dipole/certify_tail_core.py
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

# Lemma: full smooth first-order insertion of the exact plane

## statement

For any fixed k>0 and d in S^2, choose an orthonormal coordinate frame with third vector d. Let a,b be the first two positive zeros of j_1 and put q_0(x)=j_1(k|x|)(x dot e_1+i x dot e_2)/|x|, with its regular entire extension at zero. On the spheres of radii a/k and b/k, there exist real C-infinity normal velocities v_a,v_b and a C-infinity Helmholtz field W on the exterior of the smaller sphere, smooth up to both spheres, such that W-[exp(i k x dot d)-q_0] satisfies the outgoing Sommerfeld radiation condition and

    W=-v_a partial_n q_0 on |x|=a/k,
    W=-v_b partial_n q_0 on |x|=b/k.

Both identities hold on the complete spheres, including the zeros of partial_n q_0. Thus the exact coefficient-one plane insertion direction p-q_0 satisfies the complete first-order moving-wall equations at this genuine auxiliary two-obstacle configuration.

## proof

Lemmas 1--4 prove the statement at k=1,d=e_z. If O has the chosen frame as columns, set y=k O^T x and W_phys(x)=W(y). The Laplacian scales by k^2, so the physical equation is (Delta_x+k^2)W_phys=0. The incident plane becomes exp(i y_3)=exp(i k x dot d), with coefficient exactly one. The auxiliary dipole is precisely the displayed q_0. The physical normal derivative is k times the scaled derivative, so set v_phys=v_scaled/k on each sphere. The wall identities follow. If S(y)=e^(i|y|)F(hat y)/|y|+O(|y|^-2), then S(kO^Tx)=e^(ik|x|)F(O^T hat x)/(k|x|)+O(|x|^-2). Thus radiation holds and the far-field normalization transforms by F_phys(hat x)=F(O^T hat x)/k.

## Scope limitations and first unproved physical implication

The theorem is a tangent construction for incidence q_0+t(p-q_0). It does not assert existence of second derivatives, a nonlinear family, continuation to t=1, or an original counterpair. The first unproved implication beyond this selected theorem is: this full first-order direction satisfies the full second-order moving-wall range conditions with smooth real accelerations and an outgoing second field. Original alternatives A and B remain unresolved. No part of the proof changes the original target or promotes this tangent to an obstacle counterexample.


# Lead derivation: the remaining full second-order range condition

Phase 002; RH_MODE=RETHLAS_ONLY; author derivation, not independently verified. Original alternatives A and B are UNRESOLVED. The first-order candidate and exact arithmetic source are FIRST_ORDER_PROOF.md and certify_tail_core.py. The reused support's independently derived equations and actual diagnostics are in support_second_order/RESULT.md and HIGH_TAIL_ANALYSIS.md. This file adds the full homogeneous classification, smooth solvability of the paired second-order sectors, and explicit source-density reconstruction. These are conditional only on the displayed finite interval certificate and its analytic tail estimates, not on agreement between authors.

All coordinates here are k=1,d=e_z, with the exact scaling back given in FIRST_ORDER_PROOF.md. Write s=sqrt(1-mu^2), zeta=s e^(i phi), q0=j1(r)zeta, R=a,b, gamma_R=j1'(R). The actual scalar q_R=partial_r q0(R)=gamma_R zeta is distinguished from the incident field q0.

## 1. Exact shell spectrum and the self-phase homogeneous freedom

The condition Im[h_l(b)/h_l(a)]=0 is equivalent to a nonzero radial solution of the degree-l Helmholtz equation vanishing at a,b: the determinant j_l(a)y_l(b)-y_l(a)j_l(b) vanishes. The Wronskian j_l y_l'-j_l' y_l=r^-2, obtained from the radial ODE and the elementary l=0 functions/recurrence, ensures independence.

With u=r times the radial solution, the one-dimensional operator is

    -u''+l(l+1)u/r^2=u, u(a)=u(b)=0.

The function u1=r j1(r) has no zero inside (a,b) and solves this at l=1. The ground-state identity, first for compactly supported test functions and then by the Dirichlet H1 limit, is

    integral (|v'|^2+(2/r^2-1)|v|^2) dr
       =integral u1^2 |(v/u1)'|^2 dr >=0.

Thus the lowest eigenvalue for l=1 is 1, with simple eigenspace span(u1). For l>=2 the quadratic form adds the strictly positive potential [l(l+1)-2]/r^2; it has no eigenvalue 1. For l=0 the Dirichlet eigenvalues are n^2 pi^2/(b-a)^2. The certified brackets give pi<b-a<2pi, so none equals 1. Hence I_l=Im(t_l) vanishes exactly at l=1.

For a homogeneous first-order self-phase (azimuth 1) field, its amplitude is real at each wall. Expanding its inner trace in P_l^1 gives I_l times a real coefficient equal to zero. Therefore this sector is exactly

    Z_lambda=lambda h1(r)/h1(a) zeta, lambda real.

Its velocities are constant on each sphere: xi_a=-lambda/gamma_a, xi_b=-lambda t1/gamma_b, where t1=a^2 gamma_a/(b^2 gamma_b) is real.

## 2. All other smooth homogeneous sectors vanish

A real velocity Fourier order n>=1 couples the field sectors 1-n=-m and 1+n=m+2, m=n-1. Express the lower signed sector in the basis P_l^m exp(-i m phi), using positive m for the associated Legendre convention. There is then no factorial normalization from negative-order Ferrers functions. The wall amplitudes are conjugate, and the lower one must lie in s^(m+2) C-infinity[-1,1], not merely s^m C-infinity. This is exactly the smoothness of the real velocity of order n at the critical poles.

Define K_m(s^m h)=s^(m+2)h''. Every function in s^(m+2) C-infinity has this form, unique modulo span(s^m,s^m mu). We have K_m P_l^m=P_l^(m+2) and the exact same-order connection

    K_m P_l^m=-(l-m)(l-m-1)P_l^m
       +2(m+1) sum_(m<=j<l, l-j even)(2j+1)P_j^m.               (H1)

One direct all-order proof is to differentiate the m=0 polynomial identity after dividing by (-1)^m s^m. The auxiliary identity

    mu d^(m+1)P_l=(l-m)d^mP_l+sum_(j<l,l-j even)(2j+1)d^mP_j

is the m-th derivative of the Legendre identity mu P_l'=lP_l+sum(2j+1)P_j. At each derivative step the diagonal changes from -(l-m)(l-m-1) to -(l-m-1)(l-m-2), and the lower coefficient increases from 2(m+1) to 2(m+2). This establishes (H1) by induction, with vanishing degrees m,m+1 treated as gauge.

The homogeneous parity-tail equation is precisely equation (2) of FIRST_ORDER_PROOF.md with

    c_(j,m)=(j-m)(j-m-1)/[(m+1)(2j+1)], j>=m,

and zero forcing. It has 0<=c_(j,m)<=c_(j,0). For j>=64 its unweighted offdiagonal row norm is at most

    10j epsilon_j+10(j+6)epsilon_(j+2)<40000 epsilon_64<4e-96.

This includes any coupling from a tail row to the core. For each m=0,...,63 the complete directed interval computation in certify_tail_core.py checks every finite pivot for rows m,...,63. It bounds the finite inverse in the factorially weighted norm and then in the unweighted norm using max(w_2,...,w_65)/min(w_2,...,w_65). The actual maximum unweighted preconditioned core/tail perturbation is less than 1e-78. For m>=64 there is no finite core, and the displayed tail bound applies directly. Thus the normalized operator is invertible on bounded parity-tail sequences for every fixed m.

Smooth amplitudes give rapidly decaying fixed-m coefficients, hence bounded parity tails. The homogeneous solution is zero. The two antiderivative gauge degrees produce zero upper amplitude and consequently zero lower physical amplitude; they do not give extra velocities. Fourier decomposition of any smooth real velocity is legitimate and yields this conclusion separately for every n. Together with Section 1, the entire smooth affine family of first-order solutions is W*+Z_lambda, lambda real, where W* is the constructed representative. This uses no finite cutoff on allowable azimuthal orders.

## 3. Exact second-order equations and the one self-phase sequence

Let the boundary graphs and fields have jets

    r_R(t)=R+t v_R+0.5t^2 eta_R+o(t^2),
    U_t=q0+tW+0.5t^2 V+o(t^2),

with v_R,eta_R real and smooth, and incident path q0+t(p-q0). The second field V has zero incident part and must be outgoing. Direct differentiation gives

    V_R+2v_R W_r(R)+eta_R q_R-(2/R)v_R^2 q_R=0.               (C2)

For W*=-q0+A+B exp(2i phi), let f_R=A_R=conjugate(B_R)=s^2 g_R. The -q0 term in W_r can be absorbed into the real acceleration. The resulting forcing H=-2v(A'+B'e^(2i phi)) has only sectors -1,1,3:

    H_-1=2 f A'/(gamma s),
    H_1=2(conjugate(f)A'+fB')/(gamma s),
    H_3=2 conjugate(f)B'/(gamma s).                            (C3)

Set h_R=Im H_(R,1)=sum_(l>=1) h_(R,l)P_l^1. The exact coefficients are

    h_(R,l)=-(2l+1)/[2l(l+1)] integral_-1^1
              (1-mu^2)P_l'(mu) [h_R(mu)/s] dmu.              (C4)

Writing the inner self trace of V as sum (x_l+i h_(a,l))P_l^1, x_l real, outgoing propagation imposes

    I_l x_l=R_l:=h_(b,l)-Re(t_l)h_(a,l).                      (C5)

At l=1 the row vanishes exactly. Indeed Q_R=Im integral(conjugate(f_R)A'_R+f_R B'_R)dmu satisfies b^2 Q_b=a^2 Q_a by the imaginary part of the shell Green identity. Since h_(R,1)=-3Q_R/(2 gamma_R) and t1=a^2gamma_a/(b^2gamma_b), R_1=0. The support gives the same identity for arbitrary homogeneous first-order additions by using integral over the whole sphere of Im(conjugate(W)W_r).

At every l>=2 we therefore have the uniquely forced coefficient x_l=R_l/I_l. Smoothness is equivalent to rapid decay of this complete sequence (with the polynomial associated-Legendre normalization understood). A single enormous coefficient does not contradict smoothness.

The only homogeneous first-order freedom Z_lambda cannot change these higher self rows. Cross terms between Z_lambda (sector 1) and W* (sectors 0,1,2) in the quadratic forcing have sectors 0,2 or a phase-parallel real term. Its square has self-sector amplitude proportional to s, which is degree 1 only. Thus every lambda has exactly the same sequence x_l for l>=2.

## 4. The paired second-order equations are smoothly solvable

This subsection supplies an existence argument, not an inference from finite rows. Let

    C_R=H_(R,3)-conjugate(H_(R,-1))
       =2conjugate(f_R)[B'_R-conjugate(A'_R)]/(gamma_R s).

Choose e=V_(a,3) in s^3 C-infinity. Then the lower trace is z=V_(a,-1)=conjugate(e-C_a), and both complete wall realness conditions are equivalent to

    (T3-conjugate(T1))e=C_b-conjugate(T1)C_a.                  (C6)

Writing e=K_1 G and using (H1) yields the same normalized parity-tail operator already certified in Section 2 for m=1, with forcing obtained by projection of the right side divided by 4(2j+1), followed by differencing and division by its nonzero diagonal.

The forcing belongs to its bounded-sequence space. Here is also the decay argument needed for smooth physical reconstruction. The first-order certificate gives factorial coefficient bounds. For any fixed derivative, dividing off the explicit s^m factors leaves an entire function of mu with bound C(1+|mu|)^p exp(A|mu|) for finite C,p,A. This follows by the explicit Legendre polynomial coefficients and the factorial series, not by presuming analyticity of arbitrary obstacles. Products, angular derivatives, and the fixed-radius outgoing normal derivative preserve some finite exponential-type bound. Therefore C_R/s has such a bound.

Its fixed-order associated-Legendre coefficients decay at most C A_1^j/j! times a polynomial in j. To verify this assertion directly, use a Taylor polynomial of degree j-2 for C_R/s. The Cauchy coefficient estimate on circles of radius proportional to j bounds the uniform Taylor remainder on [-1,1] by C A_2^j/j!. Its projection against P_j' is unchanged by this polynomial, by associated-Legendre orthogonality. The norm factors are polynomial in j. The operator conjugate(T1) only adds fixed exponential and polynomial factors. Differencing and division by a diagonal of modulus at least rho^(j+1)/20 retain a factorial upper bound.

Invertibility in the unweighted bounded-sequence space follows from Section 2. If H is the resulting bounded solution, the individual tail rows give

    |H_(j+2)| <= |normalized forcing_j|
                 +[10j epsilon_j+10(j+6)epsilon_(j+2)]||H||.

The second summand decays faster than a single factorial. Thus H itself has a factorial upper bound with some finite exponential base. This proves smoothness of G,e,z, and convergence of their outgoing fields on r>=a exactly as in Lemma 4 of FIRST_ORDER_PROOF.md. Equation (C6) gives the full outer trace. Moreover e-H_3 lies in s^3 C-infinity, so z-H_-1 does too, by conjugation. This enforces the extra critical-pole jets rather than discarding them.

Consequently the paired sectors supply no additional missing range condition. For lambda!=0 the extra sectors 0,2 obey the same argument with m=0 and entire forcing. The self degree-one row remains the exact flux identity. For lambda=0 no such extra sectors are needed.

Subject to the explicit certificate, the complete second-order boundary/outgoing problem is therefore equivalent to rapid decay of the single exact sequence (R_l/I_l)_(l>=2). If that sequence is rapidly decaying, the self outgoing field and the paired fields reconstruct V. The quotient (V-H)/(gamma zeta) is real and smooth on both full spheres, defining the required real eta after restoring the absorbed terms. If it is not, no member of the entire first-order affine family can extend to these second-order jets along the specified incident path.

## 5. Interior source reproduction and far-field equations are retained

This is a direct calculation to avoid confusing boundary phase compatibility with the full physical source system. Let m_R(t,omega) be the material normal flux times the area Jacobian relative to the fixed radius-R sphere. Its base value is q_R. Denote rho_R=m_R'(0), sigma_R=m_R''(0); these density jets are not the velocity v_R.

For the radial graph above, the area Jacobian satisfies

    J'=2v/R,
    J''=2eta/R+2v^2/R^2+|grad_S v|^2/R^2.

Differentiating the normal and the gradient, using U0=0 and W=-v q on the sphere, gives

    q_normal'=W_r+v U0_rr,
    q_normal''=V_r+2v W_rr+eta U0_rr+v^2 U0_rrr
                   +q |grad_S v|^2/R^2.

The last term includes the normal's second derivative and twice the normal/gradient cross term; retaining only one gives the wrong sign. The radial Helmholtz equation gives U0_rr=-2q/R and

    U0_rrr=6q/R^2-q-Delta_S q/R^2.

Multiplying by J and collecting terms yields

    rho_R=W_r(R),
    sigma_R=V_r(R)+(1+Delta_Gamma)(v_R^2 q_R),                 (S1)

where Delta_Gamma=R^-2 Delta_S. For the second identity use W_rr+2W_r/R=-W-Delta_Gamma W and W=-vq; the product terms combine as Delta_S(v^2q). The eta terms cancel exactly. No actual nonlinear family is assumed by this algebra: these are the density jets dictated by a putative jet solution.

Let Phi(x,y)=e^(i|x-y|)/(4pi|x-y|), S density be its single layer, and D density its derivative in the outward y-normal, all on the radius-R sphere. The first interior reproduction equation is

    S rho+D(vq)=p-q0 throughout the ball.

It follows from S W_r-D W_R=p-q0 for the outgoing-plus-incident W. The second reproduction equation, with zero incident second derivative, is

    S sigma+D(2v rho+eta q)+ integral partial_(n_y)^2 Phi v^2q dS=0
       throughout the ball.                                 (S2)

Indeed, self-adjointness of Delta_Gamma and

    (Delta_Gamma,y+1)Phi+partial_(n_y)^2Phi+(2/R)partial_(n_y)Phi=0

away from x=y reduce the left side, after (S1), to

    S V_r+D[2v W_r+eta q-(2/R)v^2q]=S V_r-D V_R,

which vanishes in the whole ball for an outgoing V. Green's identity for the outgoing field also proves the equalities without requiring it to be regular inside the ball. Thus interior singularities of the reconstructed outgoing field are handled by the representation; an interior regularity assumption has not been inserted.

Outside the sphere the same expression S V_r-D V_R=-V. For either sphere it is the same common outgoing field. Taking its full far field gives the second derivative identity for all observation directions:

    integral e^(-i hatx dot y)
       [sigma-i(hatx dot n)(2v rho+eta q)-(hatx dot n)^2 v^2q]dS,

with the same common normalization. The analogous first expression is integral e^(-i hatx dot y)[rho-i(hatx dot n)vq]dS. Therefore a smooth solution of the remaining self sequence, together with the reconstructed paired fields, would supply BOTH full C2 interior reproduction equations and the complete far-field equality of second derivatives. It would still only give matching jets, not an exact nonlinear path or endpoint.

## 6. Nonlinear tests, failures and admissible repairs

The support's actual Decimal computations show rapidly increasing forced x_l through l=48, stable between cutoffs 64 and 80. These are diagnostics, not a proof of failure: the complete nonlinear omitted tail was not enclosed in those runs. A new bounded support task now attempts a directed-interval enclosure of an individual higher row using the lead's exact first-order tail certificate.

A rigorous necessary class is already visible. The fixed-argument expansions derived from the displayed Bessel series give

    I_l = a(ab)^l/[(2l-1)!!(2l+1)!!] [1+O(1/l)].              (N1)

If x_l is rapidly decreasing, then E(mu)=-sum_(l>=2) R_l P_l'(mu) extends to an entire function of order at most 1/2. Explicit Legendre coefficient bounds and (N1) bound it by a polynomial times sum [C(1+|mu|)]^l/(l!)^2, hence by a polynomial times exp(C sqrt(1+|mu|)). A lower bound showing order greater than 1/2 for this exact E would exclude the second derivative. Such a lower bound is not proved.

The tempting inference from first-order exponential type to nonzero nonlinear type fails. Products with opposite phases can cancel: e^(iLmu)e^(-iLmu)=1, and choosing A'=c f, B'=c conjugate(f), c real, makes the imaginary self forcing identically zero. This is an algebraic hostile test of that inference, not a physical replacement field. Actual Helmholtz Dirichlet-to-Neumann symbols must be retained in a valid lower bound.

Two exact product identities preserve those symbols. Define M=B-conjugate(A) and Z=Im(AB)/s^2. Both vanish on a,b, and

    L0 M=4B/(r^2 s^2),
    h_R=(2s/gamma_R)Im(g_R M'_R)=(2s/gamma_R)Z'_R,

where L0=partial_r^2+2partial_r/r+r^-2 partial_mu[(1-mu^2)partial_mu]+1. They reveal why ordinary positive energy is insufficient: the quantity is an imaginary cross product of variable complex phases. No sign follows from the zero walls.

Scalar reparametrization cannot repair the higher self rows. For q_t=q0+alpha(t)(p-q0), alpha'(0)=1, the second incident part is alpha''(0)(p-q0). Subtract alpha''(0)W from the second field and alpha''(0)v from acceleration. This returns exactly (C2), so the same sequence remains. More generally a second incident derivative in the real span of q0 and p only adds their known first-order response and a phase-parallel q0 mode, leaving the higher self obstruction unchanged. Allowing unrestricted new entire incidence at second order changes the range problem, but no mechanism has been established to remove that additional incidence at a pure-plane endpoint. It is not a completed repair.

## First unproved implication and reproducibility

The first open arrow for this exact physical continuation is:

    the exact nonlinear sequence (R_l/I_l)_(l>=2) is rapidly decreasing,
    or it fails rapid decay along a rigorously controlled infinite subsequence.

Everything after a positive answer would still require a nonlinear existence theorem and continuation to pure p. A negative answer would exclude this dipole-based C2 route only, not the original arbitrary smooth obstacle class. Reproduce the first-order interval bounds with certify_tail_core.py and the finite nonlinear diagnostics with the retained support scripts. The formula derivations above are independently reproducible by the displayed angular identities, radial ODE, and Green identities. Actual native searches for the second shape-density identity yielded no result used as a premise; the complete search output is saved in memory.


# Nonlinear interval magnitude: complete enclosure derivation

Terminal verdict: CERTIFIED_NUMERIC.

This complete enclosure proof uses the corrected v2 first-order interval source and JSON. The v1 inputs and nonlinear outputs are preserved in nonlinear_v1 and superseded by the actual successful run NONLINEAR_INTERVAL_ATTEMPT4.log. RH_MODE=RETHLAS_ONLY; backend identity UNVERIFIED. No verifier call.

## Statement to certify and hypotheses

Set k=1, q_t=q0+t(p-q0), q0=j1(r)s exp(i phi), and p=exp(i r mu). Let a,b be the first two j1 roots. Let W=-q0+A+B exp(2i phi) be the exact first-order representative from the parent range certificate. At the walls A=f_R=s²g_R and B=conjugate(f_R).

Assume a C2 physical zero-wall continuation with

U_t=q0+tW+(t²/2)V+o(t²),
r_a(t,omega)=a+t rho_a(omega)+(t²/2)eta_a(omega)+o(t²),

where rho_a,eta_a are real smooth. V has zero incident part and is outgoing. Let x_l be the real coefficient of P_l^1 in V's m=1 inner trace. The certified quantitative conclusion is x_20>7e14 and ||eta_a||_infinity>7e13. These are finite magnitude bounds; they do not exclude a smooth second derivative.

The conclusions are unchanged by any real radial homogeneous first-order selfmode. Applying them to all possible first-order representatives requires the parent's separate complete homogeneous-kernel classification.

## Input and arithmetic boundary

The parent first-order source, JSON, and complete first-order proof are copied into nonlinear_sources. SHA256 hashes are recorded in the output. The code imports only the definition/root prefix of the owned source; it neither reruns nor overwrites the copied input certificate.

The input has exact interval enclosures for H_2,...,H_65 and the uniform bound |H_l|_1<=T w_l for l>=66, w_l=16^l/l!, with T approximately 1e-12. These are whole-sequence enclosures, not finite zero-tail approximations. The first-order fields satisfy the complete range relation and retain the coefficient-one plane.

Every arithmetic operation in the nonlinear calculation is an interval operation in R/C with outward Decimal rounding at 110 digits. No composite expression is certified merely by running its final result in an upward context. Polynomial integrals are evaluated termwise using exactly zero for odd powers and 2/(n+1) for even powers; all rational factors are interval enclosed.

## Exact retained fields

Put G_l=H_l-H_(l+2) for l>=2 and G_0=G_1=0. The gauge values H_0=H_2,H_1=H_3 give

f_l=conjugate[-l(l-1)(H_l-H_(l+2))+2(2l+1)H_(l+2)].

Retain l=0,...,63, using all needed H enclosures through H_65. At R=a,b,

g_R=sum_(l>=2) conjugate[G_l h_l(R)/h_l(a)] P_l'',
A'_R=sum_(l>=0)[a_l j_l'(R)+(f_l-a_l j_l(a))h_l'(R)/h_l(a)]P_l,
B'_R=s² sum_(l>=2)G_l h_l'(R)/h_l(a)P_l'',

where a_l=(2l+1)i^l. The exact full outer range relation justifies g_b=conjugate(B_b)/s²; the computation does not impose equality on arbitrary truncated traces.

Use h_l'=l h_l/R-h_(l+1), the analogous j identity, and gamma_R=j1'(R)=j0(R). These are the same spherical-Bessel conventions as the input proof.

## All-order omitted tails

Set K=64. Increase T to include the certified |H_64|_1/w_64 and |H_65|_1/w_65 if needed. Then for l>=K,

|G_l|_1<=2T w_l,
|f_l|_1<=4l²T w_l.

These follow from w_(l+2)<=w_l and the exact coefficient identities.

On real mu in [-1,1],

|P_l|<=1, |P_l'|<=l(l+1)/2,
|P_l''|<=d_l=(l-1)l(l+1)(l+2)/8<=l^4.

The first inequality follows from the elementary integral representation with integrand (mu+i sqrt(1-mu²)cos(theta))^l. The positive-coefficient derivative expansion P_l'=sum_(j<l,opposite parity)(2j+1)P_j and its derivative give the next two bounds by evaluation at 1.

For l>=64 the parent analytic tail proof gives

eta(2l-1)!!R^(-l-1)<=-y_l(R)<=U(2l-1)!!R^(-l-1),
0<j_l(R)/[-y_l(R)]<1,

where eta=99/100, U=8/5, and 0<R<=8. With 4<a<=R<=b<8 this implies

|h_l(R)/h_l(a)|_1<7,
|h_l'(R)/h_l(a)|_1
 <=(4U/eta)(a/R)^(l+1)(3l+1)/R<=5l.

At R=a the first ratio is exactly one. The derivative estimate follows from the l,l+1 recurrence; its last inequality uses 160(3l+1)<495l for l>=64.

The exact plane tails obey

j_l(R)<=4^l/l!,
|j_l'(R)|<=l4^l/l!.

Hence the combined omitted incident derivative and its outgoing subtraction in A' are bounded by 18 sum_(l>=K) l²4^l/l!.

The ratios of l^p w_l, p<=5, are at most

[16/(K+1)] [(K+1)/K]^5 <1/3.

The ratio of l²4^l/l! is also below 1/3. The script checks these statements with exact fractions and then sums complete geometric majorants. Consequently valid sup-norm bounds are

epsilon_g(a)=3T w_K K^4,
epsilon_g(b)=7epsilon_g(a),
epsilon_B=15T w_K K^5,
epsilon_A=30T w_K K^3+27K²4^K/K!.

These include every omitted mode and the entire plane. No terminal truncation assumption remains.

## Exact nonlinear enclosure and self rows

Let n_g,n_A,n_B bound the retained sup norms by summing coefficient L1 norms against 1 or d_l. Set

e_R=(2/gamma_R)[conjugate(g_R)A'_R+g_RB'_R],
h_R=s Im(e_R).

The nonlinear remainder is bounded by

epsilon_e=(2/|gamma_R|)[
 epsilon_g(n_A+n_B)+n_g(epsilon_A+epsilon_B)
 +epsilon_g(epsilon_A+epsilon_B)].

This includes the tail-times-tail product. The retained polynomial projection is enclosed by interval arithmetic:

h_R,l=-(2l+1)/[2l(l+1)] integral_-1^1 s²P_l' Im(e_R)dmu.

The projection norm is at most (2l+1)/2; the code safely uses the weaker (2l+1)epsilon_e. Thus each exact full h_R,l lies in the retained integral interval plus this symmetric remainder interval.

Finally,

I_l x_l=R_l=h_b,l-Re(t_l)h_a,l,
t_l=h_l(b)/h_l(a), I_l=Im(t_l).

Interval division is used only if I_l excludes zero. The actual v2 run passes the transparent assertions R_20 in (0.0018,0.002), x_20 in (7e14,7.3e14). More precisely the certified output implies

7.15026514982680e14 < x_20 < 7.15027648713523e14,
5.34764817061848e19 < x_24 < 5.34896896950108e19.

R_20 is enclosed between 0.0018819379485914326... and 0.0018819409325522368..., while I_20 is approximately 2.6319834427916518933e-18 with strict positive interval endpoints.

## Geometric acceleration consequence

The reduced second-order equation is

V-H=-gamma_a s exp(i phi)tau,
tau=eta_a-2rho_a²/a-2rho_a,
H=-2rho_a(A'_a+B'_a exp(2i phi)).

Write subscript 0 for azimuthal average. The real m=1 coefficient equation gives

(s eta_0)_l=(Re H_1,l-x_l)/gamma_a
 +(2/a)(s(rho_a²)_0)_l+2(s rho_0)_l.

For the selected first variation rho_0=0 and
(rho_a²)_0=2s²|g_a|²/gamma_a².

For any real smooth q(mu), |(s q)_l|<=(2l+1)||q||_infinity. If G,A,B are the full sup bounds on g_a,A'_a,B'_a, set

M_H=(2/|gamma_a|)G(A+B),
Hcap=41M_H,
Qcap=(4/a)41G²/|gamma_a|².

Then

|(s eta_0)_20| >= [x_20_lower-Hcap]/|gamma_a|-Qcap,

and ||eta_a||_infinity is at least this quantity divided by 41. The actual v2 calculation produces a lower bound above 8.011e13; the final safe claim is 7e13. For the original fixed k, with the same incidence parameter t, the physical geometric acceleration bound is 7e13/k.

Adding a real radial homogeneous first-order selfmode changes rho by a constant. Its linear cross terms in H occupy m=0,2; its quadratic self term is m=1 with degree 1. The added terms in (rho²)_0 and rho_0 are constant, so multiplication by s again contributes only degree 1. Thus degree 20 is unchanged. This argument retains that homogeneous freedom rather than silently setting it to zero.

## Limits and reproducibility

Run the installed interpreter on NONLINEAR_INTERVAL_CERT.py. All inputs are owned copies. The long Windows paths use an extended absolute prefix.

The first run failed on long-path lookup and its rejected source is retained. Two corrected v1 runs exited 0, with field-only and geometric outputs and raw logs retained. The parent then identified an input-certificate outward-rounding defect in a composite expression for the tiny core-correction bound. The old inputs and output are preserved in nonlinear_v1. The corrected v2 input was inspected, copied, and actually rerun through the nonlinear calculation, exiting 0 with every assertion passing. NONLINEAR_INTERVAL_ATTEMPT4.log is the final actual raw stdout; NONLINEAR_INTERVAL_OUTPUT.json is the final structured output. The source and JSON input SHA256 hashes are respectively 7a6041c5df57e562d94d496152a218830b49e718c15b20c0d3c218ac046364bc and 91976aaa0a6d21327488226f586e3d867d52f774ce8ba65a414dc849e302a046. Every new composite enclosure in the nonlinear code uses full R interval arithmetic. No precision, truncation index, package, or runtime change was necessary.

The first missing arrow for nonexistence remains an exact infinite-sequence failure of rapid decay. A finite forced magnitude does not supply it. No original theorem, original counterpair, or nonlinear continuation is claimed.



# Appendix: Complete corrected first-order certificate source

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
homogeneous=[]
weight_ratio=up(lambda:max(z.hi for z in w[2:J+2])/min(z.lo for z in w[2:J+2]))
for m in range(J):
    cc=lambda j:rat(F((j-m)*(j-m-1),(m+1)*(2*j+1)))
    ell={};uu={};Cu=D(0)
    for j in range(m,J):
        dd=t[j+2]-t[j].conj()+I*cc(j)*C(t[j].im)+I*cc(j+2)*C(t[j+2].im)
        dd.inv()
        ell[j]=(-I*cc(j)*C(t[j].im)/dd)*C(w[j]/w[j+2])
        u0=-I*(2+cc(j+2))*C(t[j+2].im)/dd
        uu[j]=u0*C(w[j+4]/w[j+2])
        if j>=J-2:Cu=max(Cu,u0.norm())
    Mw=D(0);invp=[]
    for first in (m,m+1):
        rows=list(range(first,J,2));cp=[];ybounds=[]
        for n,j in enumerate(rows):
            pivot=C(1) if n==0 else C(1)-ell[j]*cp[-1]
            ip=pivot.inv();invp.append(ip.norm())
            cp.append(uu[j]*ip if n+1<len(rows) else C())
            ybounds.append(ip.norm() if n==0 else up(lambda:(1+ell[j].norm()*ybounds[-1])*ip.norm()))
        xn=D(0)
        for n in range(len(rows)-1,-1,-1):
            xn=up(lambda:ybounds[n]+cp[n].norm()*xn);Mw=max(Mw,xn)
    Mu=up(lambda:Mw*weight_ratio)
    neumann=max(up(lambda:Mu*Cu),qD)
    assert neumann<D('0.01')
    homogeneous.append({'lower_order_m':m,'core_rows':J-m,'all_pivots_exclude_zero':True,
                        'max_inverse_pivot_l1':str(max(invp)),'weighted_core_inverse_bound':str(Mw),
                        'unweighted_core_inverse_bound':str(Mu),'unweighted_core_to_tail_bound':str(Cu),
                        'unweighted_block_perturbation_bound':str(neumann)})
assert inv_norm<D(20324) and Cnorm<D('7e-103') and Lnorm<D('5e-100')
assert qD<D('4e-96') and block_delta<D('4e-96')
assert max(D(z['unweighted_block_perturbation_bound']) for z in homogeneous)<D('1e-78')
report={"scope":"Finite core interval inverse plus complete analytic weighted-tail certificate; original target not solved",
        "precision":getcontext().prec,"J":J,"weight":"w_l=16^l/l!",
        "a":ar,"b":br,"root_definition":"first two roots of sin(x)-x cos(x), in (pi,3pi/2),(2pi,5pi/2)",
        "all_core_pivots_exclude_zero":True,"core_inverse_l1_bound":str(inv_norm),
        "core_to_tail_norm":str(Cnorm),"tail_to_core_norm":str(Lnorm),
        "tail_row_norm_upper":str(qD),"preconditioned_perturbation_norm_upper":str(block_delta),
        "weighted_tail_solution_bound":str(xtail),"weighted_core_correction_bound":str(core_error),
        "Y_relative_remainder_exact":str(deltaY),"epsilon_J_exact":str(eps),
        "Re_t_ratio_upper_exact":str(Re_ratio),"tail_source_bound":str(Btail),
        "H2_through_H65_enclosures":[{"index":j+2,"enclosure":z.ser()} for j,z in enumerate(core_exact)],
        "pivots":pivots,"homogeneous_sectors_m_0_through_63":homogeneous,
        "max_homogeneous_block_perturbation":str(max(D(z['unweighted_block_perturbation_bound']) for z in homogeneous)),
        "all_assertions_passed":True}
(BASE/"TAIL_CORE_CERTIFICATE.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
short={k:report[k] for k in ["scope","precision","J","all_core_pivots_exclude_zero","core_inverse_l1_bound",
"core_to_tail_norm","tail_to_core_norm","tail_row_norm_upper","preconditioned_perturbation_norm_upper",
"weighted_tail_solution_bound","weighted_core_correction_bound","max_homogeneous_block_perturbation","all_assertions_passed"]}
print(json.dumps(short,indent=2))

```


# Appendix: Complete nonlinear interval certificate source

```python
"""Directed-interval nonlinear self-row certificate with full infinite tails.
Uses frozen owned source and JSON from lead's exact first-order certificate.
No verifier, runtime modification, external read, or model call.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import json, hashlib, time
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import factorial
BASE=Path('\\\\?\\'+str(Path(__file__).resolve().parent))
source=BASE/'nonlinear_sources/certify_tail_core.py'
ns={'__file__':str(source),'__name__':'owned_interval_kernel'}
# Only definitions and isolated roots: do not rerun or overwrite copied certificate.
exec(compile(source.read_text(encoding='utf-8').split('\nJ=64\n')[0],str(source),'exec'),ns)
R,C,I,rat,up= [ns[k] for k in ['R','C','I','rat','up']]
getcontext().prec=110
data=json.loads((BASE/'nonlinear_sources/TAIL_CORE_CERTIFICATE.json').read_text())
assert data['J']==64 and data['all_assertions_passed']
a=R(*data['a']['bracket']); b=R(*data['b']['bracket'])
# Check source-isolated intervals overlap and certify common unique roots.
assert a.lo<=ns['a'].hi and ns['a'].lo<=a.hi
assert b.lo<=ns['b'].hi and ns['b'].lo<=b.hi
K=64; N=K-1
ja,ya=ns['jy'](a,K+2); jb,yb=ns['jy'](b,K+2)
ha=[C(j,y) for j,y in zip(ja,ya)]; hb=[C(j,y) for j,y in zip(jb,yb)]
ts=[v/u for u,v in zip(ha,hb)]
ts[1]=C(yb[1]/ya[1])
H={z['index']:C(R(*z['enclosure']['re']),R(*z['enclosure']['im']))
   for z in data['H2_through_H65_enclosures']}
H[0]=H[2]; H[1]=H[3]
G=[C(),C()]+[H[l]-H[l+2] for l in range(2,N+1)]
f=[(-l*(l-1)*(H[l]-H[l+2])+2*(2*l+1)*H[l+2]).conj() for l in range(N+1)]
w=lambda l:F(16**l,factorial(l))
tail=D(data['weighted_tail_solution_bound'])
tail=max(tail,(R(H[64].norm())/rat(w(64))).hi,(R(H[65].norm())/rat(w(65))).hi)
# Every l>=64: |H_l|_1<=tail*w_l, |G_l|_1<=2tail*w_l, |f_l|_1<=4l²tail*w_l.
assert F(16,K+1)*F(K+1,K)**5<F(1,3)
assert F(4,K+1)*F(K+1,K)**2<F(1,3)
def padd(a,b):
    v=[C() for _ in range(max(len(a),len(b)))]
    for k,x in enumerate(a):v[k]=v[k]+x
    for k,x in enumerate(b):v[k]=v[k]+x
    return v
def pscale(a,x):return [z*x for z in a]
def pmul(a,b):
    v=[C() for _ in range(len(a)+len(b)-1)]
    for j,x in enumerate(a):
        for k,y in enumerate(b):v[j+k]=v[j+k]+x*y
    return v
def diff(a):return [a[j]*j for j in range(1,len(a))] or [C()]
def conjugate(a):return [z.conj() for z in a]
def integ(a):return sum((z*2/(j+1) for j,z in enumerate(a) if j%2==0),C())
def combine(co,polys):
    result=[C()]
    for z,p in zip(co,polys):result=padd(result,pscale(p,z))
    return result
def legendre(n):
    p=[[C(1)],[C(),C(1)]]
    for l in range(1,n):
        p.append(pscale(padd(pscale([C()]+p[-1],2*l+1),pscale(p[-2],-l)),C(1)/(l+1)))
    return p
P=legendre(N); dd=[diff(diff(p)) for p in P]; S2=[C(1),C(),C(-1)]
d2=lambda l: l*(l-1)*(l+1)*(l+2)//8
phase=[C(1),I,C(-1),-I]
incident=[phase[l%4]*(2*l+1) for l in range(N+1)]
scat=[(f[l]-incident[l]*ja[l])/ha[l] for l in range(N+1)]
rows=[16,20,24]
walls=[]
for radius,jr,hr,mult in [(a,ja,ha,R(1)),(b,jb,hb,R(7))]:
    hp=[hr[l]*l/radius-hr[l+1] for l in range(N+1)]
    jp=[jr[l]*l/radius-jr[l+1] for l in range(N+1)]
    ac=[incident[l]*jp[l]+scat[l]*hp[l] for l in range(N+1)]
    bc=[G[l]*hp[l]/ha[l] for l in range(N+1)]
    gc=[(G[l]*hr[l]/ha[l]).conj() for l in range(N+1)]
    ap=combine(ac,P); bp=pmul(S2,combine(bc,dd)); gp=combine(gc,dd)
    gamma=jr[0] # j1'=j0 at a zero of j1
    gamma_abs=R(min(abs(gamma.lo),abs(gamma.hi)))
    assert gamma.lo>0 or gamma.hi<0
    e=pscale(padd(pmul(conjugate(gp),ap),pmul(gp,bp)),C(2)/C(gamma))
    e=[C(z.im) for z in e]
    # Rigorous sup norms from |P_l|<=1 and |P_l''|<=d2(l).
    ng=sum((R(z.norm())*d2(l) for l,z in enumerate(gc)),R(0)).hi
    na=sum((R(z.norm()) for z in ac),R(0)).hi
    nb=sum((R(z.norm())*d2(l) for l,z in enumerate(bc)),R(0)).hi
    eg=(R(3)*R(tail)*rat(w(K))*K**4*mult).hi
    eb=(R(15)*R(tail)*rat(w(K))*K**5).hi
    ea=(R(30)*R(tail)*rat(w(K))*K**3+R(27)*rat(F(4**K,factorial(K)))*K**2).hi
    ee=(R(2)/gamma_abs*(R(eg)*(R(na)+R(nb))+R(ng)*(R(ea)+R(eb))+R(eg)*(R(ea)+R(eb)))).hi
    hc={}
    for l in rows:
        integral=integ(pmul(pmul(S2,diff(P[l])),e))
        core=integral.re*rat(F(-(2*l+1),2*l*(l+1)))
        err=(R(2*l+1)*R(ee)).hi # safe projection norm bound
        hc[l]=core+R(-err,err)
    walls.append({'h':hc,'core_sup_norms':{'g':str(ng),'A_radial':str(na),'B_radial':str(nb)},
                  'complete_tail_sup_bounds':{'g':str(eg),'A_radial_including_full_plane':str(ea),
                                             'B_radial':str(eb),'self_forcing_e':str(ee)}})
result=[]
for l in rows:
    residual=walls[1]['h'][l]-ts[l].re*walls[0]['h'][l]
    real_inner=residual/ts[l].im
    result.append({'ell':l,'I_l':ts[l].im.ser(),'R_l':residual.ser(),
                   'required_real_inner_coefficient':real_inner.ser()})
    if l==20:
        assert real_inner.lo>D('7e14') and real_inner.hi<D('7.3e14')
        assert residual.lo>D('0.0018') and residual.hi<D('0.002')
        x20_lower=real_inner.lo
# The l=20 real azimuthal-average geometric acceleration also cannot be small.
# Adding the allowable radial first-order homogeneous selfmode changes only
# degree 1 in this azimuthal-average acceleration equation.
inner=walls[0]
full_g=R(inner['core_sup_norms']['g'])+R(inner['complete_tail_sup_bounds']['g'])
full_A=R(inner['core_sup_norms']['A_radial'])+R(inner['complete_tail_sup_bounds']['A_radial_including_full_plane'])
full_B=R(inner['core_sup_norms']['B_radial'])+R(inner['complete_tail_sup_bounds']['B_radial'])
ga=ja[0]
ga_abs=R(min(abs(ga.lo),abs(ga.hi)),max(abs(ga.lo),abs(ga.hi)))
forcing_e_sup=(R(2)/ga_abs*full_g*(full_A+full_B)).hi
forcing_coeff_cap=(R(41)*forcing_e_sup).hi
geometric_square_cap=(R(4)/a*41*full_g*full_g/(ga_abs*ga_abs)).hi
eta20_lower=((R(x20_lower)-R(forcing_coeff_cap))/ga_abs-R(geometric_square_cap)).lo
eta_sup_lower=(R(eta20_lower)/41).lo
assert eta_sup_lower>D('7e13')
geometry={'azimuthal_average_s_eta_degree20_absolute_lower':str(eta20_lower),
          'dimensionless_inner_geometric_acceleration_sup_lower':str(eta_sup_lower),
          'safe_published_lower':'7e13',
          'scope':'Selected first-order representative plus arbitrary real radial homogeneous selfmode; all other directions require parent kernel certificate',
          'full_reduced_self_forcing_e_sup_cap':str(forcing_e_sup),
          'degree20_reduced_H_real_coefficient_cap':str(forcing_coeff_cap),
          'degree20_geometric_square_correction_cap':str(geometric_square_cap)}
out={'verdict':'CERTIFIED_NUMERIC','scope':'Conditional on copied complete first-order certificate; exact nonlinear rows with full plane and infinite tails. Finite magnitude only, not infinite no-range.',
     'precision':getcontext().prec,'retained_modes_through':N,'tail_H_weight_constant':str(tail),
     'inputs_sha256':{str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [
         source,BASE/'nonlinear_sources/TAIL_CORE_CERTIFICATE.json',BASE/'nonlinear_sources/FIRST_ORDER_PROOF.md']},
     'walls':[{k:v for k,v in row.items() if k!='h'} for row in walls],
     'rows':result,'geometric_acceleration':geometry,'all_assertions_passed':True,'original_problem_solved':False}
(BASE/'NONLINEAR_INTERVAL_OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))

```

# Appendix: actual first-order certificate fields

The arrays of individual pivots/coefficients/sectors are omitted here, but are fully generated by the complete source. Full JSON SHA256: 91976aaa0a6d21327488226f586e3d867d52f774ce8ba65a414dc849e302a046.

```json
{
  "scope": "Finite core interval inverse plus complete analytic weighted-tail certificate; original target not solved",
  "precision": 110,
  "J": 64,
  "weight": "w_l=16^l/l!",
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
  "root_definition": "first two roots of sin(x)-x cos(x), in (pi,3pi/2),(2pi,5pi/2)",
  "all_core_pivots_exclude_zero": true,
  "core_inverse_l1_bound": "20323.503481850152941088035726390523170813076301267735351044457990142013367881389433615322733880016016077587383",
  "core_to_tail_norm": "6.2827967435904836294060189009475094239263146573107893628116434981347190370253853568195866914835688615515220989E-103",
  "tail_to_core_norm": "4.9272705994499725477285507444965155598112815816844184709961787986831385088687512794419066491373569743951772432E-100",
  "tail_row_norm_upper": "3.6374452150708317985573796657624572757839990512066769160874489070382618480708654459579241756170576926835767816E-96",
  "preconditioned_perturbation_norm_upper": "3.6379379421307767958121525208369069273399801793648453579345485249181301619217523210858683662819714283810162994E-96",
  "weighted_tail_solution_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005140843605852750469E-12",
  "weighted_core_correction_bound": "1.2768844149411799661052852222799638480607577325813222436535419190028326906059309205528500291287684751787673521E-110",
  "Y_relative_remainder_exact": "7410693711188236507108543040556026102609279018600996098525285376506440296955904/123511358526840043232995490686881284597836310556653005716130662143119507605869100471426145021992248172730621308365710873940187132611858188419963055969828094425611197948455810546875",
  "epsilon_J_exact": "1260864198284623334792929283204595641762551656654894293374345388935863096687910739565256520156317300505812095689818112/13865382143055266177208717505568989787100364407701623996795529653432243767672485173195052605224480688580501310097039288353411710984359318603870179946133026708392149937455748991813590946701294051739387214183807373046875",
  "Re_t_ratio_upper_exact": "37846640179189012910081707761575629245737216995835226242646755709662012715576723004810431134148426366712353522353196778206126440852701295975804833012811792379253857545579423890816020795513815902929715631790889260713815343096667596533276070694027611605199609806726147408761173584470800950149120266747258638334219324859682933821581846883113058619925266622793088489965644274049399686497226190653187837729587641053720912143493082471487333365047470698801234461296873468994299923668072549569491699128316136723412011305777767003085321578093211714793769393606071978405998997769805273007370340364527426838184659307331408612458994562828299205225344294869856467729517914308434918897785533525763320424272561243904257842966594985784495898997163410664165585296363412682082482285515878713387643314691740774185426392097475541317990341075433555834828538762634226981797637391077061026366464/42424250444237204004388762318006579064929829855883052849235884948301429500420595740871947796122325642682410668934194605400123380946399350069853389760762961185950204199869670178260047910763704926726412363492192012236531208636647520441147863164910653459370364672048236277583216884552799561713887963960334912395656602213433922711192200851013134311639386438102643021928066424770416342540224460432042612610334801524513755590394207008113530148698817754728891168507942107984789993365446337991321333770941255387675021048299054399749056354921651408300720900017476009144593536132987545044998076354767083048383680066897275253849676869112078239720014459525137297309090650479271864740425040641393582799318365034350729381639522182241427624252689080781576298935463271207017001112193405433745441270908789745109873588669208869339385663374927243189117798127796277185552753508090972900390625",
  "tail_source_bound": "1/1000000000000",
  "max_homogeneous_block_perturbation": "8.3984747942453004769375203946109715185564119868960417773946678748406327873785674771703779183982339246743091405E-79",
  "all_assertions_passed": true
}
```

# Appendix: actual nonlinear certificate output

```json
{
  "verdict": "CERTIFIED_NUMERIC",
  "scope": "Conditional on copied complete first-order certificate; exact nonlinear rows with full plane and infinite tails. Finite magnitude only, not infinite no-range.",
  "precision": 110,
  "retained_modes_through": 63,
  "tail_H_weight_constant": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005140843605852750469E-12",
  "inputs_sha256": {
    "nonlinear_sources\\certify_tail_core.py": "7a6041c5df57e562d94d496152a218830b49e718c15b20c0d3c218ac046364bc",
    "nonlinear_sources\\TAIL_CORE_CERTIFICATE.json": "91976aaa0a6d21327488226f586e3d867d52f774ce8ba65a414dc849e302a046",
    "nonlinear_sources\\FIRST_ORDER_PROOF.md": "2ac50adb31ef1af9dfdef0e707127b96d4fc6f38d6627a7cb7afe769662da1e7"
  },
  "walls": [
    {
      "core_sup_norms": {
        "g": "33902.339620033234103159471187950394381296694610427990836366514164972265999755994449499909541631682171627090064",
        "A_radial": "4466.9582679980664139427279666627305436557635645095665172581852444272302843116356629985496011320164817453332313",
        "B_radial": "97732.988121205601799879543195688545287487523950952812340024908082992856158834581908382598621558417949645151188"
      },
      "complete_tail_sup_bounds": {
        "g": "4.5930708358047429840483161120059358360867704927333199109077873881124086894473016316390576974053874788607144095E-17",
        "A_radial_including_full_plane": "7.1766731809449109125754939253058577479367001148179211089898150747793837164340325914903531851153023549596936278E-18",
        "B_radial": "1.4697826674575177548954611558418994675477665576746623714904919641959707806231365221244984631697239932354286112E-14",
        "self_forcing_e": "4.6330592338297006872181753448786744124167829170534544718503452172177152714948155639592311384436689964557016213E-9"
      }
    },
    {
      "core_sup_norms": {
        "g": "155.22488162182620284498109035947738752947901343849917813290970041661004844698429284574222532354628636342137721",
        "A_radial": "15.844375105654601129565570346480397498971022439429353596108286703886038091682392338422164464916957675102413377",
        "B_radial": "131.75238898436131550304682547672372485867623217911063309283647404659375198050469349901744921448385318299015580"
      },
      "complete_tail_sup_bounds": {
        "g": "3.2151495850633200888338212784041550852607393449133239376354511716786860826131111421473403881837712352025000867E-16",
        "A_radial_including_full_plane": "7.1766731809449109125754939253058577479367001148179211089898150747793837164340325914903531851153023549596936278E-18",
        "B_radial": "1.4697826674575177548954611558418994675477665576746623714904919641959707806231365221244984631697239932354286112E-14",
        "self_forcing_e": "3.6300604868954738807977020335935237013954054616007227373507137865088841954156721128702804295275578619396789035E-11"
      }
    }
  ],
  "rows": [
    {
      "ell": 16,
      "I_l": [
        "4.9354482307831412845076383329152927158109464143431875146251760593807222548033845552944903550134286813835893164E-12",
        "4.9354482307831412845076383329152927158109464143431875146251760593807223170625885380564547376398166701132614929E-12"
      ],
      "R_l": [
        "-0.031076971603455135721885890531304463907865728503700552817157896166480222158802924545253362161047425753764121757",
        "-0.031076969148037708083914149569228852243371628389304666836912501231533270819654350477245451738915972323535517846"
      ],
      "required_real_inner_coefficient": [
        "-6296686774.9971192287782112760260271900239031874249198917573857503873489247783815873045239260248477507180724359",
        "-6296686277.4906491328789610228606496266290952392735497514864902174750068928560977514632848552792903409916531675"
      ]
    },
    {
      "ell": 20,
      "I_l": [
        "2.6319834427916518932645885736192285076444596823019440685093445993056854315427719703063394116916198754095434158E-18",
        "2.6319834427916518932645885736192285076444596823019440685093445993056854695089311593490181284340168583004889340E-18"
      ],
      "R_l": [
        "0.0018819379485914326358376237697214499716918724237803609612517776389110648244150187329541797654180152224078995987",
        "0.0018819409325522367160778340092460363394387034261869658342990314556937954779409400866948641048515437337750900742"
      ],
      "required_real_inner_coefficient": [
        "715026514982680.70848950419762251581552303341246240209192161936187381345790343184534212740063145683173466200911",
        "715027648713522.46304794450564962438074620940045643636626206931672976780618975963558875033142441912541504178597"
      ]
    },
    {
      "ell": 24,
      "I_l": [
        "2.6941048742003292004184125070847608003218641585301931345625744080262756443982439279866505498987049841480603569E-25",
        "2.6941048742003292004184125070847608003218641585301931345625744080262756868571823192236640617544121377444624881E-25"
      ],
      "R_l": [
        "0.000014407125001971743369068556683142202083194752933349126198630708137905131522381258843361887696055521630380485238",
        "0.000014410683372679157199023128361007298130245047734042201619044431994399057584989144674646925624467961801033469977"
      ],
      "required_real_inner_coefficient": [
        "53476481706184884348.824976409204264746139977818060053047365400181599294442607152532314839665627764405807961651",
        "53489689695010746349.661509737488797589520594433534906713020204382419899266135701638670926641424768243743410598"
      ]
    }
  ],
  "geometric_acceleration": {
    "azimuthal_average_s_eta_degree20_absolute_lower": "3284599788788444.4291228211590475472476316976822274152821382287306627047312199811175430066469573332922685535581",
    "dimensionless_inner_geometric_acceleration_sup_lower": "80112189970449.864124946857537745054820285309322619884930200700747870847102926368720561137730666665665086672147",
    "safe_published_lower": "7e13",
    "scope": "Selected first-order representative plus arbitrary real radial homogeneous selfmode; all other directions require parent kernel certificate",
    "full_reduced_self_forcing_e_sup_cap": "31899456084.829039386748311637165407376067066918613135930391714943998149171193824648587204375160429906891076006",
    "degree20_reduced_H_real_coefficient_cap": "1307877699477.9906148566807771237817024187497436631385731460603127039241160189468105920753793815776261825341163",
    "degree20_geometric_square_correction_cap": "888941295446.37120071452361503436339019059010816225875843024742609854742782048002736287884721162245207781459331"
  },
  "all_assertions_passed": true,
  "original_problem_solved": false
}

```

# Main selected theorem

## statement

Work at k=1,d=e_z, with a,b the first two positive zeros of the spherical Bessel function j_1, q0=j_1(r)sin(theta)exp(i phi), and p=exp(i r cos(theta)). Use P_l^m=(-1)^m(1-mu^2)^(m/2)d_mu^m P_l and h_l=j_l+i y_l. There exists a smooth first-order field W*=-q0+A+B exp(2i phi), incident part p-q0 and outgoing remainder, and smooth real normal velocities on both complete zero spheres. Every smooth first-order field with that same incidence and both real wall velocities is W*+lambda h_1(r)/h_1(a)sin(theta)exp(i phi), lambda real.

Put gamma_R=j_1'(R), f_R=A(R)=conjugate(B(R))=(1-mu^2)g_R, h_R=Im[2(conjugate(f_R)A_r(R)+f_R B_r(R))/(gamma_R sin(theta))], and write h_R=sum_(l>=1)h_(R,l)P_l^1. Set t_l=h_l(b)/h_l(a) and x_l=[h_(b,l)-Re(t_l)h_(a,l)]/Im(t_l) for l>=2. All these denominators are nonzero. For incidence q0+t(p-q0), there exist a common smooth outgoing second field V and smooth real accelerations eta_a,eta_b satisfying both complete second-order moving-wall equations if and only if (x_l)_(l>=2) is rapidly decreasing. This equivalence holds for at least one, and then every, value of lambda. The paired azimuthal sectors and the critical-pole conditions admit smooth reconstruction. With density-area jets rho_R=W_r(R) and sigma_R=V_r(R)+(1+Delta_Gamma)(v_R^2 partial_r q0(R)), all full interior single-layer source-reproduction equations and second-derivative far-field equalities hold, with the same full incoming plane.

For the exact sequence defined above, x_20>7*10^14. Any such second jet necessarily satisfies ||eta_a||_infinity>7*10^13. These statements do not assert existence of the second jet, an actual nonlinear obstacle family, continuation to pure p, original obstacle uniqueness, or an original counterpair.

## proof

The first-order lemmas construct W*. Sections 1 and 2 of the second-order derivation classify all homogeneous first-order directions. Sections 3 and 4 prove the exact rapid-decay equivalence and smooth paired/pole reconstruction; the radial homogeneous parameter cannot affect the higher self sequence, and its remaining sectors have the same smooth inverse. Section 5 explicitly proves all source and full far-field identities. The complete interval magnitude proof, with its executed corrected source and actual output, gives x_20 and the acceleration bound. No unproved infinite non-decay claim or nonlinear path is used.
