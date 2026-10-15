# Exact coefficient control in the small-A inner scaling

Status: author research, not independently service-verified. RH_MODE: RETHLAS_ONLY.

## Target under test and precise scope

The actual functions are those in `results/c138/AXIAL_ENTIRE_FUNCTION_001.md` and `COORDINATOR_AXIS_CURRENT_TEST_002.md`:

    Q_l(z)=sum_{m=0}^l (l+m)!/[m!(l-m)!] (z/2)^m,
    a_l(A)=(2l+1)j_l(A)/h_l(A),
    F_A(z)=1+i z sum_{l>=0} a_l(A)Q_l(i z),
    G_A(z)=F_A(z)/(1-Az),
    H_A(z)=|G_A(z)|^2-z^2 Im(conj(G_A(z))G_A'(z)).

The quotient G_A is entire, because the actual outer boundary gives F_A(1/A)=0. The positive-axis field is f_A(t)=exp(it)F_A(1/t), and its radial current is (1-A/t)^2 H_A(1/t). The proposed all-A inequality H_A(z)<0 for every z>1/A is not proved or refuted here.

This note instead proves an exact locally uniform coefficient limit and a strict phase-current estimate for that limit. It implies a sign for the actual full field on compact ranges of w=A^2 z for sufficiently small A. The stated small-A scope is an output limitation; it is not inserted into the frozen target T_sph.

## Dependencies

The exact sphere formula and its entire convergence are supplied in the two named author notes and are reconstructed from C059's complete radial proof. The elementary all-degree lower bound for |h_l(A)| below is proved in `helper_stream/RESULT.md`, Lemma 2. All other calculations are given here. No outside paper or claimed whole-target acceptance is a premise.

## Lemma 1: an all-A first coefficient and explicit positive lower bound

For every A>0,

    Im G_A'(0)=sum_{l>=0}(2l+1)j_l(A)^2/|h_l(A)|^2
       >= sin^2 A+3(sin A-A cos A)^2/(A^2+1)>0.                    (1)

Indeed G_A'(0)=A+i sum_l a_l(A), and Re a_l=(2l+1)j_l(A)^2/|h_l(A)|^2. The l=0 and l=1 terms give the displayed lower bound. They cannot both vanish: sin A=0 would imply A cos A !=0 for A>0. The full tail is nonnegative and remains present. Absolute convergence follows from C059's fixed-A factorial bound.

Equation (1) is actual coefficient positivity, but z=0 is outside the target interval z>1/A. No continuation of its sign to that interval is assumed.

## Lemma 2: exact entire limit with every mode controlled

Define d_l=(2l-1)!! with d_0=1 and

    g(w)=sum_{l>=0} (i w)^l/d_l,
    Ghat_A(w)=G_A(w/A^2).

Then, as real A tends to zero from above,

    Ghat_A(w) -> g(w)                                               (2)

locally uniformly on the entire complex w plane, together with every fixed derivative in w.

### Proof, including a uniform all-mode majorant

For 0<A<=1 the exact regular radial series gives

    |j_l(A)| <= A^l/(2l+1)!! exp(A^2/[2(2l+3)])
               <= exp(1/6) A^l/(2l+1)!!.

The positive finite Hankel modulus polynomial in RESULT.md has final coefficient d_l^2, so

    |h_l(A)| >= d_l A^(-l-1).

Consequently, uniformly for all l>=0 and 0<A<=1,

    |a_l(A)| <= exp(1/6) A^(2l+1)/d_l^2.                           (3)

For any fixed R>0 and |w|<=R, the finite-polynomial top-term comparison gives

    |Q_l(i w/A^2)| <= d_l (R/A^2)^l exp(2A^2/R).

It follows that every summand in

    A F_A(w/A^2)=A+(i w/A)sum_l a_l(A)Q_l(i w/A^2)

obeys the summable bound

    |(i w/A)a_l(A)Q_l(i w/A^2)|
       <= exp(1/6+2/R) R^(l+1)/d_l.                                (4)

The ratio of successive terms R^l/d_l is R/(2l+1), so the majorant converges for every fixed R. This is a bound on the complete infinite series, not a mode cutoff.

For each fixed l the radial leading coefficients and the leading coefficient of Q_l give

    a_l(A)=i A^(2l+1)/d_l^2 (1+o(1)),
    A^(2l)Q_l(i w/A^2) -> d_l(i w)^l.

Hence the lth summand in (4) converges uniformly on bounded w sets to -w(i w)^l/d_l. Dominated convergence yields

    A F_A(w/A^2) -> -w g(w)                                        (5)

uniformly on every complex compact set.

On a circle |w|=R and for A<R/2,

    Ghat_A(w)=A F_A(w/A^2)/(A-w) -> g(w)

uniformly, since A-w stays bounded away from zero. Each Ghat_A is entire; its apparent singularity w=A is removable by the exact outer boundary identity. Applying the maximum-modulus bound to Ghat_A-g on the disk bounded by this circle extends the uniform convergence to the disk, including w=0 and w=A. Cauchy's integral formula on a slightly larger disk then gives convergence of each fixed derivative. These elementary holomorphic estimates apply to the already entire functions; they do not discard a possible zero of G_A. This proves (2).

## Lemma 3: exact strict phase-current inequality for the limiting coefficients

For every real w>0,

    J_g(w):=Im(conj(g(w))g'(w))>0.                                (6)

More precisely, if R(w)=|g(w)|^2, then

    R(w)>1,
    J_g(w)>(R(w)-1)/2>0.                                          (7)

### Proof

The exact coefficient recurrence (2l-1)/d_l=1/d_(l-1) gives

    2w g'(w)=(1+i w)g(w)-1.                                      (8)

The removable value at w=0 is fixed by g(0)=1. Define

    I(w)=integral_0^1 exp(i w(1-u^2)/2)du.

Expanding the exponential and using

    integral_0^1(1-u^2)^m du=2^m m!/(2m+1)!!

gives the exact entire identity

    g(w)=1+i w I(w).                                             (9)

The integral identity follows by one integration by parts and induction, starting at m=0; both sides of (9) have the same everywhere-convergent power series.

For real w>0, equation (8) yields

    w R'(w)=R(w)-Re g(w).                                       (10)

The first three coefficients of g give R(w)=1+w^2/3+O(w^4), so R(w)>1 for all sufficiently small positive w. Wherever R>1, Re g<=sqrt(R)<R, and (10) implies R'>0. Therefore R cannot return to 1 at a later finite positive w: if it had a first return, it would be strictly increasing on the entire intervening interval. Thus R>1 for all w>0.

Taking the imaginary part after multiplying (8) by conj(g) gives

    J_g(w)=R(w)/2+Im g(w)/(2w)=(R(w)+Re I(w))/2.                  (11)

For real w, the integrand defining I has modulus one, so |I(w)|<=1. Since R>1, equation (11) gives J_g >=(R-1)/2>0. In fact Re I>-1 because the integrand is continuous and equals 1 at u=1, so the first inequality in (7) for J_g is strict as written. This proves the exact positive phase current for every positive real w, with no numerical evaluation.

## Proposition: a strict actual axial-current sign in the inner scaling

Let K be any compact subset of (0,infinity). There exists A_K>0 such that, for every real 0<A<A_K and every w in K,

    z=w/A^2>1/A,
    H_A(w/A^2)<0.                                                (12)

Equivalently the actual complete positive-axis sphere field has strictly negative radial current and is nonzero at t=A^2/w in this regime.

### Proof

Since G_A'(w/A^2)=A^2 Ghat_A'(w), the exact undivided expression is

    A^2 H_A(w/A^2)
      =A^2|Ghat_A(w)|^2-w^2 Im(conj(Ghat_A(w))Ghat_A'(w)).          (13)

Lemma 2 gives uniform convergence of Ghat_A and Ghat_A' on a complex neighborhood of K. Consequently the right side converges uniformly on K to -w^2 J_g(w). By Lemma 3 this continuous limit has a strictly negative maximum on the compact set K. Therefore (13) is negative for all sufficiently small A, uniformly on K. Reducing A_K further to be less than min K ensures w>A, equivalently z>1/A. The exact identity J_A(t)=(1-Az)^2H_A(z), with its nonzero real squared factor in this range, proves the current assertion. If the field were zero, its current would be zero, contradicting strict negativity.

## Scope, failed continuation and the first unproved inequality

The global axial route still requires the following *actual-coefficient* inequality:

    |G_A(z)|^2 < z^2 Im(conj(G_A(z))G_A'(z))
                  for every A>0 and every real z>1/A.             (14)

The uniformity proved above is only for w in a fixed compact subset of (0,infinity) as A tends to zero. It does not cover arbitrary fixed A, w tending to infinity, or the outer region w near A. Exchanging these quantifiers would be an unsupported step. Neither coefficient positivity at z=0 nor the complete scaled limit justifies that exchange. Thus (14), not an entire-function reformulation, is the first unproved inequality in this targeted continuation.

No false line of (14) has been exhibited. No upper- or lower-half-plane zero-free classification of G_A is assumed. A zero in the upper half-plane would contribute positively to a logarithmic phase derivative on the real axis, so it must not be mislabeled a counterexample to the needed positive-phase orientation.

## Reproducibility and review status

Reproduction requires the exact spherical radial series and finite Hankel polynomial from C059, the explicit coefficient bound (3), the termwise bound (4), and the coefficient recurrence (8). All estimates and sign arguments are symbolic. No floating-point value, truncation certificate, parameter search, or hidden numerical experiment is involved. The neighboring exact algebra checker checks the finite Hankel formula used to derive the modulus polynomial; it is not substituted for the all-degree proof or this limiting argument.

This is author research and has not undergone new independent service verification. The frozen all-frequency obstacle theorem remains unresolved.

Terminal verdict: CHECKPOINT
