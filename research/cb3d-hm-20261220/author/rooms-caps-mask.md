# A prescribed forward angular cap and all prescribed low incident moments on an actual folded pair

HM author proof. This is a **mixed** physical countertest at $k=1$. The construction retains a second unit atom in the opposite direction. It gives one real chamber phase. It does not supply a traveling-plane solution of the CB problem.

## 1. Statement

For an angular measure $\alpha$ use $\mathcal H\alpha(X)=\int e^{i\omega\cdot X}\,d\alpha(\omega)$ with area measure $d\omega$ for densities. Write $e=e_z$, $M(x,y,z)=(-x,y,z)$ and $J(x,y,z)=(x,-y,z)$. Let $\Pi_L$ denote all spherical harmonic moments through degree $L$, **about the fixed spatial origin**. Equivalently project measures onto the finite-dimensional space $\mathcal P_L$ of spherical polynomials of degree at most $L$. All these conventions are used on the incident measure, before any outgoing correction.

**Theorem.** There is a fixed bounded housing and a fixed analytic legal mirror pair in it with the following property. For every $0<\eta<1$ and integer $L\ge1$, arbitrarily close in the smooth topology to that fixed pair, there are legal analytic $J$-symmetric bodies $A,B=MA$ with one bounded common chamber, one mirror aperture disk and two right-angle crossings, and an incident measure
\[
          \alpha=\delta_e+\delta_{-e}+h\,d\omega,
                 \qquad h\in C^\infty(S^2;\mathbb C)              \tag{P1}
\]
satisfying
\[
       \left.\alpha\right|_{\{\omega_z>\eta\}}=\delta_e,
                       \qquad \Pi_L\alpha=\Pi_L\delta_e .         \tag{P2}
\]
All bodies may be taken without any open rotating patch. Both crossings are exact fixed circles for the entire construction, and $|A\triangle B|$, the volume of the hidden component and the area of the aperture have fixed positive lower bounds. The whole complex scattered FF4 patterns of $A$ and $B$ are equal and nonzero under this incidence. Their physical totals are restrictions of the same real-valued $M,J$-even field defined outside finitely many rings in the common material. In particular both equations of (4) hold exactly with $h_I=0$, using the actual pressure for the incident measure (P1). The hidden Dirichlet eigenvalue one is simple.

For the prescribed **pure** unit incident plane $e^{iz}$ on these very bodies the far fields stay separated, and the full pressure gap (C6) of [rooms-caps.md](rooms-caps.md) holds with a fixed lower bound. One may let $L\to\infty$ and $\eta\downarrow0$ while the chosen bodies tend smoothly to the fixed pair. There are $R_0,c_0>0$ independent of $L,\eta$ such that
\[
              1+\|h\|_{L^1(S^2)}\ \ge\ c_0 L!/R_0^L .           \tag{P3}
\]
In particular this is not a convergent removal of the extra incidence.

The proof combines four exact radial rows in every azimuth, a finite moment prescription inside their annihilator, and controlled regular approximation. The ordinary field norm on the walls alone would not justify taking an inverse of the infinitely many radial systems.

## 2. A scalar template and notation for translation

Use the construction in §§2–6 of rooms-caps.md with these changes. Take no linear angular factor. Replace $D$ there by
\[
                       D=4s\partial_s^2+4\partial_s
\]
in (C1)–(C3), and use the scalar initial polynomial
\[
    P(y,z)=F_\delta(s)+\epsilon(s-a)^2(s-b)^2\delta z^2,
                     \qquad s=\delta(y^2+z^2) .                  \tag{P4}
\]
Take the even Cauchy evolution
$W=\cos(x\sqrt{1+\Delta_{y,z}})P$. The construction applies for the following reasons.

* The leading coefficients of $D^j$ at $c$ are unchanged. The polynomial jets, the strictly positive factor and the signs at both double minima are obtained identically. At $\epsilon=0$, (C3), the two roots, the exact desingularization at $s=c$ and the signed continuation all remain valid, since $\Delta_{y,z}F(s)=\delta DF(s)$. At $\epsilon\ne0$ we use $W$ itself as the defining function in the smooth collars. Its plane data retain the two double factors. No division at $z=0$ is required. The $x^2$ derivative equals minus half the radial second derivative at a crossing, giving slopes $-1,1$ at the two radii.
* In the anisotropy check of §6 there the radial coefficient of the transverse Laplacian is now $1/r$ rather than $3/r$. Thus the root correction includes $1/(2r_i)$ in place of $3/(2r_i)$, without affecting the nonconstant angular term. Fix small $\delta$ and then small nonzero $\epsilon$ as there, obtaining a pair with no rotational symmetry. This absence persists for nearby smooth bodies: a sequence of symmetric ones would have axes through their centroids, with a subsequence of unit directions converging to an axis of the limiting body. Infinitesimal rotation tangency on any open patch of each connected analytic wall would give full rotational invariance. This later argument does not require $z$ reflection.
* At $\epsilon=0$ the high angular exclusion for $Q$ and the nonvanishing of the true pressure at every order use only rotation, the radius bound and the prescribed plane. Thus (C6) holds by the identical band test and compactness argument. The same proof gives a uniform pure pressure gap for all sufficiently close paired smooth deformations. The pure far fields differ on the rotating pair, since equality would give a full room mode with exactly that pressure by continuation and restriction of the actual field. Stability of the two own exterior problems gives a positive pure FF4 discrepancy bound in a smaller neighborhood. We take $\epsilon$ within it.
* The hidden restriction of $W$ is positive in $H$ by the first-root construction, including at the transverse axis. Positivity persists under the small change since the roots are simple away from the crossings, and near a crossing the $x^2$ derivative is strictly negative and the data have a positive double factor. This property is stable for small field perturbations preserving the same two double rows. Therefore the Dirichlet eigenvalue one on $H$ is simple throughout by the positive first-mode argument of rooms-caps.md.

Fix this template and a large closed ball $\overline B_D$ containing all its walls and chambers in its interior. Use coordinates $X=(x,y,z)$ relative to it, and write $a_*=r_i,\ b_*=r_o$ for the two physical radii. Fix a nonempty compact interval $K$ with interior strictly inside $(a_*,b_*)$ and both endpoints there as well. All source rings
\[
              Y_c(\psi)=(0,c\sin\psi,c\cos\psi),\quad c\in K
\]
have uniform clearance in the common material. We will translate the whole apparatus by $T e$ for one sufficiently large fixed $T\in2\pi\mathbb N$. This preserves both reflections and leaves the prescribed plane unchanged. A relative incident density or measure is multiplied by $e^{-iT\omega_z}$ in the global convention. For a measure $\mu$ put
\[
               \mathcal M\mu=\Pi_L(e^{-iT\omega_z}\mu).
\]
The same abbreviation applies to densities with area measure understood. This translation will be fixed before choosing $L,\eta$.

For a list $\lambda$ of real smooth even angular densities on finitely many source rings define
\[
 \begin{split}
 S\lambda(X)&=\sum_c\int\frac{\cos |X-Y_c|}{|X-Y_c|}
                                   \lambda_c(\psi)\,\frac{d\psi}{2\pi},\\
 A\lambda(\omega)&=\sum_c\int e^{-i\omega\cdot Y_c}
                                   \lambda_c(\psi)\,\frac{d\psi}{2\pi}.
 \end{split}                                                      \tag{P5}
\]
We use $\|\lambda\|=\sum_c\|\lambda_c\|_{L^1(d\psi/(2\pi))}$. Let $\mathcal R$ be the four complete rows on the plane $x=0$ of value and radial derivative at $a_*,b_*$. Use normalized cosine Fourier decompositions in $\psi$ or $\phi$ measured from $z$. We impose $M,J$ symmetry throughout. An angular measure is called Hermitian if it is fixed by $\mu\mapsto\overline{\mu(-\,\cdot)}$. Its Herglotz field is real. In particular $A\lambda$ is a Hermitian smooth density for real $\lambda$.

## 3. Four source circles and the inverse on actual incident waves

There exist four fixed distinct radii in the interior of $K$ and a real linear map $D_0$ from Hermitian symmetric incident measures $\mu$ to smooth even real densities at those four radii with
\[
                \mathcal R(\mathcal H\mu+S D_0\mu)=0 .           \tag{P6}
\]
We give the estimates needed for this assertion and the later simultaneous approximation. For each $n\ge0$ the $n$th cosine mode of $S$ has radial coefficient
\[
  L_n(r,c)=\int e^{-in\phi}
       \frac{\cos\sqrt{r^2+c^2-2rc\cos\phi}}
            {\sqrt{r^2+c^2-2rc\cos\phi}}\frac{d\phi}{2\pi}.
\]
The four rows on these columns are invertible for every $n$ for a simultaneous choice of the four radii, with inverse norm at most $C^{n+1}$.

For clarity this is the real-kernel version of the transfer estimate of rings.md. At fixed order the four row functions are analytic in $c$ on $(a_*,b_*)$ and independent. Near either endpoint the associated derivative row has a nonzero simple-pole leading term and the value has a nonzero logarithmic term, while the opposite pair are analytic. To see the leading terms set $v=2\sin(\phi/2)$ near zero. The denominator is $\sqrt{(c-r)^2+rc v^2}$. Integrating its reciprocal with constant weight gives a nonzero multiple of $(rc)^{-1/2}\operatorname{arsinh}(d\sqrt{rc}/|c-r|)$ for a fixed cutoff $d>0$. The symmetrized numerator times the Jacobian differs from its constant by $O(v^2+(c-r)^2)$ with radial derivative $O(|c-r|+v^2)$. The integrated remainder and its first radial derivative are bounded. This proves independence, including on each open subinterval by analyticity. The corresponding determinant is therefore nonzero for a dense open set of the ordered choices in $K$. Intersect these sets for all orders by Baire.

For the bound as $n\to\infty$, set $q=\min(r,c)/\max(r,c)$ and $d_n=4^{-n}\binom{2n}n$. After extracting $q^n d_n$, the kernel and its derivatives at separated pairs are those of $|r^2-c^2|^{-1/2}+O(1/n)$. Indeed with $\zeta=q e^{i\phi}$ factor the kernel as $(1-\zeta)^{-1/2}B(\zeta)$ with
\[
 B=\frac{\cos\big(\max(r,c)\sqrt{(1-\zeta)(1-q^2/\zeta)}\big)}
                {\max(r,c)\sqrt{1-q^2/\zeta}} .
\]
This is analytic on an annulus containing the unit circle and has $B(1)=|r^2-c^2|^{-1/2}$. The Laurent coefficient at order $n$ is $q^{-n}L_n$. Subtract $B(1)$, factor $1-\zeta$ from the difference and convolve the exponentially decaying Laurent coefficients of the quotient with those of $(1-\zeta)^{1/2}$, which are $O((1+n)^{-3/2})$. The estimates are uniform on small complex neighborhoods of the separated pairs, so Cauchy's estimate gives the differentiated assertion after extraction.

In the two lower-radius rows subtract $n/a_*$ times the value from the derivative, and in the two outer rows add $n/b_*$ times the value to the derivative. Any two-column minor in either block has its two exponential factors $q^n d_n$ times a nonzero leading determinant plus a relative $O(1/n)$ error. The leading rows are the positive inverse square roots and their derivatives, whose derivative-to-value ratios are distinct for the two radii. In the four-row determinant expansion the unique dominant term assigns the two smallest source radii to $a_*$ and the two largest to $b_*$ since $a_* b_*/c^2$ strictly decreases. Thus the inverse bound follows from cofactors, absorbing polynomial factors in the exponential. This proof does not discard high orders.

For an arbitrary complex direction $\omega\in\mathbb C^3$, apply the real-matrix row solves complex linearly to the $M,J$-symmetrization of $e^{i\omega\cdot X}$. The Fourier coefficients in the four rows have bounds
\[
   C(1+n+|\omega|)\,e^{C|\omega|}\frac{(C|\omega|)^n}{n!}.
\]
Expand the two exponentials in $e^{\pm i\phi}$ on the plane and group powers differing by $n$. The inequality $(n+j)!\ge n!j!$ and the exponential series bound the remainder, including after one radial derivative. Hence the solved density vector depends holomorphically on $\omega$ and is bounded in each fixed angular $C^j$ norm by $C_j e^{B|\omega|}$ for some fixed $B$ large enough. The constants may depend on the initial four radii, $a_*,b_*$, but not on any later $L,\eta,T$. Integrating these solutions against $\mu$ defines $D_0\mu$ with (P6). On the real sphere the densities are real for Hermitian input by realness of all the rows.

## 4. Independent finite outgoing moments within the exact four-row kernel

Now allow any finite list of circles with radii in $K$ and real even trigonometric-polynomial densities. On the subspace
\[
                      \mathcal R S\lambda=0
\]
the map $\lambda\mapsto\mathcal M A\lambda$ is onto the finite-dimensional real space $\mathcal P$ of $M,J$-invariant Hermitian spherical polynomials of degree at most $L$. This holds at every fixed translation. In particular a linear right inverse $B_0$ exists using only finitely many additional radii and finitely many modes, by taking preimages of a basis.

Indeed, if $g\in\mathcal P$ annihilated the range, with real scalar product given by the real part of the complex $L^2$ inner product, consider the entire function
\[
          Z_g(Y)=\int_{S^2} e^{-i\omega\cdot(Y+Te)}
                                      \overline{g(\omega)}\,d\omega .
\]
It is real on real arguments and even under $M,J$. Its $n$th cosine coefficient on $Y=Y_c(\psi)$, as a function of $c\in K$, pairs to zero against all finite real point combinations in $c$ annihilated by the four mode-$n$ rows. This follows directly by taking only this angular order in $\lambda$. Thus this coefficient belongs to the span of the four real row functions of §3. This finite-dimensional statement follows by factoring the functional through the four values on the vector space of finite point combinations. The analytic identity extends to $(a_*,b_*)$. Since the coefficient of $Z_g$ is regular also at both endpoints, the separate pole and logarithm tests force all four multipliers to vanish. This holds for every order. Consequently $Z_g$ vanishes on the annulus in $x=0$ and has zero $x$ derivative there by parity. Unique continuation gives $Z_g=0$ everywhere. Differentiation of the entire wave at $-Te$ gives all polynomial moments of $\bar g$ equal to zero, hence $g=0$, proving the assertion.

## 5. Exact moments and approximation in the norm including the solve

Choose a fixed integer $k_0\ge 6$ for the desired smooth accuracy, allowing it to be increased later. Use the normed output
\[
    \mathcal D\mu=(\mathcal H\mu|_{\overline B_D},D_0\mu)
              \in C^{k_0}(\overline B_D)\times\bigoplus_{1}^4 L^1(S^1).
\]
In this section one may first complexify and impose only $M,J$ symmetry. For a direction $\omega$ let $b(\omega)$ be the output $\mathcal D$ of the symmetrized plane, extended to complex directions as in §3. It is entire and
\[
                            \|b(\omega)\|\le C_{k_0} e^{B_1|\omega|}.
\]
We may take $B_1>\max(B,D)$ independent of $k_0$ by absorbing any fixed polynomial into a small extra exponential. **Fix once and for all** $T\in2\pi\mathbb N$ with $T>2B_1$. This makes the translated housing finite and independent of all the requested angular data.

Put $\mathcal B=\{|\omega_z|<\eta/2\}$. Smooth densities with compact support in $\mathcal B$ can approximate in the $\mathcal D$ norm any target generated by finite incident measures or finite derivatives of directions, while matching **arbitrary** prescribed values of $\mathcal M$ exactly in the appropriate symmetry space. In the Hermitian case both densities and target are taken in the real form. We prove this density statement, including independence of the moments.

For complex data the vector $b(\omega)$ is analytic on the sphere. A continuous linear functional $\ell$ on the first output and a linear combination of moments annihilating all test densities in the band would give
\[
                     \ell b(\omega)+e^{-iT\omega_z}P(\omega)=0      \tag{P7}
\]
there, with $P$ an $M,J$-invariant spherical polynomial. This follows also for symmetrized densities since the entire expression is invariant. By analytic continuation (P7) holds on the sphere. If $P\ne0$, take a real horizontal unit vector $u$ on whose meridian $P$ is not identically zero. Continue the identity on $\omega=u\cos w+e\sin w$ to $w=i t$. Its Euclidean complex norm is at most $2\sinh t$ for large $t$. The factor $e^{-iT\omega_z}$ grows as $e^{T\sinh t}$ and $P$ restricts to a nonzero Laurent polynomial in $e^t$, bounded below by $c e^{-C t}$ there for large $t$. This contradicts the exponential type of $b$. Thus $P=0$ and $\ell b$ vanishes for all real directions. It also annihilates their tangential derivatives. By Hahn–Banach this proves density in the product of the indicated closed output span with the entire moment space. In particular the moment map alone is onto by finite dimensionality. A fixed linear right inverse using smooth densities in the band corrects a small moment error with a small output error. Averaging with the Hermitian involution gives exactly the real statement, since all operators commute with these real structures.

The scalar template $W$ is among the allowed targets with output $(W,0)$. In fact differentiation at zero transverse frequency of
$e^{i\xi\cdot(y,z)}\cos(x\sqrt{1-|\xi|^2})$
with $P(i^{-1}\partial_\xi)$ gives $W$ as in §1 of rooms-caps-mixed.md. It has zero four rows so the differentiated $D_0$ components vanish by the solves at every order. This justifies using a target that itself need not be a finite angular measure.

We also need a bounded linear approximation for a family of measures. Given any $\rho>0$ there is a real linear map $\mathcal B_0$ from Hermitian $M,J$-invariant finite measures to a finite span of smooth Hermitian densities supported in the band such that
\[
       \mathcal M(\mu+\mathcal B_0\mu)=0,\qquad
       \|\mathcal D(\mu+\mathcal B_0\mu)\|\le\rho\|\mu\|_{\rm TV}.  \tag{P8}
\]
For proof work first on the complex symmetrized point masses. Approximate the negatives of their output-moment pairs by the preceding result. These targets vary continuously with direction on a compact sphere. Choose finitely many approximants and a continuous partition of unity in direction so that both errors are uniformly small. Integrate the resulting finite linear combination against a measure, then correct the remaining moment error by the fixed right inverse, taking the initial tolerances sufficiently small for its norm. Finally impose the real structure. This proves (P8) with no boundedness assertion uniform in the requested parameters.

## 6. Close all the angular rows

Work in relative coordinates. Include in the source list the original four radii and the finite extra ones of §4. Combine identical radii. Let
\[
       P_H=\tfrac12(\delta_e+\delta_{-e}),\quad
       P_A=\tfrac12(\delta_e-\delta_{-e}),\qquad
       \lambda_*=B_0(4\pi i\,\Pi_L P_A).
\]
Indeed $iP_A$ is Hermitian. Define
\[
 D_1\mu=D_0\mu-B_0\,\mathcal M A D_0\mu .
\]
It satisfies (P6) in place of $D_0$, has $\mathcal M A D_1\mu=0$, and obeys $\|D_1\mu\|\le C_1\|D_0\mu\|$ at the given fixed parameters. On the real $L^1$ source space all norms of $A\lambda$ in fixed finite smooth orders are bounded by constants times $\|\lambda\|$, by direct differentiation in (P5).

Choose a smooth real odd function $\chi(\omega_z)$ equal to one for $\omega_z\ge\eta$. For real source densities define the Hermitian measure
\[
                   K\lambda=\frac{i}{4\pi}\chi A\lambda\,d\omega .
\]
It respects both symmetries. Apply (P8) to it and put
\[
                        K_1\lambda=K\lambda+\mathcal B_0 K\lambda.
\]
Thus $\mathcal M K_1\lambda=0$, and $\|\mathcal D K_1\lambda\|\le C\rho\|\lambda\|$. Choose $\rho$ small enough that $\|D_1 K_1\|<1/2$. This estimate uses the full four-row cost and all azimuths.

Let $N>0$ be a large real amplitude, to be chosen. By §5 choose a smooth Hermitian density $h_0$ supported in the band so that
\[
 \begin{split}
 q_0&=\delta_e+\delta_{-e}+h_0\,d\omega,\qquad
                     \mathcal M q_0=\Pi_L P_H,\\
 \|\mathcal H q_0-NW\|_{C^{k_0}(\overline B_D)}
                    +\|D_0 q_0\|&<1 .
 \end{split}
\]
This is approximation of the target after subtracting the pair of given atoms, with independent prescription of the moments. The unit coefficient of each atom is kept exactly.

Now solve, on the real even source space with the $L^1$ norm,
\[
     \lambda=\lambda_*+D_1 q_0+D_1 K_1\lambda,\qquad
                             q=q_0+K_1\lambda .                  \tag{P9}
\]
The operator bound gives a unique solution by the Neumann series with
$\|\lambda\|\le 2(\|\lambda_*\|+C_1)$, independent of $N$. The solution densities are smooth since the right side of (P9) consists of the finite trigonometric-polynomial corrections and the factorially convergent solves of §3. These are exact equations. They imply
\[
     \mathcal R(\mathcal H q+S\lambda)=0,\qquad
     \mathcal M q=\Pi_L P_H,\qquad
                 \mathcal M A\lambda=4\pi i\,\Pi_L P_A .          \tag{P10}
\]
For example the correction from $B_0$ always has both zero rows at both radii, so the entire plane-trace equation uses (P6), not a truncation of it.

## 7. Geometry, incidence and exact physical identification

On compact collars of both true walls, the closures of the hidden chamber and the aperture, all kept a fixed distance from the carrier interval, define
\[
             U=\mathcal H q+S\lambda .
\]
This real analytic real-valued field is even under $M,J$. We use it also throughout the complement of all source circles. On the stated compact regions, (P8)–(P9) and source separation give
\[
                         \|U-NW\|_{C^{k_0}}\le C_2
\]
independently of $N$. For each fixed $L,\eta,k_0$ take $N$ sufficiently large. The field $U/N$ is close to $W$ and the four rows (P10) are exactly zero in all azimuths. Thus at either crossing the data have the original positive double factors and the $x^2$ derivative is strictly negative. The signed square-root continuation near both circles and the simple graph continuations elsewhere, including the closing fold, give the physical walls as in §2. In more detail the analytic equation in $x^2$ yields a root equal to the plane value times a positive analytic factor. Removing the exact double factor in $(r-r_*)^2$ from the plane value loses at most two fixed derivatives by the integral Taylor formula. The signed roots therefore approach the template in any prescribed finite order by increasing $k_0$ and then $N$. The simultaneous ambient isotopy of rooms-caps.md §6 gives the same topology, components and strict geometric bounds. In particular the sources stay strictly inside the common material and the hidden restriction of $U$ is positive. No limit field is used to declare either wall exact.

For $v_\lambda$ replace the cosine in $S\lambda$ by the outgoing exponential. The elementary spherical average of a plane wave gives
\[
       S\lambda=v_\lambda-\frac{i}{4\pi}\mathcal H(A\lambda\,d\omega).
\]
Translate the body by $Te$ as already fixed. Its global incident measure and outgoing FF4 amplitude are exactly
\[
 \alpha=e^{-iT\omega_z}\left(q-\frac{i}{4\pi}A\lambda\,d\omega\right),
              \qquad F_{\rm sc}=4\pi e^{-iT\omega_z}A\lambda .
                                                                    \tag{P11}
\]
Since $T\in2\pi\mathbb N$, both point masses have coefficient one. On $\omega_z>\eta$ both band densities vanish, and the $i\chi A\lambda/(4\pi)$ in $q$ cancels the smooth outgoing subtraction there exactly. This proves the cap statement including the entire distributional germ. By (P10)
\[
                   \Pi_L\alpha=\Pi_L(P_H+P_A)=\Pi_L\delta_e .
\]
Moreover $\mathcal M A\lambda\ne0$ by its degree-one component, so the actual FF4 amplitude in (P11) is nonzero.

All sources in (P11) are strictly inside both bodies. The entire incident field and the outgoing correction therefore solve the full Helmholtz problem on each own exterior, with the complete zero traces just constructed. Exterior uniqueness gives the physical totals. Their common expression is $M$ even, including inside the hidden chamber, and their actual aperture derivatives are zero. On $Q$ it is a full Dirichlet eigenfunction and on $E$ it is the true envelope solution by Dirichlet uniqueness. Thus $a=-i U|_I$ in the translated coordinates gives both the full pressure equality and the exact return. This is a single real direction in the chamber, which cannot serve as two physical phases of a traveling plane. The $J$ symmetry gives the half-turn relation as well.

## 8. Cost and comparison to earlier mixed examples

In a sufficiently small fixed smooth neighborhood the pure FF4 discrepancy is bounded below, and the operators from incident $C^1$ norm on an enclosing ball to each scattered FF4 pattern in $L^2$ are uniformly bounded. For the latter, use the common truncated variational domain after pullback as in (C6), lift the Dirichlet data by multiplying the negative incident field by a fixed smooth cutoff, then take the exterior far field from Cauchy data on an outer free sphere. Interior estimates in its free annulus bound those data by the local $H^1$ solution norm. All the chosen bodies can be kept in this neighborhood. Linearity and equality for (P1) give a uniform positive lower bound for the $C^1$ norm on this ball of $\mathcal H(\alpha-\delta_e)$. In the plane-wave expansion all Taylor polynomials through degree $L$ integrate to zero against this difference. For a first derivative use the extra linear factor in $\omega$ and truncate the exponential at $L-1$. The two remainders on a fixed enclosing ball of radius $R_0\ge1$ are bounded by $C R_0^L/L!$ times the total variation $1+\|h\|_1$. This proves (P3).

The opposite atom is essential for the present construction. The real field $U$ has at infinity a real nondecaying incident sum $e^{iz}+e^{-iz}$ with the regular waves and the scattered wave decaying there. Removing just the backward atom and using only smooth corrections changes the number of real phases forced at infinity. In fact a smooth density and an outgoing correction both tend to zero along the $z$ axis, by averaging in the polar cosine for the former. A single traveling plane then cannot have a real total after any fixed scalar phase. There is no weakly bounded family of (P1) yielding a pure limit via the low moments because of (P3).

The warning about angular rank and opposite atoms in the frozen map §7.1, especially R14, R15 and R28, is relevant here. The actual finite-moment and angular-germ phenomenon is already present for nested pairs in R893. In its belt version, under its stated corrected C095 hypotheses, there is only **one** unit atom, with a smooth correction supported in a forward belt, and the pair can stay near concentric seeds. R998 also concerns a genuine nested one-atom matching with a nonzero smooth belt correction. The finite-time two-band experiment of the CB band stage uses the stated historical central estimates and allows phase control with moving nested walls. These are stronger on the number of atoms. The present construction is independent of those historical hypotheses and realizes the phenomenon in a different physical geometry with a bounded common fluid, actual mirror crossing, no continuous rotation, the prescribed $J$ symmetry, exact hidden return and nonzero outgoing radiation. It gives neither an angular phase path nor any control reducing the auxiliary terms to zero. The conclusions of R893 for a **fixed** pair are consistent with the theorem because the actual pair is allowed to change with $L$.

The power estimate and the two measurements in (P2) all refer to the fixed global origin. The number $T$ is fixed independently of $L,\eta$ to make the finite moment constraints independent of the local inverse estimate. There is no corresponding assertion for every possible moving expansion center or for a single pair matching all orders.
