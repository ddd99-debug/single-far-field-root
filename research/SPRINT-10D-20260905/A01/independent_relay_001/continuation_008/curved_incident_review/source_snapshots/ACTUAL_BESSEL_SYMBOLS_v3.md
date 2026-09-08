# Actual Bessel symbols and a full reflected-sector bound

Author: /root/azimuthal_audit, GPT-6 Astra/ultra. This new bounded calculation concerns the explicit actual first-radiation formula supplied in `FIRST_BORN_ACTUAL_REDUCTION.md`. It changes neither that frozen source nor any earlier packet. Its conclusions are the local real Mellin representation and reflected upper bound below; a separate, explicitly conditional final section identifies exactly what a uniform ideal Watson theorem would additionally imply.

The unrestricted fixed-plane sound-soft obstacle uniqueness Goal remains unresolved. No obstacle pair or nonlinear continuation is constructed.

## 1. Exact data and notation

Use k=1 and the fixed first two positive zeros a<b of j_1. Put ξ=a/b, β=b²/a, E=1−ξ², C=ξ/(2b²E), χ_a³=b⁴/a, γ_a=2bC/E. All these constants are positive. Set

    D_l=(2l−1)!!,  d_l=l(l−1)/(2(2l+1)),  p_l=(−i)^l.

For sufficiently large integer l, use the actual real standing data

    ν_l=y_l(b)/y_l(a),   e_l^0=ν_l−ν_{l−2},
    Δ_l=j_l(b)−ν_l j_l(a),   v_l=−Δ_l/y_l(a),
    s_l^0=−(Δ_{l−2}+Δ_l)/(2e_l^0).

The explicit first-radiation sequence is

    I_l=−[(Q_v s^0)_l+(v_{l−2}j_{l−2}(a)+v_lj_l(a))/2]/e_l^0,

where

    (Q_v z)_l=[(1+2d_l)v_l+(1+2d_{l−2})v_{l−2}]z_l
             +2d_{l−2}v_{l−2}z_{l−2}+2(1+d_l)v_lz_{l+2}.

Finally

    w_{a,l}^0=I_l+I_{l+2},
    w_{b,l}^0=ν_l w_{a,l}^0+v_l(s_l^0+s_{l+2}^0),
    W_R^0(t)=Σ_{l≥2} p_l w_{R,l}^0 P_l''(t).

All fixed finite-index conventions in the actual source are retained. Every formula involving a quotient in this note is asserted in a sufficiently large tail. The difference between any finite extension of that formula and the prescribed low modes is an explicit finite angular polynomial; it is included in the estimates. Nothing is divided by a vanishing low-index d_l or Bessel value.

Define the exact ideal coefficients, for l≥4,

    g_{a,l}=γ_a d_{l−2} χ_a^{3(l−2)}/[D_{l−3}D_{l−2}D_{l−1}],
    g_{b,l}=ξ^{l+1}g_{a,l}.

Equivalently χ_b³=b³ and γ_b=ξ³γ_a give the same displayed form for g_b. These are the shifted ideal coefficients in the first-Born source, not just their large-l Stirling estimates.

## 2. A local Laplace algebra with the whole error

Call a real tail sequence z_l a member of M if there are a real constant c and a fixed real-entire function ρ(y), consistent for all finite L>0, such that

    z_l=c+∫_0^L ρ(y)e^{−ly}dy+r_{L,l},
    |r_{L,l}|≤C_L e^{−Ll}                         (2.1)

for all sufficiently large integers l. Constants and thresholds may depend on L. Finite initial assignments can always be included by enlarging C_L. In particular z_l→c. An M symbol is not being assigned a convergent full Laplace integral over [0,∞).

M is closed under addition, fixed integer shifts, products, and inversion when c≠0. For a shift l→l+j, replace ρ(y) by e^{−jy}ρ(y); its fixed tail error changes by the harmless factor e^{−Lj}. For products, the new density is cσ+dρ+ρ*σ, where convolution is over [0,y]. The part of the square [0,L]² with y+v>L is bounded in absolute value by C_L e^{−Ll}, so no part of the product integral is lost.

For inversion, solve the real entire Volterra equation

    h+c^{−1}ρ*h=−c^{−2}ρ.                       (2.2)

Its convolution series converges uniformly on every complex disk: the n-fold convolution of bounded functions on the disk has the usual |y|^n/n! bound along the segment 0 to y. Restrictions to different disks agree, proving an entire function. Uniqueness follows from the same estimate for the homogeneous equation. Multiplication of c+∫ρ by c^{−1}+∫h on [0,L] leaves only a convolution integral over y+v>L, hence an O(e^{−Ll}) residual. Since z_l→c≠0, division by the actual z_l proves that its reciprocal satisfies (2.1). This proves an exact local inverse representation and does not assume a zero-free complex-degree interpolation.

Every real rational function of l that is bounded at infinity belongs to M, after assigning its finitely many exceptional integer values. Indeed partial fractions give a real-entire density which is a finite sum of y^{m−1}e^{λy}/(m−1)!. Conjugate poles and coefficients give a real density on the real axis. For large real l its full Laplace integral is exactly the proper rational part; truncating at L leaves O(e^{−Ll}). The constant polynomial part is its limit at infinity.

Let S be the finite linear span of symbols r^l z_l with 0<r≤1 and z∈M. It is closed under addition, products and fixed shifts. It is also closed under multiplication by an M inverse whose limiting constant is nonzero. We do not claim closure under every inverse of an arbitrary S symbol; that stronger assertion is not needed.

For every z∈S and every fixed δ∈(0,1), there is a finite real signed Borel measure μ_δ on [δ,1] such that

    z_l=∫_[δ,1] x^l dμ_δ(x)+O_δ(δ^l).          (2.3)

For an M summand this is x=e^{−y} in (2.1), with the atom cδ_1 and density ρ(−log x)/x. Multiplication by r^l pushes that measure forward under x→rx. If r>δ use (2.1) at lower endpoint δ/r; if r≤δ the entire bounded summand is already O(δ^l). Thus all support remains nonnegative and no alternating factor (−1)^l is introduced.

Near x=1, μ_δ is its atom of mass lim z_l plus a real-analytic density. Other atoms lie at the finitely many fixed r<1. This follows because only r=1 summands meet a sufficiently small neighborhood of 1, and their densities are analytic there. The local density and atom are independent of how far toward zero the representation is truncated. Total variation may grow arbitrarily fast as δ decreases; no uniform assertion in δ is made.

## 3. The actual regular and singular Bessel symbols

Normalize

    J_l(R)=(2l+1)!! j_l(R)/R^l,
    U_l(R)=−R^{l+1}y_l(R)/D_l,
    A_R=R²/4.

The standard complete power series are

    J_l(R)=Σ_{m≥0}(−A_R)^m/[m!(l+3/2)_m],
    U_l(R)=Σ_{m≥0}(−A_R)^m/[m!(1/2−l)_m].        (3.1)

They follow directly by normalizing the spherical Bessel power series; the public primary check is DLMF §10.53, equations 10.53.1–2, https://dlmf.nist.gov/10.53. No complex-order asymptotic or Mellin continuation theorem is used.

For the regular symbol there is an exact finite full-interval density:

    J_l(R)=1+∫_0^1 k_R(x)x^l dx,
    k_R(x)=x^{1/2} Σ_{m≥1}(−A_R)^m(1−x)^{m−1}/[m!(m−1)!].       (3.2)

The beta identity for 1/(l+3/2)_m proves this term by term. The density series converges absolutely after taking its integral, since its absolute values are bounded by a fixed constant times x^{1/2}; hence the exchange is justified. The corresponding Laplace density

    ρ_R^j(y)=e^{−3y/2} Σ_{m≥1}(−A_R)^m(1−e^{−y})^{m−1}/[m!(m−1)!]

is entire in y and real on the real axis. The omitted interval [0,δ] in (3.2) is O(δ^l), so J(R)∈M with limiting constant 1.

For U, the actual local formula is

    U_l(R)=1+∫_δ^1 f_R(x)x^l dx+O_δ(δ^l),
    f_R(x)=Σ_{m≥1} A_R^m x^{−m−1/2}(1−x)^{m−1}/[m!(m−1)!].     (3.3)

Here is the full error argument, retained from the supplied localized proof. For 1≤m≤l the beta integral of the summand is exactly its summand in (3.1). The missing part [0,δ] is at most

    2sqrt(δ) δ^l Σ_{m≥1}(A_R/δ)^m/[m!(m−1)!].

The series portion m=l+s>l in (3.1) is bounded by

    A_R^l/[l!(1/2)_l] Σ_{s≥1}A_R^s/[s!(1/2)_s],

which is O_δ(δ^l) for every δ>0. The additional integrated density portion m>l on [δ,1] is at most

    δ^{−1/2} Σ_{m>l}(A_R/δ)^m/[m!(m−1)!],

also O_δ(δ^l) by its factorial tail. These three quantities cover the whole series, not just the initial positive beta terms. With x=e^{−y}, its fixed density is

    ρ_R^y(y)=A_R e^{y/2} Σ_{j≥0}[A_R(e^y−1)]^j/[j!(j+1)!],

which is real entire. Thus U(R)∈M with limit 1. In particular U_l(a) is nonzero for all sufficiently large l. The density can grow too fast as x→0 to give a finite full-interval measure; the proof asserts only (3.3).

## 4. Exact neighboring difference and standing factors

To avoid conflict with D_l double factorials, introduce the following normalized symbols:

    V_l=U_l(b)/U_l(a),
    E_l^*= [V_{l−2}−ξ²V_l]/E,
    B_l^*=J_l(b)−ξ^{2l+1}V_l J_l(a),
    r_l=1/[(2l−1)(2l+1)].                       (4.1)

V and E^* are in M with limit 1; therefore (E^*)^{-1}∈M. This directly resolves the adjacent-difference denominator:

    ν_l=ξ^{l+1}V_l,
    e_l^0=−E ξ^{l−1} E_l^*.                    (4.2)

There is no cancellation of the nonzero limiting constant E in this formula. Consequently e_l^0 is nonzero throughout a sufficiently large tail. Its reciprocal is a known geometric factor times an M inverse, with the whole local error retained.

The normalized difference B^* is in S and tends to 1. Exact substitution, using only the definitions, gives

    Δ_l=b^l B_l^*/D_{l+1},
    v_l=v_l^{id} v_l^*,       v_l^{id}=a(ab)^l/[D_lD_{l+1}],
    v_l^*=B_l^*/U_l(a),
    s_l^0=s_l^{id}s_l^*,      s_l^{id}=Cβ^l/D_{l−1},
    s_l^*=[B_{l−2}^*+b²r_l B_l^*]/E_l^*.       (4.3)

Both v^* and s^* belong to S and tend to 1. The terms ξ^{2l+1} have not been dropped: they are genuine positive Mellin atoms/delays in S. These terms cannot be replaced by an arbitrary O(1/l) error for a reflected-sector argument.

## 5. All six terms in the actual I_l

Define the bounded rational factors

    A_l=s_l^{id}/s_{l−2}^{id}=β²/[(2l−5)(2l−3)],
    B_l=v_l^{id}/v_{l−2}^{id}
          =(ab)²/[(2l−3)(2l−1)²(2l+1)].          (5.1)

Here A_l and B_l are rational factors, distinct from the operator names in other packets and from B_l^*. All formulas in this section are for sufficiently large l, in particular l≥4. The exact leading normalization satisfies

    g_{a,l}=−2d_{l−2}v_{l−2}^{id}s_{l−2}^{id}/[−Eξ^{l−1}].      (5.2)

Set i_l^*=I_l/g_{a,l}. Expanding the actual formula from Section 1 and dividing by (5.2) gives exactly

    i_l^*=(E_l^*)^{-1} {
      v_{l−2}^*s_{l−2}^*
      + [(1+2d_{l−2})/(2d_{l−2})] A_l v_{l−2}^*s_l^*
      + [(1+2d_l)/(2d_{l−2})] B_l A_l v_l^*s_l^*
      + [(1+d_l)/d_{l−2}] B_l A_l A_{l+2} v_l^*s_{l+2}^*
      + [ξ^{2l−4}/(4C d_{l−2}(2l−5)(2l−3))] v_{l−2}^*J_{l−2}(a)
      + [B_l A_l ξ^{2l}r_l/(4C d_{l−2})] v_l^*J_l(a)
    }.                                                       (5.3)

For example the two source terms follow from

    j_{l−2}^{id}(a)/s_{l−2}^{id}
        =ξ^{2l−4}/[C(2l−5)(2l−3)],
    j_l^{id}(a)/s_{l−2}^{id}=A_l ξ^{2l}r_l/C,

where j_l^{id}(a)=a^l/D_{l+1}. This checks the factor 1/4 in both terms. The preceding four terms retain the exact coefficients in Q_v. No inverse of the full infinite M33 matrix appears in (5.3).

Every rational coefficient displayed in (5.3) is bounded at infinity. The coefficients other than that of the first term tend to zero (the two last terms also retain their positive geometric factors). Sections 2–4 therefore prove

    i^*∈S,   lim i_l^*=1.                       (5.4)

This is a whole-symbol assertion; its proof is not inferred from the pointwise first asymptotic of I_l.

To pass to the actual first-radiation boundary coefficients, put

    R_l=g_{a,l+2}/g_{a,l}
       =χ_a^6 [d_l/d_{l−2}]
         /[(2l−5)(2l−3)²(2l−1)²(2l+1)].        (5.5)

It is a bounded rational factor tending to zero. Exact identities give

    w_{a,l}^0/g_{a,l}=i_l^*+R_l i_{l+2}^*=:h_{a,l},
    w_{b,l}^0/g_{b,l}=V_l h_{a,l}
       +[E B_l A_l/(2d_{l−2}ξ²)]v_l^*
                       [s_l^*+A_{l+2}s_{l+2}^*]=:h_{b,l}.     (5.6)

The extra rational prefactor in the second line is O(l^{−7}). Thus h_a,h_b∈S and both tend to 1.

**Actual-symbol theorem.** For each R=a,b and each δ∈(0,1), there is a finite real signed measure μ_{R,δ} on [δ,1] and a real sequence ε_{R,δ,l} such that, throughout the actual tail,

    w_{R,l}^0=g_{R,l}[∫ x^l dμ_{R,δ}(x)+ε_{R,δ,l}],
    |ε_{R,δ,l}|≤C_{R,δ}δ^l.                   (5.7)

The atom at x=1 has mass exactly 1. In a neighborhood of 1 the rest of the measure has a real-analytic density. All other atoms are at finitely many positive points strictly below 1. The same conclusion holds with I_l and g_{a,l}. This theorem includes the exact normalized j/y quotient, shifts, products, standing source term, and neighboring difference inverse; it is not an arbitrary allowed symbol model.

## 6. Exact angular kernel and reflected-sector estimate

The following complete ideal kernel identity is given in Section 6 of the first-Born source and is repeated here to specify precisely the angular dependence. Put n=l−2,

    dμ(u)=8(1−u²)^{3/2}du/(3π),  −1≤u≤1,
    B(z)=(1/3)Σ_{ω³=1}exp(3ω z^{1/3}),
    P_7(n)=n(n−1)(2n−1)(n+1)(n+2)(n+3)(n+4)/48,
    H(z)=P_7(z∂_z) E[B(zU_1U_2U_3)],            (6.1)

where the independent beta variables have parameter pairs (1/3,1/6), (2/3,5/6), (1,1/2). The sum of three exponentials is single-valued entire. Its coefficients follow from (3n)!=3^{3n}n!(1/3)_n(2/3)_n. The beta moments and

    P_{n+2}''(t)=3(5)_n/n! ∫[t+u sqrt(t²−1)]^n dμ(u)

then verify the identity by absolutely convergent series. In particular for x∈[0,1],

    K_{R,x}(t):=Σ_{l≥4}p_l g_{R,l}x^lP_l''(t)
       =−3γ_R x² ∫ H(−iχ_R³x[t+u sqrt(t²−1)]/8)dμ(u).        (6.2)

The x² factor is necessary because l=n+2. In general K_{R,x}(t) is not K_{R,1}(xt); no such false factorization is used.

Let h(z)=3 max_{w³=z}Re w. From (6.1), uniformly on the whole plane,

    |H(z)|≤C(1+|z|)^{7/3}exp(h(z)).             (6.3)

Indeed h(z)≥0, scaling its argument by U_1U_2U_3∈[0,1] cannot enlarge h, and P_7 contributes only a fixed polynomial in z^{1/3}. Also

    h(z+η)≤h(z)+3|η|^{1/3}.                     (6.4)

For any root w of z+η, the product of its three distances from the roots of z is |η|; at least one distance is ≤|η|^{1/3}. Taking real parts proves (6.4), with no branch choice.

For |t|=r>2 choose sqrt(t²−1)=t sqrt(1−t^{−2}), so t+u sqrt(t²−1)=(1+u)t+O(r^{−1}) uniformly in u. Fix any φ_0<π/2 and write t=r exp(i(−π/2+φ)), |φ|≤φ_0. Equations (6.3)–(6.4) give, uniformly in x∈[0,1],

    |K_{R,x}(t)|≤C(1+r)^M
       exp{3(χ_R³x/4)^{1/3} r^{1/3}
                         cos[(π−|φ|)/3]+C r^{−1/3}}.        (6.5)

All constants can be chosen uniformly on this fixed closed reflected sector. At bounded r they can simply be enlarged.

Apply (5.7) coefficientwise in the entire series. On compact t sets the interchange with the finite signed measure is justified by absolute convergence. The exact result is

    W_R^0(t)=∫_[δ,1]K_{R,x}(t)dμ_{R,δ}(x)+E_{R,δ}(t)+P_R(t), (6.6)

where P_R is the fixed finite-mode polynomial. Absolute summation of the full angular expansion, including all lower Legendre terms, gives

    |E_{R,δ}(t)|≤C_δ(1+r)^M
               exp{3(χ_R³δ/4)^{1/3}r^{1/3}+o(r^{1/3})}.     (6.7)

One can obtain this directly from (6.2) with its argument replaced by the positive bound χ_R³δ(2r+1)/8: the ideal coefficients are nonnegative, and |P_l''(t)| is bounded by its complete Gegenbauer integral. Thus the arbitrary sign of the tail ε does not matter. The independent error function in (6.7) belongs to E_3 and therefore also E_2, with an arbitrarily small order-1/3 growth constant obtained from its explicit triple-factorial prefactor. This is not an inference that a generic arbitrary-small exponential-type error has lower order. Multiplication by a standing exponential-type factor and transfer of the completed product do not automatically preserve this smaller class.

Choose any fixed δ<1/8. Then the exponent in (6.7) is strictly smaller than the right side of (6.5) at x=1 throughout this reflected sector, since cos[(π−|φ|)/3]≥1/2. The finite total variation in (6.6) and (6.5) prove the unconditional uniform bound

    limsup_{r→∞} r^{−1/3} log|W_R^0(r e^{i(−π/2+φ)})|
       ≤3(χ_R³/4)^{1/3}cos[(π−|φ|)/3].          (6.8)

Uniformity means that for every η>0 a constant C_η gives the corresponding bound with η added to the coefficient of r^{1/3}, simultaneously for |φ|≤φ_0. In particular

    limsup_{T→∞}T^{−1/3}log|W_a^0(−iT)|≤(3/2)(b⁴/(4a))^{1/3},
    limsup_{T→∞}T^{−1/3}log|W_b^0(−iT)|≤(3/2)(b³/4)^{1/3}.    (6.9)

This is a result for the actual first-radiation formula. The sign-alternating O(1/l) countertest in the first-Born source does not belong to the same symbol class with the asserted positive-support representation and small geometric error, and therefore does not invalidate (6.8).

**Full-field corollary.** The complete first-Born theorem proves W_R−W_R^0∈E_7, that is, |W_R(t)−W_R^0(t)|≤C exp(A(1+|t|)^{1/7}). Its logarithm divided by r^{1/3} tends uniformly to zero. Since the bound in (6.8) has a strictly positive coefficient throughout the stated sector, the same uniform bound (6.8), including (6.9), holds for the complete actual W_R. This corollary uses the full first-Born remainder proof and its dependencies, not a verifier verdict. It does not alter the explicit-symbol proof for W_R^0.

## 7. Exact interface for an ideal one-root Watson theorem

This section is conditional, and is not needed for (5.7) or (6.8). It precisely states how the endpoint atom would pass an ideal asymptotic to the actual function.

Suppose on a fixed closed sub-sector strictly to one side of the reflected Stokes ray, the ideal K_{R,1}(t) is eventually nonzero, has a lower bound r^{−M}exp(c_0 r^{1/3}) for some c_0>0, and the completed ideal angular kernels obey, for some δ>0 and c,C>0,

    |K_{R,x}(t)/K_{R,1}(t)|
          ≤C exp[−c r^{1/3}(1−x)]  for δ≤x≤1.   (7.1)

Assume this same δ also satisfies 3(χ_R³δ/4)^{1/3}<c_0. Equivalently, an ideal theorem valid on every compact scaling interval may first supply such a δ and then (7.1) on that interval. No estimate on a smaller unassumed interval is used.

A usual uniform one-root Watson formula, including the Mellin scaling x, implies these conditions. They are stated here as conditions to be proved by the ideal-kernel analysis, not as consequences of a coefficientwise O(1/l) asymptotic.

Under (7.1), (5.7) gives

    W_R^0(t)/K_{R,1}(t)=1+O(r^{−1/3}).          (7.2)

To prove it, isolate the atom of mass 1 at x=1. On [1−η,1] the remaining density is bounded, and the integral of the right side of (7.1) is O(r^{−1/3}). All other atoms and density are separated from 1, so their finite total variation contributes an exponentially small ratio. Use the same δ specified in the hypothesis, which already satisfies 3(χ_R³δ/4)^{1/3}<c_0; the full geometric remainder in (6.7) and finite polynomial are then exponentially smaller than the assumed ideal lower bound. The same argument is uniform throughout the fixed sub-sector. The same ratio estimate holds with W_R in place of W_R^0 when the full-field E_7 remainder just stated is included, because it is exponentially small relative to the assumed ideal lower bound. No derivative estimate for (7.2) is asserted without an additional holomorphic-sector argument.

Thus the symbol analysis supplies both an unconditional reflected upper bound and a precise endpoint-preserving interface. The uniform ideal Watson theorem, its differentiated version if needed, and the actual completed two-radius/# contrast remain separate tasks. In particular (6.8) alone proves neither a nonzero leading contrast nor the full second-order obstruction.
