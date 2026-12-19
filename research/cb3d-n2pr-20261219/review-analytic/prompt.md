Run_id: 20261219T040333Z_615a7e784a9c. Statement: Under Lemma 3, for any integer $N\ge1$ choose either collection of N velocities as there. For $a\in\mathbb R^N$ small let $D(a)$ be the solid under normal graph $\sum a_i v_i$. Let j be **any** ordered axial Dirichlet index of the reference material at $k^2$, counting multiplicity. Scale $D(a)$ about the origin by $\sqrt{\lambda_j^{\rm ax}(D(a))}/k$ and use the scaled geometry at the same prescribed k. Then for fixed finite m and constants $c,C>0$ independent of small a,
\[
 c|a|\le\inf_{\|h\|=1}
 \big(\|H(a)h\|^2+k^2\|P_mR(a)h\|^2\big)^{1/2}\le C|a|.              \tag{A4}
\]
The scaled walls have exact material resonance, remain legal, and in the analytic choice are real analytic. Thus for each nonzero sufficiently small a this wall on either side excludes a strict nested real rank-one match with any other legal coaxial wall for which the shell total's two real components span the full axial shell eigenspace. There is no assertion that such a reference exception exists. The analytic-arc observation theorem of Lemma 2 is unconditional under its own hypotheses.. Proof:
# Lemma 1. Real operators along changes of shape

## statement
Fix a bounded smooth connected open solid with complete smooth compact connected embedded one-sided boundary $\Gamma$ and connected exterior, invariant under rotations about the vertical axis and meeting the axis in material. Use rotationally equivariant $C^2$ embeddings of this wall onto moving smooth walls, locally near any one embedding, and $k>0$. Write $S=C+iJ$ for the layer with kernel $e^{ik|x-y|}/(4\pi|x-y|)$ split into cosine and sine parts, $p=e^{ikz}$ and $b=\nu_z$ for the material outer normal. On real axial $L^2(dS)$ use
\[
 H=2(\partial_\nu^- C+kbJ),\qquad R=(I-\Pi_p)S,\qquad G h=(Hh,kRh)
\]
with interior derivative, traces, Hermitian projection onto the complex line of the plane trace, and real codomain (split the second component into two). Use unitary pullbacks by the positive square root of the surface Jacobian on both domain and targets. Then $G$ is real analytic in embedding and frequency in operator norm and differs compactly from $h\mapsto(h,0)$. Its real kernel has dimension at most one. Nonzero kernel is equivalent to an entire real extension of a unit phase projection of the exterior Dirichlet total for the coefficient-one plane, with Sommerfeld outgoing correction.

## proof
The normal jump gives $H=I+2(K_C^*+kbJ)$, where the normal derivative kernel uses the observation normal. Write $F$ for an embedding. In a fixed smooth local chart, the difference $F(x)-F(y)$ is bounded by a constant times chart distance r, and its scalar product with the observation normal is $O(r^2)$ by Taylor expansion. These bounds persist in a small complex $C^2$ neighborhood with bilinear dot product, normal formed by normalized cross product with the local choice of orientation, and the square root of the squared chord length chosen near the positive length. Indeed the squared chord length divided by $r^2$ stays in a bounded right half-plane away from zero, by the lower bound for the fixed embedding and a small Lipschitz perturbation. Separated pairs are controlled by compact embeddedness. Surface factors and their square roots have the same local analytic branches. Thus the compact parts have holomorphic kernels off the diagonal with bound $C/r$ locally uniform. At distance below h their norm is $O(h)$ by the two-sided Schur test on a surface. Away from the diagonal they are analytic in Hilbert-Schmidt norm by ordinary power series with a uniform radius. Norm limits give holomorphy and compactness. The conjugate plane in the projection is continued using $e^{-ikz}$, its denominator on real parameters is surface area, and the split real and imaginary parts use the separate cosine and sine formulas. In particular complexifying an adjoint below means continuing the real transpose coefficients, not taking parameter conjugation at nonreal values.

For real $h$ in the kernel one has $Sh=c p$ on the wall. In the exterior $Sh=c(p-U)$ by uniqueness. Inside, $Ch=\Re(cp)$ by the trace and the identity $\partial_\nu^- Ch=-kbJh$ giving identical Cauchy data. If $c=0$, the jump in the derivative of $Ch$ gives $h=0$. Otherwise
\[
 W_h=Jh-\Im(cp)
\]
is entire, vanishes on the wall, and equals $\Re(icU)$ in the exterior, nonzero by the far axis sinusoid. Two independent real vectors would give independent phase projections by injectivity of $h\mapsto c$, forcing an entire outgoing extension of $U-p$ and contradicting its trace. Conversely if $\Re(\alpha U)$ extends entirely, $|\alpha|=1$, let $\alpha\partial_\nu U=r+is$. The layer $Sr$ is the extension inside and zero outside by interior Green representation, $Jr=0$. By exterior zero extension $S(r+i s)=\alpha p$ inside, so $Cs=\Im(\alpha p)$ there and $Ss=-i\alpha p$ on the wall. This gives $Hs=0$, $Rs=0$, $s\ne0$.

# Lemma 2. A relative finite observation estimate through rank changes

## statement
Along a connected open real analytic parameter interval with the embeddings and positive frequencies of Lemma 1 analytic (in the indicated norms), let $P_m$ be the first m vectors of a fixed complete smooth orthonormal system on the reference axial wall space, acting by orthogonal projection on both real components of the residual. On any compact subinterval K, for any $0<\epsilon<1$ a common finite m gives
\[
 (1-\epsilon)\|G(t)h\|^2
 \le\|H(t)h\|^2+k(t)^2\|P_mR(t)h\|^2
 \le\|G(t)h\|^2.                                                   \tag{A1}
\]
One can take orthogonalized polynomials in reference normalized cumulative area. If at any parameter the kernel vanishes, nontrivial kernels occur only at isolated parameters, finitely many on K. Near any such parameter $t_*$, the minimum modulus of the middle measurement (square root) is bounded above and below by positive constants times $|t-t_*|^d$ for some positive integer d.

## proof
Write $G=G(t)$ after pullback. At a fixed $t_0$ let $E=\ker G(t_0)$ and $Y=E^\perp$. The restriction $G_Y$ at $t_0$ is bounded below since $G^\dagger G$ is identity plus compact and selfadjoint. This persists locally. Thus the orthogonal projection onto $G(t)Y$ is
\[
 B(t)=G_Y(t)(G_Y(t)^\dagger G_Y(t))^{-1}G_Y(t)^\dagger ,
\]
real analytic. If E is one dimensional take unit e spanning it and form $w(t)=(I-B(t))G(t)e$. Either w vanishes identically locally, or after division by $(t-t_0)^d$ for some finite order $d\ge1$ one gets a continuous nonvanishing vector locally. This follows from its norm-convergent Taylor series. In particular accumulation of kernel points forces a whole neighborhood of kernel points, and the identically singular alternative propagates by connectedness. This proves discreteness in the presence of a regular point. Equivalently one can apply analytic Fredholm theory to the locally complexified real operator $G^\dagger G$.

For $h=y+a e$ write
\[
 G(t)h=G_Y(t)\big(y+a(G_Y^\dagger G_Y)^{-1}G_Y^\dagger G(t)e\big)+a w(t).
\]
This splitting is orthogonal and the triangular coordinate change and inverse are uniformly bounded locally. It yields the minimum modulus comparison in the isolated case by using the lower bound on Y, and choosing the first term zero for the reverse bound. If E is zero just use $Y$ alone. The discarded tail on the first summand is uniformly small relative to its norm, by norm continuity and compactness of the residual operator on a closed small interval, and the lower bound on Y. On the second summand it is also uniformly relatively small since the normalized nonzero directions up to sign belong to a compact set by the divided formula, with nothing to estimate if identically zero. Adding the two bounds by Cauchy-Schwarz and taking a finite cover proves (A1), including the actual singular points. The minimum modulus comparison for the truncated measurement follows as well.

The argument only uses a single analytic parameter. It covers fixed walls over compact positive frequency intervals, where a regular point exists because an entire real projection gives a nonzero interior Dirichlet mode and the spectrum is discrete. Along analytic material eigenfrequency branches one applies the statement to each continued branch. A crossing does not in itself switch analytic labels. A finite collection of such arcs can use the maximum m, with isolated exceptions on each arc having a regular point. Extension to an endpoint here requires that the analytic data extend through it with valid geometry and positive frequency.

# Lemma 3. Transversality to the whole single-wall kernel

## statement
Suppose a reference wall as in Lemma 1 is real analytic, at fixed $k>0$ with $\ker G=\mathbb Re$, e a real unit vector. On any proper open meridian subarc away from poles with nonempty open complement, one can choose arbitrarily many linearly independent smooth axial normal velocities supported there such that
\[
            \int_\Gamma v\,\partial_\nu u_i\,\partial_\nu u_j\,dS=0       \tag{A2}
\]
for all pairs in a real orthonormal basis of the full interior axial Dirichlet eigenspace at $k^2$. On their finite-dimensional span the map
\[
       v\longmapsto (I-B(0))G'[v]e                                     \tag{A3}
\]
is injective, where $B(0)$ projects onto the range of $G$ and the derivative uses fixed frequency and normal graphs. One can instead take the velocities real analytic over the whole wall, retaining (A2) and injectivity but dropping the support condition.

## proof
The moment conditions are finite linear constraints on the infinite-dimensional space of supported velocities. In fact (A3) is injective there even before imposing them. If its value vanishes, closed range supplies a real $\dot h$ such that $G'[v]e+G\dot h=0$. Along the graph $tv$ use the physical densities $h_t$ whose pullbacks are $e+t\dot h$. Write $c_t$ for the plane projection coefficient of $S_t h_t$. The real fields
\[
              W_t=J_t h_t-\Im(c_t p)
\]
are entire and differentiable in t with entire derivative at zero. Indeed the sine kernel is an entire wave by its plane integral with smooth bounded frequency sphere, so differentiating the moving surface integral after pullback is valid with all spatial derivatives on compact sets and also for complex spatial variables. On the moving wall the trace of $W_t$ is exactly $\Im R_t h_t$, whose pullback is $O(t^2)$ in $L^2$ by analyticity. Differentiating there, using the zero reference trace to drop the change of Jacobian, yields
\[
                \dot W_0|_\Gamma+v\,\partial_\nu W_0=0 .
\]
This equality of continuous functions holds pointwise. The first term is real analytic on the connected analytic wall and zero on the open complement of the support, hence zero everywhere. The normal derivative of the nontrivial $W_0$ cannot vanish on any open patch by Cauchy uniqueness, so $v=0$.

To obtain analytic variations, axial polynomials in physical coordinates are dense in the smooth axial functions in $C^2$ norm: extend smoothly to an ambient neighborhood with cutoff, convolve with Gaussians, approximate on a compact set with derivatives by their entire Taylor polynomials, and average rotations. Select a maximal independent list of the moment functionals on smooth axial functions. By this density there are analytic correctors giving an invertible square matrix for the list. Approximate the chosen finite velocities and correct the moments exactly, with corrections tending to zero. The derivative in (A3) is continuous in the $C^2$ velocity by Lemma 1 and injectivity on a finite-dimensional span persists for close bases.

# Theorem. Resonance-preserving exclusion in arbitrary finite dimension

## statement
Under Lemma 3, for any integer $N\ge1$ choose either collection of N velocities as there. For $a\in\mathbb R^N$ small let $D(a)$ be the solid under normal graph $\sum a_i v_i$. Let j be **any** ordered axial Dirichlet index of the reference material at $k^2$, counting multiplicity. Scale $D(a)$ about the origin by $\sqrt{\lambda_j^{\rm ax}(D(a))}/k$ and use the scaled geometry at the same prescribed k. Then for fixed finite m and constants $c,C>0$ independent of small a,
\[
 c|a|\le\inf_{\|h\|=1}
 \big(\|H(a)h\|^2+k^2\|P_mR(a)h\|^2\big)^{1/2}\le C|a|.              \tag{A4}
\]
The scaled walls have exact material resonance, remain legal, and in the analytic choice are real analytic. Thus for each nonzero sufficiently small a this wall on either side excludes a strict nested real rank-one match with any other legal coaxial wall for which the shell total's two real components span the full axial shell eigenspace. There is no assertion that such a reference exception exists. The analytic-arc observation theorem of Lemma 2 is unconditional under its own hypotheses.

## proof
First the scale factor is $1+O(|a|^2)$ uniformly, including ordered eigenvalue crossings. For detail, extend the normal graph displacements linearly in a to smooth compactly supported equivariant vector fields in a tubular neighborhood, adding them to the identity. For small a these are diffeomorphisms. Pull back the axial Dirichlet and mass forms $A_a,B_a$ to $H^1_{0,\rm ax}(D(0))$. They vary analytically in bounded form norm by the Jacobian and inverse matrix formulas. On the reference eigenspace the first variation of $A-k^2B$ is minus the integral in (A2). Indeed for displacement V its integrand is the divergence of
\[
 V(\nabla u_i\cdot\nabla u_j-k^2u_i u_j)
   -(V\cdot\nabla u_i)\nabla u_j-(V\cdot\nabla u_j)\nabla u_i
\]
by the eigenfunction equations, and the boundary gradients are normal. The axial weak equations give the full PDE by rotational averaging. Thus the entire first variation block vanishes. Min-max and comparability of the forms give $\lambda_j(a)=k^2+O(|a|)$ initially. For a corresponding normalized pulled-back eigenfunction the energy norm is bounded uniformly. Project its weak equation onto the energy-orthogonal complement of the reference cluster. On that complement $A_0-k^2 B_0$ is boundedly invertible into its dual by compact resolvent and the fixed gap to the rest of the spectrum, and the right side after transfer is $O(|a|)$. Thus the complementary part is $O(|a|)$ in energy. Testing with the reference cluster part, the unperturbed shifted form vanishes, the perturbed shifted block is $O(|a|^2)$ by (A2), and the mixed term is also $O(|a|^2)$ by the complement estimate. The mass pairing tends to one. This proves the claimed uniform scale estimate without a smooth selection of eigenvectors.

For the scaled walls write $G(a)=G(0)+G'[\sum a_i v_i]+O(|a|^2)$ by Lemma 1. Small perturbations preserve the smooth embedded wall and its sides, and keep the open axis intersection. Use $Y=e^\perp$ and the range projection for $G(a)|_Y$ as in Lemma 2. It varies by $O(|a|)$. The remaining orthogonal vector is
\[
 w(a)=(I-B(0))G'[\textstyle\sum a_i v_i]e+O(|a|^2).
\]
By (A3) its norm is bounded above and below by positive multiples of $|a|$. The triangular splitting of Lemma 2 gives these bounds for the full minimum modulus. The residual tails on the Y part are uniformly relatively small by compactness and continuity. The nonzero normalized w directions form a relatively compact set because at zero they approach the unit sphere in the finite-dimensional derivative image, and away from zero the maps are continuous by min-max. This proves the same comparison after keeping finitely many residual rows as claimed. Unitary transport identifies the rows with smooth physical rows on each scaled wall.

Finally if a rank-one match as stated occurred, equality of far fields gives equality of the totals outside the outer body by Rellich and continuation. The two real components of the shell total are independent by continuation and the distant axial sinusoid. Their pressures on both walls are the physical pressures, and the rank-one hypothesis means some $r=\Re(\alpha q)$ with unit phase has zero far transform on the wall in question. The transform here is the integral of $-e^{-ik\omega\cdot y}r/(4\pi)$ and agrees between walls by Green's formula. Hence $Sr$ vanishes outside by Rellich, so $Jr$ vanishes identically. The physical representation $U=p-Sq$ then makes $\Re(\alpha U)=\Re(\alpha p)+J\Im(\alpha q)$ outside, giving an entire quadrature. Lemma 1 contradicts (A4). This uses no assumption on where the short wall lies. An allowed perturbation family does not imply any given wall can be moved along a path of matches.


Use AGENTS.md to verify the above proof for the statement.