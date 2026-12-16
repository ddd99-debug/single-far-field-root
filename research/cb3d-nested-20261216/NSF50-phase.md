# NSF50-7. The full complex drift phase range, and strict separation even after arbitrary passive chord phases

The following calculation tests whether another approach to the singular transport end could put its angular response back into the entire shell subspace. In fact it cannot, uniformly over the actual two-parameter limits below and even over arbitrary bounded passive phase multipliers. The real physical frequency and exterior operator are unchanged.

## Two half-planes

Let $\xi=1/\lambda$ with $\Im\xi>0$, choose $\beta$ with $0\le\Im\beta\le2\Im\xi$, and put $b=\xi-1-\beta$, $D_x=-i\nabla$. In physical, ungauged variables use the following interior form on the shell with zero trace on $A$:
\[
 \mathfrak q_{\xi,b}(v,U)=
 \xi^{-1}\langle(D_x+k\bar b d)v,(D_x+k b d)U\rangle
                                    -k^2\xi\langle v,U\rangle .
\]
Equivalently $\Im(\xi\pm b)\ge0$. The equation at $(\xi,b)=(1,0)$ on the real edge is the original physical one. With $y=\Im\xi$ the imaginary part on the diagonal is
\[
 -\frac{y}{|\xi|^2}
    \big\|\big[D_x+k(\Re b-(\Re\xi)\Im b/y)d\big]U\big\|^2
            -k^2\left(y-\frac{(\Im b)^2}{y}\right)\|U\|^2.            \tag{1}
\]
This follows by expansion and completion of the square. The first term alone gives strict coercivity of the negative imaginary part at each fixed parameter by a real phase shift and the zero inner trace. Subtracting the exterior outgoing conormal in the physical form preserves it. The weak outgoing solution exists by the coercive form inverse.

At $\beta=0$ one recovers (3) of NSF50-1 by writing $U=pW$. For fixed $\xi$, multiplication by $e^{ik\beta z}$ conjugates the differential and conormal equations for $b=\xi-1$ to those for $b=\xi-1-\beta$. Explicitly the conormal is
$\xi^{-1}(\partial_\nu+ik b\nu_z)U$. Thus for $\xi=i/\varepsilon$ the inner conormal operator in the exterior $p$-gauge is $e^{ik\beta z}Y_\varepsilon e^{-ik\beta z}$. For each fixed $\Im\beta\ge0$, condition (1) applies at small enough $\varepsilon$, and NSF50-2 gives norm convergence to the corresponding conjugate of $Y_0$. On each vertical shell segment the off-diagonal term $-2\bar f_+g_-$ in (1) of NSF50-2 acquires the multiplier
\[
                        \omega=e^{ik\beta(z_+-z_-)} .
\]
All these multipliers are bounded by one. There is no assertion that the original column stays matched at the real edge when $\beta$ is changed.

## Uniformity well beyond the phase family

Let $\omega$ be any measurable complex function of the actual vertical segments with $|\omega|\le1$. Only the segments with both ends on $\Gamma$ need a multiplier. Write $Y_\omega$ for the operator given by (1) of NSF50-2 with the mixed term multiplied by $\omega$. The original $Y_0$ of NSF50-2 corresponds to the multiplier one. For every $g$,
\[
 -\Im\langle g,Y_\omega g\rangle
 = k\int\sum_I\big(|g_+|^2+|g_-|^2-2\Re(\bar g_+\omega g_-)\big)\,da\ge0.
\]
The $L^2$ norms of these operators are uniformly bounded by the endpoint projection estimate. More strongly, their family is compact in operator norm from $H^{1/2}$ to $H^{-1/2}$. Indeed the multiplier ball is weak-star compact on the finite segment measure space, identifiable with its projection-regular upper endpoints in $\Gamma$ with weight $(\nu_z)_+$. For fixed $L^2$ trace tests the product $\bar f_+ g_-$ is integrable. Thus the operators depend weakly continuously on the multipliers on $L^2$. Sandwiching between the compact Sobolev inclusion and its adjoint upgrades this to norm continuity by finite-rank approximation. Each $Y_\omega-\Lambda$ is invertible by the Fredholm and flux argument of NSF50-3, uniformly on this compact set.

For a hypothetical pure match use $E,h_\phi,M$ of NSF50-6. There is a uniform $\delta_*>0$ with
\[
 \operatorname{dist}\!\left(D(Y_\omega-\Lambda)^{-1}h_\phi,M\right)
                       \ \ge\ \delta_*\|\phi\|_{L^2(\Omega)}
                     \quad\text{for all }\omega,\ \phi\in E.          \tag{2}
\]
No axisymmetry of the multipliers is required. For each multiplier the separation proof of NSF50-6 only needs that on the lower endpoints $Y_\omega g=ik\nu_z g$ and on the open upper shadow patch $Y_\omega g=-ik\nu_z g$. Both facts persist. If the pattern lay in $M$, analyticity of its outgoing continuation, of the outer meridian and of $h_\phi$ would again give the incompatible two trace identities. Compactness of the family and of the unit sphere of $E$ proves (2). Moreover for the prescribed load $h$ the absorption $-\Im\langle g,Y_\omega g\rangle$ at $g=(Y_\omega-\Lambda)^{-1}h$ has a uniform strictly positive lower bound. A zero would make the upper shadow Cauchy pair vanish, as in NSF50-3, and the expression is continuous on the same compact family.

For actual characteristic phases $\beta$ one can even pass to the fully dephased endpoint $\omega=0$ in operator norm as $|\beta|\to\infty$ with $\Im\beta\ge0$. On any open family of paired regular $B$ endpoints the vertical length is analytic in the radius and cannot be constant. A constant positive length would identify an open subarc of the positive-radius analytic meridian with its nontrivial vertical translate. By analytic continuation this inclusion would hold on the whole connected positive meridian: the set of points with the local identification is open and also closed there, since at a positive-radius limit point the translated point is on the compact wall and the analytic arcs share accumulating points. That is impossible by bounded height. Decompose the regular endpoint families into countably many analytic charts. The additional restriction of no intervening $A$ is only a measurable restriction within these charts. A nonconstant analytic length has derivative nonzero off a null set, so the pushforward of each $L^1$ multiplier test to positive lengths has an $L^1$ density by change of variables on monotone branches. The transform against $e^{ik\beta l}$ tends to zero by dominated convergence if $\Im\beta\to\infty$ and by the Riemann-Lebesgue lemma along subsequences of bounded convergent imaginary part when $|\Re\beta|\to\infty$. This proves weak-star convergence on every sequence and hence norm convergence of $Y_\omega$.

Thus no passive choice of segment phases can erase this particular loss, even though the actual shell response at the physical edge is precisely zero for every shell pressure input. The bound in (2) concerns the singular transport end, and it is not a lower bound for the distance of the pure pressure to the shell conormal subspace.
