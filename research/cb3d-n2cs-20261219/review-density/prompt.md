Run_id: 20261219T025026Z_b3e6a0a17248. Statement: For the calibrated rank-one pair in Lemma 1 the closure alternatives (D6) of Lemma 5 hold separately on each source wall in its own normalized area parameter, including folded meridians. There are $m_D-1$ and $m_E-1$ supplementary real rows, both lists empty for two simple axial interior eigenvalues at $k^2$. On a nonmatch, for each wall $\mathcal T_D$ contains a strictly positive function or a strictly increasing function with strictly positive derivative and opposite endpoint signs.

For the two-wall equivalence also use the following frozen input, required only if there is a match. The matched pressure $q_D=\gamma_D(U_A|_\Omega)$ is everywhere nonzero including poles, its continuous phase lift is strictly monotone along each meridian, and the two absolute spans satisfy $\ell_A+\ell_B<2\pi$. Under these hypotheses nonmatch is equivalent to the existence **on both source walls separately** of a nonzero function in $\mathcal T_D$ with at most one sign change. On a match, a wall of span at most $\pi$ admits no such function, whereas a wall of span greater than $\pi$ admits even a strictly positive function in $\mathcal T_D$. Each witness uses finitely many rows. No uniform bound on their number or derivative orders is asserted.. Proof:
# Lemma 1. The calibrated pair and both directions of observation

## statement

Fix $k>0$ and choose the common axis as the $z$ axis, with incident direction $e_z$ and incident field $p=e^{ikz}$ of coefficient one. Let $A,B$ be bounded nonempty connected open sound-soft materials, $\overline A\subset B$, invariant under rotations about this axis, meeting it in open material, with compact connected smooth embedded one-sided walls and connected exteriors $G_D=\mathbb R^3\setminus\overline D$. A match means that the exterior Helmholtz totals $U_D$ with zero Dirichlet traces and Sommerfeld outgoing $U_D-p$ have identical full complex far fields. Write $\Omega=B\setminus\overline A$. Let $V$ be the full real axial Dirichlet eigenspace of the shell at $k^2$ and suppose $\dim V=2$. The directions of $\gamma_D$, the shell normal derivatives, are outward from each material.

Assume the real-linear map
\[
 g_\xi(\omega)=-\frac{1}{4\pi}\int_{\partial D}e^{-ik\omega\cdot y}\gamma_D\xi(y)\,dS_y,\qquad |\omega|=1
\]
on $V$ has real rank one. Write $S_D=C_D+iJ_D$ for the outgoing layer of $\Phi(x,y)=e^{ik|x-y|}/(4\pi |x-y|)$, split into cosine and sine kernels. Take a real basis $(W,v)$ of $V$ with $g_W=0$, $r_D=\gamma_D W$, $s_D=\gamma_D v$. Assume the calibrated identity
\[
 W=P+\beta J_Ds_D\ \text{ in }\Omega,\qquad P=\Re(\alpha p),\quad Q=\Im(\alpha p),\qquad |\alpha|=1,\quad \beta\in\mathbb R\setminus\{0\}.                    \tag{D1}
\]
All these are candidate hypotheses. We have not assumed a match. The right side extends $W$ to a real entire axial Helmholtz solution. Put
\[
                     L=Q-\beta C_Bs_B\quad\text{in }B.
\]
A match is equivalent to $L=\gamma W$ throughout $B$ for some real $\gamma$. Then $\alpha U_A=W+i(\beta v+\gamma W)$ on $\Omega$. In either order $(D,E)=(A,B),(B,A)$ one always has $S_D r_D=0$ on $\partial E$, and on a match
\[
               S_Ds_D=-i\alpha p/\beta\quad\text{on }\partial E .     \tag{D2}
\]

## proof

Here are the details of the frozen companion argument (58a07cca764548aefdba7c7519983566d4cab2be, research/cb3d-n2vc-20261218/review-companion/manuscript.md, Lemma 1). Rotation averaging promotes axial weak solutions to the full Helmholtz equation, and smooth Dirichlet regularity applies. The shell is connected, since in $G_A$ every shell point has a path to infinity which up to its first exit from $B$ reaches the connected interior collar of $\partial B$. Green's formula against each plane shows $g_\xi$ is independent of the wall. For the zero extension,
\[
                 \xi^0=S_B\gamma_B\xi-S_A\gamma_A\xi.              \tag{D3}
\]
Both sides have source $\gamma_A\xi\,dS_A-\gamma_B\xi\,dS_B$ under $\Delta+k^2$ and their difference is entire outgoing, hence zero. Smooth-density layers are continuous, with exterior minus interior material-normal derivative equal to minus the density, by the distributional equation and the usual single-layer trace formula. In particular $C_A s_A=C_B s_B$ in $A$ and on both walls. In the open shell their difference in the opposite order is $v$. The spherical mean formula
\[
 \frac{\sin(k|x-y|)}{4\pi |x-y|}=\frac{k}{16\pi^2}\int_{S^2}e^{ik\omega\cdot(x-y)}\,d\omega
\]
shows $J_D\gamma_D\xi=-(k/4\pi)\int_{S^2} e^{ik\omega\cdot x}g_\xi(\omega)\,d\omega$, common to the two walls. In particular $J_Dr_D=0$, and $S_D r_D=0$ in $G_D$ by Rellich and continuation. Identity (D1) gives the claimed extension with zero traces on both walls. Its zero extension from inside $D$ is $S_D r_D$ by Green's formula. Thus for source $A$ the other wall is in the zero exterior. For source $B$ the other wall is inside $B$, where this layer equals $W$. Both give zero on the other wall.

For a match Rellich and continuation give $U_A=U_B$ in $G_B$. The two components of $u=U_A|_\Omega$ span $V$ since any nontrivial real relation would extend to $G_A$ and contradict the sinusoidal incident term on the distant axis. Choose a unit $\alpha'$ with $\Re(\alpha'u)=cW$ and write $\Im(\alpha'u)=b v+a W$ for real $c,b,a$, $cb\ne0$. Zero extension from each exterior gives
\[
             \alpha' U_D^0=\alpha' p-S_D[c r_D+i(b s_D+a r_D)] .
\]
Indeed the source of the extended total is the positive material-normal derivative on the wall. For $B$ this is computed from the shell since $U_A$ is smooth across $\partial B$. In the shell, using $D=A$ and taking real parts gives $cW=\Re(\alpha'p)+bJ_As_A$. This identity extends to all space. Comparing distant axial sinusoidal terms in (D1), since the sine layers decay, gives $\alpha'=c\alpha$. Also $J_As_A$ is nonzero as a function. Otherwise the real-density outgoing layer $S_As_A$ is real in the exterior and has zero imaginary flux, forcing zero far field and contradicting $g_v\ne0$. Hence $b=c\beta$. Taking imaginary parts inside $B$ for source $B$ now gives $L=(a/c)W$. Evaluating on either wall and using the zero trace of $W$ gives (D2).

Conversely if $L=\gamma W$, set $\xi=W+i(\beta v+\gamma W)$ on the shell. In $B$ one has
\[
 S_B\gamma_B\xi=W-\beta J_Bs_B+i(\beta C_Bs_B+\gamma W)=\alpha p .
\]
By (D3) the A layer is $\alpha p$ in $A$, equals $\alpha p-\xi$ on the shell, and agrees with the B layer in $G_B$. Therefore $p-\bar\alpha S_D\gamma_D\xi$ in each exterior is the physical total by continuity and exterior uniqueness. They agree in $G_B$.

# Lemma 2. Geometry of the parameter and the test space

## statement

Use the hypotheses of Lemma 1. Each wall is real analytic. On its meridian let $t\in[0,1]$ be the area swept from the southern pole divided by the full surface area, with
$d\sigma_D=|\partial D|\,dt$ for integration of axial functions. Every smooth axial wall function gives a smooth function of $t$ up to both endpoints. For
\[
 K_D(x,t)=\frac1{2\pi}\int_0^{2\pi}\Phi(x,y_D(t,\varphi))\,d\varphi,\qquad
 X=C^1([0,1];\mathbb R)
\]
and $h\in X^*$, extend $h$ complex-linearly to complex test functions. Set $S_Dh(x)=h(K_D(x,\cdot))$ off $\partial D$, and similarly for the component kernels, with the sine component also defined through the wall. This is the layer of a finite-order axial real distribution supported on the wall, and $h$ is recovered faithfully. Smooth densities $a$ act on $F$ by $\int aF\,d\sigma_D$.

Fix $x_0\in\partial E$ and define
\[
 L_{D,x}=p(x)^{-1} K_D(x,\cdot)-p(x_0)^{-1}K_D(x_0,\cdot),\qquad
 c(h)=p(x_0)^{-1}S_Dh(x_0).
\]
Annihilation of both real and imaginary parts for all $x\in\partial E$ is equivalent to $S_Dh=c(h)p$ on $\partial E$. One may equivalently test only a nonempty open meridian subarc, or just all positive-order meridian arclength derivatives of $p(x)^{-1} K_D(x,\cdot)$ at one point of the open generating arc.

## proof

The meridian is a single compact smooth arc. Indeed the connected wall projects to a connected one-manifold in the closed meridian half-plane, locally an arc by transversality off the axis and a half-arc at an axis point, since the tangent plane there is horizontal by invariance. There are axis points by boundedness and the open axis intersection. Thus there are exactly two endpoints.

To justify analyticity without assuming a match we use the entire $W$ of (D1), adapting the tangent calculation of frozen review-rank (research/cb3d-n2of-20261218, Lemma 3). At a positive-radius wall point, the lowest nonzero meridian Taylor term of $W$ is a homogeneous harmonic polynomial of degree $m\ge1$, by the equation $W_{\rho\rho}+\rho^{-1}W_\rho+W_{zz}+k^2W=0$. Such a term exists by analyticity and nontriviality. Its angular factor is a nonzero sinusoid of frequency $m$, so each tangent direction on which it vanishes is a simple angular zero. With local tangent coordinate $x$ and normal coordinate $y$, $x^{-m}W(x,xt')$ in these coordinates extends analytically and has a simple zero in $t'$ at $(0,0)$. The smooth wall follows its unique implicit branch on both sides since $y/x\to0$.

At a pole the lowest homogeneous Taylor term in three dimensions, of degree $m\ge1$, is harmonic and axial. It has form $\sum_{j=0}^{\lfloor m/2\rfloor} a_j\rho^{2j} Z^{m-2j}$ with $Z$ height from the pole. Harmonicity gives
$4(j+1)^2a_{j+1}=-(m-2j)(m-2j-1)a_j$
for consecutive coefficients, so they are all nonzero. The horizontal tangent forces the term to vanish at $Z=0$, hence $m$ is odd. Substitution $Z=\rho t'$ and division by $\rho^m$ gives a simple zero at $t'=0$ in the divided leading term. The implicit branch gives an analytic height graph in signed radius. Its evenness by axial symmetry makes it analytic in $\rho^2$ and thus analytic on the surface.

Off the axis $dt/ds=2\pi\rho/|\partial D|$ for arclength $s$ from the south. Near each pole write $z=z_0+H(\rho^2)$. Then the smaller end area fraction is
\[
 \frac{\pi}{|\partial D|}\int_0^{\rho^2}\!\sqrt{1+4u H'(u)^2}\,du.
\]
It is a smooth coordinate in $\rho^2$ with positive derivative at zero, and is equivalent to squared arclength from that pole. The circular average $\bar\phi$ of a smooth wall function is smooth even in signed radius and thus smooth in $\rho^2$. Indeed for an even $f$ the derivative with respect to $\rho^2$ is $\tfrac12\int_0^1 f''(s\rho)\,ds$, again smooth and even, and this can be iterated. In particular $\|\bar\phi\|_{C^1(t)}\le C_D'\|\phi\|_{C^2(\partial D)}$ for fixed charts.

The distribution $\tilde h$ acts by $\phi\mapsto h(\bar\phi)$ on wall tests, or after restriction on ambient tests. Its order is at most two. Smooth functions of $t$ pull back smoothly to the wall, have smooth compactly supported ambient extensions in a collar, and are dense in $X$ by polynomial approximation of the derivative and integration. This proves faithfulness. Circular averaging uses exactly one factor $1/(2\pi)$, and $d\sigma_D$ already counts all azimuths.

The layers of this distribution are real analytic off the source wall by the Helmholtz equation. The kernels there are smooth functions of $t$, with parameter differentiations locally valid in $X$ by the average estimate. Since $h$ is real, annihilation of the real and imaginary difference rows gives the stated complex equality and conversely. The scalar $p^{-1} S_D h$ is real analytic along the connected open generating arc. Constancy on any subarc, or vanishing of every positive derivative at a point, implies constancy on the full arc and then the two poles by continuity, with constant given by $x_0$. This proves all variants.

# Lemma 3. What the standing wave forces on a real annihilator

## statement

For any $h$ annihilating the difference rows of Lemma 2, put
\[
                  b(h)=-\Im(\bar\alpha c(h)).
\]
Then
\[
       c(h)=-i b(h)\alpha,\qquad
       J_D h=b(h)(W-P)=b(h)\beta J_Ds_D .                         \tag{D4}
\]
In particular the real row $M_{D,x}=\Re(\bar\alpha p(x)^{-1}K_D(x,\cdot))$, $x\in\partial E$, adds no constraint on the closed real span of the differences.

## proof

Write $c=c(h)$ and $b=b(h)$. The standing wave $W$ and $Z=\Im(c p)-J_D h$ vanish on $\partial E$. Both sine corrections are Herglotz waves with real-analytic angular densities, by the spherical mean identity and the compact support and finite order of the distributions. Indeed pairing a plane with such a distribution gives an entire function of its complex direction, by locally uniform Taylor convergence including all needed source derivatives. Restrict to the unit sphere, using axial symmetry. These are exactly the two common directions and the analytic diffuse case of R430 (research/cb3d-20261213/native/refs/430_standing_wave_line_and_diffuse_nullspace.md at the frozen commit). For $c\ne0$ its two-atom line conclusion gives $Z$ proportional to $W$, and for $c=0$ its diffuse-nullspace conclusion gives $Z=0$. Here is an independent argument for this axial specialization. It avoids any extension of that conclusion to rough angular densities.

Each diffuse term has the form
\[
 H_\eta(\rho,z)=\int_{S^2}e^{ik(\rho\omega_1+z\omega_3)}\eta(\omega_3)\,d\omega .
\]
The density $\eta$ is entire in the cosine variable. In the plane transform defining the density, the source azimuthal average contributes
$e^{-ik\mu y_3} J_0(k\rho_y\sqrt{1-\mu^2})$, entire by the even Bessel series for the circular mean $J_0$, with locally uniform convergence including fixed source derivatives on compact sets. This also applies to finite linear combinations of such terms. Extend the sinusoidal terms in height by their two exponentials.

We first obtain two distinct common limiting heights. For real $\rho\ge0$ and $z=x+iy$, $|P(z)|\ge\sinh(k|y|)$. The diffuse term has modulus at most
$4\pi\|\eta\|_\infty\sinh(k|y|)/(k|y|)$ for $y\ne0$. Hence the zeros of $W$ in height lie in an open horizontal strip of fixed finite width. Within its closure the diffuse terms tend uniformly to zero as $\rho+|x|\to\infty$. For large $\rho$ use the circular mean $J_0(k\rho\sqrt{1-\mu^2})$ under the $\mu$ integral and dominated convergence, since $J_0(s)\to0$ on the positive real ray by the Riemann–Lebesgue lemma for the cosine distribution. For bounded $\rho$ the Fourier amplitudes in $\mu$ range over a compact subset of $L^1$ by continuity in bounded $\rho,y$, giving uniform Riemann–Lebesgue decay. Choose two distant vertical cuts through real extrema of $P$, so $|P|\ge1$ on the cuts. Together with the strip edges they form a bounded height rectangle containing the entire range of wall heights in its real interior, with $W$ nonzero on its perimeter for every real $\rho\ge0$.

Use the component of the open complex-radius set with root-free perimeter containing the nonnegative real ray. On this component the height roots of $W$ inside the rectangle are represented by one monic polynomial $p_\rho(z)$ of fixed degree $m$, counted with multiplicities. The argument principle gives the count and the root power sums from the contour integrals of $z^jW_z/W$ divided by $2\pi i$. Newton's identities give holomorphic coefficients. For small positive real radii there are at least two distinct common roots, from the two polar wall graphs, so $m\ge2$. Multiplication by $Z$ modulo $p_\rho$ defines a holomorphic $m\times m$ matrix in the power basis. Indeed for $0\le j<m$ the representative of $z^j Z$ is
\[
 \frac1{2\pi i}\oint \zeta^j Z(\rho,\zeta)
       \frac{p_\rho(\zeta)-p_\rho(z)}
            {(\zeta-z)p_\rho(\zeta)}\,d\zeta .
\]
It is polynomial of degree below $m$, and by Cauchy's formula differs from $z^j Z$ in the rectangle by a holomorphic multiple of $p_\rho(z)$. At small positive real radii its image is annihilated by evaluations at two distinct roots, so the matrix rank is at most $m-2$. By holomorphic minors this holds on the entire component.

At all sufficiently large real radii Rouché's theorem on the rectangle and small disjoint conjugation-invariant disks about the real roots of $P$ gives one simple real root per disk and none elsewhere. Reality follows from conjugation, and the roots tend to their disk centers. The multiplication matrix is now diagonal in evaluation coordinates. Thus at least two of the height roots also annihilate $Z$ at each such radius. In particular along a subsequence of $\rho_n=(2\pi n+\pi/4)/k$ there are two fixed labels with distinct limiting heights $z_1,z_2$. At either height $P(z_i)=\Im(c e^{ikz_i})=0$ by diffuse decay. Since $\alpha e^{ikz_i}=\pm i$, this forces $c=-i b\alpha$ including $c=0$.

It remains to show that $Z+bW$ vanishes identically. It is purely diffuse and vanishes along both selected root sequences. For its density $\eta$, slicing now by $\omega_1=s$ gives
\[
 H_\eta(\rho,z)=\int_{-1}^1 e^{ik\rho s} A(s,z)\,ds,\quad
 A(s,z)=\int_0^{2\pi} \eta(t)e^{ikzt}\,d\varphi,\quad
 t=\sqrt{1-s^2}\cos\varphi .
\]
Let $\eta_j$ be Taylor coefficients at zero. Suppose first that $l=0$, or for $l\ge1$ that all coefficients through $2l-2$ vanish. The odd powers integrate to zero, so near each endpoint
\[
 A(s,z)=C_l(1-s^2)^l a_l(z)+O((1-s^2)^{l+1}),\quad
 C_l=\int_0^{2\pi}\cos^{2l}\varphi\,d\varphi>0 ,
\]
where $a_0=\eta_0$ and $a_l(z)=\eta_{2l}+ikz\eta_{2l-1}$ for $l\ge1$. The even-series representation is analytic including the endpoints with all fixed-order derivatives uniformly bounded for bounded real heights. Integrate by parts $l+2$ times. The first possible term is
\[
 \frac{(-1)^l l! C_l a_l(z)}{(ik\rho)^{l+1}}
       \big[(-2)^l e^{ik\rho}-2^l e^{-ik\rho}\big]
\]
with uniform remainder $O(\rho^{-l-2})$. The bracket on the selected sequence is constant and nonzero for each $l$. Since the fields vanish at the actual heights approaching $z_1,z_2$, it follows that $a_l(z_1)=a_l(z_2)=0$. Induction kills all Taylor coefficients, proving $\eta=0$. Thus $Z=-bW$, which is (D4). Finally $h(M_{D,x})=\Re(\bar\alpha c)=0$ and the last assertion follows by real Hahn–Banach separation.

# Lemma 4. Silent distributions and the first finite supplement

## statement

Let $F_D$ be the real axial interior Dirichlet eigenspace at $k^2$ in $D$, $m_D=\dim F_D$, and $N_D$ its space of material-normal derivatives. For every annihilator of Lemma 2 one has
\[
                       h-b(h)\beta s_D\in N_D .                    \tag{D5}
\]
Here $N_D$ is embedded as smooth densities in $X^*$. Let $n_j$ be a basis of $N_D\ominus\mathbb R r_D$ in real $L^2(d\sigma_D)$ and set
\[
 B_0=-\Im(\bar\alpha p(x_0)^{-1}K_D(x_0,\cdot)),\qquad
 T_j=n_j-\beta\left(\int n_j s_D\,d\sigma_D\right)B_0
 \quad(1\le j<m_D).
\]
Annihilating also the $T_j$ forces $h=a r_D+b(h)\beta s_D$ for real $a$. The density $r_D$ always annihilates the rows to this point, and on a match so does $s_D$.

## proof

We detail the regularity step in (D5). Put $n=h-b(h)\beta s_D$. Its sine potential vanishes by (D4). Regard the full outgoing layer $w=\Phi*\tilde n$ as an ambient distribution. Off the wall in the exterior it is real-valued, outgoing, and solves Helmholtz. Hence its far field vanishes. For example its outgoing expansion has leading term $e^{ikR}f(\omega)/R$ on each ray by the compact distribution formula, and taking imaginary parts at $kR=0,\pi/2$ modulo $2\pi$ forces both parts of $f$ to vanish. Thus Rellich and continuation make $\operatorname{supp}w\subset\overline D$. Distributionally
\[
                         (\Delta+k^2)w=-\tilde n .
\]
It is real and axial. We identify it up to the boundary by testing the Dirichlet equation, avoiding traces of an a priori distributional layer.

A distribution supported in $\overline D$ acts unambiguously on functions smooth up to this closed smooth domain by taking compactly supported smooth extensions. Such extensions exist by smooth boundary extension in collar charts. Two extensions of the same function differ by one flat on $\overline D$. To see why a flat test is annihilated, multiply it by cutoffs equal to one on a neighborhood of $\overline D$ and zero outside an enlargement by an exterior collar of thickness $\delta$, with derivatives of order $j$ bounded by $C_j\delta^{-j}$ using signed distance. Flatness on the compact wall makes all needed derivatives of the products tend uniformly to zero by Taylor's theorem, while the distributional pairing is unchanged. This proves the assertion.

For each smooth $\phi$ on $\overline D$ with zero trace, $w((\Delta+k^2)\phi)=0$ since the wall distribution acts only on the trace. The image of these tests under $\Delta+k^2$ includes every smooth function orthogonal to the full interior Dirichlet eigenspace at $k^2$. Indeed the Dirichlet Laplacian on the bounded smooth $D$ has discrete spectrum, and in the orthogonal complement one divides the expansion coefficients by $k^2-\lambda_j$. This gives a vector in the operator domain by boundedness of $\lambda_j/(k^2-\lambda_j)$ off the eigenspace. Smooth Dirichlet elliptic regularity gives smoothness up to the boundary. Consequently on all smooth tests $w$ acts as integration over $D$ against an interior eigenfunction, by subtracting the finite orthogonal projection onto the full eigenspace. This function is real and axial by invariance, hence in $F_D$. For its zero extension, Green's identity gives the distributional source equal to minus its material-normal derivative times surface measure. Therefore $\tilde n$ is exactly this smooth density on the wall. Faithfulness in Lemma 2 proves (D5).

The normal derivative on $F_D$ is injective by zero extension and continuation from zero Cauchy data. Thus $\dim N_D=m_D$, and $r_D\in N_D$ is nonzero by $W$ and its nontriviality. Since $b(h)=h(B_0)$, the tests $T_j$ eliminate exactly the indicated orthogonal complement in (D5). Also $c(r_D)=0$ by Lemma 1, while (D2) gives $c(s_D)=-i\alpha/\beta$ and $b(s_D)=1/\beta$ on a match. The assertions follow.

# Lemma 5. The second supplement and the exact closed span

## statement

Choose points $\xi_0,\ldots,\xi_{m_E-1}\in A$ such that $W(\xi_0)\ne0$ and their evaluations on $F_E$ are independent. Define rows
\[
 D_\xi=\Re K_D(\xi,\cdot)-Q(\xi) B_0,\qquad
 H_j=W(\xi_0)D_{\xi_j}-W(\xi_j)D_{\xi_0}\qquad(1\le j<m_E).
\]
Let $\mathcal T_D$ be the real linear span of the real and imaginary difference rows of Lemma 2 and the two finite supplements $T_j,H_j$. One may alternatively use either restricted family of Lemma 2 in place of the difference rows, and one may include the $M_{D,x}$ of Lemma 3. In every variant the annihilator in $X^*$ is exactly
\[
 \mathcal T_D^\perp=
 \begin{cases}
    \operatorname{span}_{\mathbb R}\{r_D,s_D\}&\text{on a match},\\
    \mathbb R r_D&\text{on a nonmatch}.
 \end{cases}                                                       \tag{D6}
\]
Thus the norm closure in $X$ is the simultaneous kernel of the indicated density functionals.

## proof

Point evaluations on $A$ separate $F_E$ by unique continuation, hence span its dual. The evaluation at a point where $W\ne0$ can be extended to a basis of evaluations. All kernels used are smooth on their source wall by strict nesting or the selection of points in the open $A$. No row requires a pressure computed from an assumed physical match.

After the first supplement write $h=a r_D+b\beta s_D$, $b=b(h)$. On the other wall, Lemmas 1–3 give
\[
 b\beta C_Ds_D=\Re(c(h)p)=b Q .
\]
If $b\ne0$, (D3) and continuity give $L=0$ on $\partial E$ in either ordering. Since $L$ is regular in $B$ and smooth up to its wall from inside by smooth-layer regularity, $L|_E\in F_E$. In $A$ for both orderings one has
\[
       h(D_\xi)=C_Dh(\xi)-b Q(\xi)=aW(\xi)-bL(\xi).
\]
Indeed $C_Dr_D=W$ there, and $C_D s_D=C_Bs_B$ there by (D3). Consequently annihilation of the $H_j$ with $b\ne0$ forces all selected evaluations of $L$ proportional to those of $W$. This includes $m_E=1$ by the nonzero initial evaluation. Hence $L$ is proportional to $W$ on $E$ and by continuation on $B$, giving a match by Lemma 1. This uses no Dirichlet uniqueness at a resonance. If $b=0$, only $r_D$ remains. It always annihilates the second supplement since $C_Dr_D=W$ on $A$. On a match the functional $s_D$ also annihilates that supplement by $b(s_D)=1/\beta$ and $L=\gamma W$. The two functionals are independent by $g_v\ne0$, $g_W=0$ and $r_D\ne0$. This proves (D6), and real Hahn–Banach separation gives the closure.

For the real complement change $v'=a'v+c'W$ with $a'\ne0$ use $\beta'=\beta/a'$. The first supplement is unchanged by orthogonality, and $L$ changes by $-\beta c'W/a'$ because $C_Br_B=W$ inside $B$. No conclusion depends on the complement. Reversing $W,\alpha,\beta$ simultaneously has no effect on the spaces, since the sign changes of $B_0$ and $\beta$ cancel, as do those of $B_0$ and $Q$. The construction depends only on the candidate data and choices of points and bases fixed before testing.

# Theorem. Completeness and the sharp role of the short wall

## statement
For the calibrated rank-one pair in Lemma 1 the closure alternatives (D6) of Lemma 5 hold separately on each source wall in its own normalized area parameter, including folded meridians. There are $m_D-1$ and $m_E-1$ supplementary real rows, both lists empty for two simple axial interior eigenvalues at $k^2$. On a nonmatch, for each wall $\mathcal T_D$ contains a strictly positive function or a strictly increasing function with strictly positive derivative and opposite endpoint signs.

For the two-wall equivalence also use the following frozen input, required only if there is a match. The matched pressure $q_D=\gamma_D(U_A|_\Omega)$ is everywhere nonzero including poles, its continuous phase lift is strictly monotone along each meridian, and the two absolute spans satisfy $\ell_A+\ell_B<2\pi$. Under these hypotheses nonmatch is equivalent to the existence **on both source walls separately** of a nonzero function in $\mathcal T_D$ with at most one sign change. On a match, a wall of span at most $\pi$ admits no such function, whereas a wall of span greater than $\pi$ admits even a strictly positive function in $\mathcal T_D$. Each witness uses finitely many rows. No uniform bound on their number or derivative orders is asserted.

## proof

Apply Lemma 5. On a nonmatch, if $r_D$ takes both signs there is a $\lambda\in\mathbb R$ with $\int r_D e^{\lambda r_D}\,d\sigma_D=0$. The continuous integral takes opposite signs for sufficiently large positive and negative parameters by open patches where $r_D$ is bounded away from zero with either sign. Thus a strictly positive $X$ function lies in the closure. Otherwise take
\[
                 t_*=\frac{\int t r_D\,d\sigma_D}{\int r_D\,d\sigma_D}.
\]
The denominator is nonzero and $0<t_*<1$ since the continuous density of one sign is nonzero on some open interval. Then $t-t_*$ is in the closure. Sufficiently small $C^1$ perturbations preserve the respective strict properties, yielding the asserted finite witnesses.

On a match Lemma 1 gives $\alpha q_D=r_D+i(\beta s_D+\gamma r_D)$, an invertible real change of basis. When $\ell_D\le\pi$, a rotation centers the phase lift, making the real part positive in the open interval. A nonzero continuous function of one sign cannot annihilate this projection. For both signs and at most one sign change, there is a separating parameter in the interior, possibly chosen in a zero interval. Indeed, excluding three ordered nonzero values with alternating signs orders the two sign sets. Rotate the pressure so its phase at the separator is zero, then take the imaginary part. This projection has opposite strict signs on the two open sides by strict monotonicity and the span bound. Its product with the test has constant weak sign, strict on an open interval. This too contradicts orthogonality to the projections. At least one of the walls has span below $\pi$, proving the equivalence.

For completeness let $\ell_D>\pi$ on a match. Write $u(t)=(r_D(t),s_D(t))$. The lifted phases cover more than a semicircle, so for each unit $a\in\mathbb R^2$ there is a parameter with $a\cdot u(t)>0$ by the invertible change of basis. The function
\[
                   F(x)=\int \exp(x\cdot u(t))\,d\sigma_D
\]
is coercive on $\mathbb R^2$. Otherwise take an unbounded sequence with bounded values, passing to a subsequence with lengths tending to infinity and unit directions converging to $a$. On some open interval the scalar product with these directions would be bounded from below by a strictly positive constant, a contradiction. At a minimizer the gradient vanishes. Thus $\exp(x\cdot u(t))$ there is strictly positive and annihilated by both density functionals, hence is in the closed span on this wall. A finite approximation is still strictly positive. This explains the need to control which wall is short. The closure alternatives depend on whether the companion identity already holds, so using just the nonmatch closure as an unconditional construction would be circular.


Use AGENTS.md to verify the above proof for the statement.