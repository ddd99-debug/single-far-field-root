# NWC33-05. Propagation to a growing exterior ball including angular orders of size $T$

Use the conditions and notation of NWC33-04. Place the origin inside the actual material $A$, so a ball $r\le r_0$ lies strictly in $A$. This choice need not put the origin on the symmetry axis. For angular coordinates about this point use all spherical harmonics. The physical plane may pick up its known constant phase under the coordinate choice.

Let $\zeta$ be a smooth cutoff zero near $\bar A$, equal to one outside a compact subset of $B$, with derivatives supported inside $\Omega$. For any shell mode $\phi\in E_k$ define
\[
                 F_\phi=[-\Delta,\zeta]\phi
\]
supported in that fixed compact subset of $\Omega$. For every spherical harmonic $Y_{\ell m}$ define $Z_{\ell m}[\phi]$ by the ordinary equation
\[
   \left(\partial_r^2+k^2-\frac{\ell(\ell+1)}{r^2}\right)
                  Z_{\ell m}[\phi](r)=-r(F_\phi)_{\ell m}(r),
    \qquad Z_{\ell m}=0\text{ near }r_0.                               \tag{1}
\]
Subscripts on spatial functions mean the angular coefficient with the normalized spherical harmonic. This forward radial definition does not assume continuation of $\phi$ as a full solution, or convergence of the resulting harmonic series. For $r$ beyond $B$, (1) is independent of the cutoff: the difference is represented by the coefficients of the compactly supported difference of cutoffs times $\phi$, multiplied by $r$. If $\phi$ is the restriction of a true Helmholtz field on $G_A$, the same ordinary uniqueness identifies all coefficients with those of $r$ times that field outside $B$.

For every fixed $C$, all $\ell\le C T$, $r\ge r_0$, $|t|+r<(1-\beta)T$, there is the estimate
\[
   r(\zeta W_T)_{\ell m}(t,r)
       = \cos(kt)Z_{\ell m}[\phi_T](r)+O(e^{-c''T^{1+\epsilon}}).       \tag{2}
\]
In particular it holds for the full exterior field $W_T$ once $r$ encloses $B$. The same estimate holds for any fixed number of time derivatives and one radial derivative, reducing $c''>0$ if needed.

Indeed $\zeta W_T$ extended by zero through $A$ satisfies the free wave equation with right side $[-\Delta,\zeta]W_T=\cos(kt)F_{\phi_T}+O(e^{-c'T^{1+\epsilon}})$, in every fixed spatial and temporal order, by the location of the cutoff and NWC33-04. Subtract the leading term in (2). The remaining radial coefficient $v$ satisfies
\[
 (\partial_r^2-\partial_t^2)v=\ell(\ell+1)r^{-2}v+e(t,r),
 \qquad |e(t,r)|\le \varepsilon_T=Ce^{-c'T^{1+\epsilon}},
\]
with zero value and radial derivative at $r_0$. The factor $r$ on the forcing is harmless because the forcing is supported in a fixed bounded region. On intervals $|t|<(1-\beta)T-r$, the supremum $V(r)$ is bounded by d'Alembert's formula with $r$ as evolution variable:
\[
 V(r)\le\int_{r_0}^r(r-s)\left(\ell(\ell+1)s^{-2}V(s)+\varepsilon_T\right)ds.
\]
One may first use an arbitrarily shortened time window to avoid open endpoints. The nonnegative Volterra resolvent gives the bound
\[
 V(r)\le\varepsilon_T\int_{r_0}^r
         \frac{s}{2\ell+1}\left[(r/s)^{\ell+1}-(s/r)^\ell\right]\,ds .
\]
The kernel is obtained by solving the homogeneous scalar equation with value zero and first derivative one at $s$. Equivalently iterate the preceding positive integral inequality; on each fixed interval the iterated remainder tends to zero. The loss is at most $C T^2(T/r_0)^{\ell+1}$, which is absorbed by the superexponential gain. Time derivatives commute, and the first radial derivative follows by differentiating the d'Alembert formula. This proves (2), with no assumptions on rays, convexity or the continuability of the original mode.

The time margin can also be taken sublinear. In the filter of NWC33-04 replace $\beta T$ by $T^\gamma$ and $\Lambda$ by $T^\epsilon$ where $3\epsilon<\gamma$ and $\gamma+\epsilon>1$, for example $\gamma=4/5$ and $\epsilon=6/25$. The estimate in (1) of that note is then $\exp(-cT^{\gamma+\epsilon})$ at all other shell frequencies, and the Volterra cost in (2) is still absorbed for $\ell\le CT$. The time window in (2) becomes $|t|+r<T-T^\gamma$.
