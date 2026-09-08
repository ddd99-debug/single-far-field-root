# Scope and provenance

This is an exact theorem about the full linearized real boundary equation at an explicit auxiliary annular seed. It is not terminal alternative A or B. The undeformed incoming field is a finite spherical superposition. The result rules out unrestricted invertibility of the linearized equation and identifies further compatibility conditions; it does not decide whether the particular coefficient-one plane-wave forcing satisfies them.

The starting seed and equation (L) were supplied, with explicit authorization, in
data/fixed-incidence-20260907T220853Z.refs/BSYNTHESIS_SEEDS/seed2/results/degenerate_shell_seed.md.
That snapshot remains unchanged. The needed seed identities are proved again below. The new weighted range argument is independent work after the supplied snapshots were frozen. No external research-paper theorem is used in this proof.

# definition def:annular-constants

## statement

Let
\[
P=\frac{-15+\sqrt{160\pi^2-375}}4,\quad
a=-\pi+\sqrt{\pi^2+P},\quad b=a+2\pi,\quad \rho=a/b.
\]
Write $j_\ell,y_\ell$ for the regular and singular spherical Bessel functions and $h_\ell=j_\ell+i y_\ell$ for the outgoing one. Thus
\[
h_0(s)=-i e^{is}/s,\quad h_1(s)=-e^{is}/s-i e^{is}/s^2,\quad
h_{\ell+1}(s)=\frac{2\ell+1}s h_\ell(s)-h_{\ell-1}(s).
\]
Their real and imaginary parts have Wronskian
$j_\ell y_\ell'-j_\ell' y_\ell=s^{-2}$, which follows from their radial equation and the displayed initial normalization.

Set
\[
p_\ell=\frac{h_\ell(b)}{h_\ell(a)}=R_\ell+iI_\ell,\qquad
\kappa=-\frac{\rho}{R_3}.
\]
The quotient is defined because the Wronskian excludes simultaneous zeros of $j_\ell,y_\ell$ on the positive real axis.

Fix the original direction $d$ and use the real orthonormal zonal basis
\[
\phi_\ell(\omega)=\sqrt{\frac{2\ell+1}{4\pi}}P_\ell(\omega\cdot d)
\]
of the axisymmetric subspace of $L^2(S^2)$. Here $P_\ell$ is the Legendre polynomial, and let $Y(\omega)=P_3(\omega\cdot d)$. Denote multiplication by $Y$ by $M$, and denote the real diagonal multiplier operators with entries $R_\ell,I_\ell$ by $D_R,D_I$. Define the real operator
\[
L_0=D_I-\kappa M D_I M+D_R M+\kappa M D_R. \tag{1}
\]

# lemma lem:seed-resonances-and-ratios

## statement

The constants satisfy
\[
0<a<1,\quad b>6,\quad 0<\rho<1/6,\quad
R_0=\rho,\quad I_0=I_3=0,\quad R_3<0,\quad \kappa>1/\rho.
\]
The annulus $a<|x|<b$ has eigenvalue $1$ in exactly spherical degrees $0$ and $3$, with total real multiplicity exactly eight. Consequently
\[
j_\ell(b)-p_\ell j_\ell(a)=0
\quad\Longleftrightarrow\quad \ell\in\{0,3\}. \tag{2}
\]

## proof

The definitions give $P>0$, $ab=P$, and
\[
2P^2+15P+75-20\pi^2=0. \tag{3}
\]
Using $3<\pi<22/7<10/3$ gives $P<25/4<2\pi+1$, so
$\sqrt{\pi^2+P}<\pi+1$ and $a<1$. Also $b>2\pi>6$.

For degree zero, $b-a=2\pi$ gives the nontrivial radial Dirichlet solution
$\sin(r-a)/r$. For degree three the recurrence gives
\[
j_3(s)=\frac{A(s)\sin s-B(s)\cos s}{s},\qquad
y_3(s)=\frac{-A(s)\cos s-B(s)\sin s}{s},
\]
where
\[
A(s)=\frac{15-6s^2}{s^3},\qquad B(s)=\frac{15-s^2}{s^2}.
\]
The endpoint trigonometric factors agree, and direct expansion gives
\[
A(a)B(b)-A(b)B(a)
=\frac{3(b-a)}{a^3b^3}
\left(75-5(a^2+b^2)+25ab+2a^2b^2\right)=0
\]
by (3) and $a^2+b^2=(b-a)^2+2ab$. Thus
$j_3(a)y_3(b)-j_3(b)y_3(a)=0$.

At $a<1$, both $A(a)$ and $B(a)$ are positive; at $b>6$ both are negative. Their determinant zero makes their endpoint vectors proportional by a negative real number. Since
\[
h_3(s)=-e^{is}(B(s)+iA(s))/s,
\]
it follows that $p_3=R_3$ is negative. Moreover
\[
\kappa=-\frac{B(a)}{B(b)}
=\frac{b^2(15-a^2)}{a^2(b^2-15)}.
\]
The inequality $\kappa\rho>1$ is equivalent, after multiplication by positive denominators, to
$15(a+b)>ab(a+b)$. It holds because $ab=P<25/4<15$.

To identify all resonances, set $v(r)=r f(r)$ in the degree-$\ell$ radial Dirichlet equation. Its one-dimensional self-adjoint operator is
\[
-\frac{d^2}{dr^2}+\frac{\ell(\ell+1)}{r^2}
\quad\text{on }(a,b),\qquad v(a)=v(b)=0.
\]
The minmax principle and the Dirichlet interval eigenvalues give, for $\ell\geq1$,
\[
\lambda_{2,\ell}\geq
\frac{4\pi^2}{(b-a)^2}+\frac{\ell(\ell+1)}{b^2}>1.
\]
Thus the known degree-3 resonance at 1 is its first radial eigenvalue. Strict pointwise ordering of the angular potentials, bounded below by their positive difference divided by $b^2$, shows that the first eigenvalues for degrees 1,2 are strictly below 1, while those for degrees greater than 3 are strictly above 1. Degrees 1,2 have their second eigenvalues above 1, so they are not resonant. In degree zero the interval eigenvalues are $n^2/4$, and 1 occurs only at $n=2$. Radial eigenvalues are simple by the one-dimensional ODE and its fixed left-endpoint condition. Angular multiplicities $1$ and $7$ therefore give exactly eight.

Finally,
\[
j_\ell(b)-p_\ell j_\ell(a)
=\frac{i(j_\ell(b)y_\ell(a)-y_\ell(b)j_\ell(a))}{h_\ell(a)}.
\]
Its numerator is zero exactly when there is a nonzero degree-$\ell$ Dirichlet radial solution at both endpoints, by the Wronskian. This proves (2).

# lemma lem:origin-of-real-shape-equation

## statement

For
\[
f_\ell(s)=j_\ell(s)y_\ell(a)-y_\ell(s)j_\ell(a),\qquad
U_0(x)=f_0(|x|)+i f_3(|x|)Y(\widehat x),
\]
both spheres are zero surfaces. Its increasing-radius derivatives are
\[
g_a=c_a(1+iY),\qquad g_b=c_b(1-i\kappa Y),
\quad c_a=-a^{-2},\quad c_b=-(ab)^{-1}.
\]
Suppose a differentiable first-order deformation uses real radial boundary displacements $h_a,h_b$, an entire incident perturbation $q$, and an outgoing field perturbation $w$. A necessary boundary equation is
\[
L_0 h_a=\frac1{c_a}\left(\operatorname{Im}Tq+
\kappa M\operatorname{Re}Tq\right),\qquad
Tq=q_b-\mathcal P q_a, \tag{4}
\]
where $\mathcal P=D_R+iD_I$ is outgoing propagation from $a$ to $b$.

## proof

The seed's boundary values were proved above. The Wronskian gives $f_\ell'(a)=-a^{-2}$. Constancy of the radial Wronskian with $h_\ell$, multiplied by $r^2$, then gives
\[
f_\ell'(b)=-\frac1{b^2p_\ell}
\]
for either resonant degree. This yields the asserted $g_a,g_b$.

For a finite angular mode, the outgoing radial solution is a multiple of $h_\ell$, so propagation multiplies its inner trace by $p_\ell$. Projection of any smooth outgoing field onto spherical harmonics gives the same rule for every coefficient.

Differentiating the zero trace on the inner surface gives
$w_a=-q_a-g_a h_a$. The outer first-order total trace is therefore
$Tq-\mathcal P(g_a h_a)$. A complex value $z$ is a real multiple of the nonzero value $g_b$ exactly when $\operatorname{Im}(\overline{g_b}z)=0$. This is necessary and sufficient to supply a real $h_b$ in the first-order outer zero-trace equation. Expanding this imaginary part using the displayed $g_a,g_b$ gives (4) and (1).

This is a necessary equation for a differentiable physical family, not an assertion that any solution integrates to such a family. The seed incident field $q_0$, obtained by expressing each $f_\ell$ as a regular spherical wave plus an outgoing wave, satisfies $Tq_0=0$. Hence the forcing for $q=p_d-q_0$ is exactly that for $q=p_d$.

# lemma lem:large-degree-propagation

## statement

As $\ell\to\infty$,
\[
\frac{R_\ell}{\rho^{\ell+1}}\longrightarrow1,\qquad
\frac{I_\ell}{\rho^{\ell+1}}\longrightarrow0. \tag{5}
\]

## proof

The finite Hankel formula, obtained inductively from the recurrence in the definition, can be written
\[
h_\ell(s)=-i(2\ell-1)!!\,s^{-\ell-1}z_\ell(s),
\]
\[
z_\ell(s)=e^{is}\sum_{j=0}^{\ell}
\alpha_{\ell j}\frac{(-is)^j}{j!},\qquad
\alpha_{\ell j}=\prod_{t=0}^{j-1}\frac{2(\ell-t)}{2\ell-t}.
\]
The empty product is one. One may verify the formula directly by rewriting the usual finite polynomial from the same recurrence:
\[
h_\ell(s)=\frac{(-i)^{\ell+1}e^{is}}s
\sum_{m=0}^{\ell}\frac{(\ell+m)!}{m!(\ell-m)!}
\left(\frac{i}{2s}\right)^m.
\]
Factoring the term $m=\ell$ and setting $j=\ell-m$ gives exactly the product above.

For $0\leq j\leq\ell$, $0\leq\alpha_{\ell j}\leq1$, and for each fixed $j$ it tends to one. Extend it by zero for $j>\ell$. The series is dominated by $\sum s^j/j!$, so dominated convergence gives
$z_\ell(s)\to e^{is}e^{-is}=1$ for each fixed $s>0$. Thus
$p_\ell=\rho^{\ell+1}z_\ell(b)/z_\ell(a)$, which proves (5).

# lemma lem:weighted-band-operator

## statement

Let $W$ be the formal diagonal multiplier $W_{\ell\ell}=\rho^{-\ell/2}$. On finitely supported real sequences define
\[
\mathcal A=W L_0 W. \tag{6}
\]
It extends to a bounded operator on the real Hilbert space $\ell^2(\mathbb N_0)$. Its matrix has bandwidth at most six. Its limiting nonzero diagonal bands are
\[
\begin{aligned}
\alpha_3&=\frac{5\rho}{16}(\rho^{3/2}+\kappa\rho^{-3/2}),&
\beta_3&=\frac{5\rho}{16}(\rho^{-3/2}+\kappa\rho^{3/2}),\\
\alpha_1&=\frac{3\rho}{16}(\rho^{1/2}+\kappa\rho^{-1/2}),&
\beta_1&=\frac{3\rho}{16}(\rho^{-1/2}+\kappa\rho^{1/2}).
\end{aligned}
\]
Specifically $\mathcal A_{\ell,\ell-j}\to\alpha_j$ and
$\mathcal A_{\ell,\ell+j}\to\beta_j$ for $j=1,3$; all its other bands tend to zero. Moreover
\[
\beta_3+\alpha_1+\beta_1<\alpha_3/3. \tag{7}
\]

## proof

Multiplication by $\mu=\omega\cdot d$ in the orthonormal basis has adjacent entries
$(\ell+1)/\sqrt{(2\ell+1)(2\ell+3)}$, tending to $1/2$. Since
$P_3(\mu)=(5\mu^3-3\mu)/2$, $M$ has only offsets $\pm1,\pm3$, tending respectively to $3/16$ and $5/16$. Hence $M D_I M$ has bandwidth six.

For any fixed offset, (5) implies that the entries of $W D_I W$ and
$W M D_I M W$ tend to zero. The remaining entries are
\[
\rho^{-(\ell+m)/2}(R_\ell+\kappa R_m)M_{\ell m},
\]
which have the displayed limits. Every band is consequently bounded, and a finite sum of bounded diagonals times shifts is bounded on $\ell^2$. This proves the extension and the limits.

Put $\tau=\rho$, so $0<\tau<1/6$ and $1/\kappa<\tau$. Dividing the sum in (7) by the lower bound
$(5\rho/16)\kappa\rho^{-3/2}$ for $\alpha_3$ gives a quantity strictly less than
\[
(\tau+\tau^3)+\frac35(\tau+2\tau^2+\tau^3)
=\frac85\tau+\frac65\tau^2+\frac85\tau^3
<\frac{83}{270}<\frac13.
\]
This proves (7).

# lemma lem:finite-schur-range

## statement

The operator $\mathcal A$ has closed range and finite-dimensional kernel and cokernel, and
\[
\dim\ker\mathcal A-\dim(\operatorname{Ran}\mathcal A)^\perp=-3. \tag{8}
\]
In particular its cokernel has dimension at least three.

## proof

Split the input into coordinates $0,\ldots,N-1$ and those at least $N$. Split the output into coordinates $0,\ldots,N+2$ and those at least $N+3$.

After identifying both high-coordinate spaces with $\ell^2(\mathbb N_0)$, the high-output/high-input block $H_N$ has main diagonal tending uniformly, as $N\to\infty$, to $\alpha_3$. Its other finitely many diagonals tend uniformly to the remaining limiting coefficients or zero. The operator norm of a single weighted shift is bounded by the supremum of its weights. Therefore
\[
\limsup_{N\to\infty}\|H_N-\alpha_3 I\|
\leq\beta_3+\alpha_1+\beta_1<\alpha_3.
\]
For sufficiently large finite $N$, $H_N$ is invertible by the convergent Neumann series.

Write the full operator in blocks as
\[
\begin{pmatrix}A_N&B_N\\ C_N&H_N\end{pmatrix}.
\]
Invertible bounded row and column elimination reduces it to the block diagonal operator with blocks
$S_N=A_N-B_NH_N^{-1}C_N$ and $H_N$. The finite matrix $S_N$ has $N+3$ rows and $N$ columns. If its rank is $r$, the kernel dimension is $N-r$ and the cokernel dimension is $N+3-r$. Its range is closed because it is finite-dimensional, and $H_N$ is invertible. These conclusions and their difference (8) are preserved by the invertible eliminations.

# definition def:finite-incident-forcing

## statement

Let $\mathcal Q$ consist of all finite complex regular zonal Helmholtz sums
$q(x)=\sum_{\ell=0}^{L}q_\ell j_\ell(|x|)\phi_\ell(\widehat x)$.
Their propagated mismatch has coefficients
\[
(Tq)_\ell=q_\ell\big(j_\ell(b)-p_\ell j_\ell(a)\big).
\]
Define the real finitely supported forcing
\[
\mathcal F(q)=W\big(\operatorname{Im}Tq+\kappa M\operatorname{Re}Tq\big).
\tag{9}
\]
No claim of single-plane incidence is made for arbitrary $q\in\mathcal Q$.

# lemma lem:automatic-and-nonautomatic-conditions

## statement

The constant coordinate vector $e_0$ lies in $\ker\mathcal A^*$ and annihilates every forcing (9). Within $\ker\mathcal A^*$, the subspace of vectors annihilating every such forcing is exactly $\operatorname{span}_{\mathbb R}\{e_0\}$.

## proof

In function notation $D_I1=D_IY=0$, $D_R1=\rho$, and $D_RY=R_3Y$. The formal adjoint of (1) is
\[
L_0^*=D_I-\kappa M D_I M+M D_R+\kappa D_R M.
\]
Consequently $L_0^*1=(\rho+\kappa R_3)Y=0$. Each row is finite, and $We_0=e_0$, so (6) gives $\mathcal A^*e_0=0$.

By (2), $Tq$ has no degree-0 or degree-3 component. Its imaginary part has zero mean, and $M\operatorname{Re}Tq$ has zero mean because $Y$ has degree 3. Hence $\langle e_0,\mathcal F(q)\rangle=0$.

Conversely let $v\in\ker\mathcal A^*$ annihilate all (9). For any $\ell\notin\{0,3\}$, (2) lets us choose a finite incident wave with $Tq=i\phi_\ell$. Then $\mathcal F(q)=W\phi_\ell$, so $v_\ell=0$. Thus $v$ is supported only in degrees 0,3, and $Wv$ is an ordinary finite polynomial.

Next choose $Tq=\phi_\ell$, for $\ell\notin\{0,3\}$. Orthogonality to its forcing gives
$\langle M(Wv),\phi_\ell\rangle=0$. Hence both $Wv$ and $M(Wv)$ are in
$\operatorname{span}\{\phi_0,\phi_3\}$. If the $\phi_3$ coefficient of $Wv$ were nonzero, $M(Wv)$ would have a nonzero degree-6 Legendre coefficient, because $P_3^2$ has nonzero leading term of degree six. It cannot be a combination of degrees 0 and 3. Therefore that coefficient is zero and $v$ is a multiple of $e_0$.

# theorem thm:linearized-range-index-obstruction

## statement

For the explicit degree-0/degree-3 annular seed above and $Y=P_3(\omega\cdot d)$, the full real shape operator (1), reweighted as (6), defines a bounded closed-range operator on real $\ell^2$ with finite kernel and cokernel and index $-3$. Thus its cokernel has dimension at least three.

The constant cokernel condition is automatically satisfied by every finite entire incident perturbation. After this automatic condition is removed, at least two linearly independent real compatibility conditions remain on finite incident perturbations. In particular, there exist finite entire incident perturbations whose forcing (9) is outside $\operatorname{Ran}\mathcal A$.

Every real smooth axisymmetric inner displacement satisfying the physical first-order equation (4) must satisfy all these weighted range conditions. These conclusions do not decide membership for the particular coefficient-one plane-wave forcing and do not establish nonlinear continuation to that plane wave.

## proof

The boundedness and index assertions follow from the weighted-band and finite-Schur lemmas. Let $\mathcal C=\ker\mathcal A^*$, so $\dim\mathcal C\geq3$. Sending $v\in\mathcal C$ to the real-linear functional
$q\mapsto\langle v,\mathcal F(q)\rangle$ on $\mathcal Q$ has kernel exactly
$\operatorname{span}\{e_0\}$ by the preceding lemma. Its image therefore has dimension at least two. If every finite forcing belonged to the range, all these functionals would vanish, which contradicts that conclusion.

For a smooth real axisymmetric displacement with coefficients $h_\ell$, let
$z_\ell=\rho^{\ell/2}h_\ell$. Then $z\in\ell^2$. Equation (4), coefficient by coefficient, gives
$\mathcal A z=c_a^{-1}\mathcal F(q)$ for finite $q$, and the same identity whenever the right side for a general incident perturbation belongs to $\ell^2$. Every coefficient sum on the operator side is finite because of its bandwidth, so no interchange involving an unbounded operator is needed.

For the plane wave, the right side is in this weighted $\ell^2$: its incident coefficients are $i^\ell\sqrt{4\pi(2\ell+1)}$, while fixed-radius regular Bessel values satisfy a factorial bound obtained from their convergent power series. Multiplication by a fixed exponential weight, by the bounded propagation factors, and by the finite-band matrix $M$ preserves square summability of this forcing. Thus weighted range is a legitimate necessary condition in the prescribed-plane test. It is only necessary: an arbitrary weighted $\ell^2$ solution need not yield a smooth unweighted displacement, and no nonlinear or global continuation has been proved.

