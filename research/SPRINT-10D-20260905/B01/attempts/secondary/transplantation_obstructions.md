# Scope: two exact obstructions to proposed transplantation shortcuts

These results concern the discrete-transplantation mechanism for the unchanged fixed-incidence problem. They do not realize an obstacle pair, and they do not exclude all possible transplantation constructions. The original prescribed $k,d$ and coefficient-one illumination remain the target.

# lemma lem:input_fixing_conjugacy_does_not_fix_output

## statement

There are analytic, reciprocal, unitary operators $S_1,S_2$ on $L^2(S^2)$, each differing from the identity by a finite-rank analytic smoothing operator, and a real unitary involution $T$ with the same smoothing property, such that
\[
S_2=T S_1T^{-1},\qquad T\delta_d=\delta_d,
\qquad S_2\delta_d\ne S_1\delta_d.
\]
Their Fredholm determinants are equal. Thus conjugacy of scattering operators, even by an operator fixing the prescribed incoming Dirac distribution, does not imply equality of the entire outgoing angular field for that input. No physical obstacle realization of these operators is asserted.

## proof

Choose a unit vector $e\perp d$, and use surface area measure on $S^2$. The functions
\[
f(\omega)=(4\pi)^{-1/2},\qquad
g(\omega)=\sqrt{15/(4\pi)}(\omega\cdot e)(\omega\cdot d)
\]
are real analytic, even under the antipodal map, and orthonormal. The normalization follows from
$\int_{S^2}\omega_1^2\omega_3^2\,dS=4\pi/15$ after an orthogonal change of coordinates; symmetry gives orthogonality. Also $g(d)=0$ and $f(d)\ne0$.

Let $P_g h=g\langle h,g\rangle$, let $T=I-2P_g$, and put
\[
Kh=f\langle h,g\rangle+g\langle h,f\rangle.
\]
Take a real $\alpha$ with $\sin\alpha\ne0$, and set $S_1=\exp(i\alpha K)$ and $S_2=T S_1T$. On the ordered basis $(f,g)$ of their only nontrivial block,
\[
T=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
S_1=\begin{pmatrix}\cos\alpha&i\sin\alpha\\i\sin\alpha&\cos\alpha\end{pmatrix},\quad
S_2=\begin{pmatrix}\cos\alpha&-i\sin\alpha\\-i\sin\alpha&\cos\alpha\end{pmatrix}.
\]
On the orthogonal complement all three operators are the identity. These formulas prove unitarity and the claimed finite-rank analytic kernels. The kernels of $S_j-I$ are symmetric in their two arguments and even in each argument. In particular they satisfy the reciprocal convention
$A(\omega,\theta)=A(-\theta,-\omega)$. This also expresses reciprocity as $S_j=R S_j^{\mathsf t}R$, with $Rh(\omega)=h(-\omega)$ and transpose taken without conjugation.

Finite-rank analytic kernels act on distributions by the same formulas. Since $g(d)=0$, $T\delta_d=\delta_d$. But
\[
(S_2-S_1)\delta_d=-2i\sin\alpha\,f(d)g\ne0.
\]
Both nontrivial two-dimensional blocks have determinant one, so their Fredholm determinants agree. All calculations are exact.

The missing condition in the proposed inference is explicit: from $S_2=T S_1T^{-1}$ and $T\delta_d=\delta_d$, equality of the two measured columns is equivalent to
\[
T(S_1\delta_d)=S_1\delta_d.
\]
That is an independent restriction on the output.

# lemma lem:almost_conjugacy_in_finite_planar_groups

## statement

Let $G$ be a finite subgroup of $O(2)$. If subgroups $H_1,H_2$ meet every conjugacy class of $G$ in the same number of elements, then $H_1,H_2$ are conjugate in $G$.

## proof

The orientation-preserving subgroup is cyclic: among the finitely many positive rotation angles choose the least; division with remainder shows that every rotation angle is an integer multiple of it. If there is no orientation-reversing element, $G$ is cyclic and its conjugacy classes are singletons, so $H_1=H_2$.

Otherwise choose a reflection $s$ and a generator $r$ for the rotations, of order $n$. Every other orientation-reversing element differs from $s$ by a rotation. Thus
\[
G=\langle r,s:r^n=s^2=1,\ srs=r^{-1}\rangle.
\]
Every subgroup contained in $\langle r\rangle$ is uniquely determined by its order. Every subgroup not contained in the rotations has the form
\[
H(q,a)=\langle r^q,r^a s\rangle,
\qquad q\mid n,\quad a\in\mathbb Z/q\mathbb Z.
\]
Indeed its rotational intersection is $\langle r^q\rangle$, and its other elements are the corresponding coset of any one of its reflections. Almost conjugacy preserves the number of rotational and reflection elements, because these two sets are unions of conjugacy classes. Hence either both subgroups are the same rotational subgroup, or both have the above form with the same $q$.

Conjugation by $r^j$ changes $a$ to $a+2j$ modulo $q$. If $q$ is odd, this acts transitively on the possibilities. If $q$ is even, then $n$ is even. The reflections of $G$ have exactly two conjugacy classes, those with even and odd exponents in $r^a s$: conjugation changes the exponent by an even number, and all such changes occur. Every reflection in $H(q,a)$ has parity $a$. Almost conjugacy therefore forces the two parameters to have the same parity. The congruence $2j=a_2-a_1\pmod q$ is then solvable, proving conjugacy. This covers all cases, including the small cyclic or dihedral groups.

# proposition prop:plane_preserving_finite_sunada_obstruction

## statement

Let a finite group $G$ act faithfully by Euclidean isometries of $\mathbb R^3$, and suppose every element preserves the prescribed coefficient-one plane wave pointwise. Then $G$ is conjugate by a Euclidean translation to a finite subgroup of $O(2)$ fixing the $d$ axis pointwise. In particular, an almost-conjugate subgroup pair in this group is conjugate. Such an action supplies no nonconjugate almost-conjugate pair for a Sunada construction.

The hypothesis that every group element preserves the plane wave is part of this scoped proposition. It is not inferred from an intertwiner merely fixing one incoming distribution.

## proof

Write an element as $x\mapsto A x+b$, with $A$ orthogonal. Pointwise equality of the plane waves gives
\[
e^{ik[x\cdot(A^{\mathsf t}d-d)+b\cdot d]}=1
\quad\hbox{for every }x.
\]
Differentiation in $x$ gives $A^{\mathsf t}d=d$, equivalently $Ad=d$. A finite group of affine isometries has a common fixed point: average the orbit of any point. Let this average be $c$. Translation by $c$ conjugates every group element to its orthogonal part $A$, since $Ac+b=c$. Every such part fixes $d$, and its faithful action on $d^\perp$ embeds the group in $O(2)$. In fact $b\cdot d=0$ follows from the fixed-point identity; no nonzero longitudinal translation survives in a finite group. The preceding lemma proves the last assertion.

# Primary-source diagnostic and failed transfer

The downloaded Gordon--Perry--Schueth paper, *Isospectral and isoscattering manifolds: a survey of techniques and examples*, was read at Sections 2.3, 3 and 5.3. Source: https://www.math.hu-berlin.de/~schueth/gps.pdf; `paper_id=GordonPerrySchueth_IsoscatteringSurvey`; `arXiv id`: not identified; `theorem_id=Definition 3.1, Theorem 3.3, equation (3.1)`.

Its Theorem 3.3 states: almost-conjugate subgroups $H_1,H_2$ of a finite isometry group of a compact Riemannian manifold give isospectral quotient manifolds if both subgroup actions are free. Almost conjugacy means equal intersection counts with every group conjugacy class. The displayed transplantation sums pullbacks by group isometries. Its scattering adaptation concerns hyperbolic surfaces with cusps or funnels and intertwines incoming-to-outgoing operators on their ends. Scattering phase is defined through the determinant of a scattering matrix.

These geometric quotients and end data are not the prescribed Euclidean Dirichlet obstacle exterior. Moreover, even operator conjugacy would leave the separate output-fixing condition above. The source supplies background terminology and a proof pattern only; none of its research theorems is a black-box dependency of the three elementary proofs here. Its historical open-problem discussion is not used to infer a current nonexistence theorem.

# First remaining implication for this mechanism

Construct an intertwining operation on genuine bounded smooth Euclidean obstacle exteriors which preserves the exact plane-wave input, fixes the complete outgoing field for that input, and yields distinct admissible obstacles. The two lemmas refute convenient stronger shortcuts; they do not refute that remaining construction problem. Piecewise transplantation, nontrivial cancellation among an orbit of incident directions, and constructions outside a globally plane-preserving finite group remain unconstructed here.
