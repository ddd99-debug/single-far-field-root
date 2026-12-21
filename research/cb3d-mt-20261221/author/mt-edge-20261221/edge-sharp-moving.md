# A family of angular exclusions for arbitrarily smooth flat contact

This proof does not assume (L1), any rate at zero, any control of the angular Fourier decay of a prescribed multiplier, or any weighted derivative control on the graph. It gives an actual constraint on a growing **range** of frequencies. It does not show that the remaining range is empty.

## 1. Physical statement and scale

Take the actual mirror and comparison hypotheses of **edge-sharp-log.md**, §1 through the assumption of full-field jet agreement with $\mathcal T$. Assume smooth flat contact of the two walls with the reference sheets along the seam. Use the analytic meridian parametrization $g$ in the complex coordinate $\zeta=\rho-b+ix$, normalized by
$$
               g(s)=e^{i\pi/4}s+O(s^3).                          \tag{V1}
$$
This is available for (AR3a) of **airy-collar.md**: the comparison has quadratic part a constant times $(\rho-b)^2-x^2$ and zero cubic part, so its chosen zero sheet has zero meridian curvature there. Arclength gives (V1). Take $H(s,\theta)$ in the analytic rotational chart with this parameter along the reference wall, and with transverse direction normal to the wall at zero, pointing into the fluid. The coordinates $(A,U)$ of (AR4), with $U$ analytically reparametrized into this $s$, suffice.

Assume that $H$ does not vanish identically on every sufficiently small positive collar, in the sense that some point with $H\ne0$ occurs in every such collar. In the single-seam model with nonzero winding of the pressure slope this is automatic at a hypothetical match: an open rotational patch is excluded by **edge-sharp-pole.md**, §4 with the rotation continuation of §3. Only a local visible crossing is needed if this nonvanishing is imposed directly.

For small fixed $s_0>0$, set
$$
     M_N=\sup_{0<|s|\le s_0,\theta}|H(s,\theta)|\,|s|^{-N},
         \qquad R_N=M_N^{-\eta/N},\qquad 1/2<\eta<1 .            \tag{V2}
$$
Both signs, including the hidden side, enter this definition. Flatness makes each number finite, and $M_N^{1/N}\to\infty$ by the assumed nonvanishing.

**Theorem.** At any actual match, there exist $c>0$ and for every fixed integer $L\ge0$ a constant $C_L$ such that, for all sufficiently large $N$ depending on $L$,
$$
       |H_n(s)|\le C_L M_N s^{N+L},
        \qquad 0<s\le cR_N,\qquad 0<|n|\le c/R_N .              \tag{V3}
$$
The subscript is the Fourier coefficient in the actual graph over the reference. The constants are independent of the indicated $s,n,N$. Here the particular choice of $s_0$ only changes the pre-asymptotic scale. For example, at any positive $s$ attaining the maximum in (V2), if such maxima occur for an unbounded sequence of $N$, all these nonconstant coefficients together are smaller than every power of $s$ times the maximum angular amplitude there. Indeed $s\le C M_N^{-1/N}=o(R_N)$ and there are at most $O(s^{-1})$ such coefficients. Analogous statements follow where the positive side is within any fixed polynomial factor of that weighted maximum. Dominance of the hidden side, a purely rotational leading term, or a sufficiently high moving angular spectrum is not excluded.

## 2. A bound on $N R_N^2$ without assuming a flatness rate

At a match, by the physical normal-sector argument of **edge-sharp-smooth.md**, §2, $H(s,\theta)$ on the positive side is bounded holomorphic in any fixed sector $|\arg s|<\psi<\pi/2$ near zero, for each angle and uniformly in real angle. We use only one angle for which the germ is not identically zero. Such an angle exists by the nonvanishing condition and the common sector of analyticity. Equivalently choose a nonzero value in the common positive interval, and apply the identity theorem at that angle.

Choose $1/(2\eta)<\beta<1$. For large $N$,
$$
                   M_N^{1/N}\ge c_\beta N^\beta .                \tag{V4}
$$
Here is a lower estimate for the real-interval maximum needed for this claim. Pick $\psi$ so that $p=\pi/(2\psi)<1/\beta$, shrinking within the known open sector to have continuity on the radial sides away from zero. Normalize the chosen holomorphic function by a fixed constant to have modulus at most one. If its maximum on $[r,2r]$ is $e^{-B}$, subharmonic comparison for the logarithmic modulus in a slit annular sector at scale $r$ gives a bound $-cB$ on a fixed central angular subarc of the circle of radius $3r$. This uses positive harmonic measure of the slit on that compact arc after scaling. On the sector annulus $3r<|s|<r_1$, compare with minus $cB$ times the harmonic extension of a smooth nonnegative nonzero bump of height at most one on that subarc and zero on the other boundaries. At a fixed real $s_1\in(0,r_1)$ where the function is nonzero, that extension is at least $c' r^p$. Indeed its sine series in $\arg s+\psi$ has a positive first coefficient, radial factors
$$
     \frac{(r_1/s_1)^{jp}-(s_1/r_1)^{jp}}
          {(r_1/(3r))^{jp}-(3r/r_1)^{jp}},\qquad j\ge1,
$$
and the higher terms there are $O(r^{2p})$. Hence $B\le C r^{-p}$. Taking $r=N^{-\beta}$ in the real-interval maximum and dividing by $(2r)^N$ proves (V4).

It follows that $N R_N^2\to0$ and, for every fixed $D$ and $C>0$,
$$
                M_N R_N^{N+D}/C^N\longrightarrow\infty .         \tag{V5}
$$
These two facts address different losses. The first makes an $O(r^3)$ coordinate error harmless in the weight $r^N$ throughout any fixed multiple of $R_N$. The second absorbs fixed outer disk estimates. No assumption that the maximizing scale has a prescribed relation to $N$ is made.

## 3. Uniform split estimates for many frequencies

Use the extension, coordinates, $Z,y_\pm$, kernels and path definitions of **edge-sharp-log**, §§2–3, but do not use its estimate (L1). We detail the changes needed for the moving weight. Write $r=|\zeta|$ or $r=|v|$ as appropriate. Below call a quantity small to all weighted orders when for each fixed $L$ its absolute value is bounded by
$$
                       C_L M_N r^{N+L}.                          \tag{V6}
$$
Constants can be chosen uniformly for $1\le n\le c/R_N$ and all $0<r\le C_* R_N$ for a sufficiently large fixed $C_*$ whenever the variables lie in the indicated local charts. We shrink the radius by fixed factors as needed after the estimates. Powers of $r^{-1}$ can be spent by starting with larger $L$. The estimates with this moving weight permit radius changes by $1+O(r^2)$, by (V4), **not** by a fixed factor bigger than one.

For $\widetilde{\mathcal U}$ of **edge-sharp-log**, the Helmholtz residual in a gap at a hidden arm has every fixed derivative bounded by $C_j|H(s,\theta)|^2$ at the corresponding wall parameter. This follows by the same Taylor argument, using arbitrarily high smoothness at the actual wall. The extension equals the true field elsewhere in each selected half. In that gap $r=|s|(1+O(s^2))$ by (V1) and ordinary flatness of $H$. Thus one factor of $H$ uses (V2) and the other ordinary flatness. All the residual derivatives have (V6). Also the real-axis jump $y_+-y_-$ in (L4) has (V6) in **values**, since evaluation of (L3) at a real parameter requires only one factor of $H$ times a flat quantity. This estimate is uniform in $n$ by taking the physical absolute bound before the projection. We do not assume (V6) for derivatives of the jump.

On disks of radius $C_* R_N$, the potentials $c_\pm$ in (F3) have size $O(n^2)$ with fixed derivatives of that order as well. Their difference
$$
                 c_+-c_-=n\,\lambda_*(\zeta,w),
       \qquad\lambda_*=-1/(b+(\zeta+w)/2)^2                       \tag{V7}
$$
has this exact linear dependence. The ordered integral series for the Riemann kernels in **edge-sharp-four**, §2 is uniformly bounded on such disks, since $n R_N\le c$. Each fixed derivative costs at most a fixed power of $R_N^{-1}$ by Cauchy on an enlarged disk with adjusted constants. The path arguments in **edge-sharp-log**, §3 now give (L5) with (V6) for both errors, also for every fixed derivative. In those integrals the physical radius of the residual is at most the radius of the endpoint. All additional costs are fixed powers of $r^{-1}$. Along $g(t)$ or $g^*(t)$ for $0\le t\le s$ the same argument gives (L6) with (V6) at $s$, including its differentiated errors, by (V1). The exact splitting (F4) still holds. The functions $F$ themselves are uniformly bounded on the regions used, by the integral formula, the kernel bounds and ordinary flatness of the fields. None of these estimates treats the angular displacement or the fields as finite Fourier sums.

## 4. Using the jump in values only

Define the two pieces of $C(v)$ by (L7) on a disk of radius $R_N$. The change between $|g(v)|$ or $|g^*(v)|$ and $|v|$ is a factor $1+O(|v|^2)$ by (V1), also on complex arguments. Thus $\bar\partial C$ on each side and the jump in values have (V6). Apply the piecewise Cauchy formula to $C(v)/v^{N+L'}$ with any fixed $L'\ge0$. For each $N$ there is no inner boundary term by ordinary flatness. At distance at least $|v|^5$ from the diameter, $|v|\le R_N/2$, this yields
$$
        |C(v)/v^{N+L'}|
            \le C R_N^{-N-L'}+ C_{L'} M_N (1+|v|^{-5}).
$$
Indeed the area integral has uniformly bounded absolute kernel integral and the line term from the jump uses the stated distance. Use (V5) and increase $L'$ to conclude (V6) at all these points.

For the boundary values to be used in (L8), the lower formula for $C$ by itself is holomorphic in a full disk about each positive real $s$, of radius $c_0 s$ for some small fixed $c_0>0$, when $s<R_N/4$. In fact the first input $g(v)$ lies in a fixed angular subinterval of the interior of $\Omega$ about the exposed ray. The paths to its endpoints in the definition of $F$ remain in an interior angular interval. There is no residual at any point of these paths since the hidden boundary strips are arbitrarily thin compared with the radius. Thus $\partial_{\bar\zeta} F=0$ there by the path argument. The same statement holds about $g^*(s)$ for the upper formula. The uniform absolute bound of §3 applies on these disks.

Here is the propagation for the lower formula. For $s$ sufficiently small, take the upper half of the disk centered at $s-100i s^5$ of radius $c_0s/2$, reducing $c_0$ so all real parts are within $s/4$ of $s$. Along its diameter the formula has (V6) since the distance to the original real cut is $100s^5$. Apply the logarithmic two-constants estimate to the holomorphic quotient by $M_N v^{N+L}$. On the diameter its logarithmic modulus is bounded above by a constant depending only on $L$. On the semicircle it is at most $C_L+(N+L)\log(2/s)$ using the uniform bound and $M_N\ge1$. At every point of $|v-s|\le s^5$ the harmonic measure of this semicircle is $O(s^4)$: after scaling to the unit half-disk the harmonic function with data one on the semicircle and zero on the diameter is bounded with bounded derivative near the central diameter by odd reflection. Therefore the quotient is uniformly bounded on that small disk, since $N s^4\log(2/s)$ is bounded by (V4). On this disk $|v|^{N+L}\le C_L s^{N+L}$. Cauchy estimates after increasing $L$ give (V6) for the value and first derivative at $s$. Reverse the two half-planes for the upper formula.

For the upper formula at $v=(g^*)^{-1}(g(s))=is+O(s^3)$, one is already in the region away from the diameter. Its first input is again near the exposed angle, so it is holomorphic on a disk of radius comparable to $s$. Estimate on the smaller disk of radius $s^5$ and differentiate there as above. The same holds for the lower formula at the conjugate counterpart. All changes of modulus are $1+O(s^2)$ or smaller. This proves (L8) with (V6), also for the first derivatives along both positive exposed parametrizations. In particular, no derivative of the actual height or of a jump has been estimated by dividing a bound on its values by a guessed length scale.

## 5. Uniform inversion of the two identities

Set $Y=F_+$, $D=F_+-F_-$, $f=f_+$, and take a fixed small $s\le R_N/8$. All supremums in the next estimates are for $\zeta=g(t)$, $0\le t\le s$, $|w|\le C_0 s$ with a fixed $C_0$ including both Schwarz values. In this section $E$ denotes a possibly changing error bounded by (V6) at $s$. Taking a supremum up to $s$ preserves that bound. Let $B(s)=\sup_{0\le t\le s}|f(g(t))|$.

For $n s$ smaller than a fixed constant, (L6) and its $w$ derivative give
$$
  \|Y\|\le 2 B(s)+E,\qquad
  \|Y-f\|\le C n^2s^2 B(s)+E,\qquad
  \|Y_w\|\le C n^2 s B(s)+E.
$$
By (V7) the equation for $D$ in (L6) has integrand $n\lambda_* Y+c_-D$. Eliminate its free term $D(g(t),0)$ by subtracting (L6) at the first Schwarz value at that same $t$, where $D$ has (V6). This gives
$$
 \|D\|\le C s^2(n B(s)+n^2\|D\|)+E,
 \quad
 \|D_w\|\le C s(n B(s)+n^2\|D\|)+E.
$$
Hence $\|D\|\le C n s^2 B(s)+E$ and $\|D_w\|\le C n s B(s)+E$ after reducing the allowed $ns$. The constants used in these inequalities are uniform because $g$ and the potential divided by $n^2$ have fixed analytic bounds.

Subtract the two Schwarz instances of (L6) for $D$ at $g(s)$ and divide by their second-coordinate difference, just as in **edge-sharp-log**, §5. Differentiate in $s$. The known error remains of type $E$ because §4 supplies first derivatives, and division costs only powers of $s^{-1}$. The endpoint term, after division by $g'(s)n$, differs from $\lambda_*(0,0)f(g(s))$ by at most
$$
                    C(s+n^2s^2)B(s)+E.
$$
Indeed $Y-f$ costs $O(n^2s^2)B(s)+E$ and $(c_-/n)D$ costs $O(n^2 s^2)B(s)+E$. The remaining integrated derivative has the same bound, since
$$
    n^{-1}\|\partial_w(n\lambda_*Y+c_- D)\|
               \le C (1+n^2s) B(s)+E
$$
by the estimates just established, and the integration length is $O(s)$. Thus
$$
       |\lambda_*(0,0)| B(s)\le C(s+n^2s^2) B(s)+E
$$
after the supremum up to $s$. Choose $c$ in (V3) sufficiently small to absorb this coefficient, since $\lambda_*(0,0)=-1/b^2\ne0$. We obtain (V6) for $B(s)$ and for the two $F$ in this region. Repeat with $g^*(t)$ using the other exposed parametrization in §4. The exact real-slice splitting now proves (V6) for both actual traces at the exposed first wall. By (L3), whose error in values has (V6), division by the simply vanishing $p_*$ costs one more power of $s^{-1}$. This proves (V3). Reality of the graph gives the negative frequencies.

## 6. Interpretation

This result uses **edge-sharp-four.md** §2, **edge-sharp-log.md** §§2–5 for the indicated constructions, and **edge-sharp-smooth.md** §2 for the physical holomorphic sector. In §2 of the present proof non-identical vanishing on the positive side suffices in place of the global single-seam exclusion. The logarithmic example can also be tested by optimizing (V3) near $N=2d_0\log(1/s)$.

No step above identifies an arbitrary smooth flat deformation as the given analytic reference. The result controls angular orders tending to infinity, but the range is tied to the joint two-sided maximum in (V2). If all important nonconstant positive-side modes are higher, or the values on that side are much smaller than the hidden-side envelope, (V3) alone is not a contradiction. The rotational mean is not among the tested modes.
