# Frozen package section: C10_flat_family_v1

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


# Scope of the smooth realization

This is a new author-derived extension of the full formal C9 argument. It constructs actual smooth-parameter families with errors flat at the seed. It does not remove those errors, assert equality at a nonzero parameter, or reach pure-plane incidence. The C9 prerequisite is included in full when this extension is assembled for verification.

# lemma lem:cutoff-realization-of-entire-jets

## statement

Let E be the real Fréchet space consisting of two real entire angular functions, one complex entire angular function, and two real scalars, as in the formal trace construction. Given any sequence X_n in E, there is a C-infinity curve X(t) in E with Taylor coefficients X_n at t=0. For each nonzero t the construction is a finite sum of the X_n.

## proof

Use increasing seminorms q_m given by suprema on the complex disks |mu|<=m of the entire components, together with the absolute values of the scalar components. These seminorms make E complete: uniform convergence on every compact disk preserves holomorphicity and the real-conjugation identities.

Fix a real smooth cutoff chi supported on [-1,1] and identically one on [-1/2,1/2]. For n>=1 choose positive epsilon_n tending strictly to zero, with epsilon_n<2^(-n), sufficiently small that

sup_t |d_t^j [t^n chi(t/epsilon_n)]| q_m(X_n) <= 2^(-n)

for every pair of integers j,m<=n/2. This is possible because the displayed scalar derivative is bounded by C_(n,j) epsilon_n^(n-j), and n-j>0 in these finitely many requirements. Define

X(t)=X_0+sum_(n>=1) t^n chi(t/epsilon_n) X_n.

For every fixed derivative order j and seminorm m the differentiated series converges uniformly, since all sufficiently large n obey the displayed bound. Completeness and the ordinary integral identity for the derivatives show that X is smooth with termwise derivatives in every seminorm. At zero the cutoff is constant near zero in each term; hence the derivative of order j is exactly j! X_j. For fixed t!=0, only finitely many cutoffs are nonzero. Real scalar cutoffs preserve all reality conditions.

# lemma lem:realized-flat-boundary-traces

## statement

Apply the preceding construction to the formal coefficients X(t) supplied by the all-formal-boundary-orders theorem, retaining the parametrization (39)--(40). There is epsilon>0 such that for |t|<epsilon the graphs

r_a(t,mu)=a+t z_a(t,mu),  r_b(t,mu)=b+t z_b(t,mu)

are strictly nested positive real analytic radial graphs, smoothly dependent on t. The field

U(t)=(1-t) S_(v(t),theta(t))+t p+t E_a f(t)

is an actual Helmholtz solution at all positive radii, with exactly the stated mixed incident part and an actual outgoing remainder. Its two boundary traces e_a(t), e_b(t), pulled back to the unit sphere, are smooth in t with values in C-infinity(S^2), and every derivative at zero vanishes. Consequently, for every m,N>=0,

||e_a(t)||_(C^m)+||e_b(t)||_(C^m) <= C_(m,N) |t|^N

for sufficiently small |t| (the constants may depend on m,N).

## proof

The outgoing extension is a continuous linear map from the entire angular Fréchet space to smooth Helmholtz fields on every compact annulus bounded away from zero. Indeed the Hankel quotient and every fixed radial or angular derivative grow at most exponentially, times a polynomial in degree, whereas the input coefficients are bounded by any prescribed exponentially weighted seminorm. The same estimates justify continuity into the corresponding smooth spaces. At infinity the outgoing estimates already proved in C7 apply. Thus the realized curve defines actual fields, and the formula preserves its exact incident and outgoing decomposition.

On the real sphere, z_a(t), z_b(t) are bounded in every smooth norm on a small closed parameter interval. Positivity and the separation b-a>0 persist on a sufficiently small interval. For each fixed t the angular functions are entire and real on the real line, so the radial graphs are real analytic. The enclosed domains are bounded, have analytic boundary, and have connected exterior.

Composition of these fields with the smooth radial graphs is smooth in the parameter and angular variables. Its Taylor coefficient of any fixed order depends on finitely many coefficient jets and agrees with the formal radial-composition coefficient. Every such coefficient vanishes by the formal theorem. Taylor's integral remainder in each C^m norm gives the stated estimates. The nonzero first graph coefficient from C7 is retained, but neither graph needs to be analytic as a function of t.

# lemma lem:uniform-exterior-boundary-correction-near-sphere

## statement

Let r_0>0 and let Gamma_t be a smooth real family of radial graphs with Gamma_0 equal to the sphere r=r_0, with bounded enclosed domain D_t and connected exterior. Work at wavenumber 1. There are an interval about zero and constants C_m such that the radiating exterior Dirichlet solution w_t with boundary value e_t, pulled back to S^2, satisfies

||w_t^infinity||_(C^m(S^2)) <= C_m ||e_t||_(H^(1/2)(S^2)).

The solution and far-field operators depend smoothly on t. In particular, if e_t is flat at zero with values in H^(1/2), its far field is flat at zero in every C^m norm.

## proof

Choose R>r_0 fixed, with all the inner graphs separated from r=R. On the outer sphere the exact outgoing Dirichlet-to-Neumann operator T_R is diagonal in spherical harmonics, with entries

t_l=h_l'(R)/h_l(R).

The Hankel normalization proved earlier gives t_l=-(l+1)/R+o(1). For completeness, the normalized holomorphic polynomials z_l(s) converge uniformly to 1 on each complex compact set; Cauchy's derivative estimate gives z_l'(R)->0, and logarithmic differentiation gives this formula. Also h_l(R)!=0 and the spherical Bessel Wronskian gives

Im t_l=1/(R^2 |h_l(R)|^2)>0.

It follows that T_R is bounded from H^(1/2) to H^(-1/2), and Re t_l<=0 for all sufficiently large l.

First use the fixed annulus Omega={r_0<r<R}. Let V be the Hilbert space of H^1(Omega) functions with zero inner trace. The outgoing weak form is

B_0(u,v)=integral_Omega (grad u dot grad conjugate(v)-u conjugate(v)) - integral_(r=R) (T_R u) conjugate(v).

The large-degree real part of the last term is nonnegative. The finitely many remaining terms are bounded by a constant times the squared L^2 outer trace. The radial one-dimensional trace inequality bounds that trace by eta ||grad u||_2^2+C_eta ||u||_2^2 for every eta>0. Consequently

Re B_0(u,u)>= (1/2)||grad u||_2^2-C||u||_2^2.

Adding a sufficiently large multiple of the L^2 inner product gives a coercive bounded form and hence an isomorphism V->V*. The embedding H^1(Omega)->L^2(Omega) is compact; the original operator is therefore Fredholm of index zero. These are the usual Hilbert-space form facts: a bounded coercive form induces an isomorphism, and a compact perturbation of an isomorphism is Fredholm of index zero.

Its kernel is zero. If B_0(u,v)=0 for all v, the imaginary part with v=u and the strict positivity of Im t_l show that every outer trace coefficient vanishes. The weak equation imposes the outer normal derivative T_R u=0 as well. Projecting the Helmholtz equation on each harmonic in the spherical annulus gives a radial ordinary differential equation with zero value and derivative at R, hence zero solution. Thus B_0 is an isomorphism with bounded inverse.

Map Omega smoothly onto the perturbed annulus by a radial diffeomorphism Phi_t that equals the identity near the outer sphere and maps the inner sphere onto Gamma_t. One may take Phi_t(r,omega)=(r+eta(r)(r_t(omega)-r_0),omega), with eta=1 at r_0 and eta=0 near R. For small C^1 graph perturbations this is a diffeomorphism. The pulled-back volume coefficients are J_t D Phi_t^(-1) D Phi_t^(-T) and J_t; they approach those of B_0 in L-infinity. Thus the pulled-back form B_t approaches B_0 in operator norm V->V*, smoothly in t. The Neumann series gives a uniformly bounded inverse for small t, with smooth parameter dependence.

An explicit bounded lift L:H^(1/2)(S^2)->H^1(Omega) of the inner trace is obtained by extending a degree-l coefficient as chi_0(r)(r_0/r)^(l+1), where chi_0 equals one near r_0 and zero near R. Integrating its radial and tangential energies shows a bound C(1+l) per squared boundary coefficient. Orthogonality then gives ||L e||_(H^1)<=C||e||_(H^(1/2)). Solve the zero-trace equation

B_t(v,phi)=-B_t(L e,phi),  u=L e+v.

Uniform inversion gives ||u||_(H^1)<=C||e||_(H^(1/2)). The outer trace q is therefore bounded in H^(1/2). Attach the exact outgoing extension E_R q outside R; the weak normal condition matches its derivative. This is the radiating Dirichlet solution, and all operators constructed depend smoothly on t.

Its far-field coefficients, up to the common normalization, are (-i)^(l+1) q_lm/h_l(R). The reciprocal Hankel factors decay faster than every exponential by their double-factorial normalization. Thus this map is bounded from H^(1/2) to every Sobolev space on S^2, and hence to C^m for every m (use H^(m+2)(S^2) embedded continuously in C^m). This proves the estimate and smooth dependence. Repeated parameter differentiation, or Taylor's remainder for the composed smooth operator, preserves flatness.

# proposition prop:full-composition-formal-solvability-is-insufficient

## statement

The auxiliary entire-function equation

\[
 u(t,z-u(t,z))=t e^z,\qquad u(0,z)=0,
\tag{44}
\]

has a unique formal solution with entire angular coefficients and identity linearization at zero. Every coefficient is of exponential type equal to its parameter order. Nevertheless its parameter series diverges at z=0, and for every nonzero fixed t there is no entire function u(z) solving(44). A shrinking-cutoff realization of its formal series has a residual flat at zero but cannot be corrected to any exact entire solution at nonzero t. This example contains the full composition, including all higher Taylor terms.

## proof

Formal recursion is triangular with linear coefficient the identity. Induction gives $u(t,z)=\phi(te^z)$, where $\phi(w)=\sum_{n\geq1}a_n w^n$ and $a_1=1$. Equation(44) becomes

\[
 \phi(w e^{-\phi(w)})=w.
\]

Thus $\psi(w)=w e^{-\phi(w)}$ is the formal compositional inverse of $\phi$. Formal residue substitution gives

\[
 n a_n=\operatorname{Res}_{w=0}\phi'(w)w^{-n}\,dw
       =\operatorname{Res}_{s=0}\psi(s)^{-n}\,ds
       =[s^{n-1}]e^{n\phi(s)}.
\tag{45}
\]

The residue change of variable follows by substituting $w=\psi(s)$ and differentiating $\phi(\psi(s))=s$; a formal series with nonzero linear coefficient preserves residues. This last fact can also be checked on each Laurent monomial: derivatives have zero residue, and $\psi'/\psi$ has residue one.

Formula(45) is a recursion involving only earlier coefficients, all with positive coefficients. Hence all $a_n>0$, $a_2=1$, and the quadratic exponential term gives $a_n\geq n a_{n-2}$ for $n\geq4$. In particular $a_{2m}\geq2^{m-1}m!$. Therefore the series at z=0 has radius zero, although its nth angular coefficient $a_n e^{nz}$ has exponential type exactly n.

For the stronger nonexistence assertion, suppose an entire u solves(44) for a fixed t!=0, and put $F(z)=z-u(z)$. Differentiation gives

\[
 u'(F(z))(1-u'(z))=t e^z.
\]

It follows that $u'$ never takes the value1 and that $H=u'\circ F$ never takes the value0. Therefore the entire function H omits both0 and1. The classical Little Picard theorem says: **every nonconstant function holomorphic on all of $\mathbb C$ has a range omitting at most one complex number.** We use its full one-variable statement as recorded and proved in P. V. Dovbush, *Schottky's theorem in $\mathbb C^n$*, paper_id=`Dovbush_Schottky_Cn`, theorem_id=`Theorem 0.6`, arXiv id=`2212.14579`, https://arxiv.org/abs/2212.14579. Here “entire” means holomorphic on the whole complex plane, exactly as in that theorem, and the two omitted numbers are the distinct constants0 and1. The paper's proof applies normal-family derivative bounds to rescalings of an entire function and lets the scale tend to infinity; it requires no finite-order growth hypothesis. We do not use its separate quantitative tangent bound in Theorem0.4.

Picard makes H constant. F cannot be constant, because then u composed with F would be constant, contrary to(44). The open mapping theorem now shows that u' is constant on an open set, hence everywhere by the identity theorem. Thus u is affine, whose composition with z-u(z) is affine or constant and cannot equal the nonconstant exponential $t e^z$. This is a contradiction.

Finally realize the unique formal coefficients by the cutoff construction in the entire-function Fréchet space. Entire composition is continuous and smooth on such curves: for a fixed compact z-set, the arguments z-u(t,z) stay in another fixed compact set on a small parameter interval, so local uniform holomorphic convergence and Cauchy estimates justify all parameter derivatives. The composition residual consequently has every parameter jet zero. It is nevertheless nonzero for each nonzero t by the proved nonexistence. This refutes automatic correction of a flat residual, including in a full analytic-composition setting with identity formal derivative.

The example is not a Helmholtz scattering construction. In particular, a real analytic obstacle boundary need not remain entire in the angular variable after exact nonlinear correction. It invalidates an abstract bridge, without establishing any physical obstruction.

# theorem thm:smooth-flat-mixed-incidence-far-field-family

## statement

Fix the original k>0 and d in S^2. There are epsilon>0, smooth real parameter functions v(t), theta(t), and two smooth-parameter families of distinct strictly nested admissible real analytic obstacles D_a(t),D_b(t), |t|<epsilon, based at the transverse degree-0/3 seed, with the following property. Under the same exact mixed incidence

I_t(x)=(1-t) exp(i theta(t)) q_(0,v(t))(kx)+t exp(i k x dot d),

their actual physical sound-soft far-field patterns A_a(t),A_b(t) satisfy, for every N,m>=0,

||A_a(t)-A_b(t)||_(C^m(S^2)) <= C_(N,m) |t|^N.

The difference is smooth and all of its parameter derivatives at zero vanish. The two boundary families realize all of the formal jets from the preceding theorem; their first graph coefficients are not both zero. For nonzero t, dividing the fields by t yields the same flat estimate (with different constants) for incidence exp(i k x dot d)+(1-t)exp(i theta(t))q_(0,v(t))(kx)/t.

No equality of far fields at any nonzero t is asserted. The finite auxiliary incident part has not been eliminated. This is neither terminal alternative A nor B.

## proof

At wavenumber 1 use the realized field and graphs from the second lemma. Let e_j be the two traces of that common field. For each obstacle solve the outgoing Dirichlet correction w_j with trace -e_j. Then U+w_j is its exact physical total field for the displayed common incident I_t. Its scattered part is the common outgoing part of U plus w_j. Their far-field difference is therefore w_a^infinity-w_b^infinity. The uniform correction lemma and flatness of both trace errors prove the estimate, smooth dependence and vanishing of every jet. Positivity, strict nesting, boundedness, analyticity of each boundary, connected exteriors and retention of the graph jets were proved above. These are actual families and physical fields, not finite angular truncations.

For nonzero t linearity permits division by t. A function flat to every order remains flat after such division, extended by zero at t=0; apply Taylor's remainder with arbitrarily high order, also after differentiation. The auxiliary term is then generally large near t=0, and this normalization does not produce the target pure plane.

Finally substitute y=kx and divide the radii and their perturbations by k. Helmholtz and radiation transform exactly, while the normalized outgoing far field is multiplied by the common factor 1/k in the usual e^(ikr)/r convention. Any fixed common convention gives a fixed factor, preserving all flat estimates. The coefficient of exp(i k x dot d) is exactly t before division and exactly one after division. No passage to t=1, exact nonlinear boundary matching at t!=0, or terminal uniqueness conclusion occurs.


# Frozen package section: C12_phase_geometry_v1

# Scope and elementary spherical prerequisites

This complete scoped argument establishes a physical failure of an entire-angular regularity inference and an exact quadratic phase cancellation. It proves no nonlinear two-obstacle family or terminal alternative. It is independent of the interval-certified parameter crossing: its spherical prerequisites are supplied here directly.

# definition def:outgoing-spherical-functions

## statement

At wavenumber1 define

\[
 h_\ell(r)=(-i)^{\ell+1}\frac{e^{ir}}r
 \sum_{m=0}^{\ell}\frac{(\ell+m)!}{m!(\ell-m)!2^m}\frac{i^m}{r^m}.
\tag{P1}
\]

Direct differentiation verifies $h_\ell''+2h_\ell'/r+(1-\ell(\ell+1)/r^2)h_\ell=0$ and $h_\ell(r)\sim(-i)^{\ell+1}e^{ir}/r$ at positive infinity. These are the outgoing spherical radial functions. Write $P_\ell$ for the Legendre polynomials, orthogonal for $d\mu/2$ with squared norm $1/(2\ell+1)$ and satisfying $|P_\ell|\leq1$ on[-1,1]. Their three-term recurrence is $(\ell+1)P_{\ell+1}=(2\ell+1)\mu P_\ell-\ell P_{\ell-1}$.

# lemma lem:normalized-hankel-estimates

## statement

For every positive r, $h_\ell(r)\ne0$. Put $d_\ell=(2\ell-1)!!$, with $d_0=1$. There are entire functions z_l such that

\[
 h_\ell(r)=-i d_\ell r^{-\ell-1}z_\ell(r),\qquad
 z_\ell(r)\longrightarrow1
\tag{P2}
\]

uniformly on every complex compact set, with convergence also of each fixed derivative. Consequently for fixed r>0

\[
 \operatorname{Re}\frac{h_\ell'(r)}{h_\ell(r)}
 =-\frac{\ell+1}{r}+o(1),\qquad
 \operatorname{Im}\frac{h_\ell'(r)}{h_\ell(r)}
 =\frac1{r^2|h_\ell(r)|^2}>0.
\tag{P3}
\]

For any fixed a>0, all sufficiently large l and all real r>=a satisfy

\[
 r\left|\frac{h_\ell(r)}{h_\ell(a)}\right|\leq2ae^a,
 \quad
 r\left|(\partial_r-i)\frac{h_\ell(r)}{h_\ell(a)}\right|
 \leq\frac{2ae^a(\ell+1)}r.
\tag{P4}
\]

## proof

Reverse the finite sum in(P1), putting j=l-m. Elementary cancellation gives

\[
 z_\ell(r)=e^{ir}\sum_{j=0}^{\ell}\alpha_{\ell j}\frac{(-ir)^j}{j!},
 \qquad
 \alpha_{\ell j}=\prod_{s=0}^{j-1}\frac{2(\ell-s)}{2\ell-s}.
\]

Every alpha lies in[0,1], and for each fixed j it tends to1 as l tends to infinity. On a complex disk, the absolute exponential series dominates uniformly. Splitting off a finite initial segment and then its uniformly small tail proves convergence to $e^{ir}e^{-ir}=1$. Cauchy estimates on a slightly larger disk give convergence of derivatives. Logarithmic differentiation proves the real-part asymptotic in(P3).

The radial ODE with real coefficients shows that $r^2\operatorname{Im}(\overline h_\ell h_\ell')$ is constant for real r>0. Its outgoing asymptotic makes the constant1. A zero of h_l would contradict this flux identity. Division gives the imaginary-part formula(P3). That formula and(P2) also show that the imaginary multipliers decay faster than every inverse polynomial in l.

For large l, (P2) gives $|h_\ell(a)|\geq(d_\ell/2)a^{-\ell-1}$. The positive absolute coefficients in(P1) imply, for r>=a,

\[
 r|h_\ell(r)|\leq\sum_{m=0}^\ell
 \frac{(\ell+m)!}{m!(\ell-m)!2^m}a^{-m}
 =d_\ell a^{-\ell}\sum_{j=0}^\ell\alpha_{\ell j}\frac{a^j}{j!}
 \leq d_\ell a^{-\ell}e^a.
\]

Applying $\partial_r-i$ to a summand removes the exponential derivative and contributes the factor -(m+1)/r. Bounding it by (l+1)/r gives the second estimate after division by the same denominator. Finitely many smaller l have their usual outgoing asymptotics and need no uniform-in-l bound.

# lemma lem:entire-angular-outgoing-extension

## statement

An entire function of mu has Legendre coefficients decreasing faster than every exponential in l; conversely such coefficients define an entire function. If $f(\mu)=\sum f_\ell P_\ell(\mu)$ is entire, then

\[
 E_a f(r,\mu)=\sum_{\ell\geq0}f_\ell\frac{h_\ell(r)}{h_\ell(a)}P_\ell(\mu)
\tag{P5}
\]

is a smooth Helmholtz field for every r>0, is outgoing at infinity, and has entire angular dependence at every positive radius, with the same property for fixed radial derivatives. It is the unique outgoing field with trace f on r=a. It is holomorphic in independent variables (r,mu) on $(\mathbb C\setminus\{0\})\times\mathbb C$.

## proof

For an entire f, truncate its Taylor series to degree l-1. Cauchy's coefficient estimate on any disk of radius A>1 bounds the error on[-1,1] by a constant times A^(-l). Orthogonality removes the polynomial from its degree-l Legendre coefficient, leaving at most the factor2l+1 times that bound. Since A is arbitrary, the decay is faster than every exponential. Conversely the three-term recurrence bounds P_l by C_K^l on any complex compact set K, so such a coefficient series converges locally uniformly and is entire.

On every complex compact radial set bounded away from zero, (P1)--(P2) show that the quotient in(P5) grows at most exponentially in l, uniformly on that set. The denominator estimate is at the fixed positive radius a; the numerator bound follows from the uniform boundedness of z_l on the compact set and its positive minimum radial modulus. The same property holds for fixed radial derivatives by Cauchy's estimate on a slightly larger compact neighborhood. Faster-than-exponential decay of f_l, together with the Legendre bound, therefore gives locally uniform holomorphic convergence in both variables and smooth convergence after restriction to real punctured space. Each summand solves Helmholtz.

The estimates(P4), absolute summability of polynomially weighted coefficients and the corresponding polynomial angular derivative bounds justify the Sommerfeld limit uniformly on the real sphere. Small finitely many degrees cause no issue. The trace is f. Uniqueness follows by projecting an outgoing solution onto spherical harmonics: each radial coefficient is a multiple of h_l, and the nonzero value h_l(a) determines that multiple. The same argument applies to nonaxisymmetric outgoing differences, since all harmonics of degree l have the same radial equation.


# A physical test of the entire-angular nonlinear restriction

This example uses actual sound-soft scattering by translated balls for the original coefficient-one plane. It is a counterexample to an intermediate regularity inference, not a pair with identical far fields.

# proposition prop:entire-coefficient-jets-can-leave-entire-space

## statement

At wavenumber1 choose the seed radius $0<a<1$ and let $w_0$ be the physical scattered field of the ball centered at0 for $p(x)=e^{ix\cdot d}$. For real t let $D_t$ be the same ball translated to center td. Its physical scattered field is

\[
 w_t(x)=e^{it}w_0(x-td).
\tag{50}
\]

Fix a centered observation sphere of radius $R>2a$. For sufficiently small real t, the trace $f_t(\mu)=w_t(R\omega)$ is real analytic in $\mu=\omega\cdot d$ and depends analytically on t with values in each $C^m(S^2)$. Every Taylor coefficient at t0 is entire in the complex variable mu, and its outgoing field coefficient is smooth at every positive centered radius. Nevertheless, for every nonzero such t, the exact trace f_t is not entire in mu.

Thus a genuine analytic-parameter physical obstacle family may have entire angular coefficients at every formal order while its exact field instantly leaves that entire-angular space. An exact deformation sought after C9 must not be required to remain in that space without an independent justification.

## proof

Set f(mu)=-exp(i a mu) and define w_0=E_a f by the preceding outgoing-extension lemma. Its total field exp(i x dot d)+w_0 vanishes on the sphere r=a, so exterior Dirichlet uniqueness makes it the physical scattered field for the ball. The lemma gives its continuation to every positive radius with entire angular dependence and fixed radial derivatives.

This continuation has a nonremovable singularity at0. Its degree-zero inner trace coefficient is $-\sin(a)/a$, the average of $-e^{ia\mu}$. Since $0<a<1$, this is nonzero; multiplying it by $h_0(r)/h_0(a)$ produces a nonzero $1/r$ pole. If w_0 extended smoothly across0 then its spherical average would remain bounded, contrary to that coefficient. No claim that its whole singularity has finite order is needed.

Translation covariance proves(50): the translated total field $e^{it}[p(x-td)+w_0(x-td)]$ has incident part exactly p(x), has zero trace on the translated ball, and is outgoing after subtraction of p. Exterior Dirichlet uniqueness identifies it with the physical solution. Its continuation is smooth on all of $\mathbb R^3\setminus\{td\}$ and has a nonremovable singularity at td.

Differentiating(50) at zero gives $(i-\partial_d)^n w_0$ for derivative order n. In centered axisymmetric coordinates,

\[
 \partial_d=\mu\partial_r+\frac{1-\mu^2}{r}\partial_\mu.
\]

This operation preserves entire angular dependence at every fixed positive radius and smoothness on every compact punctured annulus. The derivative fields are outgoing as well, either by differentiating the translated far-field expansion or the uniform outgoing estimates. Hence every formal Taylor coefficient has all the stated entire-angular properties.

Analytic parameter dependence on the real observation sphere can be checked directly from the same convergent expansion. For complex t with |t|<R, the translated squared radius is $R^2-2R\mu t+t^2$; for real mu in[-1,1] its zeros in t have modulus R. On a smaller disk it has a holomorphic square root bounded away from zero, and the translated angular coordinate $(R\mu-t)/(R^2-2R\mu t+t^2)^{1/2}$ stays in a complex compact set. The faster-than-exponential coefficients therefore give uniform holomorphic dependence on t, also after any fixed number of real angular derivatives. On a still smaller real interval the observation sphere is outside every translated ball. This proves the claimed analyticity into each C^m space and the ordinary real analyticity of each trace.

Suppose for a nonzero real t that f_t were entire. The outgoing-extension lemma, now on the centered sphere R, would produce an outgoing Helmholtz field E_R f_t smooth at every x!=0. It agrees with w_t outside that sphere by uniqueness of the outgoing spherical Dirichlet problem. Both fields solve Helmholtz on the connected set $\mathbb R^3\setminus\{0,td\}$, so analytic unique continuation makes them agree there. Since td!=0, E_R f_t is smooth in a neighborhood of td and would make the singularity of w_t at td removable. This contradicts its established nonremovability. Therefore f_t is not entire.

For general fixed k the exact translation formula is $w_t(x)=e^{ikt}w_0(x-td)$ when the physical translation is td; equivalently scale the normalized construction by y=kx. The incident amplitude remains exactly one. The actual far-field law is $A_t(\omega)=e^{ikt(1-\omega\cdot d)}A_0(\omega)$, so these translated balls are not offered as an equal-data pair.



# Exact removal of the leading radial derivative from the quadratic phase source

This is a fresh author-derived calculation for the physical spherical linearization. It uses the full outgoing Dirichlet-to-Neumann operator, not a truncated symbolic model. The calculation improves the second-order source after a real change of the second displacement variable. It is not an all-order estimate or an existence theorem.

# lemma lem:spherical-phase-commutator

## statement

Fix r>0 and let T_r be the exact outgoing Dirichlet-to-Neumann operator on that sphere, diagonal with entries $\tau_\ell=h_\ell'(r)/h_\ell(r)$. Let g be a fixed complex polynomial in $\mu=\omega\cdot d$, nonzero on the real sphere. For real axisymmetric h, the real operator

\[
 C_g h=\operatorname{Im}\left(\frac{T_r(gh)}g\right)
\tag{51}
\]

extends boundedly from real $L^2(S^2)$ to itself. In particular its leading order-one radial derivative cancels exactly. It obeys corresponding fixed Sobolev bounds, with no positive derivative loss.

## proof

Write $T_r=T_r^{\rm R}+iT_r^{\rm I}$, with real diagonal entries. The normalized-Hankel lemma above gives

\[
 \operatorname{Re}\tau_\ell=-(\ell+1)/r+o(1),
 \qquad \operatorname{Im}\tau_\ell=1/(r^2|h_\ell(r)|^2).
\]

The latter coefficients decrease faster than any inverse polynomial, so $T_r^{\rm I}$ is smoothing. Since h is real, $T_r^{\rm R}h$ is real. Commuting multiplication by g gives the exact identity

\[
 |g|^2 C_g h
 =\operatorname{Im}\{\overline g[T_r^{\rm R},M_g]h\}
  +\operatorname{Re}\{\overline g T_r^{\rm I}(gh)\}.
\tag{52}
\]

If g has degree m, multiplication by g has bandwidth m in the Legendre basis. The commutator entry with row l and column j is $(\operatorname{Re}\tau_l-\operatorname{Re}\tau_j)(M_g)_{lj}$ and vanishes for |l-j|>m. Within those bands the eigenvalue difference is uniformly bounded, by the displayed asymptotic and finitely many low values. Matrix entries of $M_g$ are uniformly bounded by its L2 operator norm. Finite bandwidth therefore makes the commutator bounded on L2, by the row and column sum bound. The same argument with weights $(1+l)^s$, whose ratios are bounded on the fixed bands, gives every fixed Sobolev bound. The smoothing term has these bounds as well. Finally multiplication by the smooth real-sphere functions $\overline g$ and $|g|^{-2}$ is bounded on all fixed Sobolev spaces. This proves(51)--(52).

# proposition prop:quadratic-good-displacement

## statement

Let U_0 be a smooth complex Helmholtz field vanishing on a sphere of radius $r_j$, and assume that its radial derivative $g_j=\partial_r U_0|_{r_j}$ is a polynomial in mu nonzero on the real sphere. Let a first total perturbation $V_1=p+w_1$ satisfy the real displacement condition $V_1|_{r_j}=-g_j h_j$, with w_1 outgoing. Write

\[
 Q_j p=\partial_r p|_{r_j}-T_{r_j}(p|_{r_j}),\qquad
 B_j h=\operatorname{Re}\left(\frac{T_{r_j}(g_jh)}{g_j}\right),
\]
\[
 \widetilde H_j=H_j-2h_j B_jh_j-2h_j^2/r_j.
\tag{53}
\]

Then the exact second-order trace equation

\[
 V_2|_{r_j}+g_jH_j+2h_j\partial_rV_1|_{r_j}
              -2g_jh_j^2/r_j=0
\]

is equivalent to

\[
 V_2|_{r_j}+g_j\widetilde H_j
       +2h_j Q_jp-2i g_jh_j C_{g_j}h_j=0.
\tag{54}
\]

The last two source terms contain no positive derivative loss in h_j in the standard product estimate with one L-infinity factor and one L2 factor; on a fixed Sobolev algebra they are bounded quadratic expressions and a bounded linear expression. The transformed second displacement is real. Both transformed boundary equations still have the same linearized two-sphere operator after elimination of the outgoing second field.

## proof

The outgoing part obeys $\partial_r w_1=T_{r_j}w_1$ at either sphere. Since $w_1=-g_jh_j-p$ there,

\[
 \partial_rV_1=Q_jp-T_{r_j}(g_jh_j).
\]

On a zero sphere, the tangential Laplacian of U_0 vanishes and the Helmholtz equation gives partial_r^2 U_0=-2g_j/r_j; this justifies the original second-order trace formula by twice differentiating a radial graph. Substitute the displayed normal derivative into that second-order equation and decompose $T_{r_j}(g_jh_j)/g_j=B_jh_j+iC_{g_j}h_j$. The real multiple of g_j is absorbed exactly by(53), leaving(54). All changes are real changes of H_j, hence reversible for a fixed first displacement. By hypothesis g_j is a complex polynomial nonzero on the real sphere, so the preceding lemma applies. For example

\[
 \|h_j C_{g_j}h_j\|_2\leq\|h_j\|_\infty\|C_{g_j}h_j\|_2
 \leq C\|h_j\|_\infty\|h_j\|_2.
\]

The fixed function Q_jp is smooth. On a Sobolev space $H^s(S^2)$ with s>1, multiplication is bounded, and the order-zero estimate gives the stated algebra bound. The same linear trace eliminations apply to the transformed real displacements, since only the inhomogeneous source has changed.

For the homotopy used in C9, $V_1$ also includes a multiple of the seed and possible seed-parameter derivatives. Those finite-mode Helmholtz terms simply contribute their corresponding known $Q_j$ mismatch when one splits $V_1$ into its regular incident part and outgoing part. Formula(54) applies verbatim with p replaced by that exact first incident perturbation. No incident term is silently discarded.


# theorem thm:physical-angular-class-and-quadratic-phase-structure

## statement

Fix the original k>0 and d in S^2. The following two scoped results hold, with normalized wavenumber1 formulas and their exact dilation to the original k supplied in the proof.

(1) A physical coefficient-one plane-scattering family of balls translated along d has scattered traces on a fixed enclosing centered sphere that depend analytically on the translation parameter in every C^m norm. Every Taylor coefficient at zero is entire in centered angular mu and extends as an outgoing coefficient field to every positive centered radius. For every nonzero sufficiently small translation, the exact angular trace is not entire. The balls remain admissible. They are not asserted to have equal far fields.

(2) For the exact outgoing spherical Dirichlet-to-Neumann map T_r and any complex polynomial g(mu) nonzero on the real sphere, C_g h=Im(T_r(g h)/g), initially for real smooth axisymmetric h, extends boundedly on real L2 and each fixed Sobolev space with no positive derivative loss. If a Helmholtz seed vanishes on that sphere with radial derivative g and a first total perturbation q+w (q regular, w outgoing) has trace -g h, then the real second-displacement change Htilde=H-2h Re(T_r(g h)/g)-2h²/r transforms its second-order boundary equation exactly into V2+g Htilde+2h Q_r q-2i g h C_g h=0, where Q_r q=partial_r q-T_r q. Its displayed phase source has the stated order-zero product bounds. The same formula applies at each of two seed spheres and leaves their linearized elimination unchanged.

The real change of H contains an order-one operator; no integrated coordinate transformation, nonlinear inverse, exact nonzero-parameter pair, pure-plane continuation, or terminal A/B is claimed.

## proof

The translated-ball proposition proves(1), including incident amplitude one, radiation, analyticity of each ball, and connected exterior. The commutator lemma and the exact second-displacement calculation prove(2) at wavenumber1. In that calculation replace p by the stated regular incident q; its derivation uses only the identity partial_r(q+w)=Q_r q+T_r(q+w), so no plane-specific restriction is needed. For two zero spheres apply the same real change independently to their second displacements; the linear trace and propagation terms are unchanged.

For the original k, use y=kx. Spherical outgoing functions become h_l(k r), with the same order-one real leading term -(l+1)/r and a smoothing imaginary multiplier, so the commutator argument remains valid. The zero-sphere Helmholtz identity still gives partial_r² U_0=-2g/r because both U_0 and its tangential derivatives vanish there; hence the second trace formula and its real change retain exactly the stated physical form. The translated scattered field is exp(i k t) w_0(x-t d), whose incident part is exactly exp(i k x dot d). Positive dilation maps the normalized translated balls to admissible physical balls and preserves every claimed regularity property. None of these local facts proves a full nonlinear pair or the original terminal problem.


# Frozen package section: C13_phase_chart_obstruction_v1

# Complete scoped phase-chart theorem and physical inverse obstruction

This proof supplies an actual local analytic elimination of the real boundary equations, conditional geometric identities for smooth physical families, and a physical high-harmonic obstruction to finite-loss inversion of the remaining phase map. It neither constructs a nonlinear equal-data pair nor resolves terminal A/B. All needed spherical and seed calculations are supplied explicitly. No external research-paper theorem is used.

# definition def:outgoing-spherical-functions

## statement

At wavenumber1 define

\[
 h_\ell(r)=(-i)^{\ell+1}\frac{e^{ir}}r
 \sum_{m=0}^{\ell}\frac{(\ell+m)!}{m!(\ell-m)!2^m}\frac{i^m}{r^m}.
\tag{P1}
\]

Direct differentiation verifies $h_\ell''+2h_\ell'/r+(1-\ell(\ell+1)/r^2)h_\ell=0$ and $h_\ell(r)\sim(-i)^{\ell+1}e^{ir}/r$ at positive infinity. These are the outgoing spherical radial functions. Write $P_\ell$ for the Legendre polynomials, orthogonal for $d\mu/2$ with squared norm $1/(2\ell+1)$ and satisfying $|P_\ell|\leq1$ on[-1,1]. Their three-term recurrence is $(\ell+1)P_{\ell+1}=(2\ell+1)\mu P_\ell-\ell P_{\ell-1}$.

# lemma lem:normalized-hankel-estimates

## statement

For every positive r, $h_\ell(r)\ne0$. Put $d_\ell=(2\ell-1)!!$, with $d_0=1$. There are entire functions z_l such that

\[
 h_\ell(r)=-i d_\ell r^{-\ell-1}z_\ell(r),\qquad
 z_\ell(r)\longrightarrow1
\tag{P2}
\]

uniformly on every complex compact set, with convergence also of each fixed derivative. Consequently for fixed r>0

\[
 \operatorname{Re}\frac{h_\ell'(r)}{h_\ell(r)}
 =-\frac{\ell+1}{r}+o(1),\qquad
 \operatorname{Im}\frac{h_\ell'(r)}{h_\ell(r)}
 =\frac1{r^2|h_\ell(r)|^2}>0.
\tag{P3}
\]

For any fixed a>0, all sufficiently large l and all real r>=a satisfy

\[
 r\left|\frac{h_\ell(r)}{h_\ell(a)}\right|\leq2ae^a,
 \quad
 r\left|(\partial_r-i)\frac{h_\ell(r)}{h_\ell(a)}\right|
 \leq\frac{2ae^a(\ell+1)}r.
\tag{P4}
\]

## proof

Reverse the finite sum in(P1), putting j=l-m. Elementary cancellation gives

\[
 z_\ell(r)=e^{ir}\sum_{j=0}^{\ell}\alpha_{\ell j}\frac{(-ir)^j}{j!},
 \qquad
 \alpha_{\ell j}=\prod_{s=0}^{j-1}\frac{2(\ell-s)}{2\ell-s}.
\]

Every alpha lies in[0,1], and for each fixed j it tends to1 as l tends to infinity. On a complex disk, the absolute exponential series dominates uniformly. Splitting off a finite initial segment and then its uniformly small tail proves convergence to $e^{ir}e^{-ir}=1$. Cauchy estimates on a slightly larger disk give convergence of derivatives. Logarithmic differentiation proves the real-part asymptotic in(P3).

The radial ODE with real coefficients shows that $r^2\operatorname{Im}(\overline h_\ell h_\ell')$ is constant for real r>0. Its outgoing asymptotic makes the constant1. A zero of h_l would contradict this flux identity. Division gives the imaginary-part formula(P3). That formula and(P2) also show that the imaginary multipliers decay faster than every inverse polynomial in l.

For large l, (P2) gives $|h_\ell(a)|\geq(d_\ell/2)a^{-\ell-1}$. The positive absolute coefficients in(P1) imply, for r>=a,

\[
 r|h_\ell(r)|\leq\sum_{m=0}^\ell
 \frac{(\ell+m)!}{m!(\ell-m)!2^m}a^{-m}
 =d_\ell a^{-\ell}\sum_{j=0}^\ell\alpha_{\ell j}\frac{a^j}{j!}
 \leq d_\ell a^{-\ell}e^a.
\]

Applying $\partial_r-i$ to a summand removes the exponential derivative and contributes the factor -(m+1)/r. Bounding it by (l+1)/r gives the second estimate after division by the same denominator. Finitely many smaller l have their usual outgoing asymptotics and need no uniform-in-l bound.


# Explicit seed and coordinate convention

All local constructions below are auxiliary to the unchanged terminal problem. Work first at wavenumber one and put
\[
 P=\frac{-15+\sqrt{160\pi^2-375}}4,\quad
 a=-\pi+\sqrt{\pi^2+P},\quad b=a+2\pi,\quad \rho=a/b.
\]
Then $P=ab>0$, $0<a<1$, $b>6$, and
\[
 2P^2+15P+75-20\pi^2=0.
\]
For example $3<\pi<22/7$ makes $P<25/4<2\pi+1$, proving $a<1$ directly from its definition. Define $j_\ell=\operatorname{Re}h_\ell$ and $y_\ell=\operatorname{Im}h_\ell$ on the positive real axis and extend them holomorphically. The functions $j_\ell$ are the regular radial solutions: cancellation of the negative powers in the explicit formula gives their convergent regular series starting with $r^\ell/(2\ell+1)!!$. Define
\[
 f_\ell(r)=j_\ell(r)y_\ell(a)-y_\ell(r)j_\ell(a),\qquad
 Y=P_3(\mu),\quad U_0=\gamma[f_0+i v f_3Y],
\]
where $v$ is any fixed real number and $|\gamma|=1$. Both $f_0$ and $f_3$ vanish at $a,b$. Here is a direct check of the only resonance needed. The finite formula gives
\[
 j_3(s)=\frac{A(s)\sin s-B(s)\cos s}{s},\quad
 y_3(s)=\frac{-A(s)\cos s-B(s)\sin s}{s},
\]
where $A(s)=(15-6s^2)/s^3$ and $B(s)=(15-s^2)/s^2$. Since the endpoint trigonometric factors agree,
\[
 A(a)B(b)-A(b)B(a)=\frac{3(b-a)}{a^3b^3}
 [75-5(a^2+b^2)+25ab+2a^2b^2]=0.
\]
The last equality follows from $a^2+b^2=4\pi^2+2P$ and the quadratic identity for $P$. This proves the degree-three resonance. Degree zero follows from $b-a=2\pi$.

The positive flux identity proved above is exactly $j_\ell y_\ell'-j_\ell' y_\ell=r^{-2}$. Hence $f_\ell'(a)=-a^{-2}$. At a resonant degree $h_\ell(b)=p_\ell h_\ell(a)$ with real nonzero $p_\ell$, and the same Wronskian gives $f_\ell'(b)=-1/(b^2p_\ell)$. In degree zero $p_0=\rho$. In degree three $h_3(s)=-e^{is}(B(s)+iA(s))/s$. The two endpoint real vectors $(B,A)$ are proportional with opposite sign since $a<1$ and $b>6$, so $p_3<0$. With $\kappa=-\rho/p_3>0$, in the rotated coordinates $\widehat U=\bar\gamma U$ one obtains
\[
 g_a=c_a(1+i vY),\qquad g_b=c_b(1-i\kappa vY),\quad
 c_a=-a^{-2},\quad c_b=-(ab)^{-1}.
\]
These normal derivatives are nowhere zero on the real spheres. The real part of the rotated seed is the radial function $f_0$, with two simple roots as required below.

Each radial term has the exact decomposition
\[
 f_\ell(r)=-i h_\ell(a)j_\ell(r)+i j_\ell(a)h_\ell(r).
\]
Thus $U_0$ is a finite entire regular incident field plus a finite outgoing field. Both centered balls are admissible and have this common exterior total field under that auxiliary incidence. No identification of this finite incident sum with the coefficient-one plane wave is made. The fixed phase rotation is only a coordinate convention for taking real and imaginary components: it does not replace the physical field or alter its prescribed incoming coefficient.

# lemma lem:uniform-holomorphic-radial-root-chart

## statement

Let A_0(r) be holomorphic near a real r_0>0, real on the real axis, with A_0(r_0)=0 and c=A_0'(r_0)!=0. Let Omega be a bounded conjugation-invariant complex neighborhood of[-1,1]. Choose delta>0 such that the disk |r-r_0|<=2delta lies in the holomorphy region and

\[
 |A_0'(r)-c|\leq |c|/4\quad (|r-r_0|\leq2\delta).
\]

If V(r,mu) is bounded and holomorphic on that radial disk times Omega, has real values for real r,mu, and $\|V\|_\infty<|c|\delta/4$, then A=A_0+V has a unique root r=R_A(mu) within |r-r_0|<=delta/2. The root is holomorphic on Omega, real on the real interval, and satisfies

\[
 \|R_A-r_0\|_\infty\leq2\|V\|_\infty/|c|.
\]

The map from V to R_A is real analytic on this open Banach ball (complex analytic before restriction to the real-conjugation subspace). There is no loss of angular domain in this root map.

## proof

For |r-r_0|<=delta, Cauchy's derivative estimate gives $|\partial_r V|\leq\|V\|_\infty/\delta$. Define

\[
 \Phi_A(r,\mu)=r-\frac{A_0(r)+V(r,\mu)}c.
\]

Its r derivative has magnitude at most1/2 on that disk, while its displacement at r_0 is at most delta/4. It maps the closed disk of radius delta/2 into itself and is a contraction there, uniformly in mu. Iteration beginning with r_0 gives its unique fixed point, which is exactly the required root. The estimate follows from the contraction inequality at r_0. Iterates are holomorphic in mu and converge uniformly, proving holomorphy; conjugation symmetry proves reality.

The same contraction acts on the Banach space of bounded holomorphic functions on Omega. The composition map (V,R) to V(R(mu),mu) is analytic on the stated smaller radial ball: its expansion in R-r_0 has coefficients bounded by Cauchy's estimates on the larger radial disk and converges geometrically in the sup norm. Thus the iterates are analytic in V, and their locally uniform convergence gives analytic dependence. Equivalently differentiate the fixed-point equation, whose R derivative has norm at most1/2, and use its convergent Neumann inverse; the same uniform holomorphic bounds give every higher analytic derivative. No angular derivative has been taken.

# definition def:two-real-root-phase-map

## statement

Work at k1. For the actual seed $U_0=\gamma_*[f_0(r)+ivf_3(r)P_3(\mu)]$, use the auxiliary coordinates $\widehat U=\overline{\gamma_*}U$, so that

\[
 \widehat U_0=A_0+iB_0=f_0(r)+i v f_3(r)P_3(\mu).
\]

The real part A_0=f_0 has simple zeros at a and b with derivatives c_a,c_b nonzero. For a nearby actual complex field U, write the real-conjugation components A and B of the auxiliary coordinate field $\widehat U$: on real r,mu they are its real and imaginary parts, and off the real set they are their holomorphic extensions. The actual field U and its incident coefficient are unchanged; multiplication by $\overline{\gamma_*}$ is used only to define these coordinates. Restrict fields to finite product neighborhoods in complex (r,mu) containing both radial disks in the preceding lemma. Define R_a(U),R_b(U) as the two roots of A, and define the real phase residual pair

\[
 F(U)=(B(R_a(U),\mu),\ B(R_b(U),\mu)).
\tag{55}
\]

For sufficiently small field perturbations, these maps are real analytic in the indicated field sup norms, their real graphs are positive and strictly nested, and those enclosed domains are admissible. The full two-sphere zero-boundary problem for that field is locally equivalent to F(U)=0. Any prescribed incident/outgoing decomposition of U is unchanged by this elimination.

## proof

Apply the preceding root chart on disjoint radial disks about a,b, reducing their sizes if necessary to preserve positivity and separation. The imaginary component B is holomorphic on the larger radial disks, so its composition with the root graphs is analytic by the same Cauchy estimate. On the real interval the functions are real; the roots yield real analytic radial graphs. Their enclosed domains are bounded, with smooth analytic boundary and connected exterior. A vanishes on both graphs by construction, so U vanishes there exactly when both entries of F vanish. The roots are unique among nearby real graphs. This changes neither the field nor its incoming or outgoing parts.

# lemma lem:actual-fixed-flux-projection-for-phase-residual

## statement

Restrict the previous field neighborhood to actual Helmholtz fields on a region containing the moving annulus. Put

\[
 \lambda_0(f_a,f_b)=b^2c_b\int_{S^2}f_b\,d\omega
                    -a^2c_a\int_{S^2}f_a\,d\omega,
 \qquad Y_0=(0,1),
\]
\[
 \Pi_0 F=F-Y_0\lambda_0(F)/\lambda_0(Y_0).
\]

Then, after shrinking the field neighborhood in a fixed C1 norm on the real annulus if necessary,

\[
 \Pi_0 F(U)=0\quad\Longleftrightarrow\quad F(U)=0.
\tag{56}
\]

This is an actual nonlinear equivalence on the stated field neighborhood, not just a coefficientwise identity.

## proof

Both A and B solve the real-wavenumber Helmholtz equation. Green's identity in the moving annulus gives $\int_{\partial\Omega}(A\partial_\nu B-B\partial_\nu A)=0$. Since A vanishes on both root graphs, it follows that the oriented integral of $B\partial_\nu A$ is zero. Pulling the two graphs back to S2 defines a real linear functional $\lambda_U$ on the phase residuals with $\lambda_U(F(U))=0$. Its value at the seed is lambda_0, up to an irrelevant common sign convention.

If the projected residual is zero then $F(U)=sY_0$ for a real scalar s. Hence $s\lambda_U(Y_0)=0$. The latter factor is the outer integral of its normal derivative of A. At the seed this is $4\pi b^2 c_b!=0$, and by C1 continuity it remains nonzero on a sufficiently small neighborhood. Thus s=0. The reverse implication is immediate. Angular C1 control on the real sphere follows from the holomorphic bounds on a fixed complex neighborhood, so the earlier chart and this neighborhood are compatible.

# lemma lem:derivative-of-the-real-root-phase-map

## statement

For a first field variation $\dot U=\dot A+i\dot B$ at the phase-rotated seed, the graph and phase derivatives are

\[
 \dot R_j=-\dot A_j/c_j,
 \qquad \dot F_j=\dot B_j-(d_j/c_j)Y\dot A_j,
\]

where $\partial_r B_0|_{r_j}=d_jY$. If dotF=0 and a second field variation is specified, the second phase variation has the exact form

\[
 \ddot F_j=\ddot B_j-(d_j/c_j)Y\ddot A_j
 +2\dot R_j\left(\partial_r\dot B_j-(d_j/c_j)Y\partial_r\dot A_j\right).
\tag{57}
\]

## proof

Differentiate A(R_j,mu)=0 and B(R_j,mu). The first formulas follow immediately. At second order eliminate ddotR using the twice-differentiated A equation. The remaining pure quadratic radial term is $\dot R_j^2(B_0''-(d_j/c_j)Y A_0'')$. At a zero sphere the radial Helmholtz equation gives $A_0''=-2c_j/r_j$ and $B_0''=-2d_jY/r_j$, so this term is exactly zero. This yields(57). The first-order zero condition identifies these graph derivatives with the original common-boundary first displacements.


# proposition prop:normal-phase-and-weighted-velocity-evolution

## statement

Let Gamma_t be a smooth moving closed sound-soft boundary, parametrized with velocity $\partial_t X=h\nu$ and surface Jacobian J relative to fixed reference coordinates. The normal points from the obstacle into the exterior; let $\mathcal H=\operatorname{div}_\Gamma\nu$ be the sum of its principal curvatures. Suppose $U_t=I_t+w_t$ is a physical Helmholtz family at fixed real k, with w_t outgoing and $U_t|_{\Gamma_t}=0$. Assume enough joint smoothness for two time derivatives and all displayed spatial derivatives, and that the first two Eulerian derivatives of w_t are outgoing in the instantaneous exterior. At a time under consideration suppose $g=\partial_\nu U$ is nonzero on the boundary. Dots on boundary quantities mean material derivatives. Put $q=\partial_t I_t$ and

\[
 Qq=\partial_\nu q-Tq,\quad
 B_g h=\operatorname{Re}\frac{T(gh)}g,\quad
 C_g h=\operatorname{Im}\frac{T(gh)}g,
\]

where T is the outgoing Dirichlet-to-Neumann map of the instantaneous exterior domain. Then

\[
 \dot g=Qq-T(gh)-\mathcal Hgh,\qquad
 \dot J=\mathcal HhJ,
\tag{58}
\]
\[
 \dot\theta=\operatorname{Im}(Qq/g)-C_g h,
 \quad \theta=\arg g\text{ with any locally chosen phase},
\tag{59}
\]

and for the real weighted normal velocity $m=h|g|^2J$,

\[
 \frac{\dot m}{|g|^2J}
 =\dot h-2h B_g h-\mathcal Hh^2
                  +2h\operatorname{Re}(Qq/g).
\tag{60}
\]

At a reference sphere, normal motion and radial graph motion have the same first speed and normal second acceleration. Thus $\dot h=H$, $\mathcal H=2/r$, and the real change $\widetilde H=H-2hB_g h-2h^2/r$ is exactly

\[
 \widetilde H=\frac{\dot m}{|g|^2J}-2h\operatorname{Re}(Qq/g).
\tag{61}
\]

More generally, on any such moving boundary its second-order boundary equation, with $V_2=\partial_t^2U$ the Eulerian second derivative, can be written

\[
 V_2+g\frac{\dot m}{|g|^2J}+2i g h\dot\theta=0.
\tag{62}
\]

## proof

Let V be the Eulerian first field derivative. Differentiating the zero boundary condition gives $V=-gh$ on Gamma. Because $V=q$ plus an outgoing field, its normal derivative is $\partial_\nu V=Qq+TV=Qq-T(gh)$.

Differentiate $g=\nu\cdot\nabla U$ along the normal motion. The derivative of the unit normal is tangent, while $\nabla U=g\nu$ on a zero Dirichlet boundary, so their scalar product vanishes. The remaining terms give $\dot g=\partial_\nu V+h\partial_\nu^2U$. In normal coordinates, Helmholtz and the zero tangential trace give $\partial_\nu^2U=-\mathcal H g$, since U and its surface Laplacian vanish. This proves the first identity(58).

For the Jacobian identity, choose any local reference coordinates y^alpha. The induced metric is $G_{\alpha\beta}=\partial_\alpha X\cdot\partial_\beta X$. Its derivative under $\partial_tX=h\nu$ is $\dot G_{\alpha\beta}=h(\partial_\alpha\nu\cdot\partial_\beta X+\partial_\beta\nu\cdot\partial_\alpha X)$; derivatives of h multiply a normal vector orthogonal to the surface tangents. Hence $\dot J/J=(1/2)\operatorname{tr}(G^{-1}\dot G)=h\operatorname{div}_\Gamma\nu$. This proves the second identity and fixes its sign convention (an outward expanding sphere has increasing area).

Taking imaginary and real parts of $\dot g/g$ proves(59) and

\[
 \partial_t\log|g|=\operatorname{Re}(Qq/g)-B_g h-\mathcal Hh.
\]

Differentiate $m=h|g|^2J$ and substitute these two logarithmic derivatives to obtain(60), without dividing by h. On a reference sphere, the difference between a radial graph path and a normal parametrization has only tangential second acceleration; the zero-boundary gradient is normal, so the second trace formula depends only on H. Substituting $\mathcal H=2/r$ gives(61), where $\widetilde H=H-2hB_g h-2h^2/r$.

For completeness, derive(62) directly without relying on a previously proved second-order formula. Twice differentiating $U_t(X(t,y))=0$ gives

\[
 V_2+2h\partial_\nu V+\dot h\,g+h^2\partial_\nu^2U=0.
\]

Indeed $X_{tt}=\dot h\nu+h\dot\nu$, and its tangential part pairs to zero with $\nabla U=g\nu$. Substitute $\partial_\nu V=Qq-T(gh)$ and $\partial_\nu^2U=-\mathcal H g$ to obtain

\[
 V_2+g(\dot h-2hB_g h-\mathcal Hh^2)
                 +2hQq-2igh C_g h=0.
\]

Using(60), the real incident terms cancel and the last imaginary term becomes $2igh[\operatorname{Im}(Qq/g)-C_g h]=2igh\dot\theta$. This proves(62) on the general instantaneous boundary.


# definition def:analytic-spectral-norms

## statement

Use normalized spherical area and the real orthonormal axisymmetric basis $\psi_\ell=\sqrt{2\ell+1}P_\ell(\mu)$. For $s,\sigma\in\mathbb R$, define on coefficient sequences

\[
 \|h\|_{s,\sigma}^2=\sum_{\ell\geq0}(1+\ell)^{2s}e^{2\sigma\ell}|h_\ell|^2.
\tag{63}
\]

The completion is denoted $\mathcal H^s_\sigma$. At $\sigma=0$ it is a Sobolev sequence norm equivalent to the usual axisymmetric spherical $H^s$ norm. Positive $\sigma$ imposes exponential angular regularity. All test functions used below are real polynomials, so they belong to every such space.

Suppose a complex Helmholtz seed vanishes at two spheres $a<b$ and, after a fixed unit phase rotation used only for coordinates, has derivatives

\[
 g_a=c_a(1+i\alpha Y),\qquad g_b=c_b(1+i\beta Y),
 \quad Y=P_3(\mu),\quad c_a c_b\ne0,
\tag{64}
\]

with $c_a,c_b,\alpha,\beta$ real. This includes the exact degree-zero/degree-three seed with $\alpha=v$, $\beta=-\kappa v$.

# lemma lem:actual-coupled-phase-linearization

## statement

For a polynomial $f=\sum f_\ell\psi_\ell$, define its finite outgoing field by $E_a f(r,\mu)=\sum f_\ell h_\ell(r)\psi_\ell(\mu)/h_\ell(a)$. Its trace at $b$ is $\mathcal P f$, with diagonal entries $p_\ell=h_\ell(b)/h_\ell(a)$. All formulas in this lemma use the rotated field coordinates. Given a real polynomial $h$, put $V_h=E_a(-g_a h)$. The corresponding unrotated physical outgoing variation is $\gamma V_h$. The first derivative of the inner phase residual in the scalar real-root chart is zero. The outer phase derivative is

\[
 Lh=-\operatorname{Im}\mathcal P(g_a h)
                  +\beta Y\operatorname{Re}\mathcal P(g_a h).
\tag{65}
\]

These variations have zero incident derivative. They are legitimate directions of the actual analytic field chart: for each fixed $h$, $U_0+\varepsilon\gamma V_h$ lies in that chart for sufficiently small real $\varepsilon$. The candidate graphs given by the chart are actual positive strictly nested analytic graphs. Only their inner phase derivative vanishes; their exact phase residuals are not asserted to vanish.

## proof

The inner trace is $-g_a h$, whose real and imaginary parts are $-c_a h$ and $-c_a\alpha Yh$. The derivative of its real root is therefore $h$. Its phase derivative is $-c_a\alpha Yh+\alpha Yc_a h=0$. At the outer sphere the trace is $-\mathcal P(g_a h)$. Applying the outer phase derivative $\dot B-\beta Y\dot A$ gives(65). Since $g_a h$ is a polynomial, its outgoing extension is a finite sum of outgoing spherical waves and is holomorphic at every positive radius in both independent variables $(r,\mu)$. On each fixed product neighborhood it has finite norm. Thus a sufficiently small scalar multiple is in the actual chart. Multiplying it by the fixed unit phase gives the physical variation and changes no incident part.

# lemma lem:unavoidable-fixed-analytic-width-loss

## statement

Put $\rho=a/b$ and $\eta=\log(b/a)>0$. For any real $s,t,\sigma,\tau$ with $\tau-\sigma<\eta$, the exact operator(65) extends compactly from $\mathcal H^s_\sigma$ to $\mathcal H^t_\tau$. More precisely, for

\[
 e_n=(1+n)^{-s}e^{-\sigma n}\psi_n
\]

one has

\[
 \|e_n\|_{s,\sigma}=1,\qquad
 \|Le_n\|_{t,\tau}\leq C(1+n)^{t-s}
                      e^{-(\eta+\sigma-\tau)n}.
\tag{66}
\]

The same obstruction survives any finite number of scalar gauges, any finite collection of added scalar control columns, and any bounded invertible linear changes of the specified input and output norms. Specifically, if $\Lambda_1,\ldots,\Lambda_m$ are continuous real linear functionals on $\mathcal H^s_\sigma$, there are real polynomials $u_N$ of unit input norm, supported in degrees $N,\ldots,N+m$, for which every $\Lambda_j(u_N)=0$ and $\|Lu_N\|_{t,\tau}\to0$. Hence no bounded linear left inverse on this gauged subspace, and no norm estimate with any fixed finite Sobolev loss when $\sigma=\tau$, is possible.

The conclusion is a necessary obstruction only. It asserts neither a bounded inverse at the threshold $\tau-\sigma=\eta$ nor nonlinear nonexistence.

## proof

The explicit finite Hankel formula gives

\[
 h_\ell(r)=-i(2\ell-1)!!\,r^{-\ell-1}z_\ell(r),
 \qquad z_\ell(r)\to1
\]

at every fixed positive radius. Consequently $p_\ell=\rho^{\ell+1}z_\ell(b)/z_\ell(a)$ and

\[
 |p_\ell|\leq C_0\rho^\ell\quad(\ell\geq0).
\tag{67}
\]

The finitely many initial indices are absorbed into $C_0$, since their denominators do not vanish. Multiplication by $Y$ has bandwidth three in the Legendre basis. Its matrix coefficients have absolute value at most $\|Y\|_\infty\leq1$, by orthonormality. Formula(65) has two such multiplications and a diagonal propagation, so its matrix has bandwidth at most six. For a contributing entry $L_{\ell n}$ every propagation index differs from $n$ by at most three. Thus

\[
 L_{\ell n}=0\ (|\ell-n|>6),\qquad
 |L_{\ell n}|\leq C_1\rho^n.
\tag{68}
\]

Constants absorb the finite factors $\rho^{-3}$, the number of bands, and the coefficients in(64). The polynomial and exponential output weights at $\ell$ differ from their values at $n$ by bounded factors on these finitely many bands, proving(66). Conjugating by the two diagonal norm weights yields finitely many weighted shifts whose coefficients tend to zero, because the remaining exponential has strictly negative exponent. Truncating each such shift to finitely many columns gives operator-norm convergence to a finite-rank operator. This proves compactness directly.

The $m+1$ dimensional real span of $e_N,\ldots,e_{N+m}$ has a nonzero intersection with the common kernel of the $m$ functionals. Choose a unit vector $u_N$ in that intersection. The uniform version of(66) on this fixed-length block, followed by Cauchy--Schwarz, makes its output norm tend to zero. Therefore an estimate $\|u\|_{s,\sigma}\leq C\|Lu\|_{t,\tau}$ on this subspace is impossible. Adding finitely many scalar control columns produces a map $(u,c)\mapsto Lu+Bc$; take the same $u_N$ and $c=0$. Adding the gauges as output coordinates also does nothing since they vanish. Bounded invertible coordinate changes preserve this contradiction by their upper and lower norm bounds. This covers finite controls without assuming that the controls themselves annihilate high modes.

Finally, when $\sigma=\tau$, the strictly decaying exponential dominates every fixed choice of $t-s$. Thus no fixed finite derivative loss restores the lower estimate.

# lemma lem:no-differentiable-inverse-in-these-norms

## statement

Suppose a nonlinear reduced physical phase map is differentiable at the seed in one of the norm pairs of the preceding lemma, with derivative $L$ on the zero-incident directions(65), with or without the stated finite gauges and controls. It cannot have a differentiable local inverse whose derivative is bounded in those norms. The same applies after a differentiable change of coordinates having bounded invertible derivative in those norms.

## proof

The chain rule for an inverse gives a bounded left inverse to the derivative on those directions. Applying it to $u_N$ would give $1\leq C\|Lu_N\|_{t,\tau}\to0$, a contradiction. This is an implication conditional on the indicated norm differentiability; it does not presume the nonlinear phase map is defined between every one of these completed sequence spaces. The actual polynomial field directions used to derive its derivative were already constructed above.


# lemma lem:fixed-target-dilation-and-scope

## statement

All local statements above transfer exactly to the original fixed $k>0,d$ by $y=kx$, with physical seed radii $a/k,b/k$. The logarithmic propagation loss remains $\eta=\log(b/a)$. A unit-phase rotation used as a coordinate convention changes no physical incident field. The conditional material identities were already stated for arbitrary fixed real $k$.

## proof

If $U(y)$ solves $(\Delta_y+1)U=0$, then $U(kx)$ solves $(\Delta_x+k^2)U(kx)=0$. The outgoing finite radial factors become $h_\ell(k|x|)$; since $\partial_{r_x}=k\partial_{r_y}$, their radiation condition has exactly the original wavenumber. Physical root radii and first displacements are the dimensionless ones divided by $k$, and normal derivatives are multiplied by $k$, so their products in each first boundary equation are unchanged. Propagation entries remain $h_\ell(b)/h_\ell(a)$, and their ratio of geometric radii is still $a/b$. Norm bounds acquire only fixed nonzero constants, which cannot remove the singular sequences. Dilation takes the positive nested analytic graphs to positive nested analytic graphs and preserves boundedness and connected exteriors. Throughout $\mu=\widehat x\cdot d$ uses the originally prescribed direction.

If the incident homotopy includes the term $e^{iy\cdot d}$, the same pullback gives exactly $e^{ikx\cdot d}$ with coefficient one. The coordinate components $A,B$ of $\bar\gamma U$ are used only to locate zeros and take derivatives; the physical field remains $U$. These observations do not remove the finite auxiliary incident part of the annular seed or show exact equal far fields for a pure-plane pair.

# theorem thm:actual-phase-chart-and-unavoidable-propagation-loss

## statement

For the explicit degree-zero/degree-three annular seed with any fixed real amplitude v and unit complex phase, normalized radii $a=-\pi+\sqrt{\pi^2+P}$, $b=a+2\pi$, $P=(-15+\sqrt{160\pi^2-375})/4$, and its exact dilation to the originally fixed k>0,d, the following scoped conclusions hold.

1. On sufficiently small fixed finite complex radial and angular field neighborhoods, the two real boundary equations have unique real analytic radial roots. The roots and the two remaining imaginary phase residuals depend real analytically on the field, with no angular-domain loss in the root construction. For actual Helmholtz fields on the moving annulus, vanishing of a fixed codimension-one projection of the phase residuals is equivalent to their full vanishing. The candidate graphs are positive, strictly nested, and bound admissible real analytic obstacles. Any given incident/outgoing decomposition is unchanged.

2. For any sufficiently smooth normal motion of a physical zero-Dirichlet boundary with nonvanishing complex normal derivative g, normal speed h, and surface Jacobian J, put $q=\partial_t I$, $Qq=\partial_\nu q-Tq$, $B_g h=\operatorname{Re}(T(gh)/g)$, $C_g h=\operatorname{Im}(T(gh)/g)$, $\mathcal H=\operatorname{div}_\Gamma\nu$, and $m=h|g|^2J$, where T is the instantaneous outgoing Dirichlet-to-Neumann map. With material dots and $V_2=\partial_t^2U$ the Eulerian second derivative, the exact identities are $\dot g=Qq-T(gh)-\mathcal Hgh$, $\dot J=\mathcal HhJ$, $\dot\theta=\operatorname{Im}(Qq/g)-C_g h$, $\dot m/(|g|^2J)=\dot h-2h B_g h-\mathcal Hh^2+2h\operatorname{Re}(Qq/g)$, and $V_2+g\dot m/(|g|^2J)+2igh\dot\theta=0$. At a sphere this identifies the quadratic real displacement change with an actual material density. These identities are conditional on a smooth physical family and do not assert its existence.

3. In the real-root chart at the seed, the actual outgoing zero-incident variations $E_a(-g_a h)$ in rotated coordinates (physical variations $\gamma E_a(-g_a h)$), for real polynomial h, have zero inner phase derivative and outer phase derivative Lh=-Im P(g_a h)+beta Y Re P(g_a h). Use $\|h\|_{s,\sigma}^2=\sum_{\ell\geq0}(1+\ell)^{2s}e^{2\sigma\ell}|h_\ell|^2$ in the normalized orthonormal Legendre basis. For every real spectral norm pair $\mathcal H^s_\sigma$ to $\mathcal H^t_\tau$ with $\tau-\sigma<\log(b/a)$, this operator is compact and has real polynomial unit input sequences with output tending to zero, even after imposing arbitrarily many fixed finite scalar gauges. Consequently finite control columns and bounded invertible coordinate changes cannot yield a bounded left inverse, and a differentiable nonlinear inverse with bounded derivative in those norms is impossible whenever the corresponding nonlinear map is defined and differentiable there. This includes every fixed finite Sobolev loss at equal exponential weights.

These conclusions establish an actual local geometric reduction and an exact physical obstruction to finite-loss coupled inversion. They do not exclude inversion in more singular or geometry-dependent analytic spaces, do not integrate the formal or smooth-flat annular family into an exact nonlinear equal-data family, do not eliminate the auxiliary incident modes, and do not resolve terminal alternative A or B.

## proof

The elementary spherical and seed calculations construct the stated auxiliary Helmholtz seed and its two nowhere-zero derivative polynomials. The uniform root lemma applied to its radial real part at each simple zero proves the actual analytic chart, and the Green identity proves the fixed-flux equivalence. The direct differentiation and induced-metric calculation prove the material density identities, including the general second trace identity. The actual outgoing polynomial variations yield exactly the linear map L, and the finite-band propagation estimate constructs the claimed singular sequences and proves all finite-gauge, finite-control, and bounded-coordinate invariances. The chain rule proves the nonlinear inverse obstruction in the stated norm setting. The preceding dilation lemma gives the fixed-target scaling and admissibility checks. All conclusions retain the explicit local and auxiliary-incidence scope stated here.


# Frozen author-only purity chain

# Pure-incidence separation and a compactness alternative

These are author-derived consequences of exact spherical scattering and the exterior perturbation argument used in C10. They clarify two possible ways to reach the original terminal problem. Neither constructs the required sequence or global branch.

# lemma lem:plane-data-gap-at-seed-balls

## statement

At wavenumber1, with the far-field convention $u^s(r\omega)=e^{ir}A(\omega)/r+O(r^{-2})$, the prescribed coefficient-one plane produces far-field patterns for balls of radii a,b whose normalized $L^2(S^2)$ distance is greater than1. Consequently a neighborhood of this pair in the topology of smooth radial graphs has pure-plane far-field distance greater than1/2. At the original k, these bounds become1/k and1/(2k) in the corresponding convention.

## proof

In the normalized zonal basis $\psi_\ell=\sqrt{2\ell+1}P_\ell$, the incident plane has coefficients $i^\ell\sqrt{2\ell+1}j_\ell(r)$. The outgoing scattered coefficient for a ball of radius s is its negative boundary coefficient divided by $h_\ell(s)$. Since the far-field factor of $h_\ell$ is $(-i)^{\ell+1}$, the far-field coefficient is

\[
 A_\ell(s)=i\sqrt{2\ell+1}\,j_\ell(s)/h_\ell(s).
\]

Because b-a=2pi, direct substitution into the elementary degree-one formulas gives

\[
 j_1(a)y_1(b)-j_1(b)y_1(a)=\frac{a-b}{a^2b^2},
 \qquad |h_1(s)|=\frac{\sqrt{s^2+1}}{s^2}.
\]

Thus the absolute difference of the degree-one coefficients is exactly

\[
 \delta_1=\frac{\sqrt3(b-a)}{\sqrt{(1+a^2)(1+b^2)}}>1.
\]

Indeed a<1, b<7, b-a>6 give denominator less than10 and numerator greater than6sqrt3>10. For clarity, the bound b<7 follows without a numerical approximation: the increasing quadratic $2P^2+15P+75-20\pi^2$ is positive at P=5 because $\pi^2<10$, hence its positive root P is less than5. Therefore $b=\pi+\sqrt{\pi^2+P}<22/7+\sqrt{(22/7)^2+5}=7$. The full normalized L2 distance is at least this one coefficient difference. Uniform smooth-domain continuity of the physical far-field map, proved by the fixed-annulus operator perturbation in C10, gives a neighborhood with distance greater than1/2. Dilation y=kx supplies the stated common factor1/k.

# lemma lem:local-auxiliary-incidence-floor

## statement

In a sufficiently small fixed smooth-graph neighborhood of the seed balls there is a constant eta>0 such that a pair with equal physical far fields for incidence $p_d+q$ must satisfy $\|q\|_{C^1(\overline B_R)}\geq\eta$, where R contains all the obstacles and q is any Helmholtz incident field regular on a neighborhood of that ball. The same assertion with a smaller eta holds for far-field differences tending to zero.

## proof

The previous lemma gives a positive lower bound delta on the plane-data difference in this neighborhood. The uniform boundary-correction estimate from C10, applied to boundary data minus q, gives $\|A_D(q)\|_{L^2}\leq C\|q\|_{C^1(\overline B_R)}$, with C uniform for the two graph neighborhoods. The elementary trace bound from C1 to H^(1/2) is uniform because the graph parametrizations have uniform C1 bounds. Linearity gives

\[
 \delta\leq\|A_{D_a}(p_d)-A_{D_b}(p_d)\|
 \leq\|A_{D_a}(p_d+q)-A_{D_b}(p_d+q)\|+2C\|q\|_{C^1}.
\]

For exact equality take eta=delta/(2C); when the first term is at most delta/2, take eta=delta/(4C). Thus the auxiliary incidence cannot tend to zero while the geometry stays near this fixed seed pair and the discrepancy tends to zero. Multiplying a total field by a scalar does not evade this conclusion when the plane coefficient is restored to one.

# proposition prop:compactness-route-to-exact-terminal-counterexample

## statement

Suppose there is a sequence of admissible pairs $(D_{1,n},D_{2,n})$, all in a fixed ball, with the following properties. For j=1,2, their boundaries converge by C1 diffeomorphisms to smooth boundaries of admissible domains $D_{j,*}$; the diffeomorphisms extend to the exterior truncated at a common outer sphere and converge to the identity there. The symmetric-difference volumes have a positive lower bound. Let q_n solve Helmholtz on a neighborhood of the containing ball with $\|q_n\|_{C^1}\to0$. If

\[
 \|A_{D_{1,n}}(p_d+q_n)-A_{D_{2,n}}(p_d+q_n)\|_{L^2(S^2)}\to0,
\]

then the two limit domains are distinct admissible obstacles with exactly equal full complex far fields for the original coefficient-one plane. These hypotheses would therefore prove terminal alternative B. They have not been established by the annular construction.

## proof

The domain-perturbation proof in C10 works at any fixed smooth admissible limit domain. To check this extension, truncate its connected exterior at a sphere outside the common containing ball and use the same exact outgoing spherical DtN form. The trace inequality and compact H1 to L2 embedding give the same coercive-plus-compact Fredholm argument. A homogeneous solution has zero outer trace by the strictly positive imaginary DtN multipliers and zero outer normal derivative by the weak boundary condition. It vanishes in an outer collar by the local constant-coefficient Cauchy uniqueness (or analytic continuation of Helmholtz solutions), then throughout the connected exterior by unique continuation. This proves injectivity and hence bounded inversion. The C1 diffeomorphism perturbation gives uniform inversion and convergence of the solution operators exactly as in C10.

It follows that $A_{D_{j,n}}(p_d)\to A_{D_{j,*}}(p_d)$ in every smooth far-field norm, and that $A_{D_{j,n}}(q_n)\to0$. Linearity and the discrepancy assumption yield equality of the two limit far fields in L2. Far-field patterns are smooth, so this is equality at every observation direction. The limits are smooth, bounded and have connected exterior by the stated hypotheses. Convergence by the diffeomorphisms implies convergence in measure of the domains; hence their symmetric-difference volumes converge. The positive lower bound makes the two limits distinct. Incidence, k, d, amplitude and radiation have remained the original ones throughout the limit argument.

# lemma lem:normalized-auxiliary-pointwise-lower-bound

## statement

For the actual C10 incident homotopy, after restoring the plane coefficient to one, the auxiliary incident term obeys the exact bound

\[
 \|q_t\|_{C^1(\overline B_R)}\geq |q_t(0)|
          =\frac{|1-t|}{a|t|},\qquad t\ne0,
\]

for every containing ball centered at the seed center, regardless of the real amplitude v(t) and unit phase. Thus no subsequence with t tending to zero can satisfy the small-auxiliary-incidence hypothesis in the compactness proposition. This is an author-derived direct consequence of the checked seed decomposition, not a separately submitted verifier theorem.

## proof

The regular incident part of $f_0+i v f_3Y$ is $q_{0,v}=-i h_0(a)j_0(r)+v h_3(a)j_3(r)Y$. The degree-three regular solid wave vanishes at the origin, while $j_0(0)=1$ and $h_0(a)=-ie^{ia}/a$. Hence $q_{0,v}(0)=-e^{ia}/a$, independently of v. The normalized auxiliary term is $(1-t)e^{i\theta(t)}q_{0,v(t)}/t$. Taking its absolute value at zero proves the formula. Pullback by y=kx keeps the origin and the incident value fixed, so the same bound holds at the original k. No rescaling that restores the prescribed plane coefficient changes this normalized ratio.

# Exact remaining alternatives for this mechanism

One may either construct an exact nonlinear family and continue it until the auxiliary incident part vanishes, or construct the compact approximate sequence in the proposition. The second route could bypass exact correction at each intermediate parameter. It still needs simultaneous small auxiliary incidence, small full complex data discrepancy, distinct limiting geometry and an admissible smooth limit. C10 gives a small discrepancy only while its normalized auxiliary part is large; the local floor explains precisely why its existing seed neighborhood cannot supply the required sequence.


# A exact finite algebra certificate

```python
"""Exact finite algebra checks for A's moving-geometry obstruction.

Uses only standard-library integer/Fraction arithmetic. The infinite theorem
and physical scope are supplied in SCOPED_PROOF.md; this is not a PDE proof
or a floating-point residual test.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json, hashlib

def mul_real(v,c): return (v[0]*c,v[1]*c)
def sub(u,v): return (u[0]-v[0],u[1]-v[1])
def coeff(l,m):
    return Q(factorial(2*m)*factorial(l+m),2**(2*m)*factorial(m)**2*factorial(l-m))

checks=0
for r in [Q(7,10),Q(77,100),Q(1),Q(3,2),Q(7)]:
    # v_l=r exp(-ir) h_l(r); v_0=-i, v_1=-1-i/r.
    vals=[(Q(0),Q(-1)),(Q(-1),-1/r)]
    for l in range(1,24): vals.append(sub(mul_real(vals[l],Q(2*l+1)/r),vals[l-1]))
    for l,(re,im) in enumerate(vals):
        lhs=re*re+im*im
        rhs=sum((coeff(l,m)/r**(2*m) for m in range(l+1)),Q(0))
        assert lhs==rhs
        checks+=1
        for m in range(1,l+1):
            j=l-m+1
            assert coeff(l,m-1)/coeff(l,m)<=Q(1,j)

rho=Q(1,6)
band_ratio=Q(8,5)*rho+Q(6,5)*rho**2+Q(8,5)*rho**3
assert band_ratio==Q(83,270)<Q(1,3)
# pi^2<10, P<5, b>6 give a<5/6, so A(1/n)<1 for n>=10.
rows=[]
for n in [10,16,32,64,100]:
    assert Q(5,6)*(1+Q(1,n))<1
    assert (n+1)**n >= 2*n**n
    # Analytic magnitude bound yields |d_(n^2)|>2^(n-1).
    rows.append({'parameter_exact':f'1/{n}','harmonic_degree':n*n,
                 'defect_ratio_lower_bound':str(2**(n-1)-1),
                 'bound_type':'strict lower bound via exact positive Hankel magnitude lemma'})

result={'status':'EXACT_FINITE_ALGEBRA_CHECKS_PASSED',
        'finite_hankel_identities_checked':checks,
        'critical_band_ratio_upper':str(band_ratio),
        'radius_and_binomial_bounds':rows,
        'scope':'Exact finite algebra supporting the analytic infinite-mode theorem; not terminal scattering equality.',
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))

```

# Complete A scoped proof

# A author additions after the non-contributing audit freeze

This proof is scoped by SCOPED_STATEMENT.md. Its complete native packet includes
the unchanged frozen proofs in audit/SCOPED_PROOF_001.md first. The elementary
arguments below are new A work. They do not assert a terminal scattering pair.

# definition def:spaces-and-outgoing-functions

## statement

Use the notation of SCOPED_STATEMENT.md. H^s_sigma is the Hilbert space of
coefficient sequences with the displayed weighted l2 norm. Positive sigma
implies smooth angular traces. Finite harmonic sums are dense in each space.
Write E_A f for the outgoing extension with radial factors h_l(r)/h_l(A).
For finite f this is an actual outgoing Helmholtz solution for r>0. Let
d_l^0=(2l-1)!!, including d_0^0=1. The finite outgoing formula is

h_l(r)=(-i)^(l+1)e^(ir)/r sum_(m=0)^l (l+m)!/[m!(l-m)!] (i/(2r))^m.

## proof

The displayed formula satisfies the spherical radial equation by direct
substitution or its three-term recurrence, and has outgoing asymptotic
(-i)^(l+1)e^(ir)/r. The conserved radial flux is
r^2 Im(conj(h_l) h_l')=1. It follows by evaluating it at infinity, since the
real radial equation makes it constant. In particular h_l has no positive
real zero, and all transfers below are defined. The normalized formula

h_l(r)=-i*d_l^0*r^(-l-1)*z_l(r),
z_l(r)=e^(ir) sum_(j=0)^l alpha_(l,j)(-ir)^j/j!,
alpha_(l,j)=product_(u=0)^(j-1) 2(l-u)/(2l-u),

follows by reversing that finite sum. Each alpha is in [0,1] and tends to
one for fixed j. Extending it by zero for j>l and comparing with the absolute
exponential series proves z_l->1 locally uniformly on the complex plane.
Cauchy estimates prove convergence of each fixed derivative as well.
These are elementary identities; DLMF 10.49 is a normalization comparison,
not an unproved research-theorem dependency.

# lemma lem:positive-hankel-magnitude-polynomial

## statement

For r>0 and l>=0,

|h_l(r)|^2 = r^(-2) sum_(m=0)^l C_(l,m) r^(-2m),
C_(l,m)=(2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!].

Consequently 1<=|z_l(r)|^2<=exp(r^2), for all l and r>0.

## proof

Put w=r h_l and H=|w|^2 on the real axis. Since
w''+(1-l(l+1)/r^2)w=0, differentiating H three times gives

H'''+4(1-l(l+1)/r^2)H'+4l(l+1)r^(-3)H=0.

The finite formula for w is e^(ir) times a polynomial in i/r with real
coefficients times a unit constant. Its squared modulus is therefore an
even polynomial in 1/r with constant term 1 and degree at most 2l.
Substitution H=sum C_m r^(-2m) into the differential identity gives

C_(m+1)=[(2m+1)(l-m)(l+m+1)/(2(m+1))] C_m,
C_0=1.

Iteration yields the stated formula, with C_l=(d_l^0)^2. All coefficients
are positive. In the reversed normalized sum, the ratio of the coefficient
of r^(2j) to the coefficient of r^(2j-2), with m=l-j+1, is

C_(l,m-1)/C_(l,m)=2m/[(2m-1)(l+m)(l-m+1)] <= 1/j.

The inequality uses l+m>=2m and 2m-1>=1. Thus the j-th coefficient is at
most 1/j!, while the constant is 1. Summation proves both bounds. For l=0
the normalized sum is identically 1 and the same conclusion holds.

# lemma lem:sharp-diagonal-width-and-root-R1

## statement

For 0<A<B, P_(A,B):H^s_sigma -> H^s_(sigma+log(B/A)) is a bounded
isomorphism. It is the outgoing physical trace map on its positive-width
traces. If an entire reduced bounded operator into an infinite-dimensional
Banach space is compact, adjoining finitely many finite-rank control columns
does not give a bounded right inverse.

## proof

The l-th propagation magnitude equals
(A/B)^(l+1)|z_l(B)|/|z_l(A)|. The preceding lemma bounds its last ratio
between exp(-A^2/2) and exp(B^2/2); hence termwise weighted l2 comparison
gives two-sided norm bounds and the coefficientwise inverse. This also
checks R1 independently, including its lower bound. For positive input
width, the series for E_A f is smooth up to r=A; outward propagation only
improves convergence. The finite Hankel formula gives, for r>=A,
r|h_l(r)/h_l(A)|<=A e^A and
r|(partial_r-i)h_l(r)/h_l(A)|<=A e^A(l+1)/r,
using |z_l(A)|>=1 and reversing the positive absolute coefficients.
These estimates and exponential coefficient decay justify the uniform
Sommerfeld condition. Uniqueness follows by spherical harmonic separation.

For the right-inverse assertion, a finite-rank extension remains compact.
If K R=I for bounded R, the identity on the infinite-dimensional output
would be compact. This is impossible: the unit ball of an infinite-dimensional
Banach space is not relatively compact (successively choose unit vectors
at distance at least 1/2 from the preceding finite-dimensional spans).
Only the whole specified operator K is covered. Compactness of its
restriction to a chosen direction subspace does not suffice.

# lemma lem:critical-coupled-band-realization

## statement

For s real, sigma>=0 and v>0, L_v:H^s_sigma(real) ->
H^s_(sigma+eta)(real) is bounded Fredholm with index -3.

## proof

Conjugate the domain and range to unweighted l2 by their exact norm
isometries. Multiplication by Y=P_3 has only offsets q=l-m in {-3,-1,1,3},
with limiting coefficients m_(+/-3)=5/16 and m_(+/-1)=3/16. This follows
from the Legendre recurrence: multiplication by mu has adjacent entries
(l+1)/sqrt((2l+1)(2l+3))->1/2, and Y=(5mu^3-3mu)/2.

The conjugated operator has bandwidth six. The imaginary propagation
bands tend to zero because I_l/rho^(l+1)->0. Its real bands have limits

b_q(sigma)=v*rho*m_q*exp(sigma*q)*(1+kappa*exp(eta*q)).

The polynomial weight ratios tend to one on a fixed band, so these limits
do not depend on s. They imply boundedness. At sigma_0=-eta/2 these are
v times C7's four positive limiting bands. Their largest band is q=3, and

[b_(-3)+b_(-1)+b_1]/b_3 < 1/3.

For completeness, C7's inequality uses only 0<rho<1/6 and 1/kappa<rho:
divide by the lower bound (5rho/16)kappa*rho^(-3/2); the resulting sum is
less than (8/5)rho+(6/5)rho^2+(8/5)rho^3<83/270<1/3.
For q<3, the ratio b_q(sigma)/b_3(sigma) equals its value at sigma_0
times exp((q-3)(sigma-sigma_0)). It can only decrease as sigma increases.
Thus the same strict dominant-band bound holds for every sigma>=0.

Split input at N and output at N+3. After shifting indices, the high block
has main diagonal tending uniformly to b_3 and all remaining diagonal norms
with total limiting bound less than b_3/3. Its vanishing imaginary bands
do not change this. For sufficiently large N (depending on s,sigma,v) it
is invertible by a Neumann series. Bounded block elimination leaves an
(N+3)-by-N finite matrix and that invertible high block. Its range is
closed; subtracting finite kernel and cokernel dimensions gives index -3.
This proves the claim directly in the positive-width realization, rather
than identifying it with C7's nonphysical input width by an unbounded map.

# lemma lem:critical-augmented-seed-inverse

## statement

At the frozen transverse seed, the augmented map in item 1 of
SCOPED_STATEMENT.md is a bounded isomorphism onto the mean-zero output.

## proof

The full frozen C7/C8 proof is included before this lemma in the native
verification packet. Precisely the facts used are: A_v=W L_v W is injective
on real l2 throughout J=[5.8658,5.8660]; there is an entire-angular solution
h_* of L_(v_*)h_*=F(v_*,theta_*); and the derivatives of the two exact
compatibility conditions in v,theta have independent images at that solution.
The h_* here is the C7 shape multiplied by its nonzero real c_a if necessary;
this is the explicit normalization Lh=F. The C7 integer certificate, its
infinite Schur bound and its tail realization, and the C8 differentiated
Schur argument establish these statements. None is an added bridge hypothesis.

The embedding H^s_sigma -> H^0_(-eta/2) is continuous for sigma>=0 and
arbitrary finite s: exponential decay dominates every polynomial weight.
Also H^s_(sigma+eta) embeds continuously in H^0_(eta/2). Consequently a
kernel vector of the positive-width L_(v_*) would be a kernel vector of
the original C7 realization, hence zero. By the preceding lemma the
positive-width range has codimension three.

Row zero of L_v is exactly zero. In detail I_0=I_3=0, M has a degree-zero
row only at column 3, and R_0+kappa R_3=0, so each possible contribution
vanishes. The forcing T has zero degrees 0 and 3 by the annular resonances;
therefore F and both c_v,c_theta have zero mean. These columns are entire:
h_* and F are entire, fixed finite-band operations and propagation preserve
faster-than-every-exponential coefficient decay.

Differentiate L_v h-F(v,theta)=0 at its solution. Modulo the range of L,
the two new columns are exactly c_v and c_theta as defined in the statement.
The compatibility functions from C8 vanish on precisely the original
weighted range; their nonsingular Jacobian says these columns are independent
modulo that range. They are therefore independent modulo the smaller
positive-width range too, since any dependence there would embed into the
original one. Adjoining two independent quotient columns to the index -3
injective operator gives an injective closed-range operator with codimension
one in the full output. Its image is contained in the mean-zero subspace,
which also has codimension one, so the two coincide. It is bounded and
bijective between Banach spaces; the bounded inverse theorem gives its
bounded inverse. No bound uniform in sigma or in moving geometry is claimed.

# lemma lem:actual-moving-geometry-defect

## statement

The transfer ratios and cutoff necessary conditions in item 2 hold.

## proof

Direct multiplication of diagonal entries, with the inverse on the right,
gives

d_l=[h_l(B)h_l(a)]/[h_l(A)h_l(b)]
    =exp((l+1)delta) z_l(B)z_l(a)/[z_l(A)z_l(b)].

The last factor tends to one, uniformly for A,B in a sufficiently small
compact positive-radius neighborhood, by uniform convergence of z_l and
the nonzero limits of their denominators. A unit vector in any H^s_tau
supported in degree l is multiplied by d_l. If delta>0 its output norm,
and that under I-D, diverges. If delta<0, d_l->0, so D is a diagonal
compact operator and |1-d_l|->1. This prohibits any fixed q<1 bound on
all finite harmonic residuals, including finite resolved residuals.

If ||(I-D)g||<=q||g|| on all degrees <=N, its degree-N test gives
|1-d_N|<=q, hence 1-q<=|d_N|<=1+q. The uniform logarithmic asymptotic
log|d_N|=(N+1)delta+o(1) gives the two asserted necessary inequalities.
They apply to geometry varying with N as well, with the same uniform
o(1). They are necessary, not sufficient: phase and lower modes still
matter. In particular a fixed nonzero radius-ratio error is incompatible
with a uniform contracting seed-based corrector as N->infinity.

These are physical transfer operators on smooth concentric spheres; the
unit tests are exact finite outgoing fields. The test does not assume
that the entire nonlinear coupled phase derivative equals this block.

# lemma lem:geometry-dependent-transfer-solve

## statement

The geometry-dependent analytic inversion assertion in item 2 holds.

## proof

The stated J_t is an exact norm isometry from the moving output Hilbert
space to H^s_sigma. The conjugated physical transfer has diagonal entries

beta_l(t)=[A(t)/B(t)] z_l(B(t))/z_l(A(t)).

Real analytic A,B extend holomorphically to a small complex t disk, where
their values stay away from zero. Uniform convergence z_l->1 on those
compact radial images makes z_l(A(t)) and z_l(B(t)) uniformly bounded
above and away from zero for all sufficiently large l on a smaller disk.
For the finitely many remaining l, nonvanishing at the positive seed radii
and continuity allow another common smaller disk with the same property.
Thus beta_l and beta_l^(-1) are holomorphic and uniformly bounded there,
over all l. Cauchy's estimate gives uniform bounds for every Taylor
coefficient on a smaller disk. The resulting series converges in the
operator norm of diagonal multipliers on H^s_sigma. This proves analytic
dependence and locally uniform bounded inversion.

In particular a transported data curve J_t g(t) of a given smoothness
class has the unique solution f(t)=beta(t)^(-1)J_t g(t) of that class.
This is a fully specified solvable moving-radius trace problem; it does
not assert that the full phase residual admits the same identifications
or that its nonlinear outputs belong to this range at every step.

# lemma lem:all-width-flat-physical-correction-counterexample

## statement

The curve, exact solution and divergence asserted in item 3 exist.

## proof

First note that a<5/6: the increasing polynomial
2P^2+15P+75-20pi^2 is positive at P=5 because pi^2<10, so P<5;
and a=P/b with b>6. Thus A(t)=a(1+t)<1 for |t|<1/6, and these
inner spheres stay positive and strictly inside b.

Choose one real C-infinity bump chi supported in [-1,1] with chi(0)=1.
For n>=10 put t_n=1/n, epsilon_n=1/(10n^2), and N_n=n^2. The closed
support intervals are disjoint: their adjacent half-width sum is less
than 1/(5n^2), while t_n-t_(n+1)=1/[n(n+1)]>=1/(2n^2).
Define r(0)=0 and, for all other sufficiently small real t,

r(t)=sum_(n>=10) exp(-n^4) chi((t-t_n)/epsilon_n) psi_(n^2).

At most one term is nonzero at any t. Its j-th parameter derivative has
H^s_sigma norm at most
C_j*(10n^2)^j*(1+n^2)^s*exp(sigma*n^2-n^4).
This tends to zero faster than every power of 1/n. On each support t is
comparable with 1/n. Extending every derivative by zero at zero therefore
gives a smooth flat curve in every H^s_sigma. For explicit justification
of differentiability at zero, each extended j-th derivative is o(t), so
its difference quotient at zero equals zero and matches the next extended
derivative. Induction proves the assertion for all j. Legendre recurrence
bounds psi_(n^2) on every fixed complex disk by a polynomial times
exp(C*n^2). The identical estimate proves smooth flatness in the Frechet
space of entire functions, not just in one Hilbert space.

For each nonzero term set f_*(t)=P_(A(t),b)^(-1)r(t). This is a single
harmonic with multiplier h_(n^2)(A(t))/h_(n^2)(b). On a fixed complex
t-neighborhood of zero where A(t) is bounded away from zero, the finite
Hankel formula and its normalized form bound this multiplier and each
fixed t-derivative by C_j exp(C_j n^2). Cauchy estimates on a slightly
larger t-neighborhood justify the derivative bounds. Multiplication by
exp(-n^4), the bump derivatives and the angular disk bound still tends
to zero faster than every power of t. Hence f_* is also an entire-angular
smooth flat curve and solves the equation exactly.

E_(A(t)) f_* is an actual outgoing Helmholtz field whose outer trace is
r(t). The seed corrector E_(A(t)) P_(a,b)^(-1)r(t) is likewise an exact
outgoing field. At each t these are finite single-mode solutions; no
truncation error is hidden. As parameter curves on every compact punctured
radial/angular collar they are smooth and flat by the same bounds. They
are auxiliary Dirichlet error fields, not prescribed-incidence obstacle
total fields.

At t=t_n, the right-corrector multiplier simplifies to
d_(n^2)(t_n)=h_(n^2)(a)/h_(n^2)(a(1+1/n)). Its magnitude is at least

(1+1/n)^(n^2+1) exp(-A(t_n)^2/2)
  > (1/2)(1+1/n)^(n^2+1) >= 2^(n-1).

Here the magnitude lemma supplies the lower bound, A(t_n)<1 and e<4
give exp(-A(t_n)^2/2)>1/2, and the binomial theorem gives
(1+1/n)^n>=2. Therefore |1-d_(n^2)(t_n)|>=2^(n-1)-1. A single harmonic
has the same scalar norm ratio in every H^s_sigma, proving the displayed
bound in item 3.

For the affine map F_t, the derivative with respect to f is exactly P_t.
Writing e_m=P_t f_m-r, the iteration has the exact residual identity
e_(m+1)=(I-P_t P_0^(-1))e_m. Initially e_0=-r(t_n), a nonzero multiple
of the same harmonic, so ||e_m||=|1-d_(n^2)|^m||r(t_n)|| diverges.
The unique solution f_* is nevertheless arbitrarily small along t_n.
A cutoff >=n^2 does not change any of these identities. This is an exact
failed correction algorithm, stronger than a failure to prove contraction.

# lemma lem:root-R2-fixed-width-flatness

## statement

For every fixed finite complex angular neighborhood on which C10's
compositions are defined on a small parameter interval, its explicit
approximate traces are smooth and flat in the bounded holomorphic norm.
If a function is bounded by M on a closed Bernstein ellipse with parameter
exp(tau)>1 and holomorphic on a neighborhood, then for every sigma<tau
and finite s its H^s_sigma norm is at most C_(s,sigma,tau)M.

## proof

C10 realizes X(t) as a smooth curve in the entire-angular Frechet space.
On any prescribed compact radial collar away from zero and bounded angular
set, the Hankel quotient, all fixed radial derivatives and the angular
basis grow at most exponentially with degree. A stronger entire-angular
seminorm dominates that growth. Outgoing extension is therefore continuous
into bounded holomorphic fields on these fixed collars. On the prescribed
angular set, t z_j(t) tends to zero in sup norm; after restricting the
parameter interval the complex graphs remain in the collars. Composition
is smooth in that norm, by Cauchy derivative estimates on a larger collar.
Its parameter jets coincide with the formal zero traces of C9. Taylor's
integral remainder in this Banach space proves ||e_j(t)||<=C_N |t|^N.

For the coefficient bound, let R=exp(tau) and pull f back by
z -> (z+z^(-1))/2. This is holomorphic on the closed annulus
R^(-1)<=|z|<=R and symmetric under z->1/z. Laurent coefficient estimates
give its j-th coefficients bounded by M R^(-|j|). Pairing positive and
negative indices gives the Chebyshev expansion. Truncating at degree l-1
approximates f on [-1,1] with sup error <=2M R^(-l)/(1-R^(-1)), for l>=1.
Its inner product with psi_l is unchanged by subtracting that polynomial,
and Cauchy-Schwarz for normalized measure bounds |f_l| by the same error.
The l=0 coefficient is bounded by M. Summing the squared coefficient
bounds times (1+l)^(2s)exp(2sigma*l) proves the asserted norm estimate.

Apply this to any fixed ellipse compactly contained in the chosen angular
neighborhood. This yields flatness in each strictly smaller exponential
Legendre width. Neither the time interval nor the constants are uniform
as the ellipse grows. The conclusion is for each finite width on an
appropriate interval, not one nonzero parameter in all widths at once.

# lemma lem:root-R3-R4-and-total-width

## statement

R3, R4 and the analytic-scale bookkeeping claims hold in their explicit
abstract scopes.

## proof

For R3 take 0<sigma<eta and r_l(t)=exp(-1/t^2)exp(-sigma*l) for t!=0,
with zero at t=0. The scalar factor is smooth and flat; the fixed sequence
belongs to every H^s_tau for tau<sigma, because exponential decay dominates
polynomial weights. Thus r is smooth flat in all those spaces. Solving
exp(-eta*l)x_l=r_l determines x_l=exp(-1/t^2)exp((eta-sigma)l), which
is not in l2 at any nonzero t. This diagnoses a linear range cost only.
The stronger all-width counterexample above concerns instability of a
fixed geometric corrector, not nonmembership in the actual range.

For R4 let F:O subset X->Y be a continuously differentiable map between
Banach spaces, and suppose each segment x_n+s h_n lies in O. Integration
of the derivative along that segment, with h_n=-R_n F(x_n), gives exactly

r_(n+1)=(I-DF(x_n)R_n)r_n
 + integral_0^1 [DF(x_n+s h_n)-DF(x_n)]h_n ds.

No projection or commutation has been assumed. If DF is Lipschitz with
constant K on these segments, ||R_n r_n||<=M_n||r_n|| and the first
term is bounded by q_n||r_n||, integration gives the bound
q_n||r_n||+(K/2)M_n^2||r_n||^2. If its coefficient is <=q<1,
the residuals decay geometrically. Summability of M_n||r_n|| makes the
iterates Cauchy in complete X. If their limit belongs to O and F is
continuous there, it is a zero. Admissibility of a physical chart limit
must be proved separately; the abstract estimate cannot supply it.

Finally sigma_n=sigma_0-sum_(j<n)eta_j for nonnegative width losses.
A positive limiting width requires sum eta_j<sigma_0. Spending the same
eta=log(b/a)>0 infinitely often is impossible from finite sigma_0.
This excludes that bookkeeping scheme only. The quantifier distinction
in R2 is logical: statements on successively smaller parameter intervals
do not assert that their intersection contains a nonzero parameter.

# lemma lem:literal-physical-residual-divergence

## statement

Use the same fixed k,d and annular seed constants a,b,v_*,gamma as C7/C8.
Let q_0 be the finite entire incident part of
gamma(f_0+i v_* f_3 P_3). Put lambda(t)=exp(-1/t^2) for t!=0 and lambda(0)=0,
A(t)=a(1+lambda(t)), and I_t(x)=(1-lambda(t))q_0(kx)+lambda(t)p_d(x).
For sufficiently small real t define the genuine physical total field
U_t=U_(B_(A(t)/k),I_t), and its literal outer trace
r(t)=U_t|_(|x|=b/k), pulled back by x=(b/k)omega.

Then r(t) is an entire-angular C-infinity curve flat at zero in every H^s_sigma.
It is nonzero at each nonzero t, and every degree l>=7 is nonzero. The inner
and outer balls remain distinct smooth admissible strictly nested obstacles.
For each fixed nonzero small t, apply the fixed seed transfer correction to
the actual outer residual, using the exact affine outgoing error equation

F_t(f)=r(t)+P_(A(t),b)f,
f_0=0,
f_(m+1)=f_m-P_(a,b)^(-1)F_t(f_m).

Every finite iterate is an entire-angular trace and gives an actual outgoing
Helmholtz correction in the inner sphere exterior. Nevertheless
||F_t(f_m)||_(H^s_sigma)->infinity as m->infinity, for every fixed real s,sigma.
The same holds for any fixed spectral cutoff sufficiently large (depending
on t). The correctly geometry-adapted inverse gives a smooth entire-flat
exact solution f_*=-P_(A(t),b)^(-1)r(t) of the affine outer equation.

At every fixed A>a sufficiently near a, the same divergence holds when r is
the literal coefficient-one pure-plane residual U_(B_(A/k),p_d)|_(b/k),
without any flatness claim for that pure-plane residual.

The conclusion is a residual-specific obstruction to this fixed-seed
outgoing correction substep. It is not divergence of every coupled shape
scheme. A nonzero correction changes the inner Dirichlet trace and still
requires a real inner-boundary repair. The exact affine root alone is not
an obstacle collision. The incidence here is the explicit mixed incidence
I_t, not the terminal coefficient-one plane; restoring its plane coefficient
gives the same auxiliary floor already checked in the audit.
The spherical family used here is explicitly specified and is not C10's
realized radial-graph curve. The flat reparameterization is a hostile test
of the correction, not new evidence toward a terminal collision.

## proof

First use y=kx. Write the regular spherical expansion of an entire incident
field as sum c_l j_l(r) psi_l(mu). For a ball of dimensionless radius A its
physical total field has, in its exterior, the exact expansion

sum c_l [j_l(r)-j_l(A)h_l(r)/h_l(A)] psi_l(mu).

Each term has zero trace at A, the scattered terms are outgoing, and the
series converges smoothly for r>=A for the plane plus finite regular
incidence considered here. Outgoing uniqueness identifies it with the
physical sound-soft solution. In the plane expansion c_l=i^l sqrt(2l+1),
as already established in the complete frozen proof.

Only degrees 0 and 3 occur in q_0. Hence the literal outer residual is

r_l(t)=c_l(t)[j_l(b)-h_l(b)j_l(A(t))/h_l(A(t))],
c_l(t)=lambda(t)i^l sqrt(2l+1), for l outside {0,3}.

At lambda=0, A=a and the degree-0/3 seed vanishes on both spheres, so
r=0 exactly. For any A in a small real neighborhood of a, the bracket
cannot vanish if l(l+1)>b^2. Indeed the bracket vanishes exactly when the
degree-l radial equation has a nonzero Dirichlet solution on (A,b): multiply
by h_l(A), expand h=j+iy and use the nonzero Wronskian. Such a radial solution,
after multiplication by r, would satisfy

integral_A^b (|v'|^2 + l(l+1)r^(-2)|v|^2) dr
       = integral_A^b |v|^2 dr.

The left side is strictly larger than the right side when l(l+1)>b^2,
a contradiction. Since b<7, every l>=7 satisfies this inequality. Thus,
for every nonzero t, lambda(t)>0 makes all those residual coefficients nonzero.

The residual is holomorphic as a function of lambda near zero into every
entire-angular seminorm. Here is a uniform estimate to justify the assertion.
Extend A=a(1+lambda) to a small complex disk where it stays away from zero.
The normalized Hankel argument already proved gives a uniform exponential
bound |h_l(b)/h_l(A)|<=C C_1^l there; its denominator has no zero on one
common small disk, by z_l->1 for large l and positive-radius nonvanishing
for the finitely many smaller l. The regular spherical Bessel series gives

|j_l(z)| <= |z|^l exp(|z|^2/2)/(2l+1)!!

on each fixed complex disk. To check it directly, factor z^l/(2l+1)!!
out of its convergent regular power series; the absolute coefficient at
order z^(2m) is at most 1/(2^m m!), since all remaining odd-denominator
factors are at least one. Thus the bracket coefficients are bounded by
C C_2^l/(2l+1)!! uniformly in lambda, up to sqrt(2l+1). The finite q_0
coefficients do not affect the high-degree estimate. This is faster than
every exponential. On any fixed angular disk the Legendre polynomials
grow at most exponentially, so the series converges normally there and
on the lambda disk. Cauchy estimates give the same uniform convergence for
all fixed lambda derivatives. Hence r(lambda) is holomorphic into each
entire-angular seminorm and vanishes at zero.

Composition with the real smooth flat lambda(t) gives the claimed smooth
flatness in every seminorm and H^s_sigma. Geometries remain positive and
nested since A(t)->a and b>a. All their exteriors are connected.

For fixed nonzero t, define d_l(t)=h_l(a)/h_l(A(t)). The exact residual
recurrence is e_(m+1)=(I-P_t P_0^(-1))e_m, with e_0=r(t), so
e_(m,l)=(1-d_l(t))^m r_l(t). Since A(t)>a, the previously proved asymptotic
gives d_l(t)=(A(t)/a)^(l+1)(1+o(1)), and |1-d_l(t)|->infinity.
Choose one l>=7 with |1-d_l(t)|>1; its residual coefficient is nonzero
by the radial energy argument. The norm of e_m in any fixed H^s_sigma is
at least the positive norm weight of that coefficient times
|1-d_l(t)|^m |r_l(t)|, which tends to infinity. For any cutoff N containing
that l, the same exact coefficient recurrence holds and gives the same
conclusion, regardless of the untouched tail.

For the fixed-radius pure-plane assertion replace c_l(t) by
i^l sqrt(2l+1) in every degree. The same radial energy argument makes all
l>=7 residual coefficients nonzero, and the same multiplier has modulus
greater than one at all sufficiently large degrees when A>a. The identical
one-coefficient lower bound proves divergence. The seed pure-data gap is
fully consistent with this assertion; no smallness or flatness of the pure
residual was needed.

For every finite m, the coefficient multiplier introduced by the iteration
grows at most exponentially with l (with constants depending on m,t).
The original factorial decay therefore makes f_m and e_m entire-angular.
Their outgoing extensions are actual solutions, by the already proved
entire-trace extension estimates. Thus divergence is not inferred from an
undefined iterate or an illicit formal preimage.

Finally f_*(t)=-P_t^(-1)r(t) exists. Its inverse multiplier grows at most
exponentially uniformly on a common complex lambda disk, so the same
factorial estimates prove holomorphy into every entire-angular seminorm.
At lambda=0 it is zero; composing with lambda(t) proves smooth flatness.
Adding this outgoing correction makes the field zero on the outer sphere,
but generally changes its trace on the inner sphere to f_*. No equality
of physical far fields of the two fixed obstacles is deduced. This last
distinction preserves the scope of the tested correction failure.

Pullback by y=kx restores the prescribed k,d and the exact incidence
(1-lambda)q_0(kx)+lambda exp(ikx.d); no phase or plane amplitude is silently
changed. The ratio and recurrence are unchanged by this positive dilation.

# theorem thm:critical-seed-inverse-and-moving-geometry-failure

## statement

Fix k>0 and the original direction d. In dimensionless coordinates y=kx,
let a,b,rho,kappa be the exact degree-0/3 annular constants from frozen C7:

P=(-15+sqrt(160*pi^2-375))/4,
a=-pi+sqrt(pi^2+P), b=a+2*pi, rho=a/b, eta=log(b/a),
kappa=-rho/Re(h_3(b)/h_3(a)).

Use the real normalized zonal basis psi_l=sqrt(2l+1)P_l(omega.d) and the
complex or real sequence Hilbert spaces H^s_sigma with squared norm
sum_(l>=0) (1+l)^(2s) exp(2*sigma*l)|f_l|^2. Let M multiply by P_3,
D_R,D_I be the real and imaginary diagonal parts of h_l(b)/h_l(a), and

L_v=D_I-kappa*v^2*M*D_I*M+v*(D_R*M+kappa*M*D_R).

The following statements are asserted together with their full scoped proofs.

1. For every s in R, sigma>=0 and v>0, L_v:H^s_sigma(real) ->
   H^s_(sigma+eta)(real) is bounded Fredholm of index -3. At C8's transverse
   amplitude v_* it has zero kernel. Let h_* be the entire solution of
   L_(v_*) h_*=F(v_*,theta_*), where
   T_l=i^l sqrt(2l+1)[j_l(b)-h_l(b)j_l(a)/h_l(a)] and
   F(v,theta)=cos(theta)(Im T+kappa*v*M Re T)
                +sin(theta)(-Re T+kappa*v*M Im T).
   Define c_v=(partial_v L_v)h_*-partial_v F and
   c_theta=-partial_theta F at (v_*,theta_*).
   Then (h,alpha,beta) -> L_(v_*)h+alpha*c_v+beta*c_theta is a bounded
   isomorphism H^s_sigma(real) x R^2 -> {g in H^s_(sigma+eta)(real):g_0=0}.
   Constants may depend on s,sigma and the fixed seed. This is a seed
   linear theorem; no moving-geometry inverse estimate follows from it.

2. For any 0<A<B let P_(A,B) be the exact outgoing Dirichlet trace transfer
   between centered spheres A/k and B/k. It is an isomorphism
   H^s_sigma -> H^s_(sigma+log(B/A)). For the reference a,b and nearby
   A,B, put D=P_(A,B)P_(a,b)^(-1), initially on finite sequences, and
   delta=log((A/B)/(a/b)). Its diagonal multiplier satisfies
   d_l=exp((l+1)*delta)(1+o(1)). If delta>0, D and I-D are unbounded on
   every fixed H^s_tau. If delta<0, D is compact and there is no uniform
   bound ||(I-D)g||<=q||g|| with q<1, even for resolved finite polynomials.
   On degrees <=N any such q bound implies
   (N+1)*delta <= log(1+q)+o(1) when delta>0, and
   (N+1)*(-delta) <= -log(1-q)+o(1) when delta<0.
   Here the o(1) is uniform for A,B in a fixed sufficiently small compact
   neighborhood of a,b; the inequalities apply also to varying A_N,B_N.
   In contrast, for real analytic positive radii A(t),B(t) near a,b, put
   eta(t)=log(B(t)/A(t)). After the explicit output identification
   J_t g=(exp(eta(t)*l)g_l)_l from H^s_(sigma+eta(t)) to H^s_sigma,
   J_t P_(A(t),B(t)) and its inverse are bounded operator-valued analytic
   functions of t on a fixed neighborhood. This is a geometry-dependent
   inverse for the diagonal physical block only.

3. Let A(t)=a(1+t), B=b. There is a C-infinity curve r(t) in the Frechet
   space of entire angular functions, flat at t=0 in every H^s_sigma,
   consisting of at most one polynomial harmonic at each nonzero t, such
   that the exact outgoing trace-correction equation
   F_t(f)=P_(A(t),b)f-r(t)=0 has an entire-angular solution f_*(t) which is
   also C-infinity and flat at zero, but the correction using the fixed
   seed inverse fails as follows. At t_n=1/n (n>=10) the nonzero residual
   is supported in degree n^2, and

   ||(I-P_(A(t_n),b)P_(a,b)^(-1))r(t_n)|| / ||r(t_n)||
       >= 2^(n-1)-1.

   The ratio holds in every H^s_sigma. Starting at f=0, undamped Richardson
   correction f <- f+P_(a,b)^(-1)(r-P_(A(t),b)f) therefore diverges at
   each t_n. A spectral cutoff that contains that degree gives the same
   divergence. The residual and all correction fields are exact outgoing
   Helmholtz trace data, not a finite-mode approximation to an asserted
   obstacle collision. The two spheres stay smooth, bounded, strictly
   nested and have connected exteriors. Their radii tend to the frozen
   seed radii as t_n->0. This refutes a fixed-seed correction estimate even
   under flatness in every finite angular width; it does not refute a
   geometry-adapted inverse or the actual C10 residual-specific mechanism.

4. R1–R4 and the analytic-scale addendum hold with their stated scopes:
   sharp diagonal width, fixed-finite-domain flatness of C10's explicit
   approximate traces (including a proved Legendre coefficient bound),
   the diagonal flat-data range counterexample, and the actual-derivative
   Banach correction identity and sufficient convergence criterion. The
   compact right-inverse obstruction requires the full augmented reduced
   derivative to be compact into its actual infinite-dimensional output.
   Repeated full positive width loss cannot preserve positive limiting
   width from a finite initial width. No all-width/nonzero-parameter
   exchange is justified.

5. In addition, the following literal physical residual assertion holds.

Use the same fixed k,d and annular seed constants a,b,v_*,gamma as C7/C8.
Let q_0 be the finite entire incident part of
gamma(f_0+i v_* f_3 P_3). Put lambda(t)=exp(-1/t^2) for t!=0 and lambda(0)=0,
A(t)=a(1+lambda(t)), and I_t(x)=(1-lambda(t))q_0(kx)+lambda(t)p_d(x).
For sufficiently small real t define the genuine physical total field
U_t=U_(B_(A(t)/k),I_t), and its literal outer trace
r(t)=U_t|_(|x|=b/k), pulled back by x=(b/k)omega.

Then r(t) is an entire-angular C-infinity curve flat at zero in every H^s_sigma.
It is nonzero at each nonzero t, and every degree l>=7 is nonzero. The inner
and outer balls remain distinct smooth admissible strictly nested obstacles.
For each fixed nonzero small t, apply the fixed seed transfer correction to
the actual outer residual, using the exact affine outgoing error equation

F_t(f)=r(t)+P_(A(t),b)f,
f_0=0,
f_(m+1)=f_m-P_(a,b)^(-1)F_t(f_m).

Every finite iterate is an entire-angular trace and gives an actual outgoing
Helmholtz correction in the inner sphere exterior. Nevertheless
||F_t(f_m)||_(H^s_sigma)->infinity as m->infinity, for every fixed real s,sigma.
The same holds for any fixed spectral cutoff sufficiently large (depending
on t). The correctly geometry-adapted inverse gives a smooth entire-flat
exact solution f_*=-P_(A(t),b)^(-1)r(t) of the affine outer equation.

At every fixed A>a sufficiently near a, the same divergence holds when r is
the literal coefficient-one pure-plane residual U_(B_(A/k),p_d)|_(b/k),
without any flatness claim for that pure-plane residual.

The conclusion is a residual-specific obstruction to this fixed-seed
outgoing correction substep. It is not divergence of every coupled shape
scheme. A nonzero correction changes the inner Dirichlet trace and still
requires a real inner-boundary repair. The exact affine root alone is not
an obstacle collision. The incidence here is the explicit mixed incidence
I_t, not the terminal coefficient-one plane; restoring its plane coefficient
gives the same auxiliary floor already checked in the audit.
The spherical family used here is explicitly specified and is not C10's
realized radial-graph curve. The flat reparameterization is a hostile test
of the correction, not new evidence toward a terminal collision.

The tested failure in item 3 is an auxiliary physical trace-correction
problem with freely specified boundary error. It is not the physical
coefficient-one pure-plane map R_p(D_-,Gamma_+) and does not establish either
original terminal alternative. Its use in the campaign is to exclude this
specific correction strategy unless further residual-specific structure is
proved. E1 still needs auxiliary-free global continuation; E2 still needs
vanishing auxiliary incidence and two distinct admissible smooth limits.

## proof

The positive-width band argument and the C7/C8-based quotient argument
prove item 1. Sharp diagonal transfer and the exact multiplier of the
moving derivative times the seed right corrector prove item 2. The explicit
smooth bump construction, positive Hankel magnitude bounds and exact
Richardson recurrence prove item 3. The literal physical residual lemma establishes item 5,
including the pure-plane version and its precise correction-substep scope.
The three root-check lemmas establish
item 4, including the coefficient estimate and all scope qualifications.

All scattered fields and outgoing correction fields used in the new hostile
test are outgoing Helmholtz solutions in their respective exteriors. The
physical total fields are the prescribed incident fields plus outgoing
scattered remainders. The spheres at radii
A(t)/k and b/k are smooth bounded obstacles with connected exteriors and
remain strictly nested. Under y=kx, the transfer entries are unchanged;
partial_(r_x)=k partial_(r_y) preserves the Sommerfeld condition. The
harmonic variable remains omega.d. No change in k or d is made, and no
auxiliary field is identified with the coefficient-one plane.

This gives a specific failed estimate and divergent correction at the
actual spherical propagation block; it does not give a nonlinear theorem
for the full moving phase residual. A viable E1 construction must still
prove moving-range stability and continue until the auxiliary incidence
vanishes. A viable E2 construction must still produce small auxiliary
incidence, small full discrepancy, and two distinct admissible smooth
limits. The local purity bounds in the separately supplied frozen proof
exclude obtaining either exit simply by taking C10's parameter to zero.
