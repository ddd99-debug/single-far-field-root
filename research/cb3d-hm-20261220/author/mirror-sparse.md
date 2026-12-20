# A real all-wall Newton obstruction from the actual pressure on a separated patch

Author proof for HM §§5–6. The test is on an allowed finite smooth body. It excludes a full affine correction by **any** smooth real normal velocity, even if the entire wall can move. It also excludes exact nonlinear matching for every fixed completion retaining the patch and its exposed status. It does not exclude changing that patch nonlinearly.

In units $k=1$, write $M(x,u)=(-x,u)$ and let $A$ be legal. Use $p=e^{iz}$, $q=\partial_\nu U_A$, $\nu$ pointing into the fluid. The genuine Eulerian derivative $V_h$ solves the outgoing exterior Dirichlet problem with trace $-hq$. If for any constant phase the normal derivative of $U_A+V_h$ has zero real projection on any relatively open plane piece in the unbounded joint component $E$, then $U_A+V_h$ is even in $E$. Indeed the reflected difference is odd and outgoing. Its indicated real projection has zero Cauchy data, hence vanishes on $E$. Taking the two sequences $r=2\pi n$ and $r=2\pi n+\pi/2$ in FF4 kills both components of its far field. Rellich and continuation finish. The converse is immediate. This is the mechanism of 60-MB1 and applies to the derivative only after retaining both radiating tails.

Fix a separated exposed graph patch $X(y)=(d(y),y)$ of $\partial A$, with $y$ in a bounded open rectangle $D$ in the $(y,z)$ plane. Here the letter $y$ denotes two coordinates. Require $MX(y)$ inside $G_A$, and $X(y)$ on the regular boundary of $E$, throughout a slightly enlarged patch. Choose a smaller open rectangle $D_0\Subset D$, and a real $\chi\in C^\infty_c(D)$ equal to one on a neighborhood of $\bar D_0$. Let $e=(1,0,0)$. I show how to choose
\[
 d=d_0+\sum_{j=1}^\infty \epsilon_j\chi\cos(N_j\phi_j),\qquad
 \phi_j=y_1\text{ or }y_2\text{ alternately},\qquad
 \epsilon_j=N_j^{-(j+L)},                                         \tag{B1}
\]
given any smooth $d_0$. The exponent $L\ge 20$ can be increased, and $N_j$ can exceed any prescribed finite lower cut at step $j$. Thus the change may be arbitrarily small in any prescribed finite smooth norm. Reflected copies ensure $J$ symmetry on disjoint patches if desired. The stepwise conditions below refer to the patch alone.

**Conclusion.** For *every* fixed legal completion of this graph as above, there is no nonzero Helmholtz solution $W$ on a connected neighborhood of $MX(\bar D_0)$ satisfying
\[
                 \Im[\bar q(X(y))W(MX(y))]=0\qquad (y\in D_0).    \tag{B2}
\]
In particular take $W=U_A+V_h$ in the opposite fluid. Evenness in $E$ would give (10) by the two traces there. The value $W(MX)=-hq(X)$ obeys (B2), hence $W=0$ locally and on $G_A$, impossible for the prescribed plane plus an outgoing field. With $h=0$ this also rules out exact matching. The graph is fixed once, including its infinite tail. No field is chosen separately for each observed frequency. The nonlinear conclusion for a sufficiently irregular graph would follow already from genuine nodal analyticity. The additional claim about (B2) concerns real affine control even when that graph is *not* a nodal surface of $W$.

## 1. The physical pressure derivative on a smooth patch

Write $X=X_d$ and pull back normal derivatives by the graph coordinates, $q_d=q\circ X_d$. For a graph displacement $H=\chi e\cos(N\phi)$ set $c=e\cdot\nu$ and $Q=\chi c q_d$. The material derivative of the pulled back pressure is
\[
 Dq_d[\chi\cos(N\phi)]=\partial_\nu V\circ X+
               \chi\,D^2U_A[\nu,e]\circ X\cos(N\phi),\quad
 V|_{\partial A}=-Q\cos(N\phi)                                    \tag{B3}
\]
with zero trace off the patch. In the Hessian term the normal is at $X$. Indeed the Eulerian derivative has the indicated outgoing Dirichlet data by differentiating the moving boundary equation. Differentiating the normal contributes zero since $\nabla U_A$ is normal there.

For precision on uniformity, about any one legal $C^\infty$ completion use a compactly supported tubular graph change equal to identity near a large enclosing sphere, and the exact outgoing DtN condition there. The variational operator on $H^1$ with zero wall trace is an isomorphism by exterior well-posedness. Its coefficient dependence through the Jacobian and inverse differential gives a locally convergent inverse under small $C^1$ changes. On a smaller smooth graph collar the usual localized Dirichlet estimates give bounded $H^m$ pullbacks for each fixed $m$ with sufficiently many controlled geometry derivatives. E.g. differentiating the divergence-form equation twice in the deformation parameter, the two differentiated right sides are divergences of the differentiated coefficients times the preceding gradients. The inner pulled back trace stays zero. The $H^1$ estimates from the inverse followed on nested collars by the local $H^m$ estimates up to $m=4$ bound the second derivative of $q_d$ in $C^0$ by $C\|\delta d\|_{C^8}^2$. The first derivative bound is $C\|\delta d\|_{C^8}$. These estimates hold uniformly on the sequence of smooth perturbations converging to the chosen completion, with a constant allowed to depend on it. They justify (B3) and a quadratic remainder. An additional simultaneous distant copy of the same rapidly oscillating displacement only contributes the distant part of the outgoing solution below.

Use the surface metric $g$, $P=|\nabla_g\phi|$, $D_\phi=\langle\nabla_g\phi,\nabla_g\,\cdot\,\rangle/P$. On the patch $P$ is bounded away from zero. Then in $L^2$,
\[
 Dq_d[\chi\cos(N\phi)]
   =(NP Q+C_0)\cos(N\phi)+(D_\phi Q+C_1Q)\sin(N\phi)+o(1),        \tag{B4}
\]
where $C_1$ is real and $C_0$ may be complex. All amplitudes are uniformly bounded in every fixed smooth norm on convergent geometries and converge with the geometries. In particular the ratio of the sine coefficient to $q_d$ can have a nonzero imaginary part. Dropping the pressure multiplier in the derivative would miss this term.

Here is a direct radiation-safe calculation of (B4). With outward normal distance $\rho$ in the fluid, write the Laplacian as $\partial_\rho^2+a\partial_\rho+\Delta_{g_\rho}$. For data $A e^{iN\phi}$ use
\[
 e^{iN\phi}\{A e^{-P\tau}+N^{-1}B(y,\tau)\},\qquad \tau=N\rho.
\]
The corrector with $B(0)=0$, decaying at infinity in $\tau$, solves
\[
 (\partial_\tau^2-P^2)B=e^{-P\tau}\big\{
  \tau(\partial_\rho P_\rho^2)_0 A+a_0 PA
  -i(2\nabla\phi\cdot\nabla A+\Delta\phi\,A
          -2\tau\nabla\phi\cdot\nabla P\, A)\big\},
\]
where $P_\rho=|\nabla_{g_\rho}\phi|$ and unmarked derivatives are on $g=g_0$. This cancels order $N$ exactly. The corrector is a polynomial times the decaying exponential. Cutting off away from $\rho=0$ costs exponentially little, and the collar forcing after applying $\Delta+1$ is bounded by a fixed polynomial in $\tau$ times $e^{-c_*\tau}$ on compact tangential support, $c_*>0$. Hence its $L^2$ norm is $O(N^{-1/2})$. The correction with zero trace and true outgoing condition has $H^1$ on the truncated exterior and $H^2$ near the wall of that order by the uniform inverse and local estimates above. Thus its normal trace error is $o(1)$ in $L^2$. The same construction on a separate patch has negligible normal trace here. No high-frequency assumption is needed on the rest of the body.

Multiplying the ODE by $e^{-P\tau}$ shows that $B'(0)$ is minus the integral of that exponential times its right side. Thus the DtN multiplier through order zero on $A e^{iN\phi}$, after removing the exponential, is
\[
 -NP A+C_* A+i(D_\phi A+C_1 A),\quad
 C_*=-a_0/2-(\partial_\rho P_\rho^2)_0/(4P^2),\quad
 C_1=\Delta\phi/(2P)-\nabla\phi\cdot\nabla P/(2P^2).
\]
Changing the sign of the phase conjugates the coefficients, not the data $A$. Take $A=-Q$ in both branches and average. Adding the Hessian term in (B3) proves (B4).

## 2. Fixing the geometry before solving the scattering problem

For the partial graph $d^{<j}$ containing the first $j-1$ terms, the local Dirichlet estimates on a collar of thickness $1/j$, reduced by a fixed initial factor if necessary, give for any zero-trace Helmholtz solution $u$ in that collar a bound on all derivatives through $m_j=2(j+L)$ of its pulled back pressure on $\bar D_0$, by a constant depending only on the partial graph, $D,D_0,j$, times the local $H^1$ norm of $u$. Take both choices of fluid side. Cut down the collars further as needed for these graphs. On the opposite image, all derivatives through $m_j$ of $W(MX_{d^{<j}})$ are likewise bounded by a partial-graph constant times a local $H^1$ norm, by interior estimates on distance $1/j$ balls. Only large $j$ will be used, so these balls can lie in any fixed open neighborhood of the compact opposite patch.

Take a countable $L^2(D_0)$-dense list of real tests $\psi_l\in C_c^\infty(D_0)$. Integration by parts $m_j$ times in $\phi_j$ gives
\[
 \left|\int\psi_l F^{<j}e^{iN\phi_j}\right|
     \le B_j N^{-m_j}
\]
for $l\le j$, for any of the opposite evaluations or their products with the conjugate pressure, and the corresponding real and imaginary parts. Take the local $H^1$ norms at most one in this bound. We may choose $B_j$ using the local derivative bounds, including the derivatives of the first $j$ tests and the product rule. Choose integer $N_j$ increasing, at least $2^j$, so
\[
 B_j N_j^{-m_j}\le 2^{-j}\epsilon_j,\qquad
 \|\epsilon_j\chi\cos(N_j\phi_j)\|_{C^8}\le 2^{-j}\epsilon_{j-1}^2.
\]
For the first inequality $m_j>j+L$ suffices. Use any small initial $\epsilon_0>0$. Extra finite smoothness cuts can be met by taking $L$ larger. The series converges in $C^\infty$ and its tail after $j$ is $O(\epsilon_j^2)$ in $C^8$.

Fix any actual completion and $W$ as in (B2). Removing the tails in the patch, and any paired copy, gives legal geometries for sufficiently large $j$, by a small tubular diffeomorphism. Solve their true exterior problems with the same incident wave, obtaining $q^{<j}$. Their local norms are bounded by one fixed completion-dependent constant, by §1. The opposite field $W$ remains the same function. Consequently the preceding oscillatory integrals of the initial terms at each step are $o(\epsilon_j)$ for each fixed test. This is the reason for using local bounds before the actual completion has been chosen.

## 3. The two tests

Expand (B2) about $d^{<j}$, keeping the actual complex pressure. Truncation and the quadratic remainder are $o(\epsilon_j)$ in $L^2$ since $\epsilon_j N_j^{16}\to0$. The field evaluation contributes only
\[
 \epsilon_j\chi\,\partial_{Me} W(MX_{d^{<j}})\cos(N_j\phi_j)
\]
at first order. Multiply the identity by $\psi_l\sin(N_j\phi_j)$, integrate, and divide by $\epsilon_j$. The old contribution tends to zero. Every cosine term tends to zero after integration by parts twice, including the order-$N_j$ term in (B4). The sine-squared average converges to $1/2$. Passing separately along the two subsequences gives on $D_0$
\[
     \Im\big[\overline{(D_\phi Q+C_1Q)}W(MX)\big]=0,
                 \qquad \phi=y_1,y_2.                            \tag{B5}
\]
The dense tests suffice by continuity. On $q_d\ne0$ write $W(MX)=\alpha q_d$ with $\alpha$ real by (B2). Since $c\ne0$ and $\chi=1$, (B5) forces $\alpha\,\Im(\bar q_d D_\phi q_d)=0$. The two gradients span the tangent plane. If $W(MX)$ were nonzero on any open subpatch, there would be a smaller subpatch with both it and $q_d$ nonzero. The pressure cannot vanish throughout an open patch by Cauchy uniqueness. On that smaller patch the phase of $q_d$ would be locally constant. One nonzero real projection of $U_A$ would then have zero Dirichlet and Neumann data, hence vanish throughout $G_A$ by extension by zero locally across the wall and continuation. This contradicts the specified traveling plane with a decaying correction. Thus $W(MX)=0$ on all of $D_0$.

Apply the same expansion to the latter *complex* identity, now testing against $\psi_l\cos(N_j\phi_j)$. The old contribution is still $o(\epsilon_j)$, so $\partial_{Me}W(MX)=0$ there. The direction $Me$ is transverse to the mirrored graph. Both Cauchy data vanish and $W=0$ as claimed. This step does not assume that one real phase in the hidden chamber is outgoing.

**Bounds for the actual projected residual.** On a fixed relatively compact nonempty open mirror aperture $P\subset E$ the real output operator $h\mapsto\Re(\eta\,\partial_x V_h)|_P$ is compact from real $H^{1/2}(\partial A)$ into $L^2(P)$ by the exterior trace estimate and positive distance. Formula (B2) is necessary even at this weak level, since the opposite field is interior and the reflected equality implies the trace identity a.e. A closed ball of any finite radius maps to a compact set by weak compactness. Thus for every finite $H^{1/2}$ budget the exact affine residual has strictly positive minimum norm. The proof has not given a uniform lower bound as the budget tends to infinity. It does not assert a failure of finite rows, and excludes a real one-step cancellation even with no restriction on support.

Finally, a genuine rigid rotation tangent to this graph on an open subpatch of $D_0$ would have to vanish. Indeed a nonzero generator $Y$ would obey $Y_x(X)-Y_u(X)\cdot\nabla d=0$. Inserting (B1), testing against the two sine subsequences after dividing by $N_j\epsilon_j$ gives $Y_u=0$, and then $Y_x=0$. For this localized argument, include dense tests supported in each rational subrectangle and the derivative bounds of the six affine rigid generators applied to $X_{d^{<j}}$ in the choice of $B_j$. A nonzero infinitesimal rotation cannot vanish on an open surface. This shows that (B2) can fail on a patch that has no rotational subpatch.
