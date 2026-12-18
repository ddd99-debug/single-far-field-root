Run_id: 20261218T101442Z_6d39a0557e67. Statement: Fix any $k>0$, and take $d=e_z$ and a single incident wave $p=e^{ikz}$ of coefficient one. Assume the hypotheses of Lemma 1 below. Then the ordered common forms and the full Gram and null-space tests of Lemmas 1 and 2 are necessary. The joint vanishing of the two families $H(T,E^j T)$ and $H(T,E^j[A_0,E]T)$, $j\ge0$, is equivalent, under matching, to the reflected phase law (B), to real rank one of the modal far transforms, and to the silent extension condition of Lemma 4. Otherwise one of these tests at some finite index fixes $CC^t$ up to a positive scalar. For the same physical doublet, Lemmas 5 and 6 give the ordered formulas (C), exact finite-degree extraction (D)–(F) and the kernel inclusion (K), even in the degenerate branch. These are consistency tests. No uniform order, certification of arbitrary numerical data, converse from the tests alone, or exclusion for every geometry is claimed. The real relation in Lemma 4 uses the conjugated reflected law.. Proof:
# Lemma 1. The two ordered indices

## statement

Take nested bounded connected smooth open sound-soft materials $\bar A\subset B$ in three dimensions, with compact connected embedded one-sided walls and connected exteriors. They are coaxial about the z axis and both meet it in open material. Suppose the real axial Dirichlet eigenspace on $\Omega=B\setminus\bar A$ at $k^2$ has dimension two. Use its real basis row $\Phi=(\phi_1,\phi_2)$. For each body D use the **material** normal and set $q_{Di}=\partial_\nu\phi_i$, using only shell jets. Put
\[
 [v,w]=\frac1{4\pi}\int_{\partial D}(v\partial_\nu w-w\partial_\nu v)\,dS,\qquad
 M[P]_{ij}=\frac1{4\pi}\int_{\partial D}q_{Di}P\phi_j\,dS,
\]
\[
 g_i(\mu)=-\frac1{4\pi}\int_{\partial D}q_{Di}e^{-ik\omega\cdot x}\,dS,\quad
 \mu=\omega_z,\qquad F(P,Q)_{ij}=[P\phi_i,Q\phi_j].
\]
These are independent of the choice of wall for smooth homogeneous Helmholtz entries, and smooth differential operators used here commute with Helmholtz. In particular $F(1,P)=-M[P]$. There is no conjugation in the bracket. The column g is analytic through the endpoints and $g(-\mu)=\overline{g(\mu)}$.

In the matched case, the two exterior Dirichlet solutions for p with Sommerfeld outgoing remainders have equal complete far fields $e^{ikr}f(\omega)/r$ in the leading scattered term. Write $u=U_A|_\Omega=\Phi c$ and $C=[\Re c,\Im c]$. Then $C$ is invertible,
\[
 f=g^t c,\qquad 2\Im f(1)=k\int_{-1}^1|f|^2\,d\mu>0.
\]

## proof

Green's second identity on the three-dimensional shell uses the negative material normal at A. Apply it to the indicated entries including the entire testing plane for g. All shell derivatives exist to each order by Dirichlet regularity. In axial variables the volume element after azimuthal integration is $2\pi\rho\,d\rho\,dz$, and the wall element $2\pi\rho\,dl$. There is no added boundary on the free axis. Axial invariance and real loads give reflection with conjugation. Analyticity follows by expanding the plane on the compact wall. At a pole, parametrization by $(t,0,\pm\sqrt{1-t^2})$ gives an even analytic function of t, hence analytic in $\mu$.

Rellich uniqueness and connectedness identify the fields outside B. The B pressure agrees with the derivative of the A field there and on the wall. The real and imaginary parts have zero traces on both walls and are independent since a vanishing real projection would vanish on $G_A$ by continuation, impossible along a remote axial ray by the incident sinusoid and decay. The scattered part is $-S_D^+(\partial_\nu U_D)$ with outgoing kernel $e^{ik|x-y|}/(4\pi|x-y|)$. Indeed extension of the total by zero in D has source $q\,dS$ for $\Delta+k^2$ by Green's formula, and subtracting p and adding the layer leaves an entire outgoing solution, zero by the imaginary flux and Rellich. This proves the formula for f. Nontransparency follows by the same exterior uniqueness since p cannot vanish on a wall.

Here and below an axial outgoing wave s with amplitude h satisfies on a large sphere, with outward bracket,
\[
 [p,s]=-h(-1),\qquad [\bar p,s]=-h(1).
\]
For example the second integral is
$\tfrac12\int_{-1}^1 e^{ikR(1-\mu)}(ikR(1+\mu)h+O(1))\,d\mu$.
Integrating by parts leaves the north endpoint with sign minus, the opposite endpoint being zero. The first integral follows by reversing the axis. Remainders bounded in $C^1$ give $o(1)$ on integration, and the brackets are constant. The differentiable expansion follows from exterior Green representation on a fixed enclosing sphere, where removing $e^{ikR}/R$ from the kernels leaves smooth functions of direction and inverse radius to every order. Axial smoothness gives the stated control also in cosine by even Taylor expansion at each pole. The bracket of two outgoing waves is zero and that of a conjugated outgoing wave and an outgoing one is $ik/(2\pi)$ times their Hermitian sphere integral, by the radial derivatives of the expansion. Now $[\overline{U_D},U_D]=0$ at the wall, and the two cross terms at infinity sum to $-f(1)+\overline{f(1)}$, proving the optical identity.

# Lemma 2. The full Hermitian test

## statement

Under matching let P,Q be real combinations of compositions of constant translations and rotation generators, including order zero, that kill p. Their outgoing amplitudes on $U_A$ are $h_P,h_Q$. Use
\[
 G_{PQ}=\frac1{2\pi}\int_{S^2}\bar h_P h_Q\,d\omega,\quad
 H(P,Q)=\frac{F(P,Q)+F(P,Q)^t}2 .
\]
For axial entries the normalized sphere integral is the cosine integral. Then
\[
 c^t F(P,Q)c=0,\qquad c^*F(P,Q)c=ikG_{PQ},
\]
\[
 C^t H(P,Q)C=-\tfrac{k}2\Im G_{PQ}\,I,\qquad
 \det C\,(F_{12}-F_{21})=k\Re G_{PQ}.                         \tag{A}
\]
Every nonzero H is definite and all lie on the line of $(CC^t)^{-1}$. For any finite list the matrix $(c^*F(P,Q)c/(ik))_{P,Q}$ is Hermitian positive semidefinite. Its complex nullspace is exactly the combinations for which the corresponding differential field on u vanishes in the shell.

## proof

Translations differentiate the outgoing phase, and rotations differentiate the spherical amplitude. They preserve the differentiable outgoing expansion. Annihilation of the specified plane leaves only these terms. Apply the sphere formulas to the actual fields. The first complex equation means the diagonal entries of $C^t H C$ agree and the off-diagonal vanishes. The real part of the second equation gives their sum, and its imaginary part gives the determinant equation. The quadratic form of the Gram matrix is the integrated squared modulus of the combined amplitude. Zero implies a zero outgoing field outside a ball and hence throughout $G_A$ by continuation. The converse follows by continuation as well. This also tests equality in all Gram minors via linear dependence. In particular the skew part cannot be discarded.

# Lemma 3. When the symmetric tests all vanish

## statement

Use
\[
 E=\partial_z/k,\quad T=1+E^2,\quad A_0=-\sum_{a<b}(x_a\partial_b-x_b\partial_a)^2,\quad
 w=1-\mu^2,\quad L=-\partial_\mu(w\partial_\mu).
\]
Under matching all the two families of the theorem vanish if and only if
\[
 f(-\mu)=\zeta\overline{f(\mu)},\qquad |\zeta|=1.                 \tag{B}
\]

## proof

All three operators commute with Helmholtz and are real and axial. Their outgoing actions are $i\mu,w,L$, respectively, by Cartesian differentiation and the spherical Laplacian identity. The two tested entries have T at the right and hence kill both axial planes. Put $h=wf$. Their amplitudes are $(i\mu)^j h$ and $(i\mu)^j i(2\mu h-2w h')$, respectively, since $[L,i\mu]h=i(2\mu h-2wh')$. For odd j the first test in (A) forces the odd moments of $|h|^2$ to vanish. The mixed test at odd j forces the odd moments of $w\Im(\bar h h')$ to vanish. By polynomial density applied to the continuous odd parts, both functions are even. For even j the mixed imaginary moment then vanishes as well since $2\mu|h|^2-w(|h|^2)'$ is odd, and the translation test is automatic.

On an interval where h is nonzero so is $h(-\mu)$. The modulus equality gives modulus one to $h(-\mu)/\bar h(\mu)$, and the two phase velocities $\Im(\bar h h')/|h|^2$ at opposite arguments coincide. Thus its logarithmic derivative is zero. Analytic identity on the real interval extends the resulting constant relation through all zeros and gives (B). No choice of global phase at zeros is used. Conversely (B) gives both even functions, proving vanishing for all j. Even modulus alone would allow, for example, $f=e^{i\mu^2}$ as abstract data.

# Lemma 4. Reality and the silent material mode

## statement

Under matching, (B) holds precisely at real rank one of the two functions $g_i$, considered as vectors over the reals. The silent condition is that a nonzero real shell mode is the restriction of a real axial Dirichlet eigenfunction on B at $k^2$ vanishing on the full wall of A. This function restricts nontrivially to A. This silent condition too is equivalent to (B).

## proof

Conjugating (B) gives $\overline{f(-\mu)}=\bar\zeta f(\mu)$, hence $g(\mu)^t(\bar c-\bar\zeta c)=0$ by reflection of g. The coefficient vector is nonzero since c and $\bar c$ are complex independent by $\det C\ne0$. Any complex relation gives its conjugate relation on reflecting the argument, hence a nonzero real relation by real and imaginary parts. Rank zero contradicts Lemma 1. Conversely a single real generator with reflection symmetry times a nonzero complex scalar gives (B).

If the transform of a real mode vanishes, its outgoing B layer vanishes outside by Rellich. By continuity and the jump (exterior derivative minus interior derivative equals negative density), its interior Dirichlet solution has the same material derivative as the mode on B. This solution is real by continuation of the imaginary part with zero Cauchy data. Its restriction is the mode by continuation from that wall, using connectedness of the shell. For instance any shell point can reach a connected interior collar of the B wall by a path to infinity in $G_A$ stopped at its first B exit. Zero Cauchy uniqueness here follows by extending the difference by zero across a wall patch, applying distributional Green's formula and interior analyticity. Therefore the A trace is zero too, and the restriction to A cannot vanish identically by continuation. Conversely testing the proposed B eigenfunction against each plane by Green's identity on B gives zero transform. The single-layer trace and jump used here are the usual smooth-surface ones, or follow by continuity of the weakly singular potential and its distributional source as in Lemma 1.

# Lemma 5. The ordered forward and backward terms

## statement

For a real polynomial R put
\[
 D_R=-A_0 T R(E)/4,\quad M_R=M[D_R],\quad
 \widehat D_R v=-L[wR(i\mu)v]/4,\quad
 (N_R)_{ij}=\int_{-1}^1\bar g_i\,\widehat D_R g_j\,d\mu
 =-\tfrac14\int_{-1}^1 w\overline{L g_i}\,g_j R(i\mu)\,d\mu .
\]
Then $N_R$ is real, with no symmetry required, and under matching
\[
 c^t M_R c=R(-i) f(-1),\qquad
 c^* M_R c=R(i) f(1)-ik c^*N_R c.                              \tag{C}
\]

## proof

Integration by parts on the sphere variable gives the second expression since w vanishes at the endpoints, and reflection with conjugation gives reality. The applied operator kills both planes before angular differentiation, and acts on the outgoing part as displayed. Since $Lh(\pm1)=\pm 2h'(\pm1)$, its outgoing symbol satisfies $\widehat D_R v(\pm1)=R(\pm i)v(\pm1)$. The bracket $[U_A,D_R U_A]$ at the wall is $-c^tM_R c$, and at infinity only $[p,D_R U_A]$ remains, giving the backward value with a minus sign. With the first argument conjugated the wall value is $-c^*M_R c$, and in addition to the negative forward value one has the outgoing Gram term $ik c^*N_R c$. Neither computation passes $A_0$ through T or takes $A_0 U_A$ to be outgoing.

# Lemma 6. Finite extraction

## statement

There exist two finite real polynomials with
\[
 N_{R_0}=N_{R_1}=0,\qquad R_0(i)=1,\quad R_1(i)=i.               \tag{D}
\]
For a match,
\[
 \begin{split}
 N_R=0 &\ \Longrightarrow\ c^tM_R=R(-i)g(-1)^t ,                \tag{E}\\
 c^t&=g_j(-1)(1,-i)[M_{R_0}e_j\ \ M_{R_1}e_j]^{-1}
                  \quad\text{whenever }g_j(-1)\ne0,              \tag{F}\\
 N_R=0,\quad R(i)=0 &\ \Longrightarrow\ M_R=0.                  \tag{K}
 \end{split}
\]
At least one such j exists and every indicated two-column inverse exists in a match.

## proof

The image of the real polynomial space by $(N_R,\Re R(i),\Im R(i))$ is a subspace of $\mathbb R^6$, hence closed. Along $X^{4m}$ and $X^{4m+1}$ the integrals in the second expression in Lemma 5 tend to zero by dominated convergence, while the endpoint values remain 1 and i. Thus both exact targets belong to the image. One can increase degree and solve two consistent finite systems when feasible in exact arithmetic. This uses the full modal angular integrals, with no guarantee of stable rank decisions or a uniform stopping degree. There is no substitution of limiting polynomials into differential operators.

The first equality (C) tests (E) on c. Conjugating the second equality and using real $M_R$ and $\overline{g(1)}=g(-1)$ tests it on $\bar c$. These two columns are complex independent. If $g(-1)=0$, the forward amplitude vanishes in contradiction to Lemma 1, irrespective of possible vanishing of $f(-1)$. For each allowed j the images under the real-linear functional $c^t$ of the two real columns are $g_j(-1)$ and $-i g_j(-1)$, real independent. This proves (F) without inverting either M. For (K) the functional must annihilate both real columns of $M_R$ and is injective on $\mathbb R^2$.

Under $\Phi\mapsto\Phi S$ with S real invertible, $g\mapsto S^t g$, all ordered matrices on the modes transform by $X\mapsto S^tXS$, and $c,C$ transform on the left by $S^{-1}$. Equation (E) is covariant. Every admissible choice in (F) therefore gives the same physical field, even across changed bases. In particular (A), (C), the optical identity, and any known orientation of the actual pressure must hold for this one vector. The wall quantity
$J=-\int\rho ab\,\Im(\bar q\,\partial_\tau q)\,dl$ for material normal $(a,b)$ and $\tau=(-b,a)$ changes from its value on $\phi_1+i\phi_2$ by exactly $\det C$. Thus any separate calibration by the rotation law uses the same determinant.

# Theorem. Ordered tests on an axial doublet

## statement
Fix any $k>0$, and take $d=e_z$ and a single incident wave $p=e^{ikz}$ of coefficient one. Assume the hypotheses of Lemma 1 below. Then the ordered common forms and the full Gram and null-space tests of Lemmas 1 and 2 are necessary. The joint vanishing of the two families $H(T,E^j T)$ and $H(T,E^j[A_0,E]T)$, $j\ge0$, is equivalent, under matching, to the reflected phase law (B), to real rank one of the modal far transforms, and to the silent extension condition of Lemma 4. Otherwise one of these tests at some finite index fixes $CC^t$ up to a positive scalar. For the same physical doublet, Lemmas 5 and 6 give the ordered formulas (C), exact finite-degree extraction (D)–(F) and the kernel inclusion (K), even in the degenerate branch. These are consistency tests. No uniform order, certification of arbitrary numerical data, converse from the tests alone, or exclusion for every geometry is claimed. The real relation in Lemma 4 uses the conjugated reflected law.

## proof

Lemmas 1–6 prove all statements. If the reflected law fails some finite test is nonzero by Lemma 3, and (A) determines the positive ray by taking the inverse and choosing the sign for positivity. The only extension used to evaluate general differential fluxes at infinity is that of the actual matched field. In particular a smooth additional incident angular density would in general survive multiplication by w. It would invalidate the outgoing premise and add angular integrals to the endpoint calculations.


Use AGENTS.md to verify the above proof for the statement.