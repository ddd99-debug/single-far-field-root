# The external calibration without reflection in the axial plane

## A1. Statement

Use the same geometry and five-jet as in Theorem C. The reflection $M$ interchanging the two materials is retained, as is its symmetry of the true exterior field. We now remove the extra assumption of $J$-symmetry, where $J(x,y,z)=(x,-y,z)$.

**Theorem A.** The assertions in C1 about removal of all exterior logarithms or prescription of the first logarithmic degree hold without $J$-symmetry when
$$
      \min |c|>0,\qquad \omega=\Im(\bar c c')\ \text{has exactly two
                              zeros, both simple}.                 \tag{A.1}
$$
An outer envelope not preserved by $J$ can thus be used in the finite geometric construction, with no rotational open patch, with two independent leading pressure directions on the two arcs and with (O.11) for the full isolated doublet. Under (A.1) the ratio involving $\sin\theta$ in (O.5) is no longer required or asserted. The lower bound for the arc matrix in (O.6) still holds in the concrete construction with sufficiently small perturbations. All wall and amplitude controls are real, and the fields are always those for $e^{iz}$.

Here are the changes to the proof in C2–C6. In particular we address the moving singular endpoints of the transport equation, the additional compatibility conditions, and rank restoration in the absence of a parity decomposition.

## A2. The transport equation on a full circle

Let $m=6,10,14,\ldots$, $\gamma=m/6$, and denote the two simple zeros by $\alpha,\beta$ in cyclic order, using nearby lifts on a real interval. The quantities $T,F,\Lambda_m$ in C3 use precisely the same formulas. We solve
$$
                  \omega f'-\gamma\omega' f=F
$$
on the circle with no parity requirement. The functions are real. Fix an integer $q>\gamma+1$.

**Nonintegral $\gamma$.** On each complementary arc there is a single scalar condition
$$
                 \operatorname{FP}\int_{\text{arc}}
                         \frac{F}{\omega|\omega|^\gamma}=0.          \tag{A.2}
$$
Here a finite part uses distance to the respective endpoint and drops all diverging powers. At a zero write $x$ for signed angle relative to the zero and $\omega=xw(x)$ with $w(0)\ne0$. Set
$$
          f=|w|^\gamma v,\qquad B=F/(w|w|^\gamma).
$$
Then $xv'-\gamma v=B$. The unique regular branch is
$$
 v(x)=\sum_{0\le j<q}\frac{B_j x^j}{j-\gamma}
       +\int_0^1 t^{-1-\gamma}
                  (B(tx)-P_{q-1}B(tx))\,dt .                       \tag{A.3}
$$
It is $C^q$ on the whole signed neighborhood by the estimate in C2. Neither side admits a further $C^q$ homogeneous term. Matching the two regular endpoint primitives on an arc is precisely (A.2), since $f/|\omega|^\gamma$ has derivative equal to the integrand and its regular endpoint expansion has no constant term. Thus the two conditions suffice globally and the solution is unique.

**Integral $\gamma=k_0$.** This is always an odd positive integer. At the two zeros now use
$$
      f=w^{k_0}v,\qquad B=F/w^{k_0+1}.
$$
The local conditions are
$$
         B_{k_0}(\alpha)=0,\qquad B_{k_0}(\beta)=0                 \tag{A.4}
$$
where the notation denotes the coefficient of $x^{k_0}$ in the respective signed-coordinate expansion. Indeed these are the resonant coefficients of $xv'-k_0v$. When they vanish the formula (A.3) with the resonant summand omitted gives a local solution on the signed neighborhood. Its only additional $C^q$ freedom is the same constant times $x^{k_0}$ on both sides, since the derivative of order $k_0$ must agree. The remaining periodic condition is
$$
            \operatorname{FP}\oint\frac{F}{\omega^{k_0+1}}=0.        \tag{A.5}
$$
To see this, divide each local solution by $\omega^{k_0}$, getting a primitive with a finite principal part in the signed variable and a common free constant. Away from the zeros integrate its derivative $F/\omega^{k_0+1}$. Transport around one cycle adds precisely the sum of the two finite-part integrals to the free constant. This proves both necessity and sufficiency. The kernel is spanned by $\omega^{k_0}$ and we fix the solution by requiring $f=0$ at one preselected regular point away from both zeros. The choice imposes no extra equation on the data.

For using these formulas off the compatibility set, in (A.2) subtract two fixed smooth bumps supported in the respective arc interiors, times the two ratios of residual integrals to the corresponding nonzero bump integrals. In the integral case first subtract two smooth local functions supported near their respective zeros with unit $B_{k_0}$ coefficients there, times the two residuals in (A.4). One may use $x^{k_0}w(0)^{k_0+1}$ times a fixed translated cutoff equal to one near zero. Evaluate (A.5) on this corrected right side and subtract one fixed interior bump times the corresponding integral ratio. Its denominator is nonzero by a one-sign choice of bump. Denote the two or three residuals in these procedures by $\mathcal L_\omega(F)$ and the solution for the adjusted right side by $\mathcal S_\omega F$. These maps are linear in $F$ for fixed $\omega$. With this choice, the three lines of (C.6), using the vector equation $\mathcal L_\omega(F)=0$ for the first line, are sufficient for the physical polynomial equation (C.5), and necessary with the chosen normalization in the integral case.

**Dependence on moving zeros.** For $\omega,F\in C^{q+6}$ in a neighborhood satisfying (A.1), these maps are $C^2$ into the scalar list and $C^q$, respectively. Here are details to avoid treating variable evaluation as analytic in a fixed finite norm. The two simple roots depend $C^2$ on $\omega$ by the scalar implicit function theorem. Use fixed-size disjoint signed-coordinate neighborhoods of the roots, with a fixed smaller size for the local formulas. Translation by a variable amount is $C^2$ from $C^{q+6}$ to $C^{q+4}$ jointly with that amount, by differentiating the translate twice and using uniform continuity of the derivatives. Division of the translated $\omega$ by $x$ loses one further derivative by the integral formula for a difference quotient. Thus $w$, $B$ and the local data have $C^2$ dependence into $C^{q+3}$, and the local power and coefficient operations are smooth with $w$ bounded away from zero. Formula (A.3) can be used with the Taylor degree increased to $q+1$, giving $C^2$ dependence of the primitive solutions into $C^{q+2}$. Its value agrees with the formula of degree $q-1$ whenever both are defined, since integrating the additional monomials recovers the corresponding summands. In the integral case the local solution with the resonant coefficient fixed to zero also has this property. Finite parts can equivalently be evaluated by subtracting these Taylor terms inside the fixed neighborhoods and integrating an integrable remainder, adding the explicit elementary finite parts. Away from the zeros ordinary primitives and their constants are computed at the fixed offsets and at regular points. The compatibility projection above uses translated smooth test functions, scalar multiplication and division by nonzero scalars. Finally translate the local solutions back using the reserved two derivatives and glue over overlapping regular regions where the corrected primitives agree. This proves the claimed $C^2$ dependence with a fixed loss independent of $q$.

## A3. Vector control by the true annular changes

Use the single radial profile in (P.2) with $\lambda D$ replaced by
$$
                     D_\lambda=\sum_{j=1}^{d_*}\lambda_j D_j
$$
where $d_*=2$ in the nonintegral case and $3$ otherwise. Lemma P applies on bounded boxes with one derivative in the parameters. Indeed the support, chart and scaled estimates in P2 hold on a complex polydisk of radius $\epsilon\delta^{4-m}$ in each variable after reducing $\epsilon$ by a fixed factor. The linear part adds and the real quadratic term for $m=6$ is $\kappa cD_\lambda^2$ by polarization. The compactness and derivative estimates of P4 apply to each parameter and to mixed derivatives through order two. No $J$-evenness of $D$ was used in P.

Consequently the analogue of (C.7) has limiting affine map with matrix columns
$$
      \frac{4\sigma(m+3)\beta_m}{\pi(m-1)}
         \,\mathcal L_{\omega_0}
            \left(\omega_0 D_j'-(\gamma-2/3)\omega_0'D_j\right).     \tag{A.6}
$$
Here $\omega_0$ belongs to the geometry at the beginning of this step. The functionals themselves depend on $\omega$, but $\omega\to\omega_0$ with a parameter derivative in every required fixed angular norm, by P. Use the dependence just proved.

For nonintegral $\gamma$, take one one-sign compactly supported $D_j$ on each of the two open arcs where $\omega_0'/\omega_0$ has a strict sign. The integral calculation (C.8) is unchanged on each such interval, so the matrix is diagonal and invertible. For integral $\gamma=k_0$, take $D_j=x^{k_0}$ near each of the two respective zeros with disjoint cutoffs. Writing $\omega_0=xw(x)$ shows
$$
       \omega_0 D_j'-(k_0-2/3)\omega_0'D_j
              =\tfrac23 w(0)x^{k_0}+O(x^{k_0+1})
$$
there. Thus the first two scalar rows have independent nonzero diagonal entries on these two columns. Use a third $D_j$ supported on a regular interval with $\omega_0'/\omega_0$ of strict sign. It leaves the first two rows zero, and (A.5) gives by integration by parts
$$
        \frac23\int D_j\,\frac{\omega_0'}{\omega_0}
                                             \omega_0^{-k_0}\ne0
$$
for a one-sign choice. Hence the three-column matrix is invertible.

Take a bounded open box about the finite affine root. The exact residual map with $\tau=0$ tends to this invertible affine map in $C^1$ on a closed smaller box containing the root in its interior. Multiplying the residual by the inverse limiting matrix and subtracting from the identity gives a contraction on a small closed ball about the root for sufficiently small $\delta$, with derivative norm less than $1/2$ and center drift less than half its radius. This gives an actual root with invertible derivative.

Use the proof of C4–C5 with the following finite modifications.

1. Use both sines and cosines in the extension (C.9), with the same frequency cutoff. Its bounds hold by applying them separately to the two Fourier series of coefficients.
2. In the chart assertion require local $C^2$ dependence instead of analyticity at each angular index. In (C.13) use $q=s+3$ as there and supply $F,\omega\in C^{q+6}$ by increasing the loss $L_m$ by at least six derivatives at this step before accounting for the older chart. This is a fixed further loss independent of $s$. Composition with the old $C^2$ chart is valid by the fixed-extension estimate, since the older index can be raised by any required finite amount. Take $B>L_m+2$ as in C4. The old correction applied at the vector annulus converges to zero in every needed fixed norm with two parameter derivatives since the annulus is $O(\delta)$ in the old input norm. Thus the varying-baseline hypothesis of P still holds.
3. The base implicit derivative now has the finite invertible block from (A.6) perturbed by $o(1)$, in addition to the two identity function blocks. The $C^2$ implicit function theorem on the base spaces, with the extensions as operator parameters, applies exactly as in C4. The higher-index bootstrap uses the right sides of (C.6) and (C.13), now as $C^2$ maps into a space with one more angular derivative. Composition of these maps preserves two parameter derivatives at each finite stage. The chart remains valid on smooth inputs with the prescribed vanishing jets, since the lifted data and labels agree exactly there.
4. Small $C^2$ changes of $c$ preserve the two simple zeros and nonvanishing by $C^1$ continuity of $\omega$ and compactness off the two neighborhoods. Hence the summable construction in C5 and the prescribed first nonzero row both apply. In the localized one-jet argument of C6 omit the reflected $J$-images. Smallness of that derivative used only the bounded implicit inverse, differentiability of the chart, and the regularity gain. It consequently persists here.

This proves the exterior assertion of Theorem A. The singular zeros were allowed to move at every step.

## A4. An actual non-$J$ envelope with the complete spectral tests

Take the dihedral geometry O4. We first strengthen the buried derivative property used in O8. On the fixed buried collar circle there, the real vector
$$
                   p(\theta)=(p_+(\theta),p_-(\theta))^{\mathsf T}
$$
never vanishes and winds once, with either orientation, about zero. Indeed $p_-$ has a strict sign on the open upper semicircle and the opposite sign on the lower one. At $0,\pi$ the rotated odd eigenfunction has nonzero derivatives of opposite signs by the half-chamber argument in O8: those two points lie in opposite rotated half chambers, and the outward derivative of the respective positive or negative ground branch has opposite signs there. The rotated function is a fixed linear combination of the two basis functions, so $p_+$ at these two points has opposite signs. The two open half-plane paths of $p$ join opposite rays of the horizontal axis, giving degree $1$ or $-1$ after normalization. In particular for **every** real unit doublet vector $\psi$ there is a point of this circle at which $p_\psi=0$ but the derivative of its orthogonal partner is nonzero.

This property persists after sufficiently small $C^1$ pullback changes with the wall near the fixed buried circle unchanged and the cluster restored to one. Indeed take the nearby real basis by spectral projection and orthonormalization. The boundary derivatives converge uniformly on the circle by local regularity of the unchanged homogeneous equation and convergence in energy. Nonvanishing and degree persist. This argument is independent of $J$ at the changed geometry.

Use the small positive-arm changes of O6, or simply a small smooth perturbation away from the seam that breaks $J$, together with a small nonconstant sixth jet. Impose a strict $J$ asymmetry on a patch outside the collar to be used in the calibration. The smallness condition (A.1) and the lower bounds on the two arcs persist by O3 and continuity in E. Generic small changes as in O6 without imposing $J$ give no rotational open patches while preserving these strict conditions. The graph changes for Theorem A are confined to the prescribed smaller collar, so the $J$ asymmetry remains. Apply C6 with the modifications in A3 for the rotation tests in that collar. Choose total geometric $C^2$ cost small, and keep the free coefficient close in $C^2$. The three-control full matrix argument of O8 restores the doublet at one after the exterior calibration, with all fixed buried tests maintained. Here the full matrix is required even for the first restoration, because the parity subspaces need no longer exist.

If the actual matrix $P$ in (O.11) were zero, take any real unit doublet vector $\psi$ and $h=g_1$. If it has rank one, take $\psi$ from the right kernel and $h$ from the left kernel. In each case $h$ is a nonzero function by pressure independence. Use the compatible field $Y$ of O8 with trace $h$. If every preserving derivative in (O.12) were zero, then with $\xi$ denoting the doublet partner one would have
$$
               p_\psi p_Y=A p_\psi^2+B p_\psi p_\xi+D p_\xi^2
$$
on the buried face. The degree test above implies $D=0$. Boundary Cauchy uniqueness then gives $Y=A\psi+B\xi$ on the chamber, impossible since $h\ne0$. Thus in the zero-matrix case some preserving variation first makes it nonzero. In the rank-one case the derivative along some preserving curve has nonzero left-kernel versus right-kernel entry, so the determinant has nonzero derivative. These steps can be taken arbitrarily small along smooth compactly supported speeds, so the winding property persists if a second step is needed. Restoration and both rank changes use only buried controls. This proves the spectral and geometric assertions with $JO\ne O$ for the regular union $O$.

The argument constructs mirror candidates beyond a $J$-parity exclusion. Invertibility of two pressure projections and smooth exterior edge jets still do not prescribe equality of the entire two pressure functions with the two-mode normal trace space.
