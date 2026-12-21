Run_id: 20261221T091919Z_a23241f04fe0. Statement: Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$. Let the wall of $A$ in a full tube of the circle $x=0,\rho=b>0$ with $z+iy=\rho e^{i\theta}$ be the smooth graph $a=H(u,\theta)$, $H(0,\theta)=H_u(0,\theta)=0$ and fluid above, $u=(\rho-b+x)/\sqrt2,\ a=(\rho-b-x)/\sqrt2$. The small positive diagonal belongs to the unbounded common exterior.

Prove the necessary fifth-order periodic equation (PC2), dimension bound (PC3), and normal continuation (NC1) and its open-subarc variant for a physical mirror match (equality of complete complex far fields for $A$ and $MA$). In particular suppose whole circles of $G_A$ connect the positive diagonal to infinity as specified in normal-modes. A match with a rotational positive germ, or even with the positive pairwise agreement on just an open arc in §2 of Closing the parabolic case, forces the entire transverse Taylor series of the graph around the whole seam to be that of $\rho^2=b^2+2 b x$. Prove this at all orders including the degenerate cases and prove the formal sharpness in (PA3). If moreover $\partial A$ and $\partial(MA)$ do not meet in $x>0$, the common positive profile must have the nontrivial flat defect in §3 there. In particular the far fields are different if on just one open arc all transverse Taylor coefficients are independent of angle and the positive Taylor errors satisfy (PA10), under the stated global hypotheses. Include the local exclusions explicitly stated in normal-continuation, interpreted as local results under their graph and pressure hypotheses. No construction or general uniqueness theorem is assumed.

Prove also the final chapter on (ND1) and the analytic-sided example (ND2). In particular for (ND2) and its indicated variants prove genuine physical inequality of the two complete far fields even without using rotational continuation or the chamber spectrum. The assertion about no rotation patch and the stated polar size concern the concrete example. There is no assertion about disjointness from all earlier exclusions.
. Proof:
# theorem thm:actual_plane_parabola_and_logarithmic_obstruction

## statement
Use the original three-dimensional sound-soft problem with the single unit plane $e^{iz}$ and wave number one. A legal material $A$ is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth ($C^\infty$) complete wall and connected exterior $G_A=\mathbb R^3\setminus\bar A$. The total $U$ satisfies $(\Delta+1)U=0$ throughout $G_A$, $U=0$ on the whole wall, $U-e^{iz}$ outgoing with leading term $e^{i|X|}F_A(\widehat X)/(4\pi|X|)$. Use $M(x,y,z)=(-x,y,z)$. Let the wall of $A$ in a full tube of the circle $x=0,\rho=b>0$ with $z+iy=\rho e^{i\theta}$ be the smooth graph $a=H(u,\theta)$, $H(0,\theta)=H_u(0,\theta)=0$ and fluid above, $u=(\rho-b+x)/\sqrt2,\ a=(\rho-b-x)/\sqrt2$. The small positive diagonal belongs to the unbounded common exterior.

Prove the necessary fifth-order periodic equation (PC2), dimension bound (PC3), and normal continuation (NC1) and its open-subarc variant for a physical mirror match (equality of complete complex far fields for $A$ and $MA$). In particular suppose whole circles of $G_A$ connect the positive diagonal to infinity as specified in normal-modes. A match with a rotational positive germ, or even with the positive pairwise agreement on just an open arc in §2 of Closing the parabolic case, forces the entire transverse Taylor series of the graph around the whole seam to be that of $\rho^2=b^2+2 b x$. Prove this at all orders including the degenerate cases and prove the formal sharpness in (PA3). If moreover $\partial A$ and $\partial(MA)$ do not meet in $x>0$, the common positive profile must have the nontrivial flat defect in §3 there. In particular the far fields are different if on just one open arc all transverse Taylor coefficients are independent of angle and the positive Taylor errors satisfy (PA10), under the stated global hypotheses. Include the local exclusions explicitly stated in normal-continuation, interpreted as local results under their graph and pressure hypotheses. No construction or general uniqueness theorem is assumed.

Prove also the final chapter on (ND1) and the analytic-sided example (ND2). In particular for (ND2) and its indicated variants prove genuine physical inequality of the two complete far fields even without using rotational continuation or the chamber spectrum. The assertion about no rotation patch and the stated polar size concern the concrete example. There is no assertion about disjointness from all earlier exclusions.

## proof
# A fixed real observation of the true exterior total

Take coordinates in which $p=e^{iKz}$ with $K>0$, $M(x,y,z)=(-x,y,z)$, $B=MA$. Use the exact hypotheses of problem.md, the actual total $U_A$ throughout $G_A$, and one fixed scalar $|\eta|=1$. Write $E$ for the unbounded component of $G_A\cap G_B$. Reflection preserves this component, since it permutes the components, preserves boundedness and fixes the unique unbounded end. It preserves the incidence, the whole physical boundary condition, the operator and the outgoing condition. Exterior uniqueness gives $U_B(X)=U_A(MX)$ on $G_B$ and $F_B(\omega)=F_A(M\omega)$ in FF4.

On $E$ put $W=U_A-U_B$. It is homogeneous and outgoing. On every nonempty relatively open mirror patch in $E$, $W=0$ and $\partial_x W=2\partial_xU_A$. If
$$
 L_A=\Re(\eta\,\partial_xU_A)=0
$$
there, then $\Re(\eta W)$ has zero Cauchy data there. Tangential differentiation and $\partial_x^2=-K^2-\partial_y^2-\partial_z^2$ on solutions give zero full jet, hence vanishing on connected $E$ by interior analyticity. Thus $\eta W$ is purely imaginary on the whole exterior of a large ball. On every enclosing sphere its flux $\Im\int\overline W\partial_r W$ is zero. In the outgoing expansion this flux tends to $K\|F_A-F_B\|_2^2/(16\pi^2)$, by Sommerfeld and FF4. Consequently $F_A=F_B$ on the whole sphere by continuity. Conversely that equality implies $W=0$ near infinity by Rellich and throughout $E$ by continuation, so $L_A=0$ for every constant phase on every such patch. One can also see the last implication from the spherical harmonic coefficients in the exterior of a large ball: outgoing coefficients are multiples of $h_l^{(1)}(Kr)$ and their leading far-field factors are nonzero.

If $|A\triangle MA|>0$, one successful patch therefore yields a counterexample. No symmetry in $y$ is needed. Only with an extra suitable symmetry (in particular $JA=A$ for $J(x,y,z)=(x,-y,z)$) does $MA=MJA$ give a half turn. The same argument on a hidden disk stops at the real projection in its own connected component. There is no outgoing end there. The comparisons use neither the envelope solution nor a mixed half-space solution with Neumann data stipulated on the test plane. The latter would give a spurious success identically.

At a transverse exposed intersection, continuity from $E$ gives one common gradient. The whole-wall zero of each smooth total makes this gradient orthogonal to both tangent planes, hence zero. Both real components of the physical pressure there must vanish. Taking a phase to kill its real component alone does not rectify a nonzero pressure. At a nonempty open subdomain of either own fluid the two quadratures of the true total are real-linearly independent. A nonzero real combination otherwise vanishes throughout the own exterior by continuation. This is impossible on a ray to infinity parallel to the incident direction, since the corresponding sinusoid of amplitude greater than zero cannot be $O(r^{-1})$.

For physical $k,d$ put $s=K/k$, choose $P\in SO(3)$ with $Pe_z=d$, and use $sP A,sP B$. Composition with $P^\top X/s$ gives the actual fields, still with unit incident coefficient. Substitution in FF4 gives $s F(P^\top\omega)$. The projected derivative in direction $Pe_x$ acquires factor $s^{-1}$. All smoothness, connectivity, visibility, and inequalities of positive volume difference persist. 

## Boundary nonflatness
 边界非平坦性的局部证明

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


**ring-pencil**

# A fifth-order periodic compatibility equation for two actual phases

## 1. The obstruction

Put the wave number at one and use the circular coordinates (RG1), $z_{\rm phys}+iy=\rho e^{i\theta}$, $t=\rho-b$, $u=(t+x)/\sqrt2$, $a=(t-x)/\sqrt2$. The mirror $M$ exchanges $u,a$. Let a legal wall have a whole exposed seam circle with the orthogonal intersection and tangent of **ring-pure**. Here we need **no** rotational invariance on either side. It suffices that near this circle the actual wall is $a=H(u,\theta)$ with the fluid on the increasing side and
$$
 H=\alpha u^2+\gamma u^3+h_4u^4+h_5u^5+O(u^6),
$$
all coefficients smooth periodic real functions, in the Taylor convention including factorials. We require the local positive diagonal to belong to the unbounded common exterior, as is automatic all round if it is true at one point of this transverse circle. There are no assumptions on the far geometry or the topology. In the local conclusions below even the accessibility assumption can be dropped if mirror symmetry of the full field jets is given.

Put $d=\gamma-2\alpha^2$. Define the holomorphic transverse polynomial
$$
        Z(w,\theta)=w+C w^2+D w^3+C_4 w^4,\qquad
       C=(-1+i)\alpha,\quad D=i d,\quad C_4=(1+i)c_4,              \tag{PC1}
$$
with $c_4$ chosen so that
$$
          H(\Re Z(s,\theta),\theta)-\Im Z(s,\theta)
                      =\mu(\theta)s^5+O(s^6)
                 \quad\text{for real }s .
$$
Indeed the second and third degrees agree, and $c_4$ enters the fourth discrepancy only as $-c_4$. This fixes $\mu$ with coefficient one on $h_5$. Set
$$
 E=d-\sqrt2\alpha/b-1/(4b^2),\qquad \lambda_j=(j+1)(j+3).
$$
Primes below mean angular derivatives. For $j=2,6,10,\ldots$ let $\mathcal N_j$ be the real space of smooth periodic solutions of
$$
 -2E p''+2(j+1)E'p'
 +\{(j+1)E''-2b^2 d-E/2+
                \lambda_j(2(\alpha')^2+4 b^2\mu)\}p=0 .           \tag{PC2}
$$

**Necessary dimension.** If the two complete complex far fields agree, or even if the full complex reflection jets agree on the whole circle, then
$$
                            \sum_j\dim_\mathbb R\mathcal N_j\ge2.
                                                                    \tag{PC3}
$$
This is a condition on the first five graph coefficients alone. If $E$ is nowhere zero, one can use the periodic self-adjoint equations
$$
    -z''-V z+\lambda_j W z=0,\qquad
        V=\tfrac14+b^2d/E,\quad
        W=\frac{(E')^2}{4 E^2}+\frac{(\alpha')^2+2b^2\mu}{E}.
                                                                    \tag{PC4}
$$
Indeed $p=|E|^{(j+1)/2}z$ in (PC2) gives (PC4). The same periodic conditions apply to the value and first derivative. No division by $E$ is made in (PC2).

For example, if the first operator in (PC4), with $\lambda_2=15$, is nonnegative and $W\ge0$ with $W\not\equiv0$, equality is impossible. A nonnegative first operator with a kernel has a positive ground state of multiplicity one. This follows by replacing a real minimizer by its absolute value, using the weak equation and ordinary differential equation uniqueness to rule out a zero, and using orthogonality to exclude a second minimizer. For larger $j$ the form is strictly positive on every nonzero vector in the original kernel and cannot have a null vector. This exclusion persists under small changes in the coefficients when $W$ is bounded below by a positive constant and the second periodic level of the first operator and the lowest level for $j=6$ remain positive. No nonnegativity at the new lowest level for $j=2$ is needed for this persistence.

## 2. How a physical phase enters the equation

Consider one nonzero real quadrature of the total field, multiplied by $\sqrt\rho$. Work with its transverse Taylor polynomials along the whole circle, from the own-fluid side. For the moment assume these jets are mirror symmetric. The conjugated equation is
$$
         (\partial_u^2+\partial_a^2+1+
                          \rho^{-2}(\partial_\theta^2+1/4))Y=0.
$$
Let $j$ be its least transverse degree nonzero as a coefficient function. Such a degree exists by boundary nonflatness as recalled below. The constant term vanishes by the wall. The leading term is harmonic and vanishes at $a=0$, so is $p(\theta)\Im(u+ia)^j$. Symmetry forces $j=2\bmod 4$, including when the coefficient vanishes at some points. Angular differentiation of all lower zero terms is legitimate.

In the transverse variables use $u+ia=Z(w,\theta)$, $w=s+i y_*$; this local coordinate $y_*$ is not the physical $y$. Since $Z(i\bar w)=i\overline{Z(w)}$, the change commutes with reflection and preserves the leading coefficient. The true wall is $y_*=\mu s^5+O(s^6)$ by the implicit function theorem. Multiplying the transformed equation by $|Z_w|^2$ gives exactly
$$
 \Delta_w \widetilde Y+|Z_w|^2\widetilde Y
      +|Z_w|^2\rho^{-2}(\mathfrak D^2+1/4)\widetilde Y=0,\qquad
 \mathfrak D=\partial_\theta-Q\partial_w-\bar Q\partial_{\bar w},
               \quad Q=Z_\theta/Z_w .                            \tag{PC5}
$$
Indeed the transverse Laplacian transforms conformally, and the angular derivative at fixed original physical $u,a$ uses exactly this inverse differential. This retains the three-dimensional metric, including mixed derivatives of a nonrotational wall.

Write $P_j=\Im w^j$. The order $j+1$ term is symmetric harmonic with zero real-axis trace, hence zero. At degree $j+2$ there is just a radial multiple of $P_j$:
$$
       -\frac{|w|^2 P_j}{4(j+1)}
                      \{p+(p''+p/4)/b^2\}.
$$
It solves the equation in that order, satisfies the still zero trace, and there is no homogeneous symmetric harmonic freedom with zero trace at this degree. Degree $j+3$ does not enter the order $j+4$ equation since the operator after $\Delta_w$ does not decrease transverse degrees. Only an order-$j+4$ real-axis trace $-j\mu p\,s^{j+4}$ can now cancel the evaluation of the leading term on the displaced wall. The free harmonic symmetric addition at that order has zero real-axis trace. We therefore compute the trace of one symmetric particular solution.

## 3. Calculation including the transverse change in the angular derivative

Write $\rho=b+L Z+\bar L\bar Z$, $L=(1-i)/(2\sqrt2)$. With $R_{11}$ a real coefficient, the expansions needed in (PC5) are
$$
\begin{split}
 Q &= C'w^2+Q_3 w^3+O_4,\qquad Q_3=D'-2CC',\\
 b^2|Z_w|^2\rho^{-2}
   &=1+A_1 w+\bar A_1\bar w+3i E(w^2-\bar w^2)
                            +R_{11}w\bar w+O_3,\quad A_1=2C-2L/b .
\end{split}                                                       \tag{PC6}
$$
For the pure $w^2$ coefficient use $3D-6CL/b+3L^2/b^2$. In $|Z_w|^2$ the corresponding coefficient is $3i d$. From the definitions,
$$
 Q_3+A_1 C'=iE',\qquad Q_3'+A_1 C''=i(E''+4(\alpha')^2),
                 \qquad (C')^2=-2i(\alpha')^2 .                   \tag{PC7}
$$
In particular differentiating the first equation without the extra product term would change the pencil.

Use $p w^j$ and take the imaginary part at the end, all physical operators being real. At transverse increment one, $\mathfrak D^2$ contributes $-j(2C'p'+C''p)w^{j+1}$. At increment two the coefficient of $w^{j+2}$ is
$$
             -j(2Q_3p'+Q_3'p)
                              +j(j+1)(C')^2p
$$
The last term follows by applying $-C'w^2\partial_w$ twice. The increment-one term also multiplies $A_1w+\bar A_1\bar w$ in (PC6). The part with $\bar A_1$ has real coefficient because $\bar A_1 C'$ and $\bar A_1 C''$ are real.

For the non-Laplace part of (PC5) in degree $j+2$, the only contributions that can have nonzero imaginary trace after the particular inversion are therefore
$$
          i\left(M_0-\frac{j}{b^2}M_1\right)w^{j+2}
                         -iM_0 w^j\bar w^2,
\quad
 \begin{cases}
 M_0=3d p+3E(p''+p/4)/b^2,\\
 M_1=2E'p'+(E''+2(j+3)(\alpha')^2)p.
 \end{cases}                                                     \tag{PC8}
$$
Here the degree-$j+2$ field itself contributes only a radial term with real coefficient. Use the inverse on monomials taking $w^l\bar w^k$ to $w^{l+1}\bar w^{k+1}/[4(l+1)(k+1)]$. This inverse commutes with the transverse mirror, as one verifies by exchanging exponents and the factors of $i$. Thus after the minus sign for the equation and taking imaginary part, the trace coefficient of our symmetric particular solution is
$$
        -\frac{M_0-j M_1/b^2}{4(j+3)}+\frac{M_0}{12(j+1)} .
$$
Adding $j\mu p$ and multiplying by $4b^2(j+1)(j+3)/j$ gives exactly (PC2).

## 4. Filtration of the actual two-dimensional phase space

For a plane-wave total, no nontrivial real linear combination of its two real components vanishes on an open subset of the own exterior, by continuation and its nonzero incident sinusoid on a ray at infinity. The two-dimensional real space of these combinations is denoted by $\mathcal P_{\rm real}$. No nonzero member has flat full jet at a single smooth wall point by the boundary nonflatness argument included below. In particular a member whose transverse jets vanish as functions through every order would be zero, by differentiation of those identities along the seam and the same nonflatness. Membership in the decreasing subspaces of $\mathcal P_{\rm real}$ whose orders are at least $j$ therefore eventually drops to zero. Indeed a nested sequence of subspaces of a finite-dimensional space with trivial intersection has this property. The quotient at an order where dimension drops injects by its leading coefficient into $\mathcal N_j$, by §§2–3. Summing the dimensions proves (PC3). This accounts for linear combinations whose first nontrivial order is strictly higher than that of either original quadrature. The same argument gives the following useful refinement: the vector space of all constant-phase combinations having mirror-symmetric jets has dimension at most the displayed sum, capped by two.

If the far fields are equal, the outgoing real and imaginary differences vanish in the unbounded common exterior. At each point of the circle that exterior contains the interior of a transverse cone. Smoothness to the wall gives equality of the full jets there by taking limits in the identical physical functions, with no continuation through the wall. This proves that (PC3) indeed tests the physical match.


For the special example in (PC11), $T$ denotes the real analytic angular-independent solution of the conjugated equation in that calculation, even in $x$, with the given values on $x=0$ and $T_x=0$ there. It exists near the seam by the analytic Cauchy theorem. Its leading term is $\sqrt b\,au$. For the trace sheet $h_0$ put $a=u^2 z$ and divide by $u^3$. At $u=0$ the resulting function has derivative $\sqrt b$ in $z$, so there is an analytic root $z(u)$ and $h_0=u^2 z(u)$. In the expansion the particular term at degree four is $-\sqrt b\,\nu_0(t^4-x^4)/24$, by the equation, and degree three is zero. The definition of the following local example is self-contained.

# Removing the fifth-order obstruction in the true critical-budget problem

## 1. Vanishing principal coefficient

Use the Cauchy data
$$
  T(0,t)/\sqrt b=t^2/2+(d_0-\nu_0/24)t^4,\qquad
           d_0=1/(4b^2),\quad \nu_0=1+1/(4b^2).                  \tag{PC11}
$$
This $d_0$ is a coefficient, not transverse distance. The added fourth-order harmonic term is proportional to $\Re(t+ix)^4$, which at $x=t=u/\sqrt2$ is $-u^4$. Thus $\alpha=0,\ d=d_0,\ E=0$. For the analytic root sheet of $T$ the already proved necessity for its symmetric nonzero jet $j=2$ gives $\mu=d_0/30$. The comparison is only local. The computation also applies to any smooth graph agreeing with this sheet through degree five.

On **every** such graph, with arbitrary higher coefficients, the formal transverse solution space of the conjugated equation with full mirror symmetry and zero Dirichlet trace is freely parametrized by its arbitrary smooth angular function $p_2(\theta)$. This is a statement about formal jets with smooth coefficients. Indeed at $j=2$ (PC2) vanishes identically and at all subsequent resonant orders the same operator is multiplication by
$$
              2 b^2 d_0(\lambda_j/15-1)>0,\qquad j=6,10,\ldots.
                                                                    \tag{PC12}
$$
For clarity, solve the equation in transverse homogeneous terms. Invert the Laplacian on monomials as in §3 of the periodic calculation, obtaining a symmetric particular part from the previous terms. The symmetric harmonic freedom is one real coefficient function at each degree. Its evaluation on the real axis at leading order is onto except at degrees $2\bmod4$, when the harmonic is the multiple of $P_j$ and its trace is zero. For instance the symmetric harmonic with angular origin on the diagonal is $\Re(e^{-i j\pi/4}w^j)$ and has trace coefficient $\cos(j\pi/4)$. The constant and linear degrees vanish. At each resonance retain a free harmonic coefficient, and solve the next three ordinary trace equations. At the next resonance $j+4$, the change in its compatibility when varying the saved coefficient at $j$ is exactly the nonzero scalar multiple of (PC2) calculated in (PC5)–(PC8), by taking differences. For $j=2$ there is no inhomogeneous remainder, since the whole problem is linear and starts there. Thereafter (PC12) determines the saved coefficient uniquely. This induction proves the statement, including the case $p_2=0$. In particular any finite number of output coefficients is a smooth differential expression of finite order in the graph and $p_2$.


## The wave formula used in normal continuation

For a Helmholtz solution $G$ at a real center $X$ and an orthonormal frame $e,e_1,e_2$, write $Q=\omega_1 e_1+\omega_2 e_2$. The analytic continuation to $X+iqe$ is given by
$$
  \operatorname{avg}_{S^2}e^{q\omega_3}\big[
   (1+q\omega_3)G(X+qQ)+q(Q+i e)\cdot\nabla G(X+qQ)\big] .\tag{LV5}
$$
Here all real disks through radius $|q|$ must stay in the fluid. Indeed in the two tangential variables with one extra variable $v$, use the three-dimensional spherical mean on the initial data $e^vG$, $ie^v\partial_eG$. Differentiating the product of $q$ and the first mean and adding $q$ times the second gives the displayed expression. Directly its Taylor expansion is the desired one: the spherical mean in three dimensions of analytic data $g$ has coefficients $\Delta^m g/(2m+1)!$ at $q^{2m}$ by averaging the homogeneous expansion, as is also seen by testing exponentials. The tangential Laplacian plus $\partial_v^2$ here acts as $-\partial_e^2$. This proves the Cauchy–Riemann equations near $q=0$ with respect to the normal center coordinate and $q$. Real analyticity extends these equations as far as the real disks stay in the fluid. Apply the same formula to any derivative. This justifies (LV5) locally without assuming analytic extension of the physical wall.


**normal-continuation**

# What still fails after changing the receiver and removing the plate test

## 1. The exposed wall as a holomorphic function of the normal coordinate

We return to the exact physical comparison. Suppose, hypothetically, there is a true mirror match at the circular seam geometry, and at every point of the circle the quadratic transverse leading term of the full physical field is $P(\theta)au$, with $|P|\ge p_*>0$. The real component of $P$ need not have fixed sign.  Then the exposed graph $a=H(u,\theta)$, $u>0$, is the real restriction of
$$
      H(u,\theta)=u^2 Z(u,\theta),\qquad
        Z(\,\cdot\,,\theta)\ \text{bounded holomorphic on}\
                       \Re u>D|u|^2 .                           \tag{NC1}
$$
Here $D$ can be chosen uniformly on the circle. The domain is a disk internally tangent at zero to the imaginary axis. This is a **necessary** condition for full matching. It has exponent one, because the reflected exposed arm approaches the true wall in its normal direction. It is distinct from the critical exponent two at the positive diagonal of the common fluid. In deriving it the complex field is used after physical equality, not as a replacement for real observations before equality.

Indeed the reflected field $U_A\circ M$ solves Helmholtz on $u>H(a,\theta)$ near the circle. It vanishes on the positive arm of the actual graph by continuity from the unbounded common fluid, since this arm is in the open reflected fluid except at its end. The assumption about accessibility of the diagonal suffices: for each small $u>0$ increase $a$ from $H(u,\theta)$ to $u$ in the local band, always remaining in $u>H(a,\theta)$. Freeze $\theta$ and use the physical **linear** coordinates of that meridian based at its seam point. The reflected fluid has inward normal $e_u$. Its local defining graph over the full two-dimensional tangent plane is $O(|y|^2)$ where $y$ has the two tangential coordinates.

For any fixed large $C$ and $D$ sufficiently large, the reflected field $Y$ has a holomorphic continuation to
$$
       \Re u>D|u|^2,\qquad |a|<C |u|^2
$$
in these two variables, with uniformly bounded derivatives through any one fixed order selected in advance. We supply details since the full disk in (NC1) is important. First continue in the normal coordinate alone. Write $u=p+iq$. The two tangential variables are in a disk of radius $|q|$ about the seam meridian center when using the wave formula (LV5) in the $e_u$ direction. The distance to the true reflected wall of every such evaluation point is at least $c(p-C_0 q^2)$. On the indicated region this is comparable to $p$ for large enough $D$. The same construction permits real tangential center shifts of size a sufficiently small multiple of $p$ and the same clearance. The wave formula for any fixed derivative uses only bounded derivatives one order higher, since the true solution is smooth up to its own wall. As in (LV5) it is holomorphic in the normal coordinate. At points of clearance $c p$ each such derivative and the next one have extensions in the tangential coordinates to radius $c' p$ with uniform bounds. This follows by lifting the derivative times an exponential in one extra variable to a harmonic function and expanding the ball Poisson kernel on a fixed smaller complex ball after scaling. Thus integrate the wave formula also at complex tangential shifts of size $c''p$. The extension is holomorphic there, and the Cauchy–Riemann equations in $u$ persist by uniqueness from the real tangential shifts locally. Differentiating the continued field agrees with continuing the differentiated fields by the same uniqueness and the wave formula, first around real $u$ and then on the connected disk with its small fibers. This proves the assertion since $C|u|^2\le Cp/D$.

On a parabolic path $(s u,s^2 u^2 z)$, $0<s\le1$ and $|z|<C$, these derivatives tend to their genuine wall values at zero. Indeed the evaluation points converge, the imaginary tangential shift is a bounded fraction of the clearance and the shift error tends to zero by the next derivative bound. In the wave formula all terms with the explicit imaginary factor tend to zero. Integrate Taylor's formula on that path through degree three with the next derivative bounds. Uniformly for $|z|\le C/2$,
$$
           u^{-3} Y(u,u^2 z;\theta)=P(\theta)z+B(\theta)+O(|u|),
                                                                    \tag{NC2}
$$
where $B$ is the pure normal cubic coefficient. Choose $C/2>2+\sup|B/P|$ and large enough to include the bounded real wall quotient uniformly. Increase $D$ further. Rouché's theorem on that circle in $z$ gives a unique simple root. It depends holomorphically on $u$ and continuously on real $\theta$, by the implicit function theorem or the contour integral. For small real $u>0$ the actual wall is that root. This proves (NC1).

Consequences include the following.

* Any two such exposed profiles (even for different matched materials) at chosen angles, or one and an analytic comparison graph with the same zero tangent, must agree as germs if their difference has positive real zeros $u_j\to0$ of orders $m_j$ with $\sum m_j u_j=\infty$. Indeed use the half-plane $w=1/u-D$ and divide by $u^2$. The images of the zeros have Blaschke costs comparable to $u_j$. The same argument applies to any Fourier coefficient of the graph difference with an angular reference having a uniform extension, by integration.
* With the same hypotheses, if along a positive real interval tending to zero the absolute difference is $O(\exp[-c/(u\log(1/u))])$, this alone does **not** force identical germs by bounded half-plane holomorphy. The bounded function $\exp(-1/u)$ satisfies such a bound. A sufficient rate is $\exp[-\omega(u)/u]$ with $\omega(u)\to+\infty$, as proved next. In particular a difference bounded by a critical flat remainder for (10) in the positive transverse direction suffices.

For the last assertion let $g(w)$ be the bounded transformed difference divided by a constant to have norm at most one. Then $-\log|g|$ on $[R,2R]$ is bounded below by $A_R R$ with $A_R\to\infty$. A fixed positive multiple of
$$
         v_R(w)=\int_1^2\log\left|\frac{w+Rs}{w-Rs}\right|ds
$$
is at most one on that slit, by scaling and the integrable logarithmic singularity. It is harmonic on the slit right half-plane, vanishes on the imaginary axis and at infinity, and is bounded with continuous boundary values. By the minimum principle $-\log|g|\ge c A_R R v_R$ off the slit. For fixed $w$ with positive real part one has $v_R(w)\sim (2\log 2)\Re w/R$ as $R\to\infty$. Thus $g$ is identically zero. A flat estimate of the form (10) at exponent two gives at least $\exp[-c/(u^2\log(1/u))]$ by taking the Taylor order to be the integer part of a sufficiently small multiple of $1/(u^2\log(1/u))$ and using $N!\le N^N$. This application requires agreement of the actual Taylor coefficients.

## 2. Removing the artificial retreat and the fixed sides

Retain the actual full-circle seam, leading **real** coefficient one, and the analytic comparison $h_0$ of (PC11). The chamber spectrum, distant plates, control operators and auxiliary extension are all unnecessary. If a mirror match existed, the following possibilities would all be excluded:

1. The actual graph equals $h_0$ on the positive side on any open meridian interval common to the whole circle within a sufficiently small geometric chart where $|H(u,\theta)|,|h_0(u)|<|u|/8$ off zero and the analytic reference is defined.
2. At every longitude the two graphs have a common set, or individual sets, of positive radial coincidences as in the first consequence after (NC2), with divergent $\sum m_j u_j$.
3. Uniformly in angle the graph differs from $h_0$ by at most $\exp[-\omega(u)/u]$ for all small $u>0$, $\omega(u)\to+\infty$.

In item 1 the interval need not belong to the very small disk obtained from (NC2). The real analytic restriction of the **reflected physical field** to $(u,h_0(u),\theta)$ for $u>0$ in the indicated chart vanishes on the interval by physical matching. This curve lies inside the reflected fluid for the full positive chart by the small graph bounds. Analytic continuation gives the same vanishing down to zero. The local uniqueness of the root in (NC2) identifies the actual graph on a smaller whole positive side. Items 2 and 3 give this same conclusion by (NC1). In every case the actual graph equals $h_0$ for all sufficiently small $u>0$ at every angle, with a common interval.

If the match holds, all the real mirror jets agree. The actual conjugated real jet has leading $\sqrt b\,au$, and on the common graph jet it must be exactly the jet of $T$ by the uniqueness in (PC12). The real solution $Z=\Re U_A-T/\sqrt\rho$ in the positive wedge between the exposed graph and its reflection is flat at the edge, smooth up to both walls there and has zero Dirichlet trace on both. On the second wall this uses equality, and for the comparison it uses actual local evenness. We verify that this forces $Z=0$ there.

Use $s,t'$ for first-quadrant coordinates in the transverse plane, with actual signed pair $(u,a)$. Seek
$$
                   (u,a)=(s,t')+D(s,t').
$$
On $t'=0$ prescribe $D=(0,h_0(s))$ and $\partial_{t'}D=(-h_0'(s),0)$, and interchange coordinates for the data on $s=0$. At nonzero radius $r$ take the cubic Hermite interpolant of the two endpoint values and **angular** derivatives in the polar angle on $[0,\pi/2]$ componentwise. The angular derivatives are $r$ times the prescribed $t'$ derivative at the first endpoint and $-r$ times the prescribed $s$ derivative at the second. All data are $O(r^2)$ with radial derivatives $O(r)$ and second radial derivatives bounded. Hence the map is identity plus a $C^{1,1}$ perturbation with derivative $O(r)$, and a diffeomorphism on a small quadrant. Its coordinate tangent vectors are orthogonal on each positive axis by construction. In the three-dimensional tube the angular coordinate of longitude and in the harmonic lift the extra coordinate remain orthogonal to these two.

Lift $Z$ to $e^v Z$ and use the chart in the real divergence equation. At each axis the mixed normal-tangential block is zero. Extend oddly in the dependent variable and by the reflected matrices at the two faces, that is, conjugate the reflected coefficients by the diagonal matrices reversing the relevant coordinate. Each extended matrix is uniformly elliptic and Lipschitz by vanishing of the mixed entries at the corresponding face. Fluxes agree and one has the weak equation across both faces, including the edge, by integration over sectors with bounded gradients. Rescale the longitude coordinate by $b$ locally so the coefficient at the vertex is identity. The frequency calculation under **Boundary nonflatness** applies. The solution is $C^1$ and piecewise regular with matching flux, and a cutoff tube of radius shrinking to zero at the common edge produces no boundary term by boundedness. Flatness gives zero locally.

Consequently $\Re U_A$ is rotational about the $x$ axis on an open subset of its own fluid. The angular generator commutes with Helmholtz. Continuation gives rotational independence locally throughout the connected exterior. On a large circle in $x=0$, compare $z=0$ and $z=\pi$ with positive $y$. The values are $1+O(1/\rho)$ and $-1+O(1/\rho)$ by the specified incident and radiation condition. This contradiction proves all three exclusions. It still applies when no such interval is kept but the weaker coincidence or superexponential condition holds. There is no exclusion of a general unknown asymmetric smooth graph.

**normal-modes**

# A mode must have two transverse orders in a true exposed rotational collar

## 1. A flight to infinity through whole circles

Here is a stronger restriction addressing positive-arm collars without assumptions on the real leading coefficient, the chamber level or any of the calibration operators. Suppose the complete circular wall is as for (PC1), and for $0<u<r_*$ the graph $a=H(u,\theta)$ is independent of $\theta$. It need not have a convergent Taylor series at zero. On the negative side no rotational assumption is made. Impose the explicit **accessibility condition** that the small positive diagonal is connected to the outer region by a path of full circles in $G_A$. More precisely use the open set
$$
     \mathcal M=\{(x,\rho):\rho>0,\
                (x,\rho\sin\theta,\rho\cos\theta)\in G_A
                        \text{ for every }\theta\}.
$$
The component containing $x=0,\rho=b+t$, $0<t\ll1$, must meet $x^2+\rho^2>R^2$, with $B_R$ enclosing the solid. We still require the diagonal in $E$ for the initial comparison. An exterior mirror plane free for every $\rho>b$ suffices. The condition on $\mathcal M$ concerns just one solid, not continuation through a hidden common component.

A physical match in this situation requires
$$
        \mu=0,\qquad d=0,\qquad E=0,\qquad
                       \alpha=-1/(4\sqrt2\,b).                   \tag{NM1}
$$
In particular the local construction using (PC11) cannot yield equality if it retains **any** rotational positive germ, even one with different higher real coefficients, and the corridor. Here only its first wall coefficients are used. The restriction is on a strip with no corresponding requirement away from the strip and no restriction on material topology.

Fix $n\ge0$. Project $U_A$ in the polar angle onto the cosine harmonic of order $n$ in this open component, including the constant for $n=0$. Equivalently use the rotational projection onto signed orders $\pm n$ followed by the even projection in $y$. The result is a genuine local solution of the three-dimensional equation. Explicitly the field is $Y_n(x,\rho)\cos(n\theta)$ with scalar equation
$$
    (\partial_x^2+\partial_\rho^2+\rho^{-1}\partial_\rho
                                  +1-n^2/\rho^2)Y_n=0 .
$$
It is analytic there. On the exterior of the large ball its incident is the same projection of $e^{iz}$, namely $c_n i^n J_n(\rho)\cos(n\theta)$, where $c_0=1$ and $c_n=2$ otherwise. This follows by integrating the exponential Taylor series in the angle, or by defining the regular Bessel solution via this integral. In particular the coefficient after removal of $i^n$ is real and not identically zero, by its first nonzero Taylor term. The scattered projection is outgoing in the whole exterior of that ball including the axis, by integration of rotations and reflection of the original scattered field. It is uniformly $O(1/|X|)$ there.

**Both real coordinates of $Y_n$ are independent over the reals.** Suppose a constant unit multiple had zero real part in the local positive wedge. By continuation this relation holds in the whole component, hence in the far exterior. Let $x$ tend to infinity at fixed $\rho$ with $J_n(\rho)\ne0$. The real part of the rotated incident coefficient must vanish, since the scattered component tends to zero. Then the corresponding outgoing projected scattered solution has constant phase, so it vanishes by flux and Rellich. Thus the projected total agrees with its incident everywhere in the component. But the genuine projection vanishes on the positive wall in the local wedge, by taking limits on complete circles. There $\rho=b+(u+H(u))/\sqrt2$ ranges over an interval. The regular nonzero incident coefficient cannot vanish there. This contradiction proves independence for **every** cosine order. It is essential that the incident be the specified plane. The step would fail for any mode absent from the incident or with an incident coefficient already zero on the entire exposed profile.

## 2. The angular arithmetic

In a match $Y_n$ is mirror symmetric in the positive wedge and vanishes on both faces. Each real combination has a smooth jet from within the wedge, obtained by angular integration of smooth one-sided jets at the seam. A nonzero combination cannot have all transverse jets zero, by the orthogonal boundary chart and quadrant continuation after (NC2), applied to this combination times $\cos(n\theta)$. The chart there works equally for the smooth positive germ: its endpoint data have the same bounds through two derivatives. Zero trace on both faces is all that is required in the reflection step.

Apply (PC5)–(PC8) to the projected wedge jets, which obey the same equation and boundary recursions. All coefficients in (PC1)–(PC2) are constant. At each allowed leading transverse order $j=2\bmod4$ the possible leading angular functions are multiples of $\cos(n\theta)$, a real space of dimension one. Thus the two independent phases must use at least two distinct orders (take a real combination to remove the first one). At both orders one must have
$$
        2 E n^2-2 b^2 d-E/2 +4 b^2\lambda_j\mu=0 .              \tag{NM2}
$$
Since $\lambda_j$ is strictly increasing, a single angular order already forces $\mu=0$. Taking $n=0,1$ then forces $E=d=0$ and the definition of $E$ gives (NM1). In particular one cannot discard the special case left in (NM1) just by arguing with fixed multiplicity or periodic nonresonance.

If the quadratic complex coefficient has a positive lower bound in modulus, the rotational-germ hypothesis can be obtained from the weaker test that $H(u,\theta)-H(u,0)$, for each fixed $\theta$, has positive zeros tending to zero of divergent multiplicity-weighted **first** powers, or the faster-than-$e^{-C/u}$ bound of §1 of **normal-continuation**. This is exactly (NC1) applied to the two graph functions, with a common disk. No rotational collar for the other side or for the entire solid follows from that test. This also gives examples of the range of exclusion with no exactly rotational exposed interval. Take a legal rotational crossing with $\alpha=0$ and free exterior mirror plane, perturb its graph by a small multiple of $e^{-1/u^2}\cos\theta$ on the positive side with a cutoff equal to one near zero, and preserve the opening and negative side. At a putative match with nonvanishing quadratic coefficient, (NC1) already precludes the perturbation. This last observation is conditional on that pressure hypothesis and is not a claim that an arbitrary plane scattering experiment has nonvanishing quadratic coefficient.

**cost21-parabola**

# The rotational compatibility at order j+8 and at every later resonance

## 1. The remaining jet is a paraboloid

Assume the hypotheses of **normal-modes**, with its flight to infinity through whole circles for the specified incident plane, and suppose there is a true mirror match. Keep only the following consequences proved there.

* The positive arm at the circle is a smooth surface of revolution with graph \(a=H(u)\). In the notation of (PC1) it satisfies \(E=d=\mu=0\), \(\alpha=-1/(4\sqrt2 b)\).
* For **each** angular order \(n\) there are two distinct transverse orders \(j=2\bmod4\) of nonzero smooth reflection-symmetric solution jets with zero wall trace in that order \(n\). This uses the true incident projections and independence of the two real components. The orders may depend on \(n\). Only \(n=1\) and arbitrarily large \(n\) are needed below.

Then the **entire** Taylor jet of the positive arm at the circle is that of
\[
                         \rho^2=b^2+2 b x .                        \tag{PA1}
\]
There is no use of the unknown negative arm beyond smoothness at the seam. In particular any finite-order deviation from this paraboloid, at arbitrarily high order, is impossible. The conclusion is a jet assertion and does not assert equality of a smooth graph to its Taylor series. We give a direct calculation of the next obstruction and prove an induction. At the end we verify that the remaining formal case really does accommodate every pair of leading orders in the local equations.

Use dimensionless parabolic coordinates \(W=s+i y\), where \(y\) is a transverse coordinate in this chapter. Set
\[
  \frac{u+ia}{\sqrt2 b}=Z_0(W)=W+\frac{1-i}{4}W^2,\quad
  \frac{\rho}{b}=(1+s)(1+y),\quad
  \frac{x}{b}=\frac{(1+s)^2-(1+y)^2}{2}.                          \tag{PA2}
\]
Reflection exchanges \(s,y\). The positive wall has \(y=F(s)=O(s^4)\) by the first two coefficients of (PC1) and (NM1). Indeed after rescaling, its parametrization to degree three agrees with \(Z_0\) on the real axis. The surface \(y=0\) is (PA1).

For the conjugated field \(Y=\sqrt\rho\,Y_n\), the separated equation in these coordinates is
\[
 (D_s+D_y)Y=0,\qquad D_z=\partial_z^2+V(z),\qquad
 V(z)=B(1+z)^2+K(1+z)^{-2},
 \qquad B=b^2,\qquad K=\tfrac14-n^2 .                              \tag{PA3}
\]
To check this, the conformal factor of (PA2) in physical lengths squared is \(b^2((1+s)^2+(1+y)^2)\). The conjugated potential before this multiplication is \(1+K/\rho^2\). Thus the full radial weight is retained. Write
\[
            v=V(0)=B+K,\qquad t=V'(0)=2(B-K),\qquad
                          w=[z^3]V(z)=-4K .
\]
All traces in the calculation are taken on **formal jets**. Taking a trace at \(y=0\) does not presume that any point outside the fluid is physically accessible.

## 2. A scalar polynomial for a resonance block

Suppose \(F=O(s^r)\) for \(r=4,8,12,\ldots\). For an allowed \(j\) set
\[
             L=j-1,\qquad Q=L+r,\qquad X=(L+4)(L+r+2).
\]
In particular \(L=1\bmod4\) and \(X>0\) increases strictly with \(j\). Normalize the individual jet so that
\[
      A(s)=Y_y(s,0)=s^L(1+A_1s+\cdots),\qquad H_*(s)=Y(s,0).
\]
This normalization is possible since the leading harmonic is a nonzero multiple of \(\Im(s+i y)^j\). Denote the coefficients of \(F\) at orders \(r,r+2,r+3,r+5\) by \(a_*,c_*,f_*,g_*\), respectively, and put \(\sigma=1\) for \(r=4\), zero otherwise. The two necessary trace conditions at degrees \(j+r\) and \(j+r+4\) are
\[
  [s^{r+1}]F=0,\qquad
  \begin{split}
     0=P_r(X)={}&(g_*+2\sigma a_*c_*)X(X-2r)\\
        &-\frac{r+2}{4}\{t c_*+2v(f_*+4\sigma a_*^2)\}X\\
        &+\frac{r a_*}{8}\{(r-2)(tv+w)-wX\}.
  \end{split}                                                       \tag{PA4}
\]
For \(r=4\) the second equation is precisely the requested \(j+8\) compatibility. It includes the feedback of the lower nonzero wall displacement through \(A\). The free leading coefficient of the next homogeneous resonance makes no appearance.

Here is the derivation. Put \(D=D_s\), \(T=D-v\). The symmetry of \(Y\), the equation and commutation of operators in different variables give
\[
 \begin{split}
    D^\ell H_*(0)&=0,\qquad \partial_sD^\ell A(0)=0
                                   &&(\ell\ \text{odd}),\\
    T^\ell A(0)&=(-1)^\ell\partial_s(T+2v)^\ell H_*(0)
                                   &&(\ell\ge0).
 \end{split}                                                       \tag{PA5}
\]
In the first line the second identity uses the symmetric pair of first derivatives, one in each variable, applied **after** the separated powers. For the second line apply \(\partial_y\) after \(T_s^\ell\), replace \(T_s^\ell Y\) by \((-D_y-v)^\ell Y\) and interchange \(s,y\). This order of operations avoids commuting a derivative through a variable potential.

The zero trace on the actual wall implies
\[
      H_*=-F A+O(s^{Q+6}).                                         \tag{PA6}
\]
Initially \(H_*=O(s^Q)\) from its Taylor expansion in \(y\) and the field order \(j\). Then \(Y_{yy}(s,0)=-D_s H_*-vH_*=O(s^{Q-2})\). The second Taylor term on the displaced wall is therefore \(O(s^{L+3r-2})\), as are all subsequent terms by the field order. Since \(r\ge4\) this suffices, including \(r=4\).

For use in (PA5) record the following coefficient rule. If \(G=\sum g_i s^i\) and \(p\) is positive even, then
\[
 \frac{T^{p/2}G(0)}{p!}
       =g_p+\frac{t}{4(p-1)}g_{p-3}
             +\frac{w(p-2)}{8(p-1)(p-3)}g_{p-5}
             +\text{terms using }g_{p-4}\text{ or }g_{\le p-6}.   \tag{PA7}
\]
Negative subscripts give zero. Indeed changing one \(\partial_s^2\) to a term \(s^k\) of the potential reduces the derivative order by \(k+2\ge3\). For the two displayed corrections use one such insertion, with \(2i\) derivatives on its left. The sums of \((2i)_{\underline 1}\) and \((2i)_{\underline 3}\) for \(0\le i<p/2\), with falling factorials, are \(p(p-2)/4\) and \(p(p-4)(p-2)^2/8\). Multiplication by \((p-3)!/p!\) and \((p-5)!/p!\) gives the stated factors.

Now \(A_1=0\) by the second line of (PA5) at \(2\ell=L+1\). The first line at \(2\ell=Q+1\) therefore forces \([s^{r+1}]F=0\) by (PA6). Put \(x_*=L+2,\ q_*=Q+2=x_*+r\), and
\[
               R(z)=\frac{z+1}{8z(z+2)} .
\]
The first line of (PA5) on \(A\) at \(2\ell=L+1\) uses just the top derivative and one constant \(v\), since all other orders are below \(L\). It gives \(A_2=-v/(2x_*)\). The second line at \(2\ell=L+3,L+5\) gives
\[
 \begin{split}
  A_3&=-\frac{t}{4x_*}-\sigma(L+4)a_*,\\
  A_5&=-\frac{t A_2}{4(x_*+2)}-wR(x_*)
           +\sigma\big\{(L+6)(c_*+a_*A_2)+v a_*\big\}.            \tag{PA8}
 \end{split}
\]
Indeed use (PA7) on the left. On the right the highest derivative possible is \(L+4\) or \(L+6\), so \(r=4\) is the only feedback case. For the first one only \((L+4)![s^{L+4}]H_*\) enters, with sign plus. For the second take minus the sum of \((L+6)![s^{L+6}]H_*\) and \(2v((L+5)/2)(L+4)![s^{L+4}]H_*\), and divide by \((L+5)!\). This proves both formulas.

Finally write \(b_i=[s^{Q+i}]FA\). Then
\[
 \begin{split}
 b_0&=a_*,\qquad b_1=0,\qquad b_2=c_*+a_*A_2,\\
 b_3&=f_*+a_*A_3,\qquad b_5=g_*+f_* A_2+c_* A_3+a_* A_5.
 \end{split}
\]
The first equation of (PA5) at \(2\ell=Q+5\), using (PA7) on \(T^\ell+\ell vT^{\ell-1}\), now reads
\[
       b_5+\frac{t b_2}{4(q_*+2)}+wR(q_*)b_0
            +\frac{v}{2(q_*+2)}
                  \left(b_3+\frac{t b_0}{4q_*}\right)=0.          \tag{PA9}
\]
All other powers of \(T\) use degrees at most \(Q+1\) and give zero. Substitution of (PA8) with \(\sigma=0\) and multiplication by \(x_*(x_*+2)q_*(q_*+2)=X(X-2r)\) gives (PA4) without its \(\sigma\) terms. When \(r=4\), the additional terms in (PA9) combine to
\[
                 2a_*c_*-\frac{12v a_*^2}{x_*(x_*+6)} .
\]
After multiplication these are exactly the two indicated changes of coefficients. Neither \([s^{r+4}]F\) nor \(A_4\) enters, since both possible multipliers at the next degree vanish. This proves the scalar formula.

## 3. Signs, all-order induction and the remaining local freedom

For each fixed \(n\), (PA4) must hold at **two distinct positive** values of \(X\). If its quadratic coefficient is nonzero, the product of these roots is
\[
    \frac{r(r-2)a_*}{8(g_*+2\sigma a_*c_*)}(tv+w),
        \qquad tv+w=2(B^2-K^2-2K).
\]
If \(a_*=0\) this product is zero. Otherwise it changes sign between \(n=1\), where \(K=-3/4\), and sufficiently large \(n\). Both cases are impossible. Hence \(g_*+2\sigma a_*c_*=0\). The polynomial is now at most linear and has to vanish identically at every \(n\) used. Its constant term at \(n=1\) forces \(a_*=0\), then \(g_*=0\). The linear coefficient gives
\[
                      (B-K)c_*+(B+K)f_*=0 .
\]
Two different \(K\) and \(B>0\) give \(c_*=f_*=0\). Together with \([s^{r+1}]F=0\) we have proved \(F=O(s^{r+4})\). Starting at \(r=4\) gives flatness of \(F\), hence agreement of the original graph jet with (PA1). The proof allows different pairs of orders at every angular frequency and size \(b\).

In fact formal compatibility alone stops here. On the exactly parabolic wall the separated equation gives analytic examples of **every** allowed order for each fixed \(n\). Solve
\[
 D_z g_\lambda=\lambda g_\lambda,\qquad
                    g_\lambda(0)=0,\quad g_\lambda'(0)=1 .
\]
For \(m\ge0\) take the coefficient of \(\lambda^{2m}\) in \(g_\lambda(s)g_{-\lambda}(y)\). This is symmetric, solves (PA3), and is zero on both coordinate axes. The coefficient of \(\lambda^i\) in \(g_\lambda(z)\) starts with \(z^{2i+1}/(2i+1)!\), by the differential equation. Hence the chosen product coefficient starts with \(\Im(s+i y)^{4m+2}/(4m+2)!\). The same jets work formally on any flat perturbation. These are local solutions only. They have no asserted relation to the actual outgoing field. In particular a smooth deviation flat at the seam is not ruled out by the recurrence, and a match cannot be inferred from the surviving jets.

## 4. Direct expression in the extended (PC1) coordinates

For direct comparison take the dimensionless physical complex coordinate in (PA2) and extend the (PC1) straightening by writing the wall to order nine as
\[
    Z_0(\tau)+(1+i)a_4\tau^4+(1-i)c_6\tau^6+i f_7\tau^7
                        +(1+i)e_8\tau^8+i g_9\tau^9+O(\tau^{10})
\]
with a real parameter \(\tau\) on the wall and real coefficients. The terms through order eight are the values on the real axis of a holomorphic polynomial commuting with the mirror. The fifth-order term is set to zero as in (PC1) since \(\mu=0\). The terms at orders six, seven and eight match successively by their nonzero imaginary coefficients, reparametrizing by the real part. At order nine only the wall discrepancy is needed.

To change to (PA2) put \(\ell=(1-i)/2\), and denote the perturbation of \(Z_0(\tau)\) by \(D_*\). Then
\[
      W=\tau+\frac{D_*}{1+\ell\tau}
                   -\frac{\ell D_*^2}{2(1+\ell\tau)^3}
                   +O(\tau^{10}) .
\]
Taking \(s=\Re W\), \(F(s)=\Im W\) gives
\[
  a_*=a_4,\quad c_*=-a_4/2-c_6,\quad
  f_*=-4a_4^2+a_4/2+c_6+f_7,\quad
  g_*=a_4^2+2a_4c_6+g_9.
\]
Thus at \(j+8\), with \(X=(j+3)(j+5)\), the exact condition in these coordinates is
\[
    g_9 X(X-8)
       -X\{3 f_7(B+K)+(a_4+6c_6)K\}
                        +2a_4(B^2-K^2-2K)=0 .                    \tag{PA4a}
\]
This identity also follows by direct inversion of monomials in the conformal chart as in (PC8). A separate finite symbolic check is supplied in `cost21-j8.py`. The analytical proof of (PA4) and (PA4a) is independent of that check.


**normal-rigidity**

# Closing the parabolic case when the positive deviations are sufficiently small

## 1. Extension at an unknown leading order

Keep the visible orthogonal full circular seam with smooth graph of (PC1). Assume a hypothetical physical mirror match. Write $H_\theta(u)=H(u,\theta)$. In **every** nonempty open arc $I$ of the seam there is a smaller nonempty open arc $I'$ on which all $H_\theta/u^2$ extend as in (NC1), with common bounds and a common disk. There is no prescribed pressure or order hypothesis here.

To see this take a single real component of the total, say the real part. It is nonzero by the incident wave. Among transverse coefficients as functions on $I$ take the least degree $j$ with a coefficient not identically zero. If there were none, all angular derivatives would also vanish at every interior point, contrary to boundary nonflatness. The leading term in the unweighted field is $p(\theta)\Im (u+ia)^j$, by the same leading equation used above. This is also the leading term of the reflected real component $Y$, by the match. Restrict to an arc with compact closure in $I$ where $|p|\ge c>0$. Apply the normal continuation proof above, now using derivative bounds through $j+3$, available from smoothness on a uniform tube. Its Taylor calculation with $a=u^2 z$ gives
$$
       u^{-j-1}Y(u,u^2 z;\theta)
                 = j p(\theta) z+B_j(\theta)+O(|u|).
$$
Indeed all orders below $j$ vanish and the pure normal term of degree $j$ is zero. All terms of degree $j$ with two or more tangential factors cost at least two further powers. To use Taylor's formula one can integrate the derivative of each partial derivative on the parabolic path, or Taylor expand in its real parameter from zero with derivatives through $j+2$. For the latter the derivative of the first coordinate is $u$ and the two possible nonzero derivatives of the second coordinate have size $O(|u|^2)$, giving a remainder of order $j+2$. Rouché as in (NC2) gives the assertion.

## 2. From angular agreement on an arc to the entire collar

Assume there is a nonempty open arc $I$ such that for **every pair** of angles there, the difference $H_\theta-H_\varphi$ on the positive side either

* has positive zeros approaching zero with divergent sum of first powers weighted by orders, or
* is bounded in modulus for all sufficiently small $u>0$ by $\exp[-\omega(u)/u]$ with $\omega(u)\to\infty$.

The choices, including rates, may vary by pair. Identity on a positive germ counts. By §1 and the half-plane arguments of (NC1), the graph is independent of angle for $0<u<\delta$ on $I'$ with a common $\delta$. This conclusion also follows if we start with an exactly rotational germ on just an open arc.

In a match the reflected field vanishes on the whole positive graph and is analytic in the open tube $0<u<\delta,\ |a|<c_1u$ for a fixed small $c_1>0$, with all graph points in that tube. It solves the equation in the reflected fluid there. Fix $u$ and consider the real part $V(a,\theta)$ of that reflected field as a function of these last two real variables. Except for $u$ in a set with empty interior this is not identically zero, since otherwise an open subset of the reflected fluid would have vanishing real total. At this $u$, let $a_0$ be the common graph value on $I'$. Analyticity gives $V(a_0,\theta)=0$ for all $\theta$. Write
$$
              V=(a-a_0)^m V_0,\qquad V_0(a_0,\cdot)\not\equiv0
$$
using the first non-identically-zero derivative on the angular circle. The quotient is analytic near that circle. If the smooth graph were to leave $a_0$, take a boundary point of the interior of the angular set where it is $a_0$. All derivatives there of the graph difference vanish. There are also approaching open intervals of disagreement, on which $V_0(H(u,\theta),\theta)=0$. All derivatives of this smooth composition vanish at the boundary point by continuity. Thus the analytic function $V_0(a_0,\cdot)$ is flat there, a contradiction. The circle is connected, so the graph is constant at that $u$. Continuity fills in exceptional $u$. No smooth-branch choice at a singular analytic zero was assumed.

If the whole-circle accessibility in **normal-modes** holds, (NM1) and then (PA1) apply. Thus a match under the arc hypothesis already requires the complete transverse Taylor series of **every** meridian to be that of the same paraboloid.

## 3. Boundedness, another contact, or a necessary flat defect

In addition suppose there is **no further wall meeting in $x>0$**, and retain accessibility. Write $H_{\rm par}$ for the analytic graph of (PA1) at the seam. Under the arc hypothesis, a match requires the common positive profile to differ from $H_{\rm par}$ by a nontrivial **flat** function. Its positive zeros have finite sum of first powers with multiplicity, after possibly shrinking the interval. Nor can the difference be bounded for all sufficiently small $u>0$ by $\exp[-\omega(u)/u]$ with $\omega(u)\to\infty$.

Indeed the zero or fast-decay tests would imply equality on a positive germ by §1 and (NC1). We show why even an exact open parabolic germ is impossible. Let $\mathcal S$ be the connected analytic surface $\rho^2=b^2+2bx,\ x>0$. Consider its relatively open set of local coincidence with $\partial A$ on which the points belong to $G_{MA}$ and the local fluid side of $A$ is in the unbounded common component. It is nonempty by the germ and local opening. At a limit point on $\mathcal S$ the wall $\partial A$ still passes through, and the point belongs to $G_{MA}$ by the no-meeting assumption and the approach from that fluid. A sufficiently small neighborhood in $G_{MA}$ is split by the smooth wall, with the own fluid side connected and hence still in the unbounded common component. The real part of $U_{MA}$ therefore vanishes on the local wall. It is real analytic and is not identically zero there as an ambient function. It also vanishes on the local analytic surface $\mathcal S$ by continuation from open coincidences. In local analytic coordinates flattening $\mathcal S$, the other smooth wall is a graph tangent to it with flat difference at the limit point. Factor out the largest common power of the normal coordinate as in §2, this time with two tangential variables. If open sets of graph disagreement approached the point, all derivatives of the analytic quotient restricted to the plane would vanish there, impossible. Thus the coincidence set in question is relatively closed. It would contain all of $\mathcal S$, contrary to boundedness.

One consequence is a physical exclusion requiring **only one angular patch of wall information**. On a nonempty open arc suppose all the graph Taylor coefficients in $u$ are independent of $\theta$ and at each of its angles the positive transverse Taylor errors are bounded, for every $N\ge1$, by
$$
          C^{N+1}[N!(\log(e+N))^N]^{1/2} u^N .                    \tag{PA10}
$$
The constant and interval may depend on the angle. Under the same global hypotheses far fields cannot agree. Indeed optimizing as after (NC2) first gives the pair condition of §2. Under equality the common Taylor coefficients must then be those of the analytic $H_{\rm par}$. Applying the estimate again against this comparison gives the impossible fast decay in §3. No pressure nondegeneracy, series convergence, assumed reflection jets, or second-phase ansatz is used in this exclusion. In fact the same reasoning works with any fixed exponent strictly less than one in place of $1/2$.

For the scope of this result, start with the smooth radial body $a_{\rm rad}=b\exp(v)$, $v$ the $x$ coordinate of the unit radial vector. Its mirror has strictly smaller radial extent for $v>0$, its only seam is the one in the theorem, and the exterior diagonal is free up to infinity. Locally $u$ increases with $v$, with positive derivative at zero, and changing the radial function in a small seam tube is equivalent to changing the smooth graph $H$ there. In this chart replace the graph near zero on both sides by
$$
               H_{\rm par}(u)+\varepsilon e^{-1/u^4}\cos\theta
$$
with the flat part zero at the origin and a smooth transition to the old graph outside. The change is small in $C^1$ for a narrow enough tube, since the two unperturbed graphs have matching first jets and the cutoff derivative is $O(1/\text{width})$. Thus radial projection is still a diffeomorphism (also directly by monotonicity of the radial angle for each meridian), and the linear strict crossing survives throughout the tube. There is still only one intersection, and the radial body and its exterior are connected with one embedded smooth boundary. Arbitrary sufficiently small smooth changes away from the seam preserving these conditions are allowed. Condition (PA10) follows from analyticity of the comparison and $\sup_{u>0}u^{-N}e^{-1/u^4}=(N/(4e))^{N/4}$. Such a wall need have no rotational positive germ and its entire formal symmetric recursion still admits the local separated jets in the preceding chapter, for every cosine order. This illustrates the difference from finite-jet obstructions and from requiring an analytic or rotational positive germ. It is not a claim of disjointness from all earlier physical exclusions. In particular the assertion here concerns only the specified arc and global hypotheses, not arbitrary mirror pairs or general CB.

**normal-defect**

# The remaining flat defect has one absolute exponential rate in logarithmic mean

The continuation in (NC1) yields a sharper quantitative test for the same positive graph problem. For a bounded holomorphic function $Z$ on $\Re u>D|u|^2$, not identically zero, there is a finite constant $\beta\ge0$ with
$$
       \lim_{r\downarrow0}\int_r^{2r}
             \left|\log|Z(u)|+\frac{\beta}{u}\right|\,du=0 .       \tag{ND1}
$$
The same holds with $u^\ell Z(u)$ for any fixed integer $\ell$, since the integral of $|\log u|$ tends to zero. In particular **the entire dyadic logarithmic loss** has a limit $\beta\log 2$ on the positive real axis. This is stronger than boundedness or an estimate along selected radii. Isolated zeros, of any allowed multiplicity, use the ordinary integrable logarithm.

Here is a proof. Compose with $u=1/(D+w)$ on the right half-plane, increasing $D$ to be positive, and normalize the resulting nonzero $f$ to have norm at most one. Let $z=a+ib'$ run over its zeros with multiplicity. By the disk Jensen formula after a Cayley map,
$\sum a/(1+|z|^2)<\infty$.
Remove their Blaschke product. In detail, in disk coordinates the factors for nonzero zeros $\zeta$ are
$(|\zeta|/\zeta)(\zeta-\xi)/(1-\bar\zeta\xi)$,
differing from one by at most $C_K(1-|\zeta|)$ on compact sets $K$ in the disk. Use $\xi$ for a zero at the origin. The product thus converges locally with exactly the specified zeros. Each finite quotient has norm at most one by the maximum principle on increasing disks, so the limiting analytic quotient has norm at most one and is zero-free. Consequently on the positive real axis
$$
       -\log|f(s)|=h(s)+
             \sum_z \log\left|\frac{s+\bar z}{s-z}\right|
$$
for a nonnegative harmonic $h$ on the right half-plane, including the zero case for $h$. For $s\to+\infty$, $h(s)/s\to\beta\ge0$. Indeed in disk coordinates $\xi=(s-1)/(s+1)$ a nonnegative harmonic function is a Poisson integral of a finite positive measure. This follows by taking a weakly converging subsequence of the measures given by its values on concentric circles times normalized arc measure, with total mass fixed by the center value. Divide the Poisson kernel by $s$ to get
$(1-\xi)^2/|\zeta-\xi|^2$ on the unit circle. For positive $\xi$ this is bounded by one and tends to the indicator of $\zeta=1$, proving the limit.

For $R\ge1$ the integral of one logarithmic factor over $[R,4R]$ divided by $R^2$ is at most $C a/(1+|z|^2)$ and tends to zero for each fixed zero. Indeed the factor is
$\tfrac12\log(1+4sa/|s-z|^2)$.
If $|z|>8R$ use separation and $\log(1+x)\le x$. For $|z|\le8R$ and $a\le R/2$ use $|s-z|\ge R/2$. In the remaining case use the integral bound $CR$ by rescaling, since the positive logarithmic singularity at $a/R$ is uniformly integrable and the numerator is at most $12R$ in the original ratio. Here $a/(1+|z|^2)\gtrsim1/R$. Summing and using dominated convergence proves a vanishing normalized integral for the entire sum. Now $s=1/u-D$ for $r\le u\le2r$ belongs to $[R,4R]$ with $R=1/(4r)$ for small $r$, and $|du/ds|\le R^{-2}$. The harmonic limit, the vanishing integral and the harmless normalizing constants prove (ND1).

In particular, under the global hypotheses of §3 of **Closing the parabolic case**, one must have (ND1) for $Z=H-H_{\rm par}$ on the positive side. This also applies to **any nonidentical pair** on the arc obtained in §1 there. Thus the pair criterion in §2 can be relaxed: it suffices that for every pair on the given open arc the difference is identically zero on a positive germ or violates (ND1) for every finite $\beta\ge0$. All subsequent parabolic conclusions then hold. For instance the common positive rotational profile
$$
        H_{\rm par}(u)+\varepsilon
            \exp[-(2+\tfrac12\sin\log(1/u))/u]
$$
with nonzero small real $\varepsilon$ and a cutoff away from zero is impossible under those global hypotheses. Its logarithmic integral has a nonconstant periodic term in $\log(1/r)$, from integrating the sine over a length $\log 2$. This profile can replace the positive perturbation in the radial construction, with no perturbation on the negative side and the same local paraboloid there. Its deviation is nowhere zero near $0^+$ and lies between two fixed exponential rates. It is flat by differentiation, but fails the faster-than-every-exponential coincidence test and does not satisfy (PA10). Thus neither the all-order jet restriction, the first-power coincidence sum, nor the uniform fast-decay exclusion detects it. On the other hand $u^2 e^{-\beta/u}$ for $\beta>0$ passes the holomorphic rate and flatness tests. These necessary restrictions do not amount to a construction of physical equality.

## A nonrotational, analytic-sided stress example

Here is a direct physical exclusion without assuming angular agreement on any subarc, a path of full circles, or a second contact condition in the proof. Write $\xi\in S^2,\ v=\xi_x$. For $h>0$ put
$$
 f(h)=\exp[-(2+\tfrac12\sin\log(1/h))/h].
$$
Set $f(0)=0$ and use the radial body of radius
$$
      R(\xi)=\frac{b}{1-v+c f(|v|)(1+\xi_z/2)},\qquad c=1/2,
              \qquad b=4 .                                        \tag{ND2}
$$
It is positive finite, smooth (the exponential is flat) and analytic on each open side including the poles. The radial order at $v>0$ is strict since only $-v$ changes under reflection. All legality and exterior connectivity conditions hold by radial parametrization, and the two radial graphs meet only on the visible orthogonal seam. The positive polar difference $b(e^2/c-1/(2+c e^{-2}))$ exceeds $\pi$. Neither side has a rotation patch about $x$. In fact rotation about another line on an open patch would also make its affine infinitesimal generator tangent everywhere on that connected analytic side. At the seam this tangency would hold to all orders for the common paraboloid, since the radial comparison $R_0=b/(1-v)$ is exactly (PA1) near the seam. By analyticity it would be tangent to the entire paraboloid. The only such rotational generators turn about $x$: insert a translation plus a skew matrix times position in the derivative of $\rho^2-2bx-b^2$ and substitute $x=(\rho^2-b^2)/(2b)$. The cubics kill rotations mixing $x$ and transverse variables, then the linear and constant terms kill translations. This contradicts the genuine angular variation on either side.

If a match held, §1 of **Closing the parabolic case** would give the half-plane extension on an open arc. At any one of its angles compare the actual graph with $H_{\rm par}$. The implicit conversion from $(v,R)$ to $(u,a)$ has, near $(0,b)$ at fixed angle, $u_v=b/\sqrt2,\ a_v=-b/\sqrt2,\ u_R=a_R=1/\sqrt2$ at the base point. Along $R_0$ the total derivative of $u$ is $\sqrt2 b$. At a common parameter $v>0$ the actual radius differs from $R_0$ by a nonzero factor bounded above and below in modulus times $f(v)$. The same comparison holds for $a-H_{\rm par}(u)$ by the mean value theorem in $R$, since its derivative tends to $1/\sqrt2$. As $v=u/(\sqrt2 b)+O(u^2)$, this yields
$$
  -\log |H(u,\theta)-H_{\rm par}(u)|
   =\frac{\sqrt2 b}{u}
     \left(2+\frac12\sin\log\frac{\sqrt2 b}{u}\right)+O(1).
$$
This contradicts (ND1). Thus (ND2) has unequal reflected far fields. The same proof works for all positive $b,c$, varying the sine amplitude in $(0,2)$, or replacing $1+\xi_z/2$ by any positive smooth mirror-even weight (the rotational and analytic observations are then not asserted). The example has all the formal parabolic jets and need not have any exact parabolic points of coincidence close to the seam on either open side. This is a range comparison with jet, exact rotational patch and rapid flatness tests. It does not claim the chamber spectrum or the other physical diagnostics are passed.


Use AGENTS.md to verify the above proof for the statement.