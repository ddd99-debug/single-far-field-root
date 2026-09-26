# Separate follow-through: finite translated copies cannot localize the ray

RH_MODE=RETHLAS_ONLY. This is a restricted auxiliary-repair test, separate from the frozen v1 packet. It is not an exclusion of arbitrary physical obstacles or arbitrary global corrections.

## Attempt and exact claim

The explicit half-shell repair has an unbounded logarithmic ray. A concrete attempted repair is to combine finitely many translated, phase-shifted copies so that their far ray tails cancel while the angular terms responsible for the zero-face repair remain. A unit plane wave or any other function smooth near those far rays may also be added.

Let z1,...,zN be distinct real centers on the x3-axis, k>0, rj=|x-zj e3|, and

    Yj(x)=-log(1+(x3-zj)/rj),
    fj(r)=(Aj sin(kr)+Bj cos(kr))/r,

with arbitrary complex Aj,Bj. Let R be smooth on a neighborhood of a sufficiently distant negative-axis tail. Then

    F=R+sum_j fj(rj)Yj

can extend continuously across that tail only if every Aj=Bj=0. Consequently no finite combination at distinct centers cancels the ray while retaining any of these angular corrections. Copies at the same center must first be combined into their aggregate Aj,Bj; zero aggregate coefficients cancel that center's angular correction everywhere.

The original half-shell terms c sin(k(r-a))/r are contained in this statement by expanding the phase. Each radial particular solution A(r) is smooth near the far ray away from its center and belongs to R. An added coefficient-one plane wave also belongs to R. Thus the test actually reaches the proposed finite-copy localization operation.

## Proof

Fix t below all centers, put rho=sqrt(x1^2+x2^2), and sj=zj-t>0. As rho tends to zero,

    rj=sj+rho^2/(2sj)+O(rho^4),
    Yj=-2 log(rho)+log(2sj^2)+O(rho^2),
    fj(rj)=fj(sj)+O(rho^2).

Hence the coefficient of log(rho) in F is -2 sum_j fj(zj-t). Continuity across every point of the tail forces

    sum_j [Aj sin(k(zj-t))+Bj cos(k(zj-t))]/(zj-t)=0                 (1)

throughout an open real interval. Define

    Pj=exp(ik zj)(Bj/2+Aj/(2i)),
    Qj=exp(-ik zj)(Bj/2-Aj/(2i)),
    P(t)=sum_j Pj/(zj-t),             Q(t)=sum_j Qj/(zj-t).

Equation (1) becomes exp(-ikt)P(t)+exp(ikt)Q(t)=0. The functions are meromorphic, so the identity theorem extends this relation off their finitely many poles. Set t=iy and let y tend to positive infinity:

    P(iy)=-exp(-2ky)Q(iy).                                         (2)

A nonzero rational function has a nonzero power-law leading asymptotic on the imaginary axis. The right side of (2) is exponentially small times a power-law function. Thus P must be identically zero, then Q must also be identically zero. Their simple poles are distinct, so each residue Pj,Qj is zero. The two equations at each center imply Aj=Bj=0. This proves the claim.

For finitely many parallel translated rays, first group the copies by their supporting line. Different lines have disjoint small neighborhoods on a sufficiently distant tail, so cancellation must occur independently within each group. The same proof applies. For finitely many rotated rays, tails on different supporting lines are again eventually locally disjoint. Coincident eventual rays form the collinear groups already treated. Thus finite rotations do not create another cancellation mechanism.

## Exact replay and limitation

ray_localization_test.py executes the finite-pole coefficient step with exact Fraction arithmetic for several center sets. The proof of exponential-versus-rational independence is the displayed analytic argument, not a numerical comparison. The test concerns a specific finite family of auxiliary singular fields. It gives no density, completeness, compactness, or reduction theorem for all physical corrections.

The attempted finite-copy repair therefore fails before the zero walls or outgoing condition can be checked. A successful physical continuation, if one exists for some other local construction, must have a different global field structure. The first original physical arrow remains exactly the one in RESULT.md; no new original-theorem claim follows from this failure.
