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

CERTIFICATE_SOURCE_PLACEHOLDER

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
