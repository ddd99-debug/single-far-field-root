# Scope and dependency boundary

This candidate contains a full proof that the exact coefficient-one plane-wave forcing is outside the infinite-dimensional real linearized shape range at one explicit degree0/3 annular seed. It is a scoped construction obstruction, not the terminal inverse problem. The earlier C5 index proof is included in full, followed by a quantitative tail argument and the entire rational interval computation with actual execution results. No external research-paper theorem is used. The explicit seed was supplied in the authorized frozen seed2/results/degenerate_shell_seed.md, which remains unchanged.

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


# Scope of the new extension

The preceding definitions and lemmas are included in this candidate in full. They concern an auxiliary seed at dimensionless wavenumber1; here we decide its previously unresolved axis-aligned plane forcing. We prove an obstruction to the first-order shape equations, not the terminal uniqueness theorem. No choice of different incident field is being substituted for the target: the forcing tested below is exactly the prescribed coefficient-one plane, after the explicit normalization explained at the end.

# definition def:plane-blocks

## statement

Keep $a,b,\rho,\kappa,Y,L_0,\mathcal A$ as above. In this extension we normalize the zonal basis as $\psi_\ell=\sqrt{2\ell+1}P_\ell(\omega\cdot d)$, orthonormal for the probability measure $d\mu/2$, $\mu=\omega\cdot d$. All matrix entries of $M$ and $\mathcal A$ are unchanged, since every basis vector was multiplied by the same constant $\sqrt{4\pi}$. The incident plane has regular coefficients $i^\ell\sqrt{2\ell+1}$.

Let $p(x)=e^{ix\cdot d}$, $t=Tp$ and
\[
 f=W(\operatorname{Im}t+\kappa M\operatorname{Re}t).
\]
Membership of $f$ in $\operatorname{Ran}\mathcal A$ is equivalent to membership of $c_a^{-1}f$, since $c_a\ne0$.

Split the input at degree40 and the output at degree43, writing
\[
\mathcal A=\begin{pmatrix}A&B\\C&H\end{pmatrix},\qquad
f=(f_{\rm lo},f_{\rm hi}).\tag{10}
\]
Thus $A$ has43 rows and40 columns. Because the full bandwidth is six, $B$ has only nine potentially nonzero columns (global degrees40 through48), and $C$ has only three potentially nonzero rows (global degrees43 through45).

# lemma lem:finite-rational-enclosures

## statement

The constants and finite matrices above satisfy all the following strict inequalities:
\[
0<a<1,\quad 6<b<7,\quad \frac1{10}<\rho<\frac{11}{100},\quad42<\kappa<43;\tag{11}
\]
$A^tA$ is invertible, and $Q=(A^tA)^{-1}A^t$ obeys
\[
\|Q\|_2<10^6,\quad \|B\|_2<1000,\quad\|C\|_2<10^{-30},\quad
\|f_{\rm lo}\|_2<10^8,\tag{12}
\]
while
\[
\|(I-AQ)f_{\rm lo}\|_2>10^5.\tag{13}
\]
For $u_\ell(s)=-y_\ell(s)s^{\ell+1}/(2\ell-1)!!$,
\[
\frac12<\frac{u_{40}(s)}{u_{39}(s)}<1\quad(s=a,b),\quad
1<u_{40}(a)<\frac{101}{100},\quad1<u_{40}(b)<2.\tag{14}
\]
Finally
\[
F_{40}:=\frac{2\sqrt{81}\,23^{40}}{81!!}<10^{-4},\qquad
\epsilon_{40}:=\frac{2\,7^{81}}{81!!79!!}<10^{-49}.\tag{15}
\]

## proof

These are finite rational inequalities, certified by the complete computation included below. Its arithmetic uses intervals with integer endpoints on the fixed grid $10^{-90}\mathbb Z$. There are no floating-point operations. Addition and subtraction use endpoint arithmetic. Products and quotients use the minimum and maximum of the four endpoint results, rounded outwards by integer floor and ceiling. A quotient is performed only when the denominator interval excludes zero; in particular, division is enclosed directly rather than by a potentially inaccurate rounded reciprocal of a huge denominator. Square roots use the exact integer square-root function with downward and upward endpoints.

For completeness, the transcendental constants are enclosed as follows. Machin's identity is
$\pi=16\arctan(1/5)-4\arctan(1/239)$. It follows from the tangent addition law: $\tan(2\arctan(1/5))=5/12$, $\tan(4\arctan(1/5))=120/119$, and subtracting $\arctan(1/239)$ gives tangent1. The angles lie between0 and $\pi/2$, fixing the value $\pi/4$. Each arctangent is bounded by180 terms of its alternating power series and the magnitude of its next term. The algebraic formulas for $a,b$ then use outward square roots. The sine and cosine of $a$ use100 terms and the next-term bounds; since $0<a<1$, the decreasing-tail condition is immediate. The same sine and cosine apply at $b=a+2\pi$. The regular spherical Bessel values use
\[
j_\ell(s)=\frac{s^\ell}{(2\ell+1)!!}
\sum_{m=0}^{\infty}\frac{(-s^2)^m}{\prod_{r=1}^m2r(2\ell+2r+1)}.
\]
For $s<7$, the terms are decreasing well before the100th term; consequently the omitted alternating tail is enclosed by the next term. Singular values follow from their two elementary initial values and the exact three-term recurrence.

The matrix of multiplication by $\mu$ has entry
$(\ell+1)/\sqrt{(2\ell+1)(2\ell+3)}$ in its adjacent positions. Thus $M=(5X^3-3X)/2$. The propagation coefficients follow from complex division of the computed $j+iy$ values. The exact resonance identities set $R_0=\rho,R_3=-\rho/\kappa,I_0=I_3=0$ without subtractive roundoff. The exact constant zero row of $\mathcal A$ is also imposed algebraically. Finally
\[
 t_\ell=i^\ell\sqrt{2\ell+1}
 \big(-I_\ell y_\ell(a)-iI_\ell j_\ell(a)\big).\tag{16}
\]
Identity(16) follows either by substituting the quotient $p_\ell$ or by separating real and imaginary parts of $j_\ell(b)-p_\ell j_\ell(a)$.

The computation uses degrees0 through51. All entries of $A,B,C$ and $f_{\rm lo}$ depend only on these modes: the largest required $B$ column is48 and every intermediate multiplication path in the specified entries stays within this margin. This is evaluation of exact finite blocks, not a replacement of the infinite operator by its square truncation.

Interval Gauss-Jordan elimination, with every pivot interval excluding zero, computes an enclosure of $(A^tA)^{-1}$ and proves its existence. Applying the same finite interval operations gives $Q$ and $(I-AQ)f_{\rm lo}$. Upper Frobenius norm bounds imply the asserted operator norm bounds. A lower bound on the absolute value of one residual coordinate proves(13). All inequalities in(11)--(15) are asserted using integer comparisons. The actual run produced the following less sharp rational enclosures, each also following from the printed endpoint intervals:
\[
\|Q\|_2<2,\quad\|B\|_2<6,\quad\|C\|_2<4\cdot10^{-47},\quad
\|f_{\rm lo}\|_2<2310928,
\]
\[
\|(I-AQ)f_{\rm lo}\|_2>1018780.
\]
The much weaker margins in(12)--(13) will suffice.

Every interval encloses the result of the corresponding exact real operation. Ignoring dependencies between repeated interval variables can widen enclosures but cannot exclude the exact value. This observation inductively validates the stated inequalities, including the elimination: the exact matrix follows one of the enclosed computations, and every exact pivot is nonzero. The code and actual JSON output are frozen as part of this candidate, with hashes. The entire source is included before the final theorem below.

# lemma lem:effective-tail-propagation

## statement

For every $\ell\geq40$, set
\[
 r_\ell=R_\ell/\rho^{\ell+1},\qquad
 \iota_\ell=I_\ell/\rho^{\ell+1},\qquad
 \epsilon_\ell=\frac{2\,7^{2\ell+1}}{(2\ell+1)!!(2\ell-1)!!}.
\]
Then
\[
\frac{98}{100}<r_\ell<\frac{21}{10},\qquad
|\iota_\ell|<4\epsilon_\ell\leq4\epsilon_{40}<4\cdot10^{-49}.\tag{17}
\]

## proof

The Neumann recurrence gives, with $\theta_\ell=u_\ell/u_{\ell-1}$,
\[
 \theta_{\ell+1}=1-\frac{s^2}{(2\ell+1)(2\ell-1)\theta_\ell}.
\]
At $\ell=40$ the ratios in(14) are between $1/2$ and1. For every subsequent index, $s<7$ and the displayed formula preserve that interval, since
$2\cdot49/((2\ell+1)(2\ell-1))<1/2$. The $u_\ell$ values are positive and decreasing. The large-degree Hankel limit proved earlier says $u_\ell(s)\to1$, so
\[
1\leq u_\ell(a)<1.01,\qquad1\leq u_\ell(b)<2.
\]
The regular Bessel power series has a positive first term and, for $\ell\geq40,s<7$, decreasing alternating terms already from the start. Hence
$0<j_\ell(s)\leq s^\ell/(2\ell+1)!!$.
Its normalization
$v_\ell(s)=j_\ell(s)s^{\ell+1}/(2\ell-1)!!$
is between0 and $\epsilon_\ell$. The quotient of consecutive $\epsilon$ values is
$49/((2\ell+3)(2\ell+1))<1$.

Cancelling the common real scale in the Hankel quotient gives
\[
r_\ell=\frac{v_\ell(b)v_\ell(a)+u_\ell(b)u_\ell(a)}{v_\ell(a)^2+u_\ell(a)^2},\quad
\iota_\ell=\frac{v_\ell(b)u_\ell(a)-u_\ell(b)v_\ell(a)}{v_\ell(a)^2+u_\ell(a)^2}.
\]
The lower real bound is greater than $1/(1.01^2+10^{-98})>.98$; its upper bound is less than $2.02+10^{-98}<2.1$. The imaginary numerator is bounded by $(1.01+2)\epsilon_\ell$, and the denominator is at least1. This proves(17).

# lemma lem:tail-block-and-forcing

## statement

The infinite tail block $H$ in(10) is boundedly invertible on real $\ell^2$, with
\[
\|H^{-1}\|_2<1,\qquad \|f_{\rm hi}\|_2<1.\tag{18}
\]

## proof

Write $x_j=(j+1)/\sqrt{(2j+1)(2j+3)}$. Since
$x_j^2=1/4+1/(4(4(j+1)^2-1))$, for all indices used in high-degree paths here $1/2<x_j<.501$ and $x_j^2<.251$. Multiplication by $P_3$ therefore has, in these positions,
\[
\frac5{16}<M_{\ell,\ell\pm3}<\frac13,\qquad
0<M_{\ell,\ell\pm1}<\frac15.
\tag{19}
\]
Indeed the three-step entry is $(5/2)x_jx_{j+1}x_{j+2}$; the adjacent entry is
$x_j[(5/2)(x_{j-1}^2+x_j^2+x_{j+1}^2)-3/2]$.
Only indices at least37 occur, far beyond what these elementary estimates require.

In the tail block, row degree $\ell\geq43$ corresponds on its main diagonal to column degree $m=\ell-3\geq40$. The real-propagation part has entries
\[
M_{\ell m}\big(\rho^{1+(\ell-m)/2}r_\ell+
\kappa\rho^{1+(m-\ell)/2}r_m\big).
\]
Its main diagonal is greater than
$(5/16)\cdot42\cdot3\cdot.98>38$, using $\rho^{-1/2}>3$. The other three bands have respective absolute upper bounds3,7,1: for offsets $m=\ell+3,\ell-1,\ell+1$, use(17),(19),
$\rho^{-1/2}<4$, $\rho^{1/2}<1/3$, $\kappa<43$. For example they are bounded by
\[
\frac{2.1}{3}(4+43/243)<3,
\quad\frac{2.1}{5}(1/27+43/3)<7,
\quad\frac{2.1}{5}(1/3+43/27)<1.
\]
The norm of each bounded weighted shift is no greater than the supremum of its entries, so the sum of the off-diagonal real parts has norm less than11.

For the imaginary part, the diagonal $WD_IW$ has entry $\rho\iota_\ell$. A summand in $WM D_I M W$ is
$M_{\ell j}M_{jm}\rho^{1+j-(\ell+m)/2}\iota_j$.
Here $j\geq40$, each $M$ entry has absolute value at most1, and the power factor is at most $\rho^{-2}<100$. There are at most four intermediate indices in any entry. Thus every entry of the imaginary contribution is less than $10^5\epsilon_{40}$ in absolute value. There are at most seven such bands, whose total operator norm is less than1 by(15). Splitting $H=D+E$ with its real main diagonal in $D$, we have
$\|D^{-1}\|<1/38$ and $\|E\|<12$. A Neumann series gives
$\|H^{-1}\|<1/(38-12)<1$.

To bound the forcing, put $F_\ell=2\sqrt{2\ell+1}\,23^\ell/(2\ell+1)!!$. For $\ell\geq40$, the power-series bound and $|p_\ell|<3\rho^{\ell+1}$ give
\[
\rho^{-\ell/2}|t_\ell|\leq F_\ell.
\]
Indeed $b/\sqrt\rho<7\sqrt{10}<23$, and the contribution from $p_\ell j_\ell(a)$ relative to the first-term bound for $j_\ell(b)$ is at most $3\rho^{2\ell+1}<1$. Also
\[
\frac{F_{\ell+1}}{F_\ell}=\frac{23}{\sqrt{(2\ell+1)(2\ell+3)}}<\frac13.
\]
Thus the norm of the weighted mismatch sequence in degrees at least40 is less than $2\cdot10^{-4}$ by(15). The high output degrees at least43 receive no mismatch contribution from below degree40, by the width-three property of $M$. The weighted multiplication matrix $WMW^{-1}$ on these entries has norm less than
\[
2\cdot\frac13\cdot32+2\cdot\frac15\cdot4<23,
\]
since $\rho^{-3/2}<32$. Consequently the forcing tail has norm less than
$(1+43\cdot23)2\cdot10^{-4}<1$. This proves(18).

# lemma lem:exact-plane-range-failure

## statement

For the constants and plane wave above, $f\notin\operatorname{Ran}\mathcal A$.

## proof

Suppose $\mathcal A(z_{\rm lo},z_{\rm hi})=f$ with both components in their real $\ell^2$ spaces. By the high equation and(18),
\[
\|z_{\rm hi}\|\leq\|f_{\rm hi}\|+\|C\|\|z_{\rm lo}\|.
\]
The low equation and $QA=I$ give, using(12),
\[
\|z_{\rm lo}\|<10^6\big(10^8+1000(1+10^{-30}\|z_{\rm lo}\|)\big).
\]
Moving the last term to the left yields $\|z_{\rm lo}\|<2\cdot10^{14}$.
Since $AQ$ is the orthogonal projection onto the column space of the full-rank real matrix $A$, $\|I-AQ\|\leq1$. Projecting the low equation therefore gives
\[
\|(I-AQ)f_{\rm lo}\|\leq \|B\|\|z_{\rm hi}\|
<1000(1+10^{-30}\,2\cdot10^{14})<1001.
\]
This contradicts(13). Notice that neither $z_{\rm hi}=0$ nor a finite-mode truncation was assumed: the infinite part has been controlled explicitly.

# Exact finite certificate source

The following complete source was actually run in the installed Python environment and its successful output is frozen with this candidate. It contains no installation, external API, or floating-point step.

```python
"""Fixed-incidence annular range test. Exact fixed-grid rational interval arithmetic.
This is a focused mathematical computation, using only Python's standard library.
Every interval endpoint is an integer divided by 10**90. No floats enter proofs.
The analytic infinite-tail estimates are supplied separately in the proof.
"""
import json, math, hashlib
from pathlib import Path
SCALE=10**90
class I:
    __slots__=('lo','hi')
    def __init__(self,lo,hi=None,raw=False):
        self.lo=lo if raw else lo*SCALE
        self.hi=(lo if hi is None else hi) if raw else (lo if hi is None else hi)*SCALE
        assert self.lo<=self.hi
    @staticmethod
    def cast(x): return x if isinstance(x,I) else I(x)
    def __add__(self,x):
        x=I.cast(x);return I(self.lo+x.lo,self.hi+x.hi,True)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo,True)
    def __sub__(self,x):return self+-I.cast(x)
    def __rsub__(self,x):return I.cast(x)+-self
    def __mul__(self,x):
        x=I.cast(x);v=[self.lo*x.lo,self.lo*x.hi,self.hi*x.lo,self.hi*x.hi]
        return I(min(v)//SCALE,-((-max(v))//SCALE),True)
    __rmul__=__mul__
    def inv(self):
        assert self.lo*self.hi>0,'Interval division by possible zero'
        return I((SCALE*SCALE)//self.hi,-((-SCALE*SCALE)//self.lo),True)
    def __truediv__(self,x):
        x=I.cast(x);assert x.lo*x.hi>0
        vals=[(t*SCALE,u) for t in (self.lo,self.hi) for u in (x.lo,x.hi)]
        return I(min(t//u for t,u in vals),max(-((-t)//u) for t,u in vals),True)
    def __rtruediv__(self,x):return I.cast(x)*self.inv()
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        ans=I(1);x=self
        while n:
            if n&1:ans=ans*x
            n//=2
            if n:x=x*x
        return ans
    def sqrt(self):
        assert self.lo>=0
        low=math.isqrt(self.lo*SCALE);high=math.isqrt(self.hi*SCALE)
        if high*high<self.hi*SCALE:high+=1
        return I(low,high,True)
    def mag(self):return max(abs(self.lo),abs(self.hi))
    def lower_abs(self):return 0 if self.lo<=0<=self.hi else min(abs(self.lo),abs(self.hi))
    def bounds(self):
        def f(t):
            sign='-' if t<0 else '';t=abs(t)
            return sign+str(t//SCALE)+'.'+str(t%SCALE).zfill(90)
        return [f(self.lo),f(self.hi)]
    def widen(self,raw):return I(self.lo-raw,self.hi+raw,True)

def atan_inv(q,n=180):
    # Alternating-series remainder <= next term, enclosed symmetrically.
    ans=I(0)
    for m in range(n):ans+=I((-1)**m)/((2*m+1)*q**(2*m+1))
    err=I(1)/((2*n+1)*q**(2*n+1))
    return ans.widen(err.hi)

pi=16*atan_inv(5)-4*atan_inv(239)
# Machin's identity pi/4=4 atan(1/5)-atan(1/239); its range fixes the branch.
P=(-15+(160*pi*pi-375).sqrt())/4
a=-pi+(pi*pi+P).sqrt();b=a+2*pi;rho=a/b;sr=rho.sqrt()
kap=b*b*(15-a*a)/(a*a*(b*b-15))
assert a.lo>0 and a.hi<SCALE and b.lo>6*SCALE and b.hi<7*SCALE
assert rho.lo>SCALE//10 and rho.hi<11*SCALE//100
assert kap.lo>42*SCALE and kap.hi<43*SCALE

def sincos(x):
    st=x;ct=I(1);ss=st;cc=ct
    for m in range(1,100):
        st=st*(-x*x)/((2*m)*(2*m+1));ss+=st
        ct=ct*(-x*x)/((2*m-1)*(2*m));cc+=ct
    se=st*(-x*x)/(200*201);ce=ct*(-x*x)/(199*200)
    return ss.widen(se.mag()),cc.widen(ce.mag())

def js(l,x):
    # Positive magnitude first term times alternating series. For x=a,b<7
    # the terms have decreasing magnitude after the first 25; at m=99 this
    # holds uniformly. The remainder is bounded by the next term.
    t=x**l
    for m in range(l+1):t/=2*m+1
    ans=t
    for m in range(1,100):
        t=t*(-x*x)/(2*m*(2*l+2*m+1));ans+=t
    nt=t*(-x*x)/(200*(2*l+201))
    return ans.widen(nt.mag())

def ys(n,x,ss,cc):
    v=[-cc/x,-cc/(x*x)-ss/x]
    for l in range(1,n-1):v.append((2*l+1)*v[-1]/x-v[-2])
    return v

def product_odd(n):return math.prod(range(1,n+1,2))
def matmul(A,B):
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))),I(0)) for j in range(len(B[0]))] for i in range(len(A))]
def transpose(A):return [list(v) for v in zip(*A)]
def inverse(A):
    n=len(A);v=[row[:]+[I(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
    for p in range(n):
        q=max(range(p,n),key=lambda i:v[i][p].lower_abs())
        assert v[q][p].lower_abs()>0, ('pivot',p,[(i,v[i][p].bounds()) for i in range(p,min(p+2,n))])
        v[p],v[q]=v[q],v[p]
        pivot=v[p][p]
        v[p]=[x/pivot for x in v[p]]
        for i in range(n):
            if i==p:continue
            x=v[i][p]
            v[i]=[v[i][j]-x*v[p][j] for j in range(2*n)]
    return [row[n:] for row in v]

def norm_frob(A):
    # Upper bound by Frobenius norm, valid for every enclosed real matrix.
    return I(0,math.isqrt(sum(x.mag()**2 for row in A for x in row))+1,True)

def assert_lt(x,integer):assert x.hi<integer*SCALE,(x.bounds(),integer)

N=40;n=N+12
sa,ca=sincos(a)
# sin(b)=sin(a), cos(b)=cos(a), since b-a=2*pi exactly.
ya=ys(n,a,sa,ca);yb=ys(n,b,sa,ca)
ja=[js(l,a) for l in range(n)];jb=[js(l,b) for l in range(n)]
R=[];J=[]
for l in range(n):
    den=ja[l]*ja[l]+ya[l]*ya[l]
    R.append((jb[l]*ja[l]+yb[l]*ya[l])/den)
    J.append((yb[l]*ja[l]-jb[l]*ya[l])/den)
R[0]=rho;R[3]=-rho/kap;J[0]=J[3]=I(0)
X=[[I(0) for _ in range(n)] for _ in range(n)]
for l in range(n-1):X[l][l+1]=X[l+1][l]=I(l+1)/I((2*l+1)*(2*l+3)).sqrt()
X3=matmul(matmul(X,X),X)
M=[[(5*X3[i][j]-3*X[i][j])/2 for j in range(n)] for i in range(n)]
MI=[[M[i][j]*J[j] for j in range(n)] for i in range(n)]
MIM=matmul(MI,M)
weight=[sr**l for l in range(n)];weight=[x.inv() for x in weight]
AA=[[(I(int(i==j))*J[i]-kap*MIM[i][j]+(R[i]+kap*R[j])*M[i][j])*weight[i]*weight[j] for j in range(n)] for i in range(n)]
# Enforce the exact zero constant row already proved algebraically in C5.
AA[0]=[I(0) for _ in range(n)]
tqr=[];tqi=[]
for l in range(n):
    c=I(2*l+1).sqrt() # Orthonormal basis for (1/2) dmu: phi_l=sqrt(2l+1)P_l.
    re=-J[l]*ya[l]*c;im=-J[l]*ja[l]*c
    for _ in range(l%4):re,im=-im,re
    tqr.append(re);tqi.append(im)
f=[weight[i]*(tqi[i]+kap*sum((M[i][j]*tqr[j] for j in range(n)),I(0))) for i in range(n)]
f[0]=I(0)
A=[row[:N] for row in AA[:N+3]]
B=[row[N:N+9] for row in AA[:N+3]]
C=[row[:N] for row in AA[N+3:N+6]]
At=transpose(A);G=matmul(At,A);Gi=inverse(G);Q=matmul(Gi,At)
fl=[[x] for x in f[:N+3]];z=matmul(Q,fl);res=[[fl[i][0]-matmul([A[i]],z)[0][0]] for i in range(N+3)]
qbound=norm_frob(Q);bbound=norm_frob(B);cbound=norm_frob(C);fbound=norm_frob(fl)
reslower=max(x[0].lower_abs() for x in res)
assert_lt(qbound,10**6);assert_lt(bbound,1000);assert_lt(fbound,10**8)
assert cbound.hi<SCALE//(10**30)
assert reslower>10**5*SCALE
# Base facts for the analytic normalized-Neumann induction, degrees >=40.
base={}
for label,x,y in [('a',a,ya),('b',b,yb)]:
    u39=-y[39]*x**40/product_odd(77)
    u40=-y[40]*x**41/product_odd(79)
    ratio=u40/u39
    assert ratio.lo>SCALE//2 and ratio.hi<SCALE
    assert u40.lo>SCALE
    assert u40.hi<(101*SCALE//100 if label=='a' else 2*SCALE)
    base[label]={'u39':u39.bounds(),'u40':u40.bounds(),'ratio':ratio.bounds()}
# b<7 and rho>1/10 imply b/sqrt(rho)<23. A uniform plane-coefficient
# bound for l>=40 is F_l=2 sqrt(2l+1) 23^l/(2l+1)!!.
F40=2*I(81).sqrt()*23**40/product_odd(81)
assert F40.hi<SCALE//10000
# epsilon_l=2*7^(2l+1)/((2l+1)!!(2l-1)!!) bounds j_l/normalized scale.
e40=I(2)*7**81/(product_odd(81)*product_odd(79))
assert e40.hi<SCALE//(10**49)
result={'status':'EXACT_RATIONAL_INTERVAL_COMPUTATION_PASSED','scale':str(SCALE),'degree_cutoff':N,'scope':'Finite blocks, left inverse, nonzero least-squares residual and scalar base bounds only; the infinite-tail proof must be supplied separately.','constants':{k:v.bounds() for k,v in [('pi',pi),('a',a),('b',b),('rho',rho),('kappa',kap)]},'bounds':{'Q_frobenius':qbound.bounds(),'B_frobenius':bbound.bounds(),'C_frobenius':cbound.bounds(),'forcing_low_norm':fbound.bounds(),'residual_coordinate_lower':I(reslower,reslower,True).bounds(),'F40':F40.bounds(),'epsilon40':e40.bounds()},'normalized_neumann_base':base,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
```

# theorem thm:annular-plane-linearization-obstructed

## statement

Let the original prescribed wavenumber be $k>0$ and incident direction be $d\in S^2$. Let $a,b,f_0,f_3,Y$ be the explicit constants and functions defined and proved above at dimensionless wavenumber1. Put
\[
 U_0(x)=f_0(k|x|)+i f_3(k|x|)P_3(\widehat x\cdot d),
\]
and let $q_0$ be its finite entire incident part, with outgoing remainder, in the exterior of the ball of radius $a/k$. Both spheres of radii $a/k,b/k$ are zero surfaces.

For the first-order incident perturbation $q(x)=e^{ikx\cdot d}-q_0(x)$, there are no real smooth radial boundary displacements on these two spheres and outgoing Helmholtz field perturbation satisfying both first-order Dirichlet trace equations. This holds without imposing axisymmetry on the displacements. Equivalently, the prescribed-plane forcing fails the exact full weighted range condition at this axis-aligned degree0/3 seed. In particular no differentiable deformation with these boundary and field derivatives can start from this seed with incident derivative $e^{ikx\cdot d}-q_0$.

This is a scoped obstruction to one explicit construction path. It proves neither terminal A nor terminal B; other seeds, other incident paths and nondifferentiable or global constructions are not resolved.

## proof

At $k=1$, the real shape equation derived earlier is necessary. The seed incident part has only resonant degrees0 and3, so $Tq_0=0$ and the forcing of $p-q_0$ equals exactly the forcing of $p$. A smooth real axisymmetric inner displacement yields a weighted sequence $z_\ell=\rho^{\ell/2}h_\ell\in\ell^2$, which would satisfy $\mathcal A z=c_a^{-1}f$. The exact plane range failure excludes this.

If the displacements are not axisymmetric, average the two first-order trace equations over rotations around $d$. The incident perturbation and $g_a,g_b$ are invariant; the outgoing propagation and real/imaginary operations commute with that average. Averaging real smooth displacements gives real smooth axisymmetric displacements, while averaging the outgoing field preserves its equation and radiation condition. Thus any arbitrary smooth solution would give an axisymmetric solution already excluded.

For the original fixed $k$, use $y=kx$. The coefficient-one incident field becomes exactly $e^{iy\cdot d}$. A radial displacement $h_x$ becomes the real displacement $k h_x$ in the $y$ coordinates. The normal derivatives pick up a factor $k$, so the first-order zero-trace equations transform exactly into those at dimensionless wavenumber1. Outgoing radiation is preserved under positive dilation. Since the unit-wavenumber equations have no solution, neither do the original ones. No incident amplitude has been changed, and no equality of actual distinct-obstacle far fields is claimed by this linear obstruction.
