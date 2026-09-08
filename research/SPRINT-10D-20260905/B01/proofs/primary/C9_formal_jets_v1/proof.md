# Scope and provenance

This is a full scoped proof of exact smooth first-order compatibility with the prescribed coefficient-one plane forcing at a modified explicit annular seed. It is not a terminal uniqueness theorem or an exact nonlinear obstacle counterexample. It includes all seed and operator prerequisites in full, followed by a certified infinite Schur determinant crossing, exclusion of a shape-only kernel, and construction of analytic displacements and an actual outgoing perturbation. The full integer-interval source and its actual successful output are frozen. No external research-paper theorem is used. The initial degree0/3 seed was supplied in the authorized frozen seed2/results/degenerate_shell_seed.md; that snapshot remains unchanged.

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


# definition def:amplitude-phase-family

## statement

Keep the explicit annulus and spherical functions above. For a real parameter $v>0$ define the auxiliary field $f_0(r)+ivf_3(r)Y$. Its incident part, denoted $q_{0,v}$, is the finite regular part in its outgoing decomposition. For a complex unit number $\gamma$, use the seed $\gamma(f_0+ivf_3Y)$ and incident part $\gamma q_{0,v}$.

Use the real basis $\psi_\ell=\sqrt{2\ell+1}P_\ell(\mu)$ for probability measure $d\mu/2$, where $\mu=\omega\cdot d$. This changes every previous basis vector by the same constant, so the matrices $M,D_R,D_I,W$ are unchanged. Put
\[
\mathcal A_v=W\{D_I-\kappa v^2MD_IM+v(D_RM+\kappa MD_R)\}W.
\tag{20}
\]
For $p=e^{ix\cdot d}$ and $t=Tp$, define two real forcing sequences
\[
 f_v^0=W(\operatorname{Im}t+\kappa vM\operatorname{Re}t),\quad
 f_v^1=W(-\operatorname{Re}t+\kappa vM\operatorname{Im}t).
\tag{21}
\]
They and the operator's output have zero constant coordinate. For the operator this follows by the same resonance calculation as above; for the forcings it follows because $t$ has no degrees0 or3.

The normalized first-order equation for the seed multiplied by $\gamma=c+is$, $c^2+s^2=1$, is
\[
 \mathcal A_v z=c_a^{-1}(c f_v^0+s f_v^1),\qquad h_a=Wz.
\tag{22}
\]
Indeed the radial derivatives are $c_a\gamma(1+ivY)$ and $c_b\gamma(1-i\kappa vY)$. Expanding the imaginary part of their propagation identity gives(20)--(22), since $\gamma^{-1}=c-is$ and $T(\gamma q_{0,v})=0$.

# definition def:repair-blocks

## statement

Let $J=[58658/10000,58660/10000]$ and $v_r=58659/10000$. Split shape input at degree60 and output at degree63:
\[
 \mathcal A_v=\begin{pmatrix}A_v&B_v\\C_v&H_v\end{pmatrix}.
\]
Here $A_v$ is63 by60, with its first row zero. Write $F_v=[f_v^0,f_v^1]$, and use the same output split for it. Delete the zero constant row when defining the square62 by62 matrix
\[
 K_v=[A_v\mid -F_{v,\rm lo}]_{\text{rows }1,\ldots,62}.
\]
Write $\widetilde B_v$ for $B_v$ with its zero first row deleted and
$\widetilde C_v=[C_v\mid-F_{v,\rm hi}]$. These are precisely the blocks of the augmented operator
$(z,c,s)\mapsto\mathcal A_vz-cf_v^0-sf_v^1$ into the zero-mean output space.

# lemma lem:repair-finite-certificate

## statement

The following assertions hold throughout $J$. With
$Q=(A_{v_r}^tA_{v_r})^{-1}A_{v_r}^t$,
\[
 QA_{v_r}=I,\quad \|Q\|<2,\quad
 \|Q(A_v-A_{v_r})\|<1/10,\quad
 \|B_v\|<100,\quad\|C_v\|<10^{-20}.
\tag{23}
\]
At the two endpoints $v_-,v_+$, respectively,
\[
 \det K_{v_-}<0<\det K_{v_+},\qquad
 \|K_{v_-}^{-1}\|,\|K_{v_+}^{-1}\|<10^8.
\tag{24}
\]
Also $0<a<1$, $6<b<7$, $.1<\rho<.11$, $42<\kappa<43$,
\[
\tfrac12<u_{40}(a)/u_{39}(a)<1,\quad
\tfrac12<u_{40}(b)/u_{39}(b)<1,
\quad1<u_{40}(a)<1.01,\quad1<u_{40}(b)<2,
\tag{25}
\]
where $u_\ell(s)=-y_\ell(s)s^{\ell+1}/(2\ell-1)!!$. Finally
\[
 \epsilon_{40}=\frac{2\,7^{81}}{81!!79!!}<10^{-49},\quad
 F_{60}=\frac{2\sqrt{121}\,23^{60}}{121!!}<10^{-17}.
\tag{26}
\]

## proof

The full exact rational interval certificate is included below. It was actually run and all assertions passed. Its grid is $10^{-200}\mathbb Z$. Integer floor and ceiling round each elementary product or quotient outwards, and integer square root encloses square roots. No floats occur. Machin's formula bounds $\pi$ by180 alternating terms of each arctangent and the next-term errors. To justify the formula without a cited result, the tangent addition law gives $\tan(4\arctan(1/5))=120/119$; subtracting $\arctan(1/239)$ gives tangent1, and the angles lie in $(0,\pi/2)$, so the difference is $\pi/4$.

The sine and cosine of $a<1$ use100 terms and the next-term remainder; their values also apply at $b=a+2\pi$. The regular Bessel series has initial term $s^\ell/(2\ell+1)!!$ and ratio of successive terms $-s^2/[2m(2\ell+2m+1)]$. For $s<7$ its tail is decreasing before the100th term; the alternating next-term bound is therefore valid. Neumann functions are computed by the exact initial formulas and recurrence. The quotient $p_\ell$ is enclosed by real division, setting the exact resonant entries algebraically. The formula for the mismatch is
\[
 t_\ell=i^\ell\sqrt{2\ell+1}(-I_\ell y_\ell(a)-iI_\ell j_\ell(a)).
\]
Multiplication by $Y$ is evaluated as $(5X^3-3X)/2$, where $X$ has adjacent entry $(\ell+1)/\sqrt{(2\ell+1)(2\ell+3)}$.

Degrees0 through71 provide a margin beyond all entries needed: $B_v$ has only columns60 through68 and $C_v$ only rows63 through65. Products and forcing entries in these blocks are therefore exact finite-block evaluations of the infinite matrix. The interval $J$ is used as one interval variable for the uniform estimates. For the preconditioned difference, the code multiplies the fixed matrices by $Q$ first, then encloses the polynomial
\[
 Q(A_v-A_{v_r})=(v-v_r)\{Q A_R+(v+v_r)Q A_I\},
\]
where $A_R=W(D_RM+\kappa MD_R)W$ and $A_I=-\kappa WMD_IMW$ restricted to the low block. This avoids an unnecessarily large bound on the unpreconditioned difference.

Gauss-Jordan interval elimination uses only pivots whose intervals exclude zero. It proves invertibility of $A_{v_r}^tA_{v_r}$ and each endpoint $K_v$, while tracking determinant sign by pivot signs and row swaps. The exact input matrix is enclosed at every step, including dependent interval expressions. Frobenius norm enclosures bound operator norms. The actual output gives upper bounds1.389 for $\|Q\|$, .001905 for the preconditioned difference,31.628 for $\|B_v\|$, $2\cdot10^{-96}$ for $\|C_v\|$, and endpoint inverse bounds8100 and9352. These are well inside(23)--(24). Every asserted inequality is an exact comparison of integers on the grid; no decimal approximation is used as a sign certificate.

# lemma lem:uniform-repair-tail

## statement

For every $v\in J$ and every split at input degree $N\geq40$ and output degree $N+3$, the shifted high block $H_{v,N}$ is invertible with norm of its inverse less than $1/100$. At $N=60$,
\[
 \|\widetilde C_v\|<10^{-10}.
\tag{27}
\]
For all $N\geq40$, the backward block and a unit phase forcing obey
\[
 \|C_{v,N}\|<10^8\epsilon_N,\qquad
 \|(c f_v^0+s f_v^1)_{\ell\geq N+3}\|<20000F_N
 \quad(c^2+s^2=1),
\tag{28}
\]
where $\epsilon_N=2\,7^{2N+1}/((2N+1)!!(2N-1)!!)$ and
$F_N=2\sqrt{2N+1}\,23^N/(2N+1)!!$.

## proof

The recurrence for $\theta_\ell=u_\ell/u_{\ell-1}$ is
\[
 \theta_{\ell+1}=1-\frac{s^2}{(2\ell+1)(2\ell-1)\theta_\ell}.
\]
The base ratios(25) and $s<7$ inductively keep all subsequent ratios between $1/2$ and1. Hence $u_\ell(s)$ decreases and remains positive. Its limit is1 by the large-degree Hankel formula proved earlier. Thus $1\leq u_\ell(a)<1.01$ and $1\leq u_\ell(b)<2$ for $\ell\geq40$.

For those degrees the alternating regular Bessel series decreases from its first term, so
$0<j_\ell(s)\leq s^\ell/(2\ell+1)!!$. With
$v_\ell(s)=j_\ell(s)s^{\ell+1}/(2\ell-1)!!$, we have $0<v_\ell(s)<\epsilon_\ell$. Also
$\epsilon_{\ell+1}/\epsilon_\ell=49/((2\ell+3)(2\ell+1))<1$.
Writing the normalized Hankel ratio as
$(v_\ell(b)-iu_\ell(b))/(v_\ell(a)-iu_\ell(a))$ yields
\[
 .98<R_\ell/\rho^{\ell+1}<2.1,\qquad
 |I_\ell|/\rho^{\ell+1}<4\epsilon_\ell.
\tag{29}
\]
The lower real bound follows from $1/(1.01^2+10^{-98})>.98$, the upper from $2.02+10^{-98}<2.1$, and the imaginary bound from $(1.01+2)\epsilon_\ell$.

For high indices, the adjacent entries $x_j$ of $X$ satisfy $1/2<x_j<.501$ and $x_j^2<.251$. Consequently the offset-three entries of $M$ lie between $5/16$ and $1/3$, and the offset-one entries between0 and $1/5$. The formulas are $(5/2)x_jx_{j+1}x_{j+2}$ and $x_j[(5/2)(x_{j-1}^2+x_j^2+x_{j+1}^2)-3/2]$.

The real main diagonal of $H_{v,N}$ is greater than $38v$. Its three other real band bounds are respectively $3v,7v,v$: use(29), $\rho^{-1/2}<4$, $\rho^{1/2}<1/3$ in
\[
\frac{2.1v}{3}(4+43/243),\quad
\frac{2.1v}{5}(1/27+43/3),\quad
\frac{2.1v}{5}(1/3+43/27).
\]
Since $5<v<7$, the main diagonal is greater than190 and the other real bands have total norm less than77.

Each imaginary matrix entry is a sum of at most four terms involving an intermediate degree $j\geq N$, with weight factor
$\rho^{1+j-(\ell+m)/2}\leq\rho^{-2}<100$. Multiplication by $\kappa v^2$ is less than $43\cdot49$. By(29), each such entry is bounded by $4\cdot10^6\epsilon_N$; the direct $D_I$ term satisfies the same bound. There are at most seven bands. Their total norm is less than1 by(26). Splitting off the real main diagonal, a Neumann series gives
$\|H_{v,N}^{-1}\|<1/(190-77-1)=1/112<1/100$.
The backward block $C_{v,N}$ has at most three rows and three columns, because only imaginary bandwidth-six terms can connect low input to output at least $N+3$. Its Frobenius norm is bounded by $10^8\epsilon_N$, proving its part of(28).

The weighted complex mismatch satisfies
$\rho^{-\ell/2}|t_\ell|\leq F_\ell$ for $\ell\geq40$: use the Bessel bound, $b/\sqrt\rho<23$, and $|p_\ell|<3\rho^{\ell+1}$. The propagated inner regular term is smaller than the first-term bound for the outer regular term by a factor at most $3\rho^{2\ell+1}<1$.
Furthermore $F_{\ell+1}/F_\ell=23/\sqrt{(2\ell+1)(2\ell+3)}<1/3$, so its tail norm is less than $2F_N$.
On the relevant high entries, $WMW^{-1}$ has norm less than
$2(1/3)32+2(1/5)4<23$.
A unit phase only rotates the complex mismatch and leaves its magnitude unchanged. Thus its forcing tail norm is less than
$2(1+43\cdot7\cdot23)F_N<20000F_N$, proving(28).
At $N=60$ the two forcing columns each have norm less than $2\cdot10^{-13}$ by(26). Together with(23), their concatenation with $C_v$ has norm less than $10^{-10}$, which proves(27).

# lemma lem:shape-injectivity-and-crossing

## statement

For every $v\in J$, $\mathcal A_v$ has trivial kernel. For at least one $v_*\in\operatorname{int}J$ there is a real $z\in\ell^2$ and a unit pair $(c,s)$ satisfying
\[
 \mathcal A_{v_*}z=c f_{v_*}^0+s f_{v_*}^1.
\tag{30}
\]

## proof

For a shape kernel vector, its high equation gives
$\|z_{\rm hi}\|<10^{-2}\|C_v\|\|z_{\rm lo}\|$.
Apply $Q$ to the low equation and use $QA_{v_r}=I$. Then(23) implies
\[
\|z_{\rm lo}\|\leq
\big(1/10+2\cdot100\cdot10^{-2}\cdot10^{-20}\big)\|z_{\rm lo}\|.
\]
The coefficient is less than1, so both components vanish.

For the augmented equation eliminate the high input using $H_v^{-1}$. Its finite Schur matrix is
\[
 S_v=K_v-\widetilde B_v H_v^{-1}\widetilde C_v.
\]
It is a real62 by62 matrix continuous in $v$: the operator and forcing coefficients are polynomial in $v$ in bounded-operator and $\ell^2$ norms, and the uniformly invertible $H_v$ has continuous inverse. At each endpoint the Schur correction has norm less than $100\cdot10^{-2}\cdot10^{-10}=10^{-10}$. Its product with $K_v^{-1}$ has norm less than $10^{-2}$ by(24). The matrices $K_v-t\widetilde B_vH_v^{-1}\widetilde C_v$, $0\leq t\leq1$, are therefore invertible there, and their real determinant sign stays equal to that of $K_v$.

Thus $\det S_{v_-}<0<\det S_{v_+}$. The intermediate value theorem gives an interior $v_*$ with a nonzero kernel vector $(z_{\rm lo},c,s)$. Lifting with $H_{v_*}^{-1}$ gives a true infinite augmented kernel. If $c=s=0$, shape injectivity would force this vector to vanish. Hence $(c,s)\ne(0,0)$, and dividing all its components by $\sqrt{c^2+s^2}$ gives(30). This uses the determinant of the full Schur matrix; no sign is inferred through a pole of an arbitrarily selected minor.

# lemma lem:smooth-realization-of-linearized-data

## statement

A solution of(30) gives real analytic radial displacements on both spheres and an outgoing Helmholtz field perturbation satisfying the full first-order Dirichlet equations for the seed with $v=v_*$ and $\gamma=c+is$, with incident derivative $p-\gamma q_{0,v_*}$.

## proof

For every split $N\geq40$, apply(28) and the uniform inverse bound to the same solution. It gives
\[
 \|z_{\ell\geq N}\|
 <200F_N+10^6\epsilon_N\|z\|.
\tag{31}
\]
Both sequences on the right decrease faster than every exponential: their consecutive ratios tend to zero. Consequently $z_\ell$ has that decay. Put
$h_{a,\ell}=c_a^{-1}\rho^{-\ell/2}z_\ell$.
These coefficients still decrease faster than every exponential. Legendre polynomials grow at most exponentially in degree on each compact set of the complex $\mu$ plane, as follows for instance by induction from their three-term recurrence with polynomial coefficient $\mu$. Therefore $h_a=\sum h_{a,\ell}\psi_\ell$ is entire in $\mu$ and real for real $\mu$; in particular it defines a real analytic function on the sphere.

Set $q=p-\gamma q_{0,v_*}$ and prescribe inner outgoing trace
$w_a=-q_a-g_a h_a$, $g_a=c_a\gamma(1+iv_*Y)$. Its coefficients $b_\ell$ again decrease faster than every exponential. Define
\[
 w(r,\omega)=\sum_{\ell=0}^{\infty}
 b_\ell\frac{h_\ell(r)}{h_\ell(a)}\psi_\ell(\omega).
\tag{32}
\]
This series has the stated trace, solves Helmholtz and is outgoing. Here are estimates verifying these facts, rather than assuming convergence from a formal series. The finite Hankel polynomial in the preceding large-degree lemma has positive coefficient magnitudes after extracting its phase. For $r\geq a$ and $\ell\geq40$, $|h_\ell(a)|\geq(2\ell-1)!!a^{-\ell-1}$ by $u_\ell(a)\geq1$. Reversing the finite polynomial, whose normalized coefficients $\alpha_{\ell j}$ lie in $[0,1]$, gives
\[
 \left|r\frac{h_\ell(r)}{h_\ell(a)}\right|\leq a e^a,\quad
 \left|r(\partial_r-i)\frac{h_\ell(r)}{h_\ell(a)}\right|
 \leq\frac{a e^a(\ell+1)}r.
\]
The second estimate follows by differentiating $e^{ir}r^{-m-1}$ term by term, introducing at most $m+1\leq\ell+1$.
The finitely many smaller degrees satisfy corresponding finite bounds. Angular and higher radial derivatives on compact annuli introduce at most fixed polynomial factors in degree, or fixed exponential factors, still dominated by the decay of $b_\ell$. Thus termwise differentiation and smooth convergence are justified. The second displayed estimate, summed against $|b_\ell|\sqrt{2\ell+1}$, proves the Sommerfeld condition uniformly in direction. Formula(32) is consequently an actual outgoing perturbation, not a finite-mode approximation.

Its outer trace is exactly $\mathcal P w_a$. Equation(30), scaled by $c_a^{-1}$, is precisely(22), so
$Z=q_b+\mathcal P w_a$ is a real multiple of
$g_b=c_b\gamma(1-i\kappa v_*Y)$ pointwise. This derivative is nonzero for real $\mu$. Set $h_b=-Z/g_b$. It is real and real analytic: its numerator is analytic by the same coefficient estimates, while the nonvanishing denominator has an analytic reciprocal near the compact real interval. Then
$q_a+w_a+g_a h_a=0$ and $q_b+w_b+g_b h_b=0$ hold exactly.
The displacements cannot both be zero. Otherwise the first trace would determine $w_a=-q_a$, and the second would imply $Tp=0$, contrary to its nonzero degree-one coefficient and the exact resonance classification.

# Exact interval certificate source

The entire source below was run successfully using only installed Python and integer arithmetic. Its actual output, frozen source and hashes accompany this candidate. The grid is finer than in the earlier negative range test to control interval elimination of the larger augmented matrix.

```python
"""Fixed-incidence annular range test. Exact fixed-grid rational interval arithmetic.
This is a focused mathematical computation, using only Python's standard library.
Every interval endpoint is an integer divided by 10**200. No floats enter proofs.
The analytic infinite-tail estimates are supplied separately in the proof.
"""
import json, math, hashlib
from pathlib import Path
SCALE=10**200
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
            return sign+str(t//SCALE)+'.'+str(t%SCALE).zfill(200)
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
def inverse(A,with_sign=False):
    n=len(A);sgn=1;v=[row[:]+[I(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
    for p in range(n):
        q=max(range(p,n),key=lambda i:v[i][p].lower_abs())
        assert v[q][p].lower_abs()>0, ('pivot',p,[(i,v[i][p].bounds()) for i in range(p,min(p+2,n))])
        v[p],v[q]=v[q],v[p]
        if p!=q:sgn=-sgn
        pivot=v[p][p]
        sgn*=1 if pivot.lo>0 else -1
        v[p]=[x/pivot for x in v[p]]
        for i in range(n):
            if i==p:continue
            x=v[i][p]
            v[i]=[v[i][j]-x*v[p][j] for j in range(2*n)]
    return ([row[n:] for row in v],sgn) if with_sign else [row[n:] for row in v]

def norm_frob(A):
    # Upper bound by Frobenius norm, valid for every enclosed real matrix.
    return I(0,math.isqrt(sum(x.mag()**2 for row in A for x in row))+1,True)

def assert_lt(x,integer):assert x.hi<integer*SCALE,(x.bounds(),integer)

N=60;n=N+12
sa,ca=sincos(a);ya=ys(n,a,sa,ca);yb=ys(n,b,sa,ca)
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
MIM=matmul([[M[i][j]*J[j] for j in range(n)] for i in range(n)],M)
w=[(sr**l).inv() for l in range(n)]
AR=[[(R[i]+kap*R[j])*M[i][j]*w[i]*w[j] for j in range(n)] for i in range(n)]
AI=[[-kap*MIM[i][j]*w[i]*w[j] for j in range(n)] for i in range(n)]
AD=[J[i]*w[i]*w[i] for i in range(n)]
tr=[];ti=[]
for l in range(n):
 c=I(2*l+1).sqrt();re=-J[l]*ya[l]*c;im=-J[l]*ja[l]*c
 for _ in range(l%4):re,im=-im,re
 tr.append(re);ti.append(im)
Mtr=[sum((M[i][j]*tr[j] for j in range(n)),I(0)) for i in range(n)]
Mti=[sum((M[i][j]*ti[j] for j in range(n)),I(0)) for i in range(n)]
def build(v):
 AA=[[(AD[i] if i==j else I(0))+v*AR[i][j]+v*v*AI[i][j] for j in range(N+9)] for i in range(N+6)]
 AA[0]=[I(0) for _ in range(N+9)]
 F=[[(ti[i]+kap*v*Mtr[i])*w[i],(-tr[i]+kap*v*Mti[i])*w[i]] for i in range(N+3)]
 F[0]=[I(0),I(0)]
 return AA,F
vlo=I(58658)/10000;vhi=I(58660)/10000;vref=(vlo+vhi)/2;vbox=I(vlo.lo,vhi.hi,True)
Abox,Fbox=build(vbox);Aref,Fref=build(vref)
Aref=[row[:N] for row in Aref[:N+3]]
At=transpose(Aref);Q=matmul(inverse(matmul(At,Aref)),At)
Qnorm=norm_frob(Q);assert_lt(Qnorm,2)
D=[[(vbox-vref)*(AR[i][j]+(vbox+vref)*AI[i][j]) for j in range(N)] for i in range(N+3)]
D[0]=[I(0) for _ in range(N)]
Dnorm=norm_frob(D)
QR=matmul(Q,[row[:N] for row in AR[:N+3]])
QI=matmul(Q,[row[:N] for row in AI[:N+3]])
QD=[[(vbox-vref)*(QR[i][j]+(vbox+vref)*QI[i][j]) for j in range(N)] for i in range(N)]
QDnorm=norm_frob(QD)
assert QDnorm.hi<SCALE//10,QDnorm.bounds()
Bnorm=norm_frob([row[N:N+9] for row in Abox[:N+3]])
Cnorm=norm_frob([row[:N] for row in Abox[N+3:N+6]])
assert_lt(Bnorm,100);assert Cnorm.hi<SCALE//(10**20)
endpoints=[]
for label,v in [('left',vlo),('right',vhi)]:
 AA,F=build(v)
 K=[AA[i][:N]+[-F[i][0],-F[i][1]] for i in range(1,N+3)]
 Ki,sg=inverse(K,True);Kinorm=norm_frob(Ki)
 assert_lt(Kinorm,10**8)
 endpoints.append({'label':label,'v':v.bounds(),'finite_augmented_determinant_sign':sg,'inverse_frobenius_upper':Kinorm.bounds()})
assert endpoints[0]['finite_augmented_determinant_sign']*endpoints[1]['finite_augmented_determinant_sign']==-1
F60=I(2)*I(121).sqrt()*23**60/product_odd(121)
assert F60.hi<SCALE//(10**17)
base={}
for label,x,y in [('a',a,ya),('b',b,yb)]:
 u39=-y[39]*x**40/product_odd(77);u40=-y[40]*x**41/product_odd(79);ratio=u40/u39
 assert ratio.lo>SCALE//2 and ratio.hi<SCALE and u40.lo>SCALE
 assert u40.hi<(101*SCALE//100 if label=='a' else 2*SCALE)
 base[label]={'u39':u39.bounds(),'u40':u40.bounds(),'ratio':ratio.bounds()}
e40=I(2)*7**81/(product_odd(81)*product_odd(79))
assert e40.hi<SCALE//(10**49)
result={'scale':str(SCALE),'normalized_neumann_base':base,'epsilon40':e40.bounds(),'status':'EXACT_RATIONAL_INTERVAL_COMPUTATION_PASSED','scope':'Endpoint augmented finite determinant signs and inverse bounds; uniform low-shape injectivity estimates. The infinite Schur and regularity arguments must still be supplied.','degree_cutoff':N,'parameter_interval':[vlo.bounds(),vhi.bounds()],'Q_reference_frobenius_upper':Qnorm.bounds(),'A_difference_frobenius_upper':Dnorm.bounds(),'Q_A_difference_frobenius_upper':QDnorm.bounds(),'B_frobenius_upper':Bnorm.bounds(),'C_frobenius_upper':Cnorm.bounds(),'F60':F60.bounds(),'endpoints':endpoints,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
```

# theorem thm:amplitude-phase-restores-plane-linearization

## statement

Fix the original $k>0$ and $d\in S^2$. With the explicit constants $a,b$ and radial functions $f_0,f_3$ defined above, there exist
\[
 5.8658<v_*<5.8660,\qquad \gamma\in\mathbb C,\quad|\gamma|=1,
\]
such that the auxiliary seed
\[
 U_0(x)=\gamma\big(f_0(k|x|)+iv_* f_3(k|x|)P_3(\widehat x\cdot d)\big)
\]
vanishes on both spheres of radii $a/k,b/k$ and has a finite entire incident part $q_0$ plus an outgoing remainder. For the exact incident derivative
$q(x)=e^{ikx\cdot d}-q_0(x)$, there exist real analytic radial boundary displacements $h_a,h_b$, not both zero, and an actual outgoing Helmholtz perturbation $w$ satisfying both first-order Dirichlet equations
\[
 (q+w)|_{r=a/k}+h_a\partial_rU_0|_{r=a/k}=0,\qquad
 (q+w)|_{r=b/k}+h_b\partial_rU_0|_{r=b/k}=0.
\]
The displacements are axisymmetric about $d$.

This is exact linear compatibility at a modified auxiliary seed. It is not an integrated deformation, equality of actual far fields for distinct obstacles under the pure plane, or either terminal alternative A or B. Nonlinear solvability and continuation to pure coefficient-one plane incidence remain unresolved.

## proof

The exact seed and its finite incident/outgoing decomposition were established before any subsequent use. At wavenumber1, the determinant crossing and injectivity lemma gives $v_*$ and a unit phase pair. Taking $\gamma=c+is$, the smooth-realization lemma supplies the stated analytic displacements and outgoing field for $p-\gamma q_{0,v_*}$. All statements are exact consequences of the full infinite operator and the certified finite inequalities, not of the exploratory numerical root.

For the prescribed $k$, put $y=kx$. The incident plane becomes exactly $e^{iy\cdot d}$ with coefficient one. Pull the unit-wavenumber field back by this positive dilation, and divide its radial displacements by $k$. The radial derivatives acquire the compensating factor $k$, so both displayed equations transform exactly. The radiation condition is preserved, since $\partial_{r_x}=k\partial_{r_y}$. The spheres remain analytic with connected exteriors. No nonlinear obstacle pair or equality of their actual pure-plane far fields is inferred from these first-order equations.


# Scope of the transversality extension

The full positive linear-repair proof above is included as a dependency, with its complete exact certificate. This extension proves that its amplitude/phase compatibility zero is transverse. It does not claim nonlinear integration of the physical shape equation or terminal nonuniqueness.

# definition def:fixed-compatibility-chart

## statement

Use all notation of the amplitude/phase proof, with split at60, output split at63, reference amplitude $v_r=5.8659$, and $Q=(A_{v_r}^tA_{v_r})^{-1}A_{v_r}^t$. Let
\[
 P=I-A_{v_r}Q,\quad V_v=QA_v,\quad Z_v=V_v^{-1}QF_{v,\rm lo}.
\]
Here $P$ is an orthogonal projection on the63-dimensional low output space. Put $E_0x=(x_1,x_2)$, selecting global degree coordinates1 and2. Define the finite compatibility matrix
\[
 R_v=E_0(F_{v,\rm lo}-A_vZ_v).
\]
For the true infinite Schur problem, define
\[
 E_A=B_vH_v^{-1}C_v,\quad E_F=B_vH_v^{-1}F_{v,\rm hi},\quad
 \widehat A_v=A_v-E_A,\quad\widehat F_v=F_{v,\rm lo}-E_F,
\]
\[
 \widehat V_v=Q\widehat A_v,\quad
 \widehat Z_v=\widehat V_v^{-1}Q\widehat F_v,\quad
 \widehat R_v=E_0(\widehat F_v-\widehat A_v\widehat Z_v).
\tag{33}
\]
All shapes and forcing matrices are real; the two forcing columns encode the two real plane phases.

# lemma lem:finite-transverse-enclosures

## statement

For every $v\in J=[5.8658,5.8660]$, the finite chart is well defined and obeys
\[
\|A_v\|,\|A'_v\|,\|Z_v\|_F,\|Z'_v\|_F,\|R_v\|_F,\|R'_v\|_F<10^6,
\quad\|V'_v\|<100.
\tag{34}
\]
The two rows $E_0P$ are linearly independent. At least one fixed matrix entry of $R_v$ has absolute value greater than100 throughout $J$, and
\[
 \frac{d}{dv}\det R_v>3\cdot10^{10}.
\tag{35}
\]

## proof

Invertibility of $V_v$ follows already from $\|Q(A_v-A_{v_r})\|<1/10$, giving $\|V_v^{-1}\|<2$. The standalone rational interval computation included below certifies all other assertions at once on the full interval $J$. It uses the same exact grid $10^{-200}\mathbb Z$, elementary enclosures, and spherical matrix construction as in the preceding positive-repair certificate. In particular it evaluates exact infinite-operator finite blocks, with the same margin through degree71.

For clarity, the derivative formulas audited by the code are as follows. Write $A_v=A_D+v A_R+v^2 A_I$ and $\delta=v-v_r$. Then
\[
 V_v=I+\delta\{QA_R+(v+v_r)QA_I\},\quad V'_v=QA_R+2vQA_I,
\]
\[
 Z'_v=V_v^{-1}(QF'_v-V'_vZ_v).
\]
Since $Q(F_v-A_vZ_v)=0$, the residual can be computed without unnecessary cancellation as
\[
 R_v=E_0P F_v-\delta E_0P\{A_R+(v+v_r)A_I\}Z_v,
\]
\[
 R'_v=E_0P F'_v-E_0P\{A_R+2v A_I\}Z_v
 -\delta E_0P\{A_R+(v+v_r)A_I\}Z'_v.
\]
The code uses these exact identities, interval matrix products and interval inversion with all pivots excluding zero. It verifies(34), the positive Gram determinant of the two rows $E_0P$, a common nonzero entry bound, and(35) by integer comparisons. The actual output puts the Gram determinant above.000017, $\|A_v\|$ below492950, $\|A'_v\|$ below168050, $\|V'_v\|$ below19.044, and the determinant derivative between34877325987 and34920076261. These printed decimal brackets are merely convenient weaker descriptions of the complete rational endpoints; the assertions themselves do not use floating point.

# lemma lem:differentiated-schur-tail

## statement

Throughout $J$ the tail errors in(33) satisfy
\[
 \|E_A\|<10^{-20},\quad\|E'_A\|<4\cdot10^{-20},\quad
 \|E_F\|_F<10^{-10},\quad\|E'_F\|_F<4\cdot10^{-10}.
\tag{36}
\]

## proof

The preceding tail proof gives $\|H_v^{-1}\|<.01$. Its real part is $v$ times a fixed band operator. On the main band, the derivative has bound
$(2.1/3)(1/243+43\cdot4)<121$; the three other bands have total bound11. The imaginary derivative is $2v$ times the extremely small $-\kappa WMD_IMW$ tail, and has norm less than1 by the same normalized Neumann estimate. Thus $\|H'_v\|<200$ and
\[
 (H_v^{-1})'=-H_v^{-1}H'_vH_v^{-1},\qquad
 \|(H_v^{-1})'\|<.02.
\]
All these derivatives exist in bounded-operator norm because the coefficient dependence is polynomial in $v$.

The high-input/low-output block $B_v$ contains no real offset-three main band: an entry with column degree $m=\ell-3\geq60$ would have row degree $\ell\geq63$, outside this block. The other real bands give $\|B'_v\|<11$; the imaginary part contributes less than1. All indices involved are at least54, so the high-degree bounds apply. Therefore $\|B_v\|,\|B'_v\|<100$.
The backward block is exactly a fixed imaginary block times $v^2$, so $C'_v=(2/v)C_v$. By the preceding uniform certificate, both $\|C_v\|$ and $\|C'_v\|$ are less than $10^{-20}$.

At degree60 the forcing matrix has Frobenius norm less than $10^{-10}$ by the preceding tail lemma. Differentiating its two columns removes the unchanged mismatch term and leaves $\kappa M$ times that mismatch. The same estimate gives column norm less than $2\kappa\cdot23 F_{60}<2\cdot10^{-14}$. In particular $\|F'_{v,\rm hi}\|_F<10^{-10}$.

Differentiate the two triple products defining $E_A,E_F$. For either one, the three norm products have coefficient bounds
$100\cdot.01$, $100\cdot.02$, $100\cdot.01$, whose sum is4. Applying the respective final-factor bounds proves(36).

# lemma lem:chart-is-exact-and-transverse

## statement

For $v\in J$ and a phase vector $e\in\mathbb R^2$, the exact infinite equation
$\mathcal A_vz=F_ve$ has a solution if and only if $\widehat R_ve=0$.
Moreover
\[
 \|\widehat R_v-R_v\|_F<.001,\quad
 \|\widehat R'_v-R'_v\|_F<1,
\quad \frac{d}{dv}\det\widehat R_v>0.
\tag{37}
\]

## proof

Since $\|V_v-I\|<.1$ and $\|QE_A\|<2\cdot10^{-20}$, both inverse norms $\|V_v^{-1}\|,\|\widehat V_v^{-1}\|$ are less than2. Thus the chart is well defined. Eliminating the high variables reduces the infinite equation to
$\widehat A_v z_{\rm lo}=\widehat F_ve$. Applying $Q$ determines
$z_{\rm lo}=\widehat Z_ve$.
The residual is in $\ker Q$ and has zero constant coordinate. This space has dimension two: $Q$ has rank60, $\ker Q$ is the three-dimensional range of $P$, and it contains $e_0$ orthogonal to the mean-zero part. The independent rows $E_0P$, each orthogonal to $e_0$, give independent linear functionals on that two-dimensional part. They determine it. Consequently its degree1 and degree2 coordinates vanish if and only if the entire residual does. This proves the exact equivalence.

For the quantitative comparison, put $\Delta Z=\widehat Z_v-Z_v$. The defining equations imply
\[
 \widehat V_v\Delta Z=QE_AZ_v-QE_F.
\]
By(34),(36), $\|\Delta Z\|_F<5\cdot10^{-10}$ and
$\|\widehat Z_v\|_F<2\cdot10^6$.
Differentiating and comparing the two defining equations gives
\[
 \widehat V_v(\widehat Z'_v-Z'_v)
 =QE_A Z'_v-QE'_F-V'_v\Delta Z+QE'_A\widehat Z_v.
\]
The four terms are bounded using $\|Q\|<2$, $\|V'_v\|<100$ and the preceding estimates; after multiplication by $\|\widehat V_v^{-1}\|<2$ their sum is less than $2\cdot10^{-7}$. Also $\|\widehat Z'_v\|_F<2\cdot10^6$.

Before applying the coordinate contraction $E_0$, the residual difference is
\[
 -E_F-A_v\Delta Z+E_A\widehat Z_v.
\]
Its Frobenius norm is less than.001. Its derivative is
\[
 -E'_F-A'_v\Delta Z-A_v(\widehat Z'_v-Z'_v)
 +E'_A\widehat Z_v+E_A\widehat Z'_v,
\]
whose norm is less than1. This proves the first two bounds in(37).

The derivative of a2 by2 determinant is a signed sum of four products, each involving one entry of the matrix and one entry of its derivative. All finite entries and derivative entries have magnitude less than $10^6$ by(34). Replacing them by perturbed entries whose errors are less than.001 and1 respectively changes each product by less than $10^6+1000+.001$. Hence the determinant derivative changes by less than $10^7$. Equation(35) then yields
$(\det\widehat R_v)'>3\cdot10^{10}-10^7>0$.

# Exact finite transversality certificate source

This complete standalone source was actually executed successfully. The earlier complete positive-repair certificate is also included above; none of the code blocks needs an unprovided package. The source and actual output are frozen with the candidate.

```python
"""Fixed-incidence annular range test. Exact fixed-grid rational interval arithmetic.
This is a focused mathematical computation, using only Python's standard library.
Every interval endpoint is an integer divided by 10**200. No floats enter proofs.
The analytic infinite-tail estimates are supplied separately in the proof.
"""
import json, math, hashlib
from pathlib import Path
SCALE=10**200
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
            return sign+str(t//SCALE)+'.'+str(t%SCALE).zfill(200)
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
def inverse(A,with_sign=False):
    n=len(A);sgn=1;v=[row[:]+[I(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
    for p in range(n):
        q=max(range(p,n),key=lambda i:v[i][p].lower_abs())
        assert v[q][p].lower_abs()>0, ('pivot',p,[(i,v[i][p].bounds()) for i in range(p,min(p+2,n))])
        v[p],v[q]=v[q],v[p]
        if p!=q:sgn=-sgn
        pivot=v[p][p]
        sgn*=1 if pivot.lo>0 else -1
        v[p]=[x/pivot for x in v[p]]
        for i in range(n):
            if i==p:continue
            x=v[i][p]
            v[i]=[v[i][j]-x*v[p][j] for j in range(2*n)]
    return ([row[n:] for row in v],sgn) if with_sign else [row[n:] for row in v]

def norm_frob(A):
    # Upper bound by Frobenius norm, valid for every enclosed real matrix.
    return I(0,math.isqrt(sum(x.mag()**2 for row in A for x in row))+1,True)

def assert_lt(x,integer):assert x.hi<integer*SCALE,(x.bounds(),integer)

N=60;n=N+12
sa,ca=sincos(a);ya=ys(n,a,sa,ca);yb=ys(n,b,sa,ca)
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
MIM=matmul([[M[i][j]*J[j] for j in range(n)] for i in range(n)],M)
w=[(sr**l).inv() for l in range(n)]
AR=[[(R[i]+kap*R[j])*M[i][j]*w[i]*w[j] for j in range(n)] for i in range(n)]
AI=[[-kap*MIM[i][j]*w[i]*w[j] for j in range(n)] for i in range(n)]
AD=[J[i]*w[i]*w[i] for i in range(n)]
tr=[];ti=[]
for l in range(n):
 c=I(2*l+1).sqrt();re=-J[l]*ya[l]*c;im=-J[l]*ja[l]*c
 for _ in range(l%4):re,im=-im,re
 tr.append(re);ti.append(im)
Mtr=[sum((M[i][j]*tr[j] for j in range(n)),I(0)) for i in range(n)]
Mti=[sum((M[i][j]*ti[j] for j in range(n)),I(0)) for i in range(n)]
def build(v):
 AA=[[(AD[i] if i==j else I(0))+v*AR[i][j]+v*v*AI[i][j] for j in range(N+9)] for i in range(N+6)]
 AA[0]=[I(0) for _ in range(N+9)]
 F=[[(ti[i]+kap*v*Mtr[i])*w[i],(-tr[i]+kap*v*Mti[i])*w[i]] for i in range(N+3)]
 F[0]=[I(0),I(0)]
 return AA,F
vlo=I(58658)/10000;vhi=I(58660)/10000;vref=(vlo+vhi)/2;vbox=I(vlo.lo,vhi.hi,True)
Abox,Fbox=build(vbox);Aref,Fref=build(vref)
Aref=[row[:N] for row in Aref[:N+3]]
At=transpose(Aref);Q=matmul(inverse(matmul(At,Aref)),At)
Qnorm=norm_frob(Q);assert_lt(Qnorm,2)
D=[[(vbox-vref)*(AR[i][j]+(vbox+vref)*AI[i][j]) for j in range(N)] for i in range(N+3)]
D[0]=[I(0) for _ in range(N)]
Dnorm=norm_frob(D)
QR=matmul(Q,[row[:N] for row in AR[:N+3]])
QI=matmul(Q,[row[:N] for row in AI[:N+3]])
QD=[[(vbox-vref)*(QR[i][j]+(vbox+vref)*QI[i][j]) for j in range(N)] for i in range(N)]
QDnorm=norm_frob(QD)
assert QDnorm.hi<SCALE//10,QDnorm.bounds()
Bnorm=norm_frob([row[N:N+9] for row in Abox[:N+3]])
Cnorm=norm_frob([row[:N] for row in Abox[N+3:N+6]])
assert_lt(Bnorm,100);assert Cnorm.hi<SCALE//(10**20)
# Fixed left-inverse chart. Every formula below is an exact finite matrix identity.
delta=vbox-vref
V=[[I(int(i==j))+delta*(QR[i][j]+(vbox+vref)*QI[i][j]) for j in range(N)] for i in range(N)]
Vi=inverse(V)
Vp=[[QR[i][j]+2*vbox*QI[i][j] for j in range(N)] for i in range(N)]
Fp=[[kap*Mtr[i]*w[i],kap*Mti[i]*w[i]] for i in range(N+3)];Fp[0]=[I(0),I(0)]
QFref=matmul(Q,Fref);QFp=matmul(Q,Fp)
QF=[[QFref[i][j]+delta*QFp[i][j] for j in range(2)] for i in range(N)]
Z=matmul(Vi,QF);VpZ=matmul(Vp,Z)
Zp=matmul(Vi,[[QFp[i][j]-VpZ[i][j] for j in range(2)] for i in range(N)])
Pr=[[I(int(i==j))-sum((Aref[i][k]*Q[k][j] for k in range(N)),I(0)) for j in range(N+3)] for i in [1,2]]
PG=matmul(Pr,transpose(Pr));PGdet=PG[0][0]*PG[1][1]-PG[0][1]*PG[1][0]
assert PGdet.lo>0,PGdet.bounds()
PFref=matmul(Pr,Fref);PFp=matmul(Pr,Fp)
PAR=matmul(Pr,[row[:N] for row in AR[:N+3]])
PAI=matmul(Pr,[row[:N] for row in AI[:N+3]])
PD=[[PAR[i][j]+(vbox+vref)*PAI[i][j] for j in range(N)] for i in range(2)]
PDp=[[PAR[i][j]+2*vbox*PAI[i][j] for j in range(N)] for i in range(2)]
PDZ=matmul(PD,Z);PDpZ=matmul(PDp,Z);PDZp=matmul(PD,Zp)
RR=[[PFref[i][j]+delta*PFp[i][j]-delta*PDZ[i][j] for j in range(2)] for i in range(2)]
RRp=[[PFp[i][j]-PDpZ[i][j]-delta*PDZp[i][j] for j in range(2)] for i in range(2)]
detp=RRp[0][0]*RR[1][1]+RR[0][0]*RRp[1][1]-RRp[0][1]*RR[1][0]-RR[0][1]*RRp[1][0]
assert detp.lower_abs()>0,detp.bounds()
entrylower=max(x.lower_abs() for row in RR for x in row)
assert entrylower>100*SCALE
Anorm=norm_frob([row[:N] for row in Abox[:N+3]])
Apnorm=norm_frob([[AR[i][j]+2*vbox*AI[i][j] for j in range(N)] for i in range(N+3)])
Vpnorm=norm_frob(Vp);Rnorm=norm_frob(RR);Rpnorm=norm_frob(RRp)
assert_lt(Anorm,10**6);assert_lt(Apnorm,10**6);assert_lt(Vpnorm,100)
assert_lt(norm_frob(Z),10**6);assert_lt(norm_frob(Zp),10**6)
assert_lt(Rnorm,10**6);assert_lt(Rpnorm,10**6)
assert detp.lo>3*10**10*SCALE
result={'A_norm_upper':Anorm.bounds(),'A_derivative_norm_upper':Apnorm.bounds(),'V_derivative_norm_upper':Vpnorm.bounds(),'R_norm_upper':Rnorm.bounds(),'R_derivative_norm_upper':Rpnorm.bounds(),'status':'EXACT_FINITE_RATIONAL_INTERVAL_COMPUTATION_PASSED','scope':'Finite reference-left-inverse compatibility chart has nonzero determinant derivative over the whole amplitude interval. The infinite Schur correction and its derivative have not yet been included.','parameter_interval':[vlo.bounds(),vhi.bounds()],'projection_row_gram_determinant':PGdet.bounds(),'compatibility_matrix':[[x.bounds() for x in row] for row in RR],'compatibility_matrix_derivative':[[x.bounds() for x in row] for row in RRp],'determinant_derivative':detp.bounds(),'entry_absolute_lower':I(entrylower,entrylower,True).bounds(),'Z_frobenius_upper':norm_frob(Z).bounds(),'Z_derivative_frobenius_upper':norm_frob(Zp).bounds(),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
```

# theorem thm:unique-transverse-amplitude-phase-crossing

## statement

For the explicit annular degree0/3 seed, direction $d$ and amplitude interval $J=[5.8658,5.8660]$ defined above, the true infinite plane-forcing compatibility matrix $\widehat R_v$ has exactly one zero of its determinant in $J$. That amplitude $v_*$ lies in the interior and satisfies
\[
 (\det\widehat R)'(v_*)>0,\qquad \operatorname{rank}\widehat R_{v_*}=1.
\]
For either unit kernel vector $(\cos\theta_*,\sin\theta_*)$ at that amplitude, the map
\[
 (v,\theta)\longmapsto
 \widehat R_v(\cos\theta,\sin\theta)^t
\]
has an invertible real2 by2 derivative at $(v_*,\theta_*)$. Thus amplitude and overall incident phase give transverse control of the two exact linear compatibility conditions.

The corresponding analytic first-order boundary perturbation exists by the preceding complete repair theorem, for every original fixed $k>0$ after its exact scaling. This result establishes transversality only. It does not integrate the physical nonlinear deformation, continue a mixed incident field to the pure coefficient-one plane, or resolve terminal A or B.

## proof

The preceding complete repair theorem supplies an interior amplitude with a nonzero phase kernel. By the exact-chart equivalence this is a zero of $\det\widehat R$. Its derivative is strictly positive everywhere in $J$ by(37), so the zero is unique and simple. The finite matrix has an entry uniformly greater than100 in absolute value, and its change in the true chart is less than.001, so $\widehat R$ is nonzero throughout $J$. At its determinant zero it therefore has rank one.

Write $e=(\cos\theta_*,\sin\theta_*)^t$ and $e_\perp=(-\sin\theta_*,\cos\theta_*)^t$. The rotation matrix with these columns has determinant1. Differentiating
$\det[\widehat R_v e,\widehat R_v e_\perp]=\det\widehat R_v$ at $v_*$, the term containing $\widehat R_{v_*}e$ vanishes. Thus
\[
 (\det\widehat R)'(v_*)
 =\det[\widehat R'_{v_*}e,\widehat R_{v_*}e_\perp].
\]
These two columns are exactly the amplitude and phase derivatives of the displayed map. Their determinant is positive, proving invertibility. The previously proved dilation handles the prescribed $k$ without changing the plane amplitude. Nothing in this finite-dimensional conclusion supplies the still-missing nonlinear function-space estimates or global continuation.


# Scope of the formal nonlinear extension

This extension concerns formal power series only. It proves solvability of all nonlinear boundary coefficients at the transverse seed. No convergence in the deformation parameter is asserted. The preceding C8 proof and all of its exact prerequisites are included in full.

# definition def:entire-angular-space

## statement

Let $\mathcal E_{\mathbb C}$ be the space of entire functions of one complex variable $\mu$, and let $\mathcal E_{\mathbb R}$ be those real on the real line. All vector spaces below are regarded as real when real and imaginary parts are mixed. Write $F^\#(z)=\overline{F(\bar z)}$. These spaces are closed under products, derivatives and $\#$. Integrals and boundary functions refer to $\mu=\omega\cdot d$ on the unit sphere.

A Legendre series represents a member of $\mathcal E_{\mathbb C}$ if and only if its coefficients decrease faster than every exponential in degree. To see the forward direction, approximate the entire function on $[-1,1]$ by its Taylor polynomial of degree $\ell-1$. Cauchy's coefficient estimate on any circle $|z|=R>1$ bounds the error by $C_RR^{-\ell}$. Orthogonality removes the polynomial from the degree-$\ell$ Legendre coefficient, leaving at most a polynomial factor in $\ell$ times this error. Since $R$ is arbitrary, the decay assertion follows. Conversely, the Legendre recurrence bounds the polynomials exponentially in degree on every complex compact set, so such a series converges locally uniformly everywhere and is entire. The same argument applies to the basis $\psi_\ell=\sqrt{2\ell+1}P_\ell$.

# lemma lem:entire-trace-outgoing-extension

## statement

For each $f\in\mathcal E_{\mathbb C}$ on $r=a$, its outgoing extension
\[
 \mathscr E_a f(r,\omega)=\sum_{\ell\geq0}
 f_\ell\frac{h_\ell(r)}{h_\ell(a)}\psi_\ell(\omega)
\tag{38}
\]
is a Helmholtz solution for every $r>0$, is outgoing at infinity, and has entire angular dependence at each positive radius. Fixed radial derivatives have the same angular property. It is the unique outgoing field with the specified trace on $r=a$.

## proof

On every positive compact radial interval the normalized Hankel polynomial converges uniformly to1 as degree tends to infinity: the dominated exponential-series argument in the preceding proof is uniform for the bounded radial variable. Thus its quotient grows at most exponentially in degree on any compact annulus bounded away from zero. The radial recurrence or differentiation of the finite polynomial gives the same conclusion for each fixed number of derivatives, with additional polynomial degree factors. The faster-than-every-exponential coefficients in(38) therefore give locally uniform smooth convergence with entire angular extension on every complex angular compact set. Each term solves Helmholtz. Its trace equals $f$.

The estimates already proved in C7,
\[
\left|r\frac{h_\ell(r)}{h_\ell(a)}\right|\leq ae^a,
\quad
\left|r(\partial_r-i)\frac{h_\ell(r)}{h_\ell(a)}\right|
\leq\frac{ae^a(\ell+1)}r\quad(r\geq a,\ell\geq40),
\]
justify the uniformly outgoing Sommerfeld condition after summation. Finitely many lower degrees cause no issue. Uniqueness follows by projecting an outgoing solution onto harmonics: its degree-$\ell$ radial component is a multiple of $h_\ell$, and $h_\ell(a)\ne0$. Equivalently it is standard exterior Dirichlet uniqueness on a sphere.

# lemma lem:entire-real-quotient

## statement

Suppose $G(z)=\gamma(1-i cP_3(z))$, with $c>0$ and $\gamma\ne0$. If $Z$ is entire and $Z/G$ is real on $[-1,1]$, then $Z/G$ extends to a member of $\mathcal E_{\mathbb R}$.

## proof

Reality implies $ZG^\#=Z^\#G$ on the interval, hence everywhere. The polynomials $G$ and $G^\#$ have no common zero: a common zero would require $P_3$ to equal both $i/c$ and $-i/c$. Thus at each zero of $G$, the identity forces a zero of $Z$ with at least the same multiplicity. Every possible pole is removable, so the quotient is entire and equals its $\#$ conjugate.

In particular, the two boundary displacements in C7 belong to $\mathcal E_{\mathbb R}$. The inner one already had this property from its coefficient decay. For the outer one its numerator is entire by(38), and the lemma applies to its nonvanishing real-sphere derivative polynomial.

# definition def:formal-trace-map

## statement

Work first at wavenumber1. Let
\[
 S_{v,\theta}(r,\omega)=e^{i\theta}(f_0(r)+ivf_3(r)Y(\omega))
\]
be the exact two-sphere seed. Choose the C8 amplitude $v_*$ and either of its phases $\theta_*$. Seek formal unknowns
\[
 X(t)=(z_a(t),z_b(t),f(t),v(t),\theta(t))
\]
in the real vector space
$\mathcal X=\mathcal E_{\mathbb R}^2\times\mathcal E_{\mathbb C}\times\mathbb R^2$,
with constant parameter terms $v_*,\theta_*$. Define formal radial graphs and total field by
\[
 r_j(t,\mu)=r_j+t z_j(t,\mu),\quad r_a=a,\ r_b=b,
\]
\[
 U(t)=(1-t)S_{v(t),\theta(t)}+t p+t\mathscr E_af(t),\qquad p=e^{ix\cdot d}.
\tag{39}
\]
The incident part of(39) is exactly
\[
 I(t)=(1-t)e^{i\theta(t)}q_{0,v(t)}+tp;
\tag{40}
\]
all remaining terms are outgoing coefficient by coefficient.

Because $S_{v,\theta}$ vanishes at both fixed radii for all $v,\theta$, the two composed traces in(39) are divisible by $t$. Let $\mathscr R(t,X)\in\mathcal E_{\mathbb C}^2[[t]]$ be those traces divided by $t$, interpreted by radial Taylor expansion. Each coefficient is a finite combination of products, fixed radial derivatives, outgoing extension and finite scalar derivatives in $v,\theta$. It is therefore a well-defined entire angular function; no assertion that the radial Taylor series converges is required here.

At $t=0$, with $g_j=\partial_r S_{v,\theta}(r_j)$,
\[
 \mathscr R(0,X)=
 (p_a+f+g_a z_a,\ p_b+\mathcal P f+g_bz_b).
\tag{41}
\]
Choose a constant $X_0$ solving(41) using C7. The outgoing correction here differs from C7's scattered-field derivative by the seed outgoing part, because the derivative of $(1-t)S$ contributes $-S$. That seed has zero boundary traces, so(41) is exactly the same first-order system and does not change its plane coefficient.

# lemma lem:fixed-flux-projection

## statement

At the chosen base let
\[
 \lambda(A,B)=\operatorname{Im}\left[
 b^2\int_{S^2}\overline{g_b}B\,d\omega-
 a^2\int_{S^2}\overline{g_a}A\,d\omega\right].
\]
Put $Y_0=(0,i g_b)$ and
\[
 \Pi(A,B)=(A,B)-Y_0\lambda(A,B)/\lambda(Y_0).
\]
Then $\lambda(Y_0)=b^2\int|g_b|^2>0$. For any formal $X(t)$ with constant term $X_0$, the equation $\Pi\mathscr R(t,X(t))=0$ implies the full trace equation $\mathscr R(t,X(t))=0$.

## proof

The projected equation gives $\mathscr R=c(t)Y_0$ for a real scalar formal series $c(t)$. Every coefficient field in(39) solves the real-wavenumber Helmholtz equation on a punctured neighborhood containing the moving annulus. Green's identity there gives zero imaginary boundary flux. Formally, after the common trace factor $t$ is removed, this has the form
\[
 \lambda_t(\mathscr R)=0,
\]
where $\lambda_t$ is a real-linear functional on trace pairs with coefficients determined by the normal derivatives and surface Jacobians of the formal field and graphs. Its constant term is $\lambda$ (a harmless overall sign may be chosen in the flux convention). Thus $c(t)\lambda_t(Y_0)=0$; the second factor has nonzero constant term and is invertible in $\mathbb R[[t]]$. Hence $c(t)=0$.

To justify the formal flux identity, at any chosen coefficient order truncate the series to sufficiently high finite order. The coefficients in(38) define actual fields for all positive radii. The truncated real radial graphs are smooth, positive and strictly nested for sufficiently small real $t$. Green's identity holds for these actual fields on these actual annuli. Its Taylor coefficients through the chosen order are exactly the formal coefficients in question, proving the asserted identity at every order. This reasoning proves a formal identity and assumes no convergent infinite deformation.

# lemma lem:linearized-projected-trace-is-bijective

## statement

The real linear map
\[
 D_X(\Pi\mathscr R)(0,X_0):\mathcal X\longrightarrow\ker\lambda
\tag{42}
\]
is bijective. Its inverse maps entire angular data to entire angular corrections.

## proof

The linearized inner trace determines the complex outgoing trace correction from the inner real displacement, parameter corrections, and prescribed inner source. Eliminating it from the outer trace and then eliminating the real outer displacement gives precisely the real operator of C7, together with the two amplitude/phase correction columns at its solution.

There is exactly one automatic real source condition, namely $\lambda=0$. More explicitly, for arbitrary outgoing inner trace $A$, Green's bilinear identity with the zero-boundary seed gives the complex identity
\[
 b^2\int\overline{g_b}\mathcal P A
 =a^2\int\overline{g_a}A.
\tag{43}
\]
It can also be checked directly in the two resonant degrees, since the corresponding propagation factors are real and $g_{b,\ell}=a^2g_{a,\ell}/(b^2p_\ell)$. Thus the mean condition for the eliminated scalar source $\operatorname{Im}(\overline{g_b}(B-\mathcal P A))$ is exactly $\lambda(A,B)=0$.

On the weighted real Hilbert spaces the shape operator is Fredholm of index-3 and has zero kernel, by C7's full Schur reduction. In the zero-mean output space its range has codimension two. C8's compatibility Jacobian proves that the two parameter correction columns have independent images in this quotient. To identify these columns precisely, differentiate(41) in $v,\theta$ at its solution and eliminate the trace and outer displacement as above. Differentiating the exact C8 shape elimination gives the same two quotient columns, up to a common nonzero normalization or sign. The nonzero Jacobian is invariant under those changes. Therefore adding the two real parameter variables makes the reduced map bijective onto the weighted zero-mean output space. Restoring the uniquely determined inner outgoing trace and outer real displacement proves (42) in the weighted setting. Projection does not alter this derivative: differentiating the flux identity at the zero residual shows its image is already in $\ker\lambda$.

For entire source data, the two fixed parameter columns are entire after undoing the weight: they are obtained by differentiating the finite-band operator and the entire C7 field. Subtract the solved scalar parameter terms. Every shifted high-block inverse remains uniformly bounded, so its tail estimate is controlled by the faster-than-every-exponential source tail and the likewise decaying backward imaginary block. The weighted shape solution therefore decreases faster than every exponential. Undoing the fixed exponential weight preserves that property and gives an entire real inner displacement.

The inner trace equation now fixes an entire complex outgoing trace. Its extension(38) has an entire outer numerator. The eliminated imaginary condition makes the outer displacement quotient real, and the entire-real-quotient lemma makes that displacement entire as well. This proves existence in the stated spaces. Uniqueness there follows from uniqueness in the weighted Hilbert space and the unique trace eliminations.

# lemma lem:algebraic-formal-implicit-recursion

## statement

Let $\mathcal X,\mathcal Y$ be real vector spaces, and let a formal map $F(t,X)$ near $(0,X_0)$ have well-defined coefficientwise multilinear Taylor operations, with $F(0,X_0)=0$ and bijective linear derivative $D_XF(0,X_0):\mathcal X\to\mathcal Y$. Then there is a unique formal series $X(t)=X_0+\sum_{n\geq1}X_nt^n$ satisfying $F(t,X(t))=0$.

## proof

After $X_1,\ldots,X_{n-1}$ have been determined, the degree-$n$ coefficient is $D_XF(0,X_0)X_n+K_n$, where $K_n$ is determined by earlier coefficients. Any occurrence of the new coefficient in a higher-order term is multiplied by enough positive powers of $t$ or $X-X_0$ to lie above degree $n$. Thus set $X_n=-D_XF(0,X_0)^{-1}K_n$. This gives existence and uniqueness inductively. At every fixed order only finitely many Taylor partitions occur. No norm estimate or convergence conclusion is part of this elementary formal result.

# theorem thm:all-formal-boundary-orders

## statement

Fix the original $k>0$ and $d\in S^2$. At either phase of the unique transverse amplitude seed from C8, with a fixed real representative of that initial phase, there exist unique real formal amplitude and phase series $v(t),\theta(t)$, formal radial graph series about radii $a/k,b/k$, and a common formal Helmholtz field whose incident part is exactly
\[
 (1-t)e^{i\theta(t)}q_{0,v(t)}(kx)+t e^{ikx\cdot d},
\]
with outgoing remainder coefficient by coefficient, such that every coefficient of both composed Dirichlet boundary traces vanishes. All angular boundary coefficients are entire in $\mu=\omega\cdot d$ and real on the real line. Every outgoing coefficient is an actual outgoing Helmholtz solution, smooth at all positive radii after the appropriate scaling. The first boundary coefficients are not both zero.

Uniqueness means uniqueness of these formal coefficients for the chosen initial phase and the specified radius/field parametrization(39)--(40). For each finite truncation order, the boundary graphs are actual real analytic, strictly nested admissible surfaces for sufficiently small real $t$, and the common field's boundary traces vanish to that finite order.

No convergence of the full series in $t$ is claimed. The theorem does not give a nonlinear exact pair with equal pure-plane far fields and does not resolve either terminal alternative A or B.

## proof

At wavenumber1, apply the formal recursion lemma to $F=\Pi\mathscr R$ in(42). Its Taylor operations are well defined in the entire angular spaces by the trace-map definition and the outgoing extension lemma. Its base solution is C7's analytic first-order solution at the C8 transverse parameter. The bijective derivative supplies unique coefficients in $\mathcal X$ at every order. The fixed-flux projection lemma then forces the full, unprojected residual to vanish as a formal series. The outgoing and incident decomposition is exactly(39)--(40); $e^{i\theta(t)}$ has unit modulus as a real formal series because $\theta(t)$ is real. Nontriviality of the initial boundary coefficients is the one proved in C7.

For a fixed finite order, its finitely many entire angular boundary coefficients define real analytic radial graphs close to the positive radii $a,b$. Boundedness on the real sphere and $b-a>0$ ensure positivity and strict separation for sufficiently small real $t$. Their enclosed domains are bounded, with analytic boundary and connected exterior. Using the finite amplitude and phase polynomials and the finite outgoing correction series in(39) gives actual analytic-in-$t$ fields on a common annular neighborhood. Their Taylor traces have the claimed vanishing coefficients, by the formal identities. This establishes only finite-order trace matching, not exact traces at nonzero $t$.

Finally substitute $y=kx$ and divide every radial displacement coefficient by $k$, just as in C7. This preserves the coefficient-one target plane and maps each outgoing coefficient to a genuine outgoing wavenumber-$k$ field. All formal identities and finite-truncation admissibility checks transform exactly. The argument gives no estimate uniform in truncation order and hence no assertion of convergence or terminal equality.
