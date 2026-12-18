Run_id: 20261218T101225Z_9546410249fe. Statement: For each prescribed $k>0$ there are legal smooth strict axial pairs meeting the axis with exactly $\lambda^{ax}_1<\lambda^{ax}_2=\lambda^{ax}_3=k^2<\lambda^{ax}_4$ for which the necessary kernel inclusion (K) defined in K1 below fails. More specifically for all sufficiently late pairs in K2 the two real transforms are independent and a real polynomial R of degree at most 14 satisfies $R(i)=0$, $N_R=0$, $M_R\ne0$ exactly on the individual shell. This finite-order exclusion persists locally relative to smooth axial deformations preserving that spectral position and occurs also with folded walls. It excludes a physical coefficient-one match there. It does not assert novelty of nonmatching for small obstacles, a uniform degree for general geometries, or a universal N2 exclusion.. Proof:
# Lemma K1. Test and exclusion

## statement

Use $d=e_z$, incidence $p=e^{ikz}$ and full three-dimensional Helmholtz and Sommerfeld conditions. The two smooth connected bounded sound-soft materials have connected exteriors, compact connected embedded one-sided full walls, $\bar A\subset B$, and common rotation axis z meeting both open materials. Use any real basis $(v_1,v_2)$ of the two-dimensional real axial shell Dirichlet space at $k^2$. On A write $q_j=\partial_{\nu_A}v_j$ in the material outward normal. For real polynomials R set
\[
 E=\partial_z/k,\quad T=1+E^2,\quad A_0=-\sum_{a<b}(x_a\partial_b-x_b\partial_a)^2,
 \quad D_R=-A_0 T R(E)/4,
\]
\[
 \begin{split}
 g_j(\mu)&=-(4\pi)^{-1}\int_{\partial A}q_j e^{-ik\omega\cdot x}\,dS,\qquad \mu=\omega_z,\\
 (M_R)_{jl}&=(4\pi)^{-1}\int_{\partial A}q_j D_R v_l\,dS,\qquad
 (N_R)_{jl}=-\tfrac14\int_{-1}^1 w\overline{L g_j}\,g_l R(i\mu)\,d\mu,\qquad
 w=1-\mu^2,\quad L=-\partial_\mu(w\partial_\mu).
 \end{split}
\]
Then equality of the full complex far fields requires
\[
 R(i)=0,\quad N_R=0\quad\Longrightarrow\quad M_R=0.                 \tag{K}
\]
Both sides of this implication are independent of real basis and the A data can be replaced by the B data with the corresponding material normal.

## proof

Use $[v,h]=(4\pi)^{-1}\int(v\partial_\nu h-h\partial_\nu v)$ on a complete oriented separating surface, with direction toward B on an interior separator. In particular $M_{jl}=-[v_j,D_R v_l]$. All fields in each bracket solve Helmholtz in the shell, as do the testing planes. Green's formula proves wall independence. The matrices transform by congruence and are real by reflection $g_j(-\mu)=\overline{g_j(\mu)}$. If a match holds, Rellich and continuation give a common total $u=U_A$ outside B and an axial expansion $u=\sum c_jv_j$ on the shell. The two coefficient columns $c,\bar c$ are independent, since any vanishing real projection continues to a remote axial ray contradicting the nondecaying projected incident sinusoid. The outgoing amplitude with convention $e^{ikr}/r$ equals $f=\sum c_jg_j$ by the exterior representation $u=p-S_A^+q$ with $S^+$ the outgoing single layer of kernel $e^{ik|x-y|}/(4\pi|x-y|)$. This representation follows by extending u by zero in A, with distributional source $q\,dS$ for $\Delta+k^2$, then using uniqueness of an entire outgoing solution.

$D_R u$ is outgoing because $Tp=0$ and $R(E)p=R(i)p$. Its amplitude $h=-L(wR(i\mu) f)/4$ follows from the rotation action on the sphere and the translation action $i\mu$ on the outgoing expansion, differentiable to all fixed orders by exterior Green representation. Its two endpoint values vanish for $R(i)=0$, since then $wR(i\mu)$ has double zeros. The plane-outgoing brackets at infinity are $[p,D_Ru]=-h(-1)$ and $[\bar p,D_Ru]=-h(1)$ by the plane-wave Green representation or integration by parts of $\frac12\int e^{ikr(1\pm\mu)}(ikr(1\mp\mu)h+O(1))d\mu$ with smooth bounded remainders. The outgoing-outgoing bracket vanishes, and conjugating the first outgoing wave gives $ik\int_{-1}^1\bar f h=ik c^*N_R c$ by radial differentiation and spherical integration by parts. Thus the two zero hypotheses in (K) force $c^tM_R c=c^*M_R c=0$. Reality of M and independence of the columns give (K).

# Lemma K2. Exactly tuned smooth shells

## statement

Let $b_1<b_2$ be the first two positive zeros of $J_0$. Take $Q=\{\rho<R_*,0<z<H\}$ with
\[
 (b_1/R_*)^2+(2\pi/H)^2=(b_2/R_*)^2+(\pi/H)^2=k^2.
\]
Let $o=(0,0,t)$ with $t=H/4$, **keeping the coordinate origin at height zero**. There exist smooth outer bodies converging to Q with small balls $A_j$ at o of radii $a_j\downarrow0$ removed as inner material, giving the exact spectral position of the theorem. On compact subsets of $Q\setminus\{o\}$ a real orthonormal pair of shell modes converges in all smooth norms to
\[
 F_1=c_1 J_0(b_1\rho/R_*)\sin(2\pi z/H),\qquad
 F_2=c_2 J_0(b_2\rho/R_*)\sin(\pi z/H)
\]
with positive normalizers in volume measure. The outer walls may include overhangs.

## proof

The equations have a positive solution by subtraction and scaling. Separation into disk radial eigenfunctions regular at zero and height sines gives just this isolated crossing in the real axial sector, with only $(1,1)$ lower. All forms use three-dimensional volume, hence radial weight $2\pi\rho$. We give the tuning details since two nearby simple levels would not do.

Round the two circular edges inside Q in meridian boxes of size tending to zero, smoothly joining the unchanged faces, and keep a fixed open side interval away from the boxes. On a disjoint shrinking side interval one may also insert a smooth embedded overhang of size tending to zero inside Q. For instance in inward-distance and upward-height coordinates on a side box use a rescaled polygonal detour through $(0,0),(0,1),(1,2),(2,1),(3,2),(3,3),(0,4),(0,5)$, rounding each internal vertex in disjoint smaller boxes by smoothing the graph in its angle bisector frame. The decreasing-height segment persists. This detour leaves a simple meridian with two regular polar caps and positive radius except at the poles. Each enclosed B has connected material and exterior, connected embedded smooth wall, and contains the small ball strictly. Rounding the cylinder corners uses the same local operation. Each compact subset of $Q\setminus\{o\}$ is eventually fluid.

Use three small axial ambient deformations with real parameter vector h supported near the fixed side interval, leaving the ball unchanged. At first order their side normal velocities may be arbitrary smooth compactly supported functions there by radial cutoffs. Pull each domain back by the diffeomorphism, unitarily in $L^2$ with the square root Jacobian. Extend the pulled inverse Dirichlet Laplacian by zero on omitted sets in $L^2_{\rm ax}(Q)$. These compact operators converge in norm to their counterparts for the deformed solid cylinder, uniformly on a sufficiently small closed parameter ball. Indeed for $h_j\to h$ and weakly convergent bounded right hand sides, uniform coercivity and the compact Sobolev embedding give strong subsequential $L^2$ limits in the sense of zero extension, with weak $H^1_0(Q)$ convergence. The weak equation with the pulled coefficients passes to the limit on tests compactly supported away from o. These are dense in $H^1_0(Q)$ by a radial cutoff around o with gradient energy $O(\delta)$ at radius $\delta$, first on smooth tests. Thus the limit is the unique solution. The same argument for the unpunctured family and a maximizing-sequence contradiction give uniform norm convergence. Dependence for each fixed domain is continuous by the pulled coercive forms.

Compress the inverse minus $k^{-2}$ to the rank-two cluster near $k^{-2}$ in the frame obtained by projecting $F_1,F_2$ and orthonormalizing with the positive inverse square root of their Gram matrix. The cluster projections exist and converge uniformly by a fixed resolvent contour. The real symmetric compressed matrices converge uniformly. At zero the limiting matrix vanishes and its derivative in a side velocity V is
\[
 k^{-4}\int_{\mathrm{side}} V\,\partial_nF_i\,\partial_nF_l\,dS .
\]
Indeed the inverse and the projection in the pulled limit problem are differentiable by inversion of the coercive form and contour integration. Frame derivatives drop out at zero. The form derivative of energy minus $k^2$ mass between these states is the integral of the divergence of
\[
 X(\nabla F_i\cdot\nabla F_l-k^2F_iF_l)
 -(X\cdot\nabla F_i)\nabla F_l-(X\cdot\nabla F_l)\nabla F_i ,
\]
by the equation, for a deformation vector X. The flux is the negative boundary product with V. Derivatives of unitary density factors contribute zero by the eigenvalue equation. Inversion multiplies this form derivative by $-k^{-4}$.

The three side products are independent: dividing by $\sin^2(\pi z/H)$ gives nonzero multiples of $1,\cos(\pi z/H),\cos^2(\pi z/H)$ since the Bessel zeros are simple. Use these original three products times a positive interior bump as velocities. The derivative is invertible. After applying its inverse the limiting map is $h+o(|h|)$, so on each sufficiently small closed ball the identity minus the approximating map takes the ball to itself for all sufficiently late j. Brouwer's theorem, using a diagonal selection if needed, gives exact zeros tending to zero. Norm convergence preserves the remaining count and gaps. Interior Helmholtz regularity upgrades frame convergence to the asserted smooth convergence on physical compact sets. This is the cylinder tuning of N225 adapted to a point hole. It does not need a matching incident field.

# Lemma K3. Separate the two collapsing columns

## statement

On the shells of K2 there is a real basis $(v,h)$ depending on the shell, with $a=a_j$, such that after separate nonzero real rescalings of the two functions
\[
 (g_v,g_h)\longrightarrow e^{-ikt\mu}(1,i\mu)
\]
in smooth angular norms. In this basis **before** those rescalings one has, for each fixed R,
\[
 a^{-1}(M_R)_{vh}\ \longrightarrow\ F_1(o) (D_R H_0)(o),\qquad
 H_0=F_2-\frac{F_2(o)}{F_1(o)}F_1.
                                                               \tag{1}
\]

## proof

For each original mode $v_l$ of K2 its pressure on the small ball is positive for all large j. Indeed choose a fixed small sphere centered at o in Q where both limits are strictly positive, with ball first Dirichlet eigenvalue above $k^2$. On its punctured interior test with the negative part, and use the strong maximum principle for the resulting nonnegative superharmonic mode and Hopf's lemma. Apply the same comparison on arbitrarily small fixed spheres to the two differences $v_2-c_-v_1$ and $c_+v_1-v_2$, for any positive $c_-<F_2(o)/F_1(o)<c_+$. It follows that $q_2/q_1\to F_2(o)/F_1(o)$ uniformly on the moving sphere.

Let $P_l=v_l^0+C_Aq_l$ locally in the fixed ball, extending $v_l$ by zero across the hole. Here $C_A$ uses $\cos(k|x-y|)/(4\pi|x-y|)$. Cancellation of distributional sources gives a smooth regular Helmholtz solution. Write $m_l=(4\pi)^{-1}\int q_l$, $d_l=(4\pi)^{-1}\int q_l(y)(y_z-t)/a$, both integrals over the small sphere. For $\chi=\sin(k|x-o|)/(k|x-o|)$ the bracket $[v_l,\chi]=-\chi(a)m_l$ on any fixed enclosing sphere inside Q tends to $[F_l,\chi]=0$, proving $m_l\to0$. Thus on such a sphere $P_l\to F_l$ with all derivatives by positivity and separation. This holds throughout a smaller ball by regular interior representation from its surface Cauchy data. Directly at o,
\[
 P_l(o)=\frac{\cos(ka)}a m_l,\qquad
 \partial_z P_l(o)=\frac{\cos(ka)+ka\sin(ka)}{a^2}\,d_l .
\]
Consequently $m_l/a\to F_l(o)$. Set $v=v_1$, $h=v_2-(m_2/m_1)v_1$ so $m_h=0$. The total variation of $q_h dS$ is $o(a)$ by uniform pressure ratio convergence, and $d_h/a^2\to\partial_z H_0(o)\ne0$ since $\partial_z F_1(o)=0$ and $\partial_z F_2(o)\ne0$.

Taylor expansion about o gives $g_v/(-m_1)\to e^{-ikt\mu}$, and $g_h/(k a d_h)\to i\mu e^{-ikt\mu}$. For the latter the remainder before division is $O(a^2)\int|q_h|=o(a^3)$ and the transverse linear moment vanishes by symmetry. These estimates hold with every fixed number of direction derivatives by Taylor expansion of the plane, and also in cosine by even smoothness near the poles. In particular the two columns are independent for late j.

On the fixed sphere put $G=\cos(k|x-o|)/|x-o|$. In all smooth norms there $C_A q_v/a\to F_1(o)G$ and $C_A q_h/a\to0$. Regular-regular brackets vanish. Hence
\[
 -a^{-1}[v,D_R h]\longrightarrow F_1(o)[G,D_R H_0]=F_1(o)D_R H_0(o).
\]
The sign follows from $\partial_r G\sim-1/r^2$ on a shrinking sphere. This proves (1) using no continuation of a shell mode through the small ball.

# Lemma K4. Exact corrections of bounded degree

## statement

For all sufficiently late shells in K2 there are real polynomials of degree at most 14 with $R(i)=0,\ N_R=0$ but $(M_R)_{vh}\ne0$.

## proof

Use the normalized g pair of K3 in the four angular rows. This is invertible diagonal rescaling of the rows and columns of N, so does not change its vanishing. Put $\tau=kt\ne0$, $s=i\mu$, $\beta_1=2\pi/(kH), \beta_2=\pi/(kH)$, and
\[
 P(X)=(X^2+\beta_1^2)(X^2+\beta_2^2),\qquad
 R_m(X)=(1+X^2)P(X)^2X^m,\quad m=0,1,2,3,4 .
\]
The limiting angular map on these five columns is onto $\mathbb R^4$. In fact with $e=e^{-i\tau\mu}$,
\[
 L e=e\,p_0,\quad L(se)=e\,p_1,\qquad
 p_0=\tau^2 w-2\tau s,\qquad p_1=s p_0+2s-2\tau w.
\]
The polynomials $p_0,p_1$ in s have no common complex root, since at a root of $p_0$ the remainder in $p_1$ equals $-2s$ and $p_0(0)\ne0$. The four products $\bar p_0,s\bar p_0,\bar p_1,s\bar p_1$ (conjugation is $s\mapsto-s$) are independent, by coprimality and degrees 2 and 3. Any real row dependence on the five columns would give a real-coefficient polynomial $b(s)$ of degree at most four orthogonal without conjugation to all those monomials in s for the weight $w^2P(s)^2$ on the real cosine interval. Taking $b(-s)$ as test gives a zero squared norm with a weight positive except at finitely many points, impossible for a nonzero combination.

Fix four columns with nonsingular limit. Start with
\[
 R_*(X)=(1+X^2)(X^2+\beta_2^2).
\]
For every sufficiently late shell add a real combination of the four columns to $R_*$ to cancel its four normalized N entries **exactly**, by inversion of the corresponding finite matrix. Coefficients converge to finite real limits. All polynomials vanish at i. The four corrections kill both $F_l$ under $R_m(E)$, by their two height frequencies, whereas $R_*(E)$ kills $F_2$ but multiplies $F_1$ by $(1-\beta_1^2)(\beta_2^2-\beta_1^2)\ne0$. At o on any regular axial solution W,
\[
 (A_0 W)(o)=\big((kt)^2T+2kt E\big)W(o)
\]
where the right side means evaluation after differentiation. Indeed $A_0=-|x|^2\Delta+(x\cdot\nabla)^2+x\cdot\nabla$. Since $F_1(o)\ne0$ and $\partial_z F_1(o)=0$, the value $(D_{R_*} H_0)(o)$ is nonzero. Formula (1) applied to the fixed finite list now proves the assertion for the corrected polynomials. The maximum degree is $2+8+4=14$.

# Theorem. A physical obstruction on actual doublets

## statement
For each prescribed $k>0$ there are legal smooth strict axial pairs meeting the axis with exactly $\lambda^{ax}_1<\lambda^{ax}_2=\lambda^{ax}_3=k^2<\lambda^{ax}_4$ for which the necessary kernel inclusion (K) defined in K1 below fails. More specifically for all sufficiently late pairs in K2 the two real transforms are independent and a real polynomial R of degree at most 14 satisfies $R(i)=0$, $N_R=0$, $M_R\ne0$ exactly on the individual shell. This finite-order exclusion persists locally relative to smooth axial deformations preserving that spectral position and occurs also with folded walls. It excludes a physical coefficient-one match there. It does not assert novelty of nonmatching for small obstacles, a uniform degree for general geometries, or a universal N2 exclusion.

## proof

Apply K1–K4. At each fixed late shell the four-by-four determinant remains nonzero and so does the corrected M entry for all sufficiently small smooth axial deformations within the specified doublet locus. Indeed one can transport the frame by cluster projection as in K2 using diffeomorphisms near the identity. All needed brackets and g integrals can be taken on a common interior separator by K1, and there the modes converge smoothly by interior elliptic regularity. The two angular normalizations can simply be kept fixed at that shell. Thus exact cancellation after correction persists, without controlling the inverse uniformly as the hole shrinks. The construction concerns real spectra with exactly one lower value. No member is a counterexample to the physical conjecture.


Use AGENTS.md to verify the above proof for the statement.