# A nonlinear positive-frequency wall-jet constraint for actual order-two switches

Round R002, role X1, RH_MODE=RETHLAS_ONLY. This is a necessary finite-jet condition on an actual two-phase pair. It does not assume analytic walls, a convergent reference solution, or continuation outside the true fluid union. It does not exclude the whole order-two branch, let alone X2.

## Statement and hypotheses

Suppose an actual smooth two-phase switch has smaller real-phase order m=2 and larger order n>2. The R001 angle and order statements imply alpha=pi/2 and n is even. Rotate and scale the real phases so that their leading terms are

    u_2=Im z^2=2xy,   v_n=Im z^n.

Write kap=k^2>0. The homogeneous Helmholtz jets of u through degree four are uniquely expressible as

    u_2=Im z^2,
    u_3=A Re z^3+B Im z^3,
    u_4=C Re z^4+D Im z^4
            -(kap/12)(x^2+y^2) Im z^2.

Then the necessary nonlinear identity is

    C=(5/2) A B.                                        (18.1)

Equivalently, if the two original smooth complete walls are written near the switch as

    y=f_2 x^2+f_3 x^3+O(x^4),
    x=g_2 y^2+g_3 y^3+O(y^4),

then

    f_3=g_3=2 f_2 g_2.                                 (18.2)

The equations are statements about actual wall jets, not independently assigned cell eigenfunctions. The same k is used for both phases.

## Why formal common divisibility is legitimate here

The two complete smooth wall germs are transverse, and both actual phases vanish on them. Their Taylor series therefore vanish on both formal wall series. The formal change from physical x,y to two defining functions of these walls has invertible linear part. In those formal coordinates, both u and v are divisible by the product of the two coordinates. Since u begins with 2xy, its remaining factor is a formal unit. Consequently

    v=u R

in the real formal power-series ring. This assertion uses only jets of the actual fields and walls. It claims neither analytic divisibility at the vertex nor convergence of R. For m>2 the remaining factor of u need not be a unit, which is why this proof is not silently extended to higher m.

## Exact coefficient scheme

Every formal Helmholtz solution is uniquely determined by its real harmonic coefficients. The radial completion of Re z^ell or Im z^ell is multiplication by

    A_ell(r^2)
       =sum_{j>=0} (-kap/4)^j ell! r^(2j)/[j!(ell+j)!]. (18.3)

This follows by applying the Laplacian to each homogeneous term; hence it is an algebraic identity for jets, with no convergence hypothesis needed.

To impose v=uR degree by degree, suppose all lower degrees have been fixed. At total degree N, subtract the known contributions sum_{j>=3} u_j R_(N-j) from the radial completion of v's already fixed harmonic coefficients. The two still free harmonic coefficients of v_N multiply Re z^N and Im z^N. The remainder must be divisible by u_2=2xy, so its coefficients of x^N and y^N must vanish.

If N is odd, those two harmonic coefficients solve the two conditions uniquely. If N is even, the Re coefficient cancels the x^N term, the Im coefficient remains free, and one compatibility residual remains at y^N. The quotient of the remaining polynomial by 2xy then determines R_(N-2).

At N=n+2 this residual vanishes identically. At N=n+4 the exact residual is

    kap beta_n [C-(5/2)AB],                             (18.4)

where

    beta_n=(-1)^(n/2) n(n-2)(n+6)
                  /[30(n+1)(n+3)].                    (18.5)

In particular beta_n is nonzero for every even n>2. Since actual common divisibility makes the residual zero and kap>0, (18.1) follows.

## Proof of the residual formula for every even n

Assign weight j-2 to each free harmonic coefficient of u_j, weight N-n to a harmonic coefficient of v_N, and weight two to kap. The residual at degree n+4 is a polynomial of weight four. At kap=0 it vanishes for arbitrary u harmonic data: write u=Im F(z), F=z^2+..., and construct v as the imaginary part of a real-coefficient formal series in F, beginning with F^(n/2). Its next real coefficient realizes any free Im v_(n+2) coefficient. Therefore the residual is divisible by kap.

The remaining weight-two expression can only involve C,D, the free Im v_(n+2) coefficient tau, kap, A^2, AB and B^2. The coefficients of D,tau and kap vanish because when A=B=C=0 and all other u harmonic coefficients are zero, arbitrary D and tau are realized by sums of the axis-vanishing modes (18.3).

The A^2 coefficient also vanishes. With u containing only Im z^2 and A Re z^3 harmonic data, the full formal Helmholtz u is odd in x. Its other zero wall is a formal even graph y=f(x). The exact formal Cauchy recurrence in draft 015, with x and y interchanged, constructs a second formal Helmholtz solution vanishing on this graph and odd in x, with leading term Im z^n. Hence this case has zero residual for all A and kap. The same argument with the variables exchanged eliminates B^2. This use of the Cauchy recurrence is purely formal; it does not invoke realization of a divergent series.

It remains to compute the C and AB coefficients.

### The C coefficient

Linearize at the axis pair u=Im z^2 A_2 and v=Im z^n A_n, using the u perturbation Re z^4 A_4. On the x axis the common-wall displacement condition is

    delta v=(n/2) x^(n+2) A_n A_4/A_2.

The leading harmonic coefficient of delta v is therefore (n/2) Re z^(n+2). At degree n+4 its required additional Re coefficient is

    t_n=(n kap/8)
             [1/3-1/5-1/(n+1)+1/(n+3)]
       =kap n(n-2)(n+6)/[60(n+1)(n+3)].

The y-axis sign of the required trace is (-1)^(n/2-1), whereas Re z^(n+4) has sign (-1)^(n/2) there. After the x-axis cancellation the residual is 2(-1)^(n/2)t_n=kap beta_n. This proves (18.5).

### The AB coefficient: an exact positive-k family

Use a local conformal coordinate eta=s+it and the polynomial physical map

    z=eta+gamma eta^2,   gamma=gamma_R+i gamma_I.

Its derivative is nonzero near zero. The pulled-back physical Helmholtz operator is

    Delta_eta+kap |1+2gamma eta|^2,

and its potential separates exactly:

    |1+2gamma eta|^2
      =[1/2+4gamma_R s+4|gamma|^2 s^2]
       +[1/2-4gamma_I t+4|gamma|^2 t^2].

Let S_lambda and T_lambda solve the two scalar equations

    S''+[kap(1/2+4gamma_R s+4|gamma|^2s^2)-lambda]S=0,
    T''+[kap(1/2-4gamma_I t+4|gamma|^2t^2)+lambda]T=0,
    S(0)=T(0)=0,  S'(0)=T'(0)=1.

Their coefficient recurrences produce analytic functions: for a polynomial coefficient a_0+a_1 s+a_2 s^2, the recurrence divides the next coefficient by (j+2)(j+1), and a geometric majorant on a sufficiently small disk closes directly. The same majorant is uniform for lambda in a bounded small disk, permitting parameter differentiation. No external PDE existence theorem is being imported.

The physical pullbacks of S_lambda T_lambda solve the SAME Helmholtz equation and vanish on BOTH COMPLETE images of the axes. Put u=2S_lambda T_lambda. For r=(n-2)/2, use

    v=(n!/r!) partial_lambda^r(S_lambda T_lambda).

The leading term of partial_lambda^r(S_lambda T_lambda) is

    (r!/n!) Im eta^n,

as is seen by multiplying the leading lambda coefficients of the two ODE series. Thus u and v have precisely the required orders 2 and n and are independent.

The inverse coordinate starts eta=z-gamma z^2+2gamma^2 z^3+..., so its square is z^2-2gamma z^3+5gamma^2 z^4+.... The degree-four contribution of 2ST in eta is a combination of Im eta^4 and |eta|^2 Im eta^2. Consequently

    A=-2gamma_I,  B=-2gamma_R,
    C=10gamma_R gamma_I=(5/2)AB.

Choose gamma_R gamma_I nonzero. Since this exact family must have zero residual, and its C coefficient is already known to be kap beta_n, the AB coefficient is -(5/2)kap beta_n. This completes the proof of (18.4).

The same weight argument proves the earlier degree n+2 residual vanishes: after its harmonic kap=0 part vanishes, it is kap times a constant, and the axis pair makes that constant zero.

## Translation to actual wall geometry

Substitution of y=f_2x^2+f_3x^3+... and x=g_2y^2+g_3y^3+... into the u jets gives

    f_2=-A/2,  g_2=B/2,
    f_3=g_3=-C/2+3AB/4.

Using (18.1) proves (18.2). For example, two curved circles meeting orthogonally have nonzero f_2,g_2 and zero f_3,g_3, so they fail this necessary order-two switching condition. This example is only a local intermediate exclusion, not a construction or exclusion of a physical obstacle pair in every order.

## Exact computation and reproducibility

The independent multivariate rational calculation in src/check_common_factor_020.js retains A,B,C,D and all free u harmonic coefficients through degree six, kap, and the free Im v_6 coefficient tau. It obtains at n=4:

    residual_6=0,
    residual_8=(8/105) kap C-(4/21) kap AB.

The full intermediate quotient and v coefficient polynomials are saved in raw/check_common_factor_020.json. src/check_common_factor_021.js repeats the same exact scheme for a supplied even n; its saved return checks n=4,6,8,10,12 and agrees with (18.5). Replace its N0_PLACEHOLDER token by the desired integer and execute the file body as a JavaScript function. Arithmetic is BigInt rational polynomial arithmetic; there is no floating-point threshold. Earlier numerical-parameter exact rational diagnostics are preserved in src/check_common_factor_018.js and 019.js with their raw returns.

The general proof above is independent of extrapolating those finite tests. Native search 016 returned no applicable result and is not a dependency.

## Scope and first unpaid line

This is a nonlinear necessary compatibility condition for actual smooth original walls in the m=2 branch. It genuinely uses two phases and kap>0; it disappears at kap=0. The separable family also shows that the condition admits pairs with BOTH wall curvatures nonzero. Thus it cannot be promoted to exclusion or to forced straightness.

The first unpaid line remains the control of all higher nonlinear compatibilities and flat freedom, with convergence/actual realization distinguished from formal algebra. In particular this finite jet constraint does not repair the failed finite-free-coefficient premise in draft 015, does not yield an analytic reference, and does not settle any m>2 switching branch.
