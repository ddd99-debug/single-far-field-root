# A cubic cost in the transmitting capacity alone

HM author result using the true plane and the amplification lemma (B3) of separator-sign.md. This treats the finite-ball cut with no lower bound on the aperture width, no separation of the balls and no shape limit. For a mirror with a planar cut the capacity here is that of the **aperture alone**. Material away from the plane may occupy any of the covering balls. Its capacity does not enter the cubic error.

## 1. Statement

Use the matching geometry and labeling in separator.md at unit frequency. Thus $K=\bar A\cap\bar B$, $H$ is the hidden common fluid, $D_j$ is the part where the actual field of $j$ is omitted by the stitched solution $W$ off the cut. Consider
$$
              S=K\cup Z,\qquad Z\subset\Pi=\{x=0\}
$$
with $Z$ compact, and suppose $D_j\cap\Pi=\varnothing$ for $j=A,B$. A $D_j$ may have components in both open half-spaces. The usual mirror cut $Z=\bar I$, $D_A=H\cap\{x>0\}$, $D_B=M D_A$ satisfies this assumption. Write $b=\operatorname{cap}_N Z$ with the full-space Dirichlet integral convention.

There is an absolute constant $C$. For every fixed integer $m\ge1$ there exists $\epsilon_m>0$ such that if $S$ is covered by $m$ balls of radius $\epsilon<\epsilon_m$, a match of distinct bodies requires $b>0$ and
$$
 \lambda_2(D_A\sqcup D_B)\le1+C b^3,\qquad
 |D_A|+|D_B|\ge 2|B_\pi|(1+C b^3)^{-3/2}.                 \tag{C1}
$$
The direct sum uses the full Dirichlet forms. In the mirror case with the two omitted sets exchanged and $Z$ invariant,
$$
 \lambda_2(D_A)=\lambda_2(D_B)\le1+C b^3,\qquad
             |H|\ge4|B_\pi|(1+C b^3)^{-3/2}.             \tag{C2}
$$
Both mirror parities on $H$ have the corresponding second-level bound. If the data, labels and cut preserve $J$ as well, all test functions can be chosen $J$ even. We retain the exact complex far field of a single prescribed plane and the two real signs of the **same** physical projection.

The argument also gives a refinement for a general compact $Z$ without the plane and half-space assumptions. In that case replace $b^3$ by $b$ in (C1) and (C2), with $b$ still the capacity of $Z$ alone. A curved version of the cubic estimate appears in §7.

## 2. A priori amplification at the actual cut

Take any putative sequence of matches with $\epsilon\to0$ and the stated fixed $m$. Cluster the covering centers as in separator-sign.md §2. After extraction $S$ is contained in finitely many balls $B_\delta(a_i)$, $\delta\to0$, with fixed auxiliary separation at least $20\rho$ where $0<\rho<1/20$. Set
$$
 M_0=1+\max_i\sup_{\rho\le|X-a_i|\le3\rho}|W(X)|.
$$
Statement (B3) there uses the true optical equation and the real-center argument in separator-ax.md. Choose the maximizing center at radius $2\delta$ and take a real or imaginary part carrying at least half the absolute spherical integral. The mean of this signed component is bounded by $C_\rho M_0/\delta$ by its order-zero equation. The spherical integrals of **both signs** therefore dominate $M_0\delta^{-P}$ for every fixed $P>0$, with ratio tending to infinity along the sequence.

Fix one sign. Denote its nonnegative part on $W$ by $w$, and on the actual field of $j$ by $u_j$, extended by zero through $\bar j$. Put
$$
      T=\max_j\sup_Z u_j,\qquad
      N^2=\sum_{j=A,B}\|u_j\|_{L^2(D_j)}^2 .
$$
Use $T=0$ for $Z=\varnothing$. Each actual extension is continuous, bounded for that pair, and vanishes on $K$. Every value of $w$ off $S$ is a value of one of these two extensions at that point. Thus at $K$ its upper limit is zero and at $Z$ it is at most $T$. In each punctured ball $B_\rho(a_i)\setminus S$, comparison with $2(M_0+T)\sin r/r$ for $r=|X-a_i|$ gives
$$
                 w\le2(M_0+T).
$$
Indeed apply the maximum principle to the signed real solution divided by the positive radial solution. The upper limits on the entire boundary suffice even for an irregular puncture. It follows that
$$
           T/(M_0\delta^{-P})\longrightarrow\infty
                         \quad(P>0).                          \tag{C3}
$$
In particular the part of the cut consisting of common material cannot by itself carry either sign. We need no lower bound on $b$ in terms of $\delta$.

## 3. A positive localized comparison

Use any $a>b$ sufficiently small, eventually taking $a=2b$ when $b>0$. There is a smooth nonnegative compactly supported density $\mu$ of mass at most $a$ such that
$$
 v(X)=\int\frac{d\mu(Y)}{4\pi|X-Y|},\qquad
 0\le v\le1,\quad v=1\ \text{near } Z,\quad
 \int|\nabla v|^2\le a.
$$
For completeness choose a bounded open neighborhood $O$ of $Z$ with an admissible smooth capacitary trial of energy below $a$ that is at least one on $O$. Minimize the Dirichlet integral in $\dot H^1(\mathbb R^3)$ among functions at least one there. By truncation the minimizer $v_0$ lies in $[0,1]$ and equals one a.e. on $O$. The distribution $-\Delta v_0$ is a nonnegative measure supported on $\bar O$ by positive and free variations. Its mass equals the energy, as seen by varying in both directions along $\zeta-v_0$ with $\zeta=1$ near $\bar O$ smooth and compactly supported. Mollify on a sufficiently small scale. This preserves the mass, gives $v=1$ near $Z$ and contracts the energy. The Newtonian formula follows by harmonic uniqueness in $L^6$ after mollification.

Uniformly for all $Y$ and $R>0$ we have
$$
           \|v\|_{L^2(B_R(Y))}\le C a R^{1/2},
           \qquad \int_{\mathbb R^3}v^4\le C a^3.             \tag{C4}
$$
The first estimate follows by Minkowski and the local square integral of $1/r$. For the second, at level $t>0$ split the kernel at radius $C a/t$. The far part is at most $t/2$ and the near part has $L^1$ norm at most $C a^3/t^2$ after convolution. Thus $|\{v>t\}|\le C a^3/t^3$. Integrate $4t^3$ times this bound up to one.

On any ball $B_1(Y)$ use
$$
 P_Y(X)=\int \frac{\cos |X-X'|}{4\pi|X-X'|}\,d\mu(X')
           +C_0a\,\frac{\sin|X-Y|}{|X-Y|}.
$$
Since $(1-\cos r)/r$ is bounded, a single absolute $C_0$ gives
$$
   (-\Delta-1)P_Y=\mu\ge0,\qquad
            v\le P_Y\le v+C_0 a \quad\text{on }B_1(Y).        \tag{C5}
$$
The estimate allows arbitrary distances between the centers.

Return to each ball in §2. Compare with $2M_0\sin r/r+T P_{a_i}$. On $K$ the upper limit was zero, and on $Z$ we have $P_{a_i}\ge1$. Outside the balls $B_\rho(a_i)$ the fixed-annulus Green representation as in separator-sign.md §3 gives $|W|\le C_{m,\rho}M_0$. Consequently
$$
           w\le C_{m,\rho}M_0+C T(v+a)
                                      \quad\text{off } S.     \tag{C6}
$$
This estimate uses no sign assumption on a complex density representing the physical scattered field. The positive density in (C5) is only a comparison device.

## 4. The two sizes $N$ and $T$

On $\mathbb R^3\setminus D_j$ the bound (C6) applies to $u_j$ as well, including $S$ by the definitions at $K,Z$. For either sign the lift $e^{2t}u_j(X)^2$ is subharmonic through the true Dirichlet wall in four dimensions. Indeed the square of the positive part of the harmonic lift has this property on the fluid side and has zero trace and zero first derivatives on the wall. Thus
$$
 u_j(Y)\le C R^{-3/2}\|u_j\|_{L^2(B_R(Y))}
                                   \quad(0<R\le1).              \tag{C7}
$$
Using $R=1$ and (C4),(C6) gives
$$
    T\le\max_j\|u_j\|_\infty
                  \le C N+C_{m,\rho}M_0+C a T\le C' N .       \tag{C8}
$$
In the last step take $a$ below a small absolute constant and absorb both errors using (C3), eventually along the sequence. The final constant is absolute. This already proves the variant with cost $C b$ for arbitrary $Z$ by the cutoff $\chi=v^2$ in §6.

For the cubic estimate we use the planar hypothesis. At $X\in D_j$ with $|x|<1/2$ we claim
$$
                u_j(X)\le C N |x|+C T(v(X)+a).                \tag{C9}
$$
Write $Y$ for its orthogonal projection to $\Pi$ and first consider $x>0$. In the four-dimensional unit ball centered at $(Y,0)$ let $H_0$ be the Poisson extension of the boundary function $\operatorname{sgn}(x)$. It is nonnegative for $x>0$ by the reflected kernel, equals zero on the equatorial disk, and is at most $C x$ on the concentric half-radius ball with $x>0$ by interior gradient estimates. On the positive half of $(D_j\times\mathbb R)$ inside this unit ball compare the signed harmonic lift with
$$
                         C N H_0+T e^t P_Y .
$$
This is superharmonic by (C5). On the open hemisphere the first term dominates by (C8) if $C$ is large. On $\partial D_j\setminus Z$ the true field vanishes, since this boundary is on its wall off $S$ and its zero extension vanishes on $K$. At $Z$ the second term dominates. A point on $\Pi$ in the closure of $D_j$ belongs to $\partial D_j$ by the assumption $D_j\cap\Pi=\varnothing$. This also handles equatorial limits, where $H_0$ need only have nonnegative lower limit. The maximum principle proves (C9) upon evaluation at $t=0$. Reflect the comparison ball for $x<0$. No physical field has been reflected or identified in this step.

Apply (C7) at $Y\in Z$ with any $R<1/2$. Within the ball we have $|x|\le R$. Use (C9) on the omitted part and (C6) on the rest, then (C4). This gives
$$
                 T\le C N R+C_{m,\rho}M_0+C T(a/R+a).
$$
Take $R=L a$ with a sufficiently large absolute $L$. By (C3) the $M_0$ term is absorbed in the left side for all sufficiently late members, uniformly in the choice of $a$. Hence
$$
                            T\le C a N .                       \tag{C10}
$$
If $b=0$ along a subsequence, use arbitrarily small $a>0$ for each fixed late member to contradict $T>0$. In the general compact case without (C9) one can instead directly send $a\downarrow0$ in (C6) at the small spheres of (B3), choosing the capacitary neighborhoods inside the balls of radius $3\delta/2$ in §2. Then $v=O(a/\delta)$ on those spheres and (B3) is impossible for large sequence index. Thus $b>0$ in both variants.

## 5. Why the cubic bound uses a slab cutoff

Take $a=2b$ and $\psi$ a smooth function between zero and one, equal to one near zero and supported on $(-1,1)$. Put
$$
                       \chi(X)=v(X)^2\psi(x/a).
$$
Then $\chi=1$ near $Z$ and
$$
              \|\chi\|_2^2\le C a^3,\qquad
              \|\nabla\chi\|_2^2\le C a .                    \tag{C11}
$$
Indeed differentiating the slab cutoff costs $C a^{-2}\int v^4$ in squared energy, controlled by (C4). On $D_j$ throughout the support of $\chi$ and its derivatives, (C9),(C10) give
$$
                             u_j\le C a N .                   \tag{C12}
$$
The factor $a$ has used the mean of a potential over a ball centered on the aperture. An estimate at a fixed macroscopic radius followed only by a bound on $\operatorname{cap}_N S$ would not give it.

## 6. Two genuine test functions

For each of the two signs use the vector of restrictions $f_j=(1-\chi)u_j$ on $D_j$. These are in $H^1_0(D_j)$ even when the cut and the original contacts are irregular. Indeed the continuous traces are zero at every boundary point by the check in §4 and the cutoff near $Z$. Approximate by positive level truncations with compact support in $D_j$. Testing the true equation against the signed positive part times $(1-\chi)^2$ is valid by the same argument. It gives
$$
 \sum_j\int_{D_j}(|\nabla f_j|^2-f_j^2)
       =\sum_j\int_{D_j}u_j^2|\nabla\chi|^2
       \le C a^3 N^2,\qquad
 \|(f_A,f_B)\|_2\ge (1-C a^{5/2}) N .                          \tag{C13}
$$
Use (C11),(C12) for these estimates. For the arbitrary compact variant omit the slab factor, use (C8) in place of (C12), and obtain energy cost $C a N^2$ and norm at least $(1-C a^{3/2})N$. In all cases the vectors are nonzero by (C3),(C8). They have disjoint nonzero sets for the two signs and are orthogonal for both forms. Min-max and Faber–Krahn on their positivity sets prove (C1).

In the mirror case take the potential and cutoff invariant by averaging under the reflection, using even $\psi$. For $J$ also average the potential under $J$ when required, preserving one on a possibly smaller neighborhood of $Z$. Smoothness, mass and energy estimates are preserved. The two restrictions for one sign have equal mass and energy by covariance of the true fields and the label exchange. Thus the same Rayleigh estimates apply on each $D_j$ separately, and extending by zero then taking sums and differences gives both parities on $H$. This proves (C2). Any dependence on the auxiliary $\rho,m$ occurred in terms absorbed by (C3) and in the preceding extraction. If no threshold existed for fixed $m$ with the stated final absolute constants, a sequence violating the bounds as $\epsilon\to0$ would give the contradiction just proved.

## 7. Curved and porous versions

For any compact $Z$, suppose there is $0<r_*\le1/8$ such that for each $Y\in Z$ and each component $Q$ of $D_j\cap B_{4r_*}(Y)$ there is a ball of radius $r_*$ tangent at $Y$ and missing $Q$. The ball may depend on $Q$. Then the cubic estimates still hold, with constants permitted to depend on $r_*$. This includes a cut contained in a smooth separating screen with local supporting balls of that radius on both sides, provided the omitted pieces stay on their respective local sides. It requires no regularity of the rest of the physical walls.

To see this let $Y_0$ be the ball center. In the lifted ball about $(Y,0)$ of radius $4r_*$ replace the hemisphere term in §4 by
$$
       C N\left(1-\frac{r_*^2}{|(X,t)-(Y_0,0)|^2}\right).
$$
It is harmonic on the lifted piece, nonnegative there, at least $8 C N/9$ on the outer sphere, and at $t=0$ is bounded by $C' N |X-Y|/r_*$. Use the same term $T e^t P_Y$ as before. The boundary inside the ball of the chosen component lies on $\partial D_j$, so the comparison gives (C9) with $|X-Y|/r_*$ in place of $|x|$. This suffices for (C10), and for (C12) take a nearest $Y$ and use the Lipschitz cutoff $\psi(\operatorname{dist}(X,Z)/a)$ in (C11). Lipschitz cutoff tests are justified by the same level truncation and energy identities.

A quantitative intermediate estimate is available under a weaker porosity hypothesis. Fix $r_0\le1/2$ and $0<\theta<1/4$. Assume that for every $Y\in Z$ and each component $Q$ of $D_j\cap B_{r_0}(Y)$, every $0<r\le r_0$ admits a ball
$$
                  B_{\theta r}(Y_r)\subset B_{r/4}(Y)\setminus Q .
$$
Take the positive part of the difference between the signed harmonic lift and $T e^t P_Y$ on the lifted piece. It is subharmonic, has zero upper boundary values there except on the outer sphere, and is bounded by $C N$ by (C8). If its supremum on the intersection with the radius-$r$ ball is $M_r$, compare there with
$$
     \frac{M_r}{1-16\theta^2/9}
          \left(1-\frac{\theta^2 r^2}{|(X,t)-(Y_r,0)|^2}\right).
$$
The lifted piece misses the inner ball. The comparison majorizes $M_r$ on the outer sphere and is nonnegative at all remaining boundary points. Hence
$$
 M_{r/4}\le\lambda M_r,\qquad
 \lambda=\frac{1-4\theta^2}{1-16\theta^2/9}<1.
$$
Iteration gives (C9) with $C_{\theta,r_0}|X-Y|^\beta$ in place of $C|x|$, where $\beta=-\log\lambda/\log4>0$. This yields $T\le C_{\theta,r_0} a^\beta N$ and the cost $C_{\theta,r_0} b^{1+2\beta}$ in (C1),(C2). The constants now use the indicated porosity data. None of these assertions gives existence of a match at a remaining spectral level.

## 8. Scope and checks

The two signs need not have comparable norms. Each use of (C3) through (C13) is for its own $T,N$. The zero comparison over $K$ uses the actual values of the two different fields, not continuity of their derivatives across the cut. The signed mean argument precedes any use of the transmitting capacity. A capacitary argument alone would not force two large signs, and the bound is for second levels from above, not two levels converging to one.

For example when $\bar I$ is very long relative to its thickness or consists of very small patches within the covering balls, the cubic estimate does not charge a ball-sized replacement, nor does it charge the capacity of $K$. By contrast, if one deliberately adds interior holes to the cut through a region where an omitted branch has no supporting side, §7 need not apply. The general $O(b)$ bound remains available there. The threshold throughout still uses the finite-ball hypothesis on $S$, because it is used by the genuine plane-wave amplification argument.
