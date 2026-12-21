Run_id: 20261221T044118Z_ffa37b15e162. Statement: In three dimensions fix any $k>0$ and real unit $d$. A legal material is a bounded nonempty path-connected open set with connected compact embedded one-sided $C^\infty$ boundary and connected own exterior. Use the true sound-soft total $U_A=e^{ikd\cdot X}+v_A$ with this sole incident wave of coefficient one, $(\Delta+k^2)U_A=0$ on the entire exterior, full zero Dirichlet trace, $v_A$ outgoing with leading term $e^{ik|X|}F_A(\omega)/(4\pi |X|)$. Let $V=\Re(\eta U_A)$ for any one fixed unit phase.

Use orthonormal coordinates $(a,u,s)$ about a wall point, with $a>H(u,s)$ the local fluid, $H$ smooth with zero Taylor series at this point. Suppose $V(a,0,s)$ has zero formal series there from the fluid side. Put
$$
   Y=(u,s)=r(\cos\theta,\sin\theta),\quad
   D=(H(u,s)-H(-u,s))/2,\quad q(Y)=\partial_a V(H(Y),Y),\quad
   L(Y)=D(Y)(q(u,s)-q(-u,s))/2 .
$$
For either sign set $B_n^\pm=\int_{0<r<r_*}r^{-n}\max(\pm L(Y),0)\,dr\,d\theta/r$ for any sufficiently small fixed $r_*>0$ and $B_n=B_n^++B_n^-$. Then
$$
   \sum_{n=1}^\infty (B_n^\pm)^{-1/n}<\infty,\qquad
   B_n^\pm/B_n\longrightarrow 1/2\quad\text{through odd }n.
$$
These statements hold also with $L$ replaced by $uD$ if $q_u(0)\ne0$. In particular either one sign of that geometric quantity being bounded by (B14) in the proof rules out this formal compatibility with simple pressure slope. Prove also (B4) with its exact radial factor for $L$ (not the purely geometric replacement), and the curved boundary sign lemma of signed §1.

The formal hypothesis is necessary if every fluid-side derivative of the mirror-normal real reading vanishes along the mirror at the foot in formal series, where the mirror exchanges $a,u$. It is also necessary at an exposed orthogonal crossing with another legal body of equal complete complex far field and wall tangent to $u=0$ to infinite order. These are only necessary tests, with no decision on the general equal-data question.
. Proof:
# theorem thm:mt-balance

## statement
In three dimensions fix any $k>0$ and real unit $d$. A legal material is a bounded nonempty path-connected open set with connected compact embedded one-sided $C^\infty$ boundary and connected own exterior. Use the true sound-soft total $U_A=e^{ikd\cdot X}+v_A$ with this sole incident wave of coefficient one, $(\Delta+k^2)U_A=0$ on the entire exterior, full zero Dirichlet trace, $v_A$ outgoing with leading term $e^{ik|X|}F_A(\omega)/(4\pi |X|)$. Let $V=\Re(\eta U_A)$ for any one fixed unit phase.

Use orthonormal coordinates $(a,u,s)$ about a wall point, with $a>H(u,s)$ the local fluid, $H$ smooth with zero Taylor series at this point. Suppose $V(a,0,s)$ has zero formal series there from the fluid side. Put
$$
   Y=(u,s)=r(\cos\theta,\sin\theta),\quad
   D=(H(u,s)-H(-u,s))/2,\quad q(Y)=\partial_a V(H(Y),Y),\quad
   L(Y)=D(Y)(q(u,s)-q(-u,s))/2 .
$$
For either sign set $B_n^\pm=\int_{0<r<r_*}r^{-n}\max(\pm L(Y),0)\,dr\,d\theta/r$ for any sufficiently small fixed $r_*>0$ and $B_n=B_n^++B_n^-$. Then
$$
   \sum_{n=1}^\infty (B_n^\pm)^{-1/n}<\infty,\qquad
   B_n^\pm/B_n\longrightarrow 1/2\quad\text{through odd }n.
$$
These statements hold also with $L$ replaced by $uD$ if $q_u(0)\ne0$. In particular either one sign of that geometric quantity being bounded by (B14) in the proof rules out this formal compatibility with simple pressure slope. Prove also (B4) with its exact radial factor for $L$ (not the purely geometric replacement), and the curved boundary sign lemma of signed §1.

The formal hypothesis is necessary if every fluid-side derivative of the mirror-normal real reading vanishes along the mirror at the foot in formal series, where the mirror exchanges $a,u$. It is also necessary at an exposed orthogonal crossing with another legal body of equal complete complex far field and wall tangent to $u=0$ to infinite order. These are only necessary tests, with no decision on the general equal-data question.

## proof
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


Use AGENTS.md to verify the above proof for the statement.