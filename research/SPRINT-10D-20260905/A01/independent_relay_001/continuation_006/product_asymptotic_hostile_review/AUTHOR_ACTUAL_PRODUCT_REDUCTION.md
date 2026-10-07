# Actual second-order central load: exact cancellation and carrier asymptotics

Bounded author-side research, continuation006. The first-order packet is
unchanged. This note proves an exact reduction of the actual central load
and growth of its two forward carrier functions. It does not prove
noncancellation of the full two-radius defect, or a second-order obstruction.

## 1. Exact load and real DtN commutator

Use the exact infinite first-order solution from
../shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md.
Write ξ=a/b, β=b²/a, Ψ=θ_x+iθ_y, t=θ_z and s²=1−t².
At R=a,b put κ_R=j_1'(R), and write

    K_R(t)=Σ_(l≥2)Y_l [h_l(R)/h_l(a)] P_l''(t),
    L_R(t)=Σ_(l≥2)λ_l(R)Y_l[h_l(R)/h_l(a)]P_l''(t),
    λ_l(R)=h_l'(R)/h_l(R)=C_l(R)+iJ_l(R).

For an entire function F, F#(t)=conjugate(F(conjugate(t))).
Let C_R^(0) be the real diagonal operator with eigenvalues C_l(R)
in the P_l basis, and let C_R^(2) have the same eigenvalues in the
P_l'' basis. The latter convention means the physical m=2 factor
s²e^(2iφ) is factored out. Define J_R^(0),J_R^(2) similarly.
All functions to which these operators are applied here have
supergeometrically decaying angular coefficients, so every series
and product below converges on each compact complex t set.

The actual derivative of the azimuth-zero part is

    P_R=(C_R^(0)+iJ_R^(0))(s² K_R#)+G_R,
    G_R=Σ_(l≥0) [−i(2l+1)i^l/(R²h_l(R))]P_l(t).       (1)

The Wronskian proves (1) exactly, including its phase.
The central m=1 forcing in the positive basis
sqrt(1−t²)P_l'(t) is the entire real-on-real function

    q_R(t)=−[K_R P_R+s²K_R# L_R
                  −K_R# P_R#−s²K_R L_R#]/(2iκ_R).    (2)

Its Legendre-derivative coefficients are the q_R,l appearing in the
independent range audit. The interpolation correction −U_0 changes
the full quadratic load by a real multiple of κ_R Ψ and leaves (2)
unchanged.

Define the real-coefficient commutator

    D_R F=C_R^(0)(s²F)−s²C_R^(2)F.                    (3)

Splitting (2) by (1) gives exactly q_R=q_R^C+q_R^J+q_R^G, where

    q_R^C=−[K_R D_R K_R#−K_R# D_R K_R]/(2iκ_R),

    q_R^J=−[K_R J_R^(0)(s²K_R#)
                +K_R# J_R^(0)(s²K_R)
                +s²K_R# J_R^(2)K_R
                +s²K_R J_R^(2)K_R#]/(2κ_R),

    q_R^G=−[K_R G_R−K_R# G_R#]/(2iκ_R).             (4)

These signs follow by conjugating the factor i in each radiation term.
In particular the large symmetric real-DtN contribution cancels
identically. It is incorrect to estimate that contribution from one
of its two products alone.

The triangular identity for Q_m=s²P_m'' gives the exact polynomial
formula

    D_R(P_m'') =
      2 Σ_(0≤j<m, j≡m mod 2)
         (2j+1)[C_j(R)−C_m(R)]P_j.                  (5)

Its degree is at most m−2. The degree-m term in C_R^(0)Q_m has
canceled exactly against C_m Q_m. Formula (4), not a heuristic
principal-symbol product, is the real part that remains to analyze.

## 2. Exact forward-carrier asymptotics

The actual infinite coefficients obey the asymptotic proved in
../shape_incidence_continuation/HIGHER_ORDER_ASYMPTOTIC_NOTE.md:

    Y_l=C(−i)^l β^l/(2l−3)!! [1+O(1/l)],
    C=ξ/[2b²(1−ξ²)]>0.                              (6)

For R=a define z_R=β and A_R=C; for R=b define z_R=b and A_R=Cξ.
Since h_l(b)/h_l(a)=ξ^(l+1)[1+O(1/l)], the coefficients of K_R
are A_R(−i)^l z_R^l/(2l−3)!![1+O(1/l)].

The following asymptotics hold for the actual entire functions:

    K_R(iT)=−2A_R z_R³ T exp(z_R T)[1+O(1/T)],

    D_R K_R(iT)=−4A_R z_R²/R exp(z_R T)[1+O(1/T)],

    (D_R K_R)(iT)/K_R(iT)
              =2/(R z_R T)[1+O(1/T)],   T→+∞.      (7)

Here the errors may be complex; the nonzero leading terms are real.
They assert growth of these individual functions, not of q_R or N.

Here are direct details avoiding an unsupported transfer from
coefficient size to directional growth. Let
c_l=(2l)!/(2^l(l!)²), the leading coefficient of P_l.
At iT every term of i^(2−l)P_l''(iT) is nonnegative.
The ratios of successive lower powers are bounded by
l/(2mT²), so for l≥2,

    P_l''(iT)=i^(l−2)l(l−1)c_lT^(l−2) E_l(T),
    1≤E_l(T)≤exp(l/(2T²)).                          (8)

Thus all leading terms from (6) have the same negative phase.
The identity

    c_l/(2l−3)!!=(2l−1)/l!

reduces their sum to

    −A_R T^−2 Σ_(l≥2)(2l−1)l(l−1)(z_RT)^l/l!
      =−A_R[2z_R³T+3z_R²]exp(z_RT).                (9)

The E_l(T) factor changes this by a relative O(1/T): its upper
bound merely replaces z_RT by z_RT exp(1/(2T²)).
The coefficient error O(1/l) in (6) also changes the weighted
exponential sum by a relative O(1/T). Finitely many coefficients
contribute only a polynomial and hence do not affect (9).
This proves the first line of (7).

For the second line, the exact derivative recurrence and the
large-order Hankel bounds give

    C_l(R)=−(l+1)/R+O(1/l).

In (5), the highest term is therefore
2(2l−3)(2/R+O(1/l))P_(l−2). Lower terms have successive even
degree drops; at iT their total relative size is O(1/T²) in the
exponentially relevant window l comparable to z_RT.
Indeed |C_j−C_l|≤M_R(l−j+1) for all j≤l and
c_j/c_(l−2) is bounded by a constant times
2^(j−l+2)sqrt(l/(j+1)); the geometric factor T^(j−l+2)
makes the lower even-degree sum O(1/T²).
The finitely many low modes and the tails of the weighted
exponential sum can be bounded by the same positive sums used
in (8)–(9).

The exact leading-coefficient ratio is

    c_(l−2)/c_l=l(l−1)/[(2l−1)(2l−3)].

Thus the highest term of D_R(P_l'') is, relative to P_l''(iT),
2[C_(l−2)−C_l]/(2l−1)
=2/(Rl)[1+O(1/l)]. Weighted summation in (9) replaces 1/l
by 1/(z_RT)[1+O(1/T)]. This proves the other lines of (7).

## 3. The remaining cancellation is explicit

At points iT where K_R is nonzero, (4) can be written exactly as

    q_R^C(iT)=−K_R(iT)/(2iκ_R) ·
       [D_R K_R#(iT)
             −((D_R K_R)(iT)/K_R(iT))K_R#(iT)].    (10)

Although (7) controls the quotient in (10), it does not supply a
lower bound for its bracket. Neither (6) nor (7) rules out
substantial cancellation in that bracket. The radiation and plane
terms in (4) must also be included.

Moreover the entire defect relevant to an outgoing second derivative is

    N(t)=Σ_(l≥2)[Re(τ_l)q_a,l−q_b,l]P_l'(t).

The Re(τ_l) multiplier acts on the product's output coefficients.
It cannot be moved separately onto its two input factors. Its
leading geometric factor ξ^(l+1) compresses the inner forward
carrier scale β to ξβ=b, which is exactly the outer scale.
Therefore unequal single-radius carrier exponents do not, by
themselves, exclude cancellation in N.

In the leading homogeneous model, replacing transfer multipliers by
ξ^(l+1) and C_l by −(l+1)/R suggests a useful sign: the commutator
product has output degree two below the uncanceled product, and
its relative two-radius factor is ξ^5 κ_a/κ_b<0.
The derivatives κ_a and κ_b have opposite signs at these successive
j_1 zeros. This model suggests reinforcement. It is not a theorem
about N: subleading transfer terms acting on the slowly growing
conjugate factor and the possible cancellations in (10) have not
been bounded here. The model must not replace those estimates.

## 4. Exact scope of the bounded numerical test

The accompanying new probe evaluates the actual finite first-order
central functions on the imaginary t axis. It does not repeat the
root's large-degree coefficient test. It retains all C,J,G terms
in (4) and records their recombination residual.
Both runs used existing Python/Arb and exited zero; no package was
installed. Neither run encloses the error from the infinite
first-order angular tail, so neither is an existence or growth
certificate.

The first run used cutoff 384 at T=1,2,4,8,16. At the inner sphere
T=16 suffered severe cancellation error from this finite truncation:
log|K_a#(16i)| was about 160.27 and log|q_a(16i)| about 373.02.
The single follow-up at cutoff 768, restricted to T=8,16, changed
those to 36.39 and 252.76. Both cutoffs agreed at T=8.
The initial apparent large value is preserved and expressly not
accepted as an approximation to the infinite function.

At cutoff 768 the inner T=8 and 16 values give
log|K_a| about 112.07 and 218.92, while log|K_a#| is about
28.71 and 36.39. The corresponding outer q values have log
magnitudes about 86.13 and 155.99. These observations suggest a
forward exponential carrier times a slower conjugate contribution,
but they prove no growth law. No additional numerical queue is
proposed on the strength of these point values.

The independent range theorem says a smooth outgoing second
derivative would force N to have at most order-one-half growth.
This note neither establishes that condition nor disproves it.
The open step is a nonzero lower bound for the actual two-radius
combination of (4), with its slowly growing factors and transfers.
The unrestricted original inverse-obstacle Goal remains unresolved.
