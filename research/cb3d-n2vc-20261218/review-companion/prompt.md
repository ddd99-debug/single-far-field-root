Run_id: 20261218T135332Z_3d93b4ab4cef. Statement: Under the geometry, real rank-one shell and calibrated alignment (a) of Lemma 1, the prescribed coefficient-one plane matches on the two materials if and only if $Q-\beta C_Bs_B$ is a real constant multiple of $W$ in $B$. Equivalently, test one complete real zero trace and the $m_D-1$ scalar conditions of Lemma 2 for the chosen material $D$. In particular a single trace suffices on a material with simple axial interior eigenvalue. Every match obeys the additional extremum equations (c), the strict projected test (d) and is excluded in the range (e). If the inner wall is analytic the physical companion also has the enlarged tube (g). No assumption on meridian folds is needed. No universal violation of the conditions or example attaining a match is asserted.. Proof:
# Lemma 1. The real residual

## statement

Let $k>0$, $p=e^{ikz}$ and $d=e_z$. Use bounded connected smooth open materials $\bar A\subset B$ in three dimensions, both rotationally invariant about the $z$ axis with axis points in the open material, compact connected embedded one-sided full walls and connected exteriors $G_D=\mathbb R^3\setminus\bar D$. A match means equality of the complete complex far fields for the exterior zero Dirichlet totals $U_D$ with $U_D-p$ Sommerfeld outgoing. Write $\Omega=B\setminus\bar A$. Suppose its real axial Dirichlet space $V$ at $k^2$ has dimension two. Use the material outward normal derivative $\gamma_D$ on shell modes, and the map of real rank one
\[
 g_\xi(\omega)=-\frac1{4\pi}\int_{\partial D}e^{-ik\omega\cdot y}\gamma_D\xi(y)\,dS_y.
\]
Take a basis $(W,v)$ of $V$ with $g_W=0$, and put $r_D=\gamma_D W,\ s_D=\gamma_D v$. Write $S_D=C_D+iJ_D$ for the layer with kernel $e^{ik|x-y|}/(4\pi|x-y|)$, split into cosine and sine kernels. Assume the calibrated alignment
\[
 W=P+\beta J_Ds_D\ \text{in }\Omega,\quad P=\Re(\alpha p),\quad Q=\Im(\alpha p),
 \quad |\alpha|=1,\quad \beta\in\mathbb R\setminus\{0\}.                 \tag{a}
\]
The right side extends $W$ to a real entire solution. Set
\[
 L=Q-\beta C_Bs_B\quad\text{in }B.
\]
A match is equivalent to $L=\gamma W$ in $B$ for some real $\gamma$. In that case on the shell
\[
             \alpha U_A=W+i(\beta v+\gamma W).                     \tag{b}
\]
No optical or flux assumption beyond (a) is needed for this equivalence.

## proof

The shell is connected. Each shell point can reach an inside collar of $\partial B$ by a path in $G_A$ to infinity stopped near its first exit from $B$. This collar is connected. Axial weak solutions solve the full equation by rotation averaging and are smooth up to smooth walls by Dirichlet regularity. Green's identity gives wall independence of $g_\xi$, since the shell outward normal is the negative material normal at $A$. It gives also
\[
 \xi^0=S_B\gamma_B\xi-S_A\gamma_A\xi,
\]
where the superscript means zero extension. In fact the distributional source for $\Delta+k^2$ on both sides is $\gamma_A\xi\,dS_A-\gamma_B\xi\,dS_B$ and their difference is entire outgoing, hence zero by imaginary flux and Rellich. The smooth-load layers are continuous and the exterior minus interior normal derivative is minus the load, by the single-layer jump formula (equivalently, continuity by local integrability, smooth Dirichlet regularity on both sides and the distributional source). The identity
\[
 J_D\gamma_D\xi=-\frac{k}{4\pi}\int_{\mathbb S^2} e^{ik\omega\cdot x}g_\xi(\omega)\,d\omega
\]
follows by integrating the plane over the sphere. In particular $J_Dr_D=0$ everywhere. By Rellich and continuation $S_D r_D=0$ in $G_D$. Thus $S_Br_B=W$ on the shell and hence in $B$ by continuation from the shell using (a). Also $W$ vanishes on both walls.

For a match $U_A=U_B$ in $G_B$ by Rellich and continuation. The real components of $u=U_A|_\Omega$ are a basis of $V$. Indeed a real projection vanishing there would vanish on $G_A$, impossible by the plane term and decay on the distant axis. Choose a unit $\alpha'$ making $\Re(\alpha' u)=cW$ with $c\ne0$ real, and write $\Im(\alpha' u)=b v+aW$ with $a,b$ real and $b\ne0$. Extension of each total by zero into its own material gives
\[
 \alpha' U_D^0=\alpha'p-S_D[c r_D+i(b s_D+a r_D)].
\]
This follows by the same distributional argument, the exterior zero extension having **positive** material derivative as source. The $B$ derivative agrees with the shell derivative since $U_A$ is smooth across $\partial B$. Taking real parts in $G_A$ gives $cW=\Re(\alpha'p)+bJ_As_A$ on the shell. Both sides continue to all space. Comparing (a) along the distant axis, where the sine layers decay, gives $\alpha'=c\alpha$, and then $b=c\beta$ since $J_As_A$ is nonzero. Indeed a vanishing sine layer would make the outgoing exterior layer real, with zero imaginary flux and therefore zero far field, contrary to $g_v\ne0$. Taking imaginary parts inside $B$ proves $L=(a/c)W$.

Conversely, if $L=\gamma W$ set $\xi=W+i(\beta v+\gamma W)$. In $B$,
\[
 S_B\gamma_B\xi=W-\beta J_Bs_B+i(\beta C_Bs_B+\gamma W)=P+iQ=\alpha p.
\]
By the shell extension formula the $A$ layer equals $\alpha p$ in $A$, equals $\alpha p-\xi$ on the shell and agrees with the $B$ layer in $G_B$. Thus $(\alpha p-S_D\gamma_D\xi)/\alpha$ has zero trace on its wall by continuity, has the prescribed incident wave and outgoing remainder, and is the physical total by exterior uniqueness. The two totals agree in $G_B$ and (b) holds. This argument proves the plane identity for the inner potentials using both real equations. Regularity of an arbitrary interior potential would not imply this identity.

# Lemma 2. One complete trace and finitely many scalar constraints

## statement

Under Lemma 1, $L=\gamma W$ is equivalent to the two zero traces of $L$ on $\partial A,\partial B$. Write $F_D$ for the real axial interior Dirichlet eigenspace at $k^2$ on $D$ and $m_D=\dim F_D$. Both $m_D$ are positive. For either chosen $D$, one may instead test the zero trace on $\partial D$ together with
\[
             \langle L,e\rangle_{L^2(D)}=0
       \quad(e\text{ in a basis of }F_D\ominus\mathbb RW).
\]
For $D=B$ the extra tests can be replaced by zero values on $m_B-1$ suitably chosen points of $\partial A$. In particular a single zero trace suffices on either body having $m_D=1$.

## proof

$W$ restricts to a nonzero eigenfunction in each material by analyticity. With both traces zero $L|_\Omega$ belongs to $V$, and Green's formula against planes in $B$ gives $g_{L|_\Omega}=0$ because $L$ is regular in $B$ and vanishes at its boundary. The real kernel is precisely $\mathbb RW$. Equality then propagates throughout $B$. The converse follows from the traces of $W$. With just the chosen zero trace, $L|_D\in F_D$, so the indicated orthogonality is exactly proportionality there. For $D=A$ continue the identity from the open set $A$ through $B$. This uses no uniqueness of a resonant interior Dirichlet problem. Finally, by the same two-trace argument the kernel of the restriction $F_B\to C(\partial A)$ is precisely $\mathbb RW$. Point evaluations span the dual of its finite-dimensional image because they separate its elements. Choose a basis of evaluations to prove the assertion.

# Lemma 3. An additional test at a single extremum

## statement

Work under Lemma 1. In real $L^2(\partial A,dS)$ let $\mathcal N$ be the space of normal derivatives of $F_A$ and put
\[
 h=(I-\Pi_{\mathcal N})\beta s_A .
\]
Choose any positive-radius radial extremum $x$ of the generating arc of $\partial B$. Use $z_x$ for its height and $\theta=kz_x+\arg\alpha$. In the next formulas the field variable is $x$ and the integration variable is $y\in\partial A$. Write
\[
 S=\frac{e^{ikd_{xy}}}{4\pi d_{xy}},\qquad d_{xy}=|x-y|,\qquad
 (C_0,C_1)=\Re(S,k^{-1}\partial_{z_x}S),\quad
 (J_0,J_1)=\Im(S,k^{-1}\partial_{z_x}S).
\]
Here the subscripts label rows, not Bessel functions. All these rows are real functions of $y$. With the real surface inner product, alignment already gives
\[
  (\langle h,J_0\rangle,\langle h,J_1\rangle)=(-\cos\theta,\sin\theta).
\]
A match requires in addition
\[
  (\langle h,C_0\rangle,\langle h,C_1\rangle)=(\sin\theta,\cos\theta)=:b^t .    \tag{c}
\]
Project orthogonally by $\Pi$ onto $\mathcal N+\operatorname{span}\{J_0,J_1\}$. Define
\[
 a_i=b_i-\langle\Pi h,C_i\rangle,\qquad
 G_{ij}=\langle(I-\Pi)C_i,(I-\Pi)C_j\rangle,\qquad i,j=0,1.
\]
For these unaveraged rows $G$ is positive definite and a match requires
\[
 a\in\operatorname{Ran}G,\qquad \|\Pi h\|^2+a^tG^{-1} a<\|h\|^2 .          \tag{d}
\]
In particular, putting $R_D=\max_{\bar D}\rho$ and $\Delta=R_B-R_A>0$, the range
\[
 k\Delta\ge1,\qquad
                 |\partial A|\,\|h\|^2\ \le\ 24\sqrt3\,\pi^2\Delta^2         \tag{e}
\]
excludes a match, regardless of the position of the maximum in height.

## proof

Green's formula, or extension by zero of an interior Dirichlet eigenfunction, shows that every density in $\mathcal N$ has zero outgoing layer in $G_A$ and zero sine layer everywhere. Hence the exterior fields and all their derivatives there are unchanged by this projection. By (a) and (b), in $G_A$ the actual real part of $\alpha U_A$ is $P+J_A h$, and the imaginary part is $Q-C_Ah$ by the exterior representation, since the layer of $r_A$ vanishes there. At $x$ the axial derivative is tangential, hence both the value and the axial derivative vanish for both components. The two sine equations already follow from (a) and the zero trace of $W$. The cosine equations require the actual companion. In particular the complex pair of layer values must be
\[
 \left(\int_{\partial A}h S,\ \int_{\partial A}h\,k^{-1}\partial_{z_x}S\right)
                =e^{i\theta}(-i,1),                                         \tag{f}
\]
with $dS_y$ understood. These targets use just the specified plane. A diffuse incident addition would contribute its own value and derivative here.

Subtracting the contribution of $\Pi h$ in (c) gives the two equations for $(I-\Pi)h$ with rows $(I-\Pi)C_i$. Their common evaluation map $T$ has $TT^*=G$, hence the same range as $G$ by orthogonal complementation of $\ker T^*$. The least norm solution is $T^*G^\dagger a$ when consistent, as it solves the equations and is orthogonal to $\ker T$. The minimum is strict in the present test. Indeed no nontrivial real combination of $C_0,J_0,C_1,J_1$ is axial. Restrict an alleged axial combination to a ring of the wall with $\rho_y>0$ and $z_y\ne z_x$, which exists since the wall encloses positive volume. Smoothness gives pointwise invariance. As azimuth varies, $D=d_{xy}$ sweeps a nondegenerate interval since $x$ has positive radius. The combination, up to a constant factor, has the form
\[
 \frac{u\cos(kD)+v_0\sin(kD)}D+
 (z_x-z_y)\left[
 \frac{-c\sin(kD)+d_0\cos(kD)}{D^2}-
 \frac{c\cos(kD)+d_0\sin(kD)}{kD^3}\right].
\]
It must be constant for all $D>0$ by real analyticity, hence zero by decay. Multiplying by $D$ and taking sequences tending to infinity with phases $0,\pi/2$ modulo $2\pi$ gives $u=v_0=0$. Multiplying by $D^2$ then gives $c=d_0=0$. As $\mathcal N$ is axial, the projected cosine rows are independent. Equality in the minimum would put the axial $h$ in the span of $\mathcal N$ and the four rows, hence in $\mathcal N$, impossible by orthogonality and (f). This proves (d). If more extrema are stacked before making either projection, the range and non-strict minimum tests with pseudoinverse still apply by the same linear algebra. In (d) the subtracted terms are determined by the sine rows and the known orthogonality to $\mathcal N$. No identity from (a) is used to assign the cosine targets.

At a point of maximum radius $R_B$, every source $y$ has transverse separation at least $\Delta$. Therefore for $s=\Delta^2/d_{xy}^2\in(0,1]$ and $k\Delta\ge1$,
\[
 |k^{-1}\partial_{z_x} S|^2=
 \frac{1+(kd_{xy})^{-2}}{16\pi^2d_{xy}^2}
 \frac{(z_x-z_y)^2}{d_{xy}^2}
 \le\frac{s(1+s)(1-s)}{16\pi^2\Delta^2}
 \le\frac{2}{3\sqrt3\,16\pi^2\Delta^2}.
\]
The integrated estimate is strict. On a positive-area open wall patch the transverse separation is strictly greater than $\Delta$ (take positive radii and opposite azimuths). Cauchy–Schwarz on the second component of (f), of modulus one, proves (e). The bound uses both quadratures together. The derivative of (a) alone has target of modulus $|\sin\theta|$.

# Lemma 4. The tube may be widened for the actual field

## statement

Suppose there is a match under Lemma 1 and the inner wall is real analytic. Then for some $R'<R_A$, the real companion $\Im(\alpha U_A)$ on $\rho>R_A$ has a continuation for
\[
                  \rho>R',\qquad |\Im z|<\rho-R'.                          \tag{g}
\]
Here $\rho$ is real, with local holomorphic dependence on both complexified variables. The continuation agrees with the original field on the real portion with $\rho>R_A$. Consequently, in a tube-exit argument starting on the outer wall and requiring this regularity, if the conclusion is a zero of $W$ on the tube boundary at a real $\rho_*\ge R_B$, one may use (g) and obtain $|\Im z_*|=\rho_*-R'>R_B-R_A$. This last implication uses the exit conclusion separately.

## proof

Use the classical analytic Dirichlet boundary regularity theorem, in the same version as in the frozen review-boundary, Lemma 5. A smooth solution of a scalar strongly elliptic equation with analytic coefficients and analytic right side, with analytic Dirichlet values on a real analytic boundary patch, is real analytic up to that patch locally. Apply it in three dimensions to $-\Delta-k^2$ on the exterior, with zero right side and zero Dirichlet data. Each local analytic Taylor expansion continues the solution through the wall. On smaller tubular charts the extensions agree by uniqueness from the fluid side. More explicitly, choose products of wall patches with a normal interval in a fixed tubular parametrization, then a finite subcover with a common smaller interval. Each component of an overlap meets the exterior. Thus $U_A$ extends to a full inner collar and still solves Helmholtz there.

Extend the scattered field $U_A-p$ into the material by using this continuation near $\partial A$ and multiplying by a smooth cutoff falling to zero inside that collar, followed by zero farther inside. Denote the new global smooth field by $w$. The smooth source $-(\Delta+k^2)w$ has compact support in $A$, hence is supported at radii at most $R'$ for some $0<R'<R_A$. The convolution of this source with the outgoing fundamental solution is $w$ by entire outgoing uniqueness. For field points $(\rho,0,z)$ as in (g) the real part of the squared complex distance to each source point $y$ is at least $(\rho-R')^2-(\Im z)^2>0$. The principal square root and both signs of the exponential kernel are therefore holomorphic locally uniformly over the compact source, including small complex neighborhoods in $\rho$. Use the outgoing representation for $\alpha U_A$ and its reflected conjugate for the conjugate field (conjugate the coefficients and use the incoming kernel). Their difference divided by $2i$ gives the claimed continuation. This does not evaluate the former surface kernel beyond its domain, or assert any singularity on either tube boundary.

# Theorem. Real companion criteria for the calibrated rank-one shell

## statement
Under the geometry, real rank-one shell and calibrated alignment (a) of Lemma 1, the prescribed coefficient-one plane matches on the two materials if and only if $Q-\beta C_Bs_B$ is a real constant multiple of $W$ in $B$. Equivalently, test one complete real zero trace and the $m_D-1$ scalar conditions of Lemma 2 for the chosen material $D$. In particular a single trace suffices on a material with simple axial interior eigenvalue. Every match obeys the additional extremum equations (c), the strict projected test (d) and is excluded in the range (e). If the inner wall is analytic the physical companion also has the enlarged tube (g). No assumption on meridian folds is needed. No universal violation of the conditions or example attaining a match is asserted.

## proof
Lemmas 1–4 give the equivalences, the tests and the conditional extension. In the first possible axial doublet the analytic-wall hypothesis for the last assertion is supplied separately by the frozen rank-one wall theorem under its nodal hypotheses. The extremum tests use the actual density computed from the complement of the kernel in the same shell. Under $v\mapsto c v+d_0 W$ for $c\ne0$ replace $\beta$ by $\beta/c$. Then $h$ is unchanged and $L$ changes by a real multiple of $W$ because $C_Br_B=W$ in $B$. Thus neither the match decision nor the bounds depend on that choice of complement.


Use AGENTS.md to verify the above proof for the statement.