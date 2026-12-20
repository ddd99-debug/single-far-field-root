# Independent countercheck of the twist obstruction at the equatorial merger

This is an author-side stress test of the proposed improvement to cost.md, not a formal review. I checked the equations against R147 and recalculated the Cartesian third jet and the transverse transport. The proposed obstruction holds for every fixed $0<\epsilon<1$ under (30). No smallness of $\epsilon$, angular Fourier cutoff, estimate on the source norm, or independence of two separate incident waves is needed. In particular the conditional cost estimate (31) concerns a class now excluded by this stronger local argument. The obstruction does not follow from the nondegeneracy assumption of (29) alone.

## 1. A local version of the claim

Use the field and the two real smooth radial zero graphs of cost.md. Write $s=R/r$, $t=u_Z$ and $C=\cos\theta$ with $\theta$ near $\pi/2$. In particular $C$ is a valid signed coordinate there. At $t=0$ the inverse radii are $1\pm\epsilon C$. Let $F=\Re U$ and $v=\Im U$. It suffices to assume
\[
 \begin{split}
 F(s,C,0)&=(s-1)^2-\epsilon^2 C^2+
                           O((|s-1|+|C|)^4),\\
 F_{st}(1,0,0)&=F_{sCt}(1,0,0)=0,                               \tag{F1}
 \end{split}
\]
and that on one of these two graphs at a sequence of nonzero $C$ tending to zero with $t=0$ we have
\[
                                v_s=0 .                          \tag{F2}
\]
Then the proposed two walls are impossible. In (30) the real error on the first row has order at least eight at this point. The second row supplies the two derivatives in (F1), and the imaginary part of the $s$ derivative of the first row vanishes on both equatorial graphs. Thus it gives (F2) including when $\sigma=0$ and after any adjustment of $B_\epsilon$. Only the one point and a sequence on one surface are used.

The argument is local in the true shared field away from its source sphere. For the use here it is real analytic on an entire neighborhood of this point, since $r_c<R$. Its imaginary part is not identically zero on any open subset. Otherwise analytic continuation in $r>r_c$ would contradict $v=\sin Z+O(1/r)$ on the positive axis. More generally the same reasoning applies after multiplying $U$ by any fixed nonzero complex scalar and testing (F1)–(F2) for the resulting two real components. This is a choice of projections for a proof, not a change in physical illumination.

## 2. The Cartesian cubic, including the signed tilt

The two equatorial labels have distinct derivatives at $C=0$. Smooth labeling cannot switch through the point since the two slopes are different. The sheets therefore intersect transversely on a smooth curve near the point, by the implicit function theorem. The equatorial graphs meet locally only at $C=0$. The total field has vanishing gradient along the intersection because it vanishes on the two transverse sheets. In particular $F_t(1,0,0)=0$.

Put $Y=s-1$. The exact equation in $(s,C,t)$ is
\[
 s^2 F_{ss}+(1-t^2)F_{tt}-2tF_t+
 \frac{(1-C^2)F_{CC}-CF_C}{1-t^2}+\frac{R^2}{s^2}F=0 .
\]
At the point this gives $F_{tt}=-2(1-\epsilon^2)$, and differentiating in $s$ gives $F_{stt}=-4$ by (F1). The degree-two term is
\[
                       Y^2-\epsilon^2 C^2+F_{Ct}Ct-(1-\epsilon^2)t^2 .
\]
The Hessian annihilates the nonzero tangent to the intersection since the gradient vanishes along it. The determinant of the $(C,t)$ block must vanish, so we can and do define the **signed** number $\beta=-F_{Ct}/(2\epsilon)$ with $\beta^2=1-\epsilon^2$. Either sign is permitted. The term is $Y^2-(\epsilon C+\beta t)^2$. In the degree-three term the only monomials containing $Y$ are $-2Yt^2$ and a possible multiple of $Y^2t$. This last multiple vanishes under (30), but does not need to vanish under (F1).

Use local orthonormal Cartesian coordinates after scaling all lengths by $R$. Write the point of space as $R(x,1+n,z)$ relative to the original origin. The coordinate $n$ is the outward radial direction at the merger, not a material normal. Direct expansion gives
\[
 \begin{split}
 Y&=-n+n^2-(x^2+z^2)/2+O_3,\qquad
 C=x-nx+O_3,\qquad t=z-nz+O_3,\\
 \eta&=\epsilon x+\beta z,\qquad \tau=-\beta x+\epsilon z .
 \end{split}
\]
Here $O_j$ means terms of order at least $j$. In these coordinates the real quadratic is $n^2-\eta^2$, and the cubic is
\[
     -2n^3+n(x^2+z^2)+2n\eta^2+2nz^2+
                                  \kappa n^2z+P_3(x,z),           \tag{F3}
\]
where the last two parts will not enter the mixed derivative. In particular $x^2+z^2=\eta^2+\tau^2$ and $z=\beta\eta+\epsilon\tau$. The coefficient of $n\eta\tau$ is exactly $4\beta\epsilon$. The $2nz^2$ term comes from $F_{stt}=-4$. Treating the inverse radius as an affine Cartesian coordinate or dropping the $s^2$ multiplying the second radial derivative in the equation would be unsafe.

## 3. From that coefficient to actual twist

Let $H$ denote the Cartesian Hessian of $F$ in these normalized coordinates. At the point it has entries $2,-2,0$ in the ordered directions $e_n,e_\eta,e_\tau$. Near the point the two transverse faces are orthogonal along the intersection. Indeed their tangent planes annihilate the Hessian quadratic, obtained by differentiating twice their zero traces with zero gradient. The Hessian has the intersection tangent in its kernel. It has trace zero by the equation there, and by continuity rank two near the point. Thus the two zero lines in each normal plane are orthogonal.

Use normalized arclength $l$ on the edge with unit tangent $T=e_\tau$ at the point. Choose the two smoothly varying real unit transverse wall rays $e_1,e_2$, at the point equal to $(e_n+e_\eta)/\sqrt2$ and $(e_n-e_\eta)/\sqrt2$. Signs or order may be changed without affecting nonvanishing. Write $\omega=e_1'\cdot e_2$. The derivative $H'$ below is in the fixed ambient Cartesian frame. At the point,
\[
   H'(T,T)=0,\quad H'(e_n,e_n)+H'(e_\eta,e_\eta)=0.
\]
The first follows by differentiating $H(T,T)=0$ and using $H(T,\cdot)=0$ along the curve, the second by differentiating the zero trace of $H$ there. Differentiating $H(e_1,e_1)=0$ along the curve now gives
\[
  0=H'(e_1,e_1)+2\omega H(e_1,e_2)
    =H'(e_n,e_\eta)+4\omega=4\beta\epsilon+4\omega .
\]
The tangent part of the rotating frame had no effect because $H(T,\cdot)=0$. Thus the absolute physical twist is $|\beta|\epsilon/R>0$. A small connected edge interval has nonzero twist throughout. The endpoint cases $\epsilon=0$ (no equatorial transversality) and $\epsilon=1$ (the computed twist vanishes) are not covered.

## 4. Why the imaginary pressure cannot have the proposed zero sequence

Here is the local transport argument of R147, specialized to the one real phase $v$. In the normalized coordinates use $x=\gamma(l)+x_1 e_1(l)+x_2 e_2(l)$, $x_1+ix_2=\rho e^{i\alpha}$, and put
\[
 h=1-\sum_{j=1}^2 (\gamma''\cdot e_j)x_j,\qquad
 \mathcal T=\partial_l-\omega\partial_\alpha .
\]
The rays of the two smooth zero sheets in each transverse plane have angles $\alpha_j+b_j\rho+c_j\rho^2+O(\rho^3)$, with $\alpha_1=0$, $\alpha_2=\pi/2$. The Laplacian in these coordinates is
\[
  \Delta_\perp+\nabla_\perp\log h\cdot\nabla_\perp+
                                    h^{-1}\mathcal T(h^{-1}\mathcal T).
\]
Indeed the longitudinal coordinate vector is $hT$ plus $\omega$ times the transverse angular vector, and the metric volume density is $h$ in the rectangular transverse variables. Conjugating with $V=\sqrt h\,v$ removes the transverse first derivatives and adds $|\gamma''|^2/(4h^2)$ to the potential. The conjugated longitudinal part at the first nonvanishing transverse degree is $\mathcal T^2$ because $h-1,\mathcal T h,\mathcal T^2h=O(\rho)$.

Take the **least degree $m$ whose transverse coefficient is not identically zero on the interval**. It exists. If all transverse coefficients vanished identically, all mixed derivatives at the interior point would vanish after differentiating along the edge, giving a zero analytic germ for $v$. Nonzero incidence at infinity ruled this out. No assumption that this $m$ is the leading degree of $F$ or even the pointwise order of $v$ at the merger has been used.

Write the Taylor sections of $V$ as $\rho^j p_j(l,\alpha)$. The first coefficient is harmonic in the transverse variables and vanishes on both tangent lines, hence $m\ge2$ is even and $p_m=A(l)\sin(m\alpha)$. Put $q=\cos(m\pi/2)$. At degree $m+1$ the harmonic boundary calculation gives
\[
       p_{m+1}=-m A\,[b_1\cos((m+1)\alpha)+b_2\sin((m+1)\alpha)] .
\]
Expanding the traces one further degree gives
\[
 \begin{split}
 p_{m+2}(0)&=m A[(m+1)b_1b_2-c_1],\\
 p_{m+2}(\pi/2)&=-m q A[(m+1)b_1b_2+c_2] .
 \end{split}
\]
Project the degree-$m$ equation onto $\sin((m+2)\alpha)$ on the quadrant. The contribution of $(\partial_\alpha^2+(m+2)^2)p_{m+2}$ is $-m(m+2)A(c_1+c_2)$ by two integrations by parts. The potential and the sine terms of $\mathcal T^2p_m$ are orthogonal to the test. Its cosine term gives $-m(2\omega A'+\omega' A)(m+2)/(2(m+1))$ by the product-to-sum identity. Therefore
\[
       2\omega A'+\big[\omega'+2(m+1)(c_1+c_2)\big]A=0 .
\]
This is a regular scalar linear equation on the chosen interval. As $A$ is not identically zero it never vanishes there, including at the selected merger. This step is needed to convert the least order on an arc into a nonzero coefficient at the particular point.

On the two selected smooth surface rays the real material-normal derivative of $v$ has the expansion
\[
            \partial_\nu v
             =\pm R^{-1} m A(l)\cos(m\alpha_j)\rho^{m-1}
                                         +O(\rho^m) .
\]
The signs account for the orientation of each wall normal. The tangent-to-edge component of the gradient is $O(\rho^m)$, the actual ray angles differ from their limiting ones by $O(\rho)$, and the factor $h^{-1/2}$ leaves the leading term unchanged. The same nonvanishing holds on the opposite rays, since $m$ is even. The error is uniform after shrinking to a compact subinterval about the merger. Thus neither wall permits a sequence of normal zeros approaching the merger off the seam. This applies whether the approach is tangential or transverse.

Finally along a real radial graph the full gradient of $v$ equals $\nu\,\partial_\nu v$ on that sheet and
\[
             \partial_s v=-R s^{-2}(u\cdot\nu)\partial_\nu v .
\]
The radial component $u\cdot\nu$ is nonzero on a smooth positive radial graph. The equatorial points at $C\ne0$ are off the seam, and approach the merger. In fact their normalized distance to the edge is $\sqrt2\,\epsilon |C|+O(C^2)$, since $(n,\eta)=(\mp\epsilon C,\epsilon C)+O(C^2)$ in its tangent normal plane. Hence (F2) is impossible.

## Scope of the countercheck

The local use of R147 relies only on smooth zero sheets and, here, a real analytic common field at the chosen point. For the original physical setting without a common sphere, the same derivative conclusion holds if there are common one-sided jets and finite boundary order of the chosen phase as in R147. That extension is not necessary to the cost.md claim. In particular no continuation of an arbitrary physical exterior through an unknown material was presumed. Purely real local standing-wave models do not give counterexamples to the argument, since they lack the nonzero second real phase guaranteed here by the stipulated incident plane and outgoing decay.
