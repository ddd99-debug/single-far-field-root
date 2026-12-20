# A noncircular analytic mirror rim without angular symmetry

HM author extension of mirror-turn-phase.md. This is another actual geometry for the **real derivative** test. The circular first-equation proof of rim-wave.md is not assumed to hold after this change. We keep the same signed-distance normal graph in the transverse tube but replace the circle by a noncircular analytic curve. The full angular operator then couples the modes. We give the characteristic construction for that operator explicitly.

## 1. Geometry and physical statement

Take a simple closed real analytic curve $\Gamma(\phi)$ in the mirror plane, parametrized by arclength with period its length. Let $\nu$ be the planar normal towards the exterior of the curve, $\nu'=\kappa\Gamma'$, and take the real tube variables
$$
                   X=y e_y+\Gamma(\phi)+t\nu(\phi),\qquad y=-x,
                   \qquad h(t,\phi)=1+\kappa(\phi)t .
$$
Here $e_y$ points in the signed mirror direction. The physical mirror takes $y$ to $-y$. Consider legal bodies with local fluid $y>f_*(t,\phi)$ and $f_*=-t+O(t^2)$, for which:

* The only local overlap with the reflected fluid is the gap for $t>0$ and is in $E$. Every generator $y>0,\ t=0$ lies in the connected own fluid. The incident wave is the prescribed plane parallel to the mirror, of coefficient one.
* On $t>0$ use the exact signed graph (J4), (J10) of the winding calculation, with the **same scalar** $S(t)=C-\sqrt{1-(a+t)^2}$ and same exponential powers. In those formulas replace $y_{\rm cart}$ by $(a+t)\sin\theta(\phi)$ and $z_{\rm cart}$ by $(a+t)\cos\theta(\phi)$, where $\theta$ is a real analytic increasing angular parameter, increasing by $2\pi$ per period with nonzero derivative. These replacements define the graph only, not the direction or phase of the physical incident wave. The factor $a=\sqrt{1-C^2}$ is now a fixed scalar independent of the varying curvature radius. Use small fixed $\delta\ne0$ in the phase of (J10). On $t<0$ the unchanged negative graph of (W5) in these same parameters suffices. More generally that side may have any smooth flat departure from $-t-t^2/(2a)$ with uniform angular analytic strip bounds through every fixed derivative.

Then (J1) forces $W=0,\lambda=0$ for every smooth field in that statement. Consequently no nontrivial affine combination of the projected observation and the full derivative with real normal velocity can vanish identically. For the unit affine problem the all-budget bounds (K1) still hold with constants at this fixed new body. The conclusion concerns the mirror, without an assumption of $J$ symmetry or simultaneous half-turn matching.

Here is a direct realization. Take the finite body (J10) and an arbitrarily small noncircular real analytic radial deformation of the outer circle, for instance the polar radius
$$
                         a+\tau(\cos(2\theta)+\sin(3\theta))
$$
with real $\tau\ne0$ sufficiently small. It is simple, smooth, analytic and not a circle. For the last assertion a circle in polar radius $R(\theta)$ would satisfy $R^2-2R\,p\cdot(\cos\theta,\sin\theta)+c=0$ for fixed $p,c$, impossible at angular frequency six. Write the new curve by arclength and let $\theta(\phi)$ be the original polar angle of its position vector. In the real mirror plane map
$$
           (a+t)(\sin\theta,\cos\theta)
                          \longmapsto \Gamma(\phi)+t\nu(\phi)
$$
in a narrow fixed tube of the original circle. The parametrization conventions for $\Gamma$ use the displayed sine and cosine order. Multiply the displacement by a smooth cutoff in $t$, equal to one on a smaller tube and zero outside a slightly larger one. Take this transition real analytic on each open transition interval and flat at its two endpoints, for example using the usual quotient of one-sided real exponentials. For small $\tau$ this is a global smooth planar diffeomorphism by smallness in $C^1$. Extend it keeping $x$ fixed. It commutes with the mirror. Its support in the transverse variables can be kept away from both the hidden contour and the fold. Thus the material and own fluid retain legality, the two rims are transverse with right angle on the new outer curve, both hidden halves are unchanged, the common exterior is connected outside the hidden component, and the required free generators persist. The wave for this new geometry is solved in Euclidean coordinates. A pullback of the old wave by this nonisometric map would not solve the physical problem.

There is no infinitesimal rigid rotation tangent to a wall patch. To check the altered analytic pieces, tangency on a nonempty open subset of either side of the new rim would continue by analyticity to that component and yield formal tangency along the rim to
$$
                 x=F(t)=t+t^2/(2a),\qquad u=\Gamma+t\nu.
$$
The model is analytic, so the identity holds in a full model collar. In coordinates $(x,u)$ any infinitesimal Euclidean motion has the form
$$
             (\lambda+w\cdot u,\ b-xw+\omega J_2 u)
$$
where $J_2$ is a planar quarter turn. Pair with $(1,-F'\nu)$ and take the cubic term in $t$. It forces $w\cdot\nu=0$ around the closed curve, hence $w=0$. The coefficient of $t$ then gives $\nu\cdot(b+\omega J_2\Gamma)=0$, impossible for a nonzero planar rigid motion on a noncircular simple closed curve. Indeed a nonzero constant translation cannot preserve a bounded curve, and a rotation through all angles would make the curve a circle. This leaves $\lambda=0$. On an analytic transition interval tangency would propagate up to the unmodified endpoint, giving formal tangency to its original analytic graph by flatness of the cutoff there, hence tangency on that graph, already excluded for (J10). The other patches are unmodified. The angular asymmetry on the unaltered outer part of the original body remains present.


## 2. A characteristic decomposition retaining the angular coupling

For $w=\sqrt h\,U$ use $z=y-it,\ b=y+it$. Direct conjugation of the Laplacian in the tube, whose volume density is $h$, gives
$$
    4w_{zb}=-P((b-z)/(2i))w,\qquad
    P(t)=K^2+\frac{\kappa^2}{4h^2}
        +h^{-1/2}\partial_\phi\big(h^{-1}\partial_\phi(h^{-1/2}\,\cdot\,)\big).
                                                                    \tag{J15}
$$
In particular $P(0)=\partial_\phi^2+K^2+\kappa^2/4$. The physical field in the real sector $D$ of §1 of turn-transfer.md again has a common angular analytic strip with each fixed derivative bounded on a smaller one and smooth jets at zero. The same scaled tangential translation and Cauchy argument applies: the real analytic tubular metric and its derivatives are uniformly bounded on a fixed complex neighborhood, and the angularly dependent graph translates by a flat amount for angular shifts. The uniform complex $t$ disks about small positive $t$ follow from the explicit exponentials exactly as in §3 of mirror-turn-union.md. The pressure makes no use of a continuation of the shape control in the angle. For details of the scaled radius and tip subtraction, use §1 of mirror-turn-check.md with this additional fixed analytic metric. The formal leading homogeneous transverse polynomial is still harmonic for the Euclidean $(y,t)$ metric.

The individual angular Fourier equations no longer decouple. We prove the characteristic split on $D\times\bar D$ directly, where $\bar D$ denotes the reflected sector in the conjugate variable. Write
$$
                    P_*(s,v)=\tfrac14 P((v-s)/(2i)).
$$
All angular functions below use periodic holomorphic strips of positive width with the sup norm. Between a given strip and a smaller one with total loss $\Delta$ a product of $n$ operators $P_*(s_j,v_j)$ at small complex arguments has norm at most $(C n^2/\Delta^2)^n$ by equal Cauchy shrinks, including their analytic coefficients. We use a finite number of fixed strip shrinks and choose the sector radius $l$ sufficiently small.

Use the operator-valued Riemann function with **right composition**
$$
        \Psi_{sv}(s,v;z)=-\Psi(s,v;z)P_*(s,v),\qquad
                  \Psi(z,v;z)=\Psi(s,0;z)=\operatorname{Id}.         \tag{J16}
$$
Its construction is by iterating the double integral from $s=z$, $v=0$. For $|s|,|v|,|z|\le 2l$ the ordered volumes bound the $n$th term by
$$
                  (C n^2/\Delta^2)^n\frac{(C l^2)^n}{(n!)^2}.
$$
This gives a convergent series of bounded operators between the two strips, holomorphic in all three scalar variables. Differentiation on smaller disks and composition with $P_*$ after an extra angular shrink justify (J16). At each finite order the product acts on its input angular function. No integration by parts or commutation of angular factors through the variable coefficients is used.

On the physical slice $v=\bar s$ the angular-function-valued form
$$
                    \Psi(s,v;z) w_s\,ds+\Psi_v(s,v;z) w\,dv
$$
is closed by (J15)–(J16). Indeed the two cross derivatives are both $\Psi_v w_s-\Psi P_* w$. The integral from zero to $(z,\bar z)$ on that real slice defines a holomorphic function $D_+(z)$ in the sector, since the endpoint term from differentiation in $\bar z$ is $\Psi_v(z,\bar z;z)w=0$. Smoothness to the tip justifies starting at zero by a limit with bounded first derivatives. The same construction with the two characteristic variables interchanged gives $D_-(b)$ on $\bar D$, solving the right-composition Riemann problem with axes $v=b$ and $s=0$. Both are zero at zero since the wall trace there is zero. Their expansions to every fixed order up to the tip follow by expanding the radial integral of the true smooth data with the holomorphic operator coefficients.

Here is a verification that these two functions really reconstruct the actual solution. This avoids an inverse estimate that would have been mode-dependent in a Fourier proof. Solve
$$
   \mathcal W(z,b)=D_+(z)+D_-(b)
          -\int_0^z\int_0^b P_*(s,v)\mathcal W(s,v)\,dv\,ds          \tag{J17}
$$
on the product of sectors by the same two ordered factorials. It is holomorphic there with bounded angular values on a smaller strip and has the specified continuous axis values. To compare with the real solution, fix an angle $\psi$ in the transverse sector (distinct from $\phi$ along the rim), put $\lambda=\exp(i\psi)$ and use the two-real-variable square
$$
                   z=\lambda r,\qquad b=\bar\lambda q,
                           \qquad 0\le r,q\le l .
$$
Let $w_d(r)$ be the true value on its real diagonal and $h_d(r)$ the true $w_z$ there. Construct on the square
$$
 \begin{split}
     H_\psi(r,q)&=h_d(r)+\bar\lambda\int_q^r
          P_*(\lambda r,\bar\lambda v)
           \left(w_d(v)+\lambda\int_v^r H_\psi(a,v)\,da\right)dv,\\
     W_\psi(r,q)&= w_d(q)+\lambda\int_q^r H_\psi(a,q)\,da .
 \end{split}                                                         \tag{J18}
$$
These are not imposed data on the other side of a physical wall. They solve a real parameter equation starting on the actual diagonal. On either triangle $q\le r$ or $q\ge r$ each iteration inserts two ordered variables between the preceding endpoints, giving $|r-q|^{2n}/(2n)!$. Thus the series converges on a smaller angular strip. The equations give $\partial_r W_\psi=\lambda H_\psi$ and $(W_\psi)_{rq}=-P_* W_\psi$ by differentiation of the outer integral in $q$. They give continuous first derivatives and mixed derivative by these formulas and the smooth diagonal data. The derivative in $q$ on the diagonal agrees with $\bar\lambda w_b$ by differentiation of $w_d$ and the known $\partial_r W_\psi$.

Apply the closed form of (J16) now to $W_\psi$ on this real square, with $ds=\lambda\,dr$, $dv=\bar\lambda\,dq$. The integral from the origin along the diagonal is exactly the one defining $D_+$ by the matched value and derivative there. Replacing the diagonal path by the two sides, first $q=0$ then $r$ fixed at the endpoint, gives $W_\psi(r,0)$ since $\Psi=\operatorname{Id}$ on $v=0$, $\Psi_v=0$ on $s=z$ and $w_d(0)=0$. The swapped form gives $W_\psi(0,q)=D_-(\bar\lambda q)$. The square and the restriction of (J17) therefore have identical data on both axes. Their difference satisfies the double integral with zero source, whose iterates tend to zero by the same factorial estimates. Hence they agree on the square, proving agreement with the actual solution on the real slice for every $\psi$. This proves the characteristic decomposition without discarding any angular order.

The incoming datum is $G=D_+'$. Its polynomial jets are the incoming restriction of the formal transverse series. One can either expand the closed form order by order or use (J18), whose double integral raises transverse order by two on small squares. In particular a first real transverse harmonic of degree $j+1$ gives the same $\gamma_j z^j q(\phi)$ in $G$ as in turn.md. For the latter conclusion the leading term of $w_z$ on the real slice is already a pure function of $z$ by harmonicity.


## 3. Continuing the comparison and closing the real derivative test

Use (T7) with $P$ of (J15), with derivatives still at fixed free variables and applied to the entire angular expression. The Cauchy strip estimate just used for products remains valid with the moving endpoints by the ordered length proof of turn-transfer.md §2. The scalar exponential inverse has not changed: in (J11)–(J13) one has
$$
           D(t,\phi)=\exp(i\delta(a+t)\sin\theta(\phi)),\qquad
                         \Lambda(\phi)=i\delta a\sin\theta(\phi).
$$
All estimates there use a common small complex angular strip, available for the fixed curve and angular parametrization. The reference $b$ and the three segments in (J6) are the same.

For the Green representation of the comparison at a fixed real angle the imaginary displacement still has two Cartesian components in the orthonormal frame $e_y,\nu(\phi)$ of the normal plane. The projected singular disk is still $(\Im t,-\Im y)s$, $-1\le s\le1$. The real signed distance to the curve changes by its linear part in the $\nu$ component plus $O((|y|+|t|)^2)$ by the smooth compact tube. Thus (J3) and the strict margins of (J8) apply without alteration. The same union is legitimate by the local gap hypothesis and equality in $E$. In (J2) the scalar factor is now $\sqrt{1+\kappa(\phi)t}$, identical for the two representations and analytic on this path.

Consequently the three rows in (T5) with the last one replaced by (J14) hold, with $P$ of (J15). The small-length and shift estimates are unchanged since $P(t)$ is an analytic angular operator of order two with bounded coefficients on the required strips. In the logarithmic commutator the new potential $\kappa^2/4$ drops at $t=0$, where the second derivative still has coefficient one and there is no first derivative term since $h(0,\phi)=1$. The leading equation is
$$
                  [q,q_{\phi\phi}]+2(j+1)\Lambda'(\phi)[q,q_\phi]=0 .
$$
The imaginary part forces $[q,q_\phi]=0$ first on an open interval and then everywhere by analyticity. The unchanged middle-row argument of turn.md gives the same contradiction if the generator value is nonzero on a dense open set.

If that value vanishes identically in a short generator interval at every angle, continue along the free rays to infinity. Again $\lambda=0$ by the nondecaying plane. For the remaining outgoing field use the same convergent expansion $e^{iKy} y^{-1}\sum_{n\ge0}y^{-n} w_n(u)$ on a fixed transverse disk now containing the planar curve and its interior. A first nonzero coefficient would be harmonic on that disk with zero values on $\Gamma$. It is zero on the bounded region enclosed by the simple curve by Dirichlet uniqueness and hence throughout the disk by continuation. This gives the same contradiction, proving the full affine derivative assertion.

## 4. Quantitative dependence

For the fixed geometry above the proof of (K1) in mirror-turn-price.md has the following precise replacements.

* In (K2) use $H_{\log(v/y)}-H_\Lambda+\Lambda H_1$ for the second argument of $E_2$. The real-linear alternatives giving (K3) use the new angular equation of §3 in their last case. At a fixed generator the plane is still independent of $y$ and nonzero, so the Laurent residue proof of (K4) is unchanged, with $\sqrt h=1$ on the generator.
* The real estimates use the same open overlap, comparability of the two linear wall margins to distance on smaller cones and compactness of the analytic tube. The real derivatives of the scaled chart coefficients remain bounded by the metric in §2. Angular disk sizes and physical radius are equivalent up to the fixed smooth metric bounds. The cutoff commutator and moving singular disks therefore retain the bounds in (K5)–(K7).
* In the arc disks of relative radius $c(\theta_{\rm lift}-\psi)$, where $\theta_{\rm lift}=3\arctan(40^{-1/3})$ denotes the constant of (J5), the perturbation from $D(t,\phi)-1$ times $L$ is $O(|\delta|N^{-6})$ and its first derivative $O(|\delta|N^{-2})$. These are smaller than the relevant inverse radius and derivative bounds. In the relative $h$ disks the ratio argument (J11)–(J12) applies uniformly after decreasing the disk factor: $h+(-1+i)d_N$ and $h+(-1-i)d_N$ stay bounded below by $c'(|h|+|d_N|)$ in modulus. Fix the relative radius first, then take $|\delta|$ sufficiently small. The actual inverse variation costs $O(|d_N|)$ on one such disk and the same strip variation bound as in §2 of mirror-turn-phase.md on the full path. Therefore $O(\log N)$ steps still suffice.
* On the late interval the logarithmic correction $\rho+\Lambda$ in (J11) is $O(\epsilon_N+|d_N|/\eta_*)$ up to an exponentially small term by its divided equation, uniformly on the angular strip. The substitution from $h$ to the real variable adds $O(\epsilon_N/\eta_*)$ in the logarithm. After multiplication by $d_N$ these errors are all $O(N^{-4-1/3})$. Thus (K8) uses $d_N((\log y-\Lambda)E_1+E_2)$ with the same remainder. The three-order inversion is unchanged since $\Lambda$ is independent of $N$.

This verifies the quantitative lower bounds of (K1) for the stated new physical body. These curve arguments do not require a spectral restriction, and they do not purport to verify the negative-room equation (5) on this changed noncircular rim. The obstruction is to the true affine observation directly.

