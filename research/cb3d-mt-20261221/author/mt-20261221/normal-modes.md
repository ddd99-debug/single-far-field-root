# A mode must have two transverse orders in a true exposed rotational collar

## 1. A flight to infinity through whole circles

Here is a stronger restriction addressing positive-arm collars without assumptions on the real leading coefficient, the chamber level or any of the calibration operators. Suppose the complete circular wall is as for (PC1), and for $0<u<r_*$ the graph $a=H(u,\theta)$ is independent of $\theta$. It need not have a convergent Taylor series at zero. On the negative side no rotational assumption is made. Impose the explicit **accessibility condition** that the small positive diagonal is connected to the outer region by a path of full circles in $G_A$. More precisely use the open set
$$
     \mathcal M=\{(x,\rho):\rho>0,\
                (x,\rho\sin\theta,\rho\cos\theta)\in G_A
                        \text{ for every }\theta\}.
$$
The component containing $x=0,\rho=b+t$, $0<t\ll1$, must meet $x^2+\rho^2>R^2$, with $B_R$ enclosing the solid. We still require the diagonal in $E$ for the initial comparison. An exterior mirror plane free for every $\rho>b$ suffices. The condition on $\mathcal M$ concerns just one solid, not continuation through a hidden common component.

A physical match in this situation requires
$$
        \mu=0,\qquad d=0,\qquad E=0,\qquad
                       \alpha=-1/(4\sqrt2\,b).                   \tag{NM1}
$$
In particular the local construction using (PC11) cannot yield equality if it retains **any** rotational positive germ, even one with different higher real coefficients, and the corridor. Here only its first wall coefficients are used. The restriction is on a strip with no corresponding requirement away from the strip and no restriction on material topology.

Fix $n\ge0$. Project $U_A$ in the polar angle onto the cosine harmonic of order $n$ in this open component, including the constant for $n=0$. Equivalently use the rotational projection onto signed orders $\pm n$ followed by the even projection in $y$. The result is a genuine local solution of the three-dimensional equation. Explicitly the field is $Y_n(x,\rho)\cos(n\theta)$ with scalar equation
$$
    (\partial_x^2+\partial_\rho^2+\rho^{-1}\partial_\rho
                                  +1-n^2/\rho^2)Y_n=0 .
$$
It is analytic there. On the exterior of the large ball its incident is the same projection of $e^{iz}$, namely $c_n i^n J_n(\rho)\cos(n\theta)$, where $c_0=1$ and $c_n=2$ otherwise. This follows by integrating the exponential Taylor series in the angle, or by defining the regular Bessel solution via this integral. In particular the coefficient after removal of $i^n$ is real and not identically zero, by its first nonzero Taylor term. The scattered projection is outgoing in the whole exterior of that ball including the axis, by integration of rotations and reflection of the original scattered field. It is uniformly $O(1/|X|)$ there.

**Both real coordinates of $Y_n$ are independent over the reals.** Suppose a constant unit multiple had zero real part in the local positive wedge. By continuation this relation holds in the whole component, hence in the far exterior. Let $x$ tend to infinity at fixed $\rho$ with $J_n(\rho)\ne0$. The real part of the rotated incident coefficient must vanish, since the scattered component tends to zero. Then the corresponding outgoing projected scattered solution has constant phase, so it vanishes by flux and Rellich. Thus the projected total agrees with its incident everywhere in the component. But the genuine projection vanishes on the positive wall in the local wedge, by taking limits on complete circles. There $\rho=b+(u+H(u))/\sqrt2$ ranges over an interval. The regular nonzero incident coefficient cannot vanish there. This contradiction proves independence for **every** cosine order. It is essential that the incident be the specified plane. The step would fail for any mode absent from the incident or with an incident coefficient already zero on the entire exposed profile.

## 2. The angular arithmetic

In a match $Y_n$ is mirror symmetric in the positive wedge and vanishes on both faces. Each real combination has a smooth jet from within the wedge, obtained by angular integration of smooth one-sided jets at the seam. A nonzero combination cannot have all transverse jets zero, by the orthogonal boundary chart and quadrant continuation after (NC2), applied to this combination times $\cos(n\theta)$. The chart there works equally for the smooth positive germ: its endpoint data have the same bounds through two derivatives. Zero trace on both faces is all that is required in the reflection step.

Apply (PC5)–(PC8) to the projected wedge jets, which obey the same equation and boundary recursions. All coefficients in (PC1)–(PC2) are constant. At each allowed leading transverse order $j=2\bmod4$ the possible leading angular functions are multiples of $\cos(n\theta)$, a real space of dimension one. Thus the two independent phases must use at least two distinct orders (take a real combination to remove the first one). At both orders one must have
$$
        2 E n^2-2 b^2 d-E/2 +4 b^2\lambda_j\mu=0 .              \tag{NM2}
$$
Since $\lambda_j$ is strictly increasing, a single angular order already forces $\mu=0$. Taking $n=0,1$ then forces $E=d=0$ and the definition of $E$ gives (NM1). In particular one cannot discard the special case left in (NM1) just by arguing with fixed multiplicity or periodic nonresonance.

If the quadratic complex coefficient has a positive lower bound in modulus, the rotational-germ hypothesis can be obtained from the weaker test that $H(u,\theta)-H(u,0)$, for each fixed $\theta$, has positive zeros tending to zero of divergent multiplicity-weighted **first** powers, or the faster-than-$e^{-C/u}$ bound of §1 of **normal-continuation**. This is exactly (NC1) applied to the two graph functions, with a common disk. No rotational collar for the other side or for the entire solid follows from that test. This also gives examples of the range of exclusion with no exactly rotational exposed interval. Take a legal rotational crossing with $\alpha=0$ and free exterior mirror plane, perturb its graph by a small multiple of $e^{-1/u^2}\cos\theta$ on the positive side with a cutoff equal to one near zero, and preserve the opening and negative side. At a putative match with nonvanishing quadratic coefficient, (NC1) already precludes the perturbation. This last observation is conditional on that pressure hypothesis and is not a claim that an arbitrary plane scattering experiment has nonvanishing quadratic coefficient.
