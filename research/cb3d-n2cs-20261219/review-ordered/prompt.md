Run_id: 20261219T025200Z_6956e94b314e. Statement: Under K1 the matrix and sign conclusions of K2 hold. At any fixed $k>0$ choose two reference walls from (K3) enclosing strictly nested bodies. For example use the same axial center and any $2<a_A<a_B$. There are positive inclusion tolerances as in K4 on both walls such that no nested pair within them can satisfy all the matching and pressure hypotheses of K1. The exclusion allows arbitrary folds and applies to both real ranks. On the exact same-center reference pair for sufficiently large parameters, either unknown orientation of a short wall can also be contradicted by a finite complex difference of dephased rows with both observations inside the inner material.. Proof:
# Lemma K1. What passes between walls

## statement

For nested assertions take bounded nonempty connected smooth open sound-soft materials $\bar A\subset B$ with compact connected embedded one-sided complete walls and connected own exteriors. Both are rotational about the z-axis and meet it in open material. Fix $k>0$ and the sole incident plane $p=e^{ikz}$. The Dirichlet totals $U_D$ have Sommerfeld outgoing scattered parts with identical complete complex far fields. Write $\gamma_D$ for material-outward derivative, $q_D=\gamma_D U_D$. For ordered-sign conclusions take as inputs the frozen one-lower-level properties: continuous nonzero pressures with strictly monotone phase lifts of signs $\sigma_D$ from lower to upper pole, spans $\ell_A+\ell_B<2\pi$, and $\sigma_A=-\sigma_B$.

Use normalized cumulative area t in this order, $d\sigma=|\partial D|dt$. Write $S_D$ for the layer with kernel $e^{ik|x-y|}/(4\pi|x-y|)$, $K_D(x,t)$ for its circular average in source azimuth. Use bilinear integration. With observations on the other wall or in the open material A, put
\[
 L_{D,x}(t)=e^{-ikz_x}K_D(x,t)-e^{-ikz_{x_0}}K_D(x_0,t).
\]
Then
\[
 S_D q_D=p\quad\text{on both walls and in }A,\qquad
 \int q_D L_{D,x}\,d\sigma=0.                                      \tag{K1}
\]
Under the extra rank-one hypothesis
$\alpha U_A|_{B\setminus\bar A}=W+i(\beta v+\gamma W)$ with real axial Dirichlet shell modes $W,v$, real $\beta\ne0,\gamma$, $|\alpha|=1$, and zero far transform for $\gamma_D W$, one also has on the other wall
\[
 S_D\gamma_D W=0,\qquad S_D\gamma_D v=-i\alpha p/\beta.             \tag{K2}
\]

## proof

The orbit quotient of the connected compact wall is a closed arc even with folds. There are interval charts off the axis, and half-interval charts at poles since the invariant tangent plane there must be horizontal. Boundedness and meeting the axis give poles. The area element after circular integration is $2\pi\rho\,dl$ in arclength l. The mean in $K_D$ divides the circular integral by $2\pi$ and retains the single $1/(4\pi)$ in the kernel.

Rellich's lemma and exterior continuation give equality outside B. Extending each total by zero through its own material gives distributional source $q_D\,dS$ for $\Delta+k^2$. Thus $U_D^0=p-S_Dq_D$ by uniqueness for an entire outgoing solution, with continuous trace. For source B both walls and A are covered by the interior identity and continuity. For source A use the same argument in A and equality of exterior totals up to B to get its trace on B. This proves (K1). In particular in the single-body problem the same dephased vanishing applies for observations in its own interior. With an added axial Herglotz incidence H the same match argument gives the extra term $e^{-ikz_x}H(x)-e^{-ikz_{x_0}}H(x_0)$ in place of zero. Nonaxial loads generally require unaveraged kernels.

For a shell mode $\xi$ zero extension gives $\xi^0=S_B\gamma_B\xi-S_A\gamma_A\xi$ by the signs of the two source distributions. The far transform at D is $-(4\pi)^{-1}\int e^{-ik\omega\cdot y}\gamma_D\xi\,dS$. Its vanishing for W gives a vanishing outgoing layer in the whole exterior of either source. Thus for source A its trace on B vanishes, while for source B its layer equals W on the shell and vanishes on A's wall by continuity. The derivatives of $U_A$ across B agree with $q_B$. Substitution in (K1) proves (K2). This second conclusion is for cross-wall observations.

# Lemma K2. Imaginary ordered kernel

## statement

For a complex function a, put $d_a(t,t')=\Im(\bar a(t)a(t'))$. For any finite list of smooth rows $L_j$ formed as in K1, set
\[
 \mathcal K_{ij}=\int_{t<t'} d_q(t,t')
 \frac{\overline{L_i(t)}L_j(t')-\overline{L_i(t')}L_j(t)}{2i}
      \,d\sigma(t)d\sigma(t'),\qquad
 b_j=\int\bar q L_j\,d\sigma .
\]
Then $\mathcal K=b^*b/4$ with b a row. This positive semidefinite matrix has rank at most one. For the same interior list in A, it is identical on both walls. Under (K2) the matrix for a cross-wall list is zero. On a wall with strictly monotone phase of span $\ell_D\le\pi$, a complex combination F of the rows with $\sigma_D d_F\le0$ throughout the ordered triangle and strictly negative on an open set is impossible. The same rules apply to first axial observation derivatives in A, by limits.

## proof

Splitting the square over the two triangles and exchanging the variables gives
\[
 |\int\bar q F\,d\sigma|^2-|\int q F\,d\sigma|^2
   =4\int_{t<t'}d_q d_F\,d\sigma d\sigma'.
\]
Indeed for $a=\bar q(t)q(t'), b'=\bar F(t)F(t')$ the difference integrand is $2\Re(a\bar b'-ab')$. By (K1) the second square is zero on the complex span. Applying the equality to arbitrary coefficient columns gives the matrix identity. For $\bar u=\overline{U_A|_{B\setminus\bar A}}$, the shell extension formula uses the same outgoing layers with loads $\bar q_D$. It yields $S_A\bar q_A=S_B\bar q_B$ in A, whence equality of b. In (K2) each of the real pressure columns separately annihilates the cross-wall differences. Thus b vanishes there. At either rank on a short or semicircular wall, $\sigma_D d_q$ is positive for $0<t<t'<1$. The asserted sign of $d_F$ would yield a negative square. All derivative limits used here are smooth by separation. In particular, when both spans are at most $\pi$ and a common interior list gives a combination with the same strict order sign on both walls, their opposite pressure orientations are impossible. No general vanishing of $\int q\bar F$ was used.

# Lemma K3. A phase surface and opposite ordered signs

## statement

Use any point $ce_z$ inside a material. On its wall set $r=|y-ce_z|$, $w=(y_3-c)/r$ and $u=kr$. The axial derivative with respect to the observation height of the dephased kernel is
\[
 F_c(y)=\partial_c\left(e^{-ikc}\frac{e^{ikr}}{4\pi r}\right)
       =\frac{e^{ik(r-c)}}{4\pi r^2}\{w-iu(1+w)\}.
\]
On a sphere centered there $d_{F_c}$ is positive on ordered pairs. The following nonspherical levels allow both signs with two different probes.

Write $\psi(u,w)=\arg(w-iu(1+w))$ continuously in $[-\pi,0]$, taking $-\pi$ at $w=-1$. For any $a>2$, the equation
\[
             u+\psi(u,w)=a                                           \tag{K3}
\]
defines a positive smooth radial graph $u=U_a(w)$ for $-1\le w\le1$. Its complete wall, bounding the body $D_a(c)$ about $ce_z$, supports a strictly positive constant-phase multiple of $F_c$. For all sufficiently large $a$, at fixed points y of this wall the rows $F_{c+\delta/k}$ and $F_{c-\delta/k}$ have respectively strictly negative and strictly positive ordered determinants for every sufficiently small $\delta>0$. Both signs also occur for finite differences of dephased observations inside that material.

## proof

The derivative formula follows from $\partial_c r=-w$. On the centered sphere the wedge of the bracketed terms is $u(w'-w)>0$ since w increases. For (K3) use $D=w^2+u^2(1+w)^2$. Then
\[
 \partial_u(u+\psi)=1-w(1+w)/D>0,\qquad
 \partial_w\psi=u/D
\]
on $u\ge a$, by separating $w\le0$ from $w>0$. At $u=a$ the left side of (K3) is below a, and at $u=a+\pi$ it is at least a. There are no smaller positive solutions since $\psi<0$. The locally smooth argument at the south endpoint is taken through $-\pi$. Thus the graph is smooth through both poles, strictly decreasing in w, with
\[
 U_a'=-u/(u^2(1+w)^2-w).
\]
It bounds a smooth star-shaped body with connected wall and exterior, with the indicated order. The phase of $F_c$ is $a-kc$. This body is not a sphere even with shifted center. The radial derivative at $w=-1$ equals $-U_a(-1)$. For a sphere containing the origin of radial coordinates, with center displaced by signed distance h and radius R in dimensionless units, the radius is $h w+\sqrt{R^2-h^2(1-w^2)}$. Its derivative divided by the radius at $-1$ is $h/R>-1$.

Moving the observation height by $\delta/k$, keeping y fixed and omitting the constant phase $-k(c+\delta/k)$, the derivative of the phase with respect to $\delta$ at zero is
\[
 g_a(w)=-w+\frac{(1+w)(w^2+w-1)}{D}.
\]
Indeed the derivatives of u and w are $-w,-(1-w^2)/u$. We check $g_a'<-1/2$ uniformly for large a. On any sequence $a\to\infty$ take a subsequence on which $x=u(1+w)$ tends to $x_0\in[0,\infty]$. Put $B=(1+w)(w^2+w-1)$, so
\[
 g_a'=-1+B'/D-B D'/D^2,\qquad
 D'=2w+2ux-2x^2/(x^2-w).
\]
If x tends to infinity, $B'=O(1)$, $B=O(x/u)$ and the last two terms in $g_a'$ tend to zero. If x stays bounded then $w\to-1$, $D\to1+x_0^2$, $B'\to-1$, $u B\to-x_0$, $D'/u\to 2x_0$. The limit is $-1+(x_0^2-1)/(1+x_0^2)^2\le-7/8$. This proves the uniform assertion by contradiction. For each fixed such a the nonzero row depends smoothly on the displacement and w including the endpoints. Its phase lift has derivative in w of sign $-\operatorname{sign}\delta$ for small nonzero displacement by the uniform first variation and compactness. Its span is then less than $\pi$ by continuity from a constant phase. This gives the two signs. Approximate the derivative at the displaced point by an actual difference quotient. This converges in $C^1$ in w, preserving the strict derivative sign, nonvanishing and span. The difference of dephased observations is a difference of rows with any fixed interior anchor. No conjugation of rows is involved.

# Lemma K4. Persistence of phase exclusion without derivative control

## statement

Suppose the physical pressure q of a fixed smooth material D as above is not contained in any closed half-plane through zero. Then the same holds for all such smooth materials between the inner and outer parallel sets at sufficiently small distance. Here the inner set consists of material points at distance greater than the specified distance from the wall, and the outer set consists of points at less than that distance from the closed material. No joint regularity bound is required.

## proof

We detail the weak stability argument used in the frozen review-moments, Lemma 3, at commit 58a07cca764548aefdba7c7519983566d4cab2be. Suppose $D_j$ is a sequence in such inclusions with distances tending to zero. On a fixed enclosing ball with a common free collar let $U_j$ be the physical totals extended by zero. They converge weakly in $H^1$ to the corresponding U. To see this use the exact outgoing spherical Dirichlet-to-Neumann map T on the boundary sphere of radius R. This map $H^{1/2}\to H^{-1/2}$ is bounded with real part bounded above in the $L^2$ form. Indeed on degree l its eigenvalue is $k(h_l^{(1)})'(kR)/h_l^{(1)}(kR)=-(l+1)/R+O(1)$ from the usual fixed-positive-argument large-order spherical Hankel asymptotics and the derivative recurrence. The denominator never vanishes by the real Bessel Wronskian. The weak equation for all $H^1$ tests vanishing inside $D_j$ has form
\[
 \int(\nabla U_j\cdot\nabla\bar v-k^2 U_j\bar v)
      -\langle TU_j,v\rangle=\langle\partial_r p-Tp,v\rangle ,
\]
where boundary pairings use traces and conjugate the second slot. The real quadratic form plus a fixed multiple of the volume $L^2$ norm squared controls the squared $H^1$ norm uniformly by the trace inequality on the enclosing ball.

If the norms were unbounded, divide by them along a divergent subsequence. A weak $H^1$ and strong $L^2$ limit of the normalized functions vanishes inside D by the inner inclusions. Test first away from $\bar D$ allowing nonzero trace at the outer sphere, then use density for the smooth limiting inner wall. This gives the homogeneous outgoing exterior problem by attachment of the exterior outgoing spherical extension. Exterior uniqueness gives zero, contradicting the coercive estimate with normalized tests and right sides tending to zero. With bounded norms the same limit procedure gives the unique physical U, proving the asserted convergence.

In particular the complex distributions $q_j\,dS_j=(\Delta+k^2)U_j$ converge to $q\,dS$ inside the enclosing ball. If $\Re(\zeta_j q_j)\ge0$ with unit $\zeta_j$, pass to a subsequence converging to a unit $\zeta$. Testing with every nonnegative smooth compactly supported function gives $\Re(\zeta q)\ge0$ on the reference wall by continuity, impossible. This proof does not transport a derivative sign or the meridian order through a fold.

# Theorem. Ordered tests and an exclusion at both ranks

## statement
Under K1 the matrix and sign conclusions of K2 hold. At any fixed $k>0$ choose two reference walls from (K3) enclosing strictly nested bodies. For example use the same axial center and any $2<a_A<a_B$. There are positive inclusion tolerances as in K4 on both walls such that no nested pair within them can satisfy all the matching and pressure hypotheses of K1. The exclusion allows arbitrary folds and applies to both real ranks. On the exact same-center reference pair for sufficiently large parameters, either unknown orientation of a short wall can also be contradicted by a finite complex difference of dephased rows with both observations inside the inner material.

## proof

For each single reference wall by (K1) in its own interior and differentiation, $\int q F_c\,d\sigma=0$. The rotation $e^{-i(a-kc)}F_c$ is strictly positive everywhere. Thus if $\Re(\zeta q)\ge0$ for unit $\zeta$ it must vanish identically. The real Helmholtz solution $\Re(\zeta U)$ then has zero Cauchy data, so by zero extension and interior analyticity it vanishes in the exterior. This is impossible by the plane along the remote axis and decay of the scattered field. K4 therefore excludes a closed half-plane on each perturbed wall. But the pressure hypotheses force at least one arc to have span less than $\pi$, contained strictly in a half-plane. For same-center references strict nesting follows from the positive u derivative in K3. At large parameters K3 supplies either required determinant sign using arbitrarily small shifts and differences, inside both bodies. K2 gives the alternative contradiction. The examples verify the geometry only, with no prescribed shell eigenvalue assertion. The estimates are single-plane obstructions, not a test that is known to succeed on arbitrary walls.


Use AGENTS.md to verify the above proof for the statement.