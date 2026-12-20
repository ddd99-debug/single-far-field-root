# A coherent tangential field from real sound-soft material under the specified plane

HM author proof. The field used below is **not** imposed as an additional incident field. The only incident wave is $p=e^{ikz}$. We select finitely many real balls in the negative half-space using their exact single-ball far fields. Even images describe the Neumann plane for the auxiliary mixed problem. A separate multiple-scattering argument and thin connections are needed before using this as material.

## 1. Design statement

Fix $k>0$, a fixed central ball $B$ about the origin, any finite integer $p_0\ge0$, any $A>0$ and tolerance $\epsilon>0$. Take the reflection group
$$
       \mathcal S=\{1,M,J,MJ\},\qquad
       M(x,y,z)=(-x,y,z),\qquad J(x,y,z)=(x,-y,z).
$$
Let $a>0$ be a sufficiently small fixed radius. There are constants $C>0,\delta>0$ and deterministic configurations, for arbitrarily large $R$, of $N=\lfloor CR\rfloor$ points $Rt_j$ with
$$
      1<|t_j|<2,\quad t_{jx}<-\delta,\quad t_{jy}>\delta .
$$
Use the full collection of centers $X_i=R g t_j$ for $g\in\mathcal S$. Only those with $x<0$ are actual satellite balls of the lower mixed domain. Include all four images in the formulas at the reflecting end. With $r_{il}=|X_i-X_l|$, they obey
$$
  \min_{i\ne l} r_{il}\to\infty,\qquad
  \sum_{i\ne l}r_{il}^{-2}=O(1),\qquad
  \sum_{i\ne l}r_{il}^{-4}=o(1).                                  \tag{F10}
$$
For every fixed continuous function $b$ of the direction on $S^2$, the off-diagonal scalar matrix
$$
   T_{il}=e^{ikr_{il}}r_{il}^{-1} b((X_i-X_l)/r_{il}),\qquad T_{ii}=0
       \quad\text{satisfies}\quad \|T\|_{\ell^2\to\ell^2}=o(1).      \tag{F11}
$$
Any of its receiver and source group blocks also has this property. Let $v_a$ be the actual outgoing correction for the ball of radius $a$ centered at zero, with incident $e^{ikz}$. Then along these choices for all sufficiently large $R$
$$
 \left\|\sum_i e^{ikX_{iz}}v_a(\cdot-X_i)
                         - A J_0(k\varrho)\right\|_{C^{p_0}(B)}
                                                   <\epsilon .     \tag{F12}
$$
The same scalar field occurs with both signs of $x$, and the construction is $J$-even. There is no upper bound imposed on the desired finite gain $A$. The order of choices matters. The cone of centers, count coefficient and ball sizes are fixed before sending $R$ large. In (F12) we ask for a specified positive tolerance, not convergence to a horizontal wave for a cone uniformly separated from horizontal.

## 2. The exact amplitude

Write $F_a$ in FF4 normalization. For sufficiently small fixed $a$ it has no zeros and is smooth in direction. For a proof rescale to a unit ball with wavenumber $\varkappa=ka$. The outgoing correction has Dirichlet value $-e^{i\varkappa z}$ and extends continuously to the static decaying problem as $\varkappa\to0$. Indeed on a fixed concentric annulus use the exact spherical radiation map. Its static coefficients are $-(l+1)/b$ on the outer sphere of radius $b$, and convergence in the trace operator norm follows from the terminating Hankel formula of oblique.md §2 (for small argument the series and its derivative are uniformly bounded and the constant term dominates). The static form is coercive for zero inner trace, so a lifting and inverse series give energy convergence to $-1/|X|$. On a fixed free subannulus the convergence holds with every fixed derivative by the interior equation. A cutoff there represents the exterior correction by convolution with its compact $(-\Delta-\varkappa^2)$ residual. Thus its FF4 amplitude is the Fourier transform of that residual at $\varkappa\omega$, tending uniformly to the mass $-4\pi$ of the static residual. Scaling gives $F_a/a\to-4\pi$. This argument is used only for nonvanishing. All coefficients below use the **exact** $F_a$ at the fixed $a$. Rotational covariance about $e_z$ gives $F_a(g\omega)=F_a(\omega)$ for our group, also for the reflections by uniqueness.

Uniformly for $1<|t|<2$ the translated single-ball contribution on $B$ is
$$
  e^{ikR t_z}v_a(X-Rt)=\frac{e^{iR\varphi(t)}}{R}
              B_0(t)e^{-ik\widehat t\cdot X}+O_{C^{p_0}(B)}(R^{-2}),
 \quad \varphi(t)=k(|t|+t_z),\quad B_0(t)=\frac{F_a(-\widehat t)}{4\pi|t|}.
                                                                    \tag{F13}
$$
This follows by the same compact-source representation and Taylor expansion in bounded offsets. The error estimate also holds with any fixed additional derivatives in $X$.

## 3. Sampling and coherence

Choose a smooth probability density $w(t)$ compactly supported in the displayed region of §1, with $\delta$ sufficiently small. Require
$$
   \left\|\frac14\sum_{g\in\mathcal S}
        \int w(t)e^{-ik(g\widehat t)\cdot X}\,dt -J_0(k\varrho)\right\|_{C^{p_0}(B)}
                   <\epsilon/(4A).                               \tag{F14}
$$
Such densities exist: approximate the uniform direction distribution on the semicircle $x=0,y>0$ by deleting short endpoint intervals, moving the remaining directions by an arbitrarily small angle into $x<0$ and smoothing there. Use any smooth radial distribution supported strictly between 1 and 2 with the volume factor accounted for. The finite list of derivatives is uniformly continuous in direction and observation point on compact sets, and the four images of the limiting distribution average to the full circle.

Take $c_0>0$ sufficiently small that $|c_0/B_0(t)|\le 1/2$ there. Set $C=A/(2c_0)$. Independently draw the $t_j$ with common density
$$
    w_R(t)=Z_R^{-1}w(t)
             \{1+\Re[(c_0/B_0(t))e^{-iR\varphi(t)}]\} .           \tag{F15}
$$
This is a real positive modulation on the support, not a change of any source amplitude. Since $\nabla\varphi=k(\widehat t+e_z)\ne0$ there, integration by parts gives $Z_R\to1$. The densities are uniformly bounded. In (F13) the factor $e^{iR\varphi}B_0$ times the bracket has constant term $c_0/2$. The other terms oscillate at phases $\varphi,2\varphi$ and tend to zero upon integration against $w$ with the smooth factors. The four images have the same modulation and phase. The limiting mean of the sum in (F12) is consequently
$$
             \frac{C c_0}{2}\sum_{g\in\mathcal S}
                        \int w(t)e^{-ik(g\widehat t)\cdot X}\,dt .
$$
This is within $\epsilon/4$ of the target. Independence across $j$ gives variance $O(N/R^2)=O(1/R)$ for each derivative at a fixed point. The derivatives one order higher are bounded deterministically on a neighborhood of the ball by (F13) and $N/R\le C$. A finite net proves uniform convergence in probability to the indicated mean in $C^{p_0}(B)$.

## 4. Why the same cloud has small interaction norm

For different independent labels the bounded density and integrability of $|s-t|^{-2}$ in three dimensions give an expected bound $O(N^2/R^2)$ for the sum of inverse squares, including all images. For the same label and distinct images the distances are at least $2\delta R$. Moreover the probability that any two distinct independent labels or their images are within $R^{1/5}$ in physical units is at most $C' N^2 R^{-12/5}=o(1)$. These facts imply the last two bounds of (F10) on an event of probability bounded away from zero with minimum separation tending to infinity, by fixing a sufficiently generous common bound for the inverse-square sum.

We prove (F11) in probability for any fixed smooth $b$. Treat one block from image $g$ to image $h$ at a time. Discard entries with the same independent label, a diagonal matrix of norm $O(1/R)$ or zero. For fixed small $\tau>0$ cut out all normalized distances $|h t_i-g t_l|<\tau$ with a smooth cutoff transitioning by $2\tau$. The discarded matrix has expected squared Hilbert–Schmidt norm at most $C_b\tau$ by integration of the same inverse square in a ball of radius $2\tau$. For the retained matrix $T_\tau$ consider
$$
  \|T_\tau\|^4\le\operatorname{tr}((T_\tau T_\tau^*)^2)
      =\sum_{i,j,l,m}(T_\tau)_{ij}
             \overline{(T_\tau)_{lj}}(T_\tau)_{lm}\overline{(T_\tau)_{im}} .
$$
Terms with repeated independent labels have sum of absolute values $O_\tau(N^3 R^{-4})=o(1)$. For four distinct labels multiply out the four sampling densities (F15). Apart from the factor $R^{-4} Z_R^{-4}$ there are finitely many oscillatory integrals with fixed smooth compact amplitudes. Their phases are
$$
 k\big[ |h t_i-g t_j|-|h t_l-g t_j|
                     +|h t_l-g t_m|-|h t_i-g t_m|\big]
                    +\sum_{q\in\{i,j,l,m\}}\sigma_q\varphi(t_q),
                \qquad \sigma_q\in\{0,\pm1\}.
$$
None can have a positive-measure critical set. In fact its mixed derivative matrix in $t_i,t_j$ comes from just the first distance and has rank two everywhere on the support, by the Hessian $(I-\widehat v\widehat v^T)/|v|$ of the norm. Near each critical point one first derivative therefore has a regular zero hypersurface containing the critical set. Delete an open neighborhood of the compact critical set of arbitrarily small volume by a smooth cutoff and integrate by parts off it. This proves that every integral tends to zero. The bound is identical for all distinct label choices, so their total expectation is $o(1)$ since $N^4/R^4$ stays bounded. Markov's inequality, first for fixed $\tau$ and then sending $\tau$ down to zero for the discarded part, proves the claim. There are only finitely many image blocks. This calculation keeps the coherence modulation of the one-body field during the interaction estimate.

Finally select a deterministic sequence by imposing the conclusion for the first $j$ members of a countable dense smooth family of direction functions with norm tolerance $1/j$ on successively large draws, as well as (F12) and (F10). The intersection has positive probability by the preceding estimates. The fixed Hilbert–Schmidt bound from (F10) extends convergence to every continuous $b$ by uniform approximation. The deterministic sequence is merely an existence proof. One sufficiently large **finite** member will be fixed, after the tolerance needed by the mixed Newton argument has been chosen. No infinite arrangement or limiting material is used as a counterexample.
## 5. More general targets and normalization to the unit plane

The identical argument gives, in place of $J_0$, **any fixed $M,J$-even entire Herglotz solution** $H$ from a finite complex measure on $S^2$. Approximate that measure in its fields on $B$ through the indicated finite derivatives by a smooth symmetric complex density supported away from the two mirror great circles. This is possible by first approximating by finite sums in the finite-derivative norm, displacing the finitely many directions off the mirrors, smoothing them, then averaging over the group. Equivalently choose a smooth complex function $w_1(t)$ compactly supported in the region of §1, so that
$$
        \sum_{g\in\mathcal S}\int w_1(t)e^{-ik(g\widehat t)\cdot X}\,dt
$$
approximates $H$ to the required tolerance. Use the negatives of the target directions and a smooth radial probability factor. Take a smooth probability density $w$ strictly positive on the support of $w_1$. In (F15) use $2A w_1(t)/(C w(t) B_0(t))$ in place of $c_0/B_0(t)$, extending it smoothly by zero. Choose $C$ sufficiently large that its modulus is at most $1/2$. The mean is then exactly $A$ times the displayed approximation in the limit. All estimates, including the fourth moment, are unchanged. Here $N=\lfloor CR\rfloor$ counts independent labels; there are $2N$ actual balls below the plane and $4N$ entries including their images. In the estimates of rooms-oblique-cloud.md one can use $2N$ in place of its count, since it is $O(R)$.

Given a desired small tolerance for the *normalized* central field, take $A$ sufficiently large to make $p/A$ small there. Then use (F12) or this generalization at the required tolerance after division by $A$. By (DC1)–(DC2) and the response estimates in rooms-oblique-cloud.md, in the exact mixed problem with all these Dirichlet balls and the unit plane, the total divided by $A$ approaches the central response to $H$ within the specified tolerance. At the same time the operator from compact central weak loads to central local energy approaches the isolated central operator in norm. Use the free enclosing sphere specified there and $C^{p_0}$ observations on a larger fixed ball, with $p_0\ge2$. All small central pullback perturbations are covered by the same statement. The use of $A$ rescales an already computed solution in the proof of homogeneous zero conditions. The applied physical wave is never multiplied by $A$ or supplemented by other waves.
