Run_id: 20261219T035821Z_c3caa7604f46. Statement: For a sound-soft ball of radius $a$ centered at the origin take $k>0$, $x=ka$ and the sole incident wave $p=e^{ikz}$. Use the unit-sphere pullback with $L^2(d\omega)$ norm. Let $S=C+iJ$ be the outgoing single layer with physical area and kernel $e^{ik|X-Y|}/(4\pi |X-Y|)$, $H=2(\partial_\nu^- C + k\nu_z J)$ with the outward normal and interior limit, and $R=(I-\Pi_p)S$ on the wall, $\Pi_p$ the Hermitian projection onto the plane trace line. Put $e_0=1/\sqrt{4\pi}$ and $e_1=\sqrt3\cos\theta\,e_0$. For every real axial density $h$ the following statements hold.
At $x=\pi$ or $2\pi$ one has $\|H h\|\ge\|h\|/312$. At the first positive zero $x_*$ of $j_1$, the whole real axial kernel of $H$ equals $\mathbb R(e_0-\delta e_1)$ with $\delta=x_*^2/(\sqrt3(1+x_*^2))$, and
\[
 \left(\|Hh\|^2+|k\langle e_0,Rh\rangle|^2\right)^{1/2}\ \ge\ \|h\|/5000 .
\]
Thus a required nonzero second column satisfying $Hh=0$ and $S h=-i\alpha p$ for some $|\alpha|=1$ is excluded at all three radii, without a short-wall premise. No claim of existence or exclusion of an arbitrary nested pair follows here.. Proof:
# Lemma S1. Single-wall multipliers

## statement
Let the obstacle be the ball of radius $a>0$ centered at the origin, let $k>0$, $x=ka$, $\mu=\cos\theta$ relative to $e_z$, and $p=e^{ikz}$. Pull functions back to the unit sphere and take the $L^2(d\omega)$ inner product conjugate linear in the first entry. Put $e_l=\sqrt{(2l+1)/(4\pi)}P_l(\mu)$ for $l\ge0$, the orthonormal axial Legendre basis. Write $S=C+iJ$ for the outgoing layer with kernel $e^{ik|X-Y|}/(4\pi|X-Y|)$ and **physical** area of integration. Use its continuous trace and interior radial derivative to set
\[
 H=I+T=2(\partial_\nu^- C+k\mu J),\qquad
 L=2(\partial_\nu J-k\mu C).
\]
Here $C,J$ use real cosine and sine kernels and all maps extend complex linearly. Let $B$ denote multiplication by $\mu$, with $B_{l+1,l}=B_{l,l+1}=(l+1)/\sqrt{(2l+1)(2l+3)}$ and all other entries zero. For real spherical Bessel functions $j_l,y_l$, put $h_l=j_l+i y_l$. Function values and primes in the following formulas are at $x$, with primes denoting argument derivatives. Then
\[
 k S e_l=i x^2 j_l h_l e_l,\quad H=D+B W,\quad
 D_l=-2x^2j'_l y_l,\qquad W_l=2x^2j_l^2,
 \quad L_{ml}=2x^2(\delta_{ml}j'_l j_l+B_{ml}j_l y_l),
\]
with $D,W$ diagonal. The actual exterior pressure is
\[
 q_l=\frac{-ik i^l\sqrt{4\pi(2l+1)}}{x^2 h_l},\qquad (H+iL)q=0.
\]

## proof
The recurrence for Legendre polynomials gives $B$. Use the elementary identities
\[
 j_l y'_l-j'_l y_l=x^{-2},\qquad
 z_l'=l z_l/x-z_{l+1},\quad
 z_{l+1}=(2l+1)z_l/x-z_{l-1}\quad(l\ge1)
\]
for $z=j,y$, with the derivative identity valid also at $l=0$. These follow from the spherical Bessel recurrences starting with $\sin x/x,-\cos x/x$ and $z_1=-z'_0$. For the density $e_l$, the interior layer is
$i k a^2 h_l(x) j_l(k|X|)e_l(\hat X)$ and the exterior expression interchanges $j_l$ and $h_l$. Indeed these functions are regular inside and outgoing outside, continuous across the wall, and have outer minus inner radial derivative $-e_l$ by the Wronskian. They solve the same global distributional equation as the layer and their difference from it is entire outgoing. Differentiating inside gives $i x^2 h_l j'_l$ as multiplier. This proves the asserted matrices including the side of multiplication by $B$.

The plane wave has radial coefficients $c_l j_l(k|X|)$ with $c_l=i^l\sqrt{4\pi(2l+1)}$ by the Rayleigh expansion (equivalently integrate the Legendre Rodrigues formula against the exponential and use the power series). Subtract $c_l j_l(x) h_l(k|X|)/h_l(x)$ in each exterior mode to enforce zero trace. The Wronskian gives $h_l(x)\ne0$ and the pressure formula. In row $m$ the product $(H+iL)q$ is
\[
 2 k \big(c_m j'_m-i\sum_l B_{ml}c_l j_l\big)=0
\]
by differentiating the plane expansion in the dimensionless radius. This also checks the sign of the normal term without any truncation.

# Lemma S2. Reflection and a nonphysical ordered pair

## statement
Let $x_*$ be the first positive zero of $j_1$. At $x=x_*$ put
\[
 \delta=\frac{x^2}{\sqrt3(1+x^2)},\quad
 \eta=-\frac{x}{\sqrt3(1+x^2)},\qquad
 r=\eta e_1,\quad s=e_0-\delta e_1 .
\]
Then $Tr=r,\ Lr=0,\ Ts=-s,\ Ls=2r$. Moreover $s>0$ everywhere and $r(t)s(t')-s(t)r(t')>0$ for $0\le t<t'\le1$, in normalized area $t=(1+\mu)/2$. Yet $S s$ is nonzero constant. With $\Pi_p$ the Hermitian projection on the complex line spanned by the plane trace, $R=(I-\Pi_p)S$ satisfies
\[
 k\langle e_0, R s\rangle
   =\frac{x+i x^2}{1+x^2}(1-j_0^2).
\]

## proof
At this root $\sin x=x\cos x$ and $\cos^2x=(1+x^2)^{-1}$. Thus $j_0=\cos x$, $j'_0=0$, $y_0=-\cos x/x$. In S1, $H e_1=2e_1$, $L e_1=0$ by $j_1=0$ and the Wronskian. Also $H e_0=2\delta e_1$, $L e_0=2\eta e_1$, giving the identities. The columns have $s=(1-\sqrt3\delta\mu)/\sqrt{4\pi}$ and ordered determinant $\sqrt3\eta(\mu-\mu')/(4\pi)$, proving the strict inequalities. In particular the argument of $r+i s$ lies strictly in $(0,\pi)$ and is strictly increasing. But $S e_1=0$ and $k S e_0=(x+i x^2)e_0/(1+x^2)$. The fraction of the squared norm of $e_0$ projected on $p$ is $j_0^2$ by S1's plane expansion. This gives the formula and rules out $S s=-i\alpha p$ even before testing other rows, since the plane trace varies. In particular these columns do not realize a calibrated match. No second wall is assumed.

# Lemma S3. Verified tail and finite block

## statement
Take $x=\pi,2\pi,x_*$ and set $a_0=0,0,2$, respectively. Compress $H$ to the closed span of modes $l\ge a_0$, obtaining $H_*$. Let $P$ keep indices $a_0,\ldots,9$ in this space and $Q=I-P$. Then
\[
 \|(P H_* P)^{-1}\|\le300,\qquad
 \|Q(H_*-I)Q\|<1/2,\qquad
 \|P H_*Q\|\le1/1000,\quad \|Q H_*P\|\le1/100,
\]
with the inverse taken on the indicated block. Consequently $H_*$ is invertible and $\|H_*^{-1}\|\le312$.

## proof
We give the finite arithmetic first, including rational reproduction instructions. Write $b_l=l^2/(4l^2-1)$, so $b_0=0$ and $b_l=B_{l,l-1}^2$ for $l\ge1$. Put $F=P H_* P$ on its range, and
\[
 M=\sum_{l=a_0}^9[D_l^2+(b_l+b_{l+1})W_l^2]\ \ge\ \|F\|_{\rm Frob}^2,\qquad
 v_{10}=x y_9/y_{10}.
\]
The following outward bounds have decimal entries denoting rationals.
\[
\begin{array}{c|c|c|c|c|c}
 x&\det F&M&W_9&W_{10}&v_{10}\\ \hline
 \pi&(-1.29,-1.27)&<15&<.01&<.001&(.53,.54)\\
 2\pi&(.40,.42)&<22&<.01&<.001&(2.45,2.47)\\
 x_*&(-1.03,-1.01)&<12&<.01&<.001&(1.14,1.15)
\end{array}
\]
Here is an exact interval check. Use endpoints $[3141592653589793,3141592653589794]/10^{15}$ for $\pi$, twice this interval for $2\pi$, and $[4493409457909064,4493409457909065]/10^{15}$ for $x_*$. The endpoint signs at the first interval for $\sin t$ and at the third for $\sin t-t\cos t$ are respectively $(+,-)$ in both cases. For instance substitute $\sum_{2j+1\le48}(-1)^jt^{2j+1}/(2j+1)!$ and $\sum_{2j\le48}(-1)^jt^{2j}/(2j)!$ for sine and cosine. Each signed value has magnitude greater than $10^{-16}$ before errors, with total error at most $6\cdot5^{49}/49!<10^{-26}$. The latter function increases from zero up to $\pi$ and then decreases up to $3\pi/2$ by its derivative $t\sin t$, locating the first positive root. To verify the table the following loops suffice, using exact rational closed intervals throughout. Addition and subtraction use endpoint bounds, products take extrema of four endpoint products, and division multiplies by the reciprocal interval with reversed endpoints (denominators avoid zero). Here $J_l,Y_l$ are $j_l,y_l$ divided by $\cos x$.

```
J[0] = 0 for pi and 2*pi, 1 for x_star
J[1] = (J[0]-1)/x
Y[0] = -1/x
Y[1] = -1/(x*x)-J[0]
A = 2*x*x/(1+J[0]*x*x)
for l = 1,...,9:
    for Z in [J,Y]:
        Z[l+1] = ((2*l+1)/x)*Z[l] - Z[l-1]
v10 = x*Y[9]/Y[10]
U = 0
V = 1
w = 0
M = 0
for l = a0,...,9:
    D[l] = A*(J[l+1]-(l*J[l])/x)*Y[l]
    W[l] = A*J[l]*J[l]
    M = M + D[l]*D[l] + (b[l]+b[l+1])*W[l]*W[l]
    next = D[l]*V - b[l]*W[l]*w*U
    U = V
    V = next
    w = W[l]
detF = V
W[10] = A*J[10]*J[10]
```

The update for $V$ is the tridiagonal leading determinant recurrence, whose off-diagonal product uses the weights from both columns. For $n=\dim F=10$ or $8$, the product of the largest $n-1$ singular values is at most $(24/(n-1))^{(n-1)/2}$ by the arithmetic-geometric mean for their squares. Since $|\det F|>.3$ and $(24/(n-1))^{(n-1)/2}/.3<300$ in both cases, the first bound follows.

For all $l\ge10$ we have
\[
 0<u_l=xj_{l+1}/j_l<3,\qquad 0<v_l=x y_{l-1}/y_l<3.
\]
For the first inequality start at sufficiently large orders, where $j_l=x^l(1+O_x(l^{-1}))/(2l+1)!!$. Indeed in its power series after this leading term the ratio in absolute value from term $m$ to $m+1$ is $x^2/[2(m+1)(2l+2m+3)]$. Descend using $u_l=x^2/(2l+3-u_{l+1})$ and $x^2<40$. This also shows the denominators are nonzero. For the second inequality use the table and ascend by $v_{l+1}=x^2/(2l+1-v_l)$. Thus the Wronskian gives
\[
 D_l=\frac{2(l-u_l)}{2l+1-v_l-u_l},\qquad
 2/3\le D_l\le10/7 .
\]
The bounds follow using $2(l-3)/(2l+1)$ below and $2l/(2l-6)$ above. Since $x>3$, $|j_{l+1}/j_l|<1$ for $l\ge10$. Thus $\sup_{l\ge10}W_l\le W_{10}$. As $\|B\|=1$, the tail deviation is bounded by $3/7+.001<1/2$. The only cross entries use weights $W_{10}$ and $W_9$, respectively. This proves the claimed block bounds.

The high block has inverse norm at most $2$. The Schur complement on $P$ differs from $F$ in norm by at most $.001\cdot2\cdot.01<1/300$, so is invertible and gives invertibility of $H_*$. For $f=H_*h$, set $X=\|Ph\|$, $Y=\|Qh\|$. Then
\[
 X\le300\|f\|+.3Y,\qquad Y\le2\|f\|+.02 X.
\]
Substitution gives $X\le303\|f\|$, $Y\le9\|f\|$, as required.

# Theorem. Full axial bounds and the constant residual row

## statement
For a sound-soft ball of radius $a$ centered at the origin take $k>0$, $x=ka$ and the sole incident wave $p=e^{ikz}$. Use the unit-sphere pullback with $L^2(d\omega)$ norm. Let $S=C+iJ$ be the outgoing single layer with physical area and kernel $e^{ik|X-Y|}/(4\pi |X-Y|)$, $H=2(\partial_\nu^- C + k\nu_z J)$ with the outward normal and interior limit, and $R=(I-\Pi_p)S$ on the wall, $\Pi_p$ the Hermitian projection onto the plane trace line. Put $e_0=1/\sqrt{4\pi}$ and $e_1=\sqrt3\cos\theta\,e_0$. For every real axial density $h$ the following statements hold.
At $x=\pi$ or $2\pi$ one has $\|H h\|\ge\|h\|/312$. At the first positive zero $x_*$ of $j_1$, the whole real axial kernel of $H$ equals $\mathbb R(e_0-\delta e_1)$ with $\delta=x_*^2/(\sqrt3(1+x_*^2))$, and
\[
 \left(\|Hh\|^2+|k\langle e_0,Rh\rangle|^2\right)^{1/2}\ \ge\ \|h\|/5000 .
\]
Thus a required nonzero second column satisfying $Hh=0$ and $S h=-i\alpha p$ for some $|\alpha|=1$ is excluded at all three radii, without a short-wall premise. No claim of existence or exclusion of an arbitrary nested pair follows here.

## proof
For $\pi,2\pi$ apply S3 directly. At $x=x_*$ write uniquely
$h=c s+b e_1+y$ with $s$ from S2 and $y$ supported in orders $l\ge2$. Let $M_0=\|H h\|$, $N_0=|k\langle e_0,Rh\rangle|$. The compression of $Hh$ to these higher orders equals $H_*y$ by S2. Hence $\|y\|\le312 M_0$. Row $1$ of $H$ now gives
\[
 2|b|\le M_0+2\|y\|,
\]
since its only contribution from $y$ has coefficient $B_{12} W_2$ and $j_2=-j_0$, $W_2<2$. In particular the kernel is exactly the line claimed.

By S2, $|k\langle e_0,R s\rangle|=x^3/(1+x^2)^{3/2}>9/10$ since $x>4$, and $R e_1=0$. The full norm $\|kR\|\le\|kS\|\le x<5$ follows by the Schur integral bound, since the row and column integrals of the absolute kernel with physical area equal $a$ before multiplication by $k$, by direct polar integration. Therefore
\[
 |c|\le (10/9)(N_0+5\|y\|),\qquad
 \|h\|\le 2|c|+|b|+\|y\|\le 3N_0+4100 M_0 .
\]
Cauchy-Schwarz proves the stated bound. Since $R$ annihilates any density whose single-layer trace belongs to the plane line, this yields the exclusion. The lower bound uses a predetermined constant test and the entire axial space, without assuming injectivity of the joint test.


Use AGENTS.md to verify the above proof for the statement.