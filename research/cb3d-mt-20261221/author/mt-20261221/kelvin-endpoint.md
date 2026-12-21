
## 7. The endpoint on this formal class

There is a direct failure at $\lambda=1$ in (K0) on these geometries. More generally suppose that a legal wall is tangent to $a=0$ to infinite order at $P$, with fluid on the $a>0$ side, and
$$
 |H(Y)|\le C\exp[-c/(|Y|\log(e+|Y|^{-1}))].                         \tag{K14}
$$
Suppose the real total has zero jet on the inward-to-fluid normal ray, meaning that its restriction to this ray has zero Taylor series at the foot. Then the actual real total is identically zero on the initial open normal interval. This suffices for a contradiction if that ray runs to infinity in the fluid and the real part of the prescribed plane does not tend to zero along it. For the present family the direction is $e_a=(-e_x+e_z)/\sqrt2$. Before modifying the radial receiver it is free since the radius on $x<0$ is less than $b$ and the ray has radius greater than $b$ off the foot. The strict local slope, compact clearance on every fixed intermediate interval and absence of added material in $x<0$ away from the receiver preserve this property for all sufficiently small changes above. There is no issue at infinity since the bodies stay bounded. The jet vanishing follows already from (9): the real field is zero formally on the plane $a=0$ and is invariant under swapping $a,u$ to all orders, hence vanishes formally on $u=0$. The incident real part is $\cos(b+t/\sqrt2)$ along the ray at distance $t$, so decay there is impossible.

Here is a proof of the assertion, with the logarithmic endpoint included. Use the real Helmholtz solution $V=\Re U_A$ in the fluid, extended by zero. Near $P$ the distributional source $(\Delta+1)V$ is the real pressure times surface area. Subtract the reflection of this zero extension in the plane $a=0$. Along the positive normal the resulting difference equals $V$ near zero. In a smaller ball it is a real analytic homogeneous Helmholtz term plus a difference of free potentials (up to sign) with the same bounded density and source points $(H(Y),Y)$ and $(-H(Y),Y)$ over a small disk. Indeed use the real fundamental solution $\cos|X|/(4\pi|X|)$ on the disk and subtract off the sources there. The remaining distribution solves the homogeneous equation locally, hence is analytic. The density includes the smooth graph Jacobian. No linearization of the displaced sources has been made.

Along the complex normal $t=1/(D_1+w)$, $\Re w>0$, with $D_1$ sufficiently large, the potentials have a holomorphic branch. To see this put $s=|Y|$, write the source's first coordinate as $a'$ between the two heights and consider
$$
       Q=(t-a')^2+s^2=(t-a'-is)(t-a'+is).
$$
If $s\le 2|t|$, then $|a'|\le C_1s^2$ and $\Re t>D_1|t|^2$ give $\Re(t-a')\ge c_1|t|^2$. Each factor has modulus at least $c_1|t|^2$. If $s>2|t|$, then $|\Im t|<s/2$ and each factor has modulus at least $s/2$. In both cases $Q$ avoids the cut $(-\infty,0]$. These bounds control the kernel and its first $a'$ derivative by $C |t|^{-M}$ for a fixed $M$ on shrinking the disk. Thus the difference of kernels is bounded by $C|H(Y)|\,|t|^{-M}$.

For each $s>0$ the Taylor coefficients in $t$ of that difference at zero obey
$C |H(Y)| s^{-M}(C_2/s)^j$
by Cauchy on $|t|=s/3$ (increase $M$ if necessary). After truncation just before degree $k$, the remainder on the curved half-plane above has bound
$$
     C |H(Y)|\, |t|^{-M} s^{-M}
             (C_3 |t|/s)^k,\qquad k\ge1 .
$$
For $|t|<s/6$ this is geometric summation, and elsewhere it follows by the direct bound and summing the finite Taylor terms with $C_3$ enlarged. All coefficients are integrable by (K14). For a fixed $k$ one can truncate an additional $M+2$ terms to identify the integrated coefficients uniquely with the one-sided expansion on the real line. The analytic remainder from the local representation has an ordinary geometric Taylor bound. Thus if the full ray jet vanishes, integrating the remainder gives
$$
 |V_{\rm ray}(t)|\le C^{k+1}|t|^{k-M}
                        [k\log(e+k)]^k.                         \tag{K15}
$$
For the estimate, set $x=1/s$, $y=x/\log(e+x)$ so $x\le C y\log(e+y)$ for large $x$. The supremum of $x^{k+M}e^{-c y}$ is bounded by $C^{k+1}[k\log(e+k)]^k$. Indeed for $y\le k$ use the bound at $k$ without the exponential, and for $y=k t'$, $t'\ge1$, use $\log(e+k t')\le t'\log(e+k)$ and boundedness of $(t')^{2(1+M)}e^{-ct'}$. Fixed polynomial factors in $k$ are absorbed in $C^k$.

Optimizing (K15) with $k=\lfloor c_2/(|t|\log(1/|t|))\rfloor$ for small $c_2$ gives
$$
             |V_{\rm ray}(t)|\le C'\exp[-c'/(|t|\log(1/|t|))].
$$
The composed function is bounded holomorphic in the right half-plane. A nonzero such function cannot satisfy this bound there. For example map the unit disk by $w=w_0(1+z)/(1-z)$ for a positive point $w_0$ with nonzero value. Jensen's inequality bounds the mean of the negative logarithm of its modulus (after normalizing to unit supremum) on concentric circles. On arcs as the radius tends to one the displayed lower bounds on that negative logarithm have limit at least $c''/(|\theta|\log(1/|\theta|))$ near $\theta=0$, whose integral diverges. Fatou gives a contradiction. This proves the ray assertion. It gives a sharp logarithmic divide for the specified one-point interpolation problem with planar jet and unobstructed normal, **not** for arbitrary formal walls at a transverse intersection.
