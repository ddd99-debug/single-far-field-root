# R005 C013: checked Hardy/reflection interfaces and the exact missing terms

Status: AUTHOR_RESEARCH. This independently reconstructs main M009 and A007 and combines their paid conclusions with C010--C012. It gives a sharper actual-log moment bound, an explicit original-measure transfer inequality, and the forced Green term in curved reflection. It does not establish M and does not read any C nonauthor review.

## 1. Independent check of main M009, including its sign

In the actual outer regular graph put F(u,v)=U(u,phi(v)), K(v)=lambda eta phi'(v). Then F_uv=K(v)F and F(t,t)=0. With a(t)=F_u(t,t), integration of F_uv first in v and then in u gives

    F(u,v)=integral_v^u a(s)ds
       -integral_v^u integral_v^s K(t)F(s,t)dt ds.

For D(u,v)=F(u,v)+F(v,u), differentiation gives exactly

    D_uv=K(u)D+[K(v)-K(u)]F.

The diagonal value and both first diagonal derivatives of D vanish. Integrating the zero-Cauchy equation therefore gives

    D(u,v)=-integral_v^u integral_v^s
          {K(s)D(s,t)+[K(t)-K(s)]F(s,t)}dt ds.

The signs agree with M009. In particular D=0 for nonzero F would force K constant, hence phi affine. Conversely constant K makes the zero-Cauchy Volterra solution zero. This is a local statement; it supplies no inverse branch across the entire annulus.

There is an independent coefficient check. Since F(u,v)=a(v)(u-v)+O((u-v)^2), the forcing begins as -a K'(u-v)^2. Because partial_u partial_v (u-v)^4=-12(u-v)^2, the defect begins as

    D(u,v)=a K'(u-v)^4/12+O((u-v)^5)
           =-k^2 B phi''(u-v)^4/48+O((u-v)^5).

This equals the independently derived full-J formula in C012. Thus the two representations agree at the first nonzero curvature jet as well as in their differential equations. No plain odd reflection can discard their forcing.

## 2. Independent check of A007 and a stronger actual-log estimate

For any holomorphic parameter disk j into the same S with |z|<=B THROUGHOUT the disk, the original two full source equations imply, for F=eta w,

    |Re F|<=C_B sqrt(1+|F|)+C_B+log|Q|,
    Q=1+R-2log rho, Re Q>1.

Parseval gives integral |F|^2=2 integral (Re F)^2-Re(F(0)^2). The principal log Q has bounded imaginary part, so its squared integral is bounded uniformly on concentric circles. Squaring the displayed estimate gives

    Y_r^2<=4C_B^2(1+Y_r)+4H_0+|F(0)|^2,
    Y_r=(integral |F|^2)^(1/2).

This proves the stated H2 bound. A007 correctly applies the inequality before taking boundary limits and does not assume a finite first moment of actual N. The whole-disk coordinate hypothesis is indispensable; its boundary-only diagnostic demonstrates a real failure if that hypothesis is removed.

The canonical Q in fact gives every FINITE logarithmic moment, on the original global disk as well as on j. Fix 0<epsilon<1 and take the principal Q^epsilon. Since |arg Q|<pi/2,

    Re(Q^epsilon)>=cos(epsilon pi/2)|Q|^epsilon.

The harmonic mean of the left side on every circle is Re(Q(0)^epsilon). Consequently

    sup_r integral |Q|^epsilon
       <=Re(Q(0)^epsilon)/cos(epsilon pi/2)<infinity. (1)

For every finite p, (log t)^p<=C_(p,epsilon)t^epsilon for t>=1. Equation (1), followed by Fatou at the already available angular limits, yields

    log|Q_b| in L^p for every finite p,
    log(1+|R_b|), log(1+|N|) in L^p for every finite p. (2)

The constants are explicit functions of p, epsilon, Q(0) and the fixed normalization. This improves the logarithmic-deck part of the transfer problem. It still says nothing like E|N|<infinity or an exponential moment of Re R.

## 3. A quantitative original-mu transfer criterion

On a coordinate-bounded disk j, C009/A007 give the full original-source action weight estimate

    log W<=C_B[1+sqrt(1+|w_b|)+log(1+|R_b|)].        (3)

Since w is H2, sqrt(1+|w_b|) belongs to L4(mu_j). By (2) the actual logarithmic deck term also belongs to L4(mu_j). Therefore

    ||log W||_(L4(mu_j))
      <=C_B[1+||w_b||_(L2(mu_j))^(1/2)
                       +||log(1+|R_b|)||_(L4(mu_j))]. (4)

This is stronger than local log W integrability and retains the actual cover and actual source paths.

For a shared regular arrival set E on which the ORIGINAL measure has a density kappa with respect to this local cover measure, dmu=kappa dmu_j, Holder gives the exact transfer estimate

    integral_E log W dmu
      <=||kappa 1_E||_(L^(4/3)(mu_j))
                                      ||log W||_(L4(mu_j)). (5)

If a countable collection of such identified sets covers the original mixed arrivals, a sufficient global condition is the summability of the right sides of (5). This condition states precisely which measure comparison and basepoint constants need control. It is not inferred from the existence of the local covers. If a density or its L^(4/3) norm is unavailable, (5) is only a conditional estimate; no new measure has been substituted for the original mu.

The improvement (4) means that a suitable quantitative comparison could pay the C009 absolute-Fubini interface without a separate guessed coordinate moment. However there is currently no summable comparison of these measures and constants. Local compact collars, where the density and all source data may already be bounded, do not address the countable escape problem. Nor does (5) give a conditional-face holomorphic mean.

## 4. Curved reflection contributes a definite Green term, not just a vague error

The exact reflected field can be compared with the surviving C010 period on any legitimate physical reflection collar. Set

    T(z,w)=U(psi(w),phi(z)), V=-T,
    J_phi(z,w)=psi'(w)phi'(z), delta=U-V=U+T.

Then

    V_zw=-c J_phi V,
    delta_zw+c delta=c(J_phi-1)V, c=k^2/4.          (6)

On the physical slice J_phi=|phi'(z)|^2. Both delta and its normal derivative vanish on the fixed outer arc, but it solves the forced equation

    (Delta+k^2)delta=k^2(J_phi-1)V.                 (7)

Let g=p^{-1}, the ORIGINAL reciprocal incident phase. The characteristic-current identity is now

    d alpha(delta,g)=-2c g(J_phi-1)V dz wedge dw.

Since dz wedge dw=-2i dx wedge dy, for a physical collar region C whose entire reflection is valid,

    integral_(partial C) alpha(delta,g)
          =i k^2 integral_C p^{-1}(J_phi-1)V dA.     (8)

Any crosscuts forming the other sides of C remain in its boundary integral. If, conditionally, the reflection extends over the full physical annulus A between Gamma_- and Gamma_+ and stays in the actual source-free field domain, the outer Cauchy contribution is zero. With both walls individually counterclockwise, (8) becomes

    integral_(Gamma_-) alpha(delta,p^{-1})
         =-i k^2 integral_A p^{-1}(J_phi-1)V dA.     (9)

Thus the nonzero original period -iF(d) is balanced by the reflected-field period and the full forced volume term. Neither term is known to vanish or have an opposite sign. The multiplier p^{-1}V is generally complex, and J_phi-1 can change sign. The reflected V is neither asserted to be an outgoing Helmholtz solution nor assigned a new incident wave.

This is an actual computation of the extra term needed to combine reflection with C010. H2 or log-W integrability can justify appropriate integrals where their domains are available; neither changes the nonzero right side of (8) into zero. The full-annulus hypothesis for (9) is additional and has not been proved for a general mixed correspondence. Without it, the local formula (8) retains its crosscuts.

## 5. What is now exhausted, and what remains executable

The following prescribed calculations have been carried out, rather than deferred: the full mixed Cauchy jump and its source-turn cancellation (C010), the plane-annihilator/original-plane period combination (C011), the complete curved reflection kernel and its first nonzero jet (C012), the Volterra sign check, and the H2-to-original-mu conditional transfer bound (4)-(5). They yield compatible identities and no exclusion of a positive original mixed mass.

There are two distinct interfaces, and paying one does not pay the other. The quantitative action route needs the summable measure comparison in (5). The compact-cycle route, where integrability was already legal, still needs control of the full off-diagonal source correlation or equivalently the appropriate continued reflection/crosscut/volume contribution. No result currently read supplies either control.

An executable additional computation would be to specify an actual coordinate-bounded exhaustion and calculate its harmonic-measure densities and first-entry constants, then test the explicit summability target (5). Another would be a legitimate continuation of (8) to the actual mixed cycle with every crosscut and deck increment retained. These are precise calculations on the given S, not consequences already established by A007 or by reflection. In the absence of such new input, claiming that the three formulas combine to prove M would simply omit (5) or the right side/crosscuts of (8).

First unpaid arrow of the quantitative regularization route: a summable L^(4/3) comparison from the coordinate-bounded covers to the original angular mu. First open arrow of M itself remains exclusion of positive original-mu mixed mass by the complete fixed-source system. This report does not promote author calculations to nonauthor acceptance.

## Reproduction and dependencies

The complete main M_FULL_REFLECTION_DEFECT_009 and A/ACTUAL_SOURCE_COLLAR_HARDY_007 bodies were read and logged with path/hash/full-file range. C010--C012 give the independent computations being combined. All new estimates here follow from the displayed elementary identities; no external theorem is imported. Check the sign dz wedge dw=-2i dA, the positive boundary orientation in (9), the exponent 4/3 dual to 4, and the fractional-power mean in (1). The original q,p,R and actual angular measures are retained throughout.
