# Angular propagation for the physical half-space

## IW1. A wider test for one real field

Use the actual experiment (PI.2) on the circular signed wall, now with a full annulus of angles $\theta$ and the common exterior at $u=a=t>0$ at every angle. For this chapter write the graph as $H(u,\theta)$, so differentiation in the second variable in (PI.3) includes the fixed arclength factor. Use two half-angles $\alpha_+,\alpha_-\ge0$. When $\alpha_i>0$, the corresponding positive-radius graph $H_i(s,\theta)=H(\pm s,\theta)$ is required to satisfy (PW.1) on every strictly smaller sector of half-width $<\alpha_i$, with constants and radii allowed to depend on the sector. We use either its strong version (constant angular strip) for the two arms, or its weak version (width $c\sqrt{|s|}$). Infinite half-angles have the meaning of PW. In the strong version require **also** that the full real-$u$ collar have a fixed angular strip with bounded low derivatives there. More precisely we use bounded, continuous derivatives through order two of the real graph variables on the closed smaller strips, with the first-order geometry at zero as in PI for every angle. When $\alpha_i=0$ no complex meridian estimate is imposed on that arm. In the weak version no angular analyticity is then imposed on that arm either. Real smoothness of the joined wall is always assumed.

Set
$$
            \Gamma=\min(\alpha_++\pi/4,\ \alpha_-+3\pi/4).
                                                                    \tag{IW.1}
$$
In particular the negative arm can contribute $3\pi/4$ even with **zero** radial analyticity assumption there. This contribution comes from the actual location of the measurement inside the physical fluid.

**Theorem IW.** The continued observation $d(t,\theta)$ of (PI.2) has the conclusions of (PW.2)–(PW.3) on every strictly smaller sector of half-width $<\Gamma$, in the weak and strong versions respectively interpreted exactly as in PW. Thus for any $\lambda>\pi/(2\Gamma)$ the complete equality of the two complex far fields follows in the following cases:

* In the weak version the real observations vanish on complete circles of distinct radii $t_i\downarrow0$ with $\sum_i t_i^\lambda=\infty$. In the strong version one may instead require the corresponding zeros with this divergent sum separately on each meridian from a set of angles with an accumulation point in the circle. Multiplicities may be used.
* Suppose $\Gamma>\pi/2$ and all the real rows (PI.3) hold. Use either one point in the strong version or all points in the weak version, taking the supremum in the latter version. With the real $L_N$ of (PI.7) and $\lambda<1$, it suffices to have
$$
           \limsup_{N\to\infty}N
              \big(N\log(e+N)L_N\big)^{-\lambda}
                                      =\infty.                    \tag{IW.2}
$$
For example real height Taylor remainders of order $m$ at the prescribed center or centers bounded by $C^{m+1}(m!)^p$ times the $m$th power of distance suffice whenever $p<2\Gamma/\pi$. In particular if $\alpha_+=\alpha_-=\pi$, this covers $p<5/2$. For both half-angles infinite on the cover, every fixed finite $p$ is allowed.

The term $d$ in this statement is the derivative in Cartesian $x$ at $u=a=t$. It does not require continuing a full room or the domain of dependence of a field across an unknown wall. Another conclusion needed below concerns the **physical value and gradient of $V$ on the positive wall**. In the strong version with $\alpha_+>0$ they continue on every smaller sector of half-width
$$
                              <\min(\alpha_+,\alpha_-+\pi)
                                                                    \tag{IW.3}
$$
with a fixed smaller angular strip and polynomial bounds. For $\alpha_+>\pi/2,\alpha_-=0$ the next chapter obtains the critical exponent in (IW.1) under the strong assumptions. We do not rely on obtaining a uniform sector estimate just by taking the limit of the opening here.

## IW2. A radial analytic problem with disappearing boundaries

Here is the change to the proof of PW. In the $(u,a)$ plane use polar coordinates $R,\phi$. Near the positive arm the endpoint is $\phi_+(R,\theta)=O(R)$, and near the negative arm it is $\pi+\phi_-(R,\theta)$ with $\phi_-=O(R)$. These follow by the same implicit equations as in PW2, now using
$$
   \sin\phi_+=H_+(R\cos\phi_+,\theta)/R,\qquad
   -\sin\phi_-=H_-(R\cos\phi_-,\theta)/R .
$$
Each has the complex bounds of PW2 in its own available sector. Choose a small fixed $h>0$. For each arm with positive opening take smooth cutoffs $\chi_i$ supported within distance $h$ of the corresponding endpoint of $[0,\pi]$ and equal to one near it. For an arm with no opening omit its cutoff term. Use
$$
      R=r e^\zeta,\qquad
      \phi=\psi+\chi_+(\psi)\phi_+(R,\theta)
                    +\chi_-(\psi)\phi_-(R,\theta).                \tag{IW.4}
$$
This chart is exact in real variables at any retained wall. It uses **no** graph data of an arm whose neighborhood has been removed. Near $\psi=\pi/4$ it is the ordinary polar chart. We will keep $\zeta=i\tau$ with $|\tau|$ bounded by a fixed target less than (IW.1). For (IW.3) the target is instead less than both values in (IW.3), and the observation is at $\psi=0$ with that wall always retained.

We give details for the increasing positive $\tau$ direction. The construction for $-\tau$ is identical with the reversed derivative. Take $h$ so small relative to the fixed strict margins that the following choices are possible. At an endpoint with no meridian opening cut away length $2h+\tau$. At an endpoint with finite positive opening $\alpha_i$, take $4h<\alpha_i$ and cut away length
$$
                      \max(0,\tau-\alpha_i+3h).
$$
At an endpoint with infinite opening cut away nothing. Let $J(\tau)$ be the resulting interval of $\psi$. In particular a term of (IW.4) is entirely absent on this interval by time $\alpha_i-2h$ when that limit is relevant. The observation $\psi=\pi/4$ stays a fixed positive distance inside all these intervals by (IW.1), or in (IW.3) the entire positive endpoint is retained with a fixed neighborhood. Every remaining coefficient can be evaluated with a common positive complex $\tau$ margin using the initial strict hypotheses, after reducing $r$. These choices involve only the fixed interval of times being proved.

Use exactly the angular scale $d_r$ of PW2, shrinking the constant factor if necessary. In these charts the derivative and coefficient bounds of PW2–PW3 hold uniformly on the moving intervals. Indeed near a wall those proofs only use the scaled bounds for the angular correction and its fixed $\psi$ derivatives. Multiplication by the fixed cutoffs changes only constants. Away from their supports the correction is zero. No holomorphy of the $\psi$ cutoffs is needed: the high derivatives in the energy proof are only in $\tau$ and $\theta$. The metric has principal part $\partial_{\log R}^2+\partial_\phi^2+R^2\rho^{-2}\partial_\theta^2$ after the same radial weight as in PW. In particular (PW.5) holds with the same symmetric first-order matrix $A$ and bounds (PW.6). At stationary interval endpoints we have the same homogeneous Dirichlet condition as in PW.

## IW3. Starting and continuing on the moving interval

First obtain the initial disk in $\zeta$ in the scaled energy of PW2. If there is a cut at time zero, use the slightly larger interval with each such initial cut reduced from $2h$ to $h$. In the radial change of variables of PW2 multiply its $\zeta$ cutoff by a further fixed smooth factor in $\psi$, zero near such artificial endpoints and one on $J(0)$. This leaves all nonhomogeneous endpoint data unchanged, while the actual retained wall traces are zero. The small complex change is a uniformly small perturbation of the same coercive form in $(\partial_\zeta,\partial_\psi,r\partial_\theta)$, with constants allowed to depend on $h$. In the retained zone it gives precisely the analytic starting estimate of PW2 on $J(0)$.

In the strong version we check the angular strip on the real annulus before this step. Use the local energy proof by angular translation of PW2 on an entire short real collar, with the following modification at an arm without radial analyticity. Within distance $h$ of that endpoint add to the ordinary polar map in **Cartesian meridian coordinates** just the displacement
$$
                         (0,\chi(\psi)H_i(R,\theta))
$$
with a fixed cutoff equal to one at that endpoint. This evaluates the real graph at a fixed real signed parameter $R$ or $-R$. It gives the exact endpoint and is a small scaled first-derivative perturbation of ordinary polar coordinates, since $H_i=O(R^2)$, $\partial_R H_i=O(R)$ also on smaller angular strips by the assumed bounded derivatives and zero first jet. Angular derivatives of the order needed here follow by Cauchy. This full chart agrees with (IW.4) where the latter will be used. In particular no implicit polar inversion at complex angles is being demanded from an arm that is only smooth radially. For small real radii the full collar chart is a diffeomorphism onto a wall collar: it is a uniformly small Lipschitz perturbation of identity in the real Cartesian half-disk, including across zero, and maps the ends to the two boundary arcs exactly. Its pullback with angular change $\theta\mapsto\theta+\lambda\chi_0(R)$, full in the core and zero near the outer end, is holomorphic in a fixed small $\lambda$ disk as a form in the polar energy. The zero traces and Poincaré estimate in $\psi$ for this interval of length $\pi$ give the same local angular inverse and Fourier strip as in PW2. Then perform the radial step on the smaller annulus described above. The negative radial argument never needs to be made complex at the auxiliary end with zero opening. In the weak version the initial bounds of PW3 use the real energy alone with the negative exponential Fourier weight.

Now use the vector $U$, tangential derivatives $\partial_\tau,D=d_r\partial_\theta$, and norms of PW3 on $J(\tau)$. The identities in that chapter are equations on the real $\psi$ interval for analytic germs in the scaled variables. At a stationary end the leading energy flux is zero. At a moving end, for each Fourier coefficient vector $v$ of a differentiated $U$, the integration by parts and derivative of the integration limits together contribute to the derivative of its squared norm a term
$$
                      \pm v^* A v-|v|^2\le0,                     \tag{IW.5}
$$
since $A$ has operator norm one. The sign is set by the end, with the same inequality on the reversed path. No boundary values are prescribed at a moving endpoint. The remaining terms of (PW.5) involve no unestimated $\psi$ derivatives, and (PW.6) has the same small bound on the interval. The differential inequalities (PW.7) therefore hold without change for the current norms, on each of the finitely many smooth parts of the schedule. They hold at a zero norm by the upper derivative argument of PW3 on nested intervals. The traces for (IW.5) are given by first $\psi$ regularity as in PW3: the equation gives the derivative of the second component and the identities give the other three. The estimates extend by continuity across the changes of speed.

For clarity the continuation by Taylor comparison in PW3 still works with these norms. At a center time the estimate for every $\partial_\tau^j D^k U$ gives a uniform positive Taylor radius on its **current** interval, also through one derivative in $\psi$ by (PW.5) and the identities of the vector. Coefficient estimates at that time hold on a common fixed time disk for this interval. Indeed if a cutoff has been removed, it is identically zero on the interval and all later intervals; otherwise there is the chosen complex margin for its graph. Thus the Taylor extension at that center provides a weaker local radius for the solution on the current interval, which can be restricted to all immediately following smaller intervals. The differential identities hold there by local holomorphy, and at a wall still retained the Dirichlet property follows in the same way. A uniform radius from the majorants on the successive intervals is justified exactly by the positive-part generating function in PW3, since the scalar inequalities are still (PW.7). It excludes any earlier stopping time by taking a Taylor center just before it. This proves continuation to the target with at most polynomial costs in $1/r$ for the vector and its fixed scaled derivatives. Point evaluation in $\psi$ and the real-coordinate first derivatives now use the trace and coefficient estimates of PW4 on an interval of length bounded below.

For the observation $\psi=\pi/4$ the real radial variable is $\sqrt2\,t$, with no angular correction there. At the positive endpoint the wall parameter is recovered by $R=(s^2+H_+(s,\theta)^2)^{1/2}=s(1+O(s^2))$ on its continued germ. In the strong version substitute this analytic change after reducing sector and strip margins. Fixed Cartesian gradients and wall values follow from the vector and chart. This proves (IW.3). The vertical rectangles about nearby real radii in the cover glue by identity just as in PW4. This also proves the observation statement, including the positive sign of the exponential loss in the weak version.

## IW4. Zeros and real Taylor costs

For the zero condition apply the argument of PW6 with $\alpha$ replaced by $\Gamma$. In the weak version use each angular Fourier coefficient, which has a polynomial bound for fixed frequency, and in the strong version use the individual angles. A power times the composed observation under $w\mapsto w^{1/\lambda}$ is bounded on a short right half-disk. Zeros as in the statement force identity by (PD.6). Use Fourier uniqueness or angular analyticity and then the real-to-complex conclusion of PI5.

For completeness write $A_N^{\rm r}$ for (PI.4) using **only** real arguments, uniformly over centers when stipulated. Suppose (IW.2) holds with some $\pi/(2\Gamma)<\lambda<1$. Along an infinite sequence $\log(e+N)L_N\le N^{1/\lambda-1}$. For fixed $\eta>0$ and $n=\lfloor N/K\rfloor$ with a sufficiently large fixed $K$, the real estimate of RP2 gives
$$
               A_n^{\rm r}\le C N^\eta \log(e+N)L_N .
$$
Indeed use the real finite-difference interpolation (RP.6) only, with no complex argument, which gives (RP.5) for real inputs. The extra square there costs at most $N^{\eta m}$ up to a fixed exponential factor for all $m$ above a fixed threshold on this sequence, and fixed smaller orders use smoothness. This also works when the complex width in IW1 does not contain a half-plane.

PI2 used only the real inputs for its comparison on the real box. Applying it with $n,A_n^{\rm r}$ gives the exponentially small observation, up to polynomial factors, on
$$
             c_8/(n A_n^{\rm r})<t<2c_8/(n A_n^{\rm r})
$$
for a fixed sufficiently small $c_8$. Every required fixed angular derivative at the center has the same conclusion with its own smaller exponential rate by interpolation as in PI2. Indeed the comparison on a larger half-box and the bounds on fixed higher derivatives there hold for $V-S_n$, and all derivatives of the mirror observation for $S_n$ are zero. In the all-center case take the zeroth angular derivative and the uniform constants from compactness of the smooth collar. Polynomial losses are absorbed by the exponential since $A_n^{\rm r}$ is polynomially bounded on this sequence.

Choose $\lambda'$ strictly between $\pi/(2\Gamma)$ and $\lambda$, taking $\eta$ sufficiently small that $(1/\lambda+\eta)\lambda'<1$. Then $n(n A_n^{\rm r})^{-\lambda'}\to\infty$. Apply (PW.11) to each fixed frequency or each fixed angular derivative, using $w\mapsto w^{1/\lambda'}$ and multiplying by a sufficiently large power to make it bounded. The real interval just obtained has images in the $w$ variable of radii comparable to $(n A_n^{\rm r})^{-\lambda'}$ with fixed ratio of endpoints. Thus all these functions vanish identically on a common real interval. The conclusion again follows from PI5. Finally the example with exponent $p$ gives $L_N\le C N^{\max(0,p-1)}$, for which one can choose such a $\lambda$. This proves Theorem IW.
