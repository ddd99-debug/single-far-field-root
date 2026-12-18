Run_id: 20261218T061637Z_33901825ae1f. Statement: In the original fixed pure-plane setting of the geometric exclusion theorem, using the frozen conditional implications specified there, the stated geometric exclusions G1–G3 and P2–P3 hold. Moreover **each** fixed strictly nested coaxial reference pair excluded by any of these tests admits a two-body inclusion neighborhood excluding a match with exactly one lower axial eigenvalue. That is, for some $\delta>0$ the exclusion holds for all legal pairs in the two simultaneous inclusions $D^{-\delta}\subset D'\subset D^{+\delta}$ for D equal to A and B, without any derivative bounds on their smooth walls. In particular this includes all profiles (P) and their respective inclusion neighborhoods. No claim of a uniform radius over the class is made.. Proof:
# Rotation about transverse axes

Use the conventions of the theorem below. Rotational invariance of U follows by exterior uniqueness. The quotient wall is a compact connected one-manifold with boundary, since it has ordinary arc charts off the axis and a smooth invariant graph of height over a transverse disk at each axis point. Such points exist by boundedness and the axis hypothesis, so the quotient is one interval. Use three-dimensional smoothness up to the wall and divide integrated currents by the common azimuthal factor $2\pi$.

# Lemma R.1. Wall flux with the material normal

## statement

For $Y=U_\rho$, $L_t=y U_\rho-\rho U_z$, with $\mathcal H=\operatorname{div}_{\partial D}\nu$,
\[
 Y=aq,\quad \partial_\nu Y=-a\mathcal H q-b\partial_\tau q,\qquad
 L_t=c_t q,\quad \partial_\nu L_t=-c_t\mathcal H q-e_t\partial_\tau q .
\]
The material-normal flux of $e^{i\varphi}L_t$ is $\Pi_D(t)$ with the above normalization.

## proof

Writing $\varphi$ for azimuth, the fields $e^{i\varphi}Y$ and $e^{i\varphi}L_t$ are $(\partial_1+i\partial_2)U$ and $[y(\partial_1+i\partial_2)-(x_1+i x_2)\partial_z]U$. Both operators commute with Helmholtz by cancellation of mixed derivatives. These angular order-one fields vanish regularly at the axis. On the wall the gradient is $q\nu$. Its Hessian entries are $\nabla^2U(\nu,\nu)=-\mathcal H q$ by the boundary decomposition of the Laplacian and zero trace, and $\nabla^2U(\tau,\nu)=\partial_\tau q$ by differentiating q. Decompose $(1,0)=a\nu-b\tau$ and $(y,-\rho)=c_t\nu-e_t\tau$. The normal derivative of the rotating coefficient is $(b,-a)$, orthogonal to $q\nu$. This proves the formulas and gives the wall flux by taking the imaginary part of $\overline{L_t}\partial_\nu L_t$ and integrating against $\rho\,dl$.

On the inner boundary of the truncated exterior the fluid normal is $-\nu$. Conservation of $\Im(\bar v\nabla v)$ for $v=e^{i\varphi}L_t$ gives equality of the sphere flux with the material-normal flux. For an axisymmetric solution smooth through the free axis and up to two nested zero walls, apply conservation in the shell with signs minus on A and plus on B. This proves equality of their polynomials without computing either or ensuring a positive leading coefficient. For a physical match take the inner total in the shell. Rellich uniqueness and unique continuation give equality with the outer total in the connected exterior of B, hence the same pressure on B by smoothness.

# Lemma R.2. The full angular flux at infinity

## statement

On recentering at $t e_z$ and dividing by $e^{ikt}$ use $f_t=e^{ikt(\mu-1)}f$. The rotation flux is
\[
 k\int_{-1}^1(1-\mu^2)|f_t'|^2\,d\mu-4\Im f_t'(1).
\]
If the incidence is changed by adding $\int_{\mathbb S^2}H(\omega_z)e^{ik\omega\cdot x}d\omega$ with smooth H, use the new scattered amplitude in $f_t$ and add
\[
 -4\pi\Im\int_{-1}^1\overline{H_t}\,\mathcal A f_t\,d\mu,
 \quad H_t=e^{ikt(\mu-1)}H,\quad \mathcal A=-\partial_\mu((1-\mu^2)\partial_\mu).
\]

## proof

Write the normalized original field as $P+v$ on the centered sphere of radius R, with $P=e^{ikR\mu}$ and v outgoing. Translation of the outgoing radial phase gives the stated $f_t$. The expansion $v=e^{ikR}R^{-1}(f_t+O(R^{-1}))$ holds with any fixed number of angular derivatives, and $\partial_R v=e^{ikR}R^{-1}(ik f_t+O(R^{-1}))$ likewise. Indeed the exterior Green representation from a fixed enclosing sphere uses the outgoing kernel and its source normal derivative. Removing $e^{ikR}/R$ leaves functions smooth in observation direction and $1/R$ down to zero, integrated against fixed data. For axial smooth functions the same control for fixed $\mu$ derivatives at the endpoints follows by even Taylor expansion in transverse radius near the poles, starting with sufficiently many angular derivatives.

Rotation gives $\partial_\theta$ in centered coordinates, in particular $-ik\rho P$ for the plane. The flux is $R^2\Im\int_{-1}^1(1-\mu^2)\overline{(P+v)_\mu}\,\partial_R(P+v)_\mu\,d\mu$. The incident square vanishes by regularity and conservation in the ball. The outgoing square tends to $k\int(1-\mu^2)|f_t'|^2$. Integrate the cross terms by parts on the finite sphere. Both endpoints vanish by the weight and smoothness. Conjugating the second term inside the imaginary part gives
\[
 R^2\Im\int_{-1}^1(\bar P\,\partial_R\mathcal A v-\partial_R\bar P\,\mathcal A v)\,d\mu .
\]
Put $g=\mathcal A f_t$. Before taking imaginary parts this equals
\[
 \int_{-1}^1 e^{ikR(1-\mu)}\{ikR(1+\mu)g(\mu)+O(1)\}\,d\mu .
\]
The remainder in braces is bounded in $C^1$, hence its oscillatory integral tends to zero. Integrating the leading term once gives $-2g(1)$ and an integral tending to zero. The south endpoint vanishes by $1+\mu$, while $g(1)=2 f_t'(1)$.

With added H the whole incident square still vanishes. The added normalized radial terms are $R^{-1}(a_+ e^{ikR}+a_-e^{-ikR})$, $a_+=2\pi H_t(\mu)/(ik)$, $a_-=-2\pi H_t(-\mu)/(ik)$. Integrate the smooth circle average of the translated density in cosine relative to the observation direction twice by parts. Endpoint values are the indicated density values with circle factor $2\pi$. The $O(R^{-2})$ remainder is valid after a radial derivative as well by applying the argument to the cosine-weighted density. The conjugated $a_-$ contribution cancels against the outgoing wave in the Wronskian. The $a_+$ term gives $\Im\int 2ik\bar a_+ g$ as asserted.

# Theorem. Physical rotation polynomial

## statement
Let D be a bounded connected open sound-soft body in three dimensions with smooth compact connected embedded one-sided boundary and connected exterior. Suppose D is rotationally invariant about the z axis and meets that axis in open material. Let $U=e^{ikz}+U^s$ be the physical Dirichlet total for any fixed $k>0$, with $U^s$ Sommerfeld outgoing and leading term $e^{ikr}f(\mu)/r$ in the original coordinates, $\mu=\cos\theta$ from the positive z axis. On the wall meridian let the material normal be $\nu=(a,b)$ in $(\rho,z)$ coordinates and use $\tau=(-b,a)$ from south to north, arclength l, $q=\partial_\nu U$, $W=\Im(\bar q\partial_\tau q)$. For every real t put $y=z-t$, $c_t=ya-\rho b$, $e_t=\rho a+yb$ and
\[
 \Pi_D(t)=-\int_{\Gamma_D}\rho W c_t e_t\,dl .
\]
Then
\[
 \Pi_D(t)=k\int_{-1}^{1}(1-\mu^2)|f'(\mu)+ikt f(\mu)|^2d\mu
 -4\Im\{f'(1)+ikt f(1)\}.                                      \tag{R1}
\]
Its leading coefficient J and vertex $t_*$ satisfy
\[
 \begin{split}
 J&=-\int\rho ab W\,dl=k^3\int_{-1}^1(1-\mu^2)|f|^2\,d\mu>0,\\
 \Pi_D'(t)&=\int\rho W j_t\,dl=2J(t-t_*),\qquad
 j_t=\rho(a^2-b^2)+2(z-t)ab,\\
 Jt_*&=2k\Re f(1)-k^2\int_{-1}^1(1-\mu^2)\Im(\bar f f')\,d\mu .
 \end{split}                                                     \tag{R2}
\]
A common axisymmetric Helmholtz solution smooth up to both nested coaxial walls and through the free axis, vanishing on both walls gives equality of their pressure polynomials by the shell identity alone. The absolute formula above uses the stipulated sole unit illumination. No assumption on the phase of q or on the shell spectrum is required for these identities.

## proof

The two lemmas give (R1). Differentiating $-c_t e_t$ gives $a e_t+b c_t=j_t$, then $-2ab$. The linear coefficient at infinity is $2k^2\int(1-\mu^2)\Im(\bar f f')-4k\Re f(1)$. Comparison of coefficients gives (R2). The scattered amplitude cannot vanish identically by Rellich uniqueness and connectedness, since the incident plane alone cannot have zero trace. Thus J is positive. Independently $e^{i\varphi}Y$ annihilates the plane and has outgoing amplitude $ik e^{i\varphi}\sqrt{1-\mu^2} f$, so its current gives exactly the same J with the material-normal sign of Lemma R.1.

# Lemma G1. Ordered intervals and the constant coefficient

## statement
In this part take a strict nested pair of smooth coaxial bodies meeting the axis. Use the material normals $(a,b)$, $\tau=(-b,a)$ from south to north, $y=z-t$, $c_t=ya-\rho b$, $e_t=\rho a+yb$ and $j_t=\rho(a^2-b^2)+2yab$. Assume that the real pressure quantities $W_D$ are of strict opposite signs $\sigma_D$ on the open meridians, and that the two integrals $-\int_{\Gamma_D}\rho W_D c_t e_t\,dl$ give a common polynomial $\Pi(t)=J(t-t_*)^2+\Pi(t_*)$ with $J>0$. These assumptions will only be used under the one-lower-value matching hypothesis.

Let $T_D$ consist of all real $t$ for which $j_t\ge0$ along the entire meridian and $j_t>0$ on some open subarc. For each D suppose that $m_D,\kappa_D$ are real and $r_D,\delta_D\ge0$, with
\[
 [m_D-r_D,m_D+r_D]\subset T_D,\qquad
 |-c_{m_D}e_{m_D}+\kappa_D ab|\le\delta_D j_{m_D}
 \quad\text{on }\Gamma_D .                                               \tag{R4}
\]
Then $T_A,T_B$ are disjoint. Writing $d_0=|m_A-m_B|$, one must have $d_0>r_A+r_B$. Set
\[
 K=\kappa_B-\kappa_A+d_0^2,\qquad
 E_\pm(v)=2d_0v\ \pm\ 2\{\delta_B v+\delta_A(d_0-v)\}.
\]
Necessarily
\[
 \min_{v\in\{r_B,d_0-r_A\}}E_-(v)\ \le K\le\
 \max_{v\in\{r_B,d_0-r_A\}}E_+(v).                                    \tag{G1}
\]
A sharper test requires a *single* $v\in(r_B,d_0-r_A)$ with $E_-(v)\le K\le E_+(v)$.

## proof
Expansion and differentiation give
\[
 J=-\int_{\Gamma_D}\rho ab W_D\,dl,\qquad
 2J(t-t_*)=\int_{\Gamma_D}\rho j_t W_D\,dl .
\]
Consequently $\sigma_D(t-t_*)>0$ on $T_D$. The two intervals cannot overlap, even at an endpoint. This gives the strict separation and places $t_*$ strictly between them. With $d_0>0$ put $t_0=\operatorname{sign}(m_A-m_B)(t_*-m_B)$. Then
$r_B<t_0<d_0-r_A$. This changes the real parameter used to describe the intervals only. The incident wave has not been reversed.

By the sign of $W_D$ and (R4),
\[
 |\Pi(m_D)-\kappa_D J|
 \le\delta_D\int_{\Gamma_D}\rho |W_D|j_{m_D}\,dl
 =\delta_D|\Pi'(m_D)| .
\]
The common polynomial has $\Pi(m_B)-\Pi(m_A)=J(2d_0 t_0-d_0^2)$. Taking the difference of the two estimates and dividing by J yields
\[
 |\kappa_B-\kappa_A-(2d_0t_0-d_0^2)|
 \le 2\delta_B t_0+2\delta_A(d_0-t_0).
\]
Thus the sharper test holds with $v=t_0$, and (G1) follows because both endpoint bounds are affine. The separation argument itself only needs a common derivative with opposite strict signs on the proposed intervals. The coordinate $t_*$ and the comparison after division use the strictly positive leading coefficient.

# Lemma G2. Two displaced spheroids

## statement
For the spheroid $\rho^2/R^2+(z-m)^2/h^2=1$ with $R,h>0$ put
\[
 e^*=h-R^2/(2h),\qquad \kappa=h^2-R^2 .
\]
For $R^2\le2h^2$,
\[
 T=[m-e^*,m+e^*],\qquad
 -c_m e_m=-\kappa ab,\qquad \Pi(m)=\kappa J .                          \tag{R3}
\]
Here the polynomial equality assumes the wall integrals of G1. Two strictly nested coaxial spheroids, each in this range, cannot satisfy the hypotheses about the signs and polynomial in G1, irrespective of the centers.

## proof
Write $u=(z-m)/h$ and $n=(\rho/R^2,u/h)$, so $(a,b)=n/|n|$. Using $\rho^2/R^2=1-u^2$ gives
\[
 R^2 |n|^2\,j_t/\rho
 =1+(1-R^2/h^2)u^2-2(t-m)u/h .
\]
At the poles the displayed quotient uses the interior limit. For $|t-m|\le e^*$ the right side is at least
$(1-|u|)(1-(1-R^2/h^2)|u|)$, positive for $|u|<1$. Outside that interval it is negative near one pole, proving the assertion even when $e^*=0$. In fact when $R^2>2h^2$ the two endpoint conditions are inconsistent. Directly $e_m=1/|n|$ and $c_m=\kappa\rho(z-m)/(R^2h^2|n|)$. This proves both remaining equalities in (R3).

Use G1 with $r_D=e_D^*$ and $\delta_D=0$. Overlapping intervals already contradict the sign condition. Otherwise there would be a $t_0$ with
\[
 e_B^*<t_0<d_0-e_A^*,\qquad \kappa_B-\kappa_A=2d_0t_0-d_0^2 .
\]
Strict inclusion at the poles gives $H_0=h_B-d_0>h_A$. Since $d_0>e_B^*$ we have $2H_0<R_B^2/h_B$. Therefore
\[
 \kappa_B-\kappa_A-(2d_0e_B^*-d_0^2)
 = H_0(H_0-R_B^2/h_B)-\kappa_A
 <-H_0^2-\kappa_A<0,
\]
where $\kappa_A\ge-h_A^2$. The polynomial comparison requires this very quantity to equal $2d_0(t_0-e_B^*)>0$.

# Lemma G3. A family with separated intervals and nonquadratic walls

## statement
There is a relatively $C^2$-open family of smooth coaxial nested pairs, each with both walls nonquadratic, on which $T_A\cap T_B=\varnothing$ and the lower bound in (G1) fails strictly for parameters satisfying (R4).

## proof
Use the reference values
\[
 (h_B,R_B,m_B)=(3,4,0),\qquad
 (h_A,R_A,m_A)=(1,4/3,1).
\]
The outer ellipsoid norm of points of the closed inner body is at most $1/3+1/3$ by the triangle inequality, so nesting is strict. The radii $e_B^*,e_A^*$ of the T intervals are $1/3,1/9$. Keep the reference values of $m_D,\kappa_D$ and set $r_B=1/6$, $r_A=1/18$, $\delta_A=\delta_B=1/10$. Both endpoints of each smaller interval give a strictly positive $j_t/\rho$ on the **closed** meridian by G2. At $t=1/2$ this quotient is strictly negative somewhere on each open meridian. For each wall $T_D$ is convex by affinity and nonnegativity, since a strict subarc for either of two parameters stays strict for an interior convex combination. Thus as long as the signs just listed persist the two sets remain disjoint. The quotient of the residual $-c_{m_D}e_{m_D}+\kappa_D ab$ by $\rho$ vanishes identically at the reference walls. Here $d_0=1$, $K=-47/9$, whereas $E_-(v)=2v-1/5$ is positive throughout the comparison interval.

Use $C^2$ perturbations in the smooth axisymmetric normal-graph topology on the two entire reference surfaces. Near each pole write the perturbed wall as a graph $z=g(\rho)$ in a uniform chart. The smooth functions g are even upon reflection in signed radius and vary continuously in $C^2$ by the local graph theorem. Thus
\[
 g'(\rho)/\rho=\int_0^1g''(s\rho)\,ds
\]
extends continuously and depends continuously on the graphs in the uniform norm. The same holds for $a/\rho$ by the graph normal formula $a=-bg'$. It follows from the formulas for $j_t/\rho$ and $c_m/\rho=(z-m)a/\rho-b$ that all the quotients used above, including the residual divided by $\rho$, vary continuously up to the poles. Away from the pole charts ordinary normal continuity suffices. Compactness and affinity in t now preserve (R4) and the strict witnesses at $t=1/2$, with the same parameters, throughout a small neighborhood. Smooth small normal graphs here remain legal by collar diffeomorphisms supported separately near the two walls.

For explicit nonquadratic examples take each wall in the form
\[
 z=m_D+h_D u,\qquad
 \rho^2=R_D^2(1-u^2)(1+\gamma_D u^2),\qquad -1\le u\le 1,
\]
with $\gamma_D$ small and nonzero. The change multiplies transverse coordinates by a smooth factor close to one, so these are smooth perturbations including at the poles. A polynomial of degree at most two vanishing on one such wall must, by comparing the angular Fourier coefficients of orders two and one on its horizontal circles, have the form $c\rho^2+Q(z)$ with $\deg Q\le2$. The fourth-degree term after substitution forces $c=0$, and then $Q=0$. This independence of the ten monomials of degree at most two on the wall persists under small perturbations, since the evaluation vectors span dimension ten and ten independent ones suffice. Restricting to neighborhoods of two such examples gives the asserted open family.

# Lemma G4. Stability for both inclusions with no derivative control of the varying boundaries

## statement
For an open material D put
\[
 D^{-\delta}=\{x\in D:\operatorname{dist}(x,\partial D)>\delta\},\qquad
 D^{+\delta}=\{x:\operatorname{dist}(x,D)<\delta\}.
\]
Fix k and the incident plane. Among strictly nested legal pairs with the inner material meeting its fixed rotation axis, having a complete complex far-field match with exactly one lower axial shell eigenvalue is closed under the following convergence to a smooth legal strictly nested pair on that axis:
\[
 D^{-\delta_n}\subset D_n\subset D^{+\delta_n},\qquad
 \delta_n\downarrow0,\qquad D=A,B.                                      \tag{G2}
\]
Here a match forces coaxiality of the outer body as in the frozen boundary theorem. No derivatives of the varying normals and no uniform collar radii for the varying bodies are assumed.

## proof
We give the two convergence arguments. We use the standard fixed-domain Sobolev facts on smooth bounded domains: the trace from $H^1$ to $H^{1/2}$ is continuous with kernel $H^1_0$, zero-trace pieces glue by zero in $H^1$, and bounded sequences in $H^1$ have strongly $L^2$ convergent subsequences. On a fixed sphere the embedding $H^{1/2}\hookrightarrow L^2$ is compact. These trace and Rellich compactness facts will only require uniform constants on fixed domains.

### Exterior problem

Choose a fixed ball of radius b about the origin enclosing all the materials with a positive clearance, discarding finitely many indices if needed. Write $\Sigma$ for its sphere. The outgoing Dirichlet-to-Neumann map $\mathcal N$ on $\Sigma$ is diagonal in spherical harmonics of degree $n$, with multipliers
\[
 d_n=k\,\frac{(h_n^{(1)})'(kb)}{h_n^{(1)}(kb)} .
\]
It is bounded $H^{1/2}\to H^{-1/2}$, satisfies $\Im d_n>0$ for every n and $\sup_n\Re d_n<\infty$. To see these properties, separation in the spherical Laplacian gives the radial equation $h''+2h'/y+(1-n(n+1)/y^2)h=0$. Its outgoing solution at positive argument y is
\[
 h_n^{(1)}(y)=(-i)^{n+1}e^{iy}y^{-1}
       \sum_{r=0}^n\frac{i^r(n+r)!}{r!(n-r)!(2y)^r}.
\]
This follows by substitution, and the conjugate is incoming. The constant $y^2\Im(\bar h h')$ is 1 from the outgoing leading term, giving nonvanishing and the strict imaginary part. In the sum, dividing by the last term, the term $j$ steps back tends to $(-iy)^j/j!$ as $n\to\infty$ and is bounded by $y^j/j!$ in modulus. Indeed each ratio one step back from index r has magnitude $2yr/((n+r)(n-r+1))$. Dominated convergence gives limit $e^{-iy}$ for this normalized sum. Hence $|h_{n-1}^{(1)}(y)/h_n^{(1)}(y)|=O(1/n)$ for fixed y. Differentiating the finite formulas gives $(h_n^{(1)})'=h_{n-1}^{(1)}-(n+1)h_n^{(1)}/y$ for $n\ge1$. Thus $d_n=-(n+1)/b+O(1/n)$, proving the asserted bounds by the spherical harmonic norm with weights $(1+n(n+1)/b^2)^s$ for the squared $H^s$ norm. The outgoing condition eliminates the incoming radial solutions for smooth scattered fields outside the ball.

For either varying body let $U_n$ be its total, extended by zero into the material in this ball. This belongs to $H^1$ there by the zero trace. Write $\gamma$ for the outer trace, and use the sesquilinear pairing linear in the first argument. For any $H^1$ test v in the ball vanishing almost everywhere on $D_n$, Green's formula gives
\[
 \int_{|x|<b}(\nabla U_n\cdot\nabla\bar v-k^2U_n\bar v)
 -\langle\mathcal N\gamma U_n,\gamma v\rangle
 =\langle\partial_r p-\mathcal N\gamma p,\gamma v\rangle .                \tag{G3}
\]
The right side is fixed, and $\partial_r$ is the radial derivative on $\Sigma$. Smoothness of each individual body suffices because the traces of v match across its wall.

A weak $H^1$ limit of a bounded sequence of these fields, or of their scalar multiples, vanishes almost everywhere in D by the inner inclusion on each compact subset. If the right sides converge, the limit solves the corresponding equation for D: first take smooth tests vanishing in some neighborhood of $\overline D$, admissible eventually by the outer inclusion. These tests are dense among $H^1$ functions vanishing in D. Indeed split the test by a smooth cutoff equal to one close to $\overline D$ and zero near $\Sigma$. The inner part on the fixed truncated exterior has both traces zero and admits compactly supported smooth approximation there. Approximate the other part by smooth functions up to $\Sigma$ multiplied by a cutoff vanishing near $\overline D$. Continuity of the form in (G3) proves the claim.

The limiting homogeneous problem has only the zero solution. Testing by the solution and taking imaginary parts gives zero outer trace by the strict positivity of all $\Im d_n$. Equation (G3) with zero right side then allows extension by zero across $\Sigma$ as a weak Helmholtz solution in the entire exterior of D. Interior analyticity and connectedness imply vanishing everywhere there.

If the norms $\|U_n\|_{H^1}$ were unbounded, divide along a divergent subsequence by these norms and extract a weak limit. It is zero by the preceding homogeneous uniqueness. The normalized fields tend strongly to zero in $L^2$ in the ball and in $L^2$ on $\Sigma$ along a subsequence by fixed-domain compactness. The real part of (G3) for the normalized fields tested against themselves, using $\Re\langle\mathcal N g,g\rangle\le C\|g\|^2_{L^2(\Sigma)}$ and the vanishing right side in dual norm, now forces the gradient norms to tend to zero. This contradicts normalization. Boundedness follows, and every weak subsequential limit is the zero extension of the actual limiting total by (G3) and uniqueness. If the two bodies at each index have equal complete complex far fields, their fields agree outside the ball by exterior uniqueness for outgoing waves with zero far field (equivalently by the outgoing radial expansion in each harmonic). Thus the two limiting traces on $\Sigma$ agree, and their outgoing scattered waves outside and the far fields agree as well.

### Axial spectrum

Each $B_n$ is coaxial by the frozen matching implication, and so is B by the same implication for the limit. For small $\delta_n$ the coaxial shells
\[
 B^{-\delta_n}\setminus\overline{A^{+\delta_n}}
 \ \subset\ B_n\setminus\overline{A_n}\
 \subset\ B^{+\delta_n}\setminus\overline{A^{-\delta_n}}
\]
bound each axial Dirichlet eigenvalue by the min-max principle in reverse inclusion order. In detail, the j-th eigenvalue in that sector is the infimum over j-dimensional axial subspaces of $H^1_0$ of the largest energy-to-mass quotient. Zero extension preserves axial symmetry and this quotient. For the two bounding shells the eigenvalues converge to those of $\Omega=B\setminus\overline A$. Indeed the two fixed compact smooth walls have disjoint tubular collars of positive radius. In signed distance use the map $r\mapsto r\pm\delta_n\chi(r)$ with cutoff $\chi$ equal to one near zero and supported inside the collar, with the signs chosen to move the two walls to their required offsets. Extend by identity elsewhere. These rotation-equivariant diffeomorphisms approach the identity in $C^1$, hence change both the three-dimensional energy and mass by factors uniformly tending to one. The min-max formula in both directions proves convergence. Consequently the varying second axial eigenvalues, all equal to $k^2$ by the frozen doublet result, converge to $\lambda_2^{\rm ax}(\Omega)=k^2$.

The limiting shell is connected. Any point can be joined inside B to an interior point of A, and before first reaching $\overline A$ the path meets the connected outer collar of $\partial A$ contained in the shell. The ordinary Dirichlet ground state on a bounded connected smooth domain is simple and positive up to a scalar. Here this follows also by minimizing the quotient, taking an absolute value and using interior strict positivity for nonzero nonnegative ground states. A sign-changing ground state would have an absolute value with an interior zero. Orthogonality to a positive ground state therefore precludes an independent ground state. This positive normalized eigenfunction is rotation-invariant by simplicity. Thus $\lambda_1^{\rm ax}<\lambda_2^{\rm ax}=k^2$ and exactly one eigenvalue is strictly lower. This proves the asserted closedness. No statement about convergence of the wall pressures is needed.

# Theorem. Geometric exclusions from a common rotational polynomial, with inclusion neighborhoods

## statement
Fix $k>0$, a unit direction d and the single coefficient-one incident plane $p=\exp(ikd\cdot x)$. Consider nonempty bounded connected open sound-soft A and B in three dimensions, each with connected exterior and compact connected smooth embedded one-sided full boundary, $\overline A\subset B$. The inner body is rotationally invariant about a fixed axis parallel to d and meets it in open material. Use the actual exterior Helmholtz totals with full Dirichlet trace zero and three-dimensional Sommerfeld outgoing scattered fields. A match means equality of the complete complex far fields. Count eigenvalues of the shell Dirichlet Laplacian in azimuthal order zero, with multiplicities. Use the frozen structural implication that a match forces B to be coaxial, and if exactly one axial eigenvalue is strictly below $k^2$ then $\lambda_2^{\rm ax}=k^2$ and the physical $W_A,W_B$ have strict opposite signs throughout their open meridians.

For coaxial pairs the match with exactly one lower axial eigenvalue is excluded in each of the following cases, without a phase-span restriction.

1. $T_A\cap T_B\ne\varnothing$, or the walls fulfill (R4) but fail the necessary separation or the sharper common-v test of G1. In particular (G1) is an explicit necessary bound.
2. Both are spheroids of revolution with transverse and axial semiaxes $R_D,h_D$ satisfying $R_D^2\le 2h_D^2$, with arbitrary centers along the axis consistent with strict nesting.
3. The open families of nonquadratic walls with separated T sets in G3.

For each fixed reference pair in these classes there is $\delta>0$ such that the same exclusion holds for all legal strictly nested pairs $A',B'$ with $D^{-\delta}\subset D'\subset D^{+\delta}$ for $D=A,B$ and inner rotation axis as above. Only these two inclusion bounds and the original hypotheses on the varying pair are required. This result does not assert a uniform radius over all reference pairs or resolve the count for arbitrary walls.

## proof
The structural implication used here is the conditional statement for the original physical hypotheses in commit 6692e9f454c7d044f1057e4bc3767cf7c1db05ef, research/cb3d-n2-20261217/review-g4/manuscript.md and research/cb3d-n2sv-20261217/review-boundary/manuscript.md. In particular the tangents on both walls are the same south-to-north convention, and the pressures use the respective **material** normals. The common polynomial and $J>0$ follow from (R1) and (R2) for that very plane and the common complex far amplitude referred to one origin. G1, G2 and G3 give the stated exclusions. If no inclusion radius worked at a fixed excluded pair, choose a sequence of matching pairs with exactly one lower value and with the two offsets tending down to zero. G4 gives the same match and spectral count at the reference pair, a contradiction. The argument permits arbitrary smooth folds in the varying walls and does not transport the inequalities on their normals to the limit.

# Lemma P1. Signs of the rotational polynomial at axial levels

## statement
Use the single incidence, meridian, $W_D$ and polynomial of (R1) and (R2). On a wall D and at any real level t write
\[
 C_t=-c_t e_t,\qquad
 c_t=(z-t)a-\rho b,\qquad e_t=\rho a+(z-t)b.
\]
Use $S_D$ for the set of real t with $C_t\le0$ along the whole meridian and $C_t<0$ on an open subarc, and $N_D$ for the analogous set with $C_t\ge0$ and a strict positive subarc. Write $T_D$ for the same nonnegative test with $j_t$ replacing $C_t$. Here $S_D$ denotes a set of real numbers, unrelated to a stream function.

If $W_D$ has a strict sign $\sigma_D$ on the open meridian, then
\[
 \sigma_D\Pi_D(s)<0\ (s\in S_D),\qquad
 \sigma_D\Pi_D(n)>0\ (n\in N_D),\qquad
 \sigma_D\Pi_D'(t)>0\ (t\in T_D).
\]
For $s\in S_D$, $n\in N_D$ with $s<n$ one has $(s+n)/2\in T_D$. In particular a physical wall admitting these two levels and pressure order must have a rotation polynomial with two distinct real roots.

## proof
The signs follow by integration against $\rho |W_D|\,dl$, positive on every open subarc. For the geometric meaning let $r_t^2=\rho^2+(z-t)^2$. Differentiation along the southern-to-northern tangent and the material normal gives
\[
 c_t=\tfrac12\partial_\tau r_t^2,\qquad e_t=\tfrac12\partial_\nu r_t^2.
\]
No parametrization by height has been used. Pointwise $C_t$ is quadratic in t with derivative $j_t$, giving $C_n-C_s=(n-s)j_{(n+s)/2}$ and the asserted midpoint membership. Finally $\Pi_D$ has positive leading coefficient by (R2) and takes both strict signs, proving the root assertion.

# Lemma P2. Alternating values and one-sided tests

## statement
Suppose two walls have a common polynomial and their $W_A,W_B$ have strict opposite signs. Each of the following is impossible.

1. There exist $s_D\in S_D$, $n_D\in N_D$ with
   $s_B<s_A<n_A<n_B$.
2. There exist $t_A\in T_A$, $t_B\in T_B$ with $t_B<t_A$ and levels $n_A\in N_A$, $n_B\in N_B$ with $t_A\le n_A<n_B$.
3. There exist $t_A\in T_A$, $t_B\in T_B$ with $t_A<t_B$ and levels $s_A\in S_A$, $s_B\in S_B$ with $s_B<s_A\le t_A$.

The first exclusion only needs a common polynomial of degree at most two. The other two here use (R2). When $T_A$ and $T_B$ intersect, their strict derivative signs already contradict one another.

## proof
For item 1 the successive values
$\Pi(s_B),\Pi(s_A),\Pi(n_A),\Pi(n_B)$ have signs
$\sigma_A,-\sigma_A,\sigma_A,-\sigma_A$. Thus the nonzero polynomial has three distinct roots. Only the shell equality and pressure ordering entered this argument.

For item 2 the strictly increasing derivative $\Pi'$ and its opposite signs at the two t values force $\sigma_A=+1$ and $\sigma_B=-1$. The polynomial is strictly increasing from $t_A$ onwards. But $\Pi(n_A)>0>\Pi(n_B)$ by P1. In item 3 the signs instead give $\sigma_A=-1$ and $\sigma_B=+1$, with strictly negative derivative up to $t_A$. This contradicts $\Pi(s_B)<0<\Pi(s_A)$. These one-sided applications use the physical positivity of J. All levels in the lemma may be chosen without assuming they are in the open material or on the axis portion of the boundary.

# Lemma P3. First-order profile conditions and examples of varying curvature

## statement
Suppose one smooth wall bounds the open material
\[
 s<z<n,\qquad 0\le \rho^2<G(z),
\]
where $G$ is smooth on $[s,n]$, positive inside, zero at the ends and $G'(s)>0>G'(n)$. The notation means that all points with $z$ in the interval and transverse squared distance less than $G(z)$ belong to the open body. If
\[
 \max\{-2(z-s),-2G(z)/(n-z)\}\ \le\ G'(z)\ \le\
 \min\{2(n-z),2G(z)/(z-s)\},\qquad s<z<n,                         \tag{P}
\]
then $s\in S_D$ and $n\in N_D$. A sufficient second-order condition is $-4\le G''\le0$ throughout. Condition (P) also admits smooth nonconcave profiles with arbitrarily many changes of curvature and no common bound on the second derivative.

## proof
On the open arc put $Q=\sqrt{4\rho^2+G'^2}$. The normal is $(2\rho,-G')/Q$, so
\[
 c_t=\rho[2(z-t)+G']/Q,\qquad e_t=[2G-(z-t)G']/Q.
\]
The four bounds in (P) state exactly $c_s\ge0$, $e_n\ge0$, $c_n\le0$, $e_s\ge0$. At an interior maximum of G all four signs are strict, and continuity gives strictness on an open arc. The products extend to the poles by the smooth wall formulas. If $-4\le G''\le0$, Taylor bounds at either endpoint $q=s,n$ give
\[
 0\le G(z)+(q-z)G'(z)\le 2(q-z)^2 .
\]
With $G(z)>0$, these bounds imply (P).

For a concrete family take
\[
 G(z)=\tfrac32 (1-z^2)+\frac{\epsilon}{m}\chi(z)\cos(mz),
 \qquad -1\le z\le1 ,
\]
with a smooth cutoff $\chi$ supported in $(-1/2,1/2)$ equal to one on $[-1/4,1/4]$, and m a positive integer. For the unperturbed profile the four bounds of (P) are strict on the open interval. Indeed its derivative is $-3z$, the two candidate lower bounds are $-2(z+1),-3(1+z)$ and the two upper bounds $2(1-z),3(1-z)$. They have uniform positive slack on the support of $\chi$. The perturbation has uniformly $O(\epsilon)$ value and first derivative there, so for all sufficiently small fixed $\epsilon>0$ positivity and (P) hold for every m. On the central interval the second derivative is $-3-\epsilon m\cos(mz)$, giving the claimed variations. The same holds for the sign changes of the meridian curvature for large m, since
$(\sqrt{G})''=(2GG''-G'^2)/(4G^{3/2})$ and $G,G'$ are bounded with G bounded away from zero there. The functions are unchanged at the pole charts. Each wall is a smooth embedded sphere of revolution, obtained from the unperturbed one by multiplying the transverse coordinates by the smooth positive factor $\sqrt{G/(\tfrac32(1-z^2))}$ extended as one near and beyond the endpoints. No nonzero quadratic polynomial can vanish on such a wall. Comparing the Fourier modes of orders one and two along the horizontal circles would reduce it to $c\rho^2+Q_2(z)$ for a polynomial of degree at most two in z, which would force either the zero polynomial or a quadratic G. The perturbation is nonzero and vanishes outside the central region.

Strictly nested examples with two such profiles result by scaling one body about zero by a factor of three, using small enough $\epsilon$ for strict inclusion by the original ellipsoid separation. The transformed function is $9G(z/3)$ and satisfies the scaled inequalities. In general strict inclusion of such bodies ensures strict nesting of their two open material axis intervals.

# Theorem. An all-span exclusion using four levels or two derivative tests and two levels

## statement
Fix any prescribed $k>0$ and unit d, and one incident plane $p=\exp(ikd\cdot x)$ with coefficient exactly one. Let A and B be nonempty bounded connected open sound-soft materials in three dimensions with connected own exteriors and compact connected smooth embedded one-sided full boundaries. Suppose $\overline A\subset B$, and A meets its axis of revolution parallel to d in open material. Use the physical Dirichlet totals with Sommerfeld outgoing scattered parts. Under equality of the complete complex far fields use the frozen implications that B is coaxial and that with exactly one strictly lower axial Dirichlet eigenvalue than $k^2$ in the shell, counted with multiplicity, $W_A,W_B$ have strict opposite signs on the open meridians.

Such a one-lower-value match is excluded under any of the geometric conditions in P2, allowing folds in those tests. In particular it is excluded for any two strictly nested coaxial profiles as in P3 satisfying (P), independently of centers and sizes. This includes $-4\le G_D''\le0$ for both squared radii, hence all nested coaxial spheroids with $R_D^2\le2h_D^2$ in terms of transverse and axial semiaxes, as well as the nonconcave examples in P3. No pressure phase-span bound is needed. The four-level exclusion uses only the common polynomial with the ordered pressure signs. The one-sided exclusions using the positive leading coefficient also use the physical flux.

## proof
The frozen implication used here is the pressure sign conclusion in research/cb3d-n2sv-20261217/review-boundary/manuscript.md at 6692e9f454c7d044f1057e4bc3767cf7c1db05ef, with the same material normals and south-to-north orientation as in (R1). The two pressure integrals yield the common degree-two polynomial by (R1) and its shell comparison, with $J>0$ by (R2). P2 now applies. For the profiles, use the actual poles for P2 item 1 by P3. For a spheroid the squared radius is $R_D^2(1-(z-m_D)^2/h_D^2)$ with second derivative $-2R_D^2/h_D^2$. This proves all the stated exclusions without asserting that arbitrary smooth nested pairs pass a geometric test.

# Theorem. Combined exclusion and stability of the four-level tests

## statement
In the original fixed pure-plane setting of the geometric exclusion theorem, using the frozen conditional implications specified there, the stated geometric exclusions G1–G3 and P2–P3 hold. Moreover **each** fixed strictly nested coaxial reference pair excluded by any of these tests admits a two-body inclusion neighborhood excluding a match with exactly one lower axial eigenvalue. That is, for some $\delta>0$ the exclusion holds for all legal pairs in the two simultaneous inclusions $D^{-\delta}\subset D'\subset D^{+\delta}$ for D equal to A and B, without any derivative bounds on their smooth walls. In particular this includes all profiles (P) and their respective inclusion neighborhoods. No claim of a uniform radius over the class is made.

## proof

Apply the preceding two geometric theorems. For the four-level or one-sided tests the same neighborhood conclusion follows by contradiction from G4. Indeed a sequence of violating pairs with radii tending to zero has a matched limit with exactly one lower value by G4, contrary to P2 or P3 at the fixed reference pair. Neither the normal factors nor the pressures on the moving walls need converge. The axial shell clause following (R2) only concerns axisymmetric fields smooth up to both walls, as is automatic here for the shell restriction of the true inner total.


Use AGENTS.md to verify the above proof for the statement.