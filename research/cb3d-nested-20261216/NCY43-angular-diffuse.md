# NCY43-21. Why finite degree, subpower bounds and equal tilted log heights do not give atomic inverse angular choices

This is an analytic countertest to a possible last step in NCY43-20. It has no physical field, real walls, or matching conclusion. In particular it does not satisfy the required physical two-sign equations. The example can have ordinary stops on a set of positive length. It concerns one fixed two-pole chain and does not realize the all-itinerary domination of N293.

## 1. A low map with arbitrarily many inverse angles

Use disk coordinates. There is a singular nonatomic probability $\lambda_0$ carried by a closed set $K_0$ of normalized length zero such that
\[
                  \lambda_0(I)\le C |I|\sqrt{\log(e/|I|)}           \tag{1}
\]
on every arc. For example take two equal end intervals at each stage of a Cantor construction, with length $2^{-j}(j+1)^{-1/2}$ at stage $j$ and uniform mass $2^{-j}$ on each. An arbitrary interval at an intermediate scale meets boundedly many parent intervals of comparable length, proving (1). We use normalized circular length throughout.

Set $N_j=2^{2^j}$, and let $\nu_j$ be the average of the $N_j$ equally spaced rotations of $\lambda_0$. Let $\nu=\sum_{j\ge1}c j^{-2}\nu_j$ with total mass one. This probability is singular and still satisfies (1) since each rotation has the same bound. For a finite positive measure $\gamma$ put
\[
          H_\gamma(z)=\int\frac{\zeta+z}{\zeta-z}\,d\gamma(\zeta)
                  \quad\text{so that}\quad \Re H_\gamma=P\gamma .
\]
For normalized length $\ell$ choose a nonnegative smooth density $f$ supported in a small closed arc $U$ of length less than $1/10$, positive on its interior. Define
\[
        Y(z)=z^2\exp(-H_\nu(z)-H_{f\ell}(z)).
\]
This is holomorphic, zero-free in the outer annulus and $t(Y)\ge2t(z)$. For $B=\log(1/t(z))$ large,
\[
       \frac{c_1}{\log(2+B)}\le t(Y(z))\le C\sqrt{1+B}.              \tag{2}
\]
Indeed the upper bound follows by summing the Poisson kernel on dyadic annuli with (1). For $N_j t(z)\ge 4$, the averaging kills all Fourier frequencies below $N_j$ other than the constant and the remaining deviation is at most $2e^{-4}/(1-e^{-4})$ by the geometric series. Summing the weights of these $j$ gives the lower bound.

For each boundary angle $\eta$, $P_\eta(Y(z))$ is positive harmonic of value one at zero. Denote its representing measure by $\sigma_\eta$. Inequality (2) gives $P_\eta(Y(z))\le C\log(2+B)$, so the measure has no atoms. The ordinary boundary values of $Y$ have modulus one off $U$ almost everywhere and are interior on its interior almost everywhere. The angular image of the unit-modulus limits of $Y$ under length is dominated by length: for a continuous nonnegative circular test compose its Poisson extension with $Y$ and integrate, using $Y(0)=0$ and Fatou. Thus for every fixed $\eta$ its ordinary preimage on the circle has zero length. The absolutely continuous part of $\sigma_\eta$ has density $P_\eta(Y^*)$ on the ordinary interior outputs and zero off them by the ordinary Poisson limit theorem. The singular part $\sigma_\eta^s$ is carried by angles $\xi$ with $Y(r\xi)\to\eta$: indeed at singular-measure-typical angles the density against length is infinite, hence the radial Poisson integral tends to infinity by the lower kernel bound on the arc of comparable depth. Then necessarily $Y\to\eta$. The same holds on almost all terminal paths of the corresponding transform, by the two projected laws or convergence of the positive harmonic ratio to its boundary singular part and divergence relative to ordinary probability. In detail, for a conditioned start at zero, the reciprocal of $P_\eta(Y)$ is a likelihood martingale and tends to zero on the part singular with respect to the ordinary law; the latter follows by conditioning on the terminal angle, whose distribution on that part is singular. Hence $P_\eta(Y)\to\infty$ there.

Integrating the absolutely continuous masses over $\eta$ gives $|U|$ by Fubini. In particular a set $G$ of positive length outside $U$ has $\sigma_\eta^s(\mathbb T)>1/2$ and has ordinary unit-modulus limits of $Y$.

## 2. A singular input and the common pole law

Choose a rotation $\alpha$ of the circle and put $\lambda$ equal to the restriction of the rotated $\lambda_0$ to $G$, with positive mass. One may ensure that for $\lambda$-almost every $\xi$, the ordinary boundary value of $Y$ does not belong to $\alpha K_0$. Indeed for a fixed $v\in K_0$ and variable uniform $\alpha$ the ratio $Y(\alpha v)/\alpha$ on the unit-modulus part is $v$ times the boundary value of $Y(z)/z$ at $z=\alpha v$. This latter holomorphic disk map fixes zero, so its circle-output image of length is dominated by length as before. The chance to be in $K_0$ is zero. Integrate over $v$ using $\lambda_0$ and then choose $\alpha$ with positive restriction, possible by Fubini. Arbitrary additional length-a.e. conditions such as ordinary angular existence of these limits can be included.

Define
\[
          \beta=\int\sigma_\eta^s\,d\lambda(\eta).
\]
This measure has positive finite mass and is singular since it is carried by the preimages of $\alpha K_0$ under unit-modulus limits of $Y$. Also $\lambda\perp\beta$ by the choice of $\alpha$. Its angular law with the output angle is exactly $\sigma_\eta^s(d\xi)\lambda(d\eta)$: the preceding concentration of the singular part shows that $\eta$ is the forward limit at $\beta$-a.e. $\xi$. Thus every inverse conditional law in the positive part is nonatomic a.e. The kernel here is measurable, for instance by continuous dependence of the representing measures on $\eta$ and subtraction of the displayed measurable absolutely continuous part.

We also have $P\beta(z)\le P\lambda(Y(z))$. In particular (1) holds for $\beta$ too, using expansion, the Poisson kernel bound and evaluation at the middle point of an arc one comparable depth inwards. The difference $P\lambda\circ Y-P\beta$ is the Poisson extension of an integrable density by the construction. On $P\beta$-tilted paths, $P\beta\to\infty$ and
\[
                P\lambda(Y)/P\beta\to1,\qquad P\lambda/P\beta\to0.
\]
These are harmonic likelihood limits: the differences positive in the first ratio and the numerator of the second have mutually singular terminal laws with $\beta$. The $Y$ motion on the common part is the $P\lambda$ transform reaching the assigned circle angle, up to the usual time change, since the density of $P\beta$ is dominated by $P\lambda\circ Y$. In that slot $P\beta(Y)/P\lambda(Y)\to0$ as well.

Use now the **same** two forward analytic outputs at either low position,
\[
                Y(z),\qquad Q(z)=z^2\exp(-H_{\beta+\lambda}(z)).
\]
The degree counting the two graphs over the low input is two, both expand by at least two, and both physical pole heights $1/|Y|,1/|Q|$ have subpower growth by (1),(2). On the indicated tilted event $x\to\xi,\ y=Y(x)\to\eta$, there is a pole $Q(x)\to0$ at the first input and a pole $Q(y)\to0$ at the next. Their log heights have ratio tending to one by the preceding harmonic comparisons. Yet (2) implies
\[
                  \log(1/t(y))\le C+\log\log(2+B)
\]
when $B=\log(1/t(x))$. Thus the two negative log depths can be extremely different along every such path. This is compatible with the subpower growth and the Poisson-mixture laws. The nonzero ordinary loss on $U$ has not been removed. No Helmholtz realization of the graphs is claimed.

The example rules out obtaining the missing comparison from angular analyticity in the interior, finite forward lists, clock domination by both pole transforms, slow high growth and the occurrence of ordinary stops alone. The actual phase matching, globally connected real arcs and the constraints on **all** successors contain information beyond these assumptions.