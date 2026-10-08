# 009. Exact Taylor coefficient interpolation in a right sector

Author proof for the bounded coefficient follow-up. Fixed z>0 throughout. No indicator is inferred from a real coefficient asymptotic. This file supplies the analytic interpolation needed to control the alternating convolution in 010.

## Notation

Use U_n,V_n,A_l,B_l from 008. Fix an angle theta with pi/3<theta<pi/2. Powers of positive constants use their real logarithms, and the principal logarithm is used for complex s in |arg s|<=theta. Put

    D(s)=2^s Gamma(s+1/2)/sqrt(pi).

For nonnegative integers, D(l)=(2l-1)!!. Define the spherical functions of complex degree by

    j_s(z)=sqrt(pi/(2z)) J_(s+1/2)(z),
    y_s(z)=sqrt(pi/(2z)) Y_(s+1/2)(z),
    h_s^+=j_s+i y_s,  h_s^-=j_s-i y_s.

Their order dependence is analytic, with the removable integer-order values in the usual J/Y relation filled in. Define the meromorphic functions

    A(s)=-k y_s(z)/(z^2 h_s^+(z)h_s^-(z)),
    B(s)= k j_s(z)/(z^2 h_s^+(z)h_s^-(z)).                (1)

At integer s these are exactly the real A_l,B_l in 008; this is an explicit analytic interpolation, not an inference about arbitrary interpolations.

## Uniform large-order radial estimate

For sufficiently large |s| in this closed right sector, both h_s^+ and h_s^- are nonzero and

    j_s(z)=z^s/[(2s+1)D(s)] [1+O_z,theta(1/|s|)],
    y_s(z)=-D(s)z^(-s-1) [1+O_z,theta(1/|s|)].           (2)

Here and below the error is uniform on the sector; an arbitrarily slightly larger angle below pi/2 may be used when applying the maximum principle.

The following derivation pays the possible near-integer order issue. Write nu=s+1/2 and a=z^2/4. The convergent series for J_nu gives

    J_nu(z)=(z/2)^nu/Gamma(nu+1) [1+O(1/|nu|)],

since |nu+r|>=Re(nu)+r and Re(nu) is comparable to |nu|. Away from fixed small discs about positive integer nu, the reflection formula in each series coefficient gives

    J_(-nu)(z)/sin(pi nu)
      =Gamma(nu)(z/2)^(-nu)/pi * S(nu),
    S(nu)=sum_{m>=0} a^m Gamma(nu-m)/[m! Gamma(nu)].       (3)

Choose a fixed delta>0, and stay a distance at least delta from the positive integers. Set x=Re(nu) and M=floor(x/2). For m<=M, every factor nu-r in Gamma(nu)/Gamma(nu-m) has modulus at least x/2, so the sum of those terms after m=0 is O(1/x). For m>M, the first M factors have modulus at least x/2 and every remaining factor has modulus at least delta. Consequently the ENTIRE remaining tail is bounded by

    (2 delta/x)^M exp(a/delta).

Thus S(nu)=1+O(1/|nu|), with no discarded near-turning index range.

Use

    Y_nu=cot(pi nu)J_nu-J_(-nu)/sin(pi nu).

The cotangent is bounded away from the excluded discs. Its J_nu term divided by Gamma(nu)(z/2)^(-nu) tends to zero faster than any inverse power, because

    |(z/2)^(2nu)/(Gamma(nu)Gamma(nu+1))|
       <= exp[-2 Re(nu) log|nu|+O_z,theta(|nu|)].          (4)

The gamma estimate used here is the right-sector Stirling estimate

    Gamma(w)=sqrt(2pi) exp[(w-1/2)Log w-w]
                          [1+O_theta(1/|w|)],
    |arg w|<=theta<pi/2,

and its ratio consequence Gamma(w+a)/Gamma(w+b)=w^(a-b)[1+O(1/|w|)] for fixed a,b. These estimates follow by rotating the Euler gamma integral to the saddle direction in this right sector and applying the Gaussian expansion; their sector assumption is explicitly retained here. Only these classical gamma estimates, the displayed convergent Bessel series and gamma reflection/duplication identities are used.

The normalized Y_nu in (2) is analytic inside the excluded fixed-radius discs: the integer-order singularities of its defining formula are removable, and Gamma(nu) has neither zeros nor poles there. The boundary estimates therefore extend throughout each disc by the maximum principle. This proves (2) uniformly, including orders arbitrarily close to integers. The dominant Y term also proves the asserted eventual nonvanishing of both h_s^+ and h_s^-.

Inserting (2) in (1) gives the analytic sector estimates

    A(s)=k z^(s-1)/D(s) [1+O(1/|s|)],
    B(s)=k z^(3s)/[(2s+1)D(s)^3] [1+O(1/|s|)].          (5)

These are estimates for the actual continued radial functions, not arbitrary sequences with the same leading real asymptotic.

## Exact interpolants of the full ordinary Taylor coefficients

For sufficiently large s in the same sector, define

    W_j(s)=(2s+4j+1) Gamma(2s+2j+1)
       /[2^(s+2j) Gamma(j+1)Gamma(s+j+1)Gamma(s+1)],

    U(s)=sum_{j>=0} W_j(s) A(s+2j),
    V(s)=sum_{j>=0} W_j(s) B(s+2j).                      (6)

At positive integers these are the EXACT U_n,V_n of 008, including every Legendre-to-Taylor tail. For large sectorial s all shifted indices s+2j remain in the right sector, and the sums converge locally uniformly, hence are analytic there.

For completeness, their full tails have a simple uniform bound. The exact ratio of the W factors is

    W_(j+1)(s)/W_j(s)
      =[(2s+4j+5)/(2s+4j+1)](2s+2j+1)/[2(j+1)].

Using (5) and D(s+2)/D(s)=(2s+1)(2s+3), the ratio of consecutive U summands has modulus at most

    C/[(j+1)(|s|+j)],

and the V summand ratio is at most

    C/[(j+1)(|s|+j)^5].

Their sums are therefore the j=0 terms times 1+O(1/|s|) and 1+O(1/|s|^5), respectively. No cancellation assumption is needed for this tail estimate.

Gamma duplication gives W_0(s)=(2s+1)D(s)/Gamma(s+1). Combining with (5) and the gamma ratio estimate yields

    U(s)=(k/z)(2s+1) z^s/Gamma(s+1)
                                 [1+O(1/|s|)],          (7)
    V(s)=k pi s (z^3/4)^s/Gamma(s+1)^3
                                 [1+O(1/|s|)].          (8)

Both estimates are analytic and uniform in the full sector |arg s|<=theta, outside a fixed radius depending on z and theta. In particular there are no poles of these interpolants there, and U(s) is nonzero there. On the positive real axis U_n,V_n are eventually positive.

## Uniform finite-N shift estimate

Let N be a large positive integer and |s|<=N/2+1 with Re(s)>=0. In the uses below |arg s|<=pi/3; then N-s remains in a fixed right sector and has modulus comparable to N. Formula (7) gives

    U(N-s)/U(N)
       =[(2(N-s)+1)/(2N+1)] z^(-s)
          Gamma(N+1)/Gamma(N-s+1) [1+O(1/N)].            (9)

Uniform Taylor expansion of Log Gamma in this disc, or integration of its right-sector logarithmic derivative estimate, gives

    Gamma(N+1)/Gamma(N-s+1)
       =N^s exp[O((|s|+|s|^2)/N)].

In particular its modulus is bounded by

    N^(Re s) exp[C(|s|+|s|^2)/N],

and when |s|=O(N^(1/3)), (9) sharpens to

    U(N-s)/U(N)=(N/z)^s [1+O(N^(-1/3))].                (10)

This is the analytic, moving-index control that a leading real coefficient ratio alone does not supply.

## Scope

The sector here contains both rays arg s=+/-pi/3 but stays strictly inside the right half-plane. No global complex-order zero assertion or angular indicator assertion is made. Finitely many small-order singularities are avoided by a fixed inner radius in 010. All constants may depend on the actual fixed z; no uniform-radius theorem is asserted.
