# Separate higher-order research note: exact first-order tail and quadratic load

Author derivation after the first-order packet was frozen.
No second-order numerical calculation or obstruction theorem is claimed.
This note does not change either first-order proof.

Use precisely the notation of COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md,
except write ξ=a/b for the radius ratio and β=b/ξ=b²/a.
The infinite first-order coefficients already constructed there satisfy
the asymptotic formula

    Y_j = C (−i)^j β^j/(2j−3)!! [1+O(1/j)],
    C = ξ/[2b²(1−ξ²)] > 0,                              (1)

as j tends to infinity through either parity. In particular this is
a nonzero asymptotic for the actual infinite solution, not a statement
about a finite truncation.

To verify it, for each fixed positive z the exact integral/power series
and positive Hankel-square bounds in the frozen proof give

    j_j(z)=z^j/(2j+1)!! [1+O(1/j)],
    h_j(z)=−i(2j−1)!! z^(−j−1) [1+O(1/j)].

The sign of y_j used here can be justified without a branch assumption:
on 0<z≤b the bound for j_j is eventually smaller than the leading
lower bound for |h_j|, so y_j cannot vanish there; its small-z sign
is negative. The estimates are uniform on the fixed interval [a,b].
Consequently

    e_j = ξ^(j−1)(ξ²−1)[1+O(1/j)],
    R_(j−2) = (−i)^(j−2)b^(j−2)/
                  [2(2j−3)!!] [1+O(1/j)],
    R_j/R_(j−2)=O(1/j²).

The correction involving τ_j j_j(a) in R_j is smaller than its
j_j(b) term by O(ξ^(2j+1)). Hence q_j has the quotient asymptotic
R_(j−2)/e_j. The frozen tail-row estimate gives

    |S_j−q_j| ≤ 30j H_(j−2)^* ||S||∞.

Dividing this estimate by the above nonzero asymptotic for |q_j|
leaves at most a fixed exponential times a polynomial divided by
(2j−5)!!, which tends to zero faster than every geometric sequence.
Thus S_j/q_j→1 with an error negligible compared with 1/j.
Also S_(j+2)/S_j=O(1/j²). Substitution of Y_j=S_j−S_(j+2)
now gives (1), with its displayed constant and phase.

Equivalently, comparison with j_j(β) gives

    Y_j = C(2j+1)(2j−1)(−i)^j j_j(β)[1+O(1/j)].          (2)

This displays the effective first-order tail scale β=b²/a, which
is larger than b. It does not by itself determine the indicator
function of an entire angular sum, or prove that any quadratic
combination of such sums has a nonzero leading coefficient.

There is also an exact useful reduction of the actual quadratic load.
For the additive first-order field W_p=plane+V, let t=θ_z,
s²=1−t², and at either sphere R write

    W_p(Rθ)=s² conjugate(K_R(t))+Ψ² K_R(t),
    ∂r W_p(Rθ)=P_R(t)+Ψ² L_R(t),
    f_R=−[Ψ K_R+conjugate(Ψ)conjugate(K_R)]/κ_R.

Here, with T_l(R)=h_l(R)/h_l(a) and λ_l(R)=h_l'(R)/h_l(R),

    K_R=Σ_(l≥2)T_l(R)Y_l P_l'',
    L_R=Σ_(l≥2)λ_l(R)T_l(R)Y_l P_l'',

and P_R is the exact derivative of the azimuth-zero part of W_p.
If T_R^(0) denotes the outgoing sphere DtN restricted to azimuth zero,
then

    P_R=T_R^(0)(s² conjugate(K_R))+G_R,
    G_R=∂r plane−T_R^(0)(plane|_R)
       =Σ_(l≥0) [−i(2l+1)i^l/(R² h_l(R))]P_l(t).       (3)

The last equality is exactly the spherical Wronskian
j_l h_l'−j_l' h_l=i/R², with no asymptotic replacement.

Multiplying the actual fields gives

    Q_R=f_R∂rW_p
      =−κ_R^−1 {
          conjugate(Ψ)conjugate(K_R)P_R
          +Ψ[K_R P_R+s²conjugate(K_R)L_R]
          +Ψ³ K_R L_R }.                              (4)

Thus the central m=1 phase forcing, after division by Ψ in that
single smooth sector, is exactly

    −κ_R^−1 Im[K_R P_R+s²conjugate(K_R)L_R].             (5)

Formula (4) is globally expressed in Cartesian angular coordinates;
the factors are entire functions of t. It does not discard a pole
condition. In particular a prospective second-order solution must
still satisfy the full smooth boundary equation, not only (5).
For interpolation W=W_p−U_0, Q acquires the additional term
−κ_R f_R Ψ, which is a real multiple of κ_R Ψ and is absorbed
by the real second-order displacement. Formula (5) is unchanged.

The root's m=1 resonant compatibility is a conserved annular flux
identity; it must not be counted again as a new obstruction.
For nonresonant high degrees the actual coefficient test has to use
the full load (3)–(5), including cancellations between the two
quadratic terms and the physical plane residual G_R.
Neither the asymptotic (1) nor an upper bound for products rules
out such cancellations. Establishing a nonzero asymptotic for the
two-radius combination of (5), strong enough to contradict outgoing
smoothness, remains an open step in this note.
