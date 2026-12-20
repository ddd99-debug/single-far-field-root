# Floating probes of one meridional channel

These are auxiliary stress tests of [mirror-grazing.md](mirror-grazing.md), not numerical or analytical certificates of a pole or a match. They test only a graph in the meridian problem. The graph is radial here and therefore unsuitable as an exact single-plane candidate even if a single channel were to vanish. The genuine endpoint detection on the meridian and the sign proof are in [mirror-sign.md](mirror-sign.md).

The script [grazing_probe.py](../checks/hm-mirror/grazing_probe.py) needs [oblique_probe.py](../checks/hm/oblique_probe.py) and [mixed_probe.py](../checks/hm/mixed_probe.py) on the import path. Run in one directory with NumPy 2.3.5, SciPy 1.17.1 and one BLAS thread.

```python
from grazing_probe import benchmark, polebench, moatbench, recheck, recheck_moat
benchmark()
polebench()
moatbench()
recheck()
recheck_moat()
```

It writes grazing-bessel.json, grazing-pole.json, grazing-moat.json, grazing-refine.json and grazing-moat-refine.json in that order. The first two use a local search, so small changes in a linear algebra implementation can change the iterates. The supplied endpoint parameters may also be used directly for the last two tests.

### Setup

Use a disk of radius one with $v=1-r^2$, $z_*=2r^2-1$ and
\[
         f=\frac{v(v-a)}{2a}
                   \exp\left(v\sum_{n=0}^4 p_n T_n(z_*)\right),
                      \qquad 0<a<1.
\]
Here $T_n$ are Chebyshev polynomials. The slope is one at the rim and the interior root is at $r=\sqrt{1-a}$. The sign of the hidden cap is positive. In the six entries of the script, $a$ comes first. An alternative is
\[
              f=\frac{(d+A t)t(t-1)}{2(1+t^3)},\qquad t=v/d.
\]
This has the same slope and can produce a very steep annular depression. No certification of all curvature or rim compatibility conditions was attempted at these auxiliary graphs.

Use the same real-frequency Galerkin system as the two imported scripts, with three meridian patches and truncation radius 1.8 on the lower end. $P$ is the polynomial degree in each coordinate. A positive cap above the truncating lower hemisphere remains explicitly in the graph patch. It is not cut off at positive height. In the graph patch $x=f-t(1+f)$, $0<t<1$, write $J=1+f$ and $X=\partial_r+(1-t)f_r\partial_t/J$. The form with measure $r\,dr\,dt$ is
\[
 J(Xu\,Xw+(m^2/r^2-k^2)uw)+u_t w_t/J .
\]
The top drift term for (G2) is $E(u,w)=\int_0^1 r f_r u w_r\,dr$. We only use nonsingular coordinate patches, with $f>-1$ at quadrature nodes.


### Two distinct readings of the obstruction

The mixed calculation uses the full $m$-coefficient of $e^{ikz}$ in the cosine normalization of mixed_probe.py, with even outgoing DtN. It samples $u_m(r,0)/(r-1)^{2/3}$ on the first three radial nodes outside the rim. The objective is the modulus at the nearest node. This is an endpoint proxy. The nodal error divided by the shrinking power is not estimated rigorously. The phase diagnostic divides the proxy by $i^m H_m^{(2)}(k)$. Its magnitude includes the positive cosine normalization factor. Its phase is not a proved invariant.

The second calculation has no incident load. Replace $E$ in the odd outgoing form by $\tau E$, with $\tau$ complex, so the target would have $\tau=1$. If $A$ denotes the form without the drift, eliminating the interior gives the candidate $\tau=-1/\lambda$ for each nonzero eigenvalue $\lambda$ of $(A^{-1})_{\rm top,top} E$. The objective is the smallest computed $\lvert\tau-1\rvert$. The shape derivative on a simple branch uses right state $u$ and bilinear left state $w$, giving
\[
      \dot\tau=-\frac{w^\mathsf T(\dot A+\tau\dot E)u}
                        {w^\mathsf T E u}.
\]
For the mixed endpoint $L^\mathsf T u$ use $-\!w^\mathsf T\dot A u$ with $A^\mathsf T w=L$. At the best coarse drift parameters, $P=11$, the centered-difference check with step $10^{-5}$ gave relative Euclidean errors $1.98\cdot10^{-6}$ or smaller for the drift and $4.67\cdot10^{-8}$ or smaller for the mixed proxy. This tests differentiation of the finite equations only.

### Results

The drift sweep has 48 initializations with $m=0,2,5$ and $k=m+3,m+6,m+9,m+12$. For the smallest coarse objective, $m=0$, $k=12$, the six parameters were approximately
\[
      (0.8007960,\ 1.8006769,\ -0.5654820,\ -0.7463341,\
                          1.4052687,\ -0.7168030).
\]
At **fixed** parameters the results were

| $P$ | $|\tau-1|$ | mixed proxy modulus |
|---:|---:|---:|
| 9 | 0.06500 | 2.620 |
| 11 | 0.05285 | 2.627 |
| 14 | 0.28351 | 2.611 |
| 17 | 0.16685 | 2.518 |
| 21 | 0.15978 | 2.550 |
| 25 | 0.16830 | 2.561 |

This defeats the inference from the small coarse drift distance. There is also no numerical evidence of the corresponding mixed proxy being small.


For the 54 initializations near Bessel zeros, $m=0,2,5$ and $k=j_{m,l}-0.6,j_{m,l}+0.3$ for $l=1,2,3$, the best mixed proxy was at $m=0$, $k=1.8048255576957724$. On refinement to $P=25$ its modulus was about $1.276$ and its drift distance about $0.921$. All 54 recorded optimization endpoints had nearest-node normalized phase in the fourth quadrant at $P=10$.

For the annular depression the 120 combinations used $P=11,16$, $(k,m)=(1,0),(5,0),(9,0),(8,4),(12,6)$, $d=0.08,0.18,0.3$, $A=0.3,0.9,1.8,3.2$. Of the nearest-node normalized phases one was outside the fourth quadrant at $P=11$, none at $P=16$. That exception with $k=12$, $m=6$, $d=0.08$, $A=3.2$ deserves particular caution. The real part of the normalized nearest-node sample was approximately $-0.085$ at $P=11$, $-1.881$ at $P=14$, $0.356$ at $P=16$, $1.063$ at $P=25$ and $0.929$ at $P=29$. Its imaginary part stayed negative throughout. The sample instability and absence of an error bound preclude a phase-sector conclusion in either direction.

None of the computations changes the physical requirements. In particular the integer azimuth test cannot impose the simultaneous unit plane constraint on a nonradial hidden chamber.

