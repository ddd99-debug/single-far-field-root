# Removing tangency for the narrow two-graph theorem

Author extension of [mirror-two-graphs.md](mirror-two-graphs.md) and [mirror-opening.md](mirror-opening.md). We retain just the graph hypotheses of §1 of the two-body proof and generalize the direction. In this note **the two physical fields need not be related by a spatial transformation**. The direction is still fixed before the experiment.

## 1. Statement and the revised side estimate

Keep the same coordinates $t,u$ and suppose
\[
      p=e^{ik(\delta t+d'\cdot u)},\qquad
              \delta^2+|d'|^2=1,\qquad |\delta|<1 .
\]
For every fixed $\delta_0<1$ there is a $c_0(\delta_0)>0$ such that whenever $|\delta|\le\delta_0$ and $kR<c_0(\delta_0)$ the two complete complex far fields differ. Apart from the incident direction we use exactly the hypotheses of the two-graph theorem, including the visibility of the whole complementary plane and the genuine graph subdomains. We make no extension of this assertion to the non-graph changes in §8 or §9 of the opening proof.

Use the normalization of that proof with one change. Let
\[
       \rho=kR,\qquad \epsilon=\sqrt\rho,\qquad L=\log(1/\epsilon).
\]
Thus the actual disk sits inside $r\le\rho=\epsilon^2$ in normalized lengths, and the artificial side remains at $r=\epsilon$. All the source separations used there hold with room to spare. In these units $k=1$ in the equations and the prescribed incident wave is $p=e^{i(\delta t+d'\cdot u)}$ after removing its constant phase. Assume a physical match.

Use the pair comparison and double-layer accounting of (X1)–(X4). The separated term of the modified solution is now $e^{i\delta t}$ times the decaying transverse solution with squared modified mass $1+\delta^2$. The same change applies to the nonintegrable term of the free comparison solution $F_b$, using $\mathcal H_u+\delta^2$ for its transverse problem. The other terms have the same $L^2$ bounds and introduce no new source at the interior cut. The physical traces at both axial ends arise from the **same** plane in global coordinates, with no reflection of this phase.

The normalized side jump satisfies
\[
               \|b-e^{i\delta t}\|_\infty\le C_{\delta_0} B/\sqrt L,
                  \qquad B=1+\|b\|_\infty .                       \tag{Y1}
\]
Here are all changes to the amplitude proof.

* In (V8) the plane term is $e^{i\delta t}$ times $1+O(1/L)$ uniformly in angle. Indeed its mean uses $J_0(|d'|\epsilon)$ and $M_0(\epsilon^2(1+\delta^2))=1/L+O(1/L^2)$ with the same $\lambda$. Nonconstant angular terms cost $O(\epsilon L)$ as before. The compact-source kernel is unchanged. In (V10) the new leading function is
\[
                 d_*(t)=e^{i\delta t}-e^{it}u_+(t)-e^{-it}u_-(t).
\]
The amplitude derivatives still cost $C B/L$ and the separate suprema are bounded by $C B$, since one subtracts the known new first term before using the two measurements at $t,t+\pi/2$ in that algebraic argument. These are algebraic evaluations of the expression for $b$, with no extra experimental data.
* The proof of (V15) uses only $|d_*|+|d_*'|\le C B$, so (V16) and the relative-error transfer are unchanged. The two cut comparison sets remain ordered on their respective rays. The proof of (V21) works for any positive shift $a$, with a constant $C(1+a)/L$ on the right for these two intervals, by the same estimate on the end strips and on the strip crossing zero.
* In the forward amplitude formula the incident phase in the integrand is $e^{-i(1-\delta)s}$, in the backward formula $e^{i(1+\delta)s}$. The finite differences of (V22) use $a=\pi/(1-\delta)$ and $\pi/(1+\delta)$ respectively, bounded in terms of $\delta_0$. Moving both derivatives of $n_\gamma''$ as in §9 only multiplies those exponentials by bounded constants. The resonant coefficient and the cross frequency two are unchanged. Thus the two damped integral equations still have the bounds $C_{\delta_0}B/\sqrt L$. Equation (V18) proves (Y1).

For sufficiently large $L$ this bounds $B$ absolutely. Unlike the tangential case, the real projection of the forcing need not stay positive for all $t$. We next prove the positivity required at one actual rim without assuming such a sign.

## 2. Positivity on a fixed part of a local sphere

Use the reference pair $V_{1,\pm}$ and physical pair $V_\pm$ of (X1). In both domains inside the cylinder we have
\[
       |V_\pm(t,u)-e^{i\delta t}V_{1,\pm}(t,u)|
                                             \le C_{\delta_0}/\sqrt L.
                                                                      \tag{Y2}
\]
To see this, fix $t_0$ and use $s$ for the variable. The normalized jump of $V_\pm-e^{i\delta t_0}V_{1,\pm}$ is bounded in modulus by
\[
        C_{\delta_0}(L^{-1/2}+|s-t_0|)
            \le C'_{\delta_0}L^{-1/2}(1+L(s-t_0)^2).
\]
Apply the pair comparison to all projections with upper barrier
\[
       C'_{\delta_0}L^{-1/2}
                  \big(P(r)(1+L(s-t_0)^2)+2L q(r)\big)
\]
using $q$ of (V12). The barrier is nonnegative on both graphs and cancels normally across the common seam. It dominates at large axial distances by (X1), so the negative-part test is bounded in the axial coordinate as in (V15). Evaluating at $s=t_0$ proves (Y2).

There is an absolute $c>0$ such that
\[
                V_{1,\pm}\ge c
                      \qquad(\epsilon/16\le r\le\epsilon) .       \tag{Y3}
\]
In $r>\rho$ the pair sews together on its plane, since that entire projection avoids the graphs. Compare there against a radial subsolution zero at $r=\rho$, with the same jump $\lambda/\epsilon$. Set
\[
     I(r)=\int_{\rho}^r \frac{ds}{sP(s)^2},\qquad
     C_*=\frac{\lambda I(\epsilon)}{1+\lambda I(\epsilon)} .
\]
Take the subsolution equal to $C_*P(r)I(r)/I(\epsilon)$ inside the side and $C_*P(r)$ outside. It solves the two equations by reduction of order and its jump is
$C_*(\lambda+1/I(\epsilon))/\epsilon=\lambda/\epsilon$.

Apply the cut-off comparison outside $r=\rho$ with nonnegative inner boundary data. Since $\rho=\epsilon^2$, $I(\epsilon)/L\to1$ and $I(r)/I(\epsilon)\to1$ uniformly for $r\ge\epsilon/16$ inside the side. This proves (Y3).

Choose a supporting vertical plane of the footprint, touching at $u_*\in\partial D$. Let $e$ be its outward horizontal unit normal, so $(u-u_*)\cdot e<0$ in $D$. Use local coordinates
\[
                 X=(t,u-u_*)/\epsilon,\qquad
                       y=(u-u_*)\cdot e/\epsilon .
\]
Consider the local ball $\mathcal B=\{|X|<1/2\}$, inside $r<\epsilon$ for sufficiently small $\epsilon$. The two true pieces are taken in their respective domains and joined along the common seam, still treating every other point of their overlap separately. The positive half-ball $y>0$ is an ordinary free half-ball, since its entire projection is outside $\overline D$. On the two pieces let $v$ be the real part of the indicated physical solution in these coordinates. It satisfies
\[
             \mathcal P v=0,\qquad \mathcal P=-\Delta_X-\epsilon^2 ,
\]
has zero true wall trace, and has matched values and cancelling fluxes along the seam. Equations (X1), (Y2)–(Y3) imply
\[
 \begin{split}
        v&\ge-\eta,\qquad \eta=C_{\delta_0}/\sqrt L
                                 &&\text{throughout the local ball},\\
        v&\ge c'>0              &&\text{on }|X|=1/2,\quad y\ge1/4.
 \end{split}                                                        \tag{Y4}
\]
Indeed $|\delta t|\le\epsilon$ there, and the last cap is in the region of (Y3). The lower bound by $-\eta$ alone would not prevent negative values arbitrarily close to the wall.

## 3. A local comparison from a supporting plane

We prove that for $\eta$ sufficiently small in (Y4),
\[
                       v\ge0 \qquad (|X|<1/10,\ y>0).               \tag{Y5}
\]
The constants will not use graph slopes. The possibility of two separate fluid sheets in $y<0$ matters.

To keep the local variational domains Lipschitz, if necessary take a ball radius $b$ in $(0.45,0.5)$ regular for the restrictions of the radius function to both smooth walls and their rims. Such a radius exists by Sard's theorem. At a rim this ensures that the sphere is transverse to the intersection edge as well. The estimates (Y4) hold on the corresponding cap for every such radius by the same proof. Write $\mathcal B$ for this ball below.

Take any smooth nonnegative test $F$ with compact support in the region of (Y5). Solve $\mathcal P Z=F$ with zero sphere and wall values, matching traces and cancelling derivatives along the seam. More precisely on the two local pieces use the energy space of §2 of the two-graph proof, adding zero sphere trace and scaling as above. In $y>0$ the two pieces are one ordinary domain across their common seam, so the test is counted once. Coercivity follows by extending zero-trace tests horizontally by zero through the graph and sphere on almost every horizontal slice, and using the interval Poincaré inequality with width at most one. Thus the solution exists and is nonnegative by testing with its negative part. In the free half-ball it is smooth, positive for nonzero $F$, and smooth to the open spherical cap. We assume henceforth $F\not\equiv0$.

There is a pointwise domination on **each** piece of the other half-ball:
\[
                      Z(X)\le Z(X^\#)\quad(y<0),                    \tag{Y6}
\]
where $X^\#$ is reflected in $y=0$ into the free half-ball. Indeed the reflected function is nonnegative with nonnegative forcing, while the original forcing is zero on this side. It has the same values as the original across the cutting plane, is nonnegative at the walls, is zero at the sphere and has matching traces and fluxes across the seam. Testing by the negative part of the difference gives (Y6). More precisely the trace comparison on the plane is needed only at points there with nonzero first coordinate $t/\epsilon$, almost everywhere. There the domain near the plane is free on the appropriate sheet, by $g_\pm=0$ at any footprint contact with the supporting line. The reflected function on the two pieces has finite local energy because it is pulled back at most twice. Tests vanishing on the original walls can be extended by zero through each wall to check the reflected supersolution, or one can use compact interior tests and the matching condition first and then approximate energy tests.

For clarity in the extension argument, add the two tests after extending each by zero off its own piece. The distributional first derivatives have no jump on the graphs or sphere by the zero traces, and any jumps on the open seam cancel by equality of the test traces. No identification is made in the overlap. Thus their sum is an energy test in the half-ball, with zero trace also on its cut plane for the negative-part comparison. The negative part may be extended by zero through $y=0$ inside each original piece by the zero trace there. These slice and distributional arguments require no uniform corner estimates where the cutting plane touches a wall.

Let $\mathcal A=\{0.20<|X|<0.30\}$ and let $X_0$ be the point at distance $0.25$ on the positive $y$ axis. We claim
\[
                \int_{\mathcal A} Z\le C Z(X_0),                  \tag{Y7}
\]
where the integral counts both pieces with their proper multiplicities. By reflection (Y6) it suffices to integrate in the ordinary positive half. There is an interior Harnack estimate away from the cutting plane. To control the integral all the way to the plane without a boundary regularity assumption we supply the following detail.

A nonnegative harmonic function $w$ on a unit half-ball in four dimensions satisfies
\[
       \int_{|X'|<1/3,\ X'_1>0} w(X')\,dX'
                        \le C w((1/2,0,0,0)).
\]
For a function smooth on the closure use the Poisson kernels from the unit ball Green function by odd reflection in the flat boundary. For a point $x$ on the inside and a source point $z$ on the sphere the kernel is a positive constant times
\[
        (1-|x|^2)(|x-z|^{-4}-|x^\#-z|^{-4}).
\]
For $|x|<1/3$ it is at most $C z_1$, and at the reference point it is at least $c z_1$. For $z$ on the flat disk the kernel is a positive constant times
\[
 x_1\left(|x-z|^{-4}-
                  (1-2x\cdot z+|x|^2|z|^2)^{-2}\right).
\]

At the reference point this is bounded below by $c(1-|z|^2)$. For $|z|\ge3/4$, $|x|<1/3$ it is at most $C(1-|z|^2)$, by subtracting the two denominators. For $|z|\le3/4$ its integral over the smaller half-ball in $x$ is bounded, since $x_1\le |x-z|$ and $|x-z|^{-3}$ is locally integrable. These formulas prove the stated bound by the nonnegative boundary representation. For a half-ball lying in a larger open positive half-space neighborhood up to the flat face, apply the estimate to copies moved slightly in the positive normal direction, then pass to the lower limit. This is the use needed here.

Now $e^{\epsilon w_4} Z(X)$ is harmonic in four variables in the free half of $0.15<|X|<0.40$, with $w_4$ the additional coordinate. Use a finite cover by small half-balls along the flat cut there and by interior balls elsewhere to estimate the integral on the positive half of $\mathcal A$ times a fixed small interval in $w_4$. The reference points of these estimates are in a compact interior region and are connected to $(X_0,0)$ by interior Harnack chains. The exponential factor is bounded above and below. This proves (Y7) with absolute constants.

Fix a smooth function $\psi$, zero except near the positive cap $y>1/4$ of the sphere, with boundary values in $[0,1]$ and equal to one on a smaller open cap. Keep its support outside $|X|\le0.35$. There is an absolute lower bound
\[
               -\int Z\,\mathcal P\psi
                       =\int_{\partial\mathcal B}\psi(-\partial_n Z)
                       \ge c_2 Z(X_0) .                           \tag{Y8}
\]
In fact the equality is by the ordinary Green identity since the support avoids the source and the cut. On a fixed smaller spherical cap take tangent interior balls of a common radius, staying in the free half and away from the forcing. On their concentric half-radius spheres $Z\ge c Z(X_0)$ by interior Harnack. Since $Z$ is superharmonic, comparison with the radial harmonic function on each annulus gives the uniform inward derivative bound there. The constants are uniform for $0.45<b<0.5$.

Finally let $H$ be the positive regular radial solution of $\mathcal P H=0$ normalized to one at radius $b$, multiplied by a smooth radial cut-off zero up to $0.20$ and one from $0.30$ onward. It is nonnegative and $\mathcal P H$ is bounded uniformly and supported in $\overline{\mathcal A}$. This follows explicitly from $\sin(\epsilon r)/(\epsilon r)$. In the two-piece problem use
\[
                            T=v+\eta H-c'\psi
\]
with the constants in (Y4). Its boundary data are nonnegative on the sphere and walls, since $\psi$ is supported strictly inside the free side with positive cap values of $v$ on the boundary. The function $T$ has the common seam condition. The inhomogeneous forcing is $\eta\mathcal P H-c'\mathcal P\psi$. Solve for the same forcing with zero wall and sphere traces. The difference from $T$ is nonnegative by comparison. Pairing the zero-boundary solution with $F$ uses self-adjointness on this bounded space and yields
\[
       \int Fv=\int FT
           \ge \int Z(\eta\mathcal P H-c'\mathcal P\psi)
           \ge (c'c_2-C\eta) Z(X_0).
\]
Here we used (Y7)–(Y8). For sufficiently small $\epsilon$ the coefficient is positive. Since $F$ is an arbitrary nonnegative smooth test in the inner free half-ball, this proves (Y5).

## 4. Closing the test

In the inner free half-ball the physical real projection is strictly positive by the strong minimum principle and the last pairing. An ordinary ball there tangent at the origin gives a strictly positive derivative into the free half-space by Hopf's lemma. At the touching point the direction is horizontal. But the true shared horizontal gradient is zero by the two continued graph traces and the sign argument of §5 of [mirror-two-graphs.md](mirror-two-graphs.md), independent of the inclination of the incident plane. This contradiction proves the assertion.

The restriction $|\delta|\le\delta_0<1$ has a precise role. At normal incidence one of the axial incident frequencies in the amplitude equations becomes resonant and its finite shift diverges. No estimate uniform as $|\delta|\uparrow1$ has been proved here. Likewise an unrestricted projected footprint is not handled. This is an exclusion of a class of genuine two-body experiments, not a resolution of general CB.

## 5. All directions with an additional depth bound

For completeness there is a shorter estimate which is uniform even through normal incidence but requires a restriction on the two portions removed from the assigned halves. With $\rho=kR$, in **original** units let
\[
          H_* = k\max(0,\sup g_+,-\inf g_-).
\]
For absolute sufficiently small constants $\rho_0,c_3>0$ and **every** $|\delta|\le1$, the same exclusion holds if
\[
               \rho<\rho_0,\qquad
                    \log(2+H_*)\le c_3\log(1/\rho).
\]
The opposite two hidden depths are unrestricted. Indeed (X1)–(X4), (V8)–(V10) with the revised plane term, and the strip pressure bound (V5) are uniform in $\delta$. The projected pressure outside the central cut-off is supported in $|s|\le H_*$. Summing the harmonic weight of its unit intervals gives
\[
 \|b-e^{i\delta t}\|_\infty\le
      C B\left(L^{-1/2}+\log(2+H_*)/L\right),\qquad
                         L=\tfrac12\log(1/\rho).
\]
No division by an incident frequency occurs here. Take $c_3$ small and then $\rho_0$ small to bound $B$ absolutely. The proof of (Y2) now uses the same polynomial barrier with the parenthesized quantity in place of $L^{-1/2}$. It still dominates the linear error in $s-t_0$ since the new quantity is at least $L^{-1/2}$. This yields (Y4) with $\eta$ as small as required by (Y7)–(Y8). The contradiction follows without using the finite-shift estimate. This assertion and §1 differ precisely in whether the two assigned depths are controlled.

