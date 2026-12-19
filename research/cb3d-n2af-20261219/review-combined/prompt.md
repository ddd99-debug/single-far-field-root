Run_id: 20261219T050905Z_384c2ba9c3d0. Statement: Use the following frozen estimates from R2467 (commit 7719f7e23b17d41fba027105a40035fef4d4c543). They are the uniform far-end and outer sphere bounds for a housed rotational body, compactness on the unbounded component of the complement of a Hausdorff limit of the closed bodies, and the order-zero reverse estimate (G1) from its proof. Blocks F, I and G above use local lemma numbers. The only conditional signed-flux input of Block I is supplied by Block F.

Fix $k>0$ and a unit direction d. Use the sole plane $e^{ikd\cdot x}$ with coefficient one. The open materials are nonempty, bounded, connected, have compact connected embedded one-sided smooth complete walls and connected own exteriors. Their exterior Dirichlet totals have outgoing scattered parts. Suppose $\bar A\subset B$, A is rotational about a fixed axis parallel to d and meets it in open material, and the two complete complex far fields agree. Then B is coaxial, meets the axis, and the number of axial Dirichlet shell eigenvalues strictly below $k^2$ with multiplicity is at least one.

Take any sequence of such matches in a fixed ball. In a fixed open circular cylinder about this axis, assume the portion of each closed B is confined to $\rho\le\epsilon_n\to0$ and has a positive-radius crossing between the end heights within that thin tube. It is impossible that the common totals converge smoothly locally on the punctured cylinder to a nonzero solution, including any singular one. In particular there cannot be such a sequence when the punctured cylinder belongs to the unbounded exterior of a Hausdorff limit of the closed outer materials along a subsequence. This proof imposes no shell spectral hypothesis. It gives no decision on two lower values for unrestricted geometries.

At a single candidate the signed inequalities (F3) can be checked on $U_B$ alone, once A is assumed to match. They apply in particular to the family of thin capped cylinders described in the proof, at one fixed testing radius, even with both signs of the entry flux on the segment.. Proof:
# Block F

# Lemma 1. First passage in a weighted meridian

## statement
Use $k=1$ after scaling. Consider smooth bounded connected open materials $\bar A\subset B$ with compact connected embedded one-sided complete boundaries, connected own exteriors and rotational symmetry about the z-axis. Suppose the true Dirichlet total $U_A$ for the sole plane $e^{iz}$, with outgoing scattered part, vanishes on $\partial B$. Use the material exterior $G_A$ also for the meridian section when unambiguous. Let $v=\Re(cU_A)$ with $|c|=1$. Let h be fixed positive smooth for $\rho>0$, radial in the two transverse variables, satisfying
\[
 h\ge c_h>0,\qquad 0\le D h\le C_h,\quad D=\Delta_3+1,\qquad
 D h=0\quad(0<\rho<r_0),\quad h=\log(1/\rho)+O(1),\quad \rho h'\to-1.
\]
Take $I=[a,b]$, $Q=(0,r)\times(a,b)$ with $0<r<\min(r_0,1)$. The whole segment $S_r=\{r\}\times I$ is in $G_B$, and $\bar B$ contains a continuous meridian crossing from $z=a$ to $z=b$ in $0<\rho<r,\ z\in I$. Write
\[
 w=v/h,\quad A_0=\rho h^2,\quad \lambda(z)=A_0 w_\rho(r,z),\quad
 M=1+\sup_{S_r}|w|,\quad P=1+\int_I|\lambda|,\quad T>M .
\]
For entries with $\lambda>0$ follow the decreasing gradient of w from the open segment up to level $-3T$, first return to the segment, horizontal exit or breakdown of the regular trajectory in $G_A\cap Q$. With $\ell$ its traveled length, $\mathcal D$ the entries reaching the target regularly inside Q, and $\lambda_\pm=\max(\pm\lambda,0)$, one has
\[
 \int_{\lambda>0}\lambda\ell^2 dz\le E_0:=(3T+M)|I|\int_0^r A_0\,d\rho ,
\quad
 \int_I\psi\lambda\le\int_{\mathcal D}\psi\lambda_+ +\|\psi'\|_\infty\sqrt{P E_0}
 \quad (0\le\psi\in C_c^1(I^\circ)).                                  \tag{F1}
\]

## proof
All derivatives in the weighted identity are planar:
\[
 \operatorname{div}(A_0\nabla w)=-\rho v D h.
\]
This is zero on the free part of Q. Parametrize by $\dot X=-\nabla w/|\nabla w|^2$, so w decreases by the elapsed s. The initial velocity points strictly left. Use the open parameter domain $0<s<\tau(z)$ with the trajectory regular, above target and interior to the free rectangle for all positive times up to s. Openness follows by transversality initially and continuous dependence on compact interior pieces. Its map to the plane is injective. If two trajectories meet, following backwards from that point gives the same last entry at the right side, as no intervening boundary contact is allowed. A self-intersection is impossible by strict decrease. The velocity preserves the density $A_0|\nabla w|^2$ by the divergence identity. The initial transversal factor is $w_\rho/|\nabla w|^2$, hence
\[
            |\det \partial_{(z,s)}X|=\frac{\lambda(z)}{A_0(X)|\nabla w(X)|^2}.
\]
In particular the integral of $\lambda|\dot X|^2$ over the open domain is the integral of **$A_0$** on its image, bounded by the integral over Q. Since $\tau\le 3T+M$, Cauchy-Schwarz gives the first inequality. One can exhaust the open parameter set before taking the limit. The stopping time is measurable by openness and the endpoint and length are measurable by limits, for instance at $(1-1/j)\tau$ on finite length trajectories. Almost every entry for $\lambda_+dz$ has finite length and a unique terminal limit. Even convergence only at infinite ordinary gradient time is covered since the decrease time is bounded.

Interior critical endpoints have zero entering flux. On each simply connected small disk in the free rectangle there is a smooth stream primitive with differential
$-A_0 w_z\,d\rho+A_0 w_\rho\,dz$.
It is constant on trajectory pieces. Its critical values have measure zero by Sard. In the chart at any fixed interior time the derivative of the stream value with respect to the initial z has absolute value $\lambda(z)$ by the Jacobian. Use countably many disks, rational times in the terminal tails, and local inverse charts. This discards all such endpoints without requiring a global stream primitive. At the free right side use the same disks extending across that side. Tangencies, including critical contacts, give critical values of the stream restricted to the side, since its derivative there is $\lambda$. Sard in one dimension and the same countability argument discard them. The two right corners contribute at most individual stream values. All endpoints with height a or b may also simply be charged as horizontal exits.

An endpoint on $\partial A$ with interior height would have limiting $w=0$ by regularity. It would first have to cross $\partial B$ at an earlier time, also with value zero, impossible. An axis endpoint also has limit zero, since for each fixed material v is bounded up to its own wall on bounded sets. The continuous path to the axis with no earlier exit must meet the assumed bottom-to-top crossing of $\bar B$, by planar crossing separation in a rectangle. This holds for continuous paths by disjoint compact polygonal approximation in case of disjointness, followed by Jordan separation. The crossing stays a positive distance from the axis for this fixed configuration. Thus the path first meets $\partial B$ before its limiting endpoint, giving the same contradiction. The internal zero wall is in the open fluid and is traversed normally by the flow whenever encountered at a regular point. The actual flow uses $U_A$ throughout. Except for the discarded cases and horizontal exits, continuation of a regular trajectory now leaves exactly the target or a transverse return. The latter meets $\lambda<0$ by the outward velocity.

For a transverse first return with no earlier contact the return map $R:z\mapsto z'$ is locally smooth by the implicit function theorem. Initial and terminal transversality and compactness of the intervening interior path ensure this is still the first return locally. The Jacobian formula, evaluated with a variable terminal time (the added velocity term does not change the determinant), gives
\[
                      |\lambda(Rz)|\,|R'(z)|=\lambda(z).
\]
There is at most one returning entry for each output, by backward uniqueness up to first contact. Cover the return domain by countably many such charts and take successive measurable differences. Change of variables shows the transported flux is a submeasure of $\lambda_- dz$, regardless of holes, the number of branches or the unused outputs. Thus in the signed integral the return contribution is bounded above by $\int_{\rm ret}\lambda(z)(\psi(z)-\psi(Rz))\,dz$. The unused negative flux has nonpositive contribution. On horizontal exits use $\psi(a)=\psi(b)=0$. On these two disjoint classes the differences are bounded by $\|\psi'\|_\infty\ell$ and Cauchy-Schwarz gives (F1). The target term is retained with its original entry weight.

# Lemma 2. A short-return check

## statement
In a sufficiently small free neighborhood of $(r,0)$ in the preceding local equation, let $w=z B(\rho)$, $A_0 B'=1$ and $B(r)>0$. Then $\lambda=z$ and every sufficiently small positive entry z returns first at $-z$ when unobstructed and the negative target is fixed away from zero.

## proof
The divergence is zero. The stream is $z^2/2-\int_r^\rho A_0 B\,d\rho$. Along decreasing trajectories height strictly decreases since $B>0$. At starting height $z_0>0$ the stream equation gives
$\int_r^\rho A_0B=(z^2-z_0^2)/2$,
so the trajectory lies just left of the side for $|z|<z_0$, turns at height zero and exits at $-z_0$. The contact at entry zero itself has zero flux. The positive flux $z_0\,dz_0$ is precisely paired with the output. For symmetric tests it cancels locally and in general the difference uses $\psi(z_0)-\psi(-z_0)$. This local solution makes no claim about a physical wall.

# Lemma 3. Counting and a connecting level

## statement
Use the assumptions of Lemma 1. Take the ball of radius S centered at the origin containing both closed materials and $\bar Q$ on rotation strictly inside. Assume
\[
                  T c_h>\sup_{|x|=S}|U_A|.
\]
Define
\[
 V_S=4\pi S^3/3,\quad d_0=(1+2 C_h/c_h)^{-3/2},\quad
 H_0=\max(1,\lfloor V_S/d_0\rfloor),\quad m=\lfloor 8V_S\rfloor+4,
\quad N=H_0(m-1)+1,
\]
\[
 B_0=\iint_{\rho>0,\ \rho^2+z^2<S^2}\rho(h+C_h)D h\,d\rho dz,
 \qquad J_0^* = 2|I|\int_0^r A_0^{-1}\,d\rho .
\]
Suppose N regular target trajectories have starting heights mutually separated and separated from the endpoints of I by at least $\Delta>0$, and each has length $<\Delta/4$. Then
\[
                         \Delta^2/4\ \le\ J_0^*(P+B_0M)/T.          \tag{F2}
\]

## proof
By coarea in the positive-radius free rectangle and Sard in the entire open positive-radius meridian fluid, one can take $t\in(T,2T)$ with $-t$ a regular value and
\[
           \int_{Q\cap G_A\cap\{w=-t\}}\frac{dl}{A_0|\nabla w|}
                         \le J_0^*/T .
\]
Indeed the integral over t is at most $|I|\int_0^r A_0^{-1}d\rho$ by exhaustion off the critical set. This is the **reciprocal** weight. The factor two allows slack.

Consider the components of $\{w<-t\}$ containing the target points inside the open meridian half-disk of radius S in the own fluid. They cannot touch the circular cut, axis or own wall by the strict cut bound and the individual boundary limits. Each has rotational volume at least $d_0$. In fact on its rotation $Y=-v-t h$ is positive, vanishes on the boundary and has supremum $K\ge T c_h$ by the target. It satisfies $-\Delta_3Y=Y+t D h\le K+2T C_h$. The Newton potential of a constant $F\ge0$ on a region of volume V has supremum at most $F V^{2/3}$ by splitting the integral of $1/(4\pi |x-y|)$ at $V^{1/3}$ (constant $1/2+1/(4\pi)<1$). Comparison by the maximum principle gives $K\le(K+2T C_h)V^{2/3}$, proving the bound independently of T. Thus at most $H_0$ components occur. Select m entries ending in the same one.

Attach their first points at $-t$ to one another by an embedded finite tree inside that component except for these leaves, retaining small terminal continuations of their trajectories past $-t$. For example keep the arcs to the targets and join targets by polygonal paths in the open component. One can arrange finitely many crossings by general position with the finitely many compact smooth regular arcs (subdivide, perturb interior edges transversally and take short transverse attachments in disjoint small endpoint disks). Trim cycles and extraneous leaves while retaining the designated leaves, which have a short initial part without any other incident edge. No tree interior point can hit the earlier trajectories by the level inequality, or the full segment $S_r$ since $w>-t$ there. Attach those earlier arcs to form a tree with m leaves at distinct starts. They are disjoint by first passage, and all attach to the segment from the left.

For each pair of consecutive starts take the simple path in this tree and the intervening interval on $S_r$. They give a Jordan curve. On the sphere with infinity added choose its open side to the left locally along that interval. All other starts lie on the opposite side, since a detour just right of the vertical segment connects them to the right of the interval. Such a detour can be taken arbitrarily close, by compactness off the starts and transverse left attachments at them. No remaining tree branch enters the selected side, since it would end there at another start or return to the path, making a cycle. No other segment interval lies there either. The selected sides are therefore faces of the graph and are distinct, as the left of every other interval is on the opposite side of this curve. This argument allows the tree to go around the ends of the vertical segment.

Drop at most one unbounded face. Each remaining face lies in the positive-radius half-disk by convexity. The projection of the closed connected material A is connected and disjoint from the graph, hence can meet at most one face. Discard that face too. Among at least $m-3>8V_S$ faces of disjoint rotational volumes one has volume $V<1/8$. Denote it by G. Its closure is compactly in the positive-radius own fluid. On the boundary $w\le M$. The positive part of $v-Mh$ is bounded above by $M C_h$ there and throughout G: on its positivity set in the rotation it has zero boundary values, and the same Newton comparison gives for its supremum K
\[
                 K\le (K+M C_h)V^{2/3}.
\]
Thus $v_+\le M(h+C_h)$ in G. No bound on the negative part is used.

The level $w=-t$ in the closed face has just two boundary contacts, the points on the two trajectory attachments, each transverse because the initial tree leaves continue along those trajectories. The vertical edge lies above this level and the rest of the tree path below. By regularity and compactness the level is a compact smooth one-manifold with these boundary points, hence an arc joins them, possibly with additional disjoint circles. The boundary of the integration region $G\cap\{w>-t\}$ is piecewise smooth. Integrate the divergence identity there. The two trajectories carry no normal flux, the vertical interval has outward flux $\lambda$ and the level has outward flux $-A_0|\nabla w|$. Consequently
\[
 \int_{G\cap\{w=-t\}} A_0|\nabla w|\,dl
 \le P+ \iint_{G\cap\{w>-t\}}\rho v_+D h\,d\rho dz\le P+B_0 M.
\]
Here $B_0$ is finite on the fixed half-disk, including where h is constant.

The connecting arc starts and ends in Q at heights displaced by less than $\Delta/4$. It misses the axis and the right edge. It has length at least $\Delta/2$ in Q, by the separation if it stays there and by the endpoint margins if it first exits through a horizontal edge. Apply Cauchy-Schwarz to the arc portion in Q using the last bound and the reciprocal coarea bound. This proves (F2).

# Theorem. A finite signed-flux test for an actual interior zero wall

## statement
In the geometry of Lemmas 1 and 3 use the physical matching hypothesis that the coefficient-one plane $e^{iz}$ gives the same complete complex far fields for the two exterior Dirichlet problems with Sommerfeld outgoing corrections. For any N nonnegative $C_c^1(I^\circ)$ tests with supports separated from one another and from the endpoints by $\Delta>0$, put $K_1=\max_j\|\psi'_j\|_\infty$, $K_0=\max_j\|\psi_j\|_\infty$. It is impossible that all the following strict tests hold simultaneously, using the quantities in those lemmas:
\[
 T>M,\qquad T c_h>\sup_{|x|=S}|U_A|,\qquad
 J_0^*(P+B_0 M)/T<\Delta^2/4,
\]
\[
 \min_j\int_I\psi_j\lambda>
           K_1\sqrt{P E_0}+16 K_0 E_0/\Delta^2 .                     \tag{F3}
\]
In particular, for fixed housing, cuts, h and I with uniformly bounded sphere data and $r\downarrow0$, a matching sequence is impossible if for $L=1+\log(1/r)$ there are $T\to\infty$ with
\[
          M/T\to0,\qquad PT r^2 L^2\to0,\qquad (P+M)/(TL)\to0,
\]
and the left side of (F3) is uniformly positive for a fixed such list. The result holds independently of the shell spectrum and the real rank of the shell pressure transform.

## proof
Rellich and exterior continuation give equality outside B, so $U_A$ vanishes on the entire wall of B in its own open fluid. Lemma 1 applies. Target trajectories of length at least $\Delta/4$ have total entry flux at most $16 E_0/\Delta^2$ by the first bound in (F1). By the second bound and (F3) every support supplies a regular target trajectory shorter than this length, contradicting Lemma 3. In a sequence, $\int_0^r A_0=O(r^2L^2)$, $\int_0^r A_0^{-1}=O(1/L)$ by the given asymptotics. Thus $E_0=O(T r^2L^2)$, $P\ge1$ and all strict inequalities hold eventually. For two fixed admissible h one may take the larger required N and restrict to a sublist. A fixed enclosing sphere supplies the uniform bound for the prescribed experiment by the frozen exterior estimate R2467, part 1. The flux and counting arguments themselves only require the stated sphere bound and true zero traces.

# Block I

# Lemma 1. Trace estimates and the distribution on the axis

## statement
Use $k=1$ in scaled coordinates. Let U be an axial complex Helmholtz solution on the punctured cylinder $0<\rho<r_0,\ a<z<b$. Assume $U$ belongs locally **across** the axis to $L^p$ in three-dimensional volume, $5/2<p<\infty$. On every compact interior interval I and for sufficiently small r,
\[
 \sup_I|U(r,z)|\le C r^{-3/p},\qquad
 \int_I(|U(r,z)|+r|U_\rho(r,z)|)\,dz\le C r^{-2/p}.                 \tag{I1}
\]
For the locally integrable extension there is a distribution $\mu$ on $(a,b)$ with
\[
 (\Delta_3+1)U=\delta_{x_\perp=0}\otimes\mu,\qquad
 2\pi\lim_{r\downarrow0}\int\psi(z) r(J U_\rho-J' U)(r,z)\,dz
                 =\langle\mu,\psi\rangle,                           \tag{I2}
\]
where $J=J_0$ is the regular cylindrical Bessel solution with $J(0)=1$ and $\psi\in C_c^\infty(a,b)$. Pairings with tests are bilinear.

## proof
The interior estimate in a ball of radius $r/4$ centered at $(r,0,z)$ controls the field and r times its gradient in the half ball by $C r^{-3/p}$ times the ball norm, since the rescaled equation has bounded zeroth order coefficient. Cover I by intervals of length at most $r/8$ centered at regularly spaced points, using $O(1/r)$ balls with bounded overlap in a fixed compact subcylinder. Integrating and summing by discrete Hölder supplies the factor $r (1/r)^{1-1/p}$, proving (I1).

The distribution on the left of (I2) is axial and supported on the axis. Average each test over transverse rotations, then subtract its axis value times a fixed radial cutoff equal to one near zero. The remainder is $O(\rho^2)$ with first derivatives $O(\rho)$ and bounded second derivatives. Multiply it by a radial cutoff equal to one near the axis and supported in $\rho<2s$ with derivatives bounded by $C s^{-j}$ through order two. This does not change its pairing with the supported distribution. After applying $\Delta_3+1$ to this product the result is bounded uniformly and supported in the shrinking tube. Local $L^1$ of U makes the pairing tend to zero. Thus only the axial value matters and applying the distribution to axial tests with the fixed cutoff defines $\mu$, with no measure assumption.

Now use $\phi=\chi(\rho)J(\rho)\psi(z)$ with compact support and $\chi=1$ near zero. In the integral of $U(\Delta_3+1)\phi$ the part with $\rho<r$ tends to zero. On the remainder Green's formula has inner normal $-e_\rho$, so $U\partial_\nu\phi-\phi\partial_\nu U= (JU_\rho-J'U)\psi$ there. Angular integration supplies $2\pi r$. This proves (I2).

# Lemma 2. One fixed flux and a finite list of tests

## statement
Let U be as in Lemma 1 and nonzero on the connected punctured cylinder (not identically zero). Use
\[
 h_0(\rho)=J(\rho)\int_\rho^\eta\frac{ds}{sJ(s)^2},\qquad
 h_1=h_0+J
\]
near zero, with fixed small $\eta>0$. Extend each as a positive radial function away from zero, constant at large radius, with $h\ge c_h>0$ and $0\le(\Delta_3+1)h\le C_h$ for $\rho>0$. Given any fixed positive integer N, there are a compact interval $I\Subset(a,b)$, a sequence $r_j\downarrow0$, a single such h, a fixed unit c and N fixed nonnegative smooth compactly supported tests in the interior of I with pairwise separated supports, such that for some $\delta>0$
\[
 \int\psi_i\lambda(r_j,z)dz\ge 2\delta,\quad
 \lambda(r,z)=r(h\partial_\rho v-h'v)(r,z),\quad v=\Re(cU).
\]
Writing $L=1+\log(1/r)$, $M=1+\sup_I|v/h|$, $P=1+\int_I|\lambda|$ at r, the estimates
\[
 M\le C(1+r^{-3/p}/L),\qquad P\le C(1+L r^{-2/p})
\]
hold. For $3/p<\tau<2-2/p$ and $T=r^{-\tau}$,
\[
             M/T\to0,\quad PT r^2 L^2\to0,\quad
             (P+M)/(TL)\to0 .                                     \tag{I3}
\]

## proof
The radial equation follows by reduction of order and $J=1+O(\rho^2)$, $J'=O(\rho)$ give $h=\log(1/\rho)+O(1)$, $\rho h'\to-1$. To flatten on a small annulus of strict decrease, compose with a smooth convex regularization of the maximum of the identity and a positive constant between the two endpoint values. For example convolve the scalar maximum with a small even nonnegative mollifier. It is constant below and identical above the transition, and $\chi(u)-u\chi'(u)\ge0$ on the positive transition by convexity and the upper endpoint. Thus $(\Delta_3+1)\chi(h)=\chi''(h)|\nabla h|^2+\chi(h)-h\chi'(h)\ge0$. Continue by the constant. The equality $h_1-h_0=J$ is needed only near zero.

If $\mu$ is zero on any open subinterval, U extends there by interior elliptic regularity as a real-analytic complex Helmholtz solution. The power series $\sum a_j(z)\rho^{2j}$ has $4(j+1)^2a_{j+1}=-(\partial_z^2+1)a_j$. Vanishing on an entire open axis interval would force local and then global vanishing. Take a smaller closed interval with a strictly positive real projection on the axis. The corresponding flux for $h_0$ tends uniformly to this projection by the asymptotics. Any N positive-mass separated bumps there work. This is the regular case of R2470.

Otherwise fix an interior compact interval I of positive length. In each of $8N$ disjoint open intervals with disjoint closures inside its interior choose a nonnegative smooth bump with nonzero $\mu$ pairing. This is possible since nonnegative tests span the real test space locally by adding a sufficiently large plateau, and real tests span the complex space over $\mathbb C$. For each bump the difference of the two **complex** flux integrals for $h_1,h_0$ tends to $\langle\mu,\psi\rangle/(2\pi)$ by (I2). For all small r it has magnitude bounded below uniformly on this finite list. Therefore at least one of the two individual integrals has magnitude at least half that bound. One of $c=1,-1,i,-i$ makes its real projection at least that magnitude divided by $\sqrt2$. There are eight joint choices, so N tests work for one choice. On a subsequence of radii fix both the choice and the sublist, preserving a positive margin. This reasoning does not take limits of either individual flux integral in the singular case.

The bounds on M and P follow from (I1) and the radial asymptotics. The interval for $\tau$ is nonempty exactly when $p>5/2$. Positive powers $r^{\tau-3/p}$, $r^{2-2/p-\tau}$ and $r^{\tau-2/p}$ beat the fixed logarithms in (I3). For example $p=8/3$ allows $\tau=19/16$. The open-interval argument alone gives no endpoint assertion.

# Theorem. Excluding integrable singular limits and arbitrary finite measure sources

## statement
In three dimensions at $k=1$ take smooth bounded connected open materials $\bar A_n\subset B_n$ with connected exteriors, compact connected embedded one-sided complete walls, both rotational about the z-axis, contained in a fixed ball. Assume their Dirichlet totals for the sole plane $p_{\rm in}=e^{iz}$ with outgoing corrections have the same full complex far field within each pair. In a fixed open cylinder $0\le\rho<r_0,\ a<z<b$ assume $\bar B_n$ lies there only in $\rho\le\epsilon_n\to0$ and has a meridian crossing from a to b at positive radii $\le\epsilon_n$ staying in the closed height interval. Assume the common exterior totals converge smoothly locally on the punctured cylinder to a nonzero solution U. Use the signed flux implication below as an explicit input. Then on **no** nonempty open subinterval can U be locally $L^p$ across the axis in three-dimensional volume for any $p>5/2$. In particular its local representation there as the Helmholtz single layer of a locally finite complex axial measure plus a regular solution is impossible. No condition on shell multiplicities or real rank is needed.

## proof
We specify the input in full to separate the analytic limit argument from the first-return proof. For a fixed enclosing sphere with uniformly bounded totals, each fixed admissible h of Lemma 2 and any fixed compact height interval I, the signed flux theorem (F3) gives the following implication. There is a finite required number of tests depending only on the enclosing ball and h, independent of the length of I. For segments at $\rho=r\downarrow0$ in $G_B$ and positive-radius crossings in $\bar B$ to their left over I, conditions (I3) for real projections of the actual inner total and a uniform positive lower bound for the integrals of its flux against that many fixed separated nonnegative interior tests preclude a match sequence. In the notation of that theorem the number can be taken to be
\[
 H_0(m-1)+1,\quad m=\lfloor8V_S\rfloor+4,\quad
 H_0=\max(1,\lfloor V_S(1+2C_h/c_h)^{3/2}\rfloor),\quad V_S=4\pi S^3/3.
\]
The outer sphere estimate is the frozen R2467 part 1, using a sphere strictly enclosing both housing and cylinder.

If the claimed local integrability holds, restrict to a smaller cylinder with that property and apply Lemmas 1 and 2, taking the larger of the two required numbers. For $p=\infty$ first lower to a finite exponent. For each fixed selected $r_j$ choose $n_j>n_{j-1}$ large enough that $\epsilon_{n_j}<r_j$ and on the entire corresponding compact segment the total and first derivatives approximate the limiting data. Require both flux and quotient errors uniformly below $1/j$ there, possible because for this fixed radius the coefficients are finite. Thus M and P increase by at most $O(1/j)$ and the chosen test integrals are eventually at least $\delta$. Use $T=r_j^{-\tau}$. No limit is taken on uncontrolled moving segments. The crossing gives the required crossing on any shorter interval by taking the first hit of its upper end and the last preceding hit of its lower end. The free segment is in the own connected exterior of B and the totals agree there by Rellich and continuation. This contradicts the indicated flux implication.

For a measure source, after localization to a slightly larger compact piece the kernel $e^{i|x-y|}/(4\pi|x-y|)$ has uniformly bounded local three-dimensional $L^p$ norms for $1\le p<3$, by radial integration. Minkowski's inequality for the total variation measure gives the same finiteness for the layer, including signed, atomic and singular continuous measures. If the representation is given as a distributional source on the axis for an extension of U, subtract the appropriately signed localized fundamental solution potential (the kernel has negative unit source). The difference has zero distributional Helmholtz source in a smaller neighborhood and is regular by elliptic regularity. This justifies the regular remainder in that formulation. Taking $5/2<p<3$ yields the contradiction. No measure property of the general distribution in Lemma 1 is inferred.

# Block G

# Lemma 1. Bounded-cost access to first large values

## statement
Scale to $k=1$. Let $D_n$ be smooth connected bounded open sound-soft solids in one fixed ball, with compact connected smooth embedded one-sided complete walls, connected own exteriors and rotational invariance around the z-axis. Use their true Dirichlet totals $U_n$ for $e^{iz}$ with Sommerfeld outgoing corrections. In an open cylinder $0\le\rho<r_0,\ a<z<b$ assume $\bar D_n$ lies in $\{\rho\le\epsilon_n\}$ with $\epsilon_n\to0$ (only the portion in the cylinder is constrained). Assume smooth local convergence to $U_*$ on the punctured cylinder. Fix a ball of radius S containing the cylinder closure and the housing strictly inside it. Use from frozen R2467 the uniform outer sphere bound and the reverse disk inequality (5) in its proof, for order zero. Precisely, for each real or imaginary part V on a free meridian disk of radius b' within the ball,
\[
 \sup_{D_{b'/2}}|V|\le C\big(\sup_{D_{b'/4}}|V|+\sup_{|x|=S}|V|\big),   \tag{G1}
\]
with C independent of the disk and body.

Fix a positive transverse radial function h smooth off the axis, $h\ge c_h>0$, $0\le Lh\le C_h$, $L=\Delta_3+1$, $Lh=0$ near the axis,
$h=\log(1/\rho)+O(1)$, $\rho h'\to-1$. Such h is obtained by reduction of order from the regular $J_0$ near zero and smooth convex flattening to a positive constant. Fix $I\Subset(a,b)$ a closed interval and finitely many disjoint closed subintervals inside its interior with positive mutual and endpoint margins. Suppose $|U_*|/h$ is unbounded arbitrarily near the axis in each subinterval. Put $Q=(0,r)\times I^\circ$, $S_r=\{r\}\times I$, $A_0=\rho h^2$.

For every sufficiently small fixed r, take T sufficiently large depending on r. For all sufficiently late n there are simple polygonal paths from $S_r$ to points with $|U_n|/h=3T$ in $Q\cap G_{D_n}$, one from a height in each subinterval. Except at the initial point each lies in that free rectangle. They start horizontally to the left, are disjoint, and stay within $r/8$ in height of their individual starts. On each such path
\[
 \frac{|U_n|}{h}\le3T,\qquad
 \int_{\rm path} A_0|\nabla(U_n/h)|\,dl\le C_1 T ,                     \tag{G2}
\]
where the planar gradient may be bounded using the sum of the two real gradient norms. $C_1$ is independent of r, T and n. We may require also
\[
 \sup_{S_r}|U_n|/h<T,\quad
 \int_I A_0|\partial_\rho(U_n/h)|(r,z)dz\le T,\quad
 T c_h>\sup_{|x|=S}|U_n| .                                          \tag{G3}
\]

## proof
Choose r so small that the expanded disks below stay within the cylinder and S, and the height tubes are disjoint with positive margins. Local convergence at fixed r, including on $r/2\le\rho\le 2r$ over I and a small height margin, and the outer bound allow (G3), $T\ge1$, and $|U_n|/h<T$ on that annulus. Choose in each subinterval one fixed punctured point $(s_*,z_*)$ with $s_*<r/4$ and $|U_*|/h>4T$. Only now take n large so the quotient exceeds $3T$ at each of these points and $\epsilon_n<\min s_*/4$. Nothing is inferred about convergence on a radius moving with n.

For each start $(r,z_*)$ decrease s from r toward $s_*$. Monitor the maximum of $|U_n|/h$ over the closed meridian disk of radius $s/8$ centered at $(s,z_*)$. It varies continuously. At the first hit of $3T$, say at $s=\sigma<r/2$, join the current center to a maximizing point by a straight segment. Include the preceding horizontal path of centers. If the maximum is at the center no extra segment is needed. A nontrivial final segment cannot overlap the preceding horizontal path since earlier centers had strictly smaller values. The path has the asserted geometry and value control, since the whole last disk has the bound.

For every used center, including the last, the larger disk of radius $s/2$ is free by the choice of n. On the disk of radius $s/8$ both real components are bounded by $C T h(s)$ by radial comparability. Apply (G1) with $b'=s/2$ to get the same type of bound on the disk of radius $s/4$. This is **one** application per center, with no multiplication of constants down the chain. The corresponding three-dimensional balls of radius comparable to s around the smaller disk are free with this bound by axial symmetry. The scaled interior gradient estimate gives $|\nabla U_n|\le C T h(s)/s$ there. Since $|\rho h'|$ is bounded near zero,
$A_0|\nabla(U_n/h)|\le C T h(s)^2$ on the small disk. Integrate on the centers and the last segment. The cost is at most
\[
 C T\left(\int_0^r h(s)^2 ds+\sigma h(\sigma)^2\right),
\]
bounded by $C_1 T$ uniformly. In particular no exponent from iterating (G1) is used.

# Lemma 2. Multiple contacts at a common level

## statement
Keep the fixed ball and h, writing
\[
 V_S=4\pi S^3/3,\quad d_0=(1+2C_h/c_h)^{-3/2},\quad
 H=\max(1,\lfloor V_S/d_0\rfloor),\quad m=\lfloor8V_S\rfloor+4,\quad
 N=H(m-1)+1.
\]
Take one of the bodies and choose $v=\Re(cU_n)$ with $c\in\{1,-1,i,-i\}$, $w=v/h$. Assume (G3). Suppose N of the paths described in Lemma 1 have $w\le-2T$ at their terminal points, have disjoint height tubes of radius $r/8$ about starts of fixed separation at least $\Delta$ from one another and the endpoints of I, and $r<\Delta$. Then
\[
 (\Delta/2)^2\le
 C_2 |I|\int_0^r\frac{d\rho}{\rho h^2} ,                              \tag{G4}
\]
where $C_2$ depends only on h, S and $C_1$. This applies even if paths repeatedly enter and leave a given sign or level.

## proof
In the free positive-radius meridian,
$\operatorname{div}(A_0\nabla w)=-\rho v Lh$.
Coarea by exhaustion and Sard give a regular level $-t$, $T<t<4T/3$, with
\[
 \int_{Q\cap G_{D_n}\cap\{w=-t\}}\frac{dl}{A_0|\nabla w|}
               \le\frac{4|I|}{T}\int_0^r A_0^{-1}d\rho .
\]
Choose it also transverse to every open straight path piece and different from vertex values, by the one-dimensional Sard theorem. The compact paths then have only finitely many contacts. The level is chosen regular on the whole open meridian fluid off the axis, not only in Q.

Every component of $\{w<-t\}$ in that fluid inside radius S containing an endpoint stays away from the axis, wall and sphere by individual boundedness, the zero trace and (G3). Its rotational volume is at least $d_0$. Indeed $Y=-v-th$ in that rotation has zero boundary values and supremum $K\ge 2T c_h/3$ and $t/K\le 2/c_h$. The equation $-\Delta_3Y=Y+t Lh$ and Newton comparison give
$K\le (K+t C_h)V^{2/3}$ for volume V, proving the count. Here the supremum of the Newton potential of a set of volume V is at most $V^{2/3}$, by splitting the kernel $1/(4\pi|x|)$ at $V^{1/3}$. This argument works on arbitrary bounded open components by continuity and the maximum principle.

Select m paths ending in the same such component O. On each path keep the prefix up to its **first** contact with $\bar O$. The contact is an entry into O, because it is transverse at a regular level, with the adjacent negative side locally belonging to O. These prefixes are disjoint and their interiors avoid O. They may cross the same level elsewhere on the boundaries of other components. Join the contacts by an embedded tree, except for those leaves lying entirely in O, with a small initial continuation along each path into O. To construct it take short disjoint continuations and connect their inner endpoints by polygonal paths in O. After subdivision at intersections and trimming cycles and redundant leaves, a finite tree remains, retaining a short initial part at each leaf since no other connecting path hits the leaf. One may choose the polygonal paths in general position to avoid overlaps. No tree edge meets $S_r$, where $|w|<T$, or the interiors of the prefixes. Attaching the prefixes makes a tree with leaves at the ordered starts.

For each consecutive pair take their tree path and the vertical interval between their starts, making a Jordan curve. Choose its side on the sphere with infinity added locally left of the vertical interval. Every other start lies on the other side, as a small detour to the right of the segment connects it to the right side without hitting the curve. Here compactness away from the starts and the initial leftward segments justify the detour even if the tree goes around the ends of $S_r$. No extra branch can enter the selected side, since it would have to end at another start there or form a cycle. No other interval lies there. Thus these are distinct faces of the embedded graph, with disjoint interiors. Drop at most one unbounded face. Bounded faces are contained in the positive-radius half-disk by convexity. The connected meridian projection of the closed material misses the graph by rotational invariance, so discard at most one more face. At least $m-3>8V_S$ faces remain, with disjoint rotational volumes. Some G has rotational volume $V<1/8$ and closure compactly inside the positive-radius fluid.

On its boundary $w\le3T$ by (G2), (G3) and the negative tree. The supremum K of $(v-3Th)_+$ satisfies $K\le (K+3T C_h)V^{2/3}$ by the same Newton comparison on the positivity set. Hence $v_+\le 3T(h+C_h)$. Integrate the divergence identity over $G\cap\{w>-t\}$. The level flux out is negative. The two prefixes cost at most $2C_1T$ in absolute value by (G2), and the vertical interval costs at most T by (G3). No other tree piece is above the level. Using $Lh\ge0$ gives
\[
 \int_{G\cap\{w=-t\}} A_0|\nabla w|\,dl
 \le T(1+2C_1+3B),\qquad B=\iint_{\rho^2+z^2<S^2,\ \rho>0}\rho(h+C_h)Lh\,d\rho dz<\infty .
\]
The integration uses a compact regular level with finitely many transverse boundary contacts and piecewise smooth boundary.

Each of the two prefixes contributes an **odd** number of contacts, including its last, because it starts above the level and continues across the last contact below it along the retained edge. No other boundary piece contributes contacts. The compact one-dimensional regular level in the closed face pairs boundary contacts by arcs. An odd count on each side forces at least one arc joining distinct prefixes. Both endpoint heights lie within $r/8$ of their respective starts. The arc avoids the axis and cannot exit Q on the right. It must have length at least $\Delta/2$ inside Q, whether it stays or leaves by a horizontal edge. Cauchy-Schwarz with the coarea and flux bounds proves (G4) with $C_2=4(1+2C_1+3B)$.

# Theorem. Logarithmic control off a finite set of heights

## statement
Under the single-body hypotheses of Lemma 1 and its stated frozen R2467 estimates, all but at most $4(N-1)$ heights in $(a,b)$ have a neighborhood on which
\[
                    |U_*(\rho,z)|\le C(1+\log(1/\rho))
\]
for sufficiently small positive $\rho$, with N as in Lemma 2. The constant and neighborhood can depend on the height. No sign, crossing, spectral or matching hypothesis is required. This is a bound on the limiting field, with no assertion on the innermost moving tubes.

## proof
If there are $4(N-1)+1$ bad heights choose disjoint compact windows about these heights with positive margins inside one compact interval I in the open interval. Badness gives the unbounded quotient required in Lemma 1 in every such window, arbitrarily near the axis, by comparability of h to $1+\log(1/\rho)$. Fix the positive separation $\Delta$ given by the windows and endpoints. For arbitrarily small fixed r apply Lemma 1 in all the windows, choosing T after r and n last. At each endpoint where the complex quotient has modulus $3T$, one of four fixed projections is at most $-3T/\sqrt2<-2T$. At least N paths have the same choice. Lemma 2 applies, contradicting (G4) as $r$ decreases since $\int_0^r A_0^{-1}=O(1/\log(1/r))$. This proves the claim.

# Theorem. Combined axial exclusion and fixed-window use

## statement
Use the following frozen estimates from R2467 (commit 7719f7e23b17d41fba027105a40035fef4d4c543). They are the uniform far-end and outer sphere bounds for a housed rotational body, compactness on the unbounded component of the complement of a Hausdorff limit of the closed bodies, and the order-zero reverse estimate (G1) from its proof. Blocks F, I and G above use local lemma numbers. The only conditional signed-flux input of Block I is supplied by Block F.

Fix $k>0$ and a unit direction d. Use the sole plane $e^{ikd\cdot x}$ with coefficient one. The open materials are nonempty, bounded, connected, have compact connected embedded one-sided smooth complete walls and connected own exteriors. Their exterior Dirichlet totals have outgoing scattered parts. Suppose $\bar A\subset B$, A is rotational about a fixed axis parallel to d and meets it in open material, and the two complete complex far fields agree. Then B is coaxial, meets the axis, and the number of axial Dirichlet shell eigenvalues strictly below $k^2$ with multiplicity is at least one.

Take any sequence of such matches in a fixed ball. In a fixed open circular cylinder about this axis, assume the portion of each closed B is confined to $\rho\le\epsilon_n\to0$ and has a positive-radius crossing between the end heights within that thin tube. It is impossible that the common totals converge smoothly locally on the punctured cylinder to a nonzero solution, including any singular one. In particular there cannot be such a sequence when the punctured cylinder belongs to the unbounded exterior of a Hausdorff limit of the closed outer materials along a subsequence. This proof imposes no shell spectral hypothesis. It gives no decision on two lower values for unrestricted geometries.

At a single candidate the signed inequalities (F3) can be checked on $U_B$ alone, once A is assumed to match. They apply in particular to the family of thin capped cylinders described in the proof, at one fixed testing radius, even with both signs of the entry flux on the segment.

## proof
Use the origin of the axial line at height $d\cdot x=0$ and rotate to $d=e_z$, then scale lengths by k to reduce to frequency one. The real pressure projections or eigenvalue order are unaffected by positive length rescaling. Exterior uniqueness gives axial symmetry of $U_A$. Rellich and continuation give $U_A=U_B$ outside B. Thus the rotational generator annihilates $U_B$ and is tangent to its wall at every point of nonzero pressure by the zero trace. Such points are dense since an open zero Cauchy patch would give a free local solution by zero extension and then a vanishing exterior total, impossible at infinity. The rotational flow preserves the compact wall and its bounded side, so B is coaxial and meets the axis by containment. The shell is connected because each of its points connects to the connected inner collar of the B wall along an exterior path for A toward infinity up to first exit. The two real components of the shell total are independent axial Dirichlet modes, since a real dependence would continue outside A and contradict the incident oscillation on the distant axis. The simple positive ground state on the shell is axial by rotation invariance. Hence at least one value lies strictly below the double or higher level.

Choose a large fixed sphere strictly enclosing both the housing and the cylinder. The two h in I meet all requirements of F and G. R2467 supplies uniform sphere data. Apply G to the single outer body with the common limit. A compact subinterval of positive length in some good neighborhood has at most logarithmic growth on a smaller punctured cylinder. This gives three-dimensional local $L^{8/3}$ across the axis there, since $\int_0^s \rho(1+|\log\rho|)^{8/3}d\rho<\infty$. Nontriviality persists by continuation. Shorten the crossing as in I. The finite count of F depends on the sphere and h, not on the interval length. The theorem of F proves the implication used in I including the fixed count, positive tests and actual free segment data. Thus I contradicts this integrability. This also explains why the power threshold in I alone is not needed as an extra assumption in the combined theorem.

For the stated Hausdorff case R2467 on the unbounded component gives subsequential smooth convergence and a limiting unit plane plus outgoing correction at infinity. The limit is nonzero there, hence nonzero on the punctured cylinder. In an isolated limiting cavity no such nontriviality is inferred here. The argument does not use the prior scale-independent annulus exclusion.

Here is a concrete fixed-radius test on actual single bodies with no preselected matching field. Still at frequency one take $I=[2\pi,4\pi]$ and a closed axial segment $K=[0,5\pi]e_z$. Let B tend to K inside tubes of vanishing radius, with fixed sphere S enclosing K with clearance and B containing the axis interval from $\pi$ to $9\pi/2$ in open material. For example take prolate ellipsoids with the two poles of K and equatorial radius tending to zero. A positive-radius crossing over I exists by compactness of that interior axial interval for each B. A fixed free segment at positive radius r is eventually in $G_B$. The true totals converge smoothly on compact sets off K to $e^{iz}$. Indeed extend by zero inside B on the enclosing ball. Use the exterior outgoing map $\Lambda$ of its sphere and the weak form
\[
 \int(\nabla U\cdot\nabla\bar v-U\bar v)-\langle\Lambda U,v\rangle
                =\langle(\partial_r-\Lambda)p,v\rangle
\]
on $H^1$ tests vanishing in B. Here the radial derivative in the sphere term is spherical. The map is bounded $H^{1/2}\to H^{-1/2}$ with nonpositive real part by the standard spherical Hankel multipliers (also R2467). In the limit tests vanishing near K are dense among all $H^1$ tests: for a smooth test first cut off the whole axis logarithmically between radii $s^2,s$ at energy cost $O(1/|\log s|)$, then approximate. If norms were unbounded, after normalization a weak limit solves the homogeneous whole-ball outgoing problem and is zero. Compact volume and trace $L^2$ convergence and the real part tested with the normalized solution contradict norm one. The bounded unnormalized limits therefore solve the free problem with the given right side and equal p. Interior estimates give the asserted convergence.

Take $c=1$. On the fixed free segment the limiting trace has $\lambda=-r h'(r)\cos z$ and $v/h=\cos z/h(r)$. Fix the finite N from F using S. One may choose N separated unit-mass nonnegative smooth tests with cosine integral greater than $1/2$, including one whose support meets both signs: concentrate most of its mass near the left end of I and a small amount beyond $5\pi/2$, and place the remaining finite list in a small interior interval near $4\pi$. Their positive separation and derivative norms are fixed. The limiting M and P stay bounded as $r\downarrow0$. Take $T=r^{-1}$, then fix r sufficiently small so that the strict inequalities in (F3) hold with margin for the limiting data, using a sphere bound larger than the free one. The tests retain their signs and margins for each sufficiently thin B by convergence at this fixed r. The same holds for the sphere bound. In a match all these data are the actual A data too, contradiction. This example demonstrates the finite test including signed entry flux. No novelty for exclusion of that geometry over earlier geometric results is asserted.


Use AGENTS.md to verify the above proof for the statement.