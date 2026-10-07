# Actual first-radiation Mellin symbols and reflected growth

Fix a<b to be the first two positive zeros of the spherical Bessel function j_1, and use the exact coefficient-one-plane first-order data specified in the accompanying full first-Born proof. Let ξ=a/b, C=ξ/[2b²(1−ξ²)], χ_a³=b⁴/a, γ_a=2bC/(1−ξ²), χ_b³=b³, γ_b=ξ³γ_a, D_l=(2l−1)!!, and d_l=l(l−1)/[2(2l+1)]. For l≥4 define

    g_{R,l}=γ_R d_{l−2}χ_R^{3(l−2)}/[D_{l−3}D_{l−2}D_{l−1}].

For all sufficiently large integer l define the real sequences by the exact formulas

    ν_l=y_l(b)/y_l(a),  e_l^0=ν_l−ν_{l−2},
    Δ_l=j_l(b)−ν_l j_l(a),  v_l=−Δ_l/y_l(a),
    s_l^0=−(Δ_{l−2}+Δ_l)/(2e_l^0),
    (Q_v z)_l=[(1+2d_l)v_l+(1+2d_{l−2})v_{l−2}]z_l
             +2d_{l−2}v_{l−2}z_{l−2}+2(1+d_l)v_lz_{l+2},
    I_l=−[(Q_v s^0)_l+(v_{l−2}j_{l−2}(a)+v_lj_l(a))/2]/e_l^0,
    w_{a,l}^0=I_l+I_{l+2},
    w_{b,l}^0=ν_l w_{a,l}^0+v_l(s_l^0+s_{l+2}^0).

The fixed finite-mode real conventions of the full first-Born proof are retained wherever a tail quotient is undefined. The conclusions allow any such fixed finite extension, whose angular contribution is a polynomial. In particular I_l is the actual first-radiation formula, not an arbitrary sequence with a matching leading asymptotic. Write

    W_R^0(t)=Σ_{l≥2}(−i)^l w_{R,l}^0 P_l''(t),
    K_{R,x}(t)=Σ_{l≥4}(−i)^l g_{R,l}x^lP_l''(t),  0≤x≤1.

The following unconditional conclusions hold.

1. For each δ∈(0,1), each of the three normalized tail sequences I_l/g_{a,l}, w_{a,l}^0/g_{a,l}, w_{b,l}^0/g_{b,l} equals the l-th moment of a finite real signed measure on [δ,1], plus an error bounded by C_δδ^l. The measure has an atom of mass exactly 1 at x=1, a real-analytic density in a neighborhood of 1, and only finitely many other atoms, all at positive points below 1. This includes the exact normalized Bessel/Neumann quotient, all shifted products, and the inverse of the adjacent difference e_l^0.
2. For every φ_0<π/2 and every η>0 there is a finite constant C_η such that for R=a,b, all sufficiently large r, and |φ|≤φ_0,

       |W_R^0(r e^{i(−π/2+φ)})|
         ≤C_η exp{[3(χ_R³/4)^{1/3}cos((π−|φ|)/3)+η]r^{1/3}}.

   In particular the negative-imaginary-ray limsup constants are at most (3/2)(b⁴/(4a))^{1/3} and (3/2)(b³/4)^{1/3}, respectively. All Legendre terms and all geometric coefficient remainders are included.
3. The same bounds hold for the full actual phase-changing fields W_R in the first-Born theorem, using its proved whole-series remainder W_R−W_R^0∈E_7, where E_7 means a bound C exp(A(1+|t|)^{1/7}). This step uses the full first-Born remainder proof, not a verifier label.
4. The respective signed endpoint densities in conclusion 1 are (a²−4b²)/4, (a²−4b²)/4, and −3b²/4. Thus these are the exact 1/l corrections. The normalized outer product J_{b,l}^0 f_{b,l}^0, with J_{b,l}^0=1/[b²y_l(b)²] and f_{b,l}^0=ν_l(s_l^0+s_{l+2}^0), has the same first density −3b²/4 relative to the exact ideal product specified in `FIRST_ENDPOINT_COEFFICIENTS.md`. No completed-load cancellation is inferred solely from that equality.

There is also a separately conditional interface. On a fixed closed sub-sector to one side of the negative-imaginary Stokes ray, suppose the exact ideal K_{R,1} is eventually nonzero, |K_{R,1}(t)|≥r^{−M}e^{c_0r^{1/3}} for c_0>0, and for one and the same δ with 3(χ_R³δ/4)^{1/3}<c_0,

    |K_{R,x}(t)/K_{R,1}(t)|≤C e^{−c r^{1/3}(1−x)},  δ≤x≤1.

Then W_R^0/K_{R,1}=1+O(r^{−1/3}) uniformly on that sub-sector. With the stated E_7 remainder the same holds for W_R/K_{R,1}. The ideal uniform one-root/Watson hypotheses are not proved in this packet and are not prerequisites of unconditional conclusions 1–4.

This packet does not prove a nonzero actual completed contrast, rapid-decay failure for the full second-order defect, existence of a second-order shape continuation, or the unrestricted fixed-plane obstacle uniqueness Goal. It makes no native verification or obstacle-realization claim.
