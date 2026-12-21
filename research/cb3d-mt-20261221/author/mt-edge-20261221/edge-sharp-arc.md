# A single outgoing wall curve rules out matching of the full-pressure heat receivers

## 1. Physical theorem

Take two of the stipulated legal three-dimensional obstacles $A,B$ for the single experiment with arbitrary $k>0$, real unit $d$, incident $e^{ikd\cdot X}$ with coefficient one, and outgoing scattered parts. Let $E$ be the unbounded common fluid. Let $\Sigma$ be a connected component of $\partial A\cap G_B$ with the fluid just across its wall belonging to $E$. It suffices to have this adjacency at one point: at every point of $\partial A\cap G_B$ a small graph neighborhood has its own-fluid side connected and in $G_B$, so the common-fluid component label is locally constant there.

Fix $P\in\overline\Sigma$ and a unit vector $e$. Assume
$$
    (Y-P)\cdot e\le0\qquad
                   (Y\in\overline\Sigma\setminus\Sigma).          \tag{S1}
$$
Write $R_\Sigma=\max_{Y\in\overline\Sigma}(Y-P)\cdot e$. Suppose $\Sigma$ contains the points of a real analytic curve $Z(u)$ for all small $u>0$, with
$$
          (Z(u)-P)\cdot e=u,\qquad
           Z\text{ real analytic on }0<u<R_*,\quad R_*>R_\Sigma.  \tag{S2}
$$
The continuation in (S2) only concerns a formula in real Euclidean space. It need not be given on any wall or in any particular fluid, be a normal coordinate there or have any behavior at $u=0$ beyond the stated conditions. One may take $R_*=\infty$.

**Theorem.** The two full far fields differ. In particular an actual match would force any such analytic parametrization from the exposed side with linear projection $u$ to lose its continuation at a finite positive parameter $\le R_\Sigma$. The wall could still be regular there in another parametrization.

**Proof.** Suppose the far fields agree. Rellich and continuation identify $U_A,U_B$ on $E$, hence $U_B$ vanishes on $\Sigma$ by the actual trace from this common side. The component $\Re U_B$ is a nontrivial analytic Helmholtz solution in $G_B$, by the unit incident and decay at infinity with the connected own exterior.

We recall the analytic-zero-graph argument, including points of zero pressure. At any interior point of $\Sigma$ take rigid tangent coordinates $(Y,v)$ with the graph $v=b(Y)$ over its tangent plane. The first nonzero homogeneous term of the analytic solution is a harmonic polynomial vanishing on that plane. Its derivative in $v$ there is not identically zero by harmonic Cauchy recursion. Write $Y=r\theta$, $v=rw$ and divide the equation for its zero set by the leading power of $r$. On an open interval of directions where the derivative stays away from zero, the analytic implicit function theorem solves for $w$ at zero on a common smaller disk in $r$. The solution agrees with the smooth graph for real small $r$, since $b(r\theta)/r\to0$. The homogeneous Taylor sections of $b$ are therefore bounded exponentially in degree on an open interval of directions. This bounds them on a fixed real box by homogeneity and on complex unit arguments at another fixed exponential cost by the tensor Chebyshev formula. Their sum $b_*$ is analytic near zero with the same jet, and substitution gives zero identically by the Taylor identity. If the graphs differed on open subsets accumulating at the point, then on these subsets
$$
     \int_0^1 \partial_v \Re U_B(Y,b_*+t(b-b_*))\,dt=0 .
$$
All derivatives of this integral would vanish at the point by limits. This is the full tangential jet of the coordinate derivative of the solution on $b_*$ because the graph jets coincide. The zero trace and the elliptic normal recursion would kill the full solution jet, a contradiction. This proves that $\Sigma$ is real analytic. The reasoning is the local proof used in the historical HT one-patch test. It does not require the pressure to be nonzero or to have fixed phase.

Continue the inclusion $Z(u)\in\Sigma$ from small $u>0$. At any first finite positive stopping parameter less than $R_*$, the point belongs to $\overline\Sigma$ by continuity, and cannot be on its relative boundary by (S1)–(S2). Hence it lies on the open analytic wall $\Sigma$. A local analytic defining equation for this graph, evaluated on $Z(u)$, vanishes on the incoming interval and so also just beyond the alleged stop. The local wall lies in the same component. Thus no such stop exists. Taking $R_\Sigma<u<R_*$ contradicts the definition of $R_\Sigma$. This reasoning uses no continuation of the Helmholtz fields through a hidden common component. $\square$

## 2. Mirror specialization at a curved seam

Let $M$ reflect in $\Pi$, with normal $e_x$, and take $B=MA$, $d$ parallel to $\Pi$. Suppose the only intersection of the two complete walls is a smooth mirror seam $\Gamma\subset\Pi$, or more generally $\overline\Sigma\setminus\Sigma\subset\Gamma$. Choose a supporting point $P=\Gamma(S_*)$ where the selected unit normal $N$ in $\Pi$ satisfies
$$
                      (\Gamma(S)-P)\cdot N\le0
$$
for all $S$. The outward side at a support maximum of a smooth closed planar Jordan curve has this property. Suppose the selected exposed $A$ face contains the following single generator near that point:
$$
    Z(U)=P+\frac{U-H(U)}{\sqrt2}e_x+\frac{U+H(U)}{\sqrt2}N ,
                         \qquad 0<U<\epsilon .                    \tag{S3}
$$
In the receiver this is the true wall section at $S=S_*$ in the orthogonal crossing chart (D1) of **../mt-cost-20261221/cost10-zone.md**. There $H(0)=H'(0)=0$ and the positive branch is exposed by the transverse ordering. Take $e=(e_x+N)/\sqrt2$. Then (S1) holds and the projection in (S2) is exactly $U$, independently of $H$. Consequently **any single such $H$ with a real analytic continuation to all $U>0$ excludes matching**. It even suffices to extend a little beyond $R_\Sigma$. The point $S_*$ can be unrelated to any sampling pole. No analyticity of the center curve, no constant-curvature hypothesis and no uniform analytic radius in $S$ have been used.

A return of the parametrized curve to the mirror would require $H(U)=U$ and $Z(U)=P+\sqrt2 U N$, which cannot lie on the seam by support. A loss of rank of an entire moving normal frame does not present an alternative stopping point. Only the one real curve and an analytic defining equation of the actual exposed graph are used.

For the scalar condition (1) it is enough to recall the implication to actual matching. The reflected difference is outgoing in $E$ because the prescribed plane is invariant. Its fixed real phase has zero trace on the mirror by parity and zero normal derivative on the indicated open visible patch by (1). Analytic Cauchy uniqueness and continuation give zero for this real phase on $E$. A fixed-phase outgoing field has zero imaginary radial flux, while its outward flux at large radii tends to a positive constant times the squared far-field norm. Rellich and continuation force the difference to vanish. Thus the full-fields exclusion applies directly to (1) without adding another experiment.

## 3. Application to the actual receivers and variable heat parameters

At the center of the true wall in **../mt-cost-20261221/cost12-symbol.md** (M3), the pullback argument is $A=0$, so $\rho=U$ for $U>0$. The cutoff is one near zero. Therefore at the chosen support point the **actual** curve has
$$
 H(U)=\sum_{\mu=1,2}\left[
     U^2(e^{\mu U^2\partial_S^2}B_\mu)(S_*)
            +U^3(e^{\mu U^2\partial_S^2}C_\mu)(S_*)\right] .       \tag{S4}
$$
Take the same formula without cutoff for all $U>0$. It is real analytic there by the absolutely convergent periodic Fourier series, uniformly on complex neighborhoods of compact intervals of positive $U$ small enough that $\Re U^2$ stays positive. This is a continuation of the initial formula, not an assertion that the design retained it at large $U$. The nonlocal finite controls in **cost12-real.md** preserve this local profile. With the ordering, single seam and visible side established by that construction, (S3) applies. The same argument covers the rescaled profile (J1) of **cost11-profile.md**, taking $C_1=C,\ C_2=D,\ B_1=B,\ B_2=0$ and absorbing the fixed scale factors. For a circular seam every point is supporting. In the curved case it suffices to preserve one such curve at one supporting point. One can keep the chart exact only in a small angular interval there.

The following variations still provide the required continuation.

* The amplitudes, diffusion times, and observation locations in a finite sum
$$
       \sum_i b_i(U,S_*)\,
                 (e^{h_i(U,S_*)\partial_S^2}f_i)
                                  (\sigma_i(U,S_*))
$$
can be arbitrary real analytic functions of $U>0$ at the single tested $S_*$, with $h_i(U,S_*)>0$. The periodic profiles $f_i$ can even be distributions of finite order. At that point the Gaussian attenuation on a complex neighborhood dominates polynomial Fourier growth and the at most exponential linear-frequency growth of the evaluation shift. Parameter dependence on $S$ has no additional restriction from this argument. The genuine local graph must of course satisfy the physical smoothness and exposure conditions. There can also be finite products or convergent analytic compositions admitting the same positive-axis continuation.
* Source-dependent weights are allowed. For example use the periodic variable $S'$ of period $\ell$, a finite measure $\beta$ there, and a kernel with real amplitude $b$, shift $\sigma$, and time $h>0$ of the form
$$
 \int b(U,S_*,S')
       \sum_{l\in\mathbb Z}
       \frac{\exp\!\big[-(\sigma(U,S_*,S')-S'+l\ell)^2/(4h(U,S_*,S'))\big]}
             {\sqrt{4\pi h(U,S_*,S')}}\,d\beta(S') .
$$
Assume on compact intervals $U>0$ the parameters are bounded holomorphic in $U$ on a common neighborhood uniformly in $S'$, measurable in $S'$, with a uniform positive lower bound for $h$ on the real interval. After shrinking, $\Re(1/h)$ has a uniform positive lower bound. The series then converges with a summable majorant $C e^{-c l^2}$, giving real analyticity by integration. In particular one can take $h=\mu(S_*,S')U^2$ with positive bounded diffusivity bounded away from zero.
* A periodic self-adjoint variable-coefficient second-order diffusion with smooth coefficients and strictly positive principal diffusivity works at fixed $S_*$. Its positive-time evaluation for $L^2$ data is holomorphic in the time half-plane. Indeed after shifting by a constant write its negative as $L\ge1$ from the positive periodic energy form. The form norm is equivalent to $H^1$ by uniform ellipticity. The compact embedding in $L^2$ gives the orthonormal eigenbasis by applying the compact self-adjoint spectral theorem to the form inverse. On every compact subset of $\Re h>0$ the sums of $e^{-hL} f$ converge in the form norm by the bounded multiplier $\sqrt{\lambda} e^{-c\lambda}$ and the square summable coefficients of $f$. The same applies after multiplication by any fixed power of $\lambda$. Point evaluation is continuous on $H^1$ in one dimension, yielding the assertion, with the constant shift restored. Again an analytic positive time along $U>0$ suffices.

## 4. Which physical samples are tested

The exclusion concerns **every exact instance** retaining the stated wall property, without using a residual at an uncalibrated point. In particular whenever the calibration of **cost12-symbol.md** and **cost12-real.md** is imposed, the sample has the same one incident $e^{iz_{\rm ph}}$, full complex $q=0$ on the whole seam, rotating prescribed $\partial_U q=\zeta(S)$, the whole isolated double room spectrum and the two real and imaginary mirror-normal zeros at both ends of each prescribed finite prefix. Such simultaneous finite samples are still within the exclusion. This statement uses that separate construction for their existence, not for the proof of the implication from their geometry. The sample's real endpoint pairs are therefore a check against inferring (1) from an arbitrarily long finite prefix together with full seam pressure and the spectral test. No prefix-independent compact family or limiting matched geometry follows.

Those particular samples also have a separate far-plate mismatch. The present proof does not require a far plate at all. It continues to apply if all such independent readings and the pressure sign restrictions are removed and every part of the receiver except the single local curve is redesigned, provided the genuine exposed component retains (S1). It does not say that the earlier samples evade that other mismatch. The hypothesis here also differs from a rotational or a developable surface patch: the function of $U$ is prescribed at just one $S_*$, with arbitrary nearby dependence consistent with wall smoothness and exposure. For example, in the straight coordinates the graph $H(U,S)=U^2(1+S^2)$ at small $U,S$ gives the tested $H(U,0)=U^2$ with Hessian determinant $4U^2$ at $S=0$. One may alter off-curve derivatives without altering the tested values.

This is a geometric exclusion of nontrivial matching fields, not a test specific to the phase winding of a plane rather than a nonvanishing mixed illumination. It does not cover a proposed receiver merely because a Taylor polynomial agrees with (S4), because an auxiliary graph or first variation has that shape, or because the actual profile is well approximated by heat convolutions. A separate argument is needed even for complete formal equality with an uncontrolled flat change. Additional intersections outside the support half-space in (S1) could also prevent continuation of the tested component.
