# Boundedness also obstructs angularly entire sections

## EA1. Scope and statements

Keep FT1 with the same $\lambda>0$ and $R(v,\theta)=\rho$. An angular germ is called entire here if it is the restriction of a holomorphic function on the full complex $\theta$ plane. No uniform angular growth bound is part of this definition. For the actual small positive sections, the functions are real analytic in angle. If a germ on even one arc is entire, its extension then agrees on the whole real circle and is periodic.

**Theorem EA.** In a physical match the set of small positive $v$ where $R(v,\cdot)$ is entire has measure zero. More strongly, it carries no nonzero finite positive measure of bounded logarithmic potential on compact subintervals, in the sense specified in EA3. In particular a family of entire angular functions on all small positive sections is impossible, even with infinite angular rank and arbitrarily varying growth. This applies to $H_A$ itself when $\lambda=1$, by the affine relation in FT1.

There is also a uniform lower estimate for a sequence of **increasing** approximation orders. Fix any angular interval $J$ with interior. There are $C,r_0>0$ and an unbounded sequence of positive integers $n_j$ such that
$$
 \begin{split}
 E_n(v)&=\inf_{\deg P<n}\sup_{\theta\in J}|R(v,\theta)-P(\theta)|,\\
 \int_r^{2r}\log^+(1/E_{n_j}(v))\,dv&\le C n_j,\qquad
          \sup_{r\le v\le2r} E_{n_j}(v)\ge e^{-C n_j/r}
                           \quad(0<r<r_0).                      \tag{EA1}
 \end{split}
$$
Here $P$ is an algebraic polynomial in an angular coordinate on the interval. The same conclusions hold for trigonometric polynomials of degree $<n_j$, with potentially different $C,r_0,n_j$. In the trigonometric case, for these indices the sum $\sum_i m_i v_i$ in FT1 for $V$ equal to that trigonometric space is $\le C n_j$ with a common collar. The same assertion holds for the algebraic spaces. Thus as one increases the allowed number of harmonics, the total contact bound is linear along a single infinite sequence, with a constant independent of that sequence index.

We retain the use of boundedness, the analytic exposed face and RF in FT. The first assertion does not require the automatic tangent disk. The quantitative assertions also use FT2, namely the automatic tangent disk of the proof there.

## EA2. How angular extension propagates

We record a complex analysis argument for a surface chart. Suppose it has a holomorphic graph $R(v,\theta)$ near a complex point. Fix an angular center $\theta_0$ there. On a smaller closed $v$ disk the Taylor coefficients $a_n(v)$ in $\theta-\theta_0$ satisfy $|a_n|\le C D^n$ for some $D>0$. Entire angular extension with uniform bounds on compact angular sets follows on this disk if
$$
                         \sup |a_n|^{1/n}\longrightarrow0.       \tag{EA2}
$$
If (EA2) holds locally on a nonempty open $v$ patch then it propagates through the connected $v$ domain of the chart with angular center fixed, locally uniformly. Indeed in overlapping disks apply the three-circles inequality to each $a_n$, interpolating the bound on a smaller disk with a larger one having just the exponential bound. This advances the region of (EA2). Equivalently at any proposed boundary point in the chart take a disk about a nearby interior point large enough to enclose the proposed boundary point strictly, and interpolate. The conclusion can be transferred to any angular center in an overlapping chart because the first extension is entire in $\theta$, locally uniformly in $v$, and it agrees on the overlap. Angular coordinate shifts by $2\pi$ have no effect on this argument.

This propagation is valid between **any** two regular real surface patches of $\mathcal S^*$ in FT3, even on different sides of a fold of the projection to $(v,\theta)$. To verify it, join real points by a path in the connected surface. Use finitely many sufficiently small analytic coordinate neighborhoods along that path. Each has a holomorphic extension to a complex coordinate ball, with the functions $v,\theta,\rho$ and the projection Jacobian holomorphic there. Local analytic angular branches suffice. The real Jacobian is not identically zero on any open set by FT3 and the existence of the regular seam chart. Thus take regular real points in successive overlaps. Within each ball connect the two specified regular real points by their segment. The Jacobian restricted to the complex line of this segment is nonzero at the ends, so it has only finitely many zeros on the segment. Small detours in that line inside the ball avoid them. Along the resulting compact complex path there is a chain of regular holomorphic graph charts. The previous argument propagates (EA2) through the chain. Agreement is needed only for overlapping germs along the chosen path. No globally single-valued inverse projection in $(v,\theta)$ is asserted.

At an axial cap one may also continue the property to the signed $\rho$ chart through $w=0$ in FT4, near any angular interval where the scalar implicit equation there is simple. Indeed it is a holomorphic chart function of $w,\theta$ there and has a real regular side for $w\ne0$. The propagation within that chart applies without requiring angular coordinates of the axis point itself.

## EA3. Entire values on a small set suffice

We say that a finite positive measure supported in a bounded disk has bounded logarithmic potential if
$$
                   \sup_{z\in\mathbb C}
                     \int\log^+\!\frac1{|z-\zeta|}\,d\mu(\zeta)
                              <\infty.                          \tag{EA3}
$$
This property is preserved by restriction and by fixed similarities. Lebesgue measure restricted to a bounded real interval has this property, by local integrability of the logarithm.

Suppose that on a bounded real subinterval of a graph chart the angular germs are entire on a set carrying such a nonzero measure. Restrict to part of positive mass and scale the $v$ disk so that the chart bounds $|a_n|\le C D^n$ hold on the unit disk and the measure is supported on $|\zeta|\le1/2$. Such a restriction follows by a countable cover with the smaller disks. It suffices that entire germs occur almost everywhere for the measure. For any holomorphic $h$ on the disk bounded by one,
$$
       \int -\log|h(\zeta)|\,d\mu(\zeta)
                 \le C_\mu\inf_{|\xi|\le1/2}(-\log|h(\xi)|) .   \tag{EA4}
$$
For a nonzero function, remove the finitely many zeros in $|z|\le3/4$ by their disk Blaschke factors. The quotient is bounded by one and its negative log modulus is nonnegative harmonic on $|z|<3/4$, so (EA4) holds for it by Harnack. For each removed factor with zero $\alpha$, the negative log modulus is $\log|(1-\bar\alpha\zeta)/(\zeta-\alpha)|$. Its integral is uniformly bounded by (EA3), while its value on $|\xi|\le1/2$ is uniformly bounded below by a positive constant, by the identity for the difference of the squared moduli in FT6. This proves (EA4), with the identically zero case understood separately.

Take $h=a_n/(C D^n)$. Since the angular germ is entire on the designated set, $-n^{-1}\log|h|$ tends to infinity there. Fatou's lemma and (EA4) imply uniform divergence on the half disk. This proves (EA2) on a nonempty open patch from the measure hypothesis. In particular any failure on a set of positive Lebesgue measure would provide such a patch. The set where the germ is entire is measurable by the root test on the Taylor coefficients.

## EA4. Bounded inverse pairs

We need an elementary uniform estimate that does not require any condition at complex angular infinity. Let $f,g$ be holomorphic in the unit disk, satisfy $f(0)=g(0)=0$, $|f'(0)|=|g'(0)|=1$, and be mutually inverse as germs. Then
$$
                        |f(w)|\le1\qquad(|w|<1/16).             \tag{EA5}
$$
Indeed the component $U$ containing zero of $\{|w|<1,\ |f(w)|<1\}$ is simply connected. The interior of any Jordan curve in it stays in the same component by the maximum principle. Also $g\circ f$ is the identity throughout $U$, so $f$ is univalent there. Let $h$ be a Riemann map of the disk onto $U$ with $h(0)=0$, and put $k=f\circ h$. Both $h,k$ are univalent disk maps fixing zero with the same modulus $r$ of their derivatives at zero. As $|\zeta|=t\uparrow1$,
$$
                    \max\{|h(\zeta)|,|k(\zeta)|\}\to1
$$
uniformly. Otherwise a subsequence would have $h(\zeta)$ tending to a point inside the unit disk where $|f|<1$, necessarily in $U$ by local connectivity of the open set and approach from the component. The inverse of $h$ there would contradict $|\zeta|\to1$.

Both moduli on the $t$ circle are at least $tr/4$ by the quarter theorem on the smaller disk. The circular means of $\log|h|$ and $\log|k|$ equal $\log(tr)$, since the only zero is the simple one at zero. Taking the mean of their sum and then the limit gives
$$
                         2\log r\ge\log(r/4),\qquad r\ge1/4 .
$$
The quarter theorem for $h$ now gives the disk of radius $1/16$ inside $U$, proving (EA5).

Here is one proof of the quarter estimate used above. For normalized univalent $H(z)=z+a_2z^2+\cdots$ on the disk, $1/\sqrt{H(1/\zeta^2)}$ is univalent for $|\zeta|>1$, with Laurent series $\zeta-a_2/(2\zeta)+\cdots$. Use the square root with this normalization, available by factoring off the leading term and taking the root of a nonvanishing analytic function on a disk. Equality of two values forces the arguments equal or opposite, and oddness excludes distinct opposite arguments. For a univalent exterior map $\zeta+c_0+\sum_{n\ge1}c_n\zeta^{-n}$ the bounded region inside the image of $|\zeta|=R>1$ has area $\pi(R^2-\sum n|c_n|^2 R^{-2n})$ by the oriented area integral. The orientation is positive from the normalization at infinity and univalence. Letting $R\downarrow1$ gives $|a_2|\le2$. If $b\ne0$ is omitted by $H$, the normalized univalent map $H/(1-H/b)$ has second coefficient $a_2+1/b$, whence $|1/b|\le4$. This proves the required estimate by rescaling.

## EA5. Contradiction at the axis

Suppose (EA2) holds on some open patch. Apply EA2 at an axial point of the positive face, guaranteed by FT3. At a tangential intersection the first Taylor coefficient there that is not identically zero is $c_0/\cos\theta$ in appropriate coordinates by FT4. It would be entire by the angular continuation near $w=0$ and Cauchy differentiation in $w$, which is impossible. At a transverse intersection the coefficient $1/(\lambda+g\cdot e(\theta))$ must likewise be entire. For $g\ne0$ the denominator has a complex zero, seen by multiplication by $e^{i\theta}$ as in FT5. Thus $g=0$.

In this case EA2 gives the signed radius $\rho(w,\theta)$ jointly holomorphic for
$$
                         |w|<r_*,\qquad \theta\in\mathbb C ,
$$
with **one** $r_*>0$. It agrees with the cap germ on the full real circle by analytic identity. For
$$
                     F(w,\theta)=w-2\lambda\rho(w,\theta)
$$
the pair $F(\cdot,\theta)$ and $F(\cdot,\theta+\pi)$ are inverse germs for every complex $\theta$. This is (FT7), first for real angles and then coefficientwise by holomorphic identity. Both linear coefficients are $-1$. Apply (EA5) after scaling $w$ and the output by $r_*$. It follows that $|F(w,\theta)|\le r_*$ for $|w|<r_*/16$, **uniformly on the entire angular plane**. Liouville's theorem makes $F$ independent of $\theta$ on this disk. This gives a rotational open patch on the actual face, forbidden by RF. In combination with EA3 this proves the first assertion of EA1.

## EA6. Quantitative angular approximation

Use the smaller arc $J_0$ and tangent disk of FT2, fixing its center $v_c>0$ so that $R(v_c,\cdot)$ is not entire. This is possible by the result just proved. We may shorten the arc to have length strictly between zero and $\pi$. The function is uniformly bounded for $|v-v_c|<v_c$ and $\theta\in J_0$, and is a holomorphic function of $v$ with values in the continuous functions of $\theta$ there. Indeed continuity in $\theta$ follows from the simple-root construction with its uniform real angular estimates. The Banach-valued differentiation then follows from the scalar Cauchy formula with uniform bounds on compact disks.

For either of the two approximation spaces $V_n$ on $J_0$ in EA1 there is a fixed $C_0>0$ and an unbounded sequence $n_j$ for which
$$
            \operatorname{dist}_{C(J_0)}(R(v_c,\cdot),V_{n_j})
                                      \ge e^{-C_0 n_j}.          \tag{EA6}
$$
If the $n$-th roots of those distances tended to zero, choose approximating polynomials with this same convergence rate. The telescoping series of their successive differences would converge locally uniformly on the whole complex angular plane. To see it, on any fixed compact subset there the norm of a polynomial of degree at most $n$ in either class is bounded by $C_K^{n+1}$ times its supremum on $J_0$. For algebraic polynomials use Lagrange interpolation at $n+1$ equally spaced angles on the arc. Each denominator has size $(|J_0|/n)^n j!(n-j)!$ at node $j$, bounded below exponentially by $n!\ge(n/e)^n$ and $\binom nj\le2^n$. The numerators grow at most exponentially. For trigonometric polynomials multiply by $e^{in\theta}$ and interpolate in $e^{i\theta}$ at $2n+1$ equally spaced angles. The denominator estimate holds up to another constant to power $2n$ since chords dominate a constant times the angular distance on the arc. The multipliers and all numerator factors are bounded exponentially on the prescribed compact set. This proves the claim, and the resulting entire extension would contradict the choice of $v_c$. Hence (EA6).

Take a complex linear functional of norm one on $C(J_0)$ vanishing on $V_{n_j}$ and attaining the distance in (EA6) on the center slice, by Hahn–Banach on the quotient. Applying this functional to $R(v,\cdot)$ gives a holomorphic $f_j(v)$ on the same tangent disk, bounded independently of $j$, with $|f_j(v_c)|\ge e^{-C_0 n_j}$. On real slices it has modulus at most $E_{n_j}(v)$ because the restricted arc is contained in $J$. Jensen's formula and (FT8) now give (EA1) with constants independent of $j$ and $r$ on the stated common collar. Vanishing of the indicated angular distances and their slice contact conditions means a zero of $f_j$ with at least that multiplicity, giving the linear bound on the sum by Jensen as well.

The statements concern angular sections of the geometry in a genuine match. They do not require the angular dependence of either physical wave on a complete circle to be entire. They give no upper bound on the angular complexity of arbitrary physical walls.
