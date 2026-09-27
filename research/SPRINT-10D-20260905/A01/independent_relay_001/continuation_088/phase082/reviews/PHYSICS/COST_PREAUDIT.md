# Physical cost candidate: independent pre-audit

Status: awaiting complete forthcoming R1 nonlinear proof and explicit binding. This note is not acceptance of that candidate.

RH_MODE=RETHLAS_ONLY. Independent NONAUTHOR PHYSICS. No previous review verdict is inherited. Read current R1 finite-cutoff addendum and the required R4 radial high-eigenspace seed, plus the complete Kirsch1993 Section 2 proof as staged under R4. No current full nonlinear proof has yet been supplied to this reviewer.

## Physical Taylor obligation

For real normal graphs over two fixed separated reference balls, the expected actual full far-field difference is

    F(h,epsilon)=Lh+epsilon D+R(h,epsilon),
    ||R||_L²(S²)<=C(delta²+|epsilon|delta),

where delta is the fixed C^(2,beta) graph norm, D is the actual incidence derivative at the fixed geometries, and L uses the original radial seed's actual q_a,q_b. The entire incident family is exactly (1-epsilon)I0+epsilon p_d. Its affine dependence produces no standalone epsilon² term.

Kirsch1993 Theorem2.1 and its following Frechet remark supply the first derivative and the boundary condition -h q. They must not be cited alone as a quadratic-remainder theorem. A sufficient carrying argument is: extend each graph by a bounded linear collar extension equal to zero near a fixed containing sphere; pull the truncated exact-outgoing variational problem onto its fixed reference exterior; prove C² dependence of coefficient matrices/Jacobians and their inverses in operator norm; use invertibility at the reference field to obtain a uniformly C² solution map; recover the complete far field by a bounded fixed-sphere trace map. With norm-small graphs, this gives uniform constants independent of their angular content. This is the obligation to check in R1's full proof.

The derivative uses material-outward normals on BOTH balls, not the shell's inward normal on its inner boundary. For a seed with kb-ka=m pi,

    q_a=A exp(-ix)/a,
    q_b=(-1)^m A exp(-ix)/b.

Thus exp(ix)q_j is real and nonzero. Arbitrary graph h_j remains REAL; its first physical boundary loading is constrained to -h_j q_j. A pair of arbitrary complex layer densities would not be a substitute.

## Exact residual inversion to check

For a selected zonal degree l, put j_x=j_l(x), y_x=y_l(x), j_y=j_l(y), y_y=y_l(y). Let C be the normalized incident coefficient, T_a=u+iv the normalized outgoing coefficient, and E=e_r+i e_i=T_b-T_a its actual residual difference. Both real wall equations imply

    [[j_x,y_x],[j_y,y_y]] [Z,u]^T=[0,-r]^T,
    Z=Im C+v, r=e_i j_y+e_r y_y.

If Delta_l=j_x y_y-j_y y_x is nonzero, then

    Z=y_x r/Delta_l,   u=-j_x r/Delta_l,
    Re(exp(ix)v_a(a))
       =Re C j_x+Im C y_x-r(j_x²+y_x²)/Delta_l.

Consequently residual-to-inner-control amplification is bounded by a fixed physical factor times

    |H_l(y)| |H_l(x)|² / |Delta_l|.

This explains a possible cubic double-factorial estimate, but DOES NOT prove it. The full proof needs a quantitative determinant bound, not only the high-l energy nonresonance criterion. The residual here must come from the full actual nonlinear far-field error through the exact far-field/Hankel normalization. It is not freely chosen mode loading.

## Exponent and parity checks

With F_l=(2l-1)!! and F_l=epsilon^(-t+o(1)), the anticipated dominant forced control is epsilon^(1-t+o(1)). To exceed delta=O(epsilon^gamma) requires t>1-gamma. To make the delta² F_l³ error negligible requires t<gamma-1/2. The epsilon delta F_l³ term additionally requires t<gamma/2.

For 3/4<gamma<1, t<gamma-1/2 already implies t<gamma/2, so the proposed interval works. For gamma>=1, reduce to any gamma0 in (3/4,1) below gamma, or explicitly choose t satisfying all three inequalities. Ignoring the mixed epsilon delta term for arbitrarily large t would be a gap in the stated exponent selection.

Choosing only one surviving parity introduces no terminal obstruction, but the proof must handle the factorial spacing: F_(l+2)/F_l=(2l+3)(2l+1). This gives polynomial overshoot, hence epsilon^(o(1)), rather than an exact equality F_l=epsilon^-t. All constants of form C^l must likewise be shown to be epsilon^(-o(1)); strict exponent margins are essential.

## Scope

If proved, the result excludes exact full-data matches in specified shrinking graph neighborhoods of an AUXILIARY radial matched seed as the coefficient-one plane is turned on. It need not assume a differentiable path, and could exclude isolated matching sequences at that rate. It does not exclude slower approaches, remote configurations, arbitrary original same-data pairs, or the fixed plane endpoint epsilon=1. The source's full resonant shell E is retained; it cannot be replaced by a simple radial line.
