# From an actual chamber discrepancy to a finite exterior obstruction

We give an independent physical test for the enlarged calibration. It uses neither the terminal plate nor the auxiliary wall.

## 1. Discrepancy

Let $Q=MA\setminus\bar A$ be a bounded Lipschitz room with the two faces in the preceding construction. Assume that the outer face on $\partial MA$ is adjacent to the unbounded common exterior $E$ and the full exterior boundary of $A\cup MA$ is a compact Lipschitz boundary of $E$. Our transverse configuration with connected common exterior has this property. Assume the true real phase $f=\Re(\eta U_A)$ has zero value and gradient on the full seam, with quadratic term $p(\theta)(-au)$. This is the case for the real returned solution with $p=-1$. Denote by $\mathcal H$ the whole real Dirichlet eigenspace of the chamber at one, possibly zero. Other Dirichlet eigenvalues have distance at least $g>0$ from one. Take any fixed finite list of smooth real weights $h_i$ for (CM7). Define
$$
 \Delta_*=\min\left(1,\ \operatorname{dist}_{\mathbb R^l}
      \left( \left(\int p h_i\right)_{i=1}^l,\
                              \{(C_{h_i}(\varphi))_i:\varphi\in\mathcal H\}
                 \right)\right).                                 \tag{ME1}
$$
No choice of eigenbasis enters this definition. Let $\mathcal E=\|F_A-F_A\circ M\|_2$. There are constants $C,P>0$ such that if $\Delta_*>0$,
$$
   \big\|\Pi_{\le\lceil C\Delta_*^{-P}\rceil}
                         (F_A-F_A\circ M)\big\|_2
                        \ge \exp(-C\Delta_*^{-P}),                \tag{ME2}
$$
where $\Pi$ denotes spherical harmonic projection. In particular by (LV3) and, in the presence of the real symmetric seam jet, (LV12), the corresponding successful budgets are bounded by $C(1+\Delta_*^{-P})$.

Use fixed bounds on size, the chamber trace extension and Lipschitz charts, the local $C^2$ quadrant coordinates with positive radius and $b$ bounded above and away from zero, $g^{-1}$ and the weights and their first two derivatives. Use common exterior Lipschitz charts, common path clearance and finite path-length bounds to an exterior sphere from the interior tops of these charts. Use bounds for the totals in $C^1$ on their own closed fluids in the working ball containing those paths and the enclosing spheres below, and $C^3$ for the expansion at the rim. For a single configuration such choices are finite. They are uniform on a compact smooth family with the stated fixed transversality, topology, openings and gap margins. No lower bound on a far-field sample appears here.

## 2. Recovering a small outer-face trace from far-field data

Put $Z=U_A-U_A\circ M$ in $E$. For $r\ge R$ with $R$ fixed large, its outgoing spherical coefficients are $a_{lm} h_l^{(1)}(r)$ for orthonormal angular harmonics, by separation and radiation. In the chosen normalization $\sum |a_{lm}|^2=\mathcal E^2/(16\pi^2)$. On each fixed compact interval of positive radii, uniformly for large $l$,
$$
        |h_l^{(1)}(r)|\asymp (2l-1)!!\,r^{-l-1}.
$$
Indeed insert the explicit expression
$$
 h_l^{(1)}(r)=\frac{(-i)^{l+1}e^{ir}}{r}
     \sum_{j=0}^l\frac{i^j(l+j)!}{j!(l-j)!(2r)^j}.
$$
It follows by the radial recurrence from the orders zero and one. After division by the last summand the term $j=l-i'$ tends to $(-ir)^{i'}/i'!$ with modulus bounded by $r^{i'}/i'!$, using the product of $(l-j')/(2l-j')\le1/2$. Uniform summation gives the nonzero limit $e^{-ir}$. In particular $\|Z(R,\cdot)\|_2\le C$ yields
$$
 \|(I-\Pi_{\le m})(F_A-F_A\circ M)\|_2\le C e^{-c m\log(e+m)}.    \tag{ME3}
$$
For $2R\le r\le3R$, the ratio of the outgoing factors at $r,R$ is $O(2^{-l})$. Splitting at $m$ and using the addition formula with Cauchy–Schwarz gives
$$
        \sup_{2R\le r\le3R}|Z|
              \le C e^{C m\log(e+m)}\mathcal E+C e^{-cm}.       \tag{ME4}
$$
Finitely many low orders are harmless since there are no zeros on the positive real axis by the Wronskian. For $0<\mathcal E\ll1$ set $T=\log(1/\mathcal E)$ and take $m=\lfloor\sqrt T\rfloor$. The right side is $O(e^{-c\sqrt T})$.

To approach any point of the outer face use an interior vertical path in an exterior Lipschitz chart. Its clearance at height $s$ from the graph is at least $c s$ on the reduced chart. Start with the fixed paths from the outer annulus to the tops of those charts, allowing finitely many additional balls across the reduced caps. Use ball radii $c' s$ on the vertical part so that even four times the radius is inside $E$. Take a step at most half the ball radius with the next ball no larger. Stopping at height $\delta$ takes at most $C+C\log(1/\delta)$ steps by geometric decrease. The three-ball and interior mean-value argument on the four-dimensional harmonic lift used for (LV3) applies separately to each coordinate of $Z$. At each step it bounds the next supremum by a constant times the square root of the current one using the common upper bound. The repeated constants stay bounded by the geometric series of powers. Thus at height $\delta$ the estimate is $C\exp[-c\delta^p\sqrt T]$ for some fixed $p>0$. The uniform gradient bound costs $C\delta$ to pass to the face. There $U_A=Z$. With $\delta=T^{-1/(4p)}$ the entire trace of $f$ on the chamber boundary is $O(\delta)$ in supremum, since it vanishes on the other face. For $\mathcal E=0$ it vanishes by Rellich directly.

## 3. Resolvent and extraction

The trace has bounded $H^1$ norm on the Lipschitz boundary: it is smooth on the faces with bounded first derivatives and is continuous with the same zero value on their common rim. Interpolation in local charts gives an $H^{1/2}$ norm at most $C\delta^{1/2}$. Lift it to a function $v$ of $H^1(Q)$ of this size. The zero-trace function $f-v$ has weak Dirichlet residual for $-\Delta-1$ bounded by $C\delta^{1/2}$ in $H^{-1}$. By the spectral gap, its projection $\varphi$ onto $\mathcal H$ satisfies
$$
            \|f-\varphi\|_{H^1(Q)}\le C\delta^{1/2}.
$$
Indeed outside this cluster the ratios $(1+\lambda)/|\lambda-1|$ are bounded, giving the asserted inverse in the Dirichlet eigenbasis. Also $\|\varphi\|_{H^1}\le C$.

Average (CM8) on $s<d<2s$ against a smooth radial weight of integral one rescaled from $(1,2)$. For $f$ itself the Taylor formula gives the corresponding coefficient with error $O(s)$. For $\varphi$ use (CM8), with error $O(s)$ by its energy bound. The averaging test has $L^2$ norm at most $C s^{-3}$ in the three-dimensional tube, since its size is $O(s^{-4})$ and the volume is $O(s^2)$. Therefore
$$
          \Delta_*\le C(s+s^{-3}\delta^{1/2}) .
$$
Take $s=\delta^{1/8}$ for sufficiently small $\delta$. This proves $\Delta_*\le C T^{-1/(32p)}$. In the zero case the restriction is an eigenfunction with exactly its own coefficients, so $\Delta_*=0$. Inverting the bound and applying (ME3) with a sufficiently large multiple of a power of $\Delta_*^{-1}$ proves (ME2), enlarging constants for bounded $T$. This reasoning needs no smooth expansion of an arbitrary member of the eigenspace.

For the design with a nonzero first discarded moment, include the three normalizing low tests and that discarded test. In these coordinates the chamber coefficient map on the normalized columns is $(v_1,v_2,v_3,\xi v_1)$ with a chosen $\xi\ne0$. The physical real vector is $(-1,0,0,0)$ with the same Fourier normalization. Thus (ME1) equals $|\xi|/\sqrt{1+\xi^2}$. In the variant with other high entries chosen zero this supplies one explicit obstruction independent of the separate test at the distant reflector.
