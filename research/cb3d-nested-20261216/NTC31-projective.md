# NTC31. Projective critical crossings and a vertical identity of the actual currents

Use N223 in the positive meridian, including any open shell of a hypothetical match. Put $D=\partial_\rho+i\partial_z$ and $P_t=DL_t$ in the notation there. All statements about gradients use local primitives and are unaffected by periods. We use $r=1-2t$ in this note only, and write $R$ for physical distance.

## 1. A two-spinor form of the entire pencil

Set $F=\sqrt\rho(Y+i v),\ G=\sqrt\rho(Y-i v)$, as in N17. Then
\[
 DH=F\bar G,\qquad 4K=|G|^2-|F|^2,\qquad
 4P_t=2DK+k(1+r^2)DH+2r D(T-V).
\]
Write $Q=\log|G/F|$, $\chi=\arg(FG)$ where defined, and $m=|DH|$, $n=DH/m$. Exactly,
\[
  2D(T-V)=-i(\bar G F_z-F\bar G_z)=DH(\chi_z+i Q_z).                \tag{1}
\]
The middle expression holds even at the zeros. For the real component expand $\Im(\bar G F_z-F\bar G_z)$, obtaining $2\rho([Y,Y_z]-[v,v_z])$. For the imaginary component use
$v_\rho=Y_z-ikY,\ v_z=-Y_\rho-Y/\rho-ikv$
to evaluate the negative real part. In detail it equals
$2\rho\Im(\bar Y v_z+\bar v Y_z)=2\rho(-[Y,Y_\rho]+[v,v_\rho])$.
Division by $F\bar G$ gives $-i\partial_z\log(F/\bar G)$, proving (1) on its nonsingular set. No global argument of a spinor is needed.

On $K=0$ with $(Y,v)\ne(0,0)$ one has $m>0$, and
\[
                       4P_t=(1+r n)\{2DK+km(r+n)\}.                 \tag{2}
\]
Indeed $\bar D F=(k-1/(2\rho))G,\ DG=-(k+1/(2\rho))F$ by N17. Hence
$\bar D\log(F/\bar G)=2k\bar n$ on $K=0$, giving
$\chi_z=2k\Re n+Q_\rho$ and leaving $Q_z$ as is. Also $2K=m\sinh Q$ so $mDQ=2DK$ there. Insert into (1) and factor.

At every such critical point with $t\ne0,1$ one has $\Delta_2 L_t=0$. In the notation of N223, $Y,v$ are collinear over $\mathbb R$. When $Y\ne0$ write $v=aY$. The two components of $P_t/\rho$ then read $lB-taA$ and $-lA-taB$, with determinant $l^2+t^2 a^2$ in variables $A,B$. Thus $A=B=C=D_{\rm br}=0$ and both vectors called $P,R$ in N223 are collinear with $Y$. Here $D_{\rm br}$ denotes that note's last bracket, not the differential operator. If $Y=0,\ v\ne0$, use instead the two brackets with $v$. The exact unsquared Laplacian in N223 gives zero in both cases. A nondegenerate such point is necessarily a saddle. This does not assert anything at a common zero of $Y$ and $v$.

## 2. Genuine wall crossings

For a true wall with positive radius and nonzero pressure, write
$N=\nu_\rho+i\nu_z,\ \tau=(\nu_z,-\nu_\rho),\
\nu'=\kappa\tau,\ h=[q,q']/|q|^2,\ l=1-t$.
Then $n=N^2$, $m=\rho|q|^2$ and
\[
   P_t=-\rho |q|^2(l\nu_\rho-i t\nu_z)\,N\,(hN+kt).                 \tag{3}
\]
In fact $DK=-m(h+k\nu_\rho)N$ by N223 and $2\nu_\rho N=N^2+1$. Substitution in (2) gives the displayed factorization. The formula after multiplying $h$ by $|q|^2$ extends through pressure zeros. Such zeros cannot just be removed in a degree computation on the physical domain.

For $t\ne0,1$, a critical crossing at regular pressure requires $\nu_\rho=\epsilon=\pm1,\ \nu_z=0,\ h=-kt\epsilon$. At that point
\[
  {\rm Hess}_{(\nu,\tau)}L_t
    = m l\begin{pmatrix}\kappa h&-h'\\ -h'&-\kappa h\end{pmatrix}.     \tag{4}
\]
Indeed differentiate (3) along the wall, using $N'=-i\kappa N$, and use the trace-zero statement above for the final entry. At $(\kappa h)^2+(h')^2>0$ this is a saddle. The velocity of the critical point as $t$ increases has normal component
\[
       \nu\cdot X'(t)=\frac{-k^2t\kappa}{(\kappa h)^2+(h')^2}.       \tag{5}
\]
Differentiate the critical equation using $\partial_t P_t=-m l k$ there in complex coordinates, and invert (4). For an inner obstacle one uses a smooth finite-order extension in this implicit calculation and retains only the side belonging to the fluid. At an outer wall reached by the total field of the inner obstacle the calculation applies on both sides. A positive parameter at a positively curved radial support crosses into material. A radial indentation has the opposite sign. Tangencies and pressure zeros have not been assumed absent.

## 3. A universal axial-rate integral

For the actual pure wave the derivative fields $Y,v$ come from the outgoing scattered term $s=u-p$ alone. Let
\[
  s=\frac{e^{ikR}}R\sum_{j=0}^{J} a_j(c) R^{-j}
                         +O(R^{-J-2}),\quad c=z/R.
\]
Here each differentiation of the reduced series after removing $e^{ikR}$ is legitimate. This follows by expanding the compact-source outgoing potential, with analytic angular dependence and uniform bounds of each fixed order. Write $a=a_0$. The recurrence obtained by the actual Helmholtz equation is
\[
       2ik(j+1)a_{j+1}
           =((1-c^2)\partial_{cc}-2c\partial_c+j(j+1))a_j .          \tag{6}
\]
With this convention $4\pi\Im a(1)=k\int_{S^2}|a|^2>0$. To verify it integrate the imaginary radial flux of $u$ on a large sphere, zero by the Dirichlet condition and the real equation. The outgoing flux tends to $k\int|a|^2$, that of the plane alone integrates to zero, and the cross term is
$2\pi kR\Re\int_{-1}^1(1+c)e^{ikR(1-c)}a(c)\,dc+o(1)$.
Integration by parts at the forward endpoint gives $-4\pi\Im a(1)$; the next terms tend to zero by the same integration. The far amplitude cannot vanish identically by exterior uniqueness since the plane cannot vanish on the wall.

For every bounded range of fixed $\rho$ as $z\to+\infty$, put $a_*=a(1)$. The expansion in cylindrical variables gives
\[
 e^{-ikz}s= a_*/z+
      (b+ik\rho^2 a_*/2)/z^2+
      \big(d+\rho^2(4ikb-2a_*)/4-k^2\rho^4 a_*/8\big)/z^3
                       +O(z^{-4}).                                  \tag{7}
\]
Indeed the expansion has polynomials in $\rho^2$ and its constant coefficients on the axis are $a_*,b,d$. Substitution into
$(\partial_{zz}+2ik\partial_z+\partial_{\rho\rho}+\rho^{-1}\partial_\rho)(e^{-ikz}s)=0$
determines the two displayed radial polynomials. Consequently
\[
 \begin{split}
  z^2 e^{-ikz}F/\sqrt\rho
    &=i(k\rho-1)a_*\\
    &\quad+z^{-1}\left[2i(k\rho-1)b+
             (-\rho-k^2\rho^3/2+k\rho^2)a_*\right]+O(z^{-2}),\\
  z^2 e^{-ikz}G/\sqrt\rho
    &=i(k\rho+1)a_*+O(z^{-1}).                                      \tag{8}
 \end{split}
\]
In particular, **at $k\rho=1$ the first correction in $F$ is $-a_*/(2kz)$**, irrespective of $b$. Uniformly for bounded $w=z(k\rho-1)$ one has
\[
  Q=\log z+\log\frac{2}{\sqrt{w^2+1/(4k^2)}}+o(1).
\]
The two derivatives do not vanish simultaneously with either spinor on this forward scale. The normalized complex gradient $DH/|DH|$ goes through the upper half-plane from negative to positive real direction in the corresponding limiting layer. In detail its direction is that of $w+i/(2k)$ in the stated scaling, by multiplying the two entries in (8) with conjugation on the second.

At $z\to-\infty$ the first possibly nonzero Taylor term of $a$ at $-1$ has finite order $j_0$ in $c+1$. This follows from analyticity and nontriviality. Each iteration in (6) lowers the order by one with nonzero leading multiplier until $a_{j_0}(-1)\ne0$. Since $1+c=O_\rho(R^{-2})$ at fixed radius, the leading reduced scattered term is $a_{j_0}(-1)R^{-j_0-1}$. Its $\rho$ derivative, including the differentiated exponential, is down by one power of $R$, while $v$ has multiplier $-2ik$ at leading order. Therefore $Q\to0$ at the backward end, including the case of a backward zero.

At a true wall of nonzero pressure $Q=0$ and $\chi=2\arg q$ modulo $2\pi$. On any fixed nonexceptional vertical line the exact result is
\[
 \operatorname{PV}\int_{\{z:(\rho,z)\in{\rm exterior}\}}
        2\Im\!\left(\frac{D(T-V)}{DH}\right)\,dz
         =\log\left|\frac{k\rho+1}{k\rho-1}\right|
                         \quad(\rho>0,\ k\rho\ne1).                 \tag{9}
\]
On each bounded fluid segment between true zero walls the integral by itself is zero. The same holds on bounded exterior segments of one obstacle. Here exclude nontransverse wall lines, wall pressure zeros and lines on which a spinor vanishes identically on an interval. These have measure zero: use regular values of the radius on the compact meridian, finite pressure zeros as in NCH-04 and NCH-12, and interior real analyticity with the nontrivial spinors in N17. Neither spinor can vanish on an open set by its Dirac equations and the far end. A transverse line has finitely many wall intersections. At an isolated zero of either spinor along the line the derivative $Q_z$ is an integer multiple of $1/(z-z_*)$ plus a locally bounded term. Principal values excise equal lengths on its two sides. There are only finitely many such points away from the nonsingular ends and the nonzero boundary values. Thus (9) follows directly from (1), the actual endpoint expansions, and the wall values. At the distinguished radius the forward integral diverges logarithmically if the remaining portions are regular as specified.

Equation (9) has a positive universal end profile even though each shell segment contributes zero. It does not separate the two obstacles. In particular fixed-radius data alone cannot detect a smooth extra incoming term with angular support away from both poles when the new outgoing forward coefficient is still nonzero. An identity obtained solely by this vertical integration should not be used as a purity criterion.
