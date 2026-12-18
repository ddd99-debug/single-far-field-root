Run_id: 20261218T101126Z_2777a8ee86a9. Statement: In the physical normalization of the problem and for each $k>0$ there exist smooth legal strict coaxial shells with $\lambda_1^{\rm ax}<\lambda_2^{\rm ax}=\lambda_3^{\rm ax}=k^2<\lambda_4^{\rm ax}$ and the two real pressure patterns $g_i$ linearly independent over $\mathbb R$. On these shells **both** $H(Y,EY)$ and $H(Y,EZT)$ are indefinite and the matrices are linearly independent. This rules out the stipulated physical match. These examples include the tuned shells of S2 for all sufficiently large n, and further examples with inner axial length greater than $2\pi/k$, failing the squared-radius condition (P) of the frozen RM and without a common horizontal reflection. Here $Y=\partial_1/k$, $E=\partial_z/k$, $Z=z\partial_1-x_1\partial_z$, $T=1+E^2$, and $H(P,Q)[\phi]=B(P\phi,Q\phi)$ with polarization on real shell modes. The assertion concerns these obstructions, without a claim of disjointness from all previous physical exclusions.. Proof:
# Lemma S1. A concentrated pressure limit on a strict shell

## statement
In axial coordinates take the spatial origin o on the axis. Let $A_n$ shrink into o in the sense $\overline A_n\subset B(o,\epsilon_n)$, $\epsilon_n\to0$. Let outer domains $B_n$ contain a fixed closed ball about o. Assume legal smooth coaxial connected walls, strict nesting and two real axial shell Dirichlet modes $\phi_{i,n}$ at the same fixed $k^2>0$. Suppose in the punctured ball these converge smoothly on compact subsets to solutions $F_i$ regular through o, with $v_i=F_i(o)>0$. Denote by v the column of these two numbers. Set $q_{i,n}=\partial_{\nu_{A_n}}\phi_{i,n}$ using the material normal, and
\[
 m_n=(4\pi v_1)^{-1}\int_{\partial A_n}q_{1,n}\,dS .
\]
Then $m_n>0$ eventually and $m_n\to0$. For any fixed real linear combination D of words in translations and rotations, including the identity, put $d_i=(DF_i)(o)$ and $e_i=(D^tF_i)(o)$, with transpose reversing words and negating generators. The ordered pressure matrix satisfies
\[
 \frac{M_n[D]}{m_n}\longrightarrow v d^t-e v^t,
 \quad M_n[D]_{ij}=\frac1{4\pi}\int_{\partial A_n}q_{i,n}D\phi_{j,n}\,dS.      \tag{S1}
\]
In particular this requires no control of curvatures or derivatives on the shrinking walls.

## proof
Take a small sphere centered at o where the $F_i$ are strictly positive and the enclosed ball has first Dirichlet eigenvalue above $k^2$. The approximating modes are positive on that sphere eventually. In the perforated ball they are nonnegative by testing the negative part, since extension by zero of that test belongs to the Dirichlet space of the ball. Hence $q_{i,n}\ge0$, with nonzero integral by Cauchy uniqueness (zero extension across the wall would be a Helmholtz solution vanishing on an open set). For each $0<\eta<v_2/v_1$, on a sufficiently small fixed sphere the same argument applies to
$(v_2/v_1+\eta)\phi_{1,n}-\phi_{2,n}$ and $\phi_{2,n}-(v_2/v_1-\eta)\phi_{1,n}$ for large n. Thus the conormal measures are squeezed between the corresponding multiples of the first one.

Let $B_\Sigma(a,b)=(4\pi)^{-1}\int_\Sigma(a\partial_\nu b-b\partial_\nu a)\,dS$ with outward normal on spheres and material normal on walls. For $j_0=\sin(k|x|)/(k|x|)$ the pairing $B_{\partial A_n}(\phi_{1,n},j_0)$ tends to zero by transfer to a fixed sphere and regularity of $F_1,j_0$ inside it. Since $j_0\to1$ uniformly on the shrinking wall, positivity gives $m_n\to0$. In particular $q_{i,n}dS/(4\pi m_n)\rightharpoonup v_i\delta_o$.

Green representation inside a fixed small sphere and outside $A_n$ gives $\phi_{i,n}=P_{i,n}-s_{i,n}$, where $P_{i,n}$ is the regular contribution of the sphere and
\[
 s_{i,n}(x)=\int_{\partial A_n}\frac{\cos(k|x-y|)}{4\pi|x-y|}\,q_{i,n}(y)\,dS_y .
\]
The real kernel suffices. On a smaller fixed sphere all jets of $s_{i,n}/m_n$ converge to those of $v_iG$, $G=\cos(k|x|)/|x|$, while $P_{i,n}$ tends with all jets to $F_i$ by the regular representation. Compute $-M_n[D]_{ij}=B(\phi_{i,n},D\phi_{j,n})$ there. The regular-regular term is zero, the singular-singular term is $O(m_n^2)$. The transfer $B(a,Db)=B(D^ta,b)$ follows for each generator by moving the sphere slightly, using invariance under the simultaneous isometry and zero divergence in a collar. For regular R, $B(G,R)=R(o)$ by a small sphere limit. Thus the two cross terms divided by $m_n$ give $-v_i d_j+e_i v_j$ in the pairing, proving (S1).

# Lemma S2. Exact tuning near a cylinder

## statement
Let $a_1<a_2$ be the first two positive zeros of $J_0$, and choose R and H by
\[
 (a_1/R)^2+(2\pi/H)^2=(a_2/R)^2+(\pi/H)^2=k^2 .
\]
Write $y=z+H/4$ so the fixed origin o has $y=H/4$. Use the open cylinder $Q=\{\rho<R,0<y<H\}$ as a limit only. For every sufficiently large n take the inner body to be a closed-ball interior at o of radius $\epsilon_n\downarrow0$, and the outer body to be
\[
 B_n(\lambda)=\left\{
 \left(\frac{\rho}{R(1+\sum_{l=0}^2\lambda_l\cos^l(\pi y/H))}\right)^{2n}
 +(2y/H-1)^{2n}<1\right\}.                                      \tag{S2}
\]
There is a fixed small closed three-parameter ball about zero on which the isolated two-eigenvalue cluster at axial indices 2 and 3 can be tuned exactly to $k^2,k^2$ for every large n. Every such choice of parameters in this ball converges to zero. Orthonormal real frames can be chosen so the tuned modes tend in the sense of S1 to
\[
 F_1=c_1J_0(a_1\rho/R)\sin(2\pi y/H),\qquad
 F_2=c_2J_0(a_2\rho/R)\sin(\pi y/H)
\]
with positive normalizing constants. The tuning persists under the further thin extensions specified in the theorem.

## proof
We adapt the crossing construction of the frozen N225, here with the cylinder as the limit of the **outer domain**. In Q, separation in the Dirichlet sine basis and the regular radial Bessel basis gives exactly one axial eigenvalue below $k^2$, two equal to it with the displayed basis, and a gap above. Indeed the radial Dirichlet disk modes in order zero have wavenumbers $a_j/R$ by the radial equation and regularity at the origin, and the only lower pair is $(1,1)$. Both $F_i(o)>0$. For small parameters the expression in parentheses in the denominator of (S2) is positive. Its level surface is smooth real analytic with nonzero defining gradient, by the radial derivative off the axis and the height derivative at the poles. All the indicated domains are connected with connected exterior and connected complete wall by their positive radius graphs. The limiting deformed cylinder $Q(\lambda)$ has this same height interval and side radius $R(1+\sum_l\lambda_l\cos^l(\pi y/H))$.

Use a common larger ball and the axial $L^2$ space there. Extend each Dirichlet inverse of $-\Delta$ by zero outside its domain, including restriction of the load. The inverses of the perforated domains converge in operator norm uniformly on a small closed parameter ball to those of $Q(\lambda)$. In detail, pass along any $\lambda_n\to\lambda$ and any weakly convergent bounded sequence of loads. The extended solutions are bounded in $H^1_0$ of the larger ball by Poincaré, hence subsequentially strongly convergent in $L^2$. Their limits vanish a.e. outside $Q(\lambda)$ by the explicit shapes and belong to its zero-trace space by the Lipschitz zero extension characterization. Compact tests in $Q(\lambda)$ avoiding o are eventually admissible, and are dense by a cutoff on a ball of radius $2\delta$ equal to zero at radii below $\delta$ with gradient bounded by $2/\delta$ and Dirichlet cost $O(\delta)$. Rotation averaging preserves axial tests. Passing to the weak equation identifies each limit as the inverse on the limiting domain applied to the weak load limit. The same proof for $Q(\lambda_n)$ itself, and testing almost maximizing sequences for any putative norm discrepancy, proves uniformity. At fixed n norm continuity in parameters follows by this argument on the smooth varying domains with fixed inner ball.

A fixed isolated contour about $k^{-2}$ therefore gives rank-two projections at indices 2 and 3 for the inverses, uniformly for all small parameters and large n. Project the two fixed $F_i$ extended by zero and orthonormalize by their positive Gram inverse square root. Let $L_n(\lambda)$ be the compressed real symmetric matrix of the inverse minus $k^{-2}I$ in this frame. It converges uniformly to $L_\infty(\lambda)$, which vanishes at zero. Its linearization on the limit cylinder is
\[
 [L_\infty'(0)\lambda]_{ij}=k^{-4}\int_{\text{side}}
 R\sum_l\lambda_l\cos^l(\pi y/H)\,\partial_\rho F_i\,\partial_\rho F_j\,dS. \tag{S3}
\]
Here is a justification including the cylinder edges. Pull back by radial scaling by $1+\sum_l\lambda_l\cos^l(\pi y/H)$, keeping y fixed, with the square-root Jacobian for a unitary identification. The pulled Dirichlet forms are differentiable on a fixed form domain by the smooth coefficients and uniform invertibility, so inversion and contour projection give differentiable operators. A differentiable frame obtained in the pulled space suffices since the original continuous frame differs by an orthogonal matrix tending to the identity and the compressed matrix at zero vanishes. Frame derivatives vanish from the derivative there. For deformation vector X the derivative of the form minus $k^2$ times mass on $F_i,F_j$ integrates
\[
 \operatorname{div}\{X(\nabla F_i\cdot\nabla F_j-k^2 F_iF_j)
 -(X\cdot\nabla F_i)\nabla F_j-(X\cdot\nabla F_j)\nabla F_i\}.
\]
Indeed expanding the divergence cancels second derivatives by the eigen-equations and leaves the Jacobian and two inverse-gradient derivatives. Density derivatives pair to zero by the weak eigen-equations. The fields are smooth through the edges, which have zero area, and X is tangent on the caps. The side value is minus the product in (S3), and inverse differentiation supplies $-k^{-4}$. This proves (S3). The three products on the side are nonzero constant multiples of $\sin^2(\pi y/H)$ times $1,\cos(\pi y/H),\cos^2(\pi y/H)$ in some order. Hence the linearization $L'$ is invertible by the positive Gram matrix.

Shrink the closed parameter ball until
$\|\lambda-(L')^{-1}L_\infty(\lambda)\|\le\|\lambda\|/3$ there. Uniform convergence gives a self-map of this ball with strict margin by replacing $L_\infty$ by $L_n$. Brouwer's theorem supplies a zero. Every sequence of zeros there tends to zero by the limiting bound. Both eigenvalues then equal $k^2$, and $L^2$ convergence of frames improves to smooth convergence on compact subsets of $Q\setminus\{o\}$ by interior elliptic estimates. These estimates follow also by iterating local Laplacian estimates on nested compact neighborhoods with right hand side $-k^2\phi$ and using Sobolev embedding.

# Theorem. Indefinite translation and rotation matrices at an exact doublet, also with a long inner body

## statement
In the physical normalization of the problem and for each $k>0$ there exist smooth legal strict coaxial shells with $\lambda_1^{\rm ax}<\lambda_2^{\rm ax}=\lambda_3^{\rm ax}=k^2<\lambda_4^{\rm ax}$ and the two real pressure patterns $g_i$ linearly independent over $\mathbb R$. On these shells **both** $H(Y,EY)$ and $H(Y,EZT)$ are indefinite and the matrices are linearly independent. This rules out the stipulated physical match. These examples include the tuned shells of S2 for all sufficiently large n, and further examples with inner axial length greater than $2\pi/k$, failing the squared-radius condition (P) of the frozen RM and without a common horizontal reflection. Here $Y=\partial_1/k$, $E=\partial_z/k$, $Z=z\partial_1-x_1\partial_z$, $T=1+E^2$, and $H(P,Q)[\phi]=B(P\phi,Q\phi)$ with polarization on real shell modes. The assertion concerns these obstructions, without a claim of disjointness from all previous physical exclusions.

## proof
For axial inputs define $U=[-\sum_{i<j}(x_i\partial_j-x_j\partial_i)^2,E]$. Then
\[
 U=-2kzT-2\rho\partial_\rho E-2E,\qquad U^t=U,\qquad [U,E]=2T.
\]
Indeed $[Z,E]=-Y$, $[Z,Y]=E$ and the same formulas hold in the second transverse coordinate. Summing gives $U=\sum_{j=1,2}(Z_jY_j+Y_jZ_j)$ and $\sum Y_j^2=-T$. Inside a pairing against an axial field, azimuthal averaging replaces $Y^2$ by $-T/2$ and $YZ$ by $(U-2E)/4$. Transfer as in S1 and discard self-transpose terms from equal-input pairings. This gives
\[
 H(Y,EY)[\phi]=\tfrac12 B(\phi,ET\phi),\qquad
 H(Y,EZT)[\phi]=-\tfrac14 B(\phi,S\phi),
 \quad S=(EUT+TUE)/2=EUT+T^2-2E^2T .
\]
Both ET and S are skew under transposition. Consequently for the S2 frames, with $A_i=(ETF_i)(o)$ and $b_i=(SF_i)(o)$ and $\mathrm{sym}(v,A)=(vA^t+Av^t)/2$, (S1) gives the limits
\[
 m_n^{-1}H(Y,EY)\to-\mathrm{sym}(v,A),\qquad
 m_n^{-1}H(Y,EZT)\to\tfrac12\mathrm{sym}(v,b).
\]
Set $\beta=\pi^2/(kH)^2=(a_2^{\,2}-a_1^{\,2})/(4a_2^{\,2}-a_1^{\,2})$ where the $a_j$ in this fraction denote the Bessel zeros of S2. For the first and second modes respectively take $j=2,1$. Then $T F_i=(1-j^2\beta)F_i$. At the origin, $S F_i=(-T^2-4E^2T)F_i$ by differentiating the z factor in U. Thus
\[
 A_1=0,\quad A_2>0,\qquad b_i/v_i=-(1-j^2\beta)(1-5j^2\beta).
\]
One has $1/20<\beta<6/25$. Indeed the first Bessel zero lies in $(2,3)$ by the alternating series of $J_0$ (positive through 2 by pairing terms and negative at 3 even truncating after the term of degree eight). Consecutive zeros starting at the first have spacing between $\pi/\sqrt{1+1/16}$ and $\pi$ since $\sqrt{x}J_0(x)$ satisfies $u''+(1+1/(4x^2))u=0$. For instance the continuous angle of $(u',\gamma u)$ has derivative $\gamma(u'^2+(1+1/(4x^2))u^2)/(u'^2+\gamma^2u^2)$, so use $\gamma=1,\sqrt{1+1/16}$. These bounds give $19/16<a_2^2/a_1^2<19$ as needed. Hence $b_1\ne0$ and the two b ratios differ by $3\beta(6-25\beta)\ne0$. Each limiting matrix is indefinite since $\det\mathrm{sym}(v,h)=-(v_1h_2-v_2h_1)^2/4$. The matrices are independent by $A_1=0$, $b_1\ne0$ and injectivity of $h\mapsto\mathrm{sym}(v,h)$. Both properties persist for all sufficiently large n uniformly over the tuned choices, by the sequential assertions of S2.

Here is a long-body version. Fix $0<s<H/4<d<H$ with $d-s>2\pi/k$, possible since $\beta<1/4$, choosing $s+d=H$. For each fixed large n replace the small ball by a positive squared-radius graph over $(s,d)$ tending uniformly as $\delta\downarrow0$ to
\[
 G_0(y)=\max(\epsilon_n^2-(y-H/4)^2,0).
\]
Specifically divide $G_0$ by $(y-s)(d-y)$, extending the quotient continuously by zero, approximate it uniformly within $\delta$ by polynomials and add $2\delta$ before multiplying back. This gives smooth connected complete embedded walls with simple squared-radius ends, connected exterior and strict nesting uniformly over the parameter ball for small enough $\delta$. Off the closed ball and the axial segment, compact fluid sets are eventually preserved. The thin segment has zero Dirichlet capacity in three dimensions: on a bounded cylinder use a radial cutoff rising logarithmically from zero at $\rho=\eta^2$ to one at $\rho=\eta$, with energy $O(1/|\log\eta|)$, applying it to compact tests. Thus the compactness proof in S2 for fixed n and $\delta\downarrow0$ gives uniform norm convergence to the small-ball inverses. The limiting tests can avoid the axis by the cutoff, and the limit functions vanish a.e. on the ball by interior compact inclusion. The tuning self-map retains its strict margin, so exact zeros persist. Along any sequence of these zeros with $\delta\downarrow0$ a subsequence tends to a tuned parameter for that n. Fluxes converge on a fixed separating surface enclosing the ball and segment and lying inside all nearby outer domains, by interior smooth convergence there. Such a surface can be a thin smooth rounded cylinder spanning a slightly larger interval inside $(0,H)$, of radius greater than $\epsilon_n$ and smaller than the common available side radius. Thus the two strict matrix properties persist for every sufficiently small $\delta$ at each sufficiently large n.

The long graph violates (P), since (P) would imply $G(y)/(y-s)^2$ nonincreasing and this fails already at two fixed interior heights by the uniform limit, one between s and the lobe and one at $H/4$. The only possible horizontal reflection of the outer body is about $H/2$, which does not preserve the limiting lobe and hence fails for small $\delta$. The inner bodies can all be made so thin transversely that $\lambda_1(A)>k^2$, by one-dimensional Dirichlet Poincaré on a containing strip in $x_1$. If a real combination of the pressure far patterns vanished, its outgoing single layer on the inner wall would be zero outside by Rellich uniqueness, zero inside by continuity of the trace and this gap, and its density would vanish by the normal jump. The corresponding zero-Dirichlet shell mode is zero by Cauchy uniqueness. This proves rank two, with the convention $g_i=-(4\pi)^{-1}\int q_i e^{-ik\omega\cdot x}\,dS$.

Finally both members of each tested pair annihilate the sole incident plane. Their physical outputs would be outgoing, so $B(Pu,Qu)=0$ by transfer to infinity. If $\Re u,\Im u$ form a real basis, expanding this complex bilinear identity forces H to have equal diagonals and zero off-diagonal in that basis, impossible for an indefinite matrix. Independence follows here also directly: a constant-phase real total on an open shell would have that property in the whole connected exterior by unique continuation, impossible along the positive axis for $e^{ikz}+O(1/|z|)$. The examples test actual tuned doublets and do not assert any corresponding same-field pairs.


Use AGENTS.md to verify the above proof for the statement.