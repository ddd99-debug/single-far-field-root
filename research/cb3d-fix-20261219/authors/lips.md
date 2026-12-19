# Physical comparison at fixed positive mouths

This part gives the additional estimates needed when a real perturbation changes the shape of a mouth. It keeps arbitrary changes in the three large resonant coefficients. A norm on velocities below refers to an ambient extension, so existence of one such extension suffices. All constants may depend on the finite array, fixed housing, chart and spectral gaps. They do not depend on the testing dimension. Use $k=1,d=e_3$. Write $\Gamma_K=\partial K$.

## Setup and notation

Use the separated outlets of the three-room construction. At site $s_j$ let the open mouth $M_j$ and its local lip have scale $r_j>0$, let $r=\max_j r_j$ and let $m$ be the number of sites. Both $m$ and a positive lower bound on pairwise site separation are fixed before the common scale is made small. No lower bound on $r_j/r$ is assumed. Use local normal charts, with identical smooth lips up to scaling and bounded smooth chart changes. More precisely one may join the horizontal plane in scaled coordinates to a vertical straight cylindrical throat by a fixed smooth curve of revolution, turning through a right angle, straight near its ends, with the entire bend within distance 2 of the origin and throat radius between $1/4$ and $1$. For example integrate a planar unit tangent whose angle goes monotonically from horizontal inward to vertical downward over arc length $1/2$, constant near both ends, and choose the final radius $1/2$. Retain at least ten scales of straight throat in the flattened coordinates. These choices fit disjoint fixed-size chart neighborhoods and disjoint channels for small scales. The lip bounds below use only uniform smooth convergence after rescaling in a fixed ball, connectedness of the local fluid and its usual nonpinching interior paths in those coordinates.

Write $\mathcal T$ for the closed measurement tube. Let $\mathcal P$ be the outgoing Dirichlet solver outside $K$, $P_j=\mathcal P\delta_{s_j}$, $U=U_A[p]$ for the physical perforated material and $\tau=\gamma U$ on $\Gamma_K$, zero off the mouths. Put
\[
 c_j=\int_{M_j}\tau\,dS,\quad U^c=U_K[p]+\sum c_j P_j.
\]
For an admissible tube field $u$ write $\mathcal L_u v$ for the projected operator $P_0 L v$ at its real zero graph, including the moving evaluation as in (S), and $\mathcal R(u)=\mathcal L_u u$. Thus $D\mathcal R(u)[v]=\mathcal L_u v$. In particular $L$ alone in this notation has no mean subtraction.

Use the actual split $U|_K=\sum_i\xi_i\phi_i/m_i+v$ on the three fluid rooms, extending by zero in the material. Here $m_i=\|\gamma\phi_i\|_1$, the real modes $\phi_i$ have unit volume norm, and $v$ is orthogonal in each room to the first mode. Use the fixed-array regime of the real ground-room construction: the first eigenvalues stay near 1, the second ones are separated above 1, $\xi$ is bounded, and
\[
 \|\gamma(\phi_i/m_i)\|_1=1,\qquad
 \|(\phi_i/m_i)_-\|_{H^1}\le C,\qquad
 \|v\|_{H^1}\le C r.
 \tag{P1}
\]
The last two estimates are uniform estimates, not assumptions of positivity of the full field. To see the negative-part estimate, the real exterior DtN kernel off the diagonal is bounded below by a constant and positive close to the diagonal. Taking absolute values in the real ground-state form thus raises its value by at most $C m_i^2$ (use separated positive and negative truncations and then pass in $H^1$). Orient the eigenfunction so that $a=\langle|\phi_i|,\phi_i\rangle\ge0$. The orthogonal gap and Gårding bound give $\||\phi_i|-a\phi_i\|_{H^1}\le C m_i$. Since $1-a^2\le C m_i^2$ and $\|\phi_i\|_{H^1}$ is bounded, the assertion follows. The complement bound follows by testing on the orthogonal complement, where the real diagonal form is coercive. Its remaining cross-room and radiation interactions are bounded by $C\sum |M_j|$ since the cross kernels are smooth on separated supports and the radiation kernel is smooth. One mode against a complementary test and the incident load cost at most $C r$ by the $L^2$ trace bound. These estimates imply
\[
 \|\tau\|_1\le C,\quad
 \|U-U^c\|_{C^2(\mathcal T)}\le Cr .
 \tag{P2}
\]
The second estimate uses the first inner-variable derivatives of the separated Poisson kernels. Take the fields in a closed smaller tube neighborhood with positive margins. In uses of (G) keep $c$ in its compact nonzero range.

## Lemma. Local energy at a mouth

For each $j$ the true total satisfies, in the fluid portion of a physical ball of radius $3r_j$ at the site,
\[
          \|U\|_{H^1}\le C r_j^{-3/2}.
 \tag{P3}
\]
The same estimate holds for slightly enlarged radii below 4, by retaining the stated local channel geometry.

### Proof

It suffices to estimate one real field $u$ formed by joining the mode $\phi_i/m_i$ to $\Re\mathcal P(\gamma\phi_i/m_i)$ outside. For another room its Poisson field and derivatives are bounded near the site by separation. The imaginary part for a real datum is bounded with its first derivatives there: its boundary value is zero and its conormal is $I(\gamma\phi_i/m_i)$ with $I=\Im\Lambda_K^+$ smooth. More directly, the imaginary part of the outgoing Dirichlet Green function has no pole, and is a smooth kernel up to the wall by the outgoing flux representation or local elliptic regularity. For clarity, the representation of $\Im G_K^+(x,y)$ by $1/(16\pi^2)$ times the angular inner product of the two Green far amplitudes follows by applying Green's identity outside small balls around the two arguments and then taking the radiating sphere to infinity. The far amplitudes are the total plane fields at the two arguments for directions $-\theta$ by reciprocity (apply the exterior Green formula with a plane wave). They are smooth up to the boundary with uniform derivatives for the compact direction set. Differentiating in the source normal gives the assertion for the Poisson kernel. The complementary part has an exterior $H^1$ bound on a fixed compact collar by the trace theorem and the outgoing solver applied to $\gamma v$.

Consider a lip belonging to room $i$. The joined real field has matching normal derivatives at the open mouth by its real variational eigenfunction equation, with no jump source. It vanishes on the true material. In the local fluid it solves $-\Delta u=V u$, with $V=1$ on the exterior side and $V=\lambda_i$ on the cavity side. Both are bounded and positive. Work in Euclidean scaled variables $x=s_j+r_j X$ and put $w(X)=r_j^2 u(x)$. In the scaled ball of radius 7 we have $-\Delta w=Ww$, $0\le W\le C r_j^2$.

The negative part of $w$ has uniformly bounded $L^1$ norm in that ball. On the inner side use (P1) and the $L^6$ Sobolev embedding in the fixed $K$. On the outer side even the full absolute value has bounded integral: the Poisson kernel is bounded by $C|x-y|^{-2}$ near a smooth wall, and its integral in $x$ on a ball of radius $7r_j$ is at most $Cr_j$ uniformly in the boundary point $y$. This kernel bound follows from the Green bound and rescaled boundary gradient estimates used for Lemma 2. The scaled field is bounded at a point $X_0$ a fixed scaled distance above the mouth by the same kernel estimate.

Choose a radius in $(6,7)$ with bounded integral of the negative part on the spherical fluid cap by coarea, taking a transversal cut. On the truncated fluid split $w=w_+-w_-$ as the difference of the solutions with nonnegative positive and negative cap data and zero physical boundary data. These symbols now denote solutions, not the pointwise parts. The data have $H^1$ lifts by taking parts of $w$. Positivity follows from the first Dirichlet eigenvalue of the containing ball exceeding $\sup W$. The negative-data solution is uniformly bounded on the ball of radius $5.8$ by comparison with the solution in the whole cutting ball for constant potential $\sup W$ and its same cap data extended by zero. Indeed the latter solution is nonnegative, dominates on the boundary and is a supersolution. Its Poisson kernel on the smaller ball is uniformly bounded, by the fixed-radius range and the gap to the first eigenvalue (equivalently perturb the Laplace resolvent at zero and apply boundary regularity away from the pole). The traces on the spherical cut admit the zero extension by the local zero-wall lift. Thus $w_+(X_0)$ is bounded. Interior Harnack for nonnegative solutions with bounded zeroth-order term gives a uniform bound on compact subsets away from the physical boundary in the ball of radius $5.5$. Uniform chains follow from the fixed scaled lip and throat and smooth convergence.

Here is a justification of the bound up to the material surface. On finitely many fixed-size normal charts in the smaller ball put $\varphi=d^2\chi(y)\zeta(d)$, where $d$ is distance into the fluid, $\zeta$ equals one near zero and cuts off a short distance inside the chart, and $\chi$ is a smooth nonnegative tangential bump. One may take $\exp(-1/(1-|y|^2))$ on a rescaled disk, zero outside. On all the parallel metrics $\Delta_{\rm tan}\chi\ge-C\chi$ uniformly: at the edge the positive squared-gradient term of the exponent dominates the derivatives of order two of the exponent and the bounded metric terms. In the thin inner strip $\Delta\varphi\ge\chi$ since $\Delta d$ is bounded, and all adverse terms of $(\Delta+W)\varphi$ are supported at a positive distance from the wall. Testing with $\varphi$ gives $\int w_+(\Delta+W)\varphi=0$; both traces vanish there. Hence the integral of $w_+$ in each smaller wall chart is uniformly bounded, using the interior bound in the adverse region. Covering gives a uniform $L^1$ bound up to the wall through radius 5. Extending $w_+$ by zero into the solid yields $\Delta w_++Cw_+\ge0$ locally in distributions for $C\ge\sup W$: the outward derivative at the zero wall is nonpositive. This follows also by testing with a nonnegative test times $\min(w_+/\epsilon,1)$ and passing to the limit. The mean-value inequality for the subharmonic function $e^{\sqrt C t}w_+(X)$ in one extra variable gives a uniform sup bound through radius $4.7$. The negative-data solution already has that bound. Testing the equation with a squared cutoff times $w$ gives a uniform scaled $H^1$ bound through radius 4. Undoing the scaling proves (P3).

## Proposition. A fixed-width reverse bound for physical real controls

### Statement

Fix the generic analytic housing with (W), a finite separated array, compact admissible tube-field parameters and a finite web subspace as there. Let $X$ be a smooth ambient velocity supported strictly inside the measurement tube's inner leaf. Write $X=X_w+X_b$. The first term extends one of the web normal velocities $v$ on $\partial K$ in a fixed collar disjoint from the sites and their channels, without touching the rooms. The cost constants for this extension may depend on the array and chosen finite space. Take $X_b$ to vanish near $\partial K$ except in the balls of radii $3r_j$ at the sites. It may act on arbitrary interior walls, the throat and the lip, and need not be tangent to $\partial K$. Use
\[
 \mathcal E(X_b)=
 \||DX_b| (|\nabla U|+|U|)\|_{L^2(G_A)},\qquad
 H_r(X_b)=r^{3/2}\mathcal E(X_b).
\]
The quantity uses the actual interior field, including resonant amplification. For the outgoing Eulerian derivative $V_X$ with inner datum $-q_A X\cdot\nu_A$, there are complex numbers $z_j$ (unrestricted in size) such that
\[
 \|\mathcal R(U)+\mathcal L_U V_X\|_2
 \ge(\beta-C r)(1+|z|^2+|\mathbf v|^2)^{1/2}
                  -C r(1+H_r(X_b)).                             \tag{P4}
\]
Here $\beta$ is from (W), with a harmless sign change of $v$. Constants stay bounded for sufficiently small scales in the fixed-array regime. In particular, at one sufficiently small **positive** scale the linearization at the center cannot undo the full residual even if all deep and lip velocities with $H_r\le L_0$ and arbitrary coefficients in the chosen web subspace are allowed, for any $L_0<\infty$ fixed before the scale. This estimate uses the full pressure, not the simplified three-column derivative. For $X_b$ on lips alone, a sufficient budget by (P3) is
\[
   \sum_j (r/r_j)^3\,\|DX_b\|_{L^\infty(B(s_j,3r_j))}^2\le C_0 .
\]
In particular the test includes changes of order the mouth size at the largest lips. For fields inside room $i$ away from the mouths, $\|DX_b\|_\infty\le C_0 m_i r^{-3/2}$ suffices by (P1) and bounded ground-state energy. This includes the physical $m_i^2$ detuning directions. No claim is made that each large tangent can be followed for unit time without leaving the tube regime.

### Proof

Truncate outside on a fixed sphere with the true outgoing DtN for the scattered field. Pull back the physical problem for $A$ under $I+sX$. The radiation operator and incident forcing on that sphere are fixed. The bilinear volume perturbation for the material derivative $\dot U$ is the negative of
\[
 \int\left[
  ((\operatorname{div}X)I-DX-DX^t)\nabla U\cdot\nabla \overline\psi
             -(\operatorname{div}X)U\overline\psi\right].
\]
The form is used complex linearly in $U$, antilinearly in the test. The inverse is differentiable by the fixed-domain resolvent identity. Its Eulerian derivative $\dot U-X\cdot\nabla U$ has the asserted inner trace and is outgoing. On the measurement tube it is $\dot U$. This device permits movement of an actual rim without differentiating a moving characteristic function on $\partial K$.

Split the displayed load between the exterior of $K$ and the rooms, on the original fixed domains. The part for $X_w$ in the exterior has norm $\le C|\mathbf v|$ on $H^1$, by separation from the sites and the bounded total variation in (P2). Indeed the Green kernel and derivatives extend smoothly up to the web on that support, apart from its sources. The part for $X_b$ has norm $\le C\mathcal E(X_b)$. Let $D_X$ solve the exterior variational problem of $K$ for its part of the load with zero trace on $\partial K$. By the fixed inverse,
\[
    \|D_X\|_{H^1(\text{truncated exterior})}
           \le C(\mathcal E(X_b)+|\mathbf v|).
\]
The exterior material derivative is $D_X+\mathcal P\gamma\dot w$, where $\dot w$ denotes the material derivative inside the rooms. In the interior equation the remaining exterior forcing is a bounded functional of the trace: apply the exterior load minus the exterior form of $D_X$ to any bounded $H^1$ lift of the test trace. Its value is lift independent by the zero-trace equation. This gives a total right hand side bounded by $C(\mathcal E(X_b)+|\mathbf v|)$ in the dual of the room $H^1$ space, using a fixed lift for $K$. All these identities follow by testing the pulled-back global equation with matched traces. One may extend room functions by zero through the material and glue by the fixed Lipschitz interface $\partial K$. On the actual smooth material the common trace vanishes.

Split $\dot w=\sum\dot\xi_i\phi_i/m_i+\dot v$ in the **original** mode basis. Coercivity on the complement, as in (P1), gives
\[
   \|\dot v\|_{H^1(K)}\le C(\mathcal E(X_b)+|\mathbf v|+r|\dot\xi|).
\]
In particular no inverse bound on the three $\dot\xi_i$ is needed. The trace bound $H^1(K)\to L^4(\partial K)$ and total mouth area $O(r^2)$ show
\[
 \|\gamma\dot v\|_1\le C(H_r+r^{3/2}|\mathbf v|+r^{5/2}|\dot\xi|).
 \tag{P5}
\]
The trace on $\partial K$ outside the openings is zero for the **material** derivative. Thus $\mathcal P\gamma\dot w$ is a sum of kernels $P_j$ with coefficients $\int_{M_j}\gamma\dot w$ plus an error in $C^2(\mathcal T)$ bounded by $Cr(|\dot\xi|+\|\gamma\dot v\|_1)$.

For the exterior load of $X_b$ use the Dirichlet Green representation of $D_{X_b}$. Only the lip balls contribute. The value of the Green kernel as a function of the source variable at $s_j$ is zero, its gradient there is $P_j\nu_K(s_j)$, and the next derivatives, including any needed two derivatives of the distant observation variable, are uniformly bounded. Therefore
\[
  \left\|D_{X_b}-\sum d_j P_j\right\|_{C^2(\mathcal T)}
     \le C r H_r,\qquad
  |d|\le C H_r .
\]
Indeed the integrated absolute load coefficients are bounded by $C r^{3/2}\mathcal E(X_b)$ by the volume of the balls. Take $d_j$ to be the integral over the exterior part of the ball of the coefficient of the gradient test dotted with $\nu_K(s_j)$, using the signed differentiated load. The representation follows from Green reciprocity by smooth approximation of the load coefficients in $L^2$, with no conjugation of the outgoing kernel. For $X_w$ the same fixed exterior problem gives on the tube exactly $D_{X_w}=-\mathcal P(v\,\partial_{\nu_K}U)$. To see this, subtract $X_w\cdot\nabla U$ from $D_{X_w}$ in the exterior: the differentiated volume terms cancel, the field is outgoing and the only boundary value is the displayed one on the separated web. The conormal there differs from $q_{U^c}$ by $O(r)$ by the separated Poisson kernel on those supports. The corresponding replacement costs $Cr|\mathbf v|$.

Put $z_j=c_j+d_j+\int_{M_j}\gamma\dot w$. Summing over the mouths of each chamber recovers $\dot\xi_i$ times $\int\gamma\phi_i/m_i=1+O(r)$, since the negative part in (P1) has $L^1$ trace $O(r)$ on the mouths. Consequently (P5) and the bounds on $d,c$ give, after absorption for small $r$,
\[
          |\dot\xi|\le C(1+|z|+H_r+|\mathbf v|).
\]
Adding the estimates gives on the tube
\[
 \|U+V_X-(U_K[p]+\sum z_jP_j-\mathcal P(v q_{U^c}))\|_{C^2}
     \le Cr(1+|z|+|\mathbf v|+H_r).
\]
Finally the zero graphs for $U,U^c$ and their $b$ values differ by $O(r)$ by (P2), the positive fibre derivative and bounded second derivatives. Applied to the model field of $C^1$ norm $O(1+|z|+|\mathbf v|)$, this changes the projected $L^2$ trace by $O(r)(1+|z|+|\mathbf v|)$. Use (W) and absorb dimensional constants in $C$. This proves (P4).
