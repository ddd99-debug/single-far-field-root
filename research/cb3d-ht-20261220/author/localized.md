# An interior plane test excludes localized crossing modes

This is an author proof at $k=1$. Use the notation and geometries of core.md. We give a quantitative obstruction to (2) for entire kernels. It does not presume real or complex continuation of either wall, a finite cutoff of incident or radiated modes, or bounded amplitudes of resonant coefficients.

## 1. Wall measures and the physical datum

Set $\Phi(x)=e^{i|x|}/(4\pi|x|)$ and $S\mu=\Phi*\mu$. For a Dirichlet solution $v$ on a piecewise smooth Lipschitz side extended by zero, write $L=\Delta+1$. In distributions $Lv$ is the **negative outward** conormal on open smooth faces. It is a measure on the entire interface, and there is an absolute constant such that
\[
 |Lv|(B(x,1))\le C\int_{B(x,2)} |v| .
 \tag{9}
\]
Here and below we only apply this assertion with no other boundary or source in the test region. Indeed, for real $v$ the zero extended positive and negative parts satisfy $Lv_\pm\ge0$. To prove it, test the weak equation with $\eta\,f_\epsilon'(v)$ for nonnegative smooth compact $\eta$, where $f_\epsilon$ smoothly and convexly rounds the positive part on $[0,\epsilon]$, vanishes for negative arguments and has derivative one above $\epsilon$. Since $f_\epsilon'(0)=0$ the test has zero trace. This gives $Lf_\epsilon(v)\ge f_\epsilon(v)-vf_\epsilon'(v)\ge-\epsilon$ on the side, in the zero-extension weak formula. Pass to the limit and also use $-v$. The positive distributions are measures. Apply a fixed translated cutoff equal to one on the unit ball to bound their mass, then use real and imaginary parts. The measures have no mass on the compact smooth edge curves. In fact $Lv_\pm\in H^{-1}_{\rm loc}$ and positive, and the curves have zero local $H^1$ capacity. Cutoffs equal to one for distance below $\epsilon^2$, decaying linearly in log distance to zero at $\epsilon$, have squared gradient integral $O(1/|\log\epsilon|)$ by tubular coordinates and can be smoothed while keeping a plateau. Thus all wall measures below have exactly their stated open-face densities.

Extend $U_O$ by zero inside $O$ and write $\beta=LU_O$ for that convention, so $\beta=\partial_n U_O\,dS$ on the two outer faces ($n$ from material to exterior). Since $U_O-p$ is outgoing outside a large ball and $L\Phi=-\delta_0$, uniqueness for an entire outgoing solution gives
\[
                  S\beta=p\quad\text{in } O.                 \tag{10}
\]
For $w\in E_Q+iE_Q$ let $r(w)$ be $-Lw$ restricted to $\Sigma$, plus its rotated copy on $R\Sigma$. Both copies are well defined by (9). The norm $e(w)=\|\beta-r(w)\|_{\rm TV}$ equals twice the $L^1$ mismatch in (2) by covariance. The sign here uses the **same** $n$ on both sides.

Suppose $O$ contains a ball of radius $\gamma a$ and lies within distance $C a$ of its centre $x_a$, with $\gamma>0$, $a\to\infty$. Then
\[
                         \|\beta\|_{\rm TV}\ge c a^2 .         \tag{11}
\]
Take $\chi\in C_c^\infty(B(0,\gamma/2))$ of integral one. Pair (10) with $a^{-3}e^{-id\cdot x}\chi((x-x_a)/a)$. The result is one. For each $y\in\partial O$ the averaged kernel is bounded by $C'a^{-2}$ uniformly. Indeed, write $x=y+r\omega$ and integrate in $\omega$ first. With $t=d\cdot\omega$ the azimuthal integral of the cutoff is bounded and its $t$ derivative is bounded by $C(1-t^2)^{-1/2}$ since $r/a$ is bounded. Integration by parts against $e^{-irt}$ costs $O(1/r)$ including endpoints. Now $r\asymp a$, the radial measure after the kernel is $r\,dr/(4\pi)$ and the interval has length $O(a)$. This proves (11). This bound detects a unit plane throughout an interior volume, independently of the incident field value on any single ray.

## 2. A general obstruction for a finite number of localized cells

Consider sequences in either template with the ball and size hypotheses of (11). Suppose there is a fixed finite number of centres $z_j$ for $Q$, mutually diverging together with their rotated copies (all pairwise distances in this doubled list tend to infinity). Assume:

1. For all functions of $H^1_0(Q)$ vanishing on the union of fixed-radius balls at the centres, the Dirichlet energy is at least $(1+\delta)$ times squared mass, $\delta>0$ fixed.
2. Along any subsequence we can pass further so for each centre the translated rooms $Q-z_j$ contain eventually every compact subset of a bounded connected Lipschitz cell $D_j$, and on compact subsets outside $\overline D_j$ their volume tends to zero. Assume $\partial D_j$ has connected complement after deleting a relatively open smooth inner patch $J_j$ from the boundary set, i.e. $\mathbb R^3\setminus(\partial D_j\setminus J_j)$ is connected. Locally around each point of $J_j$ the translated outer face is eventually absent. On a nonempty smooth outer patch of $\partial D_j$ the translated inner face is locally eventually absent. Require also local eventual absence of the room edges in both patch tests. Here "locally" uses a fixed open neighborhood independent of sequence index.

Then for some $c>0$ and all sufficiently late members,
\[
                \inf_{w\in E_Q+iE_Q} e(w) \ge c a^2 .         \tag{12}
\]
In particular there is no exact matching even with arbitrarily large complex coefficients and arbitrary multiplicity.

**Proof.** Suppose $e(w)=o(a^2)$ along a subsequence. Put $M=\|w\|_{L^2(Q)}$. For unit modes $v$ the zero extensions have unit gradient norm. They obey
\[
             \|e^{bD} v\|_2+\|e^{bD}v\|_1\le C,\qquad
                     D(x)=\min_j|x-z_j| .                     \tag{13}
\]
Indeed, choose a Lipschitz cutoff $\eta(D)$ vanishing on the stipulated balls and equal to one past their radii plus one. With $f=\eta e^{bD}$ the eigen-equation gives
$\int|\nabla(fv)|^2-|fv|^2=\int|\nabla f|^2 |v|^2$ (integral of the difference on the left), by testing with $f^2\bar v$. The gap absorbs $2b^2\|fv\|^2$ for small $b$, leaving only the bounded transition term. Each room is bounded, so the test is legitimate. Decrease $b$ by half and use Cauchy–Schwarz and the fixed number of centres for $L^1$. A unit lattice cover in (9) then gives an exponential moment bound for $|Lv|$, since $D$ is 1-Lipschitz. In particular $\|r(w)\|_{\rm TV}\le C M$. By (11), $M\ge c' a^2$ and $e(w)/M\to0$.

Translate $v=w/M$ successively about the finite list of unrotated centres, passing to one common subsequence. Weak $H^1$ and strong local $L^2$ limits $v_j$ have total squared mass one by (13) and divergence of the centres. By assumption 2 and local $L^2$ compactness they vanish outside the closed cells, hence belong to $H^1_0(D_j)$ by the Lipschitz zero-extension characterization. Each satisfies $Lv_j=0$ in $D_j$ by compact inclusion. Fix one nonzero $v_j$. The measures $r(v)$ translated about this centre have bounded total variation, so take a vague subsequential limit $\mu$. Rotated measures disappear locally by the exponential bound and centre separation. On compact sets in $D_j$ the face measures vanish eventually. Off $\overline D_j$ they tend to zero in local variation by the local version of (9) with smaller test balls and strong local $L^2$ convergence to zero. At $J_j$ they vanish by inner patch separation. On the outer patch the distribution is exactly $-Lv_j$ by the absence of the inner face and convergence in distributions. This is nonzero there by Cauchy uniqueness, since otherwise zero extension across the patch is Helmholtz and the connected-cell solution vanishes. Thus
\[
       0\ne\mu,\qquad \operatorname{supp}\mu\subset\partial D_j\setminus J_j.
\]

But $S\mu=0$ in $D_j$. To see this, pair against any translated compact smooth test in $D_j$. Its convolution with $\Phi$ is bounded, continuous and tends to zero at infinity. Hence the vague convergence, the uniform variation bound, and the $o(1)$ difference from the translated $\beta/M$ suffice. The latter potential is $p/M$ on the test by (10) and compact inclusion. Now $S\mu$ is locally integrable and solves the homogeneous equation off the indicated punctured surface. Its complement is connected, so unique continuation makes the potential zero there. The surface has volume zero. Hence $S\mu=0$ as a distribution, contradicting $LS\mu=-\mu$. This proves (12).

## 3. Application to the actual doublet

In spectrum.md §§1–2, after the stated scaling $\kappa_a=\sqrt{\lambda_*}\to3$, use the single centre $\kappa_a 3a e_y$. Its rotation recedes. The limit cell is $3D(0)$, since equality of the two levels forces $t_a\to0$. Outside a fixed ball about the centre all relevant complete fibres are thin: every fibre over the enlarged rectangular footprint is contained in the ball, and every other fibre has length $O(a^{-1})$. The weighted radial Poincaré inequality with weight $s\rho\asymp a^2$ gives assumption 1. On a fixed translated compact window, thin fibres have vanishing volume by the smooth local chart convergence. All compact interior subsets of the limiting box are contained, and its two opposite $v$-faces, away from the rims, give the required test patches. Removing an open disk from the bottom face connects the inside of the box to its outside. A ball of radius comparable to $a$ centred on the major circle lies in $O$, which has diameter $O(a)$. Thus (12) holds at the very double eigenvalue of these true room geometries. All arguments persist under additional perturbations preserving these hypotheses, for instance the arbitrarily small retunings at each finite $a$ with radial deviations $o(a^{-1})$ in the thin zone and $o(1)$ in the cell. This includes choices without analytic seam extensions. The estimate tests the actual pressure after any retuning. By (1) the residual (3) is positive on every designated inner patch in these cases, with no claimed uniform size for that different residual.

A wide subcritical region is allowed by assumption 1, but a full band at its transverse threshold need not satisfy it. Nor does a cell surrounded by an entire limiting shell of outer charge satisfy the accessible inner-patch test. Those are different problems.
