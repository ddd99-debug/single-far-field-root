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

# Theorem: full smooth first-order insertion of the exact plane

## statement

For any fixed k>0 and d in S^2, choose an orthonormal coordinate frame with third vector d. Let a,b be the first two positive zeros of j_1 and put q_0(x)=j_1(k|x|)(x dot e_1+i x dot e_2)/|x|, with its regular entire extension at zero. On the spheres of radii a/k and b/k, there exist real C-infinity normal velocities v_a,v_b and a C-infinity Helmholtz field W on the exterior of the smaller sphere, smooth up to both spheres, such that W-[exp(i k x dot d)-q_0] satisfies the outgoing Sommerfeld radiation condition and

    W=-v_a partial_n q_0 on |x|=a/k,
    W=-v_b partial_n q_0 on |x|=b/k.

Both identities hold on the complete spheres, including the zeros of partial_n q_0. Thus the exact coefficient-one plane insertion direction p-q_0 satisfies the complete first-order moving-wall equations at this genuine auxiliary two-obstacle configuration.

## proof

Lemmas 1--4 prove the statement at k=1,d=e_z. If O has the chosen frame as columns, set y=k O^T x and W_phys(x)=W(y). The Laplacian scales by k^2, so the physical equation is (Delta_x+k^2)W_phys=0. The incident plane becomes exp(i y_3)=exp(i k x dot d), with coefficient exactly one. The auxiliary dipole is precisely the displayed q_0. The physical normal derivative is k times the scaled derivative, so set v_phys=v_scaled/k on each sphere. The wall identities follow. If S(y)=e^(i|y|)F(hat y)/|y|+O(|y|^-2), then S(kO^Tx)=e^(ik|x|)F(O^T hat x)/(k|x|)+O(|x|^-2). Thus radiation holds and the far-field normalization transforms by F_phys(hat x)=F(O^T hat x)/k.

## Scope limitations and first unproved physical implication

The theorem is a tangent construction for incidence q_0+t(p-q_0). It does not assert existence of second derivatives, a nonlinear family, continuation to t=1, or an original counterpair. The first unproved implication beyond this selected theorem is: this full first-order direction satisfies the full second-order moving-wall range conditions with smooth real accelerations and an outgoing second field. Original alternatives A and B remain unresolved. No part of the proof changes the original target or promotes this tangent to an obstacle counterexample.
