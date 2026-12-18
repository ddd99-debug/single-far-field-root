# Dipole calculations: controls and limits

This is a diagnostic note. The proof versions are the single-wall dipole manuscript and the separate two-wall derivative manuscript. They concern tests only. Any audit status attaches to the exact submitted version in its own review directory.

## D1. Compact calculation and its scope

The stress proposed in N71, research/cb3d-nested-20261216/N-spin-stress.md at commit 5edff6c380ea448135e60699fe53b33f6a944fce, uses the opposite wall tangent and keeps a pressure magnitude term at a single sign of the parameter. Using its two parameter signs on the same physical solution and averaging removes that term and reverses its tangential invariant relative to our notation. For $F=x/r_t^2$ the remaining singular-looking integration-by-parts coefficient combines to $4\Delta_2(x|\partial_tG_t|^2)$. This gives (8) in the actual shell. The differential and shell argument also works for a mixed incidence producing two zero walls. Its first missing step is an absolute value for either of the two equal sums $A_j(g_t)+K_j(t)$, including the true incoming normalization. Subtracting across the walls cannot supply that number.

## D2. The physical end

The exterior stream estimate from N147, research/cb3d-nested-20261216/N-stream-exterior.md in the same commit, can be checked on a circle centered at the source by integrating the radial current in the angle variable. The bound on the radial derivative is not by itself enough to discard the product with the dipole density. The leading correction is oscillatory and has to be integrated. Using just the outgoing asymptotic stress in N71 for both signs of the algebraic parameter would incorrectly erase the averaged plane tensor $\operatorname{diag}(0,-4k^3x)$. In particular its contribution to the outer scalar integral is $-20 k^3 R/15$. Together with $12 k^3R/15$ from the stress integration by parts and $-8 k^3R/15$ from transferring the flat Laplacian this cancels the primitive area term. The incoming plane has not been conjugated or reversed when obtaining this tensor. The surviving endpoint in the outer primitive calculation is $2e^{-ikt}h(1)$ on the minus branch.

The proof of (9) requires a pure plane and a single outgoing radial symbol, in addition to the zero wall. Adding a nonzero smooth Herglotz density introduces a radial incoming term. Its Wronskian with the outgoing test does not cancel in the plus primitive. In the minus primitive the amplitude of the conjugated outgoing symbol also changes. Hence the displayed $M_h$ built only from the pure scattering amplitude cannot be reused. The proof does not put a dipole on a fluid axis, where $x|g_t|^2$ is of order $r^{-3}$ in generic directions and the monopole cutoff estimates fail.

## D3. One-wall sign checks

On any short monotone wall the strict bound (10) follows from positive definiteness on a two-column span, without exploiting a second wall. The transverse flux gives the linear constraint
$\int_\Gamma xab|W|=-\sigma J_\perp$.
At any fixed positive-radius wall point the coefficient of $|W|$ in $\sigma K$ lies in $[-b^2,a^2]$. The pressure-dependent integral is sensitive to the traceless quadratic form in the actual normal, not just its mixed entry $ab$. Algebraically even the unit vectors $(1,0)$ and $(0,1)$ have the same mixed entry while their coefficients in that form are opposite. This checks only a proposed pointwise sign inference, with no claim that arbitrary normal and pressure assignments are realizable.

For the weighted route, writing $R_D$ for the lower bound (10), an exclusion would follow by finding a positive measure $\lambda$ on the material interval and real $\xi$ with
\[
 \int R_D\,d\lambda\ \ge\
 2\sigma\xi J_\perp+\int_\Gamma |W|\sqrt{A_\lambda^2+(B_\lambda+\xi x)^2}\,dl .
\]
See the dipole proof for the definitions. No such bound has been forced for every matched candidate on at least one wall. In particular the positive pressure and geometric maximum in that proof are not estimated from above by the transverse flux alone. On a true individual short wall the reverse strict inequality holds.

## D4. Separate versus summed wall data

For two short walls, taking only real derivatives of the two scalar tests and adding would discard the imaginary part of the summed mixed entry. The comparison with review-jet (16) instead requires the whole complex Schur complements on the two wall restrictions. In a long arc the isolated two-moment inequality is not positive. The correct argument first checks negativity of its value at the normalized source, then obtains a positive direction by killing the lowest Dirichlet sine coefficient of the interval residual. At a semicircle the centered cosine kernel must be used directly.

The surviving squared derivative of the relative wall value depends on the nonzero plane atom and the nonvanishing one-sided optical density at zero frequency. It is strictly positive on open subintervals up to isolated zeros. To conclude impossibility by this particular route one would still need some $t\in I_A$ such that
\[
 4I-\frac{36k^2 C}{D_*}L^2
   -\frac{D_*}{H}\left|b_0'+\frac{6ikL}{D_*}(F-Cb_0)\right|^2
 \ \le\
 \frac{d_A d_B}{4H}\left|\frac{d_A'}{d_A}-\frac{d_B'}{d_B}\right|^2 .
\]
The left side contains the true positive stream with kernels that need not have fixed sign. A nonconstant ratio alone supplies no comparison of sizes. This extra term strengthens the earlier bound at the level of the displayed necessary estimate. We do not infer that a specified actual obstacle pair passes all older tests but fails the new one.

No part of this note assumes a uniform geometry constant or transfers a two-interval source approximation into the outgoing space for the inner body.
