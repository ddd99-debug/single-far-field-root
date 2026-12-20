# Testing the common-source pair using a full angular series

This is an author calculation for the second template. Proposition 52 in P177 already attains finite seam interpolation by a planar single-layer construction. The point here is to work directly with the even outgoing series, quantify what is left on whole real graphs, test a Newton update, and show a price of attempting all orders for one local target. No optical identity alone certifies a physical obstacle.

## Whole outgoing series, the paired variables and a missing interior root

Normalize to $k=1,d=e_3$. Use real orthonormal harmonics, indexed with real sine and cosine labels. The half-turn $T(X,Y,Z)=(-X,-Y,Z)$ acts by $(-1)^j$ in the usual basis around $e_3$. Let
\[
 U_c(ru)=e^{iru_3}+\sum_{\ell\ge0}\frac{h_\ell(r)}{h_\ell(r_c)}
                   \sum_{j\ \mathrm{even}} c_{\ell j}Y_{\ell j}(u),
 \qquad \|c\|^2=\sum|c_{\ell j}|^2<\infty ,
 \tag{B1}
\]
where $h_\ell=h_\ell^{(1)}$ is the outgoing spherical Hankel function and $r_c>0$. There is no restriction on the parity of $\ell$. The multipliers are defined at positive real radii since the spherical Bessel Wronskian is $1/r^2$. We use the standard spherical Hankel identity (DLMF 10.49.6, https://dlmf.nist.gov/10.49.E6)
\[
 h_\ell(r)=\frac{(-i)^{\ell+1} e^{ir}}{r}
      \sum_{j=0}^{\ell}\frac{(\ell+j)!}{j!(\ell-j)!}\left(\frac{i}{2r}\right)^j.
\]
It also follows by substitution in the radial equation and the unit outgoing normalization. After extracting the highest inverse power, write
\[
 h_\ell(r)=-i(2\ell-1)!!\,r^{-\ell-1}H_\ell(r),
 \qquad
 H_\ell(r)= e^{ir}\sum_{m=0}^\ell
 \frac{(-ir)^m}{m!}\prod_{a=0}^{m-1}\frac{2(\ell-a)}{2\ell-a}.
\]
The product belongs to $[0,1]$ and differs from one by at most $m(m-1)/(2\ell)$ for $\ell\ge1$. The same bound for the difference holds for the zero coefficient at $m>\ell$. Thus on $|r|\le M$,
\[
 |H_\ell(r)-1|\le e^{2M}M^2/(2\ell).
\]
This controls any fixed derivatives on smaller compact disks by Cauchy's inequalities.

For a compact real radial interval $[a,b]\subset(r_c,\infty)$ choose a complex neighborhood with $|r|\ge a_1>r_c$. In angular coordinates use a finite cover by local products of two rotations applied to a fixed unit vector. Their degree-$\ell$ action has norm at most $\exp(\ell\sigma)$ for complex angles whose imaginary parts sum in modulus to at most $\sigma$: each individual real rotation group diagonalizes with integer exponents between $-\ell$ and $\ell$ in the axis-adapted basis. Real point evaluation has norm $\sqrt{(2\ell+1)/(4\pi)}$ by rotational invariance and integration. Thus the absolute tail above $L$ is at most
\[
   C\|c\|\left(\sum_{\ell>L}(2\ell+1)q^{2\ell}\right)^{1/2},
   \qquad q=e^\sigma r_c/a_1<1 .
\]
Here $C$ can be taken from the displayed $H_\ell$ bounds for sufficiently large $L$, with all lower orders evaluated individually. Cauchy estimates on smaller polydisks give the same type of bound for all prescribed derivatives. This applies after substitution of varying radial graphs in the compact interval, with the graph derivative factors for parameter derivatives. The scattered field times $r e^{-ir}$ is holomorphic in $z=1/r$ on $|z|<1/r_c$ with compact-subdisk bounds $C\|c\|$ uniform on the real sphere: each term is polynomial in $z$, and the same argument on the outer circle of the subdisk followed by the maximum principle gives normal convergence. This proves the 3D radiation condition and the FF4 formula with degree-$\ell$ multiplier $4\pi(-i)^{\ell+1}/h_\ell(r_c)$.

For a contour enclosing two roots, nonzero on the contour, integration of the logarithmic derivative counts the two with multiplicities and gives their power sums $s_j$. The pair is $m\pm\sqrt g$ with $m=s_1/2$, $g=s_2/2-m^2$. Both are invariant under $T$ for transported contours selecting the same pair. Varying $c$ gives the outgoing $V$, and integration by parts gives, with $\oint_*=(2\pi i)^{-1}\oint$,
\[
  \dot s_j=-j\oint_* r^{j-1}V/U_c\,dr,\qquad
  \dot m=-\tfrac12\oint_* V/U_c\,dr,\qquad
  \dot g=-\oint_*(r-m)V/U_c\,dr.                              \tag{B2}
\]
The two real bulk rows are the imaginary parts of these last expressions. If $U_c=((r-m)^2-g)A$ with nonvanishing $A$ on a neighborhood of the roots, then at the double root
\[
 \dot g=-(V/A)(m),\qquad
 \dot m=-\tfrac12\partial_r(V/A)(m).
\]
Thus for a fixed edge $t=0$ the additional real constraints are $\Re\dot g=0$ and $\partial_t\Re\dot g=0$ there. For a real moving edge of normal parameter speed $b$, they become $\Re\dot g=0$ and $\partial_t\Re\dot g+b\partial_t^2\Re g=0$. These follow by differentiating the two real edge conditions, since $g_t=0$ at the base edge. The derivative $\partial_t\dot g$ is obtained by differentiating (B2) under the contour, not by differentiating the double-root formula in a direction where the roots split. When $g/t^2$ extends smoothly and is real positive, the signed choice $h=t\sqrt{g/t^2}$ is smooth. At simple roots the two velocities are $-V(r_\pm)/\partial_r U_c(r_\pm)$. Independent complex variations at the two radii would allow independent imaginary displacements. For the actual variations the two values are constrained by the full outgoing series. Even one complex scalar column times a fixed outgoing pattern $v$ has rank two on these real rows only when the two numbers $v(r_\pm)/\partial_r U_c(r_\pm)$ are real-linearly independent. The contour formulas do not grant value independence at every direction.

A limitation of interval-enclosing contours follows from the phase obstruction in R1675, with this short proof. Suppose there are two true real sheets as in the question with one smooth regular separating circle. On the difference room $Q$ the complex $U$ has zero boundary trace, and it cannot have constant phase by continuation and the nondecaying incident plane at infinity. The room is simply connected, as it is the product of a topological disk on $S^2$ with an interval via the fiber coordinate. If there were no interior complex zero, $U=|U|e^{i\theta}$ would admit a smooth real phase. The current $J=|U|^2\nabla\theta$ is divergence-free with $|J|\le|U||\nabla U|$. Test against $\arctan\theta$ times an interior cutoff vanishing within distance $\delta$ of the wall, one beyond $2\delta$, with gradient bounded by $C/\delta$. For an exact (B1) pair the field and gradient are bounded on a neighborhood and $|U|\le C\operatorname{dist}(\cdot,\partial Q)$. The cutoff error tends to zero by the vanishing boundary-layer volume. Fatou gives $\int_Q |U|^2|\nabla\theta|^2/(1+\theta^2)=0$, impossible. Therefore for at least one direction there is a third real radial root strictly between the two wall radii. A two-root contour certificate enclosing the entire intervening real interval in every direction is impossible. Concave contours or separate simple-root charts avoiding internal zeros are not excluded.

## Proposition. Whole-circle centers and the first unmatched real row

### Statement

Fix $R=8$, $r_c=2$, $L=4m$ with $m\ge1$, and a real $\delta\ne0$. Write
\[
 u=(t,\sqrt{1-t^2}\sin\phi,\sqrt{1-t^2}\cos\phi),
 \qquad T(t,\phi)=(-t,-\phi).
\]
There are actual outgoing data $c$ in (B1), for each real $\sigma\in[-1,1]$, satisfying the exact FF4 forward optical equality and, uniformly in $\phi$,
\[
 \begin{split}
 U_c(r,0,\phi)&=(r-R)^2+i\sigma(r-R)^L+O((r-R)^{L+1}),\\
 \partial_tU_c(r,0,\phi)&=\delta r(r-R)^2\sin\phi+O((r-R)^L).
 \end{split}                                                      \tag{B3}
\]
They have coalescing root pairs with one common contour and strict contour margin on a full strip $|t|\le a_0$ of positive width. The leading real graph separation is $2Rt$ with its sign. The first imaginary tests are
\[
 \Im m=O(t^L),\qquad
 \Im g=-\sigma(-4)^m R^L t^L+O(t^{L+1}).                           \tag{B4}
\]
Here the exponent $m$ on the right denotes the integer $L/4$, not the midpoint function. At $\sigma\ne0$ there is no full real two-sheet selection even on that strip. Data can be chosen with a strict whole-graph defect persisting even when the first coefficient in (B4) is retuned to zero.

### Proof

**The coefficients.** Start with $v_{\rm lo}(ru)=i s e^{ir}/(4\pi r)$, $s\in[3\pi,5\pi]$. Subtract the contribution of $p+v_{\rm lo}$ from the target Cauchy coefficients in (B3). At $t=0$ the plane is $e^{ir\cos\phi}$ and its $t$ derivative is zero. Use the ordinary real Fourier series in $\phi$, cosine $n\ge0$ on the first row and sine $n\ge1$ on the second. The target derivative coefficients $d^{(j)}_{n}$, $j=0,\ldots,L$ on the first and $j=0,\ldots,L-1$ on the second, are thus explicitly defined as the corresponding radial derivatives at $R$ of this difference. Both lists obey $|d^{(j)}_n|\le C_L C^n/n!$ since the plane's Taylor series in $\cos\phi$ at each $r$ on a fixed complex disk starts contributing frequency $n$ only in powers of degree at least $n$. Use Cauchy's derivative bound in that disk.

For the first row take normalized real spherical harmonics about the $X$ axis proportional to $P_\ell^n(t)\cos n\phi$, $\ell-n$ even. For the second take those proportional to $P_\ell^n(t)\sin n\phi$, $\ell-n$ odd. Both are invariant under $T$ and hence expand in the even azimuthal subspace about the $Z$ axis. Denote them by $Y_{\ell n}^*$ in their respective row, and the factor of the cosine in their value, or of the sine in their $t$ derivative, at $t=0$ by $p_{\ell n}^*$. These factors are nonzero with reciprocals growing at most polynomially in $\ell$. In fact for even $\ell-n$ Rodrigues' formula gives the squared value factor as
\[
 \frac{(2-\mathbf1_{n=0})(2\ell+1)}{4\pi}
       B_{(\ell+n)/2} B_{(\ell-n)/2},
 \quad B_j=4^{-j}\binom{2j}{j}\ge\frac1{2j+1}.
\]
For odd $\ell-n$ use $(P_\ell^n)'(0)=(\ell+n)P_{\ell-1}^n(0)$, giving the squared factor at $\ell-1$ multiplied by $(\ell^2-n^2)(2\ell+1)/(2\ell-1)$.

Choose a large integer $M$ once for the given $L$. In each row set $D=L$ or $L-1$ for its last derivative order. For each $n$ select degrees $\ell_b$ equal to $b(n+M)$ or $b(n+M)+1$ to attain the required parity, $1\le b\le D+1$. Solve the actual finite system
\[
 \sum_b \left.\partial_r^j
       \frac{h_{\ell_b}(r)}{h_{\ell_b}(R)}\right|_{r=R} x_{nb}
                       =d_n^{(j)},\qquad 0\le j\le D .
\]
Multiply row $j$ by $(-R/(n+M))^j$. The resulting matrix tends to $(b^j)_{j,b}$ uniformly in $n$ as $M\to\infty$, by the bounds on $H_\ell$ and its first $D$ derivatives, differentiating $(R/r)^{\ell+1}H_\ell(r)/H_\ell(R)$. The limit is invertible. Thus all systems are solvable with $|x_{nb}|\le C_L' C^n/n!$ independent of large $M$, $s$ and $\sigma$. Add the series
\[
 v_{\rm hi}(ru)=
  \sum_{\text{rows},n,b}\frac{x_{nb}}{p^*_{\ell_b n}}\,
       \frac{h_{\ell_b}(r)}{h_{\ell_b}(R)}Y^*_{\ell_b n}(u).
\]
Evaluation at $r_c$ and the orthogonal basis change specify the data $c$ in (B1). Since $\ell_b\le(L+1)(n+M)+1$, exponential-in-$\ell_b$ costs and every fixed derivative cost are summable by the factorial bound for fixed $L,M$. Thus (B3) is exact in angular variables with the whole series, and the radiation and derivative claims of (B1) apply. The sign choice on each harmonic is immaterial since its value factor is divided out.

Uniformly over the indicated low parameters, the high-mode FF4 tends to zero in $C^0$ as $M\to\infty$, since $1/|h_\ell(R)|\le 2 R^{\ell+1}/(2\ell-1)!!$ for large $\ell$ and evaluation and normalization cost only fixed powers of $\ell$. Similarly $\|v_{\rm hi}\|_{C^0(r\ge9)}\to0$. Apply the polynomial estimate on $|1/r|=1/9$ to $r e^{-ir} v_{\rm hi}$, where the multiplier relative to $h_\ell(R)$ is $O((8/9)^\ell)$, and then the maximum principle. Take $M$ large so that the first norm is $<1/10$ and the second $<1/8$. These are choices by convergent bounds for the actual series. The forward optical expression
\[
 \frac{\|F\|_2^2}{16\pi^2}-\Im F(e_3)
\]
for this column has opposite signs at $s=3\pi,5\pi$ since its limiting value is $s^2/(4\pi)-s$ and the change is at most $(2s/10+1/100)/(4\pi)+1/10$. Choose any zero by continuity. The incident coefficient has remained one throughout. In particular
\[
                 |U_c(ru)|> 1-\tfrac18-\tfrac5{36}>\tfrac23,
                           \qquad r\ge9,\quad u\in S^2.              \tag{B5}
\]

**A uniform two-root contour.** Write $Y=r-R$. At $t=0$, the quadratic term in $Y$ is exactly $Y^2$. The linear and mixed quadratic $t$ derivatives vanish at $Y=0$ by (B3). Use
\[
 U_{rr}+2U_r/r+
 r^{-2}\{(1-t^2)U_{tt}-2t U_t+(1-t^2)^{-1}U_{\phi\phi}\}+U=0
\]
to see that the full quadratic is $Y^2-R^2t^2$. The function is holomorphic in $r,t,\phi$ near the compact seam. A fixed positive $\rho$ can be taken so small that on $|Y|=\rho$ the remainder $|U_c-Y^2|$ at $t=0$ is at most $\rho^2/4$ uniformly. Explicitly take a common bound $B\ge1$ for $|U_{rrr}|,|U_t|$ from (B1) on $|Y|\le1$, $|t|\le1/8$, real $\phi$, shrinking the latter interval if needed to apply (B1). Use $\rho\le\min(1/2,1/B)$ and $a_0\le\min(1/8,\rho^2/(4B))$ within that chart. Then the contour has modulus at least $\rho^2/2$ for $|t|\le a_0$, and Rouché counts exactly two roots with multiplicity. Shrinking $a_0$ later retains this estimate.

The series of $\Im U_c$ on the real chart through total order $L$ in $(Y,t)$ is exactly
\[
             \sigma\,\Re(Y+iRt)^L .
\]
Indeed the Cauchy coefficients at $t=0$ are specified in (B3). The PDE expresses each subsequent $t$ derivative using up to two radial derivatives, with shifts of the total order only downward on the right except the term $-R^2\partial_Y^2$. Induction annihilates every lower coefficient, and the homogeneous term is the indicated harmonic polynomial in $(Y,Rt)$. The same conclusion holds at $\sigma=0$ with zero polynomial. This real-part notation denotes the real-coefficient polynomial, extended holomorphically when evaluating the radial argument off the real line.

Set $Y=ty$ and divide the equation by $t^2$ holomorphically. At $t=0$ the roots $y=\pm R$ are simple, uniformly over the seam. The two analytic branches $r_\pm=R+ty_\pm$ are therefore unambiguous, and the half-turn interchanges them since it sends $t$ to $-t$ and $\phi$ to $-\phi$. Compare with the projected real polynomial germ obtained by replacing $U_c$ on the real chart by $\Re U_c$ and analytically extending. Its two $y$ roots are real for real arguments. The perturbing imaginary term is $i\sigma t^{L-2}\Re(y+iR)^L+O(t^{L-1})$, at $y=\pm R$ with the same coefficient $i\sigma(-4)^m R^L$. Dividing by the two real simple derivatives $\pm2R$ at $t=0$ gives
\[
   \Im r_\pm=\mp\frac{\sigma}{2}(-4)^m R^{L-1}t^{L-1}+O(t^L).
\]
Expansion of the midpoint and squared half-gap proves (B4). There are no branch-label choices left that can make (B4) real at $\sigma\ne0$. A small neighborhood in the coefficient norm also fails: choose one sufficiently small fixed positive $t$ and one angle at which $\Im g$ has the strict lower bound $\tfrac12|\sigma|4^m R^L t^L$ in modulus. The contour margin and bound (B1) give continuous dependence there and persistence of the failure.

**Real trial walls and the separate outer error.** Take $m_*=(\Re r_++\Re r_-)/2$, $h_*=(\Re r_+-\Re r_-)/2$ on the small strip. Shrink so that $|m_*-R|\le1/4$, $R/2\le h_*/t\le 2R$, and $2R|t|\le1$ there. Blend by a smooth even cutoff supported on the strip and equal to one near its middle to the fixed outside functions $m=R,\ h=Rt/4$, leaving $|t|\ge1/2$ untouched. This keeps the half-turn signs, the unique simple crossing circle, positivity, and the margin $m-|h|\ge 5>r_c$. The radial bodies are legal, and $|A\triangle TA|\ge2(\min m)^2(R/4)\int_{S^2}|t|\,dS>0$. On the inner strip the wall values are $O(t^L)$ by the radial derivative $O(|t|)$ near each simple branch and the formula for its imaginary shift. On the outer cap $t\ge1/2$, one wall has radius at least $9$. By (B5) its complex residual is strictly larger than $2/3$. In particular, for the two-radius complex mean and divided difference $M,D$ with the continuous value $D=U_r$ on the seam, we have
\[
                  |M|+|h||D|>2/3\qquad (t\ge1/2).
\]
This is a direct whole-graph failure at the same data, including the choice $\sigma=0$. Any change of the cap radius still at least $9$ has the same obstruction, and a drop in the coefficient norm smaller than $(3C_9)^{-1}$ in distance from $c$ (with $C_9$ a unit-data propagation bound for $r\ge9$ from (B1)) preserves gap $1/3$ there. Thus no contraction certificate (8) implying a zero can hold on a ball contained in this neighborhood with that cap constraint. It precludes a local repair at this center, not a different choice of the illuminating column's outgoing correction. These trial fields are genuine pure-plane plus outgoing fields outside the inner sphere. Their failure to vanish on the walls means they must not be called the physical scatterers of those walls.

## Proposition. Exponential cost of fitting the fixed seam germ

### Statement

Let $0<r_c<R$. For any outgoing data $c_N$ in (B1), assume that at the seam $t=0$ the **azimuthal average in $\phi$** of the total agrees with $(r-R)^2$ in its first $N$ Taylor coefficients at $r=R$, including the constant coefficient. Then
\[
                 \liminf_{N\to\infty}\|c_N\|^{1/N}\ge R/r_c .          \tag{B6}
\]
The assertion includes unbounded subsequences of orders with their own data. It applies to the constructed centers for $N=L$. It does not assume finite spectrum or the optical identity.

### Proof

Put $z=1/r$, $z_0=1/R$. At the seam the average incident plane is $J_0(r)=(2\pi)^{-1}\int e^{ir\cos\phi}\,d\phi$. Let $A_N(z)$ be the average of the outgoing corrections times $r e^{-ir}$. By (B1) it is holomorphic on $|z|<1/r_c$, bounded on each compact subdisk by a constant times $\|c_N\|$. Put
\[
 A_*(z)=z^{-1}e^{-i/z}\left((1/z-R)^2-J_0(1/z)\right).
\]
Then $A_N-A_*$ vanishes to order at least $N$ at $z_0$. The target is holomorphic on the punctured disk but nonremovable at zero: on positive real $z\downarrow0$ its modulus tends to infinity since $|J_0(1/z)|\le1$.

Fix $z_0<S<1/r_c$ and map $|z|<S$ to $|w|<1$ by
\[
 w=(z/S-z_0/S)/(1-zz_0/S^2).
\]
The basepoint goes to zero and the puncture to $w_*=-z_0/S$, of modulus $\rho_*<1$. The functions extend across the outer circle in this coordinate except for the identified interior puncture of $A_*$. Suppose along a sequence $1+\|c_N\|\le b^N$ with $1<b<1/\rho_*$. Choose a small radius $h$ around $w_*$ so that $b(\rho_*+h)<1$, $h<\rho_*$ and $\rho_*+h<1$. For $0<\epsilon<h$ bound the holomorphic quotient $G_N=(A_N-A_*)/w^N$ in the region $|w|\le1,\ |w-w_*|\ge\epsilon$. On the outer circle it is bounded by $C_\epsilon b^N$ and on the hole by $C_\epsilon b^N(\rho_*-\epsilon)^{-N}$. The harmonic function
\[
      v_\epsilon(w)=\frac{\log(2/|w-w_*|)}{\log(2/\epsilon)}
\]
is nonnegative there and equals one on the hole. By the subharmonic maximum principle
\[
 |A_N-A_*|\le C_\epsilon
 \left[b(\rho_*+h)(\rho_*-\epsilon)^{-\log(2/h)/\log(2/\epsilon)}\right]^N
 \quad\text{on }|w-w_*|=h.
\]
For sufficiently small fixed $\epsilon$ the bracket is less than one. Uniform approximation on that circle by functions holomorphic inside forces all negative Laurent coefficients of $A_*$ at $w_*$ to vanish, a contradiction. Thus the liminf is at least $S/z_0$ and letting $S\uparrow1/r_c$ proves (B6).

This estimate obstructs the iteration that keeps the same prescribed real average germ and increases the matched seam order. The two real unknown root sheets by themselves do not prescribe that average germ. Consequently (B6) cannot be used to forbid all solutions of (6).
