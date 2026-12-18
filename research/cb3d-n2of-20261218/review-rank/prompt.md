Run_id: 20261218T100851Z_b6eb0647cf8d. Statement: Under the physical, spectral and real rank-one hypotheses of Lemma 1 and the boundary and nodal hypotheses of Lemma 3, the silent direction must have the entire extension (1) with the same companion satisfying both identities (2). Both complete walls are analytic, with the pressure zeros and pole orders of Lemma 3. The material counts must satisfy (3). A match in this branch is impossible if either wall is nonanalytic, if the count bound fails, if on either material the axial eigenspace at $k^2$ consists only of restrictions of entire solutions decaying along the axis, or if even one material admits a horizontal reflection but lacks a nonzero entire axial Dirichlet eigenfunction extension in either parity at that frequency. It is also impossible if any determinant obstruction of Lemma 5 holds. These implications allow folded meridians and do not require a common reflection.. Proof:
# Lemma 1. The two material representations

## statement

Use the following hypotheses throughout. At a fixed $k>0$ two bounded connected smooth sound-soft materials $A,B$ have smooth compact connected embedded one-sided boundaries, connected exteriors, and $\overline A\subset B$. They are coaxial with the $z$ direction, each with axis points in the open material. Write $z=d\cdot x$, with origin on the common axis at height zero. The incident field is exactly $p=e^{ikz}$. The Sommerfeld exterior totals have identical complete complex far fields for their scattered parts. The real axial Dirichlet space $V$ at $k^2$ in $\Omega=B\setminus\overline A$ has dimension two, spanned by the two components of the common shell field $u=U_A|_\Omega$. In the axial sector there is exactly one lower shell eigenvalue, counted with multiplicity. The material normal derivative taken from the shell is $\gamma_D$, and
\[
 g_v(\omega)=-\frac{1}{4\pi}\int_{\partial D}e^{-ik\omega\cdot y}\gamma_D v(y)\,dS_y,\qquad |\omega|=1 .
\]
Assume this map on $V$ has real rank one. Choose $|\alpha|=1$ so that $\phi=\Re(\alpha u)$ spans its real kernel and put $\psi=\Im(\alpha u)$. For each wall write $r_D=\gamma_D\phi$, $s_D=\gamma_D\psi$. Write $C_D,J_D$ for the single layers with respective kernels $\cos(k|x-y|)/(4\pi|x-y|)$ and $\sin(k|x-y|)/(4\pi|x-y|)$.

There is a single nonzero real entire axial Helmholtz solution
\[
 W(x)=\frac{\alpha e^{ikz}+\bar\alpha e^{-ikz}}2+J_Ds_D(x)
     =\Re(\alpha p(x))-\frac{k}{4\pi}\int_{\mathbb S^2}e^{ik\omega\cdot x}g_\psi(\omega)\,d\omega . \tag{1}
\]
It equals $\phi$ in the shell and vanishes on both full walls. For either body,
\[
 \begin{array}{lll}
 W=\Re(\alpha U_D),&
 \Im(\alpha U_D)=\Im(\alpha p)-C_Ds_D &\text{in }G_D,\\
 W=C_Dr_D,& C_Ds_D=\Im(\alpha p) &\text{in }D .
 \end{array} \tag{2}
\]
In the convention with outgoing term $e^{ik|x|}f(\hat x)/|x|$, the common amplitude is $f=i\bar\alpha\,g_\psi$.

## proof

The second Green identity on the shell against each test plane gives equality of the two definitions of $g_v$ because the shell normal on the inner wall is minus the material normal. Rellich's lemma for outgoing solutions with zero far field and continuation in $G_B$ identify the totals there. Thus the pressure on $B$ is taken from the same smooth field across that wall. Invertibility of the component basis permits the indicated phase choice.

Write $S_D^+=C_D+iJ_D$. The zero extension $U_D^0$ from the exterior satisfies
\[
 \alpha U_D^0=\alpha p-S_D^+(r_D+i s_D).
\]
Indeed the left side has distributional source $(r_D+i s_D)dS$ under $\Delta+k^2$, as does the right side. Their difference is an entire outgoing solution, hence zero by imaginary flux and Rellich. This also gives the asserted amplitude by expansion at infinity. For real densities $r_D$ the outgoing layer $S_D^+r_D$ has zero far field, hence vanishes in $G_D$. In fact $J_Dr_D=0$ everywhere by the identity
\[
 \frac{\sin(k|x-y|)}{4\pi |x-y|}
   =\frac{k}{16\pi^2}\int_{\mathbb S^2}e^{ik\omega\cdot(x-y)}\,d\omega ,
\]
obtained by integration in polar angle. The identity gives the common entire correction in (1) as well. Taking real and imaginary parts **after** expanding the complex density gives (2). The exterior identity at $A$ proves the assertion on the shell. Continuity and the physical zero traces give the two complete nodal walls. The correction is $O(|x|^{-1})$ by its original sine kernel on either compact wall, so the sinusoid in (1) makes the entire solution nonzero. In particular no material restriction vanishes identically, by analytic continuation.

# Lemma 2. Spectral cost of the interface

## statement

Let $n_D,m_D$ denote respectively the number strictly below $k^2$ and the multiplicity at $k^2$ for the axial Dirichlet problem in $D$. Then
\[
 m_A,m_B\ge 1,\qquad n_B\ \ge\ n_A+m_A+2 . \tag{3}
\]

## proof

The first assertions follow from (1). Use the axial subspace of the physical three-dimensional Dirichlet form, equivalently with meridian weight $2\pi\rho$. In $H^1_0(B)$ put the axial modes of $A$ and $\Omega$ up to and including $k^2$, extended by zero. Their combined span $L$ has dimension $n_A+m_A+3$, and the shifted form $\int_B(|\nabla v|^2-k^2 v^2)$ is nonpositive there by disjoint interiors and spectral orthogonality. Its intersection with the axial eigenspace of $B$ at $k^2$ has dimension one. Indeed an element in the intersection restricts to an element of $V$ on the shell, and this restriction is injective by continuation. Its exterior-normal pressure on $B$ has zero plane integrals by Green's formula in $B$, so its restriction belongs to the kernel in Lemma 1. Conversely $W|_B$ belongs to this intersection. Axial eigenfunctions here solve the full equation by rotational averaging of arbitrary tests. In $L$ the subspace orthogonal to the $n_B$ lower states has nonnegative shifted form, and equality forces membership in the eigenspace at $k^2$ by the Dirichlet spectral expansion. Thus $\dim L-n_B\le 1$, which proves (3).

# Lemma 3. Analytic walls and the endpoint orders

## statement

In addition use the following structural hypotheses of the frozen doublet. The open positive-radius shell meridian is a Jordan disk bounded by the two wall arcs and the two free axis intervals with their endpoints. Let $v_1$ be the positive shell ground state. The quotient $\phi/v_1$ extends continuously to the meridian boundary with exactly two distinct zeros there. In the open meridian the zero set of $\phi$ is a single properly embedded smooth line. On each open wall arc the complex pressure $q_D=\partial_{\nu_D}U_D$ satisfies $\Im(\bar q_D\partial_\tau q_D)\ne0$, where $\tau$ is a unit meridian tangent.

Both walls are real analytic everywhere. A zero of $r_D$ on an open generating arc is simple and the two local meridian nodal branches of $W$ there cross orthogonally. At a pole where $r_D=0$, $W$ has order exactly three and $r_D$ vanishes to exactly second order along the meridian. The two boundary zeros above account for all the pressure zeros on the wall arcs including poles and all the free-axis zeros of the projection in the open intervals, each counted as a distinct point.

## proof

On either wall $\phi/v_1$ has limit $r_D/\gamma_D v_1$ since the denominator derivative is nonzero by the Hopf lemma. This holds at the poles as well by smooth division in normal coordinates. On an open axis interval $v_1>0$. This proves the counting assertion. Wherever $r_D\ne0$ the implicit function theorem applied to the entire real analytic $W$ makes the wall analytic.

At positive radius, at any zero of $r_D$, the entire gradient vanishes because the wall trace is zero. The identity
\[
 \Im(\bar q_D\partial_\tau q_D)=r_D\partial_\tau s_D-s_D\partial_\tau r_D
\]
gives $\partial_\tau r_D\ne0$. In orthonormal meridian coordinates tangent and normal to the wall at that point the Hessian has zero tangential entry by twice differentiating the wall trace. Its mixed entry is $\partial_\tau r_D$. The normal entry is zero by $W_{\rho\rho}+\rho^{-1}W_\rho+W_{zz}+k^2W=0$. Thus the leading polynomial in these coordinates $(x,y)$ is a nonzero multiple of $xy$. In the tangent sector divide $W(x,xt)$ by $x^2$ to obtain an analytic function with a simple zero in $t$ at $(0,0)$. There is a unique analytic branch with horizontal tangent and the given smooth wall must follow it on both sides. Interchanging coordinates gives the perpendicular branch. No other tangent directions are possible by the leading polynomial.

At a pole put $Z=z-z_0$ and let $R^2=\rho^2+Z^2$. Invariance makes the tangent plane horizontal, so the wall is $Z=h(\rho)$ with a smooth even signed-radius extension and $h=O(\rho^2)$. The leading homogeneous Taylor polynomial of $W$ there has finite degree $m\ge1$, and is harmonic and axially invariant. It equals
\[
 c R^m P_m(Z/R),\qquad c\ne0,
\]
where $P_m$ is the Legendre polynomial. Indeed the spherical equation reduces to $((1-t^2)P')'+m(m+1)P=0$ and the homogeneous axial polynomial gives a polynomial solution, unique up to scalar by the coefficient recurrence. The polynomials of degree $m$ have parity $(-1)^m$ and $m$ distinct roots in $(-1,1)$ by orthogonality to all lower degrees (integrate the equations against one another and test against the product of the sign-changing root factors). The horizontal wall forces $P_m(0)=0$, hence $m$ is odd and $P_m'(0)\ne0$. In signed-radius coordinates $W(\rho,0,z_0+\rho t)/\rho^m$ is analytic near $(0,0)$ with a simple zero in $t$ there. Its implicit solution gives $h(\rho)$ analytically, since $h(\rho)/\rho\to0$. The even analytic graph is analytic in $\rho^2$, giving three-dimensional analyticity.

If $r_D=0$ at the pole then $m\ge3$. Each of the $(m-1)/2$ roots strictly on the shell side of the horizontal tangent gives a separate local meridian arc in the open shell tending to the pole. Indeed in spherical coordinates with $t=Z/R$ the divided series $R^{-m}W$ is analytic near each such root at $R=0$, and the wall height is $O(\rho^2)$. Each arc occupies an end of the proper nodal line. To see the bound on ends explicitly, each such arc pulls back under a parametrization by $\mathbb R$ to a connected interval escaping every compact subset towards one end as the pole is approached. Two disjoint arcs cannot occupy the same end. The other boundary zero also attracts an arc. The open-wall case follows from the crossing just proved, the pole case follows from the same root argument, and at a free-axis zero the axial harmonic leading term has degree at least one and at least one simple Legendre root in $(-1,1)$, giving an arc by the same division. Consequently at most one end is available at the pole under consideration, forcing $m=3$. The leading cubic is $c(Z^3-3Z\rho^2/2)$. Its axial derivative on the graph has leading term $-3c\rho^2/2$, and the higher Taylor terms contribute $O(\rho^3)$ to the gradient. The unit normal is vertical up to $O(\rho)$, so the pressure has exact order two, also in arclength.

# Lemma 4. A single reflection and the two parity spaces

## statement

If even one material $D$ is invariant under $R:(x_1,x_2,z)\mapsto(x_1,x_2,2t-z)$, then $W$ has nonzero even and odd parts relative to $R$, at least one with a nonzero standing plane term in (1). Both are entire axial eigenfunction extensions for $D$. In particular $m_D\ge2$, and if $D=A$ then $n_B\ge n_A+4$.

## proof

Put $a+ib=\alpha e^{ikt}$ with $a,b$ real. The real and imaginary plane parts are
\[
 P=a\cos k(z-t)-b\sin k(z-t),\qquad
 Q=b\cos k(z-t)+a\sin k(z-t).
\]
Reflection commutes with each layer on $D$ by change of variables. Decompose fields and densities by the projectors $(I\pm R^*)/2$, where $R^*$ acts by composition. If the even part of $W$ vanished, the decay of its correction along the axis would force $a=0$. Then $J_D(s_D)_{\rm even}=0$ everywhere by (1). The corresponding outgoing layer of the real even density is real-valued in $G_D$. Its imaginary flux is zero, so its far field is zero by the radiation condition, and it vanishes in $G_D$ by Rellich and continuation. By (2) the even part of $\Im(\alpha U_D)$ is therefore just $b\cos k(z-t)$ in $G_D$, with $|b|=1$. This cannot have trace zero on $\partial D$, since its heights contain a nondegenerate interval by connectedness and bounded positive volume. If the odd part of $W$ vanished, the same argument gives $b=0$ and forces $a\sin k(z-t)$ to vanish on the full wall, again impossible.

Since $a^2+b^2=1$, at least one of the terms is nonzero. We do not infer that a nonzero parity part must contain an atom. Both parity parts vanish on the wall and are nonzero in the material by continuation. Their independence proves the multiplicity bound, and (3) gives the remaining inequality.

# Lemma 5. Finite point obstruction for the silent direction

## statement

Take any ordered real basis $(v,w)$ of $V$ with $v$ in the kernel of $g$. Put $j=J_A\gamma_Aw$, computed directly from the shell. In $\overline\Omega$ the four real columns
\[
 \cos kz,\quad \sin kz,\quad j,\quad v
\]
have rank exactly three as functions. Their unique relation up to scale can be written
\[
 v=A_0\cos kz+B_0\sin kz+C_0 j,\qquad
 A_0^2+B_0^2>0,\quad C_0\ne0. \tag{4}
\]
Here $A_0,B_0,C_0$ are real scalars. In particular a nonzero determinant at four shell points excludes a match in this branch, as does a nonzero three-column determinant of the first three functions at any three points of the nodal set of $v$, including arbitrary mixtures of wall points and interior nodal points. The sign of $C_0$ is the orientation of the change from $(v,w)$ to $(\Re u,\Im u)$.

## proof

Write $\phi=\lambda v$, $\psi=\sigma v+\delta w$. Both $\lambda,\delta$ are nonzero. The correction $J_D\gamma_D v$ vanishes by the plane average formula. Thus (1) gives (4) with coefficients $\Re\alpha/\lambda,-\Im\alpha/\lambda,\delta/\lambda$. The last sign is the sign of $\lambda\delta$, unchanged by the common phase rotation. The first three columns are independent on the shell. Indeed a dependence extends to all space by analyticity, and decay along the axis kills both sinusoid coefficients. The remaining function $j$ cannot vanish identically, since otherwise the corresponding real-density outgoing layer would be real-valued in $G_A$, and the flux and Rellich argument of Lemma 4 would give $g_w=0$. This proves the rank assertion and the determinant tests. The correction requires a full layer integral, not a finite list of far-field measurements.

# Theorem. Exclusions on the real rank-one branch

## statement
Under the physical, spectral and real rank-one hypotheses of Lemma 1 and the boundary and nodal hypotheses of Lemma 3, the silent direction must have the entire extension (1) with the same companion satisfying both identities (2). Both complete walls are analytic, with the pressure zeros and pole orders of Lemma 3. The material counts must satisfy (3). A match in this branch is impossible if either wall is nonanalytic, if the count bound fails, if on either material the axial eigenspace at $k^2$ consists only of restrictions of entire solutions decaying along the axis, or if even one material admits a horizontal reflection but lacks a nonzero entire axial Dirichlet eigenfunction extension in either parity at that frequency. It is also impossible if any determinant obstruction of Lemma 5 holds. These implications allow folded meridians and do not require a common reflection.

## proof
Apply Lemmas 1 through 5. For the decay test, any entire extension agreeing with $W$ in one material agrees everywhere by continuation. On the axis (1) is a unit-amplitude real sinusoid plus $O(|z|^{-1})$, so it does not decay. The reflection test uses the two complementary physical projections with the fixed coefficient-one incident wave. For a mixed incident field their missing and surviving parity terms need not have the complementary sinusoidal structure in Lemma 4. The spectral cost uses a common nodal wall inside a material, not a closed interior nodal line of the open shell. The conclusions are necessary conditions only. They do not exclude all analytic pairs with sufficiently many interior modes or establish a match.


Use AGENTS.md to verify the above proof for the statement.