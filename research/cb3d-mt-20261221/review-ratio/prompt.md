Run_id: 20261221T051750Z_0ada4d90397c. Statement: In three dimensions fix any $k>0$ and real unit $d$. A legal material is a bounded nonempty path-connected open set with connected compact embedded one-sided $C^\infty$ boundary and connected own exterior. Use the true sound-soft total $U_A=e^{ikd\cdot X}+v_A$ with this sole incident wave of coefficient one, $(\Delta+k^2)U_A=0$ on the entire exterior, full zero Dirichlet trace, $v_A$ outgoing with leading term $e^{ik|X|}F_A(\omega)/(4\pi |X|)$. Let $V=\Re(\eta U_A)$ for any one fixed unit phase.

Use orthonormal coordinates $(a,u,s)$ about a wall point, with $a>H(u,s)$ the local fluid, $H$ smooth with zero Taylor series at this point. Assume that $P$ is an exposed transverse crossing with the mirror of this body, $M(a,u,s)=(u,a,s)$, $Md=d$ in the direction variables, and that the two full complex far fields agree. Let the simple slope $V_{au}(P)$ be nonzero.

Then each of $H(u,s)-H(-u,s)$ and $H(u,s)+H(-u,s)$ takes both strictly positive and strictly negative values at $u>0$ in every neighborhood of zero. Moreover, for every finite real number $c$ there is $\epsilon_c>0$ such that in every neighborhood some $u>0,s$ satisfy
$$
               |H(-u,s)-c H(u,s)|>\epsilon_c |H(u,s)|.
$$
If $c=1$ any $0<\epsilon_c<1$ works. No ratio is defined on the zero set. Prove these necessary conditions, not a general uniqueness result.
. Proof:
# theorem thm:physical-offsets

## statement
In three dimensions fix any $k>0$ and real unit $d$. A legal material is a bounded nonempty path-connected open set with connected compact embedded one-sided $C^\infty$ boundary and connected own exterior. Use the true sound-soft total $U_A=e^{ikd\cdot X}+v_A$ with this sole incident wave of coefficient one, $(\Delta+k^2)U_A=0$ on the entire exterior, full zero Dirichlet trace, $v_A$ outgoing with leading term $e^{ik|X|}F_A(\omega)/(4\pi |X|)$. Let $V=\Re(\eta U_A)$ for any one fixed unit phase.

Use orthonormal coordinates $(a,u,s)$ about a wall point, with $a>H(u,s)$ the local fluid, $H$ smooth with zero Taylor series at this point. Assume that $P$ is an exposed transverse crossing with the mirror of this body, $M(a,u,s)=(u,a,s)$, $Md=d$ in the direction variables, and that the two full complex far fields agree. Let the simple slope $V_{au}(P)$ be nonzero.

Then each of $H(u,s)-H(-u,s)$ and $H(u,s)+H(-u,s)$ takes both strictly positive and strictly negative values at $u>0$ in every neighborhood of zero. Moreover, for every finite real number $c$ there is $\epsilon_c>0$ such that in every neighborhood some $u>0,s$ satisfy
$$
               |H(-u,s)-c H(u,s)|>\epsilon_c |H(u,s)|.
$$
If $c=1$ any $0<\epsilon_c<1$ works. No ratio is defined on the zero set. Prove these necessary conditions, not a general uniqueness result.

## proof
By reflection covariance, Rellich and continuation, the fields agree in the unbounded common exterior, so $V$ agrees with its exchange in the local open common sector meeting it. This sector is the positive quadrant in the transverse pair of signed wall heights and is connected in a small coordinate box. Its closure supplies the common jet and the true second wall required below. Since the graph at the point is flat, the formal trace of $V$ on $u=0$ is zero. The two signs for the difference follow from the two signs for $uD$ in balance below by reflection. We include that proof. The relative estimates are derived in the turn and ratio chapters and the sum in the wedge chapter. The reference in ratio to the divergence estimate (T7) uses the displayed components there in polar coordinates, radial and angular: integrate the divergence against the squared function and apply Cauchy–Schwarz, first deleting a small half-disk and then taking its radius to zero. Each chapter has its own labels.
The physical comparison is local to start. Chapter cost2-normal uses R to negate u, and its (3) means V=-V composed with R on a single initial component, which is supplied there as the input to its propagation and infinity argument. The two graph jets for this use both vanish by the present hypothesis; this is the only role of its reference to (1). Boundary finite order there applies without boundary analyticity. The sign lemma is included in full since its estimates are reused for the signed error. Formula labels are internal to chapters.


# Chapter cost2-normal

## 3. 边界非平坦性的局部证明

这里记录下面传播时用的事实，避免把解析性误用到光滑边界外。任一连通流体中的非零实 Helmholtz 解，在一张光滑零壁上光滑到界，就不能在该壁一点全部单侧导数为零。

把场乘 \(e^{k\tau}\) 加一个变量，得四维调和函数。取壁上的局部坐标和有符号法距坐标，保留额外坐标 \(\tau\)，并使微分在原点正交。变换后方程为 \(\operatorname{div}(A\nabla f)=0\)，系数为体积 Jacobian 乘逆度量，法向及切向混合块恒零。关于法距奇延拓 \(f\)，偶延拓各系数，得跨平面的弱解。由于零迹，延拓解 \(C^1\)、分侧光滑，通量相合。实对称矩阵场 \(A\) 一致正定、Lipschitz，\(A(0)=I\)。本节 \(A\) 只记矩阵。

在坐标球内记维数 \(\ell=4,\ \nu=X/|X|,\ \mu=\nu\cdot A\nu,\ Z=AX/\mu\)，则 \(Z=X+O(|X|^2),\ DZ=I+O(|X|)\) 几乎处处。令
\[
 D(r)=\int_{B_r}\nabla f\cdot A\nabla f,\qquad
 F(r)=\int_{\partial B_r}\mu f^2 .
\]
两者在小半径严格正。若能量为零则解局部常零，若面项为零亦由能量分部积分得到同一结论，均与原流体内解析性矛盾。分部积分有 \(D=\int_{\partial B_r} f\,\nu\cdot A\nabla f\)，且几乎处处
\[
 F'=\left(\frac{\ell-1}{r}+O(1)\right) F+2D,\qquad
 D'=\left(\frac{\ell-2}{r}+O(1)\right)D+
  2\int_{\partial B_r}\frac{(\nu\cdot A\nabla f)^2}{\mu}.
\]
第一式对切向场 \(\mu\nu-A\nu\) 与 \(\nabla(f^2)\) 的球面积分分部，该场是 \(O(r)\) 且切散度有界。第二式对
\(Z(\nabla f\cdot A\nabla f)-2(Z\cdot\nabla f)A\nabla f\)
取散度，内部得到 \((\ell-2)\nabla f\cdot A\nabla f+O(r)|\nabla f|^2\)，球面上 \(Z\cdot\nu=r\)。分两侧计算时界面项相消。于是 Cauchy 不等式给 \((rD/F)'\ge-CrD/F\)。局部绝对连续性使 \(rD/F\) 在趋零时有上界，积分 \(F'/F\) 得 \(F(r)\ge c r^M\)，\(M\) 有限。若原解在该点平坦，则提升、换坐标和奇延拓后函数值仍超任意幂衰减，矛盾。

## 4. 在同一个比较分支上传播同向接触

**引理 2**　设 \(A_i\) 是两件合法材料，\(G_i\) 是各自外域，\(V_i\) 是各自外域中非零实 Helmholtz 解，光滑到界且在各自完整边界上为零。若在 \(G_1\cap G_2\) 的一个连通分支 \(D_*\) 上 \(V_1=V_2\)，且 \(P\in\partial D_*\) 是两壁同向接触、两图射流相同的一点，则 \(A_1=A_2\)，\(D_*=G_1=G_2\)。

在 \(P\) 附近取同一正法向 \(a\)，两流体为 \(a>H_i(Y)\)。足够小的柱盒内共同流体为 \(a>\max(H_1,H_2)\) 的截段，选盒使两图离上下底有正间隙。该流体连通且与 \(D_*\) 相交，故全在 \(D_*\)。若两图不局部相等，则交换指标后可取 \(Y_n\to0\) 属于开集 \(H_1>H_2\)。在这个开集内 \(V_2(H_1(Y),Y)=0\)，由共同流体内相等和 \(V_1\) 的零迹得到。记 \(h=H_1-H_2\)，用 \(V_2\) 自己的零迹并除以 \(h>0\)，得
\[
 \partial_a V_2(H_2(Y),Y)
 =-h(Y)\int_0^1(1-\sigma)\,
       \partial_a^2 V_2(H_2(Y)+\sigma h(Y),Y)\,d\sigma .          \tag{4}
\]
这条等式在开集上可以任意次微分。右边积分及每个固定阶的导数一致有界，而 \(h\) 的每一阶导数在 \(Y_n\) 上都趋于零。故左边在 \(0\) 的整个射流为零。取 \(r=a-H_2(Y)\) 展平，值及 \(\partial_r\) 的全部切向导数为零。方程中 \(\partial_r^2\) 系数为 \(1+|\nabla H_2|^2\)，递推给出 \(V_2\) 的全部单侧导数为零，违背第 3 节。由此两壁在 \(P\) 的一个邻域内连同流体侧相同。

在 \(\partial A_1\) 上取所有属于 \(\partial D_*\)、并且两壁在邻域内连同朝向相同的点，形成集合 \(S\)。刚才证明 \(P\in S\)。柱盒内的连通性保证 \(S\) 相对开。若 \(P_j\in S\) 趋于 \(P'\in\partial A_1\)，则 \(P'\in\partial A_2\cap\partial D_*\)，两壁法向一致。在 \(P'\) 的共同图坐标内，两图每阶导数在 \(P_j\) 相等，故在 \(P'\) 相等。再次使用 (4) 得 \(P'\in S\)。所以 \(S\) 相对闭，由连通性 \(S=\partial A_1\)。它也在连通的 \(\partial A_2\) 中开闭，故两完整壁相同。两件材料的内侧相同，因而材料相同。例如在去掉共同边界的每个分支中，材料归属恒定，取分支的一个边界点即可比对。自身外域连通即得最后断言。

这一步只从邻域内**已在一个确定分支上证明的场等式**出发。不从远场相等推断某个隐藏分支内两解相等，亦不要求能沿一条直线到达无穷远。

## 5. 纯平面波在无穷远处的封闭

将引理 2 用于 \(A,RA\) 及 \(V,-V\circ R\)。二者各自非零，因为实入射在趋向无穷的适当平行线上为非零常数，而散射项衰减。两图 \(H(u,s),H(-u,s)\) 由 (1) 具有相同的零射流。(3) 已给出分支上的实相等。故 \(A=RA\)，且 (3) 在全部 \(G\) 上成立。

取平行于 \(\Pi\) 的单位方向 \(e\)，只要求 \(e\cdot d=0\)，三维总能取到。沿 \(X+te,\ t\to+\infty\) 两个入射值不变，散射项趋零，故
\[
            \Re\{\eta(p+p\circ R)\}=0
\]
在整个空间成立。于是出射场 \(w=\eta(v+v\circ R)\) 在 \(G\) 上纯虚。仿射平面反射保持 Helmholtz 方程和出射性，例如由出射远场及一阶导数展开直接得到。对每个充分大的半径 \(r\) 都有 \(\Im\int_{|X|=r}\bar w\,\partial_r w=0\)。趋于无穷得到 \(k\int_{\mathbb S^2}|w^\infty|^2=0\)，Rellich 引理及连通性给 \(w=0\)。在共同零壁上取迹便有 \(p+p\circ R=0\)。但 \(X=P+Y_\parallel+u e_u\)，其中 \(Y_\parallel\) 平行于 \(\Pi\)，有
\[
 p(X)+p(RX)=2e^{ikd\cdot(P+Y_\parallel)}\cos(k u\,d\cdot e_u).
\]
其零集为空或离散平行平面之并，无法包含紧致连通无边界光滑曲面。否则该曲面位于一个平面中，又因同维而在该平面内开，矛盾。定理 1 证毕。这个推理也处理了实入射本身恰好关于 \(\Pi\) 奇的相位。


# Chapter signed

# A sign test directly on a true flat discrepancy

We prove a boundary sign lemma for a Helmholtz field on a curved wall. The *function* may have both signs. The relevant classical comparison is M. S. Baouendi and L. P. Rothschild, [Harmonic functions satisfying weighted sign conditions on the boundary](https://www.numdam.org/article/AIF_1993__43_5_1311_0.pdf), Ann. Inst. Fourier 43 (1993), 1311–1318, Theorem 1. Their half-space theorem for harmonic functions includes homogeneous polynomial weights. Here we need no polynomial weight but the boundary can be nonanalytic, and in applying the lemma it will only be $C^{1,1}$. We give the proof. No general assertion about the boundary sign problem on arbitrary curved hypersurfaces is needed.

## 1. Local lemma

Use Cartesian coordinates $(a,Y)\in\mathbb R\times\mathbb R^2$ at zero. In a neighborhood put $D=\{a>h(Y)\}$ where $h(0)=0$ and $h\in C^{1,1}$. Assume
$$
       |h|+|\nabla h|+|\nabla^2 h|\le C |Y|^{60}                  \tag{S1}
$$
almost everywhere there. Let $w$ be real and $C^{1,1}$ up to the wall locally and solve $(\Delta+k^2)w=0$ in $D$ for fixed $k>0$. Suppose the value and first derivatives are $O_N(|X|^N)$ for every $N$ from the fluid side, and the trace on the graph has one weak sign in a neighborhood. Then $w$ vanishes in an open fluid neighborhood. The exponent in (S1) is just a convenient finite number.

The idea of the argument is to use all odd zonal harmonics at integer singular orders for the sign, and move off the spectrum by a half step to bound the error from the curved wall. Cutting at an order-dependent radius makes this error absorbable. The result gives faster than exponential decay in the inverse radius, which is impossible on an open cone for a nonzero solution.

## 2. The cylinder and its inverse estimate

Replace $w$ by $-w$ if needed for nonnegative trace. Write $a=b+h(Y)$ and in $(b,Y)$ use $r=e^{-t}$, angular variable $\theta\in S^2_+=\{\theta_b>0\}$. Denote the resulting field by $v(t,\theta)$ and its trace on the equator by $g\ge0$. With product measure $dt\,d\theta$ on $\mathcal C=\mathbb R\times S^2_+$ its equation for large $t$ is
$$
       P v=0,\qquad P=P_0+k^2 e^{-2t}+\mathcal E,\qquad
       P_0=\partial_t^2-\partial_t+\Delta_{S^2}.                 \tag{S2}
$$
Here $\mathcal E$ is a divergence form second-order operator plus first-order terms, the coefficients of both being $O(e^{-60t})$ in $W^{1,\infty}$ on each unit slab starting at $t$. In fact the Cartesian matrix in the flattened variables is
$$
        \begin{pmatrix}1+|\nabla h|^2&-\nabla h^T\\
                         -\nabla h&I\end{pmatrix}.
$$
The change from the identity matrix obeys the claimed slab estimates by (S1). The Euclidean measure becomes $e^{-3t}dt\,d\theta$, and the gradient in an orthonormal moving frame becomes $e^t$ times the product gradient with a sign on the $t$ coordinate. Multiplying the equation by $r^2$ yields (S2). In particular $\mathcal E$ itself and its formal adjoint cost at most a constant times $e^{-60t}$ times derivatives through order two of a test on each such slab. This uses only one derivative of the matrix.

Let $n$ be a large odd positive integer, $T=(\log n)/2$, $\tau=n-1/2$. Extend (S2) to the entire cylinder by multiplying the potential and the perturbation coefficients, inside any divergences, by a fixed smooth cutoff shifted to be zero for $t\le T-1$ and one for $t\ge T$. Use $P$ for the extended operator as well. With zero Dirichlet boundary on the equator set
$$
                       P_\tau=e^{\tau t}P e^{-\tau t}.
$$
For the $L^2$ adjoint Dirichlet equation $P_\tau^* z=f$ with smooth compactly supported interior $f$ we have, for all sufficiently large $n$,
$$
            \|z\|_{H^2(\mathcal C)}\le C n\|f\|_2,\qquad
            \|z\|_{W^{2,4}(\mathcal C)}\le C n^3(\|f\|_2+\|f\|_4).
                                                                    \tag{S3}
$$

Indeed use Fourier transformation in $t$ and odd spherical harmonics across the equator for the unperturbed operator. At degree $l\ge1$ the symbol up to conjugation is
$$
                (i\xi-\tau+l)(i\xi-\tau-l-1).
$$
Its modulus is $\ge c n$ and also $\ge c(1+\xi^2+l^2)/n$. For the second bound split at $|\xi|+l=4n$ and use both factors in the large range. The $H^2$ estimate follows by the full-sphere transform of the odd extension, or equivalently the product Dirichlet elliptic estimate. Thus the inverse maps $L^2$ into $H^2\cap H_0^1$ with norm $O(n)$ and into $L^2$ with norm $O(1/n)$. The potential times this inverse costs $O(n^{-2})$ on $L^2$, and the adjoint of the conjugated perturbation composed with it costs at most $C n^2 e^{-60T} n$. The same bounds hold for the direct problem. Neumann series gives the inverse and the first bound of (S3).

For the second bound, the equation with leading Laplace operator on the cylinder has right-hand side consisting of $f$, lower order terms bounded in $L^4$ by $C n^2\|z\|_{H^2}$ by the three-dimensional $H^1$ embedding, and a second-order term bounded by $C n^{-30}\|\nabla^2 z\|_4$. For rigor in obtaining the higher regularity, put the second-order perturbation on the left together with $\partial_t^2+\Delta_{S^2}-1$, using nondivergence form for this step. The Dirichlet inverse of the latter maps $L^p$ into $W^{2,p}$ for $p=2,4$ with a constant independent of $n$. These ordinary elliptic bounds on this product follow from the local interior and Dirichlet $W^{2,p}$ estimates summed on uniformly overlapping slabs, with the $L^p$ bound from testing the shifted equation by $|z|^{p-2}z$ first on smooth bounded truncations, or from the contractive Dirichlet heat semigroup integrated with $e^{-t'}dt'$. The small perturbation is inverted by the same convergent series on both spaces for data in their intersection. Uniqueness in $H^2$ identifies the two solutions. This proves (S3). In particular the boundary conormal derivative in the Green identity for $P_\tau$ is bounded pointwise by the second right-hand side of (S3), by the uniform $W^{2,4}\subset C^1$ bound and zero trace of $z$.

## 3. Positive moments and the perturbation estimate

Let $\chi(t)=\chi_0(t-T)$ be smooth, zero for $t\le T$ and one for $t\ge T+1$, with $0\le\chi\le1$. Define
$$
       Z=e^{\tau t}\chi v,\qquad
       M_n=\int_{\partial\mathcal C}e^{nt}\chi g,\qquad
       A_n=C_0^n n^{n/2}.
$$
The constant $C_0>1$ may be enlarged a fixed number of times below. Each $M_n$ is finite by flatness. The norm of $Z$ in the sum $L^2+L^{4/3}$ obeys
$$
       \|Z\|_{2+4/3}\le C n^3(M_n+A_n).                          \tag{S4}
$$
Indeed pair with any smooth compactly supported $f$ of $\|f\|_2+\|f\|_4\le1$. The Green identity with $z$ of (S3) bounds the pairing by the conormal bound times the $L^1$ boundary trace of $Z$, and the $L^2$ norm of $z$ times the $L^2$ norm of $e^{\tau t}[P,\chi]v$. The trace has norm at most $M_n$ because $g\ge0$ and $t>0$. The commutator is supported on $T\le t\le T+1$ and costs at most $A_n$ by the local value and first derivative bounds. The identity follows first with another cutoff at large $t$ and then by the flatness of the field and first derivatives there. This proves (S4) by duality with $L^2\cap L^4$, using density and the ordinary dual of the intersection, also obtainable by Hahn–Banach on the diagonal in $L^2\oplus L^4$.

Take the odd zonal spherical harmonic $Y_n$ equal to a multiple of the Legendre polynomial $P_n^{\rm Leg}(\theta_b)$ normalized by its inward equatorial derivative one. Use
$$
 \Phi_n=e^{nt} S_n(k e^{-t})Y_n,\qquad
 S_n(z)=\sum_{j\ge0}
 \frac{z^{2j}}{2^j j!\prod_{\ell=0}^{j-1}(2n-1-2\ell)} .
$$
This test has zero boundary value and solves
$$
      (\partial_t^2+\partial_t+\Delta_{S^2}+k^2e^{-2t})\Phi_n=0
$$
by the radial recursion. All denominators in the product are nonzero odd integers. Hence $S_n$ is $1+O_k(e^{-2t})$ with the same order for each of its first two $t$ derivatives after subtracting one. We have $\|Y_n\|_{C^2}\le C n^4$: the Legendre polynomial has supremum at most one on $[-1,1]$ (for example by its integral representation), its derivative at zero has magnitude $n!!/(n-1)!!\ge1$ for odd $n$, and the polynomial Markov bound applied twice suffices.

In the Green identity between $P(\chi v)=[P,\chi]v$ and $\Phi_n$, its boundary conormal has a fixed sign and magnitude at least $\tfrac12 e^{nt}$ for $n$ large, since it is the normal derivative multiplied by the normal-normal entry of the leading matrix. Its perturbation term in the volume is $(\mathcal E^*\Phi_n)\chi v$. There is no boundary term involving the unknown normal derivative of the solution. The integral with $[P,\chi]v$ is bounded by $A_n$ after enlargement. Consequently
$$
  \begin{split}
     \tfrac12 M_n
       &\le A_n+C n^6\int_{t\ge T} e^{-(60-1/2)t}|Z|\\
       &\le A_n+C n^6 e^{-(60-1/2)T}\|Z\|_{2+4/3}\\
       &\le A_n+C' n^{9-(60-1/2)/2}(M_n+A_n).
  \end{split}                                                     \tag{S5}
$$
Here derivatives of order at most two in $\mathcal E^*\Phi_n$ suffice, and the decaying exponential has the required $L^2\cap L^4$ norm. Truncation at the upper end is again justified by flatness. Absorbing gives
$$
              M_n+\|Z\|_{2+4/3}\le C_1^n n^{n/2}                \tag{S6}
$$
for every sufficiently large odd $n$. In particular we have not used a uniform inverse exactly on a spherical eigenvalue. Nor have we estimated the moment of an unsigned trace by a signed one without a sign assumption.

## 4. The resulting decay is impossible

In any fixed cone of directions strictly inside the fluid tangent hemisphere, take points at distance $r_0$ from zero. The original field on a ball of radius $c r_0$ there corresponds in the flattened cylinder to a subset of bounded volume where $|\log r_0+t|\le C$ with $C$ fixed. The Jacobian to physical volume is $e^{-3t}$. The local Helmholtz mean estimate (or harmonic mean after adjoining a variable with factor $e^{k x_4}$) and (S6) give, whenever $-\log r_0\ge T+C+1$,
$$
            |w(X)|\le C_2^n r_0^{n-1/2} n^{n/2}.
$$
Choose the largest odd $n\le\epsilon r_0^{-2}$ for a fixed sufficiently small $\epsilon$. The cutoff condition holds and $C_2\sqrt\epsilon<1/2$. Thus on the cone $|w(X)|\le C e^{-c/r_0^2}$.

Here is a local complex-variable verification that this forces vanishing. Work uniformly for directions $e$ sufficiently close to the positive normal. Cut $D$ by a small graph box around zero. Green's representation uses the fundamental solution $e^{ik|X-Y'|}/(4\pi |X-Y'|)$ and its first derivatives with integrable wall data, bounded on the local faces. For the graph sources near zero, after reducing the angular neighborhood and the box, the distance in angle from $e$ to every such source direction is greater than a fixed $\psi>\pi/4$, which we may take less than $\pi/2$. The zeros of
$$
   (\zeta e-Y')^2=(\zeta-e\cdot Y')^2+|Y'-(e\cdot Y')e|^2
$$
have those positive and negative arguments. Hence on any slightly narrower sector of half-angle still greater than $\pi/4$, each factor has magnitude at least $c(|\zeta|+|Y'|)$; the square root is chosen from the positive real axis. The other faces are separated. This gives a holomorphic extension with at most a fixed power loss as $\zeta\to0$. Choose $\alpha<2$ with $\pi/(2\alpha)$ strictly inside that half-angle. Compose with $\zeta=(D_0+z^{1/\alpha})^{-1}$ on $\Re z>0$ for large $D_0$ and divide by $(1+z)^p$ for large integer $p$. The result $F$ is bounded, with $|F(R)|\le C\exp(-cR^{2/\alpha})$ for all large real $R$.

To see directly the impossibility for a nonzero bounded $F$, normalize its bound to one and fix $x_0>0$ with $F(x_0)\ne0$. On a right half-disk of fixed radius 8 cut along $[1,2]$, the harmonic measure of that slit at $x_0/R$ is at least $c x_0/R$ for large $R$. For example the measure is a positive harmonic function off the slit, zero on a smooth straight segment about the origin, with positive normal derivative there by Hopf's lemma. Equivalently one can use a nonnegative continuous nonzero boundary bump on the interior of the slit instead of its indicator. Apply the subharmonic maximum principle to $\log|F(Rz)|$ there. It gives $-\log|F(x_0)|\ge c' R^{2/\alpha-1}$ for large $R$, impossible. Thus the real field vanishes on each of an open cone of rays, proving the lemma.


# Chapter balance

# Both signs must pay the same large moments

We stay with one true total, one fixed real projection and the second comparison across the plane $u=0$ of cost2-normal. The construction below removes the ordering hypothesis and treats pressure of any finite order. For a simple pressure slope the conclusion is purely geometric.

## 1. The quantities

In orthonormal coordinates $(a,u,s)$ about a point $P$ suppose the fluid locally is $a>H(u,s)$, where $H$ has zero Taylor jet. Write $Y=(u,s)$, $r=|Y|$ on the tangent plane,
$$
 V=\Re(\eta U_A),\quad R(a,u,s)=(a,-u,s),\quad W=V+V\circ R .
$$
Assume
$$
       V(a,0,s)=0\qquad\text{as a formal series at }P.           \tag{B1}
$$
Thus $W$ is flat, by parity and the Helmholtz recursion in $u$. This is a necessary condition for the mirror rows (9) when $M$ interchanges $a,u$: those rows give equality of the reflected formal fields by the same recursion with respect to the normal to the original mirror, and the Dirichlet trace imposes zero formal restriction to $a=0$. It is also necessary in an arbitrary equal-data orthogonal crossing with the other wall tangent to $u=0$ to infinite order, by taking limits of the equality of derivatives from the unbounded common fluid. Even without either application we can work directly with (B1).

Use a smooth extension for jets and estimates only, writing
$$
 V(a,Y)=(a-H(Y))Q(a,Y),\quad
 Q(a,Y)=\int_0^1 V_a(H(Y)+v(a-H(Y)),Y)\,dv .
$$
Set
$$
 H_e=\frac{H(u,s)+H(-u,s)}2,\quad D=\frac{H(u,s)-H(-u,s)}2,
 \quad q(Y)=V_a(H(Y),Y),\quad
 q_o(Y)=\frac{q(u,s)-q(-u,s)}2 .
$$
The quantity $q$ is a true wall derivative, the normal pressure divided by the factor $\sqrt{1+|\nabla H|^2}$, by the trace condition. Its formal series is nonzero by boundary finite order (cost2-normal §3) and odd in $u$ by (B1), the equation and flatness of $H$. The same nonzero series belongs to $q_o$. Define the signed scalar
$$
          L(Y)=D(Y)q_o(Y),\qquad
          B_n=\int_{0<r<r_*} r^{-n}|L(Y)|\,\frac{dr}{r}\,d\theta,
               \qquad Y=r(\cos\theta,\sin\theta).                 \tag{B2}
$$
The radius $r_*>0$ is any sufficiently small fixed number. Write $B_n^\pm$ for the corresponding positive and negative masses. Flatness ensures finiteness for each $n$. Neither $W$ nor $L$ can vanish identically near the point on the relevant side. Indeed vanishing of $W$ on a local open comparison gives the contradiction of cost2-normal §§3–5 on that comparison component. If $L=0$ near zero, $D=0$ there since some derivative of $q_o$ is bounded away from zero and its zero set therefore has empty interior. Now $W$ has zero trace on the actual common wall there and is flat, which contradicts boundary finite order unless it vanishes locally, already excluded. Thus $B_n>0$ and $B_n^{1/n}\to\infty$ by testing any sufficiently small fixed annulus of positive mass and then shrinking the chosen annulus.

We prove the necessary conditions
$$
     \sum_{n=1}^\infty B_n^{-1/n}<\infty,\qquad
     \frac{B_n^+}{B_n}\longrightarrow\frac12,\qquad
     \frac{B_n^-}{B_n}\longrightarrow\frac12                    \tag{B3}
$$
where the **two limits** are through positive odd $n$. In fact for every $J>0$, uniformly for $|m|\le n-1$ with $m\equiv n-1\bmod2$,
$$
  \left|\int_{0<r<r_*} r^{-n} S_n(kr)e^{im\theta} L(Y)
                                      \,\frac{dr}{r}\,d\theta\right|
                            \le C_J n^{-J} B_n .                 \tag{B4}
$$
Here $S_n$ is the exact radial factor of signed.md. The estimate includes even $n$ with the corresponding odd angular frequencies. If $q_u(P)\ne0$, then $q_o/u$ is smooth of strict sign near $P$. For (B3), including the series, $L$ can then be replaced by $uD$, involving only the tilted wall on one body. For the stronger (B4) the actual $q_o$ is retained. We will deduce also
$$
                      \sum_{n=1}^\infty (B_n^\pm)^{-1/n}<\infty
                                                               \tag{B5}
$$
separately, including for $uD$ in the slope case.

## 2. A smooth comparison region

All uses of $W$ below as a solution are inside the common fluid of $A,RA$. We replace its local lower endpoint $H_e+|D|$ by $h=H_e+E$ with a smooth nonnegative even-in-$u$ function satisfying
$$
 |D(Y)|\le E(Y)\le C\sup_{|Y'-Y|\le C r^6}|D(Y')|,\qquad
                    E \text{ flat at zero}.                    \tag{B6}
$$
Here and below local radii may be reduced. One construction uses a dyadic radial partition on annuli of size $2^{-j}$, refined by a translated lattice partition at spacing $2^{-6j}$. Use a smooth nonnegative partition built by normalizing bumps on enlarged lattice squares, tensoring the one-dimensional translates; multiply by the radial partition. For each piece take the supremum of $|D|$ on its closed support and form the partition average. The overlap is bounded, all fixed derivatives of the partition at a point are bounded by fixed inverse powers of $r$, and the sampled values are flat at zero. This proves smoothness after assigning zero jets. Taking the even part preserves (B6). In particular every fixed derivative of the new graph is flat at zero. The region $a>h$ is contained in the true comparison; the graph need not belong to a physical material.

Use $w=-W/2$ in the notation of signed.md, $X=(h(Y),Y)$, and $g(Y)=w(X)$. The latter denotes the same trace when pulled to the equator. Let
$$
 I_L(Y)=\int_{|Y'-Y|<r^4}|L(Y')|\,dY',\qquad
 I_W(X)=\int_{|X'-X|<r^4,\ a'>h(Y')} |W(X')|\,dX'.
$$
Both are flat in the sense of bounds of all positive powers. For any $M>0$ we have
$$
                  |g(Y)-L(Y)|
                          \le C_M r^M (I_L(Y)+I_W(X)).           \tag{B7}
$$

First, for every $Y'$ within $C r^6$ of $Y$ one has
$$
                  |D(Y')|\le C I_L(Y)^{2/3}.                    \tag{B8}
$$
To justify it even at pressure zeros of high order, let $j$ be the finite vanishing order of $q_o$ at zero. Some directional derivative of order $j$ is bounded away from zero near zero. On a disk of radius $\rho<r^4/2$ centered at $Y'$, with $\rho$ small, the subset where $|q_o|<c_0\rho^j$ has area at most half that of the disk if $c_0$ is sufficiently small. Indeed on each line parallel to that direction its length is at most $C c_0^{1/j}\rho$, since $j+1$ suitably separated points of small value would contradict the derivative bound by divided differences. More explicitly from a set of length $l$ one can select $j+1$ points with mutual separation $\ge l/(4(j+1))$ by successive deletion, and the divided difference has size at most $C_j c_0\rho^j/l^j$. Integrate the bound on slices. (For $j=0$ no exceptional set is needed.)

On the remaining set a Taylor polynomial for $D$ of degree $p-1$ at $Y'$ has central value bounded by $C_p$ times its average absolute size there. This is uniform over subsets of relative area at least $1/2$: on rescaling to the unit disk, normalized polynomials with coefficient norm one form a compact set and a nonzero limiting polynomial has zero set of area zero, by slicing. The Taylor remainder is at most $C_p\rho^p$. Hence
$$
         |D(Y')|\le C_p\big(\rho^{-2-j} I_L(Y)+\rho^p\big).
$$
Take $p\ge2(2+j)$, $\rho=I_L(Y)^{1/(p+2+j)}$ when positive, allowed by flatness, or let $\rho$ decrease to zero if the integral is zero. This proves (B8).

Similarly $|W_a(X)|\le C I_W(X)^{2/3}$. In an interior cone at $X$ of radius $\rho<r^4/2$ use the Taylor expansion of the ambient extension to degree eleven, obtaining the bound $C(\rho^{-4} I_W+\rho^{11})$ by scaling polynomial coefficients. Take $\rho=I_W^{1/15}$ or pass to the limit in the zero case. No equation for an extension below the graph is used.

By direct expansion at the midheight,
$$
   -W(H_e(Y),Y)/2
        =D(Y)\frac{Q(H_e(Y),u,s)-Q(H_e(Y),-u,s)}2
        =L(Y)+O(|D(Y)|^2).
$$
Moving up to $h$ changes this by at most $C(E|W_a(X)|+E^2)$ by Taylor expansion from the upper endpoint. Thus the total error is at most $C(I_L^{4/3}+I_W^{4/3})$, proving (B7). This quadratic estimate is the reason for using a common smooth majorant and the actual odd pressure, instead of imposing a sign on the trace at the folded graph.

## 3. The estimate with arbitrary equatorial harmonics

We use the cylinder (S2), the cutoff $\chi$, $T=(\log n)/2$, $\tau=n-1/2$ and the sum-space estimate of (S3)–(S4) in signed.md. Here $n$ may be either parity since only the half-integral inverse has so far been used. For clarity write
$$
 Z=e^{\tau t}\chi v,\quad Z_n=\|Z\|_{2+4/3},\quad
 A_n=C_0^n n^{n/2},\qquad
          G_n=\int_{\partial\mathcal C} e^{nt}\chi |g| .
$$
Then $Z_n\le C n^3(G_n+A_n)$ from the same Green pairing with absolute values. We can enlarge $C_0$ finitely many times in each estimate, always independently of $n$.

For each $J>0$ equation (B7) gives
$$
 \int_{\partial\mathcal C}e^{nt}\chi |g-L|
                  \le A_n+C_J n^{-J}(B_n+Z_n).                 \tag{B9}
$$
On $T\le t\le T+2$ use boundedness and enlarge $C_0$. For $t\ge T+2$ and $r=e^{-t}$, the flat coordinate change and its inverse are Lipschitz. Radii in either local integral in (B7) have $|t'-t|\le C r^3$, and $\chi(t')=1$. Since $n\le r^{-2}$ here, the weights at those radii have bounded ratios. Area in $I_L$ is $r'^2\,dt'\,d\theta'$ and volume in $I_W$ is $r'^3\,dt'\,d\theta'$ in the flattened variables, using the respective angular measures. Thus
$$
         I_L(Y)\le C r^{2+n} B_n,\qquad
         I_W(X)\le C r^{3+\tau} Z_n .
$$
For the second bound use Hölder on a cylinder slab of uniformly bounded measure in each part of the sum space. Now (B9) follows by taking $M$ in (B7) large enough and integrating $r^{M+2}$ and $r^{M+3-1/2}$ in $t$. In particular
$$
             Z_n\le C n^3(B_n+A_n),\qquad G_n\le C(B_n+A_n)     \tag{B10}
$$
by absorption. The integral of $r^{-n}|L|$ omitted by $\chi$ costs at most $A_n$, since $r\ge e^{-T-1}$ there and $L$ is integrable with $dr/r$.

For $|m|\le n-1$, $m\equiv n-1\bmod2$, choose the degree $n$ spherical harmonic $Y_{nm}$ vanishing at the equator and with inward derivative $e^{im\theta}$ there. It has a polynomial bound in $n$ in $C^2$, uniformly in the indicated $m$. One verification uses unit $L^2(S^2)$ harmonics with polar axis $b$, $\ell=|m|$, $i=(n+\ell-1)/2,\ j=(n-\ell-1)/2$. From the associated Legendre formula the squared modulus of the equatorial derivative is
$$
   \frac{2n+1}{4\pi}\frac{(n-\ell)!}{(n+\ell)!}
         \left(\frac{(n+\ell)!!}{(n-\ell-1)!!}\right)^2
   =\frac{2n+1}{4\pi}
          \frac{(2i+1)!}{4^i(i!)^2}\frac{(2j+1)!}{4^j(j!)^2}.
$$
The derivative follows also by extracting the linear term from Rodrigues' formula. Each last factor is at least one by the central binomial lower bound. Normalization by this derivative and the ordinary spherical Sobolev bound $\|Y\|_{C^2}\le C\|(1-\Delta_{S^2})^2Y\|_2$ prove the claim.

Test with $e^{nt} S_n(k e^{-t})Y_{nm}$ just as in (S5). The interior equation for the unperturbed adjoint is exact. On the boundary the normal-normal matrix entry differs from one by $O_M(e^{-Mt})$ for **every** $M$ because $h$ is smooth flat. The same bound holds for the matrix perturbation in $W^{1,\infty}$ on slabs. The boundary error is at most $C_M e^{-MT}G_n$ and the volume error at most $C_M n^6 e^{-(M-1/2)T} Z_n$ by the argument of (S5). There is a cutoff term at most $A_n$. Replace the trace by $L$ using (B9) and the uniform bound for $S_n$, and include the omitted integral outside the cutoff. For every $J$ we obtain
$$
 \left|\int_{0<r<r_*} r^{-n} S_n(kr)e^{im\theta} L(Y)
                                      \frac{dr}{r}\,d\theta\right|
                \le C_J n^{-J} B_n + C_J^n n^{n/2}.              \tag{B11}
$$
No estimate of the sign of $W$ on the envelope, or continuation of the physical solution into the material, was used.

## 4. The necessary moment growth

We prove that divergence of $\sum B_n^{-1/n}$ would force $W$ to vanish. Choose $C_0$ large enough in (B10), fix that choice, and set
$$
       M_n=B_n+C_0^n n^{n/2}\quad(n\ge1),\qquad M_0=B_0+1.
$$
This is log-convex by Hölder, convexity of $x\log x$ with value zero at zero and the two-term Hölder inequality. Both $B_n/B_0$ and $M_n/M_0$ have nondecreasing $n$th roots and are positive. If $\sum B_n^{-1/n}$ diverges then so does $\sum M_n^{-1/n}$. Indeed the second sequence of reciprocals is comparable to the minimum of $(B_n/B_0)^{-1/n}$ and $n^{-1/2}$. By dyadic condensation for nonincreasing sequences the condensed series for the minimum still diverges: at every dyadic index where the second term is chosen the condensed term is $\ge1$, or eventually only the first is chosen.

Put $\lambda_n=M_n/M_{n-1}$, nondecreasing and tending to infinity, and
$$
             T_*(s)=\sup_{n\ge0}\frac{M_0 s^n}{M_n}.
$$
Then
$$
 \int_1^\infty \frac{\log T_*(s)}{s^2}\,ds=\infty               \tag{B12}
$$
under this divergence hypothesis. In fact the logarithm is $\sum_{n\ge1}\log^+(s/\lambda_n)$, and each $\lambda_n\ge1$ contributes $1/\lambda_n$ to the integral. To see that $\sum 1/\lambda_n$ diverges, put $a_i=1/\lambda_i$. The geometric mean $(\prod_{i\le n}a_i)^{1/n}$ is bounded by $C n^{-2}\sum_{i\le n} i a_i$ by arithmetic-geometric means applied to $i a_i$ and $(n!)^{1/n}\ge n/e$. Summing proves the implication.

Consider now the actual homogeneous $w$ in the region above the smooth graph $h$. On the set of points in a small physical ball of radius $C_2\rho$ at the origin and with clearance at least $c_2\rho^2$ from $a=h(Y)$, any fixed Cartesian derivative $w_\gamma$ satisfies
$$
             |w_\gamma|\le
          C_\gamma \rho^{-N_\gamma}/T_*(c_3/\rho)               \tag{B13}
$$
for some $c_3>0$. Here $C_2,c_2$ are fixed; we give details because the restriction $T=(\log n)/2$ in (B10) cannot be dropped. For $n\le c_4/\rho^2$ choose $c_4$ small so that the flattened radius in this ball and in smaller balls of radius $c_2\rho^2/2$ centered at the points is at most $e^{-T-1}$. From (B10), the integral of $|w|$ there is at most $C n^3 M_n (C_5\rho)^{\tau+3}$, by integrating the factor $e^{-(\tau+3)t}$ against $Z$ on a half-cylinder and using Hölder in each summand. Interior derivative estimates on the smaller balls cost fixed powers of $\rho^{-1}$. Thus
$$
        |w_\gamma|\le C_\gamma \rho^{-N_\gamma} M_n(C_6\rho)^n .
$$
This holds also for the finitely many low indices by smoothness or flatness after adjustment. For $n>c_4/\rho^2$ we have $M_n(C_6\rho)^n\ge1$ on increasing $C_6$ once, so that the bound still holds by local boundedness of the fixed derivatives. Taking the infimum proves (B13).

We include the normal-complexification argument for arbitrary $T_*$. For $z=x+iy$ with $\Re(1/z)>D_0$ and $\rho=|z|$, one has $x>D_0\rho^2$. All points $(x,Y)$ with $|Y|\le 2\rho$ have the clearance in (B13) for large $D_0$, since $h=O(|Y|^2)$. To evaluate $w_\gamma$ at complex normal coordinate $z$ and $Y=0$, solve
$$
        T_{yy}=(\Delta_Y+k^2)T,\qquad
        T|_{y=0}=w_\gamma(x,Y),\qquad
        T_y|_{y=0}=i\partial_x w_\gamma(x,Y).
$$
Use smooth cutoffs in $Y$ supported within that disk and one on $|Y|\le 3\rho/2$. Fix the cutoff at the center of a small parameter neighborhood and change it on passing to another neighborhood. The values at the desired points are independent of these choices by speed-one domain of dependence. Explicitly, the energy density $(|T_y|^2+|\nabla_Y T|^2+|T|^2)/2$ has flux $\Re(\bar T_y\nabla_Y T)$ of modulus at most the density, and the remaining term in the energy derivative is bounded by $C_k$ times the density. Integrating on shrinking disks and applying Gronwall proves dependence, for either sign of $y$. Existence for smooth cutoff data follows by Fourier transformation in $Y$. Applying the energy estimate on the full space also to derivatives through order two and using $H^2(\mathbb R^2)\subset C^0$, the value at $Y=0$ satisfies (B13) with a possibly larger fixed polynomial loss, accounting for the cutoff derivatives and using the bound for finitely many real derivatives. The solution $T_y-iT_x$ has both initial data zero on the inner disk by the Helmholtz equation. Thus the constructed value is holomorphic in $z$ and agrees on the positive real normal with $w_\gamma$. This step proves the needed bound on a **whole** complex domain; an estimate only on the positive real axis at the logarithmic endpoint would be insufficient.

Compose with $z=(D_0+\xi)^{-1}$ on the right half-plane. The resulting holomorphic function is bounded as $T_*$ dominates each power at infinity. If nonzero, select a nonzero reading $\xi_0>0$ and map the disk via $\xi=\xi_0(1+\zeta)/(1-\zeta)$. After normalization Jensen bounds the means of its nonnegative negative logarithm on all concentric circles by the value at zero. By (B13), on passage to the boundary at small nonzero angle $\theta$ the liminf is at least
$$
       \log T_*(c_7/|\theta|)-C_\gamma(1+|\log|\theta||).
$$
Its integral diverges by (B12), contrary to Fatou's lemma. Therefore all fixed derivatives vanish on the same open real normal segment (or propagate along it by analyticity). This forces $W=0$ in an open comparison, already excluded. The first assertion of (B3) follows.

## 5. Recovery of the two one-sided bounds

By positivity and log-convexity, $(B_n/B_0)^{-1/n}$ is nonincreasing and summable, hence $n B_n^{-1/n}\to0$. Consequently $C_J^n n^{n/2}$ in (B11) is negligible compared with $n^{-J}B_n$ for each $J$, giving (B4). For $m=0$ and odd $n$, the difference made by replacing $S_n(kr)$ by one is $o(B_n)$, since $S_n(kr)-1=O(r^2)$ uniformly on small disks and the normalized positive measures $r^{-n}|L|\,dr\,d\theta/(r B_n)$ concentrate at zero. More precisely outside $r<n^{-1/2}$ the integral costs at most $n^{n/2}B_0$ and inside it the relative error is $O(1/n)$. Thus $(B_n^+-B_n^-)/B_n\to0$, proving (B3). In particular both signs occur in every punctured disk. For each sign the series of the reciprocal roots through odd indices is finite. Apply the same nonincreasing-root property to $B_n^\pm/B_0^\pm$ to fill in even indices. This proves (B5).

If $q_u(P)\ne0$, then $q_o(Y)=u(c+O(r))$, $c\ne0$. Concentration at zero, and the fact that changing the sign of $c$ merely interchanges the two signs, give all the stated transfers to the geometric quantity $uD$. In particular neither sign separately can be bounded by
$$
                 C\exp[-c_1/(r\log(e+1/r))]                     \tag{B14}
$$
on the punctured disk, for any $c_1>0$. Indeed, with such a bound its $n$th moment would be at most $[C'(n+1)\log(e+n)]^{n+1}$, by setting $x=1/r$, absorbing $x^{n+1}$ into the exponential and integrating the remaining $x^{-2}dx$. For the supremum put $v=x/\log(e+x)$, so $x\le C v\log(e+v)$ at large $x$. For $v\le n+1$ the claim follows without the exponential, and at $v=(n+1)t,\ t\ge1$, use $\log(e+(n+1)t)\le t\log(e+n+1)$ and boundedness of $t^2 e^{-c_1t}$. This contradicts (B5). The same reasoning applies to $L^\pm$ for every pressure order.

The criterion applies also to the actual constructions of this round with fixed pressure slope, even when the extra arc reading proves nonmatching. For them the condition responsible for (B1) is the full set of formal real rows. The result is therefore an unavoidable cost already at that earlier step. It cannot be used to infer either equality of the far fields or nonexistence merely from the two signs being present.


**edge-plane-turn.md**

# A constant relative discrepancy forced by a true mirror wall

Author strengthening of **edge-plane-relative.md**. This proof uses **balance.md**, §§1–4, and the elementary cylinder multiplier of **signed.md**, §2. We include the new weighted estimates, since the ordinary unweighted interior trace can lose powers of the order. The result requires the genuine second zero wall and a simple transverse pressure slope.

## 1. Statement and geometry

Use orthonormal coordinates $(a,u,s)$ centered at $P$. The material is legal in the original three-dimensional problem, with the actual unit incident plane, fixed positive $k$ and a true outgoing scattered field. Write $V=\Re(\eta U_A)$ for one fixed phase, $|\eta|=1$. Suppose the actual fluid is locally $a>H(u,s)$ with smooth $H$ of zero Taylor jet at $P$, and
$$
      V_{au}(P)\ne0,\qquad
      V(a,H(a,s),s)=0\quad\text{for }a>\gamma(s),                \tag{U1}
$$
locally, with $\gamma(s)=H(\gamma(s),s)$. The smooth fixed point exists by the implicit function theorem. The indicated second sheet lies in the first fluid because $a-H(H(a,s),s)$ is strictly increasing locally and vanishes at $\gamma(s)$. Condition (U1) holds for the hypothesized mirror match across $M(a,u,s)=(u,a,s)$ at an exposed crossing with this pressure slope: approach the reflected wall from the actual unbounded common fluid. It implies the zero formal trace on $u=0$ by the chain rule at the limiting point. We do not deduce (U1) merely from a formal zero trace.

**Claim.** For every $0<\delta<1$ and every neighborhood of $P$ there is some $Y=(u,s)$ in it, $u>0$, with
$$
                    |H(u,s)-H(-u,s)|>\delta |H(u,s)|.           \tag{U2}
$$
In particular the relative discrepancy cannot be uniformly smaller than one with a fixed positive margin. No division on the zero set of $H$ is used. This is a relative condition. It does not imply a positive absolute displacement or a full uniqueness result.

Use the notation
$$
 \begin{gathered}
    H_e=\tfrac12(H(u,s)+H(-u,s)),\quad D=H-H_e,\quad
    W=V(a,u,s)+V(a,-u,s),\quad w=-W/2,\\
    V(a,u,s)=(a-H(u,s))Q(a,u,s),\quad
    q(u,s)=V_a(H(u,s),u,s),\quad
    q_o(u,s)=\tfrac12(q(u,s)-q(-u,s)),\qquad L=Dq_o .
 \end{gathered}
$$
Reverse the phase sign if needed so $Q_u(P)=q_u(P)>0$. The formal oddness of $V$ in $u$ follows by Helmholtz recursion from its formal zero trace, so $W$ is flat at $P$. The physical input from (B3) of **balance.md** is
$$
          \sum_{j\ge1}B_j^{-1/j}<\infty,\qquad
          B_j=\int_{0<r<r_*} r^{-j}|L(Y)|\,\frac{dr}{r}\,d\omega,
                          \qquad r=|Y|.                           \tag{U3}
$$
Here $d\omega$ denotes the angular measure in the tangent plane. In particular these are the original pressure and wall data. The use of (U3) only at the last step will be indicated.

## 2. A smooth midpoint with its actual small source

For this proof only, take any smooth extension of $V$ to a small box, and define $Q$ by the integral of $V_a$ along the $a$ direction. Use the domain $a>H_e(u,s)$ for the comparison. The part of this domain below one of the actual comparison walls has thickness at most $|D|$; the equation there is **not** assigned to be homogeneous. With $F=(\Delta+k^2)w$ we have
$$
   |F(a,u,s)|\le C_p |D(Y)|^p,\qquad
   F=0\ \text{when } a\ge H_e(Y)+|D(Y)|.                         \tag{U4}
$$
Indeed the residual of each individual smooth extension has all derivatives zero on its own wall by smoothness from the fluid side. Taylor's theorem from that wall proves (U4) for each fixed $p$. On the midpoint graph
$$
         g(Y)=w(H_e(Y),u,s)= L(Y)+O(D(Y)^2),\qquad g(0,s)=0,     \tag{U5}
$$
by expanding $Q$ from the two actual walls. In particular the equatorial trace vanishes at both ends of each semicircle. Only the known small source in (U4) will enter estimates below.

For the local integrals used here take
$$
 I_L(Y)=\int_{|Y'-Y|<4r^4}|L(Y')|\,dY',\qquad
 I_W(Y)=\int_{\substack{|X'-X|<4r^4\\ a'>H_e(Y')}}|w(X')|\,dX',
                  \qquad X=(H_e(Y),u,s).
$$
They are flat in $r$ by smooth flatness. The polynomial interpolation of (B8) of **balance.md** gives $|D(Y)|\le C I_L(Y)^{2/3}$, using only the pressure, not a particular comparison graph. Here $q_o/u$ is even bounded away from zero after shrinking. Since also $|D|\le C|u|$, (U5) yields for any fixed $M_0>0$
$$
       |g-L|\le C_{M_0}|u|^{1/4} r^{M_0} I_L .                   \tag{U6}
$$
Indeed $|D|^2\le C |u|^{1/4} I_L^{7/6}$. The fractional factor makes this estimate integrable even with the squared trace measure $du\,ds/(r|u|)$.

Assume for contradiction that $|2D|\le\delta |H(u,s)|$ for all small $u>0,s$. Put $a_0(s)=H(0,s)$. Given any $\varepsilon>0$, take a large fixed $C_0$ and reduce the box. When $u>C_0|a_0(s)|$, the following estimate holds with $w$ at an actual point of the comparison fluid:
$$
                 |L(Y)|\le \tfrac\delta2(1+\varepsilon)
                                             |w(u,0,s)|.          \tag{U7}
$$
Indeed $|a_0-\gamma|\le o(1)|\gamma|$ by the small slope of $H$. Thus $u>\gamma$ and $u>a_0$, so $Q(u,H(u,s),s)=0$ by (U1). Now
$$
       w(u,0,s)=-(u-a_0)Q(u,0,s)
                =(u-a_0)H(u,s)\big(Q_u(P)+o(1)\big),
       \qquad q_o(Y)=u\big(Q_u(P)+o(1)\big),
$$
which proves (U7).

On $0<u\le C_0|a_0(s)|$ we instead have
$$
               |L(Y)|\le C_{M_0}|u|^{1/4} r^{M_0} I_W(Y).        \tag{U8}
$$
To check this, $Q(\gamma,\gamma,s)=0$ by continuity. Hence $|a_0|\le C|Q(a_0,0,s)|=C|w_a(a_0,0,s)|$ by $Q_u(P)>0$, the estimate on $a_0-\gamma$ and the factorization of $V$. The derivative is bounded by $C I_W(Y)^{2/3}$ by Taylor interpolation in an interior cone of the midpoint domain. In detail, the centers differ by $O(u)$, flat in $s$. Take a cone of radius $\rho<r^4$ at $(a_0,0,s)$, expand the smooth extension to order eleven and use the $L^1$ bound of the polynomial coefficients after scaling. This gives $C(\rho^{-4} I_W+\rho^{11})$; use $\rho=I_W^{1/15}$ if positive or take the limit if zero. Finally $|L|\le C u^2$ by the two odd factors, so $|L|\le C |u|^{1/4} I_W^{7/6}$ on this strip, proving (U8).

## 3. Lossless transfer on the unperturbed half-cylinder

Let $\theta\in S^2_+$ with $\theta_b>0$, and use polar angle $\vartheta$ from the $s$-axis, $\phi$ in the $(u,b)$ plane, so
$$
   (\theta_b,\theta_u,\theta_s)=(\sin\vartheta\sin\phi,
                   \sin\vartheta\cos\phi,\cos\vartheta),\qquad
                  0<\vartheta,\phi<\pi .
$$
Write $d_\theta=\sin\vartheta$ and $z=\operatorname{atanh}(\cos\vartheta)$, so $|dz|=d\vartheta/d_\theta$. Let $t\in\mathbb R$, $n$ a positive integer and $\tau=n-1/2$. For the free conjugated operator
$$
        P_\tau^0=(\partial_t-\tau)^2-(\partial_t-\tau)+\Delta_{S^2}
$$
take its homogeneous solution $Z_0$ with the same Dirichlet values $G(t,\vartheta)$ on both edges $\phi=0,\pi$. We require smooth data on the whole equator, even in $\theta_u$, vanishing at the two poles and decaying with all derivatives in $t$. The solution is the ordinary square-integrable one, obtained by smooth lifting and the zero Dirichlet inverse of **signed.md**, §2. We claim
$$
             \|Z_0(t,\vartheta,\pi/2)\|_{L^2(dt\,dz)}
                              \le 2\|G\|_{L^2(dt\,dz)} .          \tag{U9}
$$
The right side uses **one** edge only.

After Fourier transformation in $t$ the angular equation is $\Delta_{S^2}+\zeta^2-1/4$ with $\zeta=n+i\xi$ or its conjugate according to convention. It suffices to take $\xi\ge0$, since conjugation preserves the norms. Multiplying by $d_\theta^2=\operatorname{sech}^2 z$ gives
$$
     (-\partial_\phi^2+T(\zeta))\widehat Z_0=0,\qquad
     T(\zeta)=-\partial_z^2-(\zeta^2-1/4)\operatorname{sech}^2 z
                        \quad\text{on }L^2(\mathbb R,dz).
$$
For fixed transform parameter the angular solution is smooth on the closed hemisphere by the smooth Dirichlet problem, since $n-1/2$ misses the Dirichlet degrees. It vanishes at both poles. In strip coordinates it and the needed derivatives are therefore square integrable at both ends. Integrating against the sine functions of $\phi$ gives at $\phi=\pi/2$ the limit, on $\widehat G$, of the operators
$$
  S_N(\zeta)=\frac4\pi\sum_{\substack{1\le p\le N\\p\ {\rm odd}}}
                     (-1)^{(p-1)/2}p (T(\zeta)+p^2)^{-1}.        \tag{U10}
$$
Indeed the endpoint terms from the two equal boundary values add for odd $p$ and cancel for even $p$. The sine expansion converges in $L^2(dz)$ at this interior point: subtract the constant-in-$\phi$ lifting of the boundary values, use the ordinary scalar sine expansion for the lifting and the $H^1_0$ expansion for the difference with values in $L^2(dz)$.

We prove the bound by analytic continuation of the **finite sums** in the first quadrant. Split $L^2(dz)$ into the two parities under $z\mapsto-z$, labeled $e=0,1$ for even and odd. On the real axis $\zeta\ge0$ the operator is self-adjoint. If $\lambda=\zeta-1/2>0$, the negative eigenvalues are $-(\lambda-j)^2$ with $j=0,1,\ldots,\ j<\lambda$ and parity $j\bmod 2$. To verify this let $A_\lambda=\partial_z+\lambda\tanh z$. The operator with parameter $\lambda$ equals $A_\lambda^*A_\lambda-\lambda^2$ and $A_\lambda A_\lambda^*-\lambda^2$ is the same potential with parameter $\lambda-1$. The ground state $\operatorname{sech}^\lambda z$ is even; all other negative eigenfunctions descend by $A_\lambda$ with parity reversed and conversely ascend by its adjoint. Iteration reaches parameter in $[-1,0]$ where the potential is nonnegative. The negative spectrum is discrete because multiplication by this decaying potential is compact from $H^2$ to $L^2$ by local compactness and a small tail. For $\lambda\in[-1/2,0]$ or purely imaginary $\zeta$ the operator is nonnegative.

For $\Re\zeta,\Im\zeta>0$ each inverse in (U10) is analytic. One direct verification writes $B_p=-\partial_z^2+p^2$ and sandwiches
$$
      \big(I-(\zeta^2-1/4)
       B_p^{-1/2}\operatorname{sech}^2 z\, B_p^{-1/2}\big)^{-1}
$$
between two copies of $B_p^{-1/2}$. The middle compact nonnegative operator inside the scalar perturbation has only positive nonzero eigenvalues. Real poles are simple in the resolvent parameter and arise exactly where $\lambda=j+p$. On parity $e$ every such pole is canceled by
$$
                    m_e(\zeta)=1+\exp(i\pi(\zeta-1/2-e)).
$$
In the closed first quadrant the product of each fixed resolvent and $m_e$ has at most polynomial growth. Indeed the scalar rational factors have form $(\rho_0^2-1/4)/(\rho_0^2-\zeta^2)$ with $\rho_0=j+p+1/2$. If $\rho_0>2(1+|\zeta|)$ the bound is immediate. Otherwise use $|\rho_0+\zeta|\ge\rho_0$ and $|m_e(\zeta)|\le C\min(1,|\rho_0-\zeta|)$. This justifies using the quadrant maximum principle for every finite sum after pole removal.

Here are bounds on the two rays of the quadrant. For each nonnegative spectral value $x$, the alternating scalar sum in (U10) is uniformly bounded by unimodality of $p/(p^2+x)$. For a negative value $x=-a^2$ with $a=\lambda-j>0$, split at $p=a$. Each side has monotone absolute values toward the pole and is bounded by a constant times the inverse distance of $a$ from the positive odd integers. The multiplier $|m_e|=2|\cos(\pi a/2)|$ cancels this bound for parity $e$. Consequently $m_e S_N$ is uniformly bounded on both rays, independently of $N$. Moreover, except at the discrete poles, its strong limit there has norm at most **two**. In fact the scalar limiting multiplier before $m_e$ is
$$
     1/\cosh(\pi\sqrt{x}/2)\quad(x\ge0),\qquad
     1/\cos(\pi a/2)\quad(x=-a^2),
$$
as seen by solving the elementary interval equation with both endpoint values one and evaluating its sine series at the middle. On each ray the conclusion follows by the spectral theorem and the preceding bounds.

For fixed vectors of one parity apply the scalar maximum principle to the matrix element of $m_e S_N$. Polynomial growth is enough: divide first by $(1+\epsilon\zeta)^b$ with sufficiently large fixed $b$, use quarter-disks and let $\epsilon$ decrease to zero. Thus these analytic scalar functions are bounded in the quadrant by a constant independent of $N$ times the product of the vector norms. Map the quadrant to the upper half-plane by squaring. Each bounded function is the Poisson extension of its boundary values, separately for its real and imaginary parts, or equivalently by the disk Poisson formula and bounded convergence. Dominated convergence of those boundary values now shows the limiting interior matrix elements are bounded by **two** times the product of the vector norms. At $\zeta=n+i\xi$ one has $|m_e(\zeta)|=(1+e^{-2\pi\xi})^{1/2}\ge1$. By (U10) the limit on the given data is the required midpoint value; the same bound holds on the real axis away from poles. Orthogonality of the two parities and Plancherel in $t$ prove (U9).

## 4. Transporting the weighted estimate to the true coordinates

Straighten the midpoint graph in coordinates that are orthonormal at **each** point of its intersection with $u=0$. Parametrize the curve $(a_0(s),0,s)$ by arclength $\ell$ from zero, writing it as $\Gamma(\ell)$. Let $\nu(\ell)$ be its smooth unit normal in the $(a,s)$ plane with positive $a$ component. Use coordinates
$$
       X=\Gamma(\ell)+y e_u+(b+f_0(y,\ell))\nu(\ell)
$$
where $f_0$ is the graph of $H_e$ in these normal coordinates. It exists by the implicit function theorem, is smooth, even in $y$ and flat at the origin. It satisfies $f_0(0,\ell)=\partial_y f_0(0,\ell)=0$. Here $y=u$ exactly. The comparison domain is $b>0$, the map has identity jet at the origin in the ordered coordinates and its differential at $b=y=0$ is orthogonal. Use $(b,y,\ell)=e^{-t}\theta$ with the polar conventions of §3. The variable $r$ for physical boundary radii still means $|(u,s)|$.

In these coordinates the scaled conjugated operator has the form
$$
              P_\tau^0+k^2 e^{-2t}+\mathcal E_\tau .
$$
In a smooth frame on the hemisphere the second-order matrix of $\mathcal E_\tau$ has size at most $C_{M_0} e^{-M_0 t} d_\theta$ for every $M_0>0$. Its derivatives through any fixed order, and the other coefficients with their fixed derivatives, are bounded by $C_{M_0}(1+n)^2 e^{-M_0 t}$. These statements follow by the smooth coordinate change for the Euclidean Laplacian as in (S2) of **signed.md**: all deviations are flat in distance to the origin, and the principal Cartesian matrix is the identity on $b=y=0$ by orthogonality. The mean value theorem then gives the extra factor $\sqrt{b^2+y^2}=e^{-t}d_\theta$ in the Cartesian principal deviation; taking out the scalar radius in the scaled operator preserves the angular factor. Only the principal coefficient itself, not its derivatives, requires this factor.

Take $T=\log n$, and cut the coefficient perturbations and potential to zero for $t\le T-1$ and keep them unchanged for $t\ge T$. Let $Z$ be the field $w$ in these coordinates multiplied by $e^{\tau t}\chi$, with the usual smooth cutoff $\chi=0$ for $t\le T$, $\chi=1$ for $t\ge T+1$. Let $G$ be its boundary value on $\phi=0$; the other edge is identical. Write
$$
           P_\tau^0 Z=f-\mathcal E_\tau Z-k^2 e^{-2t} Z ,
$$
understanding the cutoff on the potential. Thus $f$ consists of the cutoff commutator and $e^{\tau t}\chi e^{-2t} F$ with $F$ from (U4). We will use
$$
 \begin{split}
   \|Z\|_2&\le C(n\|G\|_*+n^{-1}\|f\|_2),\\
   \|Z|_{\phi=\pi/2}\|_*
       &\le(2+o(1))\|G\|_*+C n\|f\|_2,                          \tag{U11}
 \end{split}
$$
where $*$ is the $L^2(dt\,dz)$ norm, on one edge or on the meridian as indicated, and ordinary $2$ is product measure on the half-cylinder. In fact we use the sharper bound $\|Z\|_2\le C(\|G\|_*+n^{-1}\|f\|_2)$ from the adjoint Rellich estimate below.

The ordinary zero Dirichlet inverse of $P_\tau^0$ and its adjoint satisfy
$$
    n\|v\|_2+n\|\partial_t v\|_2+\|\nabla v\|_2+n^{-1}\|v\|_{H^2}
                                         \le C\|\text{source}\|_2 .
$$
These follow directly from (S3) and the modulus bound $|i\xi+\tau-l|\,|i\xi+\tau+l+1|\ge c n(1+|\xi|)$, by the odd extension in the hemisphere. They persist for the cut-off perturbations by the small inverse argument there. For the actual adjoint solution with right side $J$ it follows that
$\|(\Delta_{\mathcal C}+\tau^2+\tau)v\|_2\le C\|J\|_2$, since the drift is $(2\tau+1)\partial_t v$ and all other errors obey the displayed estimates. Pair this expression with the derivative of $v$ along a smooth vector field equal to the exterior unit normal on the boundary and bounded with its derivatives. Taking twice the real part and integrating by parts gives the squared boundary normal derivative up to terms bounded by $C(\|\nabla v\|_2^2+n^2\|v\|_2^2)$: the norm-square derivatives come from differentiating the gradient square and the value square once, using the zero trace. Thus the conormal is bounded by $C\|J\|_2$. Duality gives the sharper ordinary bound just stated, since unweighted edge measure is dominated by $dt\,dz$. This is the first part of (T4) of **edge-plane-relative.md** in the present coordinates.

Let $Y=Z-Z_0$, with $Z_0$ the free solution of §3 with the same trace. The following elementary weight estimate will be useful:
$$
              \|v/d_\theta\|_2\le C\|\nabla v\|_2
                                      \qquad(v|_{\partial}=0).
$$
At each $\vartheta$ this is the Dirichlet inequality in $\phi$, with the spherical angular coefficient $d_\theta^{-2}$. We prove, for every $J_0>0$,
$$
          \|Y/d_\theta\|_2
           \le C(\|f\|_2+n^{-2}\|Z\|_2)
                 + C_{J_0} n^{-J_0}(\|Z\|_2+\|G\|_*).            \tag{U12}
$$
Test $Y$ against $J/d_\theta$ where $J$ is smooth compactly supported in the interior. Solve the **free** adjoint with this right side and zero boundary, obtaining $v$. By the preceding weight estimate and the ordinary inverse gradient bound, duality gives $\|v\|_2\le C\|J\|_2$. The real energy identity of the adjoint (the time drift has zero real part) now gives $\|\nabla v\|_2\le C n\|J\|_2$, using $|\langle J/d_\theta,v\rangle|\le C\|J\|_2\|\nabla v\|_2$. For the next derivative multiply $v$ separately by $\theta_b,\theta_u$, the two smooth functions whose squared sum is $d_\theta^2$. The ordinary free $H^2$ estimate applies to both products because the right sides are bounded by $C n\|J\|_2$ by the commutator and the original weighted source. Thus
$$
       \|d_\theta\nabla^2 v\|_2+
            \|d_\theta\,\partial_\nu v\|_{2,\partial\mathcal C}
                                             \le C n^2\|J\|_2 .
$$
Integrate $\langle \mathcal E_\tau Z,v\rangle$ by parts twice. The factor $d_\theta$ is available on every second derivative of $v$ and on its conormal term paired with $G$; the other terms use only $v,\nabla v$ and the flat coefficient bounds. The potential costs $C n^{-2}\|Z\|_2\|J\|_2$ because $Z$ is cut off for $t\le T$. This proves (U12) by duality. The calculations use ordinary smooth solutions for each fixed test, and the bounds are independent of its distance from the boundary.

It remains to control the trace of $Y$ on $\phi=\pi/2$. On the cone $\pi/4<\phi<3\pi/4$ one has
$$
  \|\nabla Y\|_{2,\mathrm{cone}}
     \le C\left(n\|Y/d_\theta\|_2+\|f\|_2+n^{-2}\|Z\|_2\right)
                  + C_{J_0} n^{-J_0}(\|Z\|_2+\|G\|_*).           \tag{U13}
$$
Here are details at the possible polar singularities. Use angular cutoffs equal to one on this cone and supported in a slightly larger cone away from $\phi=0,\pi$. Their gradients cost $C/d_\theta$. In a still larger such cone,
$$
                \|d_\theta\nabla Z\|_2
                       \le C(n\|Z\|_2+\|f\|_2)
$$
with the norm restricted to the desired larger cone on the left. Test the perturbed equation against $\bar Z$ times $d_\theta^2$ and the square of a cone cutoff: the gradient of the combined linear cutoff $d_\theta$ times that cone cutoff is bounded, and the first- and zeroth-order coefficients cost $O(n)$ and $O(n^2)$. Uniform ellipticity and Cauchy–Schwarz give the inequality. Now test the free equation for $Y$ with $\bar Y$ times the square of the first cutoff. The cutoff gradient is paid by $\|Y/d_\theta\|_2$. For the second-order perturbation on $Z$ integrate by parts once; the principal coefficient has the needed $d_\theta$. Any resulting first-order term on $Z$ without $d_\theta$ can be paired with $\bar Y$ using $\|Y/d_\theta\|_2$ and the bound on $d_\theta\nabla Z$. All such terms have arbitrary polynomial decay in $n$. These estimates and absorption of the gradient square give (U13). If needed cut away $d_\theta<\epsilon$ with a transition on $[\epsilon,2\epsilon]$ before testing; the same gradient bounds hold and the limit follows from the finite norms above.

On the meridian the squared $*$ norm of $Y$ is bounded by
$$
       C\big(\|Y/d_\theta\|_2^2+\|\nabla Y\|_{2,\mathrm{cone}}^2\big)
$$
by the one-dimensional trace in $\phi$ on $[\pi/4,3\pi/4]$ and $|dz|=d\vartheta/d_\theta$. Using (U12), (U13), the sharper ordinary bound on $Z$ and (U9) proves (U11). The small coefficient error multiplying $\|G\|_*$ follows since $n\cdot n^{-2}=o(1)$.

## 5. The two physical traces in the same weighted norm

Write $\Lambda=e^{\tau t}\chi L$ pulled back to the boundary $\phi=0$ using its physical coordinates $(u,s)$, $u>0$. Denote $A_n=C_1^n n^n$, allowing the fixed base $C_1$ to increase finitely many times. We claim that for each fixed $J_0>0$,
$$
 \begin{split}
    \|G-\Lambda\|_*+\|f\|_2
       &\le A_n+C_{J_0} n^{-J_0}(\|\Lambda\|_*+\|Z\|_2),\\
    \|\Lambda\|_*
       &\le A_n+\tfrac\delta2(1+\varepsilon)^2
                         \|Z|_{\phi=\pi/2}\|_*
                         +C_{J_0}n^{-J_0}\|Z\|_2 .
 \end{split}                                                      \tag{U14}
$$
We spell out the coordinate and axis estimates. On $T\le t\le T+3$ all cutoff terms and ordinary bounded volume terms cost at most $A_n$. For boundary terms the factor $|u|^{1/4}$ in (U6), or the direct $O(u^2)$ vanishing of $L,g$ at fixed radius on the equator, suffices against the singular angular weight. The pullback boundary measure is exactly
$$
          dt\,|dz|=\frac{du\,d\ell}{r_b\,u},\qquad
                              r_b=(u^2+\ell^2)^{1/2},
$$
where $\ell$ is the boundary chart coordinate; $r_b$ differs from the physical $r=|(u,s)|$ by $O_N(r^N)$ for every $N$. The coordinate Jacobian tends to one. On the meridian the corresponding formula is $db\,d\ell/(r_m b)$, $r_m=(b^2+\ell^2)^{1/2}$.

For $t\ge T+3$ all the physical points in the integrals $I_L,I_W$ in §2 have log radii within $C e^{-3t}$ of $t$, by smoothness and flatness of the coordinate changes. For $I_L$ we use evenness of $L$ to count both edges. Then $\chi=1$ at those points and the exponential weights have bounded ratio. The physical measures of the local integrations are bounded by $C e^{-2t}$ times the unweighted equator measure or $C e^{-3t}$ times the cylinder measure, respectively. Hence
$$
             e^{\tau t}(I_L+I_W)
                         \le C e^{-2t}(\|\Lambda\|_*+\|Z\|_2)
$$
by Cauchy–Schwarz on bounded slabs. For (U4) the same comparison of radii holds throughout the thin source region since $a-H_e=O(|D|)$ is flat. Taking $p\ge2$ there, $|D|^p\le C I_L^{4/3}\le C_{M_0}r^{M_0} I_L$ for every $M_0$. Integrate this bound for the source and use (U6) for the trace difference. In (U6) and (U8) the remaining squared factor $|u|^{1/2}$ is integrable in the weighted angular measure, with a uniform bound, since $u=e^{-t}\sin\vartheta$ on the edge. This gives all the small errors asserted in (U14).

For the remaining term (U7), send the boundary coordinates $Y=(u,s)$ to the real point $(a,u',s')=(u,0,s)$, whose meridian coordinates will be written $(b',0,\ell')$. The map from $(u,s)$ to $(b',\ell')$ is injective with Jacobian tending to one, by the normal chart in the plane $u'=0$. The radius differs from the initial radius by $O_N(r^N)$ for every $N$, and
$$
               b'=(u-a_0(s))(1+o(1)).
$$
For the last equality the signed distance to the central curve vanishes at $a=a_0(s)$, with $a$-derivative tending to one uniformly on the segment to $a=u$. Thus on the retained region $u>C_0|a_0|$ this point is in the comparison domain and the ratio $b'/u$ is between $1-O(1/C_0)-o(1)$ and $1+O(1/C_0)+o(1)$. The ratio of volume elements in the two respective weighted trace norms is consequently as close to one as desired by the choice of $C_0$ and the small local radius. The exponential weights also have ratio tending to one uniformly on $t\ge T+3$, since $n\le e^t$ and the log-radius shift is flat. This gives the extra factor $1+\varepsilon$ on the norm in the second line of (U14). Only the one edge is counted. This proves (U14).

Choose $\varepsilon$ so that $\delta(1+\varepsilon)^2<1$. Use (U11) in (U14) with $J_0$ sufficiently large. The first inequality and ordinary bound for $Z$ give $\|G\|_*\le(1+o(1))\|\Lambda\|_*+O(A_n)$ and $n\|f\|_2\le o(1)\|\Lambda\|_*+O(n A_n)$. The second inequality now gives
$$
          \|\Lambda\|_*\le
                \big(\delta(1+\varepsilon)^2+o(1)\big)
                                  \|\Lambda\|_*+O(n A_n).
$$
Absorb to obtain $\|\Lambda\|_*\le C_2^n n^n$. Finally $B_{n-1}\le C_3^n n^n$ by evenness and Cauchy–Schwarz on $t\ge T+1$, integrating $\Lambda$ against $e^{-t/2}$ with the ordinary angular measure dominated by the weighted measure. The physical and chart radius weights have bounded ratios there. The omitted portion costs at most $C^n n^n$ since its physical radii are bounded below by $c/n$ and $L$ is integrable in $dr/r\,d\omega$. This contradicts (U3), proving (U2).

The midpoint source was controlled on a smooth extension only through its true wall flat residual, not by imposing a supplementary Helmholtz solution in a buried chamber. The proof needs the physically accessible zero sheet in (U1) and the incoming-wave obstruction inside (U3). It leaves open cases of comparable or dominant relative discrepancy, including oscillatory sign changes.


**edge-plane-ratio.md**

# No finite limiting ratio of the wall offsets at the true flat mirror crossing

Author argument. It uses the physical moment growth (B3) of **balance.md**, the local interpolation estimate (B8) there, the cylinder estimates of **signed.md**, and the midpoint and free transfer constructions of **edge-plane-turn.md**. The ordinary bound (U9) by itself would only exclude a range of ratios. Here we prove the inverse estimate required for every real finite ratio, including the case of a spectral value on the continuous spectrum of the angular strip.

## 1. Statement and reduction

Keep the geometry, normalization, physical field and true reflected zero sheet (U1) of **edge-plane-turn.md**. In particular $H$ has zero jet at $P$, the wall is $a=H(u,s)$ with fluid $a>H$, $V=\Re(\eta U_A)$ for one fixed phase, $V_{au}(P)\ne0$, and $V(a,H(a,s),s)=0$ for $a>\gamma(s)$ locally. The latter is a **true** wall condition, as follows for an exposed mirror match, not just a formal identity.

For every fixed $c\in\mathbb R$ there is a constant $\epsilon_c>0$ such that in every neighborhood there are points $u>0$ with
$$
                   |H(-u,s)-c H(u,s)|>\epsilon_c |H(u,s)| .      \tag{A1}
$$
In particular a uniform finite limiting ratio in this relative sense is impossible. The formulation tests zeros of the denominator too. It does not assume the offset is nonzero along an entire punctured neighborhood.

For $c=1$ this follows from (U2) of **edge-plane-turn.md**. Fix $c\ne1$, write $a_c=(1-c)/2$, and suppose for contradiction that the reverse weak inequality holds throughout a small half-neighborhood for a sufficiently small fixed $\epsilon_c<|1-c|/2$. Let $H_e,D,w,Q,L,g$ be as in (U3)–(U5) of that note. Taking $u\downarrow0$ gives
$$
           H(0,s)=0,\qquad \gamma(s)=0,\qquad
              H_e(0,s)=\partial_u H_e(0,s)=0 .                   \tag{A2}
$$
The midpoint coordinates are now exactly $b=a-H_e(u,s),y=u,\ell=s$. Their differential is orthogonal on the whole axis $b=y=0$. Comparison of the point on the graph with its rotated point therefore preserves both the radius and its polar angle from the $s$ axis. By (U1), for $u>0$,
$$
           w(u,0,s)=u H(u,s)\big(Q_u(P)+o(1)\big),\qquad
           L(u,s)=u D(u,s)\big(Q_u(P)+o(1)\big).
$$
Indeed $Q(u,H(u,s),s)=0$, and $q_o/u\to Q_u(P)$ after choosing positive slope as there. Since $|D-a_c H|\le\epsilon_c |H|/2$ and $|D|\ge |a_c||H|/2$, on a sufficiently small neighborhood we have
$$
                |L-a_c w(u,0,s)|\le C_c\epsilon_c |L| .          \tag{A3}
$$
These inequalities remain true where $H=0$. The constants $C_c$ in this comparison can be taken independent of $\epsilon_c$ and of the body after shrinking the box.

The rest of the proof estimates this residual. For a fixed real $a_c$, abbreviated $a_*$ in the analytic parts below, we will freely choose a fixed nonintegral shift in the radial exponent. The exponential growth test (U3) only involves integer moments; we will compare to an integer at the end.

## 2. The free cylinder inverse estimate

Use $t,\vartheta,\phi,z$ as in §3 of **edge-plane-turn.md**. Thus $\theta_b=\sin\vartheta\sin\phi$, $\theta_u=\sin\vartheta\cos\phi$, $\theta_s=\cos\vartheta$, $d_\theta=\sin\vartheta=\operatorname{sech}z$, and $|dz|=d\vartheta/d_\theta$. For large integers $n$ set
$$
      \tau=n+\rho,\quad 0<\rho<1,\qquad
      \omega_n(z)=(1+\cosh z/n)^\beta .
$$
Here $\rho$ will avoid finitely many values and $\beta>0$ will be small and fixed. The trace norm $\|\cdot\|_*$ now means $L^2(\omega_n^2\,dt\,dz)$ on one edge or on the middle line $\phi=\pi/2$. Let $Z_0$ solve the homogeneous free cylinder equation with equal smooth Dirichlet values $G$ on both edges, as in (U9), even across $u=0$ and vanishing at the two angular poles. Denote its middle value by $Y_0$. We will prove
$$
                       \|G\|_*\le C_{a_*}\|G-a_*Y_0\|_* .         \tag{A4}
$$
It suffices to prove this at every time Fourier parameter with a common constant, since the weight is independent of $t$. Put
$$
   x=\tau+\tfrac12,\quad y=|\xi|,\quad \zeta=x+iy,\qquad
   T(\zeta)=-\partial_z^2-(\zeta^2-1/4)\operatorname{sech}^2 z .
$$
Conjugation gives the other sign of the Fourier parameter. In this part write $g_0,Y$ for the Fourier transforms of $G,Y_0$ and $h=g_0-a_*Y$. They lie in the weighted space by smooth continuity and vanishing at the angular poles. With $l_0=\pi/2$, use the entire function
$$
         C(t')=\cosh(l_0\sqrt{t'}),\qquad
         f_*(t')=\frac1{C(t')-a_*} .
$$
If $a_*\ge1$ it has a unique nonnegative pole $t_0\ge0$, simple also when $a_*=1$. Put $b_*=1/C'(t_0)$ in this case. Define
$$
 H_*(t')=
 \begin{cases}
       f_*(t'),&a_*<1,\\
       f_*(t')-b_* /(t'-t_0),&a_*\ge1 .
 \end{cases}
$$
We construct an operator $H_*(T(\zeta))$, bounded uniformly on $L^2(\omega_n^2 dz)$, with the identities
$$
 \begin{cases}
    Y=H_*(T(\zeta))h,&a_*<1,\\
    (T(\zeta)-t_0)\big(Y-H_*(T(\zeta))h\big)=b_* h,&a_*\ge1 .
 \end{cases}                                                     \tag{A5}
$$
The second line is a differential identity, not an inverse on the continuous spectrum. We will estimate its decaying solution with the extra weak weight at the poles. This separation is essential at $c\le-1$.

## 3. Meromorphic series and uniform unweighted bounds

### 3.1. The scalar series

Take the nonzero roots with $\Re p>0$ of $\cos(l_0 p)=a_*$. They are positive real for $|a_*|\le1$ and occur in conjugate pairs otherwise. Apart from at most one isolated positive root, group them as $p=P+\delta$, $q=P-\delta$ with $P$ advancing in steps of four. For $-1<a_*<1$ take $P=4m$, $m\ge1$, and $0<\delta<2$ solving $\cos(l_0\delta)=a_*$; include the isolated positive root $\delta$. For $a_*\ge1$ use $P=4m$, $m\ge1$, and $\delta=i\,\operatorname{arcosh}(a_*)/l_0$. For $a_*\le-1$ use $P=4m+2$, $m\ge0$, and $\delta=i\,\operatorname{arcosh}(-a_*)/l_0$. The case $\delta=0$ means the root is double. The omitted purely imaginary pair or zero at $a_*\ge1$ is just the removed nonnegative pole.

The expansion for $H_*$ has single terms
$$
             \frac{c_p}{t'+p^2},\qquad
                       c_p=\frac{2p}{l_0\sin(l_0p)}
$$
with each pair added before summing. At a double root take the limit of the paired expression. Indeed integrate $1/((C(\lambda)-a_*)(\lambda-t'))$ over growing circles $|\lambda|=R^2$. Choose $R$ on an arithmetic progression a fixed distance from all real parts of the roots in the $\sqrt{-\lambda}$ plane and from their negatives. Near that real axis the denominator $C-a_*$ stays bounded away from zero there for large $R$ (the portion with bounded imaginary part has real part within $O(1/R)$ of $\pm R$); outside a sufficiently wide fixed strip its reciprocal decays exponentially in $|\Im\sqrt{-\lambda}|$. The integral tends to zero since the bounded strip has angular length $O(1/R)$ and the exponential integrates to $O(1/R)$. The residue theorem gives the asserted expansion, including the removed pole before subtraction. The paired term is, up to a constant depending only on $a_*$ and the chosen progression,
$$
                         \frac{t'-pq}{(t'+p^2)(t'+q^2)} .        \tag{A6}
$$
This follows by subtracting $p/(t'+p^2)$ and $q/(t'+q^2)$ and dividing by $\sin(l_0\delta)$, with the same finite limit when $\delta=0$. Thus the pairing is locally normally summable away from poles. A circle splitting a real pair leaves one term of size $O(1/R)$ and has the same limit.

### 3.2. Resolvent continuation, including complex roots

Let $R_p(\zeta)=(T(\zeta)+p^2)^{-1}$, $\Re p>0$. It is meromorphic in $\zeta$ with poles at most simple and only at
$$
                      \zeta=\pm(p+j+\tfrac12),\qquad j\ge0.       \tag{A7}
$$
We give the details for complex $p$, since real self-adjointness would not suffice. Let $V_0=\operatorname{sech}^2 z$, $B_p=-\partial_z^2+p^2$ and $K_p=\sqrt{V_0} B_p^{-1}\sqrt{V_0}$. The latter is analytic in trace norm for $\Re p>0$. To see this use
$$
 K_p=B A_p B^*,\qquad B=\sqrt{V_0} B_1^{-1/2},\qquad
                     \widehat A_p(\xi')=\frac{1+(\xi')^2}{p^2+(\xi')^2}.
$$
Here $B$ is Hilbert–Schmidt by the square-integrability of the multiplication and Fourier factors, and $A_p$ is analytic in operator norm. For real $p>0$, the compact positive $K_p$ has the nonzero eigenvalues $1/((p+j)(p+j+1))$ with multiplicity one. This follows by the invertible correspondence of the eigenvalue equation with a negative eigenvalue $-p^2$ of the real operator $T(\zeta)$, using the factorization proved in §3 of **edge-plane-turn.md**. Indeed an eigenvalue $\mu>0$ gives $\zeta^2-1/4=\mu^{-1}$, hence $\zeta=p+j+1/2$ on the positive ray. The inverse map applies $B_p^{-1}\sqrt{V_0}$ to the compact eigenvector. Each eigenspace has dimension one by the ladder or the one-dimensional Wronskian. The Fredholm determinant therefore satisfies
$$
 \det(I-(\zeta^2-1/4)K_p)
   =\prod_{j\ge0}\left(1-\frac{\zeta^2-1/4}{(p+j)(p+j+1)}\right).
                                                                    \tag{A8}
$$
Both sides are analytic for $\Re p>0$, so this identity extends to complex $p$. All zeros are simple for fixed $p$. The usual resolvent formula
$$
 R_p=B_p^{-1}+(\zeta^2-1/4) B_p^{-1}\sqrt{V_0}
       (I-(\zeta^2-1/4)K_p)^{-1}\sqrt{V_0} B_p^{-1}
$$
now proves (A7).

We need a growth bound for maximum principles, only for each **fixed** $p$. The singular values of $B$ are $O(1/j)$ by $BB^*=K_1$, so those of $K_p$ are $O_p(1/j^2)$ by the singular value product inequality. With $R=2+|\zeta|$, the norm of the determinant times the inverse of the middle Fredholm expression is at most
$$
              \prod_{j\ge1}(1+C_p R^2/j^2)\le e^{C'_p R}.
$$
For clarity the bound follows in finite dimensions by bounding the adjugate by the product of all but the smallest singular value, and using $s_j(I+A)\le 1+s_j(A)$. Passing by singular-value truncation gives the trace-class version and the entire adjugate by local uniform convergence away from the isolated determinant zeros, followed by the ordinary maximum principle across small disks. The determinant itself can equivalently be obtained by these trace-norm approximations. Outside a fixed small distance from the roots of (A8) its reciprocal is at most $\exp(C_p R\log R)$. For $j>C_p' R$ sum the logarithms of the perturbations of one, at cost $O_p(R)$. For the other $O_p(R)$ factors use the product $(p+j+1/2-\zeta)(p+j+1/2+\zeta)$ in the numerator to bound each inverse by $C_p R^2$. These facts give growth at most $\exp(C_p R\log R)$ off the pole disks and the corresponding bound after removal of the poles by the maximum principle on the disks.

### 3.3. Uniform bounds in the quadrant

The real parts of the roots $p$ in §3.1 give finitely many residue classes modulo one and finitely many possible imaginary parts. Use a bounded analytic multiplier in the first quadrant, for example the product, over the finitely many classes $b\bmod1$ of $p+1/2$ **with nonnegative imaginary part** (retaining the imaginary part), of
$$
                         (1-e^{2\pi i(\zeta-b)})^2 .
$$
It cancels all poles there, including possible doubles. Choose $\rho\in(0,1)$ so that $\rho+1/2$ avoids the real parts of these classes modulo one. Along $\zeta=n+\rho+1/2+iy$, $y\ge0$, the multiplier is bounded below by a positive constant independent of $n,y$. The negative poles in (A7) have strictly negative real part. Any finite number of small exclusions in the choice of $\rho$ is harmless.

Consider finite paired sums obtained by substituting $T(\zeta)$ for $t'$ in §3.1, with the indicated double resolvents if needed. The product of each finite sum with this multiplier is analytic in the first quadrant, continuous on its edges, of at most $\exp(C_N R\log R)$ growth for the particular finite sum. On either edge it has uniformly bounded norm, independently of the truncation. To verify this use the self-adjoint real or imaginary parameter operator. On the nonnegative spectrum the paired terms are $O((1+P^2)^{-1})$ uniformly, by (A6) and the omission of the nonnegative pole. At a negative spectral value $-b_0^2$ with $b_0=\zeta-1/2-j>0$ on the positive real axis, a paired term away from $|P-b_0|\le 2|\delta|+2$ is bounded by $C/(1+|P-b_0|^2)$ by factoring the two denominators. There are boundedly many terms nearby. The same factorization gives a uniform bound on these after the multiplier: $|p+b_0|,|q+b_0|$ are comparable to $1+b_0$ for large $b_0$, and each small real divisor $|p-b_0|$ or $|q-b_0|$ is canceled by a zero of the multiplier; a nonreal divisor has a fixed positive lower bound. Fixed small indices are covered by the same cancellations or compactness. An isolated term has the same bound. The identical reasoning gives uniform boundedness of the multiplied individual operators $|p| R_p$ on the edges.

For a matrix element, the quadrant maximum principle now gives the same uniform bounds inside. Indeed first damp by $\exp(-\epsilon e^{-i\pi b'/4}\zeta^{b'})$, $1<b'<2$, and use quarter-disks, then let $\epsilon\downarrow0$. The strict inequality $\cos(\pi b'/4)>0$ absorbs the stated growth. This proves, on the chosen vertical lines,
$$
         \|H_*(T(\zeta))\|_{2\to2}\le C,\qquad
         \|R_p(\zeta)\|_{2\to2}\le C/(1+|p|).                   \tag{A9}
$$
Here the full sum exists locally normally off its poles: for bounded $\zeta$ and large $P$, the individual $R_p$ are $O(P^{-2})$ by ordinary inversion, and (A6) is a sum of $O(1)R_p$ and $O(P^2)R_pR_q$. No uniform growth claim in the truncation was needed for the damping.

### 3.4. Verifying the transfer identity

For real $\zeta$ away from the discrete poles the self-adjoint spectral theorem and (U10) of **edge-plane-turn.md** give $Y=C(T)^{-1}g_0$, with the scalar multiplier interpreted on the real spectrum. Thus (A5) is just a bounded scalar identity after multiplying by $t'-t_0$ in the second case. At a continuous-spectrum value $t'=t_0$ the identity after multiplication is valid by continuity. These statements extend meromorphically in $\zeta$ by testing against compactly supported smooth functions, moving $T(\zeta)-t_0$ to the test function in the differential identity. In detail the free transfer operator in (U10) is locally meromorphic in the full parameter: on compact sets the $p$-th term differs from $pB_p^{-1}$ by $O(p^{-3})$ for large odd $p$, while the alternating free series converges in operator norm by unimodality and a tail bound $C/p$ via the Fourier transform in $z$. The identity first uses fixed input $g_0$ independent of the complex parameter. Analytic continuation gives the operator identity and then it can be applied separately to each input. All the chosen vertical lines avoid also the free poles since $\rho$ is nonintegral. This proves (A5) in the distributional sense.

## 4. Weighted bounds and the continuous-spectrum residual

### 4.1. The regular part

Set $L_n=\log n$. We show that (A9) for $H_*$ persists in the norm with weight $\omega_n$. This weight is bounded uniformly for $|z|\le L_n+C_0$ for any fixed $C_0$, and $|\omega_n'|\le\beta\omega_n$. Choose $C_0$ sufficiently large and $\beta>0$ small depending only on the fixed root families. For $|z|>L_n+C_0$, uniformly in $y\ge0$, the expression $T(\zeta)+p^2$ is coercive there after an allowed constant phase rotation. More precisely, for each $p$ choose $|\theta_p|<\pi/2$ so that
$$
 \Re e^{i\theta_p}\ge c,\qquad
 \Re(e^{i\theta_p}p^2)\ge c(1+|p|)^2 .
$$
This is possible since $\Re p>0$, using zero rotation for large roots and individual choices for finitely many small ones. The negative part of
$\Re(-e^{i\theta_p}(\zeta^2-1/4))$ is at most $C x^2$ by completing the square in $y$. Hence after multiplication by $\operatorname{sech}^2 z$ it is small in this tail.

Write $\|\cdot\|_{\omega,b}$ for weighted norm restricted to $|z|>L_n+b$. With $v=R_p f$ and $m_p=1+|p|$, the cutoff energy estimate gives, for any fixed $b\ge C_0$,
$$
     \|v\|_{\omega,b+1}
          \le C m_p^{-2}\|f\|_{\omega,b}
                              + C_b m_p^{-1}\|v\|_2 .             \tag{A10}
$$
Indeed test with $\omega_n^2$ times the square of a cutoff increasing from zero to one on the indicated unit layer, times $\bar v$, and take the rotated real part. Derivatives of the weight are absorbed by taking $\beta$ small. The transition weight is bounded by a constant depending on $b$. Truncating the weight at a large constant first justifies this calculation before weighted integrability is known. One can replace the last norm in (A10) by the weighted norm on the transition region. Iteration on finitely many nested layers therefore gives
$$
       \|R_p f\|_{\omega,b+4}
          \le C_b(m_p^{-2}\|f\|_{\omega,b}+m_p^{-4}\|R_p f\|_2).
                                                                    \tag{A11}
$$

For each paired term in (A6) use its expression as $O(1)R_p+O(m_p^2)R_p R_q$. Apply (A11) first at $b=C_0$, then for the composition at $b=C_0+4$. With (A9) this gives a weighted bound $C(1+P^2)^{-1}\|\omega_n f\|_2$ for that paired term on $|z|>L_n+C_0+8$. The isolated terms have finite bounds. Summation in the tail, together with (A9) for the whole unweighted sum on the complementary region, gives
$$
                     \|\omega_n H_*(T(\zeta)) f\|_2
                                      \le C\|\omega_n f\|_2.     \tag{A12}
$$

### 4.2. A decaying solution at the omitted pole

For $a_*\ge1$ we need the following estimate for fixed $t_0\ge0$, all large $x=n+\rho+1/2$ and all $y\ge0$:
$$
    (T(x+iy)-t_0)v=f,\qquad \omega_n v,\omega_n f\in L^2
       \quad\Longrightarrow\quad
                     \|\omega_n v\|_2\le C\|\omega_n f\|_2 .      \tag{A13}
$$
The extra weight is essential for the following proof. With the stated hypotheses $v$ is locally $H^2$, and also unweighted $H^2$ for fixed parameters. This estimate does not assert existence for arbitrary data at a continuous spectral value.

Put $Z_*=\log(x+y)+C_*$ with a large fixed $C_*$. On $z\ge Z_*$ rewrite the equation as $v''+t_0 v=F$, where $F=-f-((x+iy)^2-1/4)\operatorname{sech}^2 z\,v$. The solution decaying in weighted norm is the integral from $z$ to infinity with kernel $\sin(\sqrt{t_0}(s-z))/\sqrt{t_0}$, interpreted as $s-z$ at zero. Indeed that integral solves the equation and no nonzero homogeneous solution is square integrable on this end. The ratio $\omega_n(z)/\omega_n(s)\le C e^{-\beta(s-z)}$ there, so the kernel bounded by $s-z$ and its derivative bounded by one give the weighted $L^2$ and endpoint bounds by Young and Cauchy–Schwarz. The potential in $F$ is $O(e^{-2C_*})$, absorbed by choosing $C_*$ large. The same holds on the negative end, giving
$$
 \|\omega_n v\|_{|z|>Z_*}
    +\sum_\pm \omega_n(\pm Z_*)\big(|v(\pm Z_*)|+|v'(\pm Z_*)|\big)
                                      \le C\|\omega_n f\|_2 .    \tag{A14}
$$

First suppose $0\le y\le x$. The weight is bounded on $|z|\le Z_*$. On the positive side let $z_0=0$ for $y\le1$ and $z_0=\log y$ otherwise. On $[z_0,Z_*]$ put
$$
             k(z)=(t_0+x^2\operatorname{sech}^2z)^{1/2},
       \qquad \theta' (z)=k(z),\qquad m(\theta)=k(z)^{1/2}v(z).
$$
On this interval, uniformly,
$$
  \int\frac{dz}{k}\le C,\quad |k'|+|k''|\le Ck,\qquad
  \int\frac{|\,(x+iy)^2-1/4-x^2\,|\operatorname{sech}^2 z}{k}\,dz
                                                            \le C .
$$
For the first use $k\ge x\operatorname{sech}z$ and $e^{Z_*}/x\le2e^{C_*}$. For the last use $\int_{z_0}^\infty\operatorname{sech}z\,dz\le C/(1+y)$. The equation in $\theta$ has principal part $m_{\theta\theta}+m$; the coefficient multiplying $m$ in the perturbation has $L^1(d\theta)$ norm bounded by the last integral plus $C\int (|k''|/k^2+|k'|^2/k^3)\,dz$. This follows by twice differentiating $v=k^{-1/2}m$. The forcing is $-f/k^{3/2}$ in the transformed equation, with $L^1(d\theta)$ norm at most $\|f\|_2(\int dz/k)^{1/2}$. Since $k(Z_*)$ is bounded above and bounded away from zero, the integral equation with the sine and cosine propagator, (A14) and Gronwall give $\sup |m|\le C\|\omega_n f\|_2$. The bound on $\int dz/k$ yields the same $L^2$ bound on $v$ in this interval and by reflection on the negative side.

If $1<y\le x$ the central interval $|z|\le\log y$ remains. The imaginary part of the global unweighted equation gives
$$
        2xy\int \operatorname{sech}^2 z\, |v|^2 dz
                                      \le\|f\|_2\|v\|_2 .
$$
Its coefficient on that central interval is bounded below by a fixed positive number, since $x/y\ge1$. Combining with the preceding outer estimates and absorbing proves (A13) in this range.

For $x<y\le2x$ the same imaginary part controls $|z|\le Z_*$ directly, with constants depending on $C_*$, and the weight there is bounded. Finally for $y>2x$, choose $C'>0$ large and fixed. On the finite-width transition $\log y-C'\le |z|\le Z_*$ the equation has uniformly bounded coefficients, so (A14) and the ordinary first-order system estimate give weighted bounds on $v,v'$ in $L^2$ and at the two inner endpoints. The weight ratio on each transition is bounded by $e^{\beta\,\text{length}}$. On $|z|\le\log y-C'$ the real part of the potential in $T-t_0$ is
$$
           (y^2-x^2+1/4)\operatorname{sech}^2 z-t_0\ge 2
$$
by increasing $C'$ as a function of $t_0$. Multiply by $\omega_n^2\bar v$ and integrate. The endpoint terms are bounded as just proved and the derivative of the weight is absorbed by small $\beta$. This completes (A13).

Apply (A12) to (A5), and for $a_*\ge1$ apply (A13) to $v=Y-H_*(T(\zeta))h$, already in weighted $L^2$ by the pole vanishing of the angular data and (A12). This gives $\|\omega_n Y\|_2\le C\|\omega_n h\|_2$ in both cases. As $g_0=h+a_*Y$, integration over $\xi$ proves (A4).

## 5. The singular trace weight under the physical perturbation

We include details for the new pole weight because an unweighted estimate alone does not imply (A4) for the perturbed trace. Make $\beta$ smaller if necessary so $0<\beta<1/8$. Use the coordinates of (A2). All the coefficient bounds of §4 of **edge-plane-turn.md** hold, including the $d_\theta$ on the principal deviation. Take
$$
         T_c=\log n+T_1,\qquad T_1\ge0
$$
with fixed $T_1$ to be chosen later. Write $Z=e^{\tau t}\chi w$ with the usual transition at $T_c$, $G$ its transformed trace on one edge, and $Y_c=Z-Z_0$ for the difference from the homogeneous free solution with the same data. As in (U11),
$$
       P_\tau^0 Y_c=f-k^2e^{-2t} Z-\mathcal E_\tau Z .             \tag{A15}
$$
Here $f$ includes the cutoff commutator and the midpoint source of (U4), and the coefficient perturbations are cut off below $T_c-1$. All estimates in this section have constants independent of $T_1\ge0$ for sufficiently large $n$. The shift $\rho$ is fixed in $(0,1)$, so all zero Dirichlet inverse and adjoint Rellich estimates from §4 of **edge-plane-turn.md** hold with changed constants by the fixed spectral gap. In particular
$$
                \|Z\|_2\le C(\|G\|_*+n^{-1}\|f\|_2).              \tag{A16}
$$

We claim
$$
 \|Y_c|_{\phi=\pi/2}\|_*
      \le C n^2\|f\|_2+
            (C n^2 e^{-2T_c}+o(1))\|G\|_* .                     \tag{A17}
$$
The small $o(1)$ permits arbitrary fixed powers of $n$ in terms multiplied by the flat perturbation. To justify these powers we give the weighted estimates explicitly.

First, $\|Z/d_\theta^\beta\|_2\le C(1+n)^C(\|G\|_*+\|f\|_2)$. A direct argument uses the angular height $x_b=\theta_b$. Test the full equation against $x_b\bar Z$ and take real parts. The divergence matrix is real symmetric, with bounded derivative, so the cutoff gradient term integrates again against $|Z|^2/2$, costing bounded volume and boundary terms. The remaining first-order terms have size $O(n)$ and are absorbed against the weighted gradient energy. This gives
$$
         \int x_b|\nabla Z|^2
              \le C(n^2\|Z\|_2^2+\|G\|_*^2+\|f\|_2^2).
$$
In coordinates $(x_b,\theta_u)$ near either pole the Hardy inequality
$$
      \int |B|^2/d_\theta\le C\int x_b|\nabla B|^2
$$
for a function supported in the chart follows by integration against the divergence of the plane polar vector field with components $(2\sin^2\phi,\sin(2\phi)/2)$, as in (T7) of **edge-plane-relative.md**. Its divergence is $1/d_\theta$, it vanishes on $x_b=0$, and $d_\theta$ times its squared length is bounded by $C x_b$. Euclidean chart norms are equivalent to the smooth metric norms there. Using fixed chart cutoffs proves the claimed bound since $2\beta<1$.

Next consider the free zero Dirichlet adjoint solution $v$ for a right side $J/d_\theta^{1+\beta}$, with $J$ smooth compactly supported in the interior. We have
$$
 \begin{split}
       \|v\|_2&\le C n \|J\|_2,\\
       \|d_\theta^\beta\nabla v\|_2+
       \|v/d_\theta^{1-\beta}\|_2+
       \|d_\theta^{1+\beta}\nabla^2 v\|_2+
       \|d_\theta^{1+\beta}\partial_\nu v\|_{2,\partial\mathcal C}
                                   &\le C(1+n)^C\|J\|_2 .         \tag{A18}
 \end{split}
$$
For the first estimate use duality against the ordinary free inverse $H^2$ estimate. On each unit slab with a fixed enlargement, a zero Dirichlet function of $H^2$ has Hölder exponent $1/4$ with norm controlled by its $H^2$ norm and vanishes at each angular pole. Its quotient by $d_\theta^{1+\beta}$ is therefore square integrable, since the spherical measure near that pole is comparable to $d_\theta\,dd_\theta\,d\phi$ and $\beta<1/4$. Summing the squared bounds over slabs gives the assertion.

For the weighted first derivative, test the equation with $d_\theta^{2\beta}\bar v$. The angular Dirichlet inequality in $\phi$ implies
$$
         \|v/d_\theta^{1-\beta}\|_2\le\|d_\theta^\beta\nabla v\|_2.
$$
Therefore the cross term from differentiating the weight costs at most $2\beta$ times the weighted gradient square. The source costs at most $\|J\|_2\|v/d_\theta^{1-\beta}\|_2$, the drift has zero real part and the remaining term costs $C n^2\|v\|_2^2$. This proves the first derivative bounds. To get the remaining two estimates apply the ordinary $H^2$ Dirichlet estimate to $d_\theta^{1+\beta} v$. The new gradient coefficient is $O(d_\theta^\beta)$, and the second derivative of the weight is $O(d_\theta^{\beta-1})$. The trace derivative has no term involving the boundary value of $v$. These tests can first be made cutting away the poles and then passing to the limit. For each fixed interior $J$ the unweighted $H^2$ solution exists, the weighted products and derivatives just used are locally square integrable, and the vanishing of the test at the poles removes the small-circle boundary terms. Equivalently the first energy identity follows by smooth approximation of the bounded weight, using $\|v/d_\theta\|_2\le\|\nabla v\|_2$ for each fixed $J$ and then the weighted bound for the uniform estimate.

Pair (A15) with this adjoint. Integrating the perturbation twice puts the factor $d_\theta$ on the second derivatives and conormal of $v$, just as in (U12); the extra $d_\theta^\beta$ is supplied by the bound on $Z/d_\theta^\beta$ in volume and $\|G/d_\theta^\beta\|_{L^2(dt\,d\vartheta)}\le\|G\|_*$ on each edge. Terms containing only $v$ or $\nabla v$ use (A18) and the same bounds. Since every fixed power of $n$ is absorbed by the flat coefficients, duality yields, for each $J_0>0$,
$$
 \|Y_c/d_\theta^{1+\beta}\|_2
    \le C n(\|f\|_2+e^{-2T_c}\|Z\|_2)
                   + C_{J_0} n^{-J_0}(\|G\|_*+\|f\|_2).          \tag{A19}
$$

Finally estimate the weighted gradient on the cone $\pi/4<\phi<3\pi/4$. On a slightly larger cone the norm of $d_\theta^{1-\beta}\nabla Z$ is bounded by a polynomial in $n$ times $\|G\|_*+\|f\|_2$. Indeed test the actual equation against $d_\theta^{2-2\beta}\bar Z$ times a squared wider cone cutoff. The square-root weight with cutoff has derivative $O(d_\theta^{-\beta})$, paid by the first bound of this section. Testing (A15) with $d_\theta^{-2\beta}\bar Y_c$ times a squared cone cutoff then gives
$$
 \begin{split}
  \|d_\theta^{-\beta}\nabla Y_c\|_{2,\mathrm{cone}}
      \le {}& C n\|Y_c/d_\theta^{1+\beta}\|_2+
              C(\|f\|_2+e^{-2T_c}\|Z\|_2)\\
       &+ C_{J_0}n^{-J_0}(\|G\|_*+\|f\|_2).
 \end{split}                                                      \tag{A20}
$$
For clarity the differentiated square-root cutoff costs $C d_\theta^{-1-\beta}$, paid by (A19). In the principal perturbation integrate by parts once. The factor $d_\theta$ leaves $d_\theta^{1-\beta}\nabla Z$ paired with the desired gradient or with $Y_c/d_\theta^{1+\beta}$. A lower derivative on $Z$ without the extra principal factor is paired with $Y_c/d_\theta^{1+\beta}$ by the same estimate. All coefficients here have arbitrary decay in $n$. The unweighted sources use $\|Y_c/d_\theta^{2\beta}\|_2\le\|Y_c/d_\theta^{1+\beta}\|_2$ and Cauchy–Schwarz. Additional cone cutoffs excluding the polar disks have derivatives $O(1/d_\theta)$ on their transition and obey the same bounds.

The one-dimensional trace in $\phi$ around $\pi/2$ bounds the required $*$ norm by $C(\|Y_c/d_\theta^{1+\beta}\|_2+\|d_\theta^{-\beta}\nabla Y_c\|_{2,\mathrm{cone}})$, since $\omega_n\le C d_\theta^{-\beta}$. Equations (A16), (A19), (A20) prove (A17).

## 6. Absorption and contradiction

In the exact coordinates from (A2) let $\Lambda=e^{\tau t}\chi L$ on the $\phi=0$ edge and $Y_{\rm ph}=Z|_{\phi=\pi/2}$. The pointwise inequality (A3) takes the precise form
$$
             \|\Lambda-a_*Y_{\rm ph}\|_*
                      \le C_c\epsilon_c\|\Lambda\|_* .            \tag{A21}
$$
Here the edge and meridian measures, weights and radial cutoffs are identical. In particular there is no uncontrolled ratio of radii at the poles. The midpoint estimate (U6) and volume error (U4) give, for any $J_0>0$,
$$
      \|G-\Lambda\|_*+\|f\|_2
             \le C(T_1)^n n^n+C_{J_0} n^{-J_0}\|\Lambda\|_* .    \tag{A22}
$$
Indeed all radii in $I_L$ are within $O(r^4)$ of the original radius, so the exponential weights are comparable on $t\ge T_c+3$ as in (U14). By Cauchy–Schwarz on ordinary unit slabs, $e^{\tau t} I_L\le C e^{-2t}\|\Lambda\|_*$. The factor $|u|^{1/4}$ left by (U6) is square integrable in the angular weight $d_\theta^{-1-2\beta}d\vartheta$ since $\beta<1/4$. The source in the thin midpoint strip costs arbitrarily small powers of $r$ times $I_L$ by (U4) and (B8), and the cutoff slabs cost $C(T_1)^n n^n$, absorbing any fixed polynomial from the shift. The choice of $T_1$ is fixed before taking $n$ large.

Use the free inverse (A4) and compare $Y_0$ with $Y_{\rm ph}$ by (A17). The result, with constants independent of $T_1$ and of the choice of small $\epsilon_c$, is
$$
 \begin{split}
 \|G\|_*
  &\le C_{a_*}\big(\|G-\Lambda\|_*+
            C_c\epsilon_c\|\Lambda\|_*+
                   |a_*|\|Y_{\rm ph}-Y_0\|_*\big)\\
  &\le C'(T_1)^n n^n+
     (C'\epsilon_c+o(1))\|\Lambda\|_*+
     (C'' e^{-2T_1}+o(1))\|G\|_* .
 \end{split}
$$
Choose $T_1$ large, then $\epsilon_c>0$ small and the box sufficiently small to ensure (A3). Constants on the cutoff terms and the sufficiently large threshold for $n$ may depend on this box and the body. The coefficients constraining $\epsilon_c$ depend only on $c$ and the chosen shift and weight. By (A22) we can absorb to obtain $\|\Lambda\|_*\le C_2^n n^n$. On $t\ge T_c+1$ the physical moment $B_n$ is bounded by a constant times $\|\Lambda\|_*$ using the factor $e^{-\rho t}$ and ordinary angular Cauchy–Schwarz; on the remaining portion it costs at most $C_3^n n^n$. This contradicts (U3) since $\sum 1/n=\infty$.

We have proved (A1) for every finite real $c$. The proof used the full pressure moment condition from the original single-plane problem and (U1) on the true exposed sheet. It gives no lower bound for an absolute displacement and does not presume $H$ or its mirror has a fixed sign. It does not rule out an asymptotically varying ratio with no single finite limit.


**edge-plane-wedge.md**

# The sum of the two wall offsets must reverse sign too

Author argument for the same true exposed sheet and simple slope as in (U1) of **edge-plane-turn.md**. The discrepancy $H(u,s)-H(-u,s)$ was treated separately. Here the subject is
$$
                              H(u,s)+H(-u,s),\qquad u>0 .          \tag{W1}
$$
We show it takes both strictly positive and strictly negative values in every neighborhood of the origin. The closing exclusion of exact antisymmetry uses the case $c=-1$ of **edge-plane-ratio.md**. The new local step does not require any of the weighted transfer estimates: a one-sided order of the sum forces **exact** local antisymmetry. The proof works on a comparison wedge of angle $\pi/4$. We give details of the angular weights at the two ends of its crease.

## 1. A different true discrepancy

Let $V$ and $H$ be as in (U1), so $V$ is one genuine real projection with $V_{au}(0)>0$ after a possible sign reversal. In this note we also assume the formal exchange symmetry $V(a,u,s)=V(u,a,s)$ at the vertex, as supplied by the actual exposed mirror match. Indeed equality on the open common sector implies equality of all one-sided derivatives there and hence at the vertex. Both $V$ and its exchange have the corresponding formal oddness across each coordinate plane by the zero wall jets and Helmholtz recursion. The conclusion concerns actual matching, not only the formal rows.

Put $h(u,s)=H(-u,s)$ and use the true comparison
$$
       Z_{\rm ph}(a,u,s)=V(a,-u,s)-V(u,-a,s),\qquad
            a>h(u,s),\quad u>h(a,s).                             \tag{W2}
$$
It is flat at zero by the stated parities, is odd under exchanging $a,u$, and solves Helmholtz throughout this comparison side. Straighten the two faces by
$$
                     x=a-h(u,s),\qquad y=u-h(a,s),\qquad s=s .
$$
This is a smooth diffeomorphism near zero with identity jet, respecting the exchange. Write $v$ for the new field in these variables. We use the part $0<x<y$ of the quadrant. Its diagonal boundary has zero trace. Write
$$
                     g(y,s)=v(0,y,s),\qquad y>0.
$$

Factor $V(a,u,s)=(a-H(u,s))Q(a,u,s)$ with smooth $Q$ and $Q_u\ge c>0$ locally, using a smooth extension only to identify the jets and the zero curve of $Q$. Write $\gamma(s)=H(\gamma(s),s)$, $c_0(s)=h(c_0(s),s)$. The implicit zero curve of $Q$ has form $u=K(a,s)$ and (U1) gives
$$
          K(a,s)=H(a,s)\quad(a\ge\gamma(s)),\qquad K_a(0)=0 .
$$
On $x=0$ the coordinate $u$ is determined by $y=u-h(h(u,s),s)$ and is strictly above $c_0(s)$. Taking the trace of (W2) gives
$$
   g(y,s)=-V(u,-h(u,s),s)
          =y\,[h(u,s)+K(u,s)]\,B(u,s),\qquad B\ge c>0,           \tag{W3}
$$
where $B$ is the smooth average of $Q_u$ on the indicated segment. The factor $y$ is exact.

Suppose (W1) has a fixed weak sign. Then $g$ has that sign. In fact $a_0(s)=H(0,s)$ has the same weak sign, and $c_0,\gamma$ each equal $a_0$ times a smooth positive factor tending to one. This follows by writing the fixed-point equations using the mean value integrals from zero. For $u>0$ with $u\ge\gamma$ the claim is immediate from (W3). The rest of $u>c_0$ lies in $|u|\le C|a_0|$. There $h(u,s)=a_0+o(|a_0|)$ and $K(u,s)=\gamma+o(|a_0|)$ by the small derivatives in the first argument and $K(\gamma,s)=\gamma$. If $a_0=0$ the remaining strip is empty apart from the endpoint. This proves the sign assertion without extending a physical field into a hidden component. Multiply $v$ by $-1$ if needed so $g\ge0$.

We also record a derivative estimate at the crease. Formula (W3) gives
$$
       v_y(0,0,s)=c_0(s) B_0(s),\qquad |B_0(s)|\ge c>0,          \tag{W4}
$$
with smooth $B_0$. Indeed $h(c_0,s)=c_0$ and $K(c_0,s)=\gamma+(c_0-\gamma)\int_0^1 K_a(\gamma+t(c_0-\gamma),s)\,dt$. The smooth positive factors relating $c_0,\gamma$ to $a_0$ show that this is an exact smooth factorization even where $a_0=0$. In addition,
$$
          |h_u(c_0,s)|+|h_s(c_0,s)|
                       \le C\big(|c_0(s)|+|c_0'(s)|\big).        \tag{W5}
$$
For this, at the actual crossing $(\gamma,\gamma,s)$ the normals of the two sheets are orthogonal. One way to see this is to factor $V$ locally by the two graph factors $a-H(u,s)$ and $u-K(a,s)$ times a nonzero smooth function. The zero trace on the second graph for $a>\gamma$ gives the equality of the $K$ and $H$ derivatives at the endpoint. Evaluation of the Helmholtz equation at the crossing therefore gives $2H_u(\gamma,s)=H_s(\gamma,s)^2$ from the product Laplacian. Now $H_s(\gamma,s)=(1-H_u(\gamma,s))\gamma'$, and $|\gamma'|\le C(|c_0|+|c_0'|)$ by the smooth factors. Changing the graph argument from $\gamma$ to $-c_0$ costs $O(|c_0|)$, giving (W5).

## 2. A positive spherical weight of the correct order

On the unit sphere write $(X,Y,S)$ for the angular coordinates in the $(x,y,s)$ frame and $\varrho=(X^2+Y^2)^{1/2}$. We use the spherical wedge $0<X<Y$. For all sufficiently large integers $n$ divisible by four there is a real spherical harmonic $J_n$ of degree $n$, vanishing on both faces, with
$$
  \partial_X J_n(0,Y,S)\ge c Y^3\quad(Y>0),\qquad
  |\nabla^j J_n|\le C n^C\varrho^{4-j},\quad 0\le j\le2 .         \tag{W6}
$$
The boundary derivative is the inward unit derivative at $X=0$. The vanishing weights in (W6) are needed at **both** ends of the spherical wedge.

Let $P_n$ be the ordinary Legendre polynomial normalized at one and put $A=-P_n''(0)=n(n+1)P_n(0)>0$. The formula $P_n(0)=2^{-n}\binom n{n/2}$ in the indicated congruence class gives $A\ge c n^{3/2}$. Take
$$
    J_n=X P_n'(Y)-Y P_n'(X)
                          + C_0 n^2\,\Im (Y+iX)^n/n .
$$
The first two terms are derivatives of zonal harmonics under rotations and the last term is a planar harmonic. All are zero on $X=0$ in combination, and the combination changes sign on interchanging $X,Y$ because $n$ is divisible by four. The polynomial is odd in each of $X,Y$, and its lowest possible nonzero degree in these variables is four by antisymmetry. The derivative bounds in (W6) follow from the polynomial Markov inequalities for $P_n$ through five derivatives and elementary differentiation of the last term on the unit disk, followed by Taylor's formula at the poles.

The derivative on $X=0$ is $P_n'(Y)+A Y+C_0 n^2 Y^{n-1}$. We verify positivity quantitatively. Put $f(t)=P_n'(t)/t$ with its even smooth value $-A$ at zero. With $\lambda=n(n+1)-6$,
$$
     (1-t^2)f''+(2/t-6t)f'+\lambda f=0,\qquad
      ((1-t^2)(f')^2+\lambda f^2)'=(10t-4/t)(f')^2 .
$$
On $0\le t\le c_1/n$, $f'(t)\ge c_2 A n^2 t$ for sufficiently small fixed $c_1$ and all large $n$. For instance the coefficients of $t^{2j}$ satisfy
$$
     (2j+2)(2j+3) f_{j+1}=
              -\big(\lambda-2j(2j+5)\big) f_j .
$$
Up to termination the numerator in absolute value is bounded by $C n^2$. The first nonconstant coefficient is $\lambda A/6$, and the differentiated tail is bounded by $C A n^4 t^3$ there. Thus $P_n'(t)+At\ge c A n^2 t^3$ on this interval. The energy loses a fixed positive fraction of $\lambda A^2$ from zero to $c_1/n$ by the displayed derivative estimate, and it is nonincreasing through $t=1/2$. Hence $P_n'(t)+At\ge c A t$ on $[c_1/n,1/2]$.

For $1/2\le t\le1-C_1/n$ the polynomial Bernstein inequality $|P_n'(t)|\le n/\sqrt{1-t^2}$, using $\|P_n\|_\infty\le1$, gives $|P_n'(t)|\le A t/2$ when $C_1$ is a sufficiently large fixed constant. Finally on $1-C_1/n\le t\le1$, $t^{n-1}\ge e^{-2C_1}$ for large $n$, and $|P_n'(t)|\le n^2$ by Markov. A sufficiently large fixed $C_0$ completes (W6).

## 3. Removing the tiny nonorthogonality of the comparison crease

Use $r=|(x,y,s)|=e^{-t}$ and angular variables in the wedge. The scaled equation for $v$ is
$$
      P v=0,\qquad
      P=\partial_t^2-\partial_t+\Delta_{S^2}+k^2e^{-2t}+\mathcal E .
$$
We write perturbations in nondivergence form in smooth local product charts. All coefficients of $\mathcal E$ and all fixed derivatives on unit slabs are $O_M(e^{-Mt})$ for every $M$, since the graph change has identity jet. In the two polar charts $(t,X,Y)$ the second-order coefficient perturbation at $\varrho=0$ has size at most $C(|c_0|+|c_0'|)$ evaluated at $s=\pm e^{-t}$ by (W5) and the displayed coordinate change. This is because the Cartesian inverse metric of $(x,y,s)$ has entries given by the pairwise products of $\nabla x,\nabla y,\nabla s$; at the crease its deviation from the identity is controlled by the wall slopes at $c_0$. Passing to the scaled cylindrical principal matrix only changes the frame by bounded angular matrices.

For $t$ large modify the principal perturbation in these charts by subtracting its polar value times a smooth cutoff equal to one at $\varrho\le r^6$ and zero at $\varrho\ge2 r^6$, constant near the pole. Call the resulting operator $\widetilde P$; keep the lower-order terms unchanged. All fixed derivatives of its coefficient perturbations remain $O_M(e^{-Mt})$ for each $M$, since the differentiated cutoffs cost fixed powers. Its second-order deviation from the free cylinder matrix is now
$$
                          O_M(e^{-Mt}\varrho).                   \tag{W7}
$$
Near a pole this follows from the zero value and the derivative bound, elsewhere from flatness. We have $\widetilde P v=F$ where $F$ is supported in $\varrho\le2r^6$. We show that for all $M$ there,
$$
 |F(t,\theta)|\le C_M r^M I(t),\qquad
 I(t)=\int_{B((0,0,\pm r),\, r^5)\cap\{0<x<y\}}
                  \frac{(x'^2+y'^2)^{3/2}}{|(x',y',s')|^3}
                         |v(x',y',s')|\,dx'\,dy'\,ds' .          \tag{W8}
$$
Take the sign of the given pole. This integral is flat in $r$. All Cartesian derivatives of $v$ through order two, at the center and at any point in the indicated support, are bounded by $C I(t)^{2/3}$. To verify this, use a fixed interior cone from each evaluation point in the wedge, in directions strictly away from its edges and its axis. On the outer half of such a cone of radius $\rho<r^5/2$ the weight in the integral is bounded below by $c\rho^3$ (the small denominator could only improve this lower bound). The cone lies in the ball in (W8), since the shifted points are within $O(r^7)$ of its center. Taylor-expand to degree seventeen in that cone. Norm equivalence for finite-degree polynomials on its scaled outer half gives a bound
$$
                C(\rho^{-6-j} I(t)+\rho^{18-j})
$$
for a derivative of order $j\le2$. Take $\rho=I(t)^{1/24}$ by flatness or pass to the limit if the integral is zero. This proves the claimed exponent. By (W4), both $c_0$ and $c_0'$ are then bounded by $C I(t)^{2/3}$ at the central point. Cylindrical second derivatives on the support cost at most a constant times the fixed Cartesian derivative bounds there. Multiplication gives $C I(t)^{4/3}$, proving (W8). In particular the change of the principal part was not a replacement of the physical equation by an exactly orthogonal one without an error.

## 4. The weighted cylinder inverse

Let $n$ be large and divisible by four, $T=(\log n)/4$ and $\tau=n-1/2$. Cut off the potential and perturbations of $\widetilde P$ below $T$ as in **signed.md**, §2, preserving their formula for $t\ge T$ and making them zero at $t\le T-1$. Write $\chi$ for the solution cutoff, zero for $t\le T$, one for $t\ge T+1$, nonnegative throughout. Put
$$
 \begin{gathered}
 Z=e^{\tau t}\chi v,\qquad
 N_n=\int_{t\ge T} e^{-t}\varrho^3 |Z|\,dt\,d\theta,\qquad
 M_n=\int_{\{X=0,Y>0\}} e^{nt}\chi\,Y^3 g\,dt\,d\sigma,\\
                             A_n=C_2^n n^{n/4}.
 \end{gathered}
$$
Here $d\theta$ is spherical area, $d\sigma$ angular length on the face, and $C_2$ can be increased by fixed factors. All the norms are finite by flatness. For $t\ge T+2$ the integral (W8) satisfies
$$
                         I(t)\le C r^{3+\tau-1} N_n .              \tag{W9}
$$
Indeed the physical radius $r^5$ gives a log-radius shift $O(r^4)$, so $n r^4\le1$ keeps the exponential weights comparable. Formula (W9) follows from the exact cylinder volume factor and $\chi=1$ at these points.

The following bound suffices:
$$
               N_n\le C n^C (M_n+A_n)+O(n^{-10})N_n.              \tag{W10}
$$
To prove it, solve the zero Dirichlet adjoint problem for $\widetilde P_\tau=e^{\tau t}\widetilde P e^{-\tau t}$ against smooth compactly supported interior data $f$ with $|f|\le e^{-t}\varrho^3$ on $t\ge T$, supported there. The direct and adjoint zero-boundary inverses have $L^2\to H^2$ norms at most $C n$ and $L^2\to L^2$ norms at most $C/n$. For the free operator these are the multipliers of (S3) of **signed.md**: odd reflection in each wedge face tiles the full sphere by eight copies, with the alternating sign representation of the dihedral group. The free solution on the sphere has the two zero traces and the required restriction. Uniqueness on the wedge follows from the odd extension of a weak Dirichlet solution, by antisymmetrizing the tests. The smooth lower and principal perturbations and their formal adjoints are treated by the same Neumann series, since $n^3 e^{-MT}$ is arbitrarily small for sufficiently large fixed $M$ and the potential costs $O(e^{-2T}/n)$. For the adjoint, one may solve the formal adjoint with the same zero boundary by this argument and identify it by Green's identity. In particular the adjoint solution $z$ obeys $\|z\|_{H^2}\le C n$.

We need the stronger face estimate
$$
       |\partial_\nu z|\le C n^C\varrho^3,\qquad |z|\le C n^C.    \tag{W11}
$$
The value bound follows already from $H^2$. Away from polar distances smaller than $R_n=n^{-4}$ the ordinary local interior and single-face Dirichlet estimates give $|\nabla z|\le C n^C$. In detail use balls of radius $c R_n$ touching at most one face and rescale them to unit size. The leading matrices are uniformly elliptic, with bounded first derivatives there; the right side and lower-order terms have polynomial $L^4$ bounds by the $H^2$ estimate and three-dimensional Sobolev embedding after scaling. The $W^{2,4}$ bound and then the $C^1$ bound are polynomial as well. Single smooth-face charts have uniform scaled bounds. This proves (W11) off the pole regions after increasing the polynomial power, and on their outer circles gives
$$
                   |z|\le C n^C \sin(4\phi),\qquad
     X=\varrho\sin\phi,\quad Y=\varrho\cos\phi,\quad 0<\phi<\pi/4 .
$$

For the inside comparison choose $\alpha=1/2$ and a smooth function $\psi$ solving
$$
         \psi''+(4+\alpha)^2\psi=1,\qquad
                     \psi(0)=\psi(\pi/4)=0 .
$$
This is nonresonant. For $\varrho\le R_n$ use
$$
            B=\varrho^4\sin(4\phi)-\varrho^{4+\alpha}\psi(\phi).
$$
It is comparable to $\varrho^4\sin(4\phi)$ for large $n$ because $|\psi|\le C\sin(4\phi)$. The negative flat two-dimensional Laplacian of $B$ is $\varrho^{2+\alpha}$. In the smooth polar-end charts $(X,Y)$ the angular Laplacian differs from the flat one by $O(\varrho^2)$ on second derivatives and $O(\varrho)$ on first derivatives. By (W7) the adjoint principal perturbation has a further $O(\varrho)$ factor with a bounded coefficient. The first derivatives of its coefficients are bounded, also after the cutoff. The conjugated free drift acts only in $t$ and $B$ is independent of $t$. All remaining lower coefficients aside from the free $O(n^2)$ potential are bounded by arbitrary negative powers of $n$ for perturbations, or uniformly for the original potential. Thus
$$
        -\widetilde P_\tau^* B
               \ge\varrho^{2+\alpha}
                       -C(\varrho^3+n^2\varrho^4)
               \ge \tfrac12\varrho^{2+\alpha}.
$$
Since the data are at most $\varrho^3$ in magnitude, comparison with $C n^C B$ of either sign gives $|z|\le C n^C B$ inside. Here comparison on the infinite $t$ cylinder follows by testing the positive part of $\pm z-C n^C B$ against the inequality in divergence form. The zero face and outer-circle values give $\|f_+\|_2\le C R_n\|\nabla f_+\|_2$ by the angular Dirichlet inequality, so the $O(n)$ drift and $O(n^2)$ zeroth-order terms are absorbed. For a direct justification on the infinite cylinder, first multiply the positive-part test by a squared cutoff in $t$ supported on $|t|<2J$ and one on $|t|\le J$, with derivative $O(1/J)$. The remaining terms are bounded by $C_n\int_{J\le|t|\le2J}|z|^2$ since $0\le f_+\le |z|$, which tends to zero. This also justifies the use of the nonintegrable-in-$t$ barrier. Taking inward derivatives at regular face points gives (W11) by $B=O(\varrho^3\operatorname{dist}(\cdot,\text{face}))$ there. The same bound holds for the actual conormal since the boundary gradient is normal.

Pairing $Z$ with the data $f$ now costs $C n^C M_n$ on the nonzero face by (W11), and there is zero trace on the diagonal. The commutator and source terms on $T\le t\le T+2$ cost at most $A_n$ after enlarging the constant. On the rest the pairing against $e^{\tau t}\chi F$ is bounded using (W8)–(W9) and (W11) by $C_M n^C e^{-(M+2)T} N_n$, as small as needed. Green's identity is valid by the Dirichlet $H^2$ bounds and the smooth primal field, first cutting at large $t$ and then using flatness. Taking the supremum over those tests yields (W10), by approximation of the weighted sign on compact interior subsets.

## 5. Moment, cone decay and the remaining exact identity

Use the free adjoint test
$$
           \Phi_n=e^{nt} S_n(k e^{-t}) J_n .
$$
The radial series $S_n$ in §3 of **signed.md** satisfies the same equation and uniform $1+O_k(e^{-2t})$ estimates for these even $n$ too: each of the factors $2n-1-2j$ is a nonzero odd integer. The test vanishes on both faces. The inward conormal on $X=0$ has fixed sign and is at least $c e^{nt}Y^3$ by (W6) and the positive normal-normal principal entry. In the interior the equation for this test misses only the adjoint perturbation. By (W6)–(W7) its error is bounded by
$$
            C_M n^C e^{nt} e^{-Mt}\varrho^3
$$
for every fixed $M$: second angular derivatives can cost $\varrho^2$ but their principal perturbation has the extra $\varrho$; a differentiated coefficient times a first derivative already has the required third power. The lower terms satisfy the same estimate. Consequently Green's identity for $\chi v$ and $\Phi_n$ gives
$$
                    M_n\le C A_n+O_J(n^{-J})N_n                 \tag{W12}
$$
for every fixed $J$. In detail the volume error integrated against $\chi v$ is bounded by $C_M n^C e^{-(M-3/2)T}N_n$. The term with $\chi F$ uses (W8)–(W9) as in the inverse estimate, now with the factor $e^{nt}$ instead of $e^{\tau t}$, losing only $1/2$ in the exponent. The finite cutoff slabs are covered by the constant in $A_n$. There is no boundary term with the unknown normal derivative of the solution because the test vanishes there. Since $g\ge0$, the lower bound for the conormal justifies using $M_n$ on the left. Taking $J$ larger than the fixed power in (W10) yields
$$
                           M_n+N_n\le C^n n^{n/4}.                \tag{W13}
$$

On a fixed cone of directions strictly inside the physical tangent wedge, the angular weight $\varrho^3$ is bounded below. Use the interior mean value estimate for the actual untransformed Helmholtz solution in a ball of radius $c r$ around a point at distance $r$. This estimate follows also by harmonic lifting in one additional variable. The point and ball have comparable radial scales after flattening. In that region (W13) bounds the solution by $C^n r^{\tau-1} n^{n/4}$ whenever $-\log r\ge T+C$. Choose the largest multiple of four below $\varepsilon r^{-4}$, for sufficiently small fixed $\varepsilon$. This yields
$$
                        |Z_{\rm ph}|\le C\exp(-c/r^4).
$$
The diagonal was only used to take one sign of the antisymmetric field; the true comparison domain in (W2) extends across the diagonal. Thus the cone can be chosen inside the half-wedge and arbitrarily near its diagonal so that every direction in it makes an angle strictly greater than $\pi/8$ with both actual limiting faces. The Green representation in a small box of the **full** comparison quadrant gives a holomorphic continuation along each such ray in a sector of half-angle $\psi>\pi/8$ with at most polynomial growth at the vertex, by the distance-factor argument of §4 of **signed.md**. Uniform shrinking of the box is possible by the tangent planes, and the remaining box faces are separated. The two physical graphs form a Lipschitz corner, and the compared solution is smooth on its closed side, so Green's formula applies by truncation, with bounded wall data.

Choose $\pi/(2\psi)<\alpha<4$ and compose along the ray with $(D_0+z^{1/\alpha})^{-1}$ on the right half-plane, dividing by a sufficiently large power of $1+z$. The resulting bounded holomorphic function decays as $\exp(-c R^{4/\alpha})$ along large positive $R$. The slit harmonic-measure estimate of **signed.md**, §4, is impossible for any nonzero such function, since $4/\alpha>1$. Thus $Z_{\rm ph}$ vanishes on an open cone and then throughout the local connected comparison wedge by analytic continuation.

In particular $g=0$. At the crease (W4) gives $c_0=0$, hence $a_0=\gamma=0$. Now for every small $u>0$ the point belongs to the open face $y>0$, and $K(u,s)=H(u,s)$. The exact formula (W3) yields $H(u,s)+H(-u,s)=0$ identically. This is ruled out in the original physical setting by (A1) of **edge-plane-ratio.md** with $c=-1$. The proof therefore requires no inference of exterior agreement for a possibly bounded comparison component, and it gives the claimed mandatory sign reversal of the sum.


Use AGENTS.md to verify the above proof for the statement.