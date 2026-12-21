# One budget for all real mirror jets around a circle

Author supplement EB to **edge-dual-odd** and **ring-low**. We use the radial profiles of **sp11-budget** §3, with proofs of the profile estimates needed here. The only shape hypothesis in the transfer to a wall is the stated nondegenerate local root. Selection and physical realization of the homogeneous input are separate.

## 1. Data, normalization and the radial profile

Taylor order will be denoted by $m$, angular mode by $n$, and the upper index of a budget by $N\in\{2,3,\ldots\}\cup\{\infty\}$. For arbitrary positive finite numbers $B_m$ on $2\le m\le N$ put
$$
 \beta_m=\inf_{m\le l\le N} B_l,\qquad
 I_N=\sum_{j\ge1,\ 2^j\le N}\frac1{j\beta_{2^j}^2},
 \qquad b_m=\sqrt{I_N}\,\beta_m .                                  \tag{EB1}
$$
We assume $I_N<\infty$. The scalar $b_m$ is unrelated to the fixed circle radius $b$. By the first term $1\le b_m$ and $b_m$ is nondecreasing. With
$$
 \ell(t)=\log(e^e+t),\qquad y(t)=\log\ell(t),\qquad
 k(y)=\max(2,\lfloor\exp(\exp y)-e^e\rfloor)
$$
take $f(y)=b_{k(y)}^{-2}$ for $k(y)\le N$ and zero thereafter, extended constantly below $1$. It is nonincreasing with supremum at most one. On each interval $[y(2^j),y(2^{j+1}))$ it is bounded by $b_{2^j}^{-2}$ when that index is defined, and otherwise vanishes. The interval lengths are at most $C/j$, so $\int_1^\infty f\le C$ by (EB1).

Take $f_1=f$, with the following alternative for $N=\infty$. Since $f$ is nonincreasing and integrable, $vf(v)\to0$ by integration from $v/2$ to $v$. Choose $v_i\uparrow\infty$, $v_i\ge1$, with $v_i f(v_i)+\int_{v_i}^\infty f\le 2^{-i}$ for $i\ge1$, and set
$$
 f_1(y)=f(y)+\sum_{i\ge1} f(\max(y,v_i)).
$$
This increases the supremum and integral by at most one each, keeps monotonicity and gives $f_1(y)/f(y)\to\infty$ by counting the $v_i\le y$. Both choices below work with exactly the same uniform constants.

Define
$$
 \begin{split}
  g_0(y)&=f_1(y)+(1+\max(1,y))^{-2},\\
  g(y)&=\int_0^\infty e^{-v}g_0(y-v)\,dv,\qquad
  W(t)=\frac{g(y(t))}{\ell(t)},\\
  \Phi(T)&=T^2 W(T^2),\qquad w(d)=\exp(-A\Phi(1/d)),\quad A>0 .
 \end{split}                                                     \tag{EB2}
$$
Here $A$ can be fixed once, for instance $A=1$. The function $g$ is nonincreasing, at least $g_0$, locally absolutely continuous with $g'=g_0-g$ almost everywhere. Its supremum and integral on $[1,\infty)$ are uniformly bounded by integration in $v$ including the bounded constant extension. Thus
$$
 \begin{gathered}
  0\ge \frac{d\log W(t)}{d\log t}\ge-\frac2{\ell(t)},\qquad
  1\le\frac{W(t)}{W(q)}
        \le\left(\frac{\ell(q)}{\ell(t)}\right)^2\quad(0\le t\le q),\\
  \frac1{\ell(t)(1+y(t))^2}\le W(t)\le\frac{C}{\ell(t)},\qquad
  \int_1^\infty W(t)\,\frac{dt}{t}\le C.                          \tag{EB3}
 \end{gathered}
$$
For the ratio use $-1\le(\log g)'\le0$, and for the integral use $dy=dt/((e^e+t)\ell(t))$. In particular $\Phi$ is increasing, changes by bounded factors at fixed multiples of its argument, and $\Phi(T)/T$ increases beyond an absolute threshold. The floor in (EB3) gives $\Phi(T)/T\to\infty$ uniformly. We use the same $w$ for all angular modes and every derivative order.

## 2. Uniform estimate for the actual test space

Keep the true Dirichlet tube, coordinate conventions and modes of (ED1), (RG1), with opposite sign conventions on the two displayed operators. Take $K=C_0$ in the observed set $\mathcal H_r=\mathcal O_r$ of (RG2), (ED3). Use the norm $\|w v\|_{L^2(\mathcal H_r)}$. In (ED3) we may replace $E_r$ by
$$
  E_r(W)=1+\log(1/r)+A r^{-2}
            \left(W(r^{-2})+\int_{r^{-2}}^\infty W(t)\frac{dt}{t}\right)
     \le C\big(1+\log(1/r)+A r^{-2}\big).                         \tag{EB4}
$$
All constants in this replacement are uniform over (EB1). Indeed (ED4) still implies finiteness of the norm, by the uniform floor in (EB3). In (ED10) the weight term becomes at most $C A|\zeta|^{-2}W(|\zeta|^{-2})$, since moduli on the interior ball are between $|\zeta|/2$ and $2|\zeta|$. On the diameter after squaring, the corresponding singular majorant has integral on the positive half
$$
 C A\int_0^{s^2} W(1/t)\frac{dt}{t}
       = C A\int_{s^{-2}}^\infty W(q)\frac{dq}{q},
       \qquad s=r/2 .
$$
On the part $c_1r^2\le |t|\le s^2$ it is bounded by $C A r^{-2} W(r^{-2})$. These give exactly the two weight terms of (EB4) when estimating the Poisson integral in (ED13). The rest of that proof is unchanged.

For the five other tests in (RG3), the coefficients in (RG7) cost at most the additional uniform factor $\exp(C A r^{-2}W(r^{-2}))$ on the disk $B_-$ by (EB3), since $d\asymp r$ there. The contribution of those five tests to the weighted norm near zero is bounded by the polynomial losses of (RG5) times a common constant, by the floor of (EB3). Thus (RG4) remains valid with a common constant at any fixed sufficiently small $r\ll R$, with no change in its mode gain apart from a common reduction of the exponent. In particular the simultaneous real moment return $\mathfrak T_W$ of (RG8) satisfies
$$
  \|(\mathfrak T_W B)_n\|_{L^2(\mathcal H_r)}
       \le C e^{-c|n|R}\|B_n\|_{C^1(d=R)} .                       \tag{EB5}
$$
The test space to which Riesz representation is applied is defined separately for each weight. Its ambient $L^2$ space is common. Neither multiplication by a ratio of two weights nor equivalence of the completed test norms is needed.

## 3. One estimate for all moments

Set
$$
 L_m=\sqrt{m/W(m)},\qquad M_m=(m!)^{1/2}W(m)^{-m/2}
       \quad(m\ge1),\qquad M_0=1 .
$$
Here $L_m$ denotes a number, not the operator in (ED1). Uniformly for each fixed $\gamma>0$,
$$
 \sup_{T>0}T^m e^{-\gamma\Phi(T)}
       \le C_\gamma^{m+1} M_m\quad(m\ge0),\qquad
 M_m\le L_m^m\le e^{m/2}M_m\quad(m\ge1).                          \tag{EB6}
$$
The latter follows from elementary factorial bounds. The sequence $L_m$ increases and grows at most polynomially by (EB3). Thus $\ell(L_m^2)\le C\ell(m)$, so $W(L_m^2)\ge c W(m)$ by the ratio estimate, including the case $L_m^2<m$ by monotonicity. It follows that $\Phi(L_m)\ge cm$. For $v\ge1$, eventual monotonicity of $\Phi(T)/T$ gives $\Phi(vL_m)\ge c'vm$ with a common smaller constant covering the initial compact interval by (EB3) and $L_m\ge c>0$. Boundedness of $v\exp(-\gamma c'v)$ proves (EB6) for $T\ge L_m$, and $0<T<L_m$ is immediate. The case $m=0$ is direct.

## 4. Passage to the wall with uniform chart size

Use the actual observation side and the comparison of (RG10)–(RG15) in **ring-wall**. Replace $M_j$ in (RG12), (RG16) by $M_j$ of §3 and $Q_j$ in the polynomial proof by $L_j$ of §3. We spell out why the constants stay common.

The conjugated Dirichlet potential $\mathcal P_W X$ has source $w X$ on $\mathcal H_r\times S^1$ and zero elsewhere, with $X$ measured in the common unweighted $L^2$ norm via Plancherel. Denote a source point by $Y'$ and set $s=d(Y')$. The fixed margin between $a<-K s^2$ and $a\ge-(K/2)u^2$ gives physical distance at least $cs^2$ to every point in the smaller observation region, and distance at least $s$ to each seam point $P$. For each fixed derivative order $k$ the kernel has bound $C_k s^{-B_k}$ in the real region and on a complex ball of radius $c s$ about $P$, with $B_k$ finite and independent of the profile. This follows exactly from the local free kernel plus analytic correction after (RG8), taking the square root on its branch at the positive distance. The same statements hold in analytic local coordinates with common chart bounds. Consequently the kernel Taylor remainder through degrees $<m$, divided by the $m$th power of the distance from $P$, is at most $C_k^{m+1}s^{-B_k-m}$. For small distances this is Cauchy's estimate. For distance $\delta\ge cs/2$ the kernel value uses the real bound and each retained term uses $(C\delta/s)^j$, $j<m$, whose sum is bounded by $C'^{\,m+1}(\delta/s)^m$ in that range. Absorb $s^{-B_k}$ with half the weight by the uniform floor in (EB3) and use (EB6) for the other half. Cauchy–Schwarz over the fixed source volume proves (RG12) and its corresponding homogeneous coefficient bound for every $m$ with the new $M_m$, uniformly along the entire circle. All fixed smooth orders on smaller compact portions of the observation region have common bounds too. These estimates justify the differentiations in (RG8)–(RG9) by dominated convergence. An analytic input bounded on a larger tube obeys the same local estimates since $W$ is uniformly bounded above.

By (EB5) the response to the homogeneous input has common fixed-order bounds linear in the norm of that input. The smallness required in (RG13)–(RG15) can thus be chosen independently of (EB1). In (RG14) the divided function $D$ uses the weighted path $(\tau^2u^2 z,\tau u,\theta)$, $0\le\tau\le1$, and only a fixed finite number of derivatives. The error estimate through degrees $<m$ for the resulting equations follows from (RG12) by the same bounded-degree substitutions. In particular for $0\le i\le m$ one has $M_i\le C^{m+1}M_m$ by monotonicity and the common upper bound on $W$, so the discarded terms of total degree $\ge m$ have the required bound on the fixed small box.

For completeness the joint implicit step uses $D=0$ and the analytic tangent projection and height equations of **ring-wall** §2. In cylindrical graph coordinates one can simply use $D=0$ and height $u^2 z$. The origin Jacobian in the unknowns has uniformly bounded inverse by $D_z=\sqrt b$ and the independent tangent vectors. The polynomial truncation through degrees $<m$, $m\ge3$, has degree $i\ge2$ coefficient sums at most
$$
   C^{i+1} M_i\le C_1^{i+1} L_m^{\,i-2}
    \quad(2\le i<m)
$$
because $L_i\le L_m$ and $L_i^2$ is at most polynomial in $i$ uniformly. On complex balls of radius $c/L_m$ the nonlinear first derivatives are bounded by the sum of $i C_1^{i+1}c^{i-1}/L_m$, uniformly small for small $c$, using $L_m\ge c_0>0$. Inverting the constant linear part and using contraction gives a holomorphic solution for independent coordinates $|\xi|\le c'/L_m$, bounded by $C/L_m$. The true solution is $O(|\xi|)$ uniformly by the common low-order estimates, so lies in the contraction ball for these real inputs after decreasing $c'$. Its substitution error in the polynomial equations is at most $C^{m+1} M_m|\xi|^m$. The same bound, up to a fixed factor, applies to its distance from the holomorphic solution. They have identical Taylor polynomials through degree $m-1$. On the half-radius ball the Cauchy remainder of the holomorphic solution costs at most $C^{m+1} L_m^m|\xi|^m$. Outside this ball on the fixed real chart, the identical estimate follows by bounding the true solution and each retained coefficient using that same Cauchy radius. Apply (EB6), and use the common low-order bounds at the first two orders. Thus in either graph convention, writing $\mathcal G_P$ for the height and $T_{m-1}$ for Taylor truncation at $P$,
$$
 \sup_{P\ {\rm on\ circle}}
    |\mathcal G_P(\xi)-T_{m-1}\mathcal G_P(\xi)|
     \le C^{m+1}M_m|\xi|^m\qquad(0<|\xi|<d_*,\ m\ge1).           \tag{EB7}
$$
All constants, including $d_*>0$, are uniform under the common input bound. An orthogonal reflection preserves the estimate.

## 5. Running costs and a single normalization

Define $C_l^{\rm circ}$ as the least number at least two such that (EB7) holds simultaneously for $1\le m\le l$, with the right side replaced by
$$
    (C_l^{\rm circ})^{m+1}\,[m!\log^m(e+m)]^{1/2} |\xi|^m .
$$
We may impose both chart conventions simultaneously on a common disk. The purely transverse Taylor remainder at each $\theta$ is included by taking $\xi=(u,0)$ in the cylindrical convention. This also bounds the running cost in (TC10) of **sp16-transverse-cost** by choosing the actual transverse Taylor polynomial as an admissible approximant at all radii.

For all $l\ge2$, (EB7) gives
$$
 C_l^{\rm circ}\le C\left(1+g(y(l))^{-1/2}\right) .
$$
Indeed $W(m)^{-1}=\ell(m)/g(y(m))$, $\ell(m)/\log(e+m)$ is bounded and $g$ is nonincreasing. Hence for a single profile, used without changing the return at any later order,
$$
 \sup_{2\le l\le N}\frac{C_l^{\rm circ}}{B_l}
       \le C\sqrt{I_N}.                                           \tag{EB8}
$$
Here $g(y(l))\ge b_l^{-2}$, $b_l\ge1$ and $\beta_l\le B_l$. The physical field and graph must satisfy the common local assumptions in §4. No estimate on a global physical inverse follows from the local moment inequality alone. At $N=\infty$, the enlarged $f_1$ gives $b_l\to\infty$ and $g(y(l)) b_l^2\to\infty$, so $C_l^{\rm circ}=o(B_l)$. For either profile (EB3) gives $C_l^{\rm circ}\le C(1+\log\log(e^e+l))$, which on that same graph implies all the power-log bounds with $\lambda>1$, allowing the constants to depend on $\lambda$.

Conversely, whenever the independent hypotheses of (TC11) hold with common constants and a **uniformly positive** lower bound on the full reflected far-field discrepancy, these costs satisfy
$$
   \sup_{2\le l\le N} C_l^{\rm circ}/B_l\ \ge\ c\sqrt{I_N}.
$$
In fact the discrepancy bound makes the partial sums of $\sum_j (j(C_{2^j}^{\rm circ})^2)^{-1}$ bounded by (TC11), adding the first term separately. If the left side is $S<\infty$, monotonicity gives $C_l^{\rm circ}\le S\beta_l$ and hence $I_N\le C S^2$. This last assertion uses an actual physical lower bound and uniform continuation priors and is conditional on them. For a single fixed nonmatching material the same deduction uses its own constants.

## 6. Compactness for variable profiles

Here is a uniformity fact for coupling the local return. Fix once the geometry, $K,r,R$, and a larger radius $R_1>R$ inside the Dirichlet tube. Equip the real homogeneous inputs $\mathcal B$ on $d<R_1$ with the conjugated $L^2$ norm and view $\mathcal P_W\mathfrak T_W$ as a linear operator into $C^p$ on a smaller compact observation collar as in §4. At each fixed $p$ these operators form a relatively compact family in **operator norm**, even though the Riesz subspaces need not be identified for different profiles. The assertion includes restriction to the fixed auxiliary graph, and to other compact subsets separated from the source closure in the inner tube.

Indeed the restriction $B\mapsto B|_{d=R}$ including its ambient first derivatives is compact into the supremum norm by interior regularity on a larger collar. By (EB5) and Fourier coefficient bounds, the $\mathfrak T_W$ norm on the difference of two inputs is bounded uniformly by a constant times the distance of those restrictions in that norm. The potentials have uniform $C^{p+1}$ bounds on this unit input ball by §4. The restricted input unit ball is totally bounded, so for any tolerance we may take a finite input net in this restriction metric. At each of its points, potential values are precompact in $C^p$ by the uniform next derivative bound. A finite net argument gives total boundedness in operator norm. One may apply this simultaneously for all finite orders by a diagonal subsequence.

More explicitly, from any sequence one may also extract a subsequence of $g$ converging locally uniformly by the common Lipschitz and supremum bounds. Its limit has (EB3), including the integral bound by Fatou, and the same floor. The maps $\mathfrak T_W$ into the common ambient $L^2$ space have a weak operator convergent subsequence by boundedness and separability. Write $\mathfrak T_*$ for its limit and $w_*$ for the limit weight. For each fixed mode and finite test, $wY_D\to w_*Y_D$ in $L^2$ by (ED4) and the common floor. Thus (RG8) passes to the limit. The kernel against any fixed observation derivative, multiplied by the weight, also converges strongly in $L^2$ by the bounds in §4. The operator limit just obtained is therefore $\mathcal P_*\mathfrak T_*$ and retains the equation off the source, (RG9), (EB5) and all fixed-order bounds. Minimal norm of a limiting representative is neither required nor asserted. In particular one should not infer continuity of orthogonal projections onto the changing closed spans merely from pointwise convergence of the weights.

## 7. Using compactness with (RG17)–(RG22)

There is a convenient common-space form of the varying-profile equation. It avoids imposing any norm-continuity of the individual Riesz choices. Write $J=\mathcal P_W\mathfrak T_W$ and take an independent variable $B^0\in\mathcal B$ as in §6. In (RG17)–(RG21) substitute
$$
     \mathcal P X=J B^0,\qquad \mathcal P X'=J B,\qquad
     B^0-B=0\quad\text{in place of } X-X'=0,                      \tag{EB9}
$$
where $B$ is still the actual extension of (RG18). A zero of (EB9) gives the original zero with $X=\mathfrak T_W B$. Conversely any original zero gives one in (EB9) by taking $B^0=B$. No independent physical information is imposed. Only traces and local values on the closed real side and the indicated observation regions are required of the potentials.

The derivative properties transfer exactly. Denote all other variables, including any finite controls, by $y$. Write the derivatives of $B$ and of the remaining residuals after forming $X'$ in the original variables as $A_1 X+D_1y$ and $C_1 X+E_1 y$. The two linearizations are eliminations of the single system
$$
 (X,B^0,y)\longmapsto
   \big(X-\mathfrak T_W B^0,\ B^0-A_1 X-D_1 y,\ C_1 X+E_1 y\big).
$$
Eliminating the second variable leaves the original derivative plus an identity factor, up to bounded invertible triangular operations. Eliminating the first gives the derivative in (EB9) plus an identity factor. This preserves surjectivity, Fredholm properties and invertibility, including after adjoining the same finite columns. The same argument applies to a limit response in §6 using its bounded representative into the common ambient source space, when the original proof requires only the moment identities and bounds on that representative.

For clarity, the following is the uniform-selection implication of (EB9). Suppose each operator in the compact closure from §6 admits a finite control completion and regular local return with strict open margins by a proof using those identities and bounds. Suppose also that its realization for a fixed finite apparatus uses the smooth mixed responses and strict conditions of (RG17)–(RG22). Then only finitely many choices of the finite apparatus, neighborhoods and implicit inverse bounds are needed for the whole family. Indeed for each such fixed choice the residual and its variable derivative vary continuously in $J$ in the operator norms of §6, taking sufficiently many fixed smooth orders. In the extension (RG18), subtraction for two inputs leaves a homogeneous, zero-Dirichlet difference with the same fixed extension bound. This proves continuity there as well. Division near the seam uses the fixed integral in (RG14), since all the compared operators have (RG9). Thus the implicit contraction or regular-zero argument persists in a relative neighborhood of that response. A compact cover gives the assertion. If the auxiliary controls in a proof include fixing a finite supplement of kernel coordinates by affine equations, these coordinates can instead be fixed in the common variables after (EB9), or a fixed complemented subspace can be chosen at the regular zero in those variables. The argument is local for each member of the compact closure and requires no continuous assignment of apertures, columns, or source minimizers. This implication does not supply regularity of a physical zero by itself.

## 8. Verification of the uniform-selection hypotheses for the ring construction

Apply the preceding implication with **ring-pure**, **ring-density** and the physical approximation results used there. We record the dependencies because a new Fredholm inverse for every budget without compactness would not justify a common constant in (EB8).

Fix the central geometry, supports, prefix, tube radii and all unshifted charts there before taking a profile. The choice below (RG18) is independent of the weight, since only the equation and zero trace of the difference on the fixed auxiliary boundary determine the extension. Use (EB9) on the same strictly smaller homogeneous input tube for all responses. For **every** response in the compact closure in §6, $J B^0$ is smooth and homogeneous throughout the required real observation side. Its trace, its local values and every fixed finite derivative there have the common compactness bounds. In particular $B+J B$ satisfies (RG9) with the low-jet and odd-jet rows exactly as before. The original potential maps in (RG17)–(RG19) now occur only as $J B^0$ and $J B$. Thus (RG18) is still the homogeneous zero-trace difference, and (RG19) near the seam is $T+B+JB$. All the estimates in §§3–4 hold for these limit responses by the last paragraph of §6. For (RG22) the lift of $J B^0$ is compact into the required trace orders. Its norm and the operator norm of a difference of two such lifts are controlled by finitely many of the indicated operator seminorms on $J$. For the remaining maps, the local perturbations of the mixed inverse, the imaginary graph pullback and the three spectral constraints are exactly those of **ring-density** §2.

Here is a direct check of finite completion in (EB9). At the auxiliary center $B^0=h=0$, the derivative of the first two residuals has identity diagonal plus compact entries, by (RG18), (RG19), (RG22) and the common compact embeddings, also for limit responses. After adjoining finite rows and controls, consider a functional on the residuals annihilating all derivative columns, including all plane columns of **ring-density** §1. Real target zero on the strip, arbitrary imaginary pressure data and independently chosen observation-ball data eliminate the observation and (RG20) parts of the functional. The three spectral controls eliminate its spectral part. Since the imaginary response at the auxiliary center vanishes near the graph, varying $h$ now eliminates the graph part by the identity column. If $B^0$ varies, the induced $\dot B$ is a homogeneous extension with zero real trace on the fixed seam neighborhood. The same local mixed approximation gives plane-column limits for that $\dot B$ in the homogeneous input norm, by the extension bound of (RG18) with the fixed chart margins. Only this last neighborhood is needed, since all the other parts of the functional have vanished. The remaining functional therefore kills the induced $\dot B$ and must vanish on the identity column in $B^0$. This proves surjectivity after a finite choice of columns by finite codimension, without using any property of the representing source beyond the local properties proved in §6.

Now apply the finite kernel normalization in the common variables and the realization of **ring-density** §3 for that fixed response. In this application (RG22) only uses the compactly lifted local traces from $J B^0$, and the estimates for differences of (RG18) and for the root use the same zero trace and moment identities. The finite apparatus and nonzero thickness chosen at the regular zero are kept fixed when invoking its open implicit neighborhood in §7. The strict reflected test, isolated doublet margin, geometric clearances and smooth bounds therefore persist on this neighborhood. The small positive target for the middle entry of (RG20) can be chosen after the finite cover by taking the minimum of the permitted positive target radii about zero. Equivalently take the cover at zero target, retaining a product neighborhood in the target variable at each stage. This proves (EB8) on actual returned materials with common constants, conditional only on the physical chapters used in this application. The material may vary with the prescribed budget. The enlarged profile at $N=\infty$ needs just one material.

If the lower estimate of §5 is desired, at each center of this cover the exposed reflected test gives strictly positive full far-field discrepancy by continuation from infinity. This lower bound persists up to a fixed factor on a smaller neighborhood by continuity on a fixed enclosing sphere, using the physical mixed realization at its zero. Before selecting the finite cover take these smaller neighborhoods. The path priors of **sp16-transverse** §6 hold there as well. At the center choose the enclosing sphere and finitely many common-exterior paths from the visible axial neighborhood to a cover of that sphere, with compact clearance. These paths persist under the small graph and parameter changes. On smaller neighborhoods the same local field bounds hold on their compact tubes by convergence in the fixed realization and interior estimates. Refining the paths into ball chains and then using the finite cover gives common constants, or one can apply (TC11) separately on each member of that finite cover and take the worst bound. The uniform finite low-order chart and field bounds used in that inequality follow from the fixed neighborhoods, (RG22), the implicit graph bounds, and finitely many apparatuses. Hence, using (TC11), the normalized upper and lower bounds in §5 hold on that family, also for the weaker running transverse costs (TC10) alone. This comparison does not assert a uniform far-field gap for all physical materials.
