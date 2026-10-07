# Independent derivations for the log-radius audit

These calculations supplement the complete author proof; they do not change its statement or bytes. Notation is that of log_radius_inverse_test/PROOF.md. All scalar products and projections below are taken on the real unit sphere unless explicitly complexified.

## 1. Full degree-one real range

Let t=theta_z and Psi=theta_x+i theta_y. Then |Psi|^2=1-t^2 and

    ||Psi||^2 = 2pi integral_(-1)^1 (1-t^2) dt = 8pi/3.

Azimuthal integration leaves only the indicated basis component in each calculation. In particular

    integral |Psi|^4 / integral |Psi|^2 = (16/15)/(4/3) = 4/5,
    integral t^2(1-t^2) / integral t^2 = (4/15)/(2/3) = 2/5.

Hence P1(Psi bar(Psi)^2)=(4/5)bar(Psi), and P1(Psi t bar(Psi))=(2/5)t. The partners Psi^3 and t Psi^2 have azimuthal orders 3 and 2 and thus have zero degree-one projection. Also P1(Psi)=Psi.

Write the target degree-one discrepancy as delta_+ Psi+delta_- bar(Psi)+delta_0 t. Since the basis is orthogonal and ||Psi||^2 is real positive, ell=0 is exactly Im(delta_+)=0. The polynomial

    H = delta_+
        +(5/4)(delta_- bar(Psi)^2+bar(delta_-)Psi^2)
        +(5/2)(delta_0 t bar(Psi)+bar(delta_0)t Psi)

is real on the sphere. Its product Psi H has exactly the target degree-one projection. With eta_b=0 and eta_a=-H/(tau kappa_a), subtracting the shape contribution from the target changes the discrepancy to

    P1[F_b-tau F_a + tau kappa_a Psi eta_a] = 0.

This checks both the sign and all five real shape-controlled components. At the poles the correction is a polynomial, not a quotient by Psi; smoothness is automatic. Conversely for any real eta the scalar integral bar(Psi) Psi eta is real. Thus the shape cannot change ell, and regular/outgoing traces also have ell zero at the two j1 roots. The real range is precisely ker ell.

## 2. The radial denominators and normalized estimates

There is a short nonnumerical nonresonance check. Set

    phi_l(r)=j_l(a)y_l(r)-y_l(a)j_l(r),
    u_l(r)=r phi_l(r).

The Wronskian gives phi_l(a)=0, phi_l'(a)=1/a^2 and therefore u_l'(a)=1/a>0. The function u_1 is a nonzero constant multiple of r j1(r), because j1(a)=0. It is positive on (a,b) after the indicated normalization and vanishes at b. Its derivative at b is strictly negative, since a,b are consecutive simple roots.

For l>=2, the equations yield

    (u_l' u_1-u_l u_1')'
        =[l(l+1)-2] u_l u_1/r^2.

Suppose u_l had its first zero c in (a,b]. Before c both factors on the right are positive, so the Wronskian expression is strictly positive at c. If c<b, its value is u_l'(c)u_1(c)<=0. If c=b, both functions vanish and its value is zero. Both contradict positivity. Therefore u_l(b)>0 and Delta_l=phi_l(b)>0 for every l>=2.

For l=0 the elementary formulas give Delta_0=sin(b-a)/(ab). If this vanished, b-a would be an integer multiple of pi. Since tan(a)=a and tan(b)=b at positive j1 roots, periodicity would then give a=b, a contradiction. The l=1 denominator vanishes and is handled by the complete compatibility relation, rather than an inverse.

At fixed positive radius R, the complete normalized Bessel estimates give

    j_l(R)=R^l/E_l (1+O(1/l)),
    y_l(R)=-D_l R^(-l-1)(1+O(1/l)),
    Delta_l=(b/a)^l/[a(2l+1)] (1+O(1/l)).

The errors are relative and uniform in the two fixed radii, and hence bounded away from zero beyond one fixed degree. Since D_l/E_l=1/(2l+1), direct substitution in Cramer's formulas gives

    |alpha_lm|/E_l
       <=C[(a/b^2)^l |H_a,lm|+b^(-l)|H_b,lm|],
    |beta_lm| D_l
       <=C[a^l |H_a,lm|+(a^2/b)^l |H_b,lm|].

For every T, multiplication by T^l gives exactly the rescalings p_(Ta/b^2), p_(T/b), p_(Ta), and p_(Ta^2/b). Finite degrees only add a finite-dimensional continuous operator. For l=1 take alpha=0 and beta=H_a/y1(a), whose denominator is nonzero by the Wronskian. Finally

    alpha j_l+beta y_l = (alpha+i beta)j_l-i beta h_l.

The regular coefficient's extra beta/E_l is controlled by beta D_l divided by D_l E_l>=1. Thus the constructed incident series is globally entire and the outgoing series belongs to the precise chosen all-positive-radius class. No shell-only analytic field is declared globally entire without these estimates.

## 3. Complex-radius convergence and angular topology

In the exact finite formula for h_l(r), the m=l-p coefficient relative to the leading absolute D_l |r|^(-l-1) term is

    (2|r|)^p/p! product_(j=0)^(p-1) (l-j)/(2l-j)
       <= |r|^p/p!.

Every ratio is at most 1/2. Sum in p and include |exp(ir)|<=exp(|r|) to obtain exp(2M) D_l r0^(-l-1). This proves the needed bound for all complex r in a compact annulus, including lower half-plane points used in the countertest.

For theta in Q, the complexified addition formula gives

    sum_m |Y_lm(theta)|^2
       = (2l+1)P_l(||theta||^2)/(4pi).

Here ||theta||^2>=1, and P_l(u)<= (2u)^l for u>=1 follows from its real integral representation. Cauchy-Schwarz in the 2l+1 azimuthal modes and a sufficiently larger p_T prove normal convergence on every compact angular set. This is an all-m argument.

For the reverse bound, complex rotations exp(zA) preserve theta.theta=1. With theta real unit and each |z_j|<=s/(2q), the norm of the product of 2q rotations is at most exp(s). Applying Cauchy's estimate once in each variable bounds any prescribed rotation word by (2q/s)^(2q)P_(exp(s)). No commutation of the rotation generators is needed: expanding (L1^2+L2^2+L3^2)^q has 3^q ordered terms. Integration by parts against Y_lm divides by [l(l+1)]^q. The L1 norm of an L2-normalized spherical harmonic is at most sqrt(4pi). The resulting factor is exactly

    sqrt(4pi) [12q^2/(s^2 l(l+1))]^q.

For q=floor(sl/(4sqrt(3))), the bracket is <=1/4 and q>=sl/(4sqrt(3))-1. Thus every geometric decay rate is available by choosing s large. Reconstruction from the spherical coefficients agrees with the original F on S^2. In a complex chart where S^2 is an open real two-dimensional slice, iterated one-variable identity theorems give equality on a complex neighborhood. Connectedness of Q propagates equality globally.

## 4. Exact current identity and its sign

For x=rho(theta)theta with rho=R exp(g) and real g, a tangential derivative has radial component rho grad_S g. The outward normal times area is therefore

    nu dS = rho^2(theta-grad_S g)dOmega.

For U solving (Delta+1)U=0,

    div Im(bar(U)grad U)
       = Im(|grad U|^2-bar(U)U)=0.

The shell divergence theorem is the outer flux minus the outward-from-ball inner flux. This gives exactly J(B)=0 in the candidate. At the base,

    J(F)=Im[b^2 kappa_b integral bar(F_b)Psi
                 -a^2 kappa_a integral bar(F_a)Psi]
        =-b^2 kappa_b Im integral bar(Psi)(F_b-tau F_a).

The relation tau=a^2 kappa_a/(b^2 kappa_b) follows from j1'(R)y1(R)=-1/R^2 at either root. Taking e_b=iPsi gives J(e)=-b^2 kappa_b||Psi||^2. It remains separated from zero in a real neighborhood by C1 continuity. Since Pi uses a real scalar, PiB=0 gives B=c e and the exact current gives cJ(e)=0. No small remainder is being absorbed: this is the full nonlinear identity.

## 5. Compact-seminorm growth comparison

Fix a basic neighborhood controlled on one sufficiently large compact and choose B larger than its |t| bound. For g_n=c(t/B)^n, every fixed input seminorm satisfies P_M(g_n)<=c(M/B)^n. Any finite polynomial of such quantities, even multiplied by fixed powers of n from derivatives, is at most exp(Cn) after enlarging C.

Choose A>B and H_n=c(A/B)^n. On one fixed complex latitude-type chart theta(t)=(i sqrt(t^2-1),0,t), let t_n=A exp(i alpha_n/n), where alpha_n=-arcsin(pi/(2H_n)). Then g_n(theta_n)=x_n-i pi/2, x_n=sqrt(H_n^2-pi^2/4). The actual outgoing monopole has modulus

    R^(-1) exp(R exp(x_n)-x_n).

Its logarithm is at least R exp(H_n/2)-H_n-log R. Thus it dominates every exp(Cn). Subtracting any constant and linear-in-g_n term changes its modulus by at most O(1+H_n), which is negligible. The real traces remain uniformly bounded; a finite-rank projection depending continuously on those traces also contributes only a bounded function on the chosen output compact.

This proves the stated open-neighborhood obstruction. It does not contradict continuity of composition: the output compact used to detect growth is deliberately larger than the compact defining the fixed input neighborhood, while continuity on a chosen output compact permits a different, tighter input neighborhood.

## 6. Forced Lambert branch and finite jets

With C>0 and positive epsilon<1/(2e sqrt(C)), set T=1/(e epsilon). The continuous path w(q) in the proof lies in C*, satisfies w+C/w=q, and begins at i sqrt(C), a zero of the right side of U exp(-U)=epsilon(w+C/w). There U must be zero. For q<T the scalar solution r(q) in [0,1) has nonzero derivative for the map r -> r exp(-r). If equality with U(w(q)) holds at any q, continuity and local uniqueness propagate it on a neighborhood of q. Equality is also closed by continuity. This proves equality on the whole connected interval [0,T), including the nondifferentiable parametrization point 2sqrt(C).

At the endpoint w_* > sqrt(C), U=1. Differentiating in w, not in the path parameter, gives

    0=epsilon(1-C/w_*^2),

which is impossible. If epsilon is negative, replacing w by -w gives the positive case. This excludes all global holomorphic solutions in the stated small nonzero real interval, not just a chosen Taylor branch.

For the finite jets, substitute z=w exp(-w) into the coefficient contour for phi=z exp(phi). The residue is that of w^(-n) exp(nw)(1-w). For n>=2 the difference of its two coefficients is

    n^(n-1)/(n-1)!-n^(n-2)/(n-2)!
      = n^(n-1)/n!.

For n=1 it is 1. Every fixed polynomial jet therefore has its first N residual coefficients zero. Compactwise holomorphy supplies the actual O(epsilon^(N+1)) remainder. Exactly P_M(a_n g^n)=a_n P_M(g)^n and a_n^(1/n)->e. These facts give the stated compact radius; unboundedness of g makes their common infimum zero. The absence of a global O(Q) solution does not prevent the local real-sphere branch for small epsilon.

## 7. Proper outgoing-space inclusion

The chosen outgoing series extends smoothly to every positive real radius by the complex-annulus bounds in Section 3. If it equaled s_y=exp(i|x-y|)/|x-y| on the physical exterior with 0<|y|<a/2, their difference would solve Helmholtz on the connected real domain R^3 minus {0,y} and vanish on an exterior open subset. Unique continuation forces zero on that domain. But the series extension is bounded near y while |s_y|=1/|x-y|. This contradiction is independent of any spherical coefficient asymptotic for the displaced point source.

The displaced point source is a valid outgoing exterior trial field: differentiating its elementary large-r expansion gives the Sommerfeld estimate and its singularity is strictly inside either nearby ball. This proves a proper subclass assertion about trial spaces. It supplies neither zero Dirichlet boundaries for plane+s_y nor an obstacle-pair construction.
