# Actual full forward coefficients: an explicit bound and a critical-width failure

AUTHOR_RESEARCH, same physical candidate U002(rho). Geometry is measured on H_g=H_infinity-eta, while Hc=H_infinity-4eta and sigma(Q)=Hc-log(1/Q) remain unchanged. Use epsilon_ang,delta<=eta/4 only within their explicitly paid budgets. No holomorphic extension past closed H_infinity is assumed. The actual positive anchor, sources, real controls, and original t are unchanged. This is not a new inverse of the real wall equations.

## 1. A full, explicit ordinary forward inverse at the inner reference sphere

The C095/C111 combined-field proof, read in full, gives the pulled sphere eigenvalues

    T_a=1/2+K_a-i S_a,
    tau_l=i a^2 H_l(a)[j_l'(a)-i j_l(a)], l>=0.

Here S_a is the single-layer trace in reference surface measure; T_a acts on the COMPLETE L2(S2), including every azimuthal degree, not a physical finite harmonic system. For the actual frozen 7/10<a<71/100<3/4 one has the concrete bound

    ||T_a^-1||_(L2->L2)<6.                              (F1)

Proof. For l>=1 the entire y_l series from C095 an:radial-asymptotics is

    -y_l(a)=(2l-1)!! a^(-l-1) sum_(m>=0)
                     (-a^2/2)^m/[m! product_(h=1)^m(-2l+2h-1)].

The absolute successive ratio is at most a^2/(2l)<=9/32, since m|2l-2m+1|>=l for all m>=1. Therefore the real sum is at least 1-(9/32)/(1-9/32)=14/23. The differentiated j_l series is alternating with decreasing absolute terms. Its first correction divided by its leading term is

    a^2(l+2)/[2l(2l+3)]<=27/160.

All later ratios are no larger. Hence

    j_l'(a)>=(133/160) l a^(l-1)/(2l+1)!!>0,
    |tau_l|>=a^2(-y_l(a))j_l'(a)
      >=(14/23)(133/160) l/(2l+1)
      >=931/5520>1/6.

For l=0, |H0(a)|=1/a and |tau0|>=a j0(a)=sin a
>=a-a^3/6>7/10-9/128=403/640>1/6. Orthogonality of all spherical harmonics proves (F1). No arithmetic replay or cutoff is involved; every displayed numerical comparison is a rational inequality and the bounds are all-degree.

This is an explicit ordinary-forward constant, not the actual joint inverse or a seed replacement for S*. Its use below is to bound the full actual inner solve on a directly tested geometry ball without importing an assumed new real inverse.

## 2. Explicit geometric kernel bound, rather than an unknown continuity constant

Let X:S2->C3 be the actual pulled inner embedding X_Q, compared to a omega, and put Y=X-a omega. The estimates in this section are on the REAL reference sphere for complexified geometry parameters. Define finite geometric quantities

    e1=sup_(unit tangent v) |dY(v)|,
    e2=sup_(unit-speed great circles) |d^2Y/ds^2|,
    n=2a e1+e1^2,
    eps_d=2g/a+(g/a)^2, g=(pi/2)e1,
    eps_J=2n/a^2+(n/a^2)^2.

Assume eps_d,eps_J<=1/2. These are direct finite-geometry tests, not inverse assumptions. The common meridian formulas and their pole limits determine e1,e2 from Phi,Q; definition002 supplies their strict interior analytic domain. Put

    kappa=a eps_d/[1+sqrt(1-eps_d)], m=a-kappa>0,
    j=a^2 eps_J/[1+sqrt(1-eps_J)],
    Aerr=(pi^2/8)[n(a+e2)+a^2 e2],
    Rmax=2(a+kappa), B=exp(2kappa).

For omega!=omega', D=|omega-omega'|, N the current area vector, J=sqrt(N.N), r=sqrt((X(omega)-X(omega'))^2), and A=N(omega').(X(omega)-X(omega')), their branches obey

    |r-aD|<=kappa D, |J-a^2|<=j,
    |A+a^3 D^2/2|<=Aerr D^2.                           (F2)

To check the last inequality, use the shortest spherical geodesic of length ell<=pi D/2. Each of N.dX and (a^2 omega').d(a omega) vanishes at its starting tangent. The integral second-order remainder, subtraction of the two expressions, |N-a^2 omega'|<=n and |X''|<=a+e2 give (F2). This retains the cancellation that turns the double layer into a weakly singular kernel; bounding the normal and displacement separately by constants would lose it.

The single and double combined kernels in dOmega' are

    J exp(ir)/(4pi r),
    A exp(ir)(1-ir)/(4pi r^3).

Along the straight segment from aD to r, |r_s|>=mD, |r_s|<=Rmax and |exp(ir_s)|<=B. The exact derivatives of exp(ir)/r and exp(ir)(1-ir)/r^3 give the explicit majorant

    C_geo=B[ j/m+a^2(1+Rmax)kappa/m^2
        +Aerr(1+Rmax)/m^3
        +(a^3/2)(Rmax^2+3Rmax+3)kappa/m^4 ].            (F3)

The COMPLETE kernel difference T_X-T_a is bounded pointwise by C_geo/(4pi D). The exact spherical integral integral_(S2) D^-1 dOmega'=4pi and its identical reversed version give, by Cauchy–Schwarz and Fubini,

    ||T_X-T_a||_(L2->L2)<=C_geo.

Consequently the directly checkable condition 6C_geo<1 proves

    ||T_X^-1||<=6/(1-6C_geo).                          (F4)

The entire combined potential then is the actual outgoing response, by the jump and uniqueness proof in the original source. No real wall inverse, high-core inverse, or new section is assumed. The map X is the actual inner wall, not an independently selected point-source surface. The bound can be conservative; this lane has not substituted radii proving (F4) uniformly on the whole candidate.

## 3. The old-anchor ordinary-forward difference, with vanishing displacement error

A direct comparison to the ACTUAL X*=X_Q* avoids the nonvanishing triangle error C_geo(X)+C_geo(X*). All of the following are actual finite geometric quantities on the real reference sphere:

    l*=inf |X*(omega)-X*(omega')|/D>0,
    L*=sup |X*(omega)-X*(omega')|/D,
    N*=sup|N_X*|, J*=sup|J_X*|, j*=inf|J_X*|>0,
    D1*=sup|dX*|, D2*=sup|X*''|,
    A*=sup |N_X*(omega').(X*(omega)-X*(omega'))|/D^2.

For the actual real anchor, chord distances are real positive; for its small complex perturbation define e1,e2 as in section2 but now for Delta X=X-X*. Put

    g=(pi/2)e1, n=2D1*e1+e1^2,
    eps_d=(2L*g+g^2)/(l*)^2,
    eps_J=(2N*n+n^2)/(j*)^2,
    kappa=(2L*g+g^2)/[l*(1+sqrt(1-eps_d))],
    j=(2N*n+n^2)/[j*(1+sqrt(1-eps_J))],
    Aerr=(pi^2/8)[n D2*+(N*+n)e2],
    m=l*-kappa, Rmax=2(L*+kappa), B=exp(2kappa).

In formulas containing N*n or L*g, N* and L* are the named anchor bounds, not differential operators. Require eps_d,eps_J<=1/2 and m>0. The SAME proof gives

    C_Delta=B[ j/m+J*(1+Rmax)kappa/m^2
       +Aerr(1+Rmax)/m^3
       +A*(Rmax^2+3Rmax+3)kappa/m^4 ],
    ||T_X-T_X*||<=C_Delta, C_Delta->0 as (e1,e2)->0.    (F5)

Let M_CFIE* be a valid old complete ordinary-forward inverse bound at X*. It can be supplied by the frozen old proof, or by (F4) if that independent geometric test is paid. If theta=M_CFIE* C_Delta<1, then with f=I composed with X and phi=-T_X^-1 f,

    ||phi-phi*||_2<=M_CFIE*/(1-theta)
                         [||f-f*||_2+C_Delta||phi*||_2]. (F6)

This is an old-anchor FORWARD estimate, not the old-anchor JOINT wall certificate. Its displacement coefficient is explicit rather than a named unknown Lipschitz constant.

For completeness the actual source term in (F6) has a direct bound from C095's complete source series. Choose a complex ball radius M containing all evaluations and a margin s>0 with 3(M+s)<L. Then

    C0=exp(M^2/6), C1=sqrt(3)exp((M+s)^2/6)/s,
    ||f-f*||_2<=sqrt(4pi)[C0||I-I*||_L
                             +C1||I*||_L sup|X-X*|].   (F7)

Use the exact physical coefficient distance (C1) of PHYSICAL_COEFFICIENT_BOUNDS_001 in (F7). The proof is the source solid-harmonic series bound followed by one spatial Cauchy estimate. C1 may be enlarged if a different complex ball norm is chosen; here |x| is the Hermitian Euclidean norm and the s disk in each coordinate lies in the M+s ball. The sqrt(3) accounts for the three gradient components. This includes all sources and controls and spends the declared source margin. No derivative of a selected section is inferred.

## 4. Exact failure of the separated-kernel shortcut at the required critical width

This is the sharper nonautomatic test on the SAME actual meridian geometry, not merely a spherical toy example.

Let the real inner north-pole point be y_A=(0,0,Phi(Q)), and let the outer complex meridian point have w=e^(i theta), with azimuth0. The literal shared map gives

    X_B(w)=[(Phi(w)-Phi(1/w))/(2i),0,
                                      (Phi(w)+Phi(1/w))/2].

The bilinear squared distance to y_A factors EXACTLY:

    (X_B(w)-y_A).(X_B(w)-y_A)
       =[Phi(w)-Phi(Q)][Phi(1/w)-Phi(Q)].               (F8)

At w=Q it is zero, for EVERY actual common meridian map for which these arguments are defined. The point is mu=(Q+Q^-1)/2=cosh(log(1/Q)); hence it lies strictly inside the required outer ellipse E_Hc because Hc=log(1/Q)+sigma(Q) and sigma(Q)>0. Both Q and Q^-1 are inside the retained geometry annulus. Common recentering subtracts the same real vector from X_B and y_A and does not alter (F8).

At the old near-round anchor Phi(Q)!=Phi(Q^-1), so the complex displacement is a nonzero null vector, not a collision of physical real walls. That additional observation is not needed for zero squared distance. The usual combined kernel exp(i sqrt(squared distance))/sqrt(squared distance), and its pointwise differentiated kernels, cannot have a positive uniform separated-distance margin on this entire critical ellipse times the real inner surface. The pole source point is included; taking nearby points makes its supremum unbounded. Thus NO estimate based on a positive minimum of that full kernel distance can establish the critical Hc forward/normal bounds in the current task.

This refutes that particular shortcut, not the analytic field or its critical propagation. The exact source or density may have cancellations; the complete increasing-width Green construction in C095/C105 handles precisely such propagation without a pointwise separated-kernel bound. A short C111 collar supplies some positive smaller width, not Hc automatically. Neither a physical material contact nor noninvertibility of J(S) follows from the complex null distance.

## 5. Consequence for the two current attacks

(F1)–(F7) give checkable complete ordinary-forward and source-density upper estimates, independently of the desired real inverse. On a genuinely nonsingular smaller complex evaluation collar they can also bound the five full response functions in coefficient001, by integrating the explicit kernels and their derivatives. The current task, however, needs their ORDERED critical-width coefficients and full finite feedback. Formula(F8) explains exactly why the finite small-collar bound cannot simply be reused for that purpose.

The still-open step is to pay the actual critical-width K^+/K^-, both normal multipliers, and their geometry variations on U002 by the full increasing-width/resolvent argument, then combine the explicit source coefficients with the complete off-zero joint derivative. Reusing C105's WHOLE old sufficient neighborhood is legitimate, but gives no demonstrated larger coverage. No point in U beyond old coverage is certified; no new exact state or protected interval is claimed; auxiliary (1-t)q remains.

Dependencies: full C095 an:radial-asymptotics/an:cfie and an:propagation proofs; C105 III–IV actual critical-width proof; full C111 collar; literal shared meridian/source definitions, corrected to002. All formulas F1–F8 are reconstructed here. Reproduction needs substitution and the explicitly displayed all-degree series estimates, not numerical scattering, scanning, model calls or certificate replay. No external paper or uninspected verdict is a premise.
