# A physical screen, the two impedance maps and the full outer pressure

HM author proof. Coordinates $X=(x,u)=(x,y,z)$, wavenumber 1, $p=e^{iz}$, $M X=(-x,u)$. The pressure is the normal derivative of the total field. We use the finite paired geometry in geometry.md, or a deformation retaining the same decomposition. The full walls are smooth. $E$ is the unbounded common fluid, $H$ the bounded one, $O=\mathbb R^3\setminus\bar E$, $Q=O\cap G_A$. The connected bounded Lipschitz pieces $Q_\pm$ meet through the disk $I$. Their open Dirichlet faces are respectively $\Gamma_+$, and $\Gamma_-\cup\Sigma$. $\Sigma$ is the whole exposed B face, not its intersection with an illumination cap. The boundary of $Q$ near $\bar I$ is the smooth A wall. The edges are smooth curves, the angles in $(0,2\pi)$ bounded away from either endpoint, and $\operatorname{dist}(\bar I,\bar\Sigma)>0$. We take complex $L^2$ pairings linear in the first argument.

## Weak and strong traces

On either chamber put $V=\{v\in H^1:v=0\text{ on the Dirichlet faces}\}$ with the inherited norm. For $a\in L^2(I)$ solve
$$
 \int(\nabla w\cdot\nabla\bar v-w\bar v)-i\int_I w\bar v=\int_I a\bar v \qquad(v\in V).
$$
Adding twice the volume mass makes the form coercive in real part. Volume compactness gives Fredholm index zero. The homogeneous imaginary part forces the $I$ trace to vanish, hence also its normal derivative by the equation. Zero extension across a smaller open subdisk is a weak Helmholtz solution. Analyticity and connectedness give zero. The same argument works with $+i$ or an additional $L^2$ volume load. Thus these inverses are bounded without any closed-chamber spectral condition. The trace on $I$ belongs to the space obtained by restricting $H^{1/2}$ traces which vanish on the rest of the boundary. No arbitrary discontinuous step across the rim has been prescribed. The weak outward derivative there is $a+iw$.

Here and below the following elementary Dirichlet estimate suffices. On a bounded Lipschitz domain $D$, for $u\in H^1_0(D)$ with $\Delta u\in L^2$, the whole weak normal derivative belongs to $L^2(\partial D)$ with bound $C_D(\|u\|_{H^1}+\|\Delta u\|_2)$. For clarity, exhaust by smooth inner domains with uniformly Lipschitz boundary graphs. To make these, smooth the signed distance positive inward at scale $\epsilon$, and cut at level $2\epsilon$ with mollifier supported at radius $\epsilon$. Near a smaller boundary chart the signed distance has derivative at least $c>0$ in the chart's upward direction a.e. Indeed at differentiability points its gradient is the inward direction perpendicular to a touching ball at a nearest boundary point. A cone above every graph point of slope larger than the Lipschitz bound is interior and its negative exterior, giving that bound by comparison with the ball tangent plane. This works on either side. The smoothed level sets are regular graphs with uniform slope on the smaller charts. An exhaustion in the sense of eventually containing every compact subset suffices.

A fixed smooth vector field $b$ built by a partition of unity from the chart outward directions has $b\cdot\nu\ge c'>0$ on every such approximant. Solve Poisson with the restricted load $\Delta u$ and zero boundary values there. The zero extensions converge strongly in $H^1$ by the Dirichlet energy projection and density of interior test functions. For the approximating $u_j$ integrate the divergence of
$$
 2\Re[(b\cdot\nabla\bar u_j)\nabla u_j]-b|\nabla u_j|^2.
$$
The flux is $(b\cdot\nu)|\partial_\nu u_j|^2$. The interior integral is bounded by $C(\|\nabla u_j\|_2^2+\|\nabla u_j\|_2\|\Delta u\|_2)$ by cancellation of the second derivatives. Smooth loads followed by an $L^2$ limit give the same estimate. For any fixed smooth ambient test the limsup of its squared boundary norm is bounded by a fixed constant times its squared norm on $\partial D$ by graph convergence and bounded slopes. Green's formula and the volume limit therefore give the claimed estimate by $L^2$ duality. In particular there is no edge measure. Local versions follow by cutoff. This proof also applies to a bounded truncation at a distant sphere.

The unique outgoing exterior Dirichlet total $Z=U_O[p]$ is taken in $H^1_{\rm loc}$ up to the wall. We recall the direct argument. On a truncating sphere use the exterior outgoing Dirichlet-to-Neumann operator, diagonal in spherical harmonics of degree $l$ with entries $h_l^{(1)\prime}(R)/h_l^{(1)}(R)$. The Wronskian makes the imaginary part strictly positive and the fixed-argument expansion gives $-(l+1)/R+O(1)$ as $l\to\infty$ (also from the finite spherical Hankel sum or recurrence). Thus the weak form with the negative sphere operator differs from a coercive form by compact mass and trace terms. The load on the sphere is $\partial_r p-\mathrm{DtN}\,p$. Uniqueness follows by the imaginary part and continuation, so existence and boundedness follow by Fredholm. Using the Dirichlet estimate on cutoffs gives
$$
 \beta=\partial_n Z|_\Sigma\in Y=L^2(\Sigma),\qquad
 T:L^2(I)\longrightarrow Y,\quad Ta=\partial_n w_-|_\Sigma,
$$
where $n$ points from $Q_-$ to $E$ for **both** fields. The bound for $T$ holds also with volume loads included in the input norm. For the homogeneous equation this map is compact. Bounded sequences have subsequences Cauchy in volume $L^2$. A cutoff away from $I$ and the usual energy test of the differences give strong $H^1$ convergence near $\bar\Sigma$. A further cutoff and the displayed Dirichlet estimate give $L^2$ convergence of the derivatives. On inner compact patches one has all smooth estimates by local elliptic regularity. These are distinct from estimates through the edge.

## Scattering at the common disk

Write $C a=a+2iw|_I$. Since $\int_I\partial_\nu w\bar w$ is real, $\|Ca\|_2=\|a\|_2$. Solving with the opposite sign realizes every output. Green's formula without conjugation gives $\int_I b\,Ca=\int_I a\,Cb$ by cancellation of the symmetric volume form. This proves unitarity and bilinear reciprocity for both maps.

The outward normals on $I$ are $+e_x$ for the minus chamber and $-e_x$ for the plus chamber. Give them inputs $a,-C_-a$. If $C_+ C_-a=a$, the positive-chamber output is $-a$. Both traces are $(C_-a-a)/(2i)$ and both derivatives in direction $+e_x$ are $(C_-a+a)/2$. Hence the pair glues to a member of $H^1_0(Q)$ solving $(\Delta+1)w=0$. Indeed the trace jump vanishes, all compact interior tests have cancelling weak boundary terms and the outer trace vanishes a.e. Conversely any such mode restricts to these two problems. Near $\bar I$ it is smooth up to the genuine smooth A wall, so the input is in $L^2$. No assumption that a near eigenvalue of $C_+ C_-$ comes from a mode is involved. In fact the product is identity plus compact by trace compactness.

If also $Ta=\beta$, glue $Z$ in $E$ to $w$ in $Q$. On the only internal open face $\Sigma$ both values vanish and the same-direction derivatives match. A test compactly supported in $G_A$ misses the exposed rim, which lies on $\partial A$. The glued field is locally $H^1$ up to $\partial A$ by zero extension of each zero-trace piece. The whole true trace is zero and the incident and outgoing parts are those of $Z$. Thus this is $U_A$. Reflection gives $U_B=U_A\circ M$. The symmetry of $O,p$ makes $Z$ even, so the FF4 columns agree. This makes no identification in $H$. Conversely equality gives equality in $E$ by Rellich and continuation. The common field is zero on the whole Lipschitz envelope in trace and hence is $Z$. Restricting $U_A$ to $Q$ gives exactly the mode above, with $Ta=\beta$ by the interior equation at $\Sigma$.

The two actual quadratures are independent on every own-fluid open set. Any real dependence continues to infinity, where a nonzero real projection of $e^{iz}$ cannot decay. If $JA=A$, all maps on the corresponding components commute with $J$ and uniqueness forces the genuine mode and its input to be $J$-even. In $H$ a common real member of the two quadrature spans has zero trace on both real wall pieces, hence belongs to the Dirichlet eigenspace there. If this eigenspace is zero, the four quadratures are independent, even **without** equality in $E$. This is the particular argument behind R1426. On $C_o$ equality forces $\nabla U_A=0$ because its gradient there is normal to both transverse surfaces by the exposed traces. Equivalently evenness forces the normal $x$ derivative to vanish, with nonzero $x$ component of the wall normal. At $C_i$ the two pressures are related by reflection, but equality in $E$ gives no second zero trace near the inner circle. On the disk, $U_A-U_B$ automatically has zero value and its derivative is $2\partial_x U_A$. If this derivative vanishes on an open subdisk, equality follows in $H$ by Cauchy uniqueness, requiring two independent real Dirichlet modes there. Otherwise this derivative is nonzero almost everywhere by interior analyticity. The same statement for individual quadratures requires only one mode.

As a cross-check of R252, set $e_A=w$, $e_B=w\circ M$, let $\rho$ on the two exposed faces be the chamber outward derivatives and let $q_j$ on the entire wall of $j$ equal $\rho$ on its exposed face and the **negative** chamber outward derivative of $e_j$ on its hidden face. With $S$ the outgoing single layer of kernel $e^{i|X|}/(4\pi|X|)$, Green's formula on the zero extensions gives
$$
 (\Delta+1)\tilde e_j=q_j\,dS_{\partial j}-\rho\,dS_{\partial O},
 \qquad \tilde e_j=S_{\partial O}\rho-S_{\partial j}q_j.
$$
There is exact cancellation on the exposed $j$ face. The two complete-wall equations are satisfied when $Ta=\beta$, since $S_{\partial O}\rho=p$ in $O$ by the zero extension of $Z$. Conversely that interior equation gives $p-S_{\partial j}q_j=0$ in $j$, the correct true solution outside and equality in $E$. Neither the layer calculation nor independently assigned chamber jumps from R274 justify adding a source on $I$.

## The range and its full dual

Cauchy uniqueness on one open subpatch of $\Sigma$ gives injectivity of $T$. Its adjoint on $\psi$ smooth and compactly supported in the open face is $-v|_I$, where $v$ solves the same homogeneous equation in $Q_-$ with value $\psi$ on $\Sigma$, zero on $\Gamma_-$ and $(\partial_{\nu_-}+i)v=0$ on $I$. Lift the compact data first. In Green's identity the terms are $\langle Ta,\psi\rangle+\langle a,v|_I\rangle=0$. The bounded adjoint is obtained by continuity for general $\psi$.

The range is dense in the whole $Y$. For a putative annihilator $\psi\in Y$, solve the same negative chamber problem with zero input on $I$ and $(\Delta+1)w=F\in L^2(Q_-)$. The functional $F\mapsto\langle\partial_n w,\psi\rangle_\Sigma$ is bounded by the cutoff estimate above, so is represented by some $v\in L^2(Q_-)$. By annihilation the representation holds even for arbitrary $L^2$ input on $I$. Test with smooth functions supported in the interior, then with restrictions of smooth ambient functions supported in a ball crossing just the interior of $I$, using their actual loads and inputs. Thus $v$ solves Helmholtz and so does its zero extension through that subdisk. It is identically zero. Testing now with smooth local functions zero on $\Sigma$ and arbitrary compact normal derivative there gives $\psi=0$. All the arguments restrict to $J$-even spaces by averaging.

In particular the orthonormal singular systems $Tu_j=s_j v_j$ are complete on both sides, with $s_j>0$ tending to zero. The infimum input norm for exact transfer, infinite if impossible, equals
$$
 \left(\sum_j|\langle\beta,v_j\rangle|^2/s_j^2\right)^{1/2}
 =\sup_{\psi\ne0}\frac{|\langle\beta,\psi\rangle|}{\|T^*\psi\|}.
$$
Use finite combinations proportional to the coefficients divided by $s_j^2$ for the lower bound, and Cauchy–Schwarz for the upper bound. With $M_0<\infty$, compactness (or weak compactness and convexity) gives a closest point $Ta_0$ of the image ball. For nonzero distance $D$, put $\psi=(\beta-Ta_0)/D$. The projection inequality says $a_0$ maximizes $\Re\langle a,T^*\psi\rangle$ on the ball. Hence
$$
 D=\max_{\|\psi\|\le1}\{\Re\langle\beta,\psi\rangle-M_0\|T^*\psi\|\}.
$$
The reverse inequality is immediate, as is the formula for zero distance. For a constructive test when $D>0$, compute
$$
 a_0=(T^*T+\alpha)^{-1}T^*\beta,\qquad
 \sum_j s_j^2\,|\langle\beta,v_j\rangle|^2/(s_j^2+\alpha)^2=M_0^2
$$
for $M_0>0$. The equation is strictly decreasing with a unique positive root when the unconstrained cost is greater than $M_0$, including infinite cost. The normal equation and the ball constraint give the projection property by expansion. This calculation alone never decides the range for the physical $\beta$. The quantitative tests in the companion papers use the actual incident wave before invoking this dual formula.
