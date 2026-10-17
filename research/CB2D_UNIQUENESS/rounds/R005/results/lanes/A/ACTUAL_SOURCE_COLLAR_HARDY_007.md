# R005 A007: a genuine actual-source Hardy estimate on coordinate-bounded disks

Status: AUTHOR_RESEARCH. This is a scoped positive estimate and an exact globalization failure. It concerns the same original source, same S, canonical R and both coefficient-one reciprocal plane phases. It does not prove M or global action integrability. A001--A006 and the stage-two checkpoint remain preserved.

## 1. Statement, dependencies and hypotheses

Let j:Delta -> S be ANY holomorphic map into the unchanged actual normalization. Write z,w,R for its pulled-back coordinates. Suppose that |z|<=B on the WHOLE parameter disk, for some finite B. Then w belongs to H2 of this disk:

    sup_(0<r<1) integral |w(r exp(it))|^2 dt/(2pi) < infinity.    (1)

There is a bound depending only on B, the fixed original source and geometry, w(0), and log Q(0), where

    Q=1+R-2 log rho,       Re Q>1.

The reflected assertion holds with z,w interchanged. There is no bound on the arriving deck integer, no proper projection assumption, and no a priori boundedness of the OTHER coordinate. In particular the assertion applies to a disk uniformization of any coordinate-bounded subdomain of S, even if the other coordinate has unbounded range there.

The complete source bound is reconstructed in main M_ATOMIC_COORDINATE_BALANCE_001, section 1. Its exact ingredients are the complete J,E,E^c and logarithmic integrals of R002 I/GLOBAL_PRODUCT_SOURCE_GROWTH_002; the actual q and original interior identity are unchanged. C/ACTION_MULTIPLIER_CRITERION_009 is author input, independently recalculated below. Main M_GLOBAL_ACTION_REGULARIZATION_SCREEN_005 is the original failed global estimate. The actual R and cover are the R002 M004 objects. All these bearing bodies have been fully read, with paths/hashes in the reading ledger. No external theorem from the searches is imported.

The fixed source representation is

    U=p-L, U#=p^(-1)-M, p=exp(lambda z+eta w),
    L=integral [E(t_a)-J(t_a)(R+l_a(z)+l_a*(w))/(4pi)] q(a) ds,
    M=integral [E^c(t_a)-J(t_a)(R+l_a(z)+l_a*(w))/(4pi)] bar(q(a)) ds,
    t_a=(z-a)(w-bar(a)), lambda eta=-k^2/4.

On S the TWO original equations give L=p and M=p^(-1). On the physical interior the original Sq=p identity gives the analogous ii identities; no mixed point is identified with that interior. No arbitrary density or supplementary illumination is used.

## 2. Complete source bound, including the actual log

For A0 containing the compact source, set T=(|z|+A0)(|w|+A0). The positive series for J and the harmonic-number series for E,E^c give

    |J(t)|<=exp(k sqrt(|t|)),
    |E(t)|+|E^c(t)|<=C(1+|t|) exp(k sqrt(|t|)).

The normalized source logarithms l_a and l_a* have uniformly bounded absolute source integrals over the whole exterior: near the source diagonal this follows from the uniformly integrable arclength logarithm; away from it, compactness and the zero-winding normalization at infinity apply. Thus the entire FULL layer, including its actual R coefficient, obeys

    |L|+|M| <= C(1+T)(1+|R|) exp(k sqrt(T)).

Using BOTH original reciprocal phases at each interior point of j(Delta), and taking logs, yields

    |Re(lambda z+eta w)|
       <= k sqrt(T)+C+log(1+T)+log(1+|R|).             (2)

Because |z|<=B on this entire disk and eta is fixed nonzero, (2) implies, with F=eta w,

    |Re F| <= C_B sqrt(1+|F|) + h,
    h=C_B+log|Q|.                                    (3)

Here log(2+|w|) is absorbed into the square-root term. Also 1+|R|<=C|Q| since Re Q>1; the actual deck has therefore been bounded by Q, not deleted. Constants may be enlarged to make h positive.

Equation (3) holds at EVERY interior parameter point. It is stronger than the analogous inequality at almost every angular endpoint. This interior scope is indispensable in the next calculation.

## 3. Log-Q control and an elementary Parseval absorption

Choose the principal C0=log Q. It is holomorphic because Re Q>1, and

    Re C0=log|Q|>=0,             |Im C0|<pi/2.

For any holomorphic f and any circle radius r, the Taylor series or Parseval identity gives

    integral |f-f(0)|^2 = 2 integral |Im(f-f(0))|^2
                       = 2 integral |Re(f-f(0))|^2.   (4)

Applying this to C0, the bounded imaginary part gives

    sup_r integral |C0|^2 <= |C0(0)|^2+2 pi^2.

In particular sup_r integral h^2 <= H0<infinity with H0 depending only on C_B and C0(0). This reproduces the needed C009 estimate without assuming any moment of N or w.

For F itself, the equally exact identity is

    integral |F|^2=2 integral (Re F)^2-Re(F(0)^2).

Let Y_r=(integral |F(r exp(it))|^2)^(1/2). Square (3), use the last identity and Cauchy--Schwarz to obtain

    Y_r^2 <= 4 C_B^2 (1+Y_r)+4 H0+|F(0)|^2.         (5)

The positive solutions of Y^2<=aY+b are bounded by (a+sqrt(a^2+4b))/2. Hence (5) gives a bound independent of r. This proves (1).

For completeness, no boundary-value shortcut is used in this absorption. The circle integrals are finite at each r before the estimate. The resulting uniform bound makes the squared Taylor coefficients summable. Their L2 Fourier series is the radial L2 limit of F; the Poisson approximation or the usual bounded-disk angular theorem then identifies it with the angular limit almost everywhere. Alternatively Fatou suffices for the asserted boundary moment wherever angular limits have already been established. Thus

    integral sqrt(1+|w_b|) < infinity

for THIS disk's normalized angular measure. This is a consequence of the interior estimate, not an inference from finite angular values or from an L1 coordinate logarithm.

## 4. What this pays for C009, on precisely this cover

Use C009's finite canonical characteristic paths with actual integer turns. Let W be its specified absolute kernel/source action weight, extended by 1 on boundary portions where that particular mixed action is not defined. On the source face with bounded z, the complete path bounds give

    log W <= C_B[1+sqrt(1+|w_b|)+log(1+|R_b|)].       (6)

Polynomial coordinate and sheet factors are already included in the last terms or absorbed into the square root. The two-phase bound (2) pays the plane factor at the endpoint. Cauchy endpoint pieces remain integrable along the transverse path as in the full R004 proof. The other face within this domain has bounded w on its physical source wall and bounded z by hypothesis, leaving only the logarithmic deck term. Thus (1), log-Q control and (6) give

    integral log W dmu_j < infinity.                (7)

The measure here is explicitly the normalized boundary measure of j's parameter disk. If j is the original global R003 disk and its z coordinate is globally bounded, then mu_j IS the original mu and this would pay the indicated global weight interface. Such global coordinate boundedness is not available.

If instead j uniformizes a component of {|z|<B} in S, (7) is a legitimate bound for that component's cover. It handles all its OTHER-coordinate growth, rather than just a compact set of endpoints. It does not identify its angular probability with a restriction or renormalization of the original global mu.

If desired, the C009 outer construction on this particular disk gives a nonzero bounded holomorphic multiplier with boundary modulus 1/W. Its construction does not prove descent to S. It also supplies no conditional-face holomorphic mean and no sign for the full off-diagonal quadratic action.

## 5. Exact globalization obstruction

On the original global disk only the boundary statement that at least one coordinate is on a source wall is known almost everywhere. In the interior both coordinates can be arbitrarily large. The original global bound is (2), with sqrt((|z|+A0)(|w|+A0)); it is NOT (3) with one universal constant C_B. Therefore (5) cannot be run globally by inserting a bound on z that holds only on a selected mixed boundary face.

Exhausting a positive-mass mixed collar by coordinate-bounded subdomains gives potentially many local covers and estimates of the form (5). Their constants contain w at the local basepoint and log Q there. Neither a summable comparison of their harmonic measures with original mu nor a summable bound for those constants has been proved. A finite local common-root correspondence (A003) supplies neither comparison. Maximal continuation can leave the coordinate-bounded region through an artificial level curve, encounter corners, or approach another-coordinate infinity while its actual deck varies. Such exits cannot be erased from a stopping argument.

Thus the first unpaid line for THIS quantitative route is a global transfer of (7) to the original mu, or another original-source estimate proving integral log W dmu<infinity directly. This is not stated as a necessary route to M. Even a successful transfer would leave the mixed jump and sign/correlation problem separate.

## 6. Exact diagnostic for the invalid boundary-only Hardy inference

This example tests ONLY the proposed analytic inference from boundary direction confinement, logarithmic integrability and finite sheet to a half-power moment. It is not an actual source, not a common-zero component, and not an obstacle counterexample. It is not asserted to satisfy (2) throughout a disk.

Let

    v(zeta)=1/(1-zeta),          F(zeta)=i v(zeta)^2.

Since Re v>1/2, |F|>1/4 throughout the disk. Thus F is a holomorphic coordinate avoiding a fixed disk. For zeta=exp(it), t!=0, put y=(1/2)cot(t/2). Then

    v_b=1/2+i y,
    F_b=-y+i(1/4-y^2),
    |F_b|=1/4+y^2,
    |Re F_b|=|y|<=sqrt(|F_b|).

The endpoint direction restriction is therefore exactly as strong as the square-root part of (3). The angular limit is finite except at one point, log^+|F_b| is integrable, and

    integral sqrt(|F_b|) dt = infinity,

because sqrt(|F_b|) is comparable to 1/|t| near zero. A holomorphic logarithm is log F=i pi/2-2 log(1-zeta); its imaginary part is bounded, so its actual integer relative to principal argument is bounded. No heavy deck is responsible for the divergence. The map is even univalent: squaring is injective on Re v>1/2, whose negatives lie outside that half-plane.

The missing interior inequality is visible explicitly. Along zeta=1-epsilon+i epsilon, which is inside the disk for small epsilon,

    F=-1/(2 epsilon^2),
    |Re F|=1/(2 epsilon^2),       sqrt(|F|)=1/(sqrt(2)epsilon).

Adding O(log(1/epsilon)) cannot repair (3) there. This is why the actual interior two-phase source bound on a coordinate-bounded disk yields (1), while boundary confinement alone does not. It also shows that membership in a routine class with finite angular limits, or even univalence, cannot be substituted for the needed moment estimate.

## 7. Reproduction and status

Reproduce the full source bound with its R term, take logarithms of BOTH reciprocal phases, keep the whole-disk coordinate hypothesis, and apply the two elementary Parseval identities before taking boundary limits. For the diagnostic use v_b=1/2+(i/2)cot(t/2) and the indicated interior path. No numerical claim is made.

Native search 005 and web fallback 003 were saved with actual returns. They suggested general Hardy/Nevanlinna topics but supplied no applicable imported theorem; the estimates and diagnostic above are proved directly. This remains AUTHOR_RESEARCH and requires separate review before any promotion.

First open arrow for M: the complete original fixed-source equations exclude positive original angular-mu mass of same-S mixed collars.

Terminal verdict: CHECKPOINT.
