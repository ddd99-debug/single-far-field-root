# Polynomial loss for the actual exterior problem with a vanishing neck

HM author proof for gate.md. Unit frequency, fixed large ball enclosing all geometries with spare room, $a\downarrow0$. All estimates are for the single physical domain $G_{A_a}$. This proof requires no equality or approximate equality of mirror data.

## 1. Result and geometry used

For zero Dirichlet values, outgoing end and volume right side $f$ supported in a fixed large ball, there exist $C,P$ independent of $a,f$ such that
$$
          \|u\|_{H^1(G_{A_a}\cap B_{\rm big})}
                         \le C a^{-P}\|f\|_{L^2},\qquad
                (\Delta+1)u=f .                                \tag{P1}
$$
The fixed truncation can be enlarged or reduced, leaving a free external annulus beyond the housing and the support. The right sides are auxiliary tests. No such source is used in the matching experiment.

Here are the geometric facts from (G5) and throat-geometry.md used in the proof.

* At fixed scale the two limit fluids are the exterior of the tangent sphere $D$ and a smooth bounded connected chamber $C$ tangent at 0 from above. Their boundaries are null sets and the open regions converge on compact subsets away from them, as do the missing regions. There is a uniform wall gap off the contact for this example. At intermediate scales $s\to0$, $a/s\to0$, the two limit fluids are the full open half-spaces. On closed tangential annuli avoiding the origin the flat limit plane is approached by genuine zero sheets. Indeed on $r\sim s$ their physical heights are $O(a+s^2)$, with the material between them. No lower bound on that thickness is needed for the limiting zero trace.
* At scale $a$ the limit is connected with boundary of measure zero. In coordinates now scaled by $a$, the outer lower face outside the inner seam is the graph
$$
 x=F_*(r)=\sigma_* e^{-\sigma_* L_*}+L_*,
 \quad \sigma_*=(r^2-1)/2,\quad
 L_*=\exp[-1/(e^{\sigma_*}-1)] .
$$
The signed lower wall and the window of throat-geometry.md continue into the neck as there. Its circular passage connects the lower exterior to the region above the expanded lip, which is the upper half-space above height 12 off the neck. The vertical axis is a free path. Outside a large ball the lower part is a subgraph with $F_*-1$ and every fixed derivative $O(e^{-c r^2})$. The convergence is smooth on compact wall charts and the fluids converge on compact subsets. These statements follow by substituting $u=a u'$ for the horizontal coordinates. Here and below a variable $u$ in a field equation denotes a solution, not the horizontal coordinates.

* In the region $La\le |X|\le r_0$ for $L$ large fixed and $r_0$ sufficiently small fixed, the lower exterior has only the outer face as boundary there. On each scaled annulus that face has bounded smooth graph charts, and differs from the analytic graph
$$
       x=f_a(u)=[b(1-\sqrt{1-|u|^2/b^2})+a](1+a z/(100b))
$$
by at most $C a e^{-c(|X|/a)^2}$. Indeed $|X|\asymp r$ on this wall there. The factors in (G5) give the stated exponential, with polynomial losses absorbed by decreasing $c$ at every fixed derivative order in the scaled charts. This assertion concerns the lower exterior, not possible distinct parts of the fluid on the far side of this wall.
* Uniform local boundary charts for the entire physical wall exist on balls of radius $c_0a$ after scaling by that radius, with bounded derivatives at each fixed order, and a polynomial number of such charts suffices. This follows on the fixed scaled neck by compact smooth convergence, on intermediate annuli by the preceding bounds and the two-sided gap of at least $c_1 a$ in the explicit construction, and on the remaining compact parts by smooth convergence. Here take $c_0$ small enough to see only one wall in a chart. The same assertions hold for the specified triaxial chamber.

## 2. A finite expansion at a smooth reference boundary

We give details of the reduction used twice below. Take the exterior of the smooth completed body $D_a$ from gate.md. Let its outgoing Dirichlet Green function be $G_a(X,Y)$, with $-(\Delta_Y+1)G_a=\delta_X$. With normal towards the exterior the Poisson kernel is $\partial_{\nu_Y}G_a$. We use the following consequences of local elliptic regularity.

For sources $Y$ on or just outside the boundary near the bottom point $P_a=(a,0,0)$, and observations $X$ off a fixed neighborhood of zero, the kernels on separated sets are uniformly smooth in $Y$ to the boundary, including fixed smooth derivatives in $X$ on compact subsets up to the wall. The same holds for their FF4 limit. They converge in all these topologies to the sphere kernels. To justify this, a smooth pullback in a fixed large ball with the exact outgoing DtN gives continuous inverses on the zero-trace energy space by invertibility at the limit and a small operator perturbation. Evaluation in a separated set can be obtained by interior or boundary elliptic estimates, using the homogeneous local equation there.
 For instance use $L^2$ volume tests in one set to bound arbitrary evaluation derivatives in the other, giving $L^2$ bounds for the corresponding kernel rows. Apply elliptic estimates on the first set to these rows by reciprocity, shrinking both sets a little. Convergence follows by compactness and the convergence against tests. The far limit uses the outgoing representation on an intervening sphere. For nonzero smooth Dirichlet data use a smooth lifting. These arguments use only uniform smooth charts of $D_a$.

A source integral over $|Y|\le C\sqrt a$ with a density or distribution of cost $\le C a^{-P}$ against a fixed $C^s$ norm therefore has, to **any** error $O(a^N)$ in any of the indicated separated norms, an expansion in finitely many derivatives at $P_a$ of the Poisson kernel. This holds also for boundary data acting on that kernel. For volume data Taylor-expand $G_a$ in boundary normal coordinates of $Y$. Its boundary value is zero. The Helmholtz equation differentiated successively in the normal coordinate expresses all derivatives of order through $j$ at $P_a$ in tangential derivatives up to order $j-1$ of the normal derivative there. In the boundary-data case use ordinary tangential Taylor expansion. The $C^s$ Taylor errors are $O(a^{(j+1-s)/2})$, using a small neighborhood a fixed multiple of the source scale. A smooth cutoff around the support to localize the error retains this bound by the derivative estimates on scale $\sqrt a$. All coordinate changes are uniformly smooth. Choose $j$ large compared to $P,N,s$. The assertion applies also when a polynomial cost estimate was obtained by acting on products with cutoff derivatives. In that case include the fixed derivative losses and powers of $a^{-1}$ in the budget.

The full list of distinct tangential derivatives of the Poisson kernel through any fixed order at $P_a$ has a uniformly injective far-field map: the Euclidean norm of the coefficient vector is bounded by a constant times the $L^2(S^2)$ norm of the resulting far field. At $a=0$ this follows by Rellich and the spherical expansion with the prescribed point distribution as boundary trace. Indeed each harmonic coefficient propagates by $h_l^{(1)}(r)/h_l^{(1)}(b)$ in centered coordinates, so the zero solution requires zero distribution. Derivatives of a point mass in a regular chart are independent. Convergence of the finite list and positive definiteness of its limiting Gram matrix give the uniform assertion.

## 3. Hypothetical loss beyond every power

It is enough to prove (P1) with the volume $L^2$ norm on the left. A cutoff energy estimate with the zero wall condition then gives the gradient estimate inside the truncation, and the outgoing annulus representation extends it up to the truncating sphere, using a spare free annulus. If there were no polynomial bound, choose a sequence with
$$
        \|u\|_{L^2}=1,\qquad \|f\|_2=o(a^n)\quad
                       \text{for every fixed }n .
$$
Here and below such a quantity is called negligible. Extend by zero through the true wall. Caccioppoli and the free annulus bound give uniform energy. The imaginary flux on the truncating sphere gives a negligible $L^2$ far-field norm by the outgoing Green identity, since the flux is bounded by $\|f\|_2$.

In fact the $H^1$ norm of $u$ in the **outer** fluid at any fixed positive distance from 0 is negligible, with the norm confined to the fixed housing and surrounding free annuli. To see this, multiply by a smooth cutoff vanishing on $B_{3\sqrt a}$ and equal to one off $B_{4\sqrt a}$, and use the Dirichlet Green representation on the completed exterior. Its volume right side is the cutoff times $f$, plus a commutator supported in the indicated transition annulus with polynomial $L^2$ cost. The first solution is negligible in $H^2$ and far norm by the uniform smooth estimates on the completed exterior. For the second use §2 to any given order, also for the far norm. The coefficients at that order are themselves $O(a^N)$ by uniform injectivity since the far field is negligible up to the Taylor error. This gives the assertion, and also local supremum bounds of the same size by $H^2$ estimates. It uses no quantitative inversion of general far fields. The representation always uses the part of the solution on the outer side of the wall.

The zero extensions now converge strongly in volume along a subsequence to a nonzero eigenfunction of the limiting chamber, zero elsewhere. Indeed use compact embedding on the housing, interior testing on the chamber, and the negligible outer solution. The zero trace follows by $H^1$ and the smooth limiting wall off the single point, hence almost everywhere. The norm is one. The finite Taylor order at zero follows from the smooth Dirichlet boundary argument in rim-moments.md §5 (also by analytic boundary regularity for the limiting ball).

## 4. Propagating down to the actual neck

Let $H(r)=r^{-3}\int_{B_r}|u|^2$, with zero extension. Take $m$ the Taylor order just found and $K=2^{2m+1}$. For $L_0$ sufficiently large, $r_0$ sufficiently small and the sequence index sufficiently large, on $L_0a\le r\le r_0$ the following implication holds:
$$
 H(2r)\le K H(r),\quad H(r)\ge r^{2m+2}
             \quad\Longrightarrow\quad H(r)\le K H(r/2).         \tag{P2}
$$
Otherwise take violations with $r\to0$ and $a/r\to0$. Scale by $r$ and divide by $\sqrt{H(r)}$. The rescaled right side has norm bounded by $r^{1/2}\|f\|_2/\sqrt{H(r)}$ on the double ball, negligible by the second premise. By the energy estimate we have strong $L^2$ compactness on smaller balls and weak $H^1$ compactness. The limits are harmonic in the two open halves, with zero trace on the dividing plane. The trace assertion follows on compact plane annuli by the one-dimensional inequality from the nearby vanishing sheets of §1 and the rescaled energy bound. The omitted point does not affect the trace. Odd reflection of each half gives a harmonic function on the ball. Thus the limiting squared average at radius $s$ is a sum of $c_l s^{2l}$ with $c_l\ge0$, by harmonic orthogonality. It is one at radius one, at most $K$ at two by monotone passage and at most $1/K$ at one half. Cauchy–Schwarz forces a single degree and $K=2^{2l}$, impossible.

The Taylor order and strong volume convergence permit starting (P2) at a fixed small radius: the limiting ratio tends to $2^{2m}$ and the limiting average divided by $r^{2m+2}$ tends to infinity. The lower condition persists at each halving. Stop at $s_a\in[L_0a,2L_0a)$ and let $A_a^*=\sqrt{H(s_a)}$. This is bounded below by a fixed power of $a$. Write
$$
         w_a(X)=u(a X)/A_a^* .
$$
The scaled right sides are negligible in $L^2$ even up to the full rescaled truncation. The squared volume norms of $w_a$ on balls $B_s$, for fixed $s\ge 2L_0$ and also up to a small fixed physical radius divided by $a$, have polynomial bounds in $s$ from the dyadic iteration, with constants independent of $a$.
 Energy compactness on fixed balls gives a subsequential harmonic limit $w$ on the **connected** scaled opening domain, with zero wall values. It is nonzero since $\int_{B_{s_a/a}}|w_a|^2=(s_a/a)^3$. This also follows with moving radii after passing to a limit of $s_a/a$ and using strong compactness. On lower exterior annuli the local $H^2$ estimates at the true wall give polynomial bounds in the scaled radius on the conormal $L^2$ norms, up to the same small physical radius after shrinking it. Indeed use Caccioppoli and the uniformly smooth charts on a slightly larger annulus after dilation by its radius. On fixed annuli the pullbacks converge strongly in $H^1$ after extraction, with bounded $H^2$ norm.

## 5. No hidden multipole in the lower end of this limit

First $w=O(1/|X|)$ in its lower end. In physical coordinates between $La$ for some fixed large $L$ and a small fixed radius $r_1$, use the true outer fluid only and compare the real and imaginary parts of $u/A_a^*$ with both signs. The sup on the inner sphere is bounded by the scaled $H^2$ estimate, the sup on the outer one is negligible by §3. The exterior wall data are zero there. The volume right side is negligible, so first subtract its outgoing free convolution after truncating to the annulus. The latter has negligible sup by local $L^2$ integrability of the fundamental solution. The comparison function
$$
       C L a\cos |X|/|X|+o(1)\sin |X|/|X|
$$
in physical coordinates bounds both signs by the maximum principle on the small ball using the positive solution $\sin |X|/|X|$. Take the scaled limit to obtain the decay.

For every homogeneous harmonic polynomial $P_j$ of degree $j\ge1$ odd across the plane of its first variable, we claim
$$
 \left|\int_{\{|X|=S\}\cap\text{lower end}}
       (P_j(X-e_x)\partial_R w-w\partial_R P_j(X-e_x))\,dS_X
 \right|\le C_j e^{-c_j S^2},\qquad S\gg1,                      \tag{P3}
$$
where $\partial_R$ is the radial derivative about zero. The argument tests across the entire lower annulus. Choose a physical analytic Helmholtz solution $P_{j,a}$ near zero, zero on the graph $x=f_a(u)$ and with graph $x$ derivative $\partial_x P_j(0,u)$ there. It exists on a ball independent of small $a$ by analytic Cauchy existence with analytic parameter $a$, since the graph is noncharacteristic uniformly. The leading term at $(a,0,0)$ has degree $j$ and tends to $P_j$ in coordinates centered there. Indeed flatten the graph and recover the Taylor coefficients recursively by the equation. All lower orders vanish, and the principal constant-coefficient equation at the center tends to the flat Laplace equation with the stated Cauchy data.

The scaled tests $a^{-j}P_{j,a}(aX)$ tend smoothly to $P_j(X-e_x)$ on compact sets and have polynomial bounds in $|X|$ through first order up to radius $r_j/a$ for a sufficiently small fixed $r_j>0$. On the actual wall of the lower annulus they are bounded by
$$
             C_j (1+|X|)^j e^{-c |X|^2}
$$
by Taylor's theorem from the analytic reference graph and the first derivative bound. Use the bilinear Green identity between the scaled radii $S$ and $r_j/a$, decreasing $r_j$ again to lie inside the range of the bounds in §4. At the outer sphere §3 gives negligible terms even after the fixed polynomial losses. Conormal traces there follow by the $H^2$ bound on an annular neighborhood in the physical coordinates. The scaled source also contributes negligibly. In the wall integral use the polynomial conormal bounds from §4 and sum the preceding exponential over dyadic annuli. Only the stated error in (P3) remains. Passage on fixed spheres follows by local trace compactness after smooth pullback (the intersections are transverse at large $S$), or first by integration in $S$ on small fixed intervals and continuity of the limiting flux. One may choose a different small physical ball for each fixed $j$; the same limit $w$ is being tested.

Now invert the lower end in a unit sphere about $e_x$, with the three-dimensional harmonic Kelvin factor. The transformed function is bounded by the decay just proved, harmonic on one side of a wall which is smooth and flat relative to its tangent plane to every order at zero. Indeed the exponential graph error and its derivatives remain flat after inversion and reparametrization. The transformed function has zero trace off zero. A point cutoff followed by Caccioppoli gives finite energy through zero: the squared-gradient cutoff cost in a ball of radius $\eta$ is $O(\eta)$ by boundedness. Thus the zero boundary value holds in trace sense and smooth boundary regularity applies. If nonzero, a first nonzero homogeneous Taylor polynomial $P$ exists by the harmonic boundary argument of rim-moments.md §5. It is harmonic of degree $j\ge1$, zero on the tangent plane and hence odd there by reflection. Undoing inversion gives
$$
         w(X)=|X-e_x|^{-2j-1} P(X-e_x)+O(|X|^{-j-2})
$$
with differentiated error. Use $\bar P$ in (P3). The left integral before absolute value tends to $-(2j+1)\int_{\omega_x<0}|P(\omega)|^2d\omega$, nonzero. This is impossible. Hence $w$ vanishes on its lower end. Connectedness through the scaled opening now contradicts its nonzero norm. This proves (P1).

## 6. Polynomial consequences for wall velocities of arbitrary frequency

Apply (P1) to $U$ minus the plane times a fixed cutoff equal to one near infinity and zero on the housing. This gives polynomial energy for $U$. The uniformly smooth rescaled charts of §1 and the elliptic estimates with zero Dirichlet values then give polynomial sup bounds for all fixed derivatives up to the wall including the pressure. At any fixed order this costs only a power of $1/a$ from rescaling, Sobolev embedding and the polynomial number of charts. The same estimates for the solution with smooth volume load give
$$
 \|\partial_\nu u\|_{H^s(\partial A_a)}
                \le C_s a^{-P_s}\|f\|_{H^{s+2}(G_{A_a})}.
$$
The load need not vanish on the wall. Integrating against the outgoing solution $V_h$ by the bilinear identity, the outer boundary term tends to zero by radiation. Thus (G2) implies
$$
       \left|\int_{G_{A_a}} (U+V_h) f\right|
                     \le C a^{-P'}\|f\|_{H^{s+2}(G_{A_a})}       \tag{P4}
$$
for smooth tests supported in the fixed truncation, including tests up to the wall. This uses no positive norm bound on $h$. In a fluid ball of radius $d<1$ strictly inside that truncation, the value at the center and each fixed derivative of $U+V_h$ are bounded by $C_j a^{-P'}d^{-C_j}$. For example use a smooth radial average on the half-ball, divided by its average of $\sin r/r$, and differentiate the translated test. At the free end the outgoing Green representation from a fixed sphere gives corresponding polynomial bounds on the far field and on every fixed derivative there. This completes the estimates needed in gate-tail.md and gate-transfer.md.
