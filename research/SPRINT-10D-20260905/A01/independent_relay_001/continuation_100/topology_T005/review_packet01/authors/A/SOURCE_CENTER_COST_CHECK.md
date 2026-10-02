# Hostile check of the exact source-center alternative

AUTHOR A; lead's CENTERED_RANGE_ADDENDUM01.md read in full. Its source-norm conclusion is consistent with the exact finite-mode formulas. The following adds growth-cost and source/geometry distinctions; it does not duplicate or claim ownership of the lead's centered-range proof.

## 1. Large real center: exact leading source directions

Fix the same finite C095 source q0=a0j0+a3j3P3, with a0=−i e^{iχ}H0(a), a3=−i e^{iχ}ζH3(a). For z→+∞ and x on a fixed complex ball,

    r_z=z+x3+O_M(1/z),  P3((z+x3)/r_z)=1+O_M(1/z²).

The explicit inverse-power formulas for j0,j3 give, in every fixed X_L after choosing a larger complex ball,

    q_z(x):=e^(−iz)q0(x+ze3)
      =z^(-1)[A_+ p(x)+A_- e^(−2iz)p_-(x)]+O_L(z^(-2)),
    p_-=e^(−ix3),
    A_+=a0/(2i)+a3/2=−e^{iχ}[H0(a)+iζH3(a)]/2,
    A_-=−a0/(2i)+a3/2=e^{iχ}[H0(a)−iζH3(a)]/2.       (1.1)

The expansion is a FULL-function expansion, not a modal truncation of the translated field. Fixed derivatives follow by Cauchy estimates on a larger fixed ball. The X_L bound follows by the old regular-coefficient bound on a larger imaginary sphere. Expanding the finite sin/cos formulas one order further, or differentiating them directly, also gives

    ∂z q_z=−2i A_- e^(−2iz)p_-/z+O_L(z^(-2)).       (1.2)

In the original cylinder v=1/10, A_- cannot vanish: its zero would require ζ=−iH0/H3, whose imaginary part is negative because Re(H0/H3)>0. More quantitatively A_-=−i e^{iχ}H3[ζ+iH0/H3]/2, so |A_-|≥|H3|v/2 uniformly in u,χ. Thus ||∂z q_z||_L is bounded above and below by positive constants times 1/z for large positive z. The two opposite plane directions in (1.1) are actual asymptotic fields; no free physical incident p_- has been added.

For negative z the analogous expansion follows using r_z≈−z−x3 and the parity of P3. The uniform upper O(1/|z|) bound and all derivatives remain valid. No growth of the source norm is caused by real translation.

## 2. What does degenerate: the source-center control column

For g_center=εq_z+t p with ε=1−t, the exact source derivative at fixed t is ε∂zq_z. On a compact centered geometry family with a bounded full forward mismatch operator M_Φ in the selected input/output norms,

    ||M_Φ(∂z g_center)|| ≤ C ε/(1+|z|).             (2.1)

This is an actual response bound: M_Φ contains the physical outgoing inner solution, all modes and the true outer trace. If a centered augmented isomorphism uses z with its unscaled real coordinate norm as an additional input, applying its inverse to the image of the unit z-vector gives

    inverse norm ≥ (1+|z|)/(C ε),                   (2.2)

whenever the column is nonzero; if it is zero the augmented map is not injective. The estimate does not assume that p_- has nonzero mismatch. If M_Φp_-=0 the column can be still smaller, not larger.

Equation (2.2) is a COORDINATE-control cost, not a geometric obstruction. z may be an auxiliary center coordinate rather than a physical centered-wall displacement. A singular derivative of z does not imply that the incident source or centered shape diverges. Rescaling its norm changes this parameter cost and needs to be separated from actual real normal velocities. The lead is correct that unbounded z(t) alone does not prevent g_center→p. A successful mechanism needs estimates for the centered shape, the full remaining range and nonlinear path, not a bound on z solely for source convergence.

## 3. Actual source residual at a hypothetical original-p pair

If Φ* is already an exact p pair, M_(Φ*)p=0. Then (1.1) gives

    M_(Φ*)q_z=A_- e^(−2iz)M_(Φ*)p_-/z+O_L(z^(-2)). (3.1)

The center derivative is the derivative of this expression to leading order. There is no proof that M_(Φ*)p_- is zero, nonzero, in a prescribed real range, or transverse to a radiating adjoint. Thus the asymptotic direction identifies the source column's actual limiting character; it does not show that it supplies the missing compatibility.

At general exact centered states with t>0, linearity gives M_Φp=−(ε/t)M_Φq_z. Uniform forward bounds therefore give an actual ORIGINAL-p residual upper bound Cε/[t(1+|z|)] at those states, if they exist. This is not an existence or compactness theorem and cannot be inferred from the source formula alone. Positive separation and a convergent legal geometry would still be needed to pass to a p endpoint.

## 4. No free translated exact seed in a fixed centered geometry

The translated exact auxiliary pair for q_z consists of balls centered at −ze3, with field e^(−iz)U0(x+ze3) and outgoing singularity at −ze3. Those are not a fixed centered pair for unbounded z. If one keeps centered walls while changing to q_z, one must solve their new true exterior problem; the old s0 is not automatically admissible there. This distinguishes the legitimate entire input path from a supposed free exact geometric continuation.

The fixed-origin tail lower bound in GLOBAL_RETURN_OR_OBSTRUCTION.md §7 concerns q0(λ), Q1,Q2 at their original center. It is NOT applied to q_z: real spatial translation generates infinitely many regular coefficients about the fixed origin. The homogeneous rescaling q0+[t/(1−t)]p remains a different path and is not an objection to the lead's source-center construction.

## 5. Sign conventions and provenance

For the FULL physical map L(h,t)=−E(a h)+b t and R=(∂3−i)q0, the current lead addendum has L(a_tr,b_tr)=+εMR. For a positive-inner projected map A_* proportional to +J_b E(a h), the sign is reversed after eliminating the outer term. CENTERING_ACTUAL_RANGE_CHECK.md §4 used an explicitly conditional negative-sign convention inherited from an earlier message. Its range conclusion is sign-independent. With the full positive convention and augmentation L−ηMR, the null vector is (a_tr,b_tr,+ε). No change to historical files or endpoint-kernel novelty is intended.

No upper bound for the centered inverse, no closure of the affine source slope range, and no new carrying terminal result follows. The role's first open arrow remains the actual centered geometric range/cost beyond the old local neighborhood.
