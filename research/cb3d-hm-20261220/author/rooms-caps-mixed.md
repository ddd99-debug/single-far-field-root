# A genuine radiating calibration on the folded chambers

HM author construction. The previous [folded examples](rooms-caps.md) use entire polynomial-wave fields for their exact aperture gluing. Here we replace these by regular incident Herglotz waves plus a **nonzero outgoing field**. The density of that incident wave is smooth on the sphere. It has no incident plane atom. These are physical comparison experiments only. We retain the negative conclusion (C6) for the original coefficient-one $e^{iz}$ on the very same bodies.

## Statement

Keep the two fixed radii $r_i,r_o$ and $M,J$ of rooms-caps.md for one such choice of small fixed $\delta$. Choose any nonempty finite set of distinct radii $c_j$ strictly between $r_i,r_o$ and real coefficients $b_j$, not all zero. Put
\[
 \begin{split}
 Y_j(\psi)&=(0,c_j\sin\psi,c_j\cos\psi),\\
 v_\lambda(X)&=\sum_j b_j\int_0^{2\pi}
       \frac{e^{i|X-Y_j(\psi)|}}{|X-Y_j(\psi)|}
                \lambda(\psi)\,\frac{d\psi}{2\pi}.
 \end{split}                                                      \tag{M1}
\]
There are two versions.

1. There exists a finite rotating analytic mirror pair as close to the original rotating folded pair as desired, with the two crossing radii unchanged and a smooth incident Herglotz wave $p_*$, whose two true physical totals equal $p_*+v_\lambda$ on their respective own exteriors, with $\lambda=e^{i\psi}$. This common expression has linearly independent real and imaginary parts on every open chamber. It is $M$ even. The two phases are $J$ even and odd respectively.
2. There exists a finite analytic mirror pair without any open rotating patch, still $J$ symmetric, as close as desired to one fixed small nonzero deformation (C5), with the same properties except that $\lambda=\cos\psi$ and the total is real. This single real mode is $J$ even. The incident and outgoing parts are individually complex in general.

All carriers in (M1) lie strictly inside the common material. In both cases the exposed pressure for this smooth Herglotz incident wave is in the exact range of $T$ on the return space with $h_I=0$, and the entire outgoing far field is nonzero. No merely local Cauchy pressure is used. For the original prescribed $p=e^{iz}$ the full pressure on the return space remains positively separated on the fixed band, with no hypothesis on $h_I$. Thus the positive comparison does not survive a substitution of the prescribed incident field.

## 1. Smooth waves with exact finite interpolation

For real polynomials $P(y,z)$ set
\[
         {\cal P}_P(X)=\cos(x\sqrt{1+\Delta_{y,z}})P(y,z)
\]
with the finite series convention of (C5). On any fixed compact set and to any fixed number of derivatives, these fields are approximated by real-valued $M$-even Herglotz waves with smooth density. Indeed the wave
\[
 e^{i\xi\cdot(y,z)}\cos(x\sqrt{1-|\xi|^2})
\]
is an average of two plane waves on opposite $x$ hemispheres for $|\xi|<1$. Applying $P(i^{-1}\partial_\xi)$ at zero gives precisely the stated field by the Cauchy data and analytic uniqueness. Smoothly mollify this finite distribution of derivatives at zero inside a small transverse disk. The chart Jacobian transfers the resulting smooth density to the sphere. Real part and $M$ projection preserve the approximation and the smooth Herglotz class, since conjugating a wave reflects its incident direction and conjugates its coefficient.

For version 1 approximate the real field $z\Phi$ of (C2) retaining just its angular cosine order one. For version 2 approximate $U_\epsilon$ of (C5) retaining just cosine orders one and three. These projections preserve convergence in smooth norms on a ball about the origin by angular averaging of rotations and reflection, and preserve smooth incident densities. The retained cosines are odd in $z$ and even in $y$. In version 1 take the partner by replacing $\cos\phi$ with $\sin\phi$ by rotation, where $z=r\cos\phi,y=r\sin\phi$.

For each retained order $m$ use the four real linear functionals on its coefficient at $x=0$ given by value and first $r$ derivative at $r_i,r_o$. They are independent on these smooth Herglotz waves. For polynomial data $r^m\cos(m\phi)P_0(r^2)$ the coefficient is $r^m P_0(r^2)$. Ordinary cubic Hermite interpolation of $P_0$ gives arbitrary four values since the radii are positive and distinct. Approximate four such fields as above, separately in each order. Invertibility of the resulting four-by-four matrix persists under sufficiently close approximation, proving independence and giving a fixed real linear right inverse by smooth waves. In particular any error in these rows tending to zero can be corrected exactly with arbitrarily small change in any prescribed compact smooth norm.

## 2. Introduce the genuine sources and recover the walls

First consider real angular density $\cos\psi$. In (M1) replace the kernel by $\cos|X-Y_j|/|X-Y_j|$, and call the resulting field $S$. It is real analytic off the finitely many source circles, $M$ and $J$ even, odd in $z$, and purely in order $\cos\phi$. This last fact follows by angular convolution with the even kernel as a function of angular difference. Using $\sin\psi$ instead produces the same coefficient times $\sin\phi$.

All source circles lie inside the unperturbed common material since $f<0$ strictly there and $g>|f|$. Choose compact smooth collars of the two physical walls, of the aperture, and of the crossing circles, avoiding the sources. Include all rotations of those collars used when taking angular coefficients, or take a compact ball with small rotation-invariant tubular neighborhoods of the sources removed. Work initially with $t S$ for $t>0$ small. On this fixed compact set it is small with derivatives of any fixed order. Add the smooth Herglotz approximation of the corresponding real polynomial field, and correct its four rows per angular order as in §1, including the rows of $tS$ in the correction. Denote the resulting normalized field by
\[
                            U^0=H_0+tS
\]
where $H_0$ is the whole regular Herglotz contribution. The original desired four rows are exactly zero in every retained order by (C5) or (C2). The corrections tend to zero as $t$ tends to zero and the approximation improves. In version 1 do the same rotation as above for the partner. Its four rows also vanish.

The quotient $U^0/z$ is real analytic across $z=0$ in the regular collars. Its derivatives converge there on smaller compact sets to those of the original divided profile by oddness and integration of the $z$ derivative on short segments where the denominator is small. Near the two circles the quotient at $x=0$ keeps the double factors in the radial variable by the four rows and angular finiteness. In particular $\cos(3\phi)/\cos\phi=2\cos(2\phi)-1$ removes the apparent quotient singularities. Its coefficient of $x^2$ at each crossing is strictly negative for small perturbations. It therefore defines the same two signed analytic sheets by implicit solution in $x^2$ and signed square root as in §§3,6 of rooms-caps.md. The physical slopes still have moduli one by the divided equation there. The other compact parts continue by the ordinary implicit theorem in their nonzero-gradient collars, including the positive closing arc. The analytic sheets agree on overlaps by local uniqueness. In version 1 the divided profile is radial in the transverse variables and the partner vanishes on exactly the same selected walls.

The paired isotopy from §6 of the folded construction applies here. In particular the legal smooth balls and both connected exteriors, one bounded common chamber, the aperture, exposure and strict nonidentity all persist. We keep the source circles inside the common material by taking the perturbation smaller than their fixed collar clearances. The change can be made arbitrarily small in every fixed finite smooth norm and hence in any given neighborhood in the smooth topology. In version 2 the strict anisotropy of the lower-sheet second coefficient and the width inequalities persist. The two coordinate reflections and connected analyticity then exclude rotational patches exactly as in that construction.

## 3. Identify the exact incident and outgoing parts

Rescale by $1/t$ to restore the specified coefficients $b_j$. In version 1 take the first construction plus $i$ times the rotated one. Write $H$ in this paragraph for the corresponding regular Herglotz sum divided by $t$, and use the single real construction divided by $t$ in version 2. The total is
\[
 H(X)+\sum_j b_j\int_0^{2\pi}
       \frac{\cos|X-Y_j(\psi)|}{|X-Y_j(\psi)|}
                             \lambda(\psi)\frac{d\psi}{2\pi}.
\]
The exact incident wave making this total equal $p_*+v_\lambda$ is
\[
 p_*(X)=H(X)-\frac{i}{4\pi}\int_{S^2}e^{i\omega\cdot X}
                \left(\sum_j b_j\int_0^{2\pi} e^{-i\omega\cdot Y_j(\psi)}
                              \lambda(\psi)\frac{d\psi}{2\pi}\right)\,d\omega .
\]
This uses the spherical average $\sin|X-Y|/|X-Y|$ of a plane wave, obtained by integrating in the polar cosine. In particular $p_*$ has a smooth density on the sphere. All the sources are interior to both materials and the correction (M1) is genuinely outgoing in both full own exteriors. Since both full zero walls have been constructed, uniqueness of the exterior Dirichlet problem identifies these expressions with the actual physical totals. The scattered amplitude is $4\pi$ times the parenthesis above in FF4 convention, even under $M$. It is nonzero. Along $\omega=(\sqrt{1-u^2},0,u)$ the odd powers of $u$ in that parenthesis have coefficients equal to nonzero fixed multiples of $\sum_j b_j c_j^{2n+1}$ at orders $2n+1$. Indeed the cosine moments $\int\cos^{2n+2}\psi\,d\psi$ are positive and the sine terms vanish. The first as many such sums as there are radii cannot all vanish by the Vandermonde determinant in the distinct $c_j^2$.

Since this common expression is even in $x$, its aperture derivative is zero. Its restrictions supply the full chamber return with $a=-i U|_I$. Its restriction to $E$ vanishes on the filled envelope wall and is the true $Z[p_*]$ by exterior uniqueness, so $Ta$ agrees with the actual $\beta[p_*]$ on all of $\Sigma$. In version 1 the independent factors $\cos\phi$ and $\sin\phi$ multiply the same nonzero real meridian function, giving independence on every open region by continuation. In version 2 the total is a nonzero real solution.

In contrast (C6) for $p=e^{iz}$ persists under all these sufficiently small changes, by precisely the same compactness and exterior stability proof there. Thus the two physical pressure calculations use the same pair of complete finite bodies, the same fixed frequency, and the whole return space. This does not give a density-removal procedure. In particular the construction uses no bound on the cost of the auxiliary incident wave. It need not approximate the prescribed one even locally after rescaling. Matching under this smooth illumination cannot be used as a CB counterexample.
