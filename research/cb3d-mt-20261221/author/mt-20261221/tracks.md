# What one exposed side alone must pay

The result concerns arbitrary pairs with an exposed crossing. It does not require mirror symmetry, star-shapedness, a genuine seam of fixed shape, or any two-sided remainder estimate. First we state a one-dimensional fact with the precise normalization for the application. We use only the ordinary disk Jensen inequality, elementary harmonic representations and the subharmonic maximum principle.

## 1. A real-axis cost for a half-plane function

Let $F$ be nonzero and holomorphic on $\Re z>0$, bounded by one. Its zeros $\zeta$ with multiplicity have
$$
               \sum_\zeta\frac{\Re\zeta}{1+|\zeta|^2}<\infty,
$$
and there is a finite constant $b_F\ge0$ such that
$$
 \lim_{R\to\infty}\int_1^2
     \left|\frac{-\log|F(Rx)|}{R}-b_F x\right|\,dx=0.          \tag{P1}
$$
We recall the proof, including control of zeros on the segment itself. Map the disk by $z=x_*(1+\xi)/(1-\xi)$ with $x_*>0$ a nonzero reading point. Jensen's inequality gives disk summability of $1-|\xi_\zeta|$, equivalent to the stated sum. The Green terms
$$
             G(z,\zeta)=\log\left|\frac{z+\bar\zeta}{z-\zeta}\right|
$$
have increasing partial sums dominated by $-\log|F|$, by division by finite disk Blaschke products and the maximum principle. Away from zeros they sum locally normally as harmonic functions by positivity and Harnack, or by the summability. Subtraction removes the logarithmic singularities at the zeros. The remainder is positive harmonic (possibly zero) and is a disk Poisson integral of a finite positive measure: use the positive boundary values on circles increasing to the boundary with uniformly bounded total mass by the mean value formula, take a weak limit and apply the Poisson formula. Its atom at $\xi=1$ contributes $b_F\Re z$. At $z=Rx$ the remaining Poisson kernels divided by $R$ are bounded uniformly for $1\le x\le2$ and converge to zero at each other boundary point. Dominated convergence applies.

For each zero one has, for $R\ge 1$,
$$
        R^{-1}\int_1^2 G(Rx,\zeta)\,dx
                  \le C\,\frac{\Re\zeta}{R^2+|\zeta|^2}.
$$
After scaling to $a=\zeta/R$, use $G(x,a)=\tfrac12\log(1+4x\Re a/|x-a|^2)$ when $|a|$ is outside $[1/2,4]$, or when $\Re a<1/2$. In the remaining compact range the integrable logarithmic singularity is uniform by translation along the real line. This proves the bound and then (P1) by summation and dominated convergence. In particular the real-axis cost has a limit, not merely a limsup. The assertion is an integral one and allows isolated arbitrarily deep drops.

## 2. The true geometry and the trajectories

Fix an exposed transverse crossing $P$ of two legal bodies $A,B$. Use coordinates at $P$ with orthonormal vectors $(e_a,e_u,e_s)$ where $e_a$ is the normal to $A$ into its fluid and $e_s$ is tangent to the intersection. Choose $e_u$ so that the unit normal to $B$ into the fluid is
$$
         \nu_B=\cos\beta\, e_a+\sin\beta\,e_u,\qquad 0<\beta<\pi .
$$
Let $e=\sin\beta\,e_a-\cos\beta\,e_u$ be the unit direction tangent to $B$ pointing into the fluid of $A$. Put $\Pi=\operatorname{span}(e,e_s)$ through $P$. Graph $B$ over it by the height $h(t,s)$ in direction $\nu_B$ at $P+t e+s e_s$. Let $h_0(t,s)$ be any fixed real analytic comparison graph with the same value and first derivatives at zero as $h$. It may be the zero graph. Set
$$
        \alpha=\frac{\pi}{2\arcsin(\sin\beta)},\qquad
        X(t,s)=P+t e+s e_s+h_0(t,s)\nu_B .
$$
Take any real analytic function $s_0(t)=O(t^2)$, fixed $l\ge2$ integral, and any fixed bounded closed real interval $I$ of positive length. We use
$$
             s_\lambda(t)=s_0(t)+\lambda t^l,\qquad\lambda\in I .
$$
For small positive $t$ both $X(t,s_\lambda(t))$ and the corresponding actual $B$ wall point are in $G_A$. The latter is on the boundary of the unbounded common exterior $E$ locally. Indeed the two signed defining functions of the walls and a seam coordinate are a nonsingular smooth coordinate system. The common positive quadrant in a small coordinate box is connected and meets $E$ since $P\in\partial E$. Only this quadrant is used in bringing in the measured data.

For any fixed real projection $V=\Re(\eta U_A)$, let
$$
             f_\lambda(t)=V(X(t,s_\lambda(t))).
$$
There are constants $D_0,p,C>0$, with $p$ integral, such that
$$
 F_\lambda(z)=C^{-1}(1+z)^{-p}f_\lambda((D_0+z^{1/\alpha})^{-1})
                                                        \tag{P2}
$$
is bounded by one and holomorphic on $\Re z>0$ uniformly for all $\lambda\in I$. We prove this with the exact half-angle even when $\beta=\pi/2$. Represent $V$ by Green's formula on a small box in its own exterior using the real fundamental kernel $\cos(k|X-Y|)/(4\pi|X-Y|)$. The data on its faces are bounded. The arguments below use the kernel's analytic continuation, never the real part of a holomorphic function at a complex point.

Write $\tau=1/(D_0+z^{1/\alpha})=x+iy$, $\psi=\pi/(2\alpha)$ and $\delta=|\tau|$. The physical trajectory extends to $P+\tau e+O(\delta^2)$ in complex Euclidean coordinates, with a uniform constant independent of $D_0$. We have $x>D_0\delta^2$ and, when $\psi<\pi/2$, $|y|<\tan\psi\,(x-D_0\delta^2)$. For a real source $Y$ with $|Y-P|\le 6\delta$ on the actual $A$ wall, the real part of the observation point lies above its tangent plane, relative to that source, by at least
$$
                      x\sin\psi-C_1\delta^2.
$$
Here the plane used is the fixed plane tangent at $P$ and $\sin\psi=\sin\beta$. We verify a lower bound for the complex squared distance $Q$ formed with the bilinear scalar product. Let $\xi$ be the real displacement from the source and $v$ the imaginary part of the observation point. If $|y|\le c_1\delta$ for sufficiently small $c_1>0$, then $|\xi|>|v|+c_2\delta$ and $\Re Q\ge c_3\delta^2$. Otherwise $|v|\ge c_1\delta/2$ and the unit vector $v/|v|$ is within $O(\delta)$ of $\pm e$. If $|\xi\cdot v/|v||\ge\delta^2$, then $|\Im Q|\ge c_1\delta^3$. In the remaining case $\xi\cdot e=O(\delta^2)$, and hence
$$
                 x\sin\psi\le |\xi|\cos\psi+C_2\delta^2.
$$
For $\psi=\pi/2$ this is impossible for $D_0$ sufficiently large. For $\psi<\pi/2$ it gives $|\xi|>|v|+c_4\delta^2$ by choosing $D_0$ large, so $\Re Q\ge c_5\delta^3$. Farther sources, including the artificial faces, have $\Re Q>c|Y-P|^2$ after reducing the radius. In all cases $Q$ avoids the nonpositive real cut. The principal square root and the Green kernels and their first source derivatives are thus holomorphic with at most a fixed power loss in $\delta^{-1}$. This proves (P2).

## 3. A common rate and its possible exceptions

The family (P2) is jointly holomorphic also for $\lambda$ in a complex disk containing $I$. Indeed the bounded disk changes only the constant of the complex $O(\delta^2)$ in the preceding proof. We may enlarge $D_0,p,C$. Suppose $V$ is not identically zero on the comparison sheet on the fluid side. In a small box its fluid part is connected, since $e$ is transverse to the $A$ wall. Evaluation at a suitable single $t_*>0$ shows that only finitely many parameters on $I$ can give identically zero $F_\lambda$. In detail, the family of real curves fills an open part by its nonzero Jacobian for $t>0$. The real analytic function cannot vanish on this open part. The holomorphic function of $\lambda$ at a nonzero sample then has finitely many zeros on the compact interval.

For the other parameters the constants $b_{F_\lambda}$ of (P1) have a common infimum $b$, and for every $\delta>0$ only finitely many can be $\ge b+\delta$. In particular all but countably many are equal to $b$. Here are details that also justify the finiteness assertion for a very thin exceptional set. The harmonic representation in §1 gives $|F_\lambda(z)|\le\exp(-b_{F_\lambda}\Re z)$. For fixed $c>0$ define
$$
  H_\lambda(v)=\frac{1}{2\pi}
     \int_{\mathbb R} e^{(c+iy)v}\frac{F_\lambda(c+iy)}{(1+c+iy)^2}\,dy .
$$
It is continuous in real $v$, holomorphic in the parameter, and independent of $c$ by contour displacement on a fixed strip. Sending $c\to\infty$ gives $H_\lambda(v)=0$ for $v<b_{F_\lambda}$, also for all $v$ if $F_\lambda$ is identically zero. If infinitely many parameters in $I$ have rate $\ge b+\delta$, holomorphy makes this identity true for every $\lambda$ for every $v<b+\delta$. But $|H_\lambda(v)|\le C'e^v$ from $c=1$, and Fourier inversion for $c>1$ gives, for real $R>1$,
$$
       \frac{F_\lambda(R)}{(1+R)^2}
                      =\int_{b+\delta}^\infty e^{-Rv}H_\lambda(v)\,dv .
$$
Indeed the Fourier transform and its inverse are both integrable on the line $c=R$, with the inverse equal to $e^{-Rv}H_\lambda(v)$. This would force rate at least $b+\delta$ by (P1) for every nonzero function, contradicting the infimum. This proof uses the entire complex disk of parameters, not just a set of estimates for unrelated lines.

## 4. Transfer to the wall itself

Suppose the actual far fields agree. With $T_R(x)=(D_0+(Rx)^{1/\alpha})^{-1}$ define
$$
          d_\lambda(t)=h(t,s_\lambda(t))-h_0(t,s_\lambda(t)).
$$
There is the following alternative.

* The actual $B$ wall agrees with the comparison on its whole exposed side locally at $P$.
* Except for finitely many $\lambda\in I$, the positive zeros of $d_\lambda$ for small $t$ are isolated, and
$$
                 \sum_{t:\ d_\lambda(t)=0} t^\alpha<\infty .
                                                               \tag{P3}
$$
For those same parameters there are finite constants $b_\lambda\ge0$ for which
$$
 \lim_{R\to\infty}\int_1^2
   \left|\frac{-\log |d_\lambda(T_R(x))|}{R}-b_\lambda x\right|dx=0.
                                                               \tag{P4}
$$
The constants are equal to a single $b$ except for at most countably many, with only finitely many exceeding $b$ by any prescribed positive amount. Moreover for every nonexceptional parameter of (P3) we have a pointwise bound
$$
             |d_\lambda(t)|\le C_\lambda t^{-N_\lambda}
                \exp[-b_\lambda(1/t-D_0)^\alpha] .              \tag{P5}
$$
The second case includes $b=0$.

To prove this, the physical real totals $V_A=V,V_B$ agree on $E$ by Rellich and continuation. Equality gives full equal jets at $P$ by smoothness up to their own walls. On the exposed $B$ wall, $V_A$ is defined across it and vanishes. The common actual derivative in direction $\nu_B$ on the exposed part has a nonflat Taylor series at $P$ in the $B$ chart. Otherwise $V_B$ would have zero Cauchy jets, hence full zero jet by its equation in a graph chart, contrary to boundary finite order (cost2-normal §3). The derivative in direction $\nu_B$ differs from the actual conormal there by a smooth nonvanishing factor. The real total is nonzero by the incident field and decay.

For small positive $t$ the segment between the two graph heights is in $G_A$. Taylor's formula on it gives
$$
   f_\lambda(t)=-d_\lambda(t)\,Q_\lambda(t),\qquad
   Q_\lambda(t)=\int_0^1\partial_{\nu_B}V_A
     (P+t e+s_\lambda(t)e_s+(h-\sigma d_\lambda)\nu_B)\,d\sigma ,
                                                               \tag{P6}
$$
where the height $h$ is evaluated on the trajectory. We must account for possible high tangency in this average. If $h-h_0$ is flat, the average has the same formal series in $(t,s)$ as the actual $\nu_B$ derivative; use a smooth extension for jets only. In particular this series is nonzero. A nonzero formal series in $(t,s)$ gives a nonzero first coefficient polynomial after substitution $s=s_0(t)+\lambda t^l$. Indeed translation by $s_0$ is invertible formally, and distinct monomials after the translation have distinct pairs of powers of $t,\lambda$. Thus outside a finite set $Q_\lambda(t)$ is bounded above and below in modulus by constants times a fixed power of $t$, sufficiently near zero. If $h-h_0$ is not flat, the same substitution gives directly such two-sided bounds on $d_\lambda$ outside a finite set. In that case (P3)–(P5) hold with zero rates without any estimate on $Q_\lambda$.

In the flat case, if $V$ is nonzero as a function on the comparison sheet, apply §§1–3 and (P6). Real positive zeros with $z=(1/t-D_0)^\alpha$ pay weight comparable to $t^\alpha$. Polynomial normalizations and factors of two-sided polynomial size change the logarithms by only $O_\lambda(1+\log R)$ on $[1,2]$. This proves (P3)–(P5).

If $V$ is identically zero there and the difference is flat, (P6) and the nonflat average give literal coincidence on an open set. Indeed the bounds on $Q_\lambda$ apply uniformly on a nonempty compact subinterval avoiding the roots of the leading polynomial, by Taylor's theorem with one sufficiently high fixed truncation. To see the full local statement, both sheets are inside $G_A$ for $t>\max(T_1(s),T_2(s))$, where the two smooth threshold functions describe their intersections with the $A$ graph by transversality. This is connected in a small box with both thresholds strictly between its ends. Coincidence on a neighborhood is open and closed there. At a limit of such neighborhoods the graph difference is flat and $V$ is analytic across both, zero on both. Divide $V$ in the comparison surface coordinates by the signed height from it. If the two sheets differ arbitrarily close, the resulting smooth quotient evaluated on the actual sheet vanishes on open sets accumulating at the point. Its Taylor series along the analytic comparison sheet must therefore be zero. The quotient is analytic, giving zero Cauchy data for $V$ there, impossible. Thus the surfaces agree on the entire overlap. At each fixed $s$ their thresholds agree as well by continuity and transversality. This proves the alternative.

## 5. The orthogonal case with the plane as comparison

For $\beta=\pi/2,\ h_0=0$, case one is impossible. This assertion does not require any flatness bound on the $A$ wall. A zero sheet of $V$ on $\Pi$ would imply by analytic Cauchy uniqueness
$$
                V=-V\circ R_\Pi
$$
on a local open fluid comparison, where $R_\Pi$ is plane reflection. The local common fluid near $P$ is the region above the maximum of two smooth tangent graphs, so this equality holds on a comparison component accumulating at $P$. Its one-sided jets agree. Both wall graphs divide the common nonzero formal solution jet since it restricts to zero on each graph. If the graphs differ as formal series, both factors divide their product into the jet: divide out one graph factor and substitute the other, using that the formal series ring in two variables is an integral domain. This would make the first nonzero homogeneous harmonic term divisible by the square of the common linear factor, impossible by the Laplace Cauchy recurrence on a plane. The graphs have the same full jet. The propagation and incident-wave argument of cost2-normal §§4–5 now give a contradiction even if the initial comparison component is bounded.

Consequently the alternative with (P3)–(P5) is compulsory on the **exposed side alone** of any orthogonal match. A single fixed real projection suffices for the argument. For example:
* If for infinitely many parameters the exposed graph changes sign or has zeros along its parabolic trajectories on disjoint intervals carrying divergent sums of the smaller endpoint to the first power, equality is impossible.
* Decay faster than $\exp(-C/t)$ for every $C$ on those trajectories is impossible. Even bounded oscillations in the normalized logarithmic decay rate that destroy (P4) are forbidden.
* In any family of trajectories as above two different positive-length intervals of different exponential rates are impossible, even if each trajectory separately obeys an exponential lower envelope in the integrated sense. No two-sided estimate on $h$, an open planar wall piece, or prior lower bound on the pressure is being assumed.

These tests concern the geometry of one side of a proposed match. They do not assert that a general nonmatched physical field must have many successful sampling intervals.
