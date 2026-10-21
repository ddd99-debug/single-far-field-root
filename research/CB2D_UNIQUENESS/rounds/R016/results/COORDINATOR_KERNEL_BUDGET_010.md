# Full-kernel pointwise residual conversion at the same source event

2026-10-21, R016. AUTHOR_RESEARCH, not independently reviewed. This is a quantitative supporting estimate for the actual event, not an original-source exclusion or a completed event certificate. It uses note 009's full continuous inverse bound, not a discrete inverse or a new physical incidence.

Keep exactly note 009's t interval, b bracket and original graph. Write delta for the shorter angular difference in [0,pi], ell=length(Gamma). Direct elementary geometry, with exact scalar checks in the accompanying script, gives

    Rmax<8.621, speed<10.75, sqrt(ell)<8.22,
    |gamma(theta)-gamma(s)|>3.44 delta,
    |gamma''|<47.15,
    |nu(theta).(gamma(theta)-gamma(s))|/|gamma(theta)-gamma(s)|^2<2.

For the last bound use Taylor's integral remainder at theta, whose linear term is tangential, and divide by the squared chord lower bound. The comparison 47.15/(2*3.44^2)<2 is rational. It applies to all pairs, including nonlocal chords, and limits at the diagonal.

Let z=|x-y| and Phi=i H0^(1)(z)/4. The classical amplitude monotonicities stated in Section 2 of the [same Chandler-Wilde--Monk paper](https://www.personal.reading.ac.uk/~sms03snc/CWMonkSIMA2008.pdf) are used here: |H0| decreases on the positive axis and z|H1|^2 does not increase. These are external special-function facts, not newly proved R016 theorems. The scalar series checks give |H0(1)|<1 and |H1(1)|<1.

For 0<z<=1, the convergent integer-order Bessel series also give the following deliberately loose bounds without singular evaluation:

    |H0(z)| < 1.3+.65 |log z|,
    z |H1(z)| <1.2.

Details: |J0|<=1 and |J1|<=z/2 by their decreasing alternating series. Put w=z^2/4. The harmonic-number series obeys sum H_j w^j/(j!)^2 <= w exp(w), and its order-one analogue is at most (z/2)(2w+1)exp(w). Use log2-gamma_E<.117, exp(1/4)<1.285 and z^2|log z|<.185. These yield |Y0(z)|<.28+.65|log z| and z|Y1(z)|<1.04. Together with z|J1(z)|<=.5 the latter implies the displayed 1.2 bound. The accompanying exact rational computation encloses the finite r=1 series, with the complete alternating remainder, and verifies every stated geometry/norm comparison. Coarse pi/Euler brackets come from the inherited C001 constants; log2 follows its elementary atanh series.

For z>=1, monotonicity gives |H0(z)|<1 and z|H1(z)|<sqrt(z). As z<2Rmax<4.16^2, the full wall kernel therefore satisfies

    |partial_nu_x Phi(x,y)|<2.08,
    |Phi(x,y)| <= .325+.1625 L(z),
    L(z)=max(0,-log z).

The chord bound and speed upper bound pay the near-diagonal logarithm exactly:

    integral_Gamma L(|x-y|)^2 ds_y
      <= 2*10.75 integral_0^(1/3.44) log(3.44 u)^2 du
      = 4*10.75/3.44 <3.536^2.

Consequently, uniformly for every x and the entire t interval,

    ||Phi(x,.)||_2 <.325*8.22+.1625*3.536<3.25,
    M_B =sup_x ||partial_nu_x Phi-iPhi||_2
        <2.08*8.22+3.25<21.

Insert this into note 009's exact second-kind identity for e=q-q_N and r=rhs-Aq_N:

    ||e||_infinity <=2||r||_infinity+28 M_B ||r||_2
      <5000 ||r||_infinity.                              (C0)

The norm is for the full actual density, with both phases; normal evaluation, arclength Jacobians and all layer tails remain. The strict coefficient before rounding to 5000 is 120884/25. A rigorously bounded continuum residual below 5e-10 would therefore give a full source error below 2.5e-6. If, separately, the declared approximate density's deviation from C002's linear map were uniformly below 5e-7 on the original parameter/wall rectangle, note 009's less restrictive 3e-6 topological test would certify an actual source zero there.

Neither of those last two uniform inequalities is asserted. Shifted samples around 1e-10 and the nine local Taylor remainders around 2e-8 are discovery only. The exact output coefficient vector must be declared, its entire source residual integrated/enclosed, and parameter interpolation/special-function/rounding errors retained. This note closes a continuous-inverse and kernel-row budget conditionally on its cited standard facts; it does not close the full event gate. Source winding, complete NN complement, asymmetric spectral compensation, all-wall matching, U/B/general branches and a certified near-root remain at their earlier statuses.
