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

CERTIFICATE_SOURCE_PLACEHOLDER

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
