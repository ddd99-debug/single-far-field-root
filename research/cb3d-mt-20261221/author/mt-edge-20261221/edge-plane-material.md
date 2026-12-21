# A real single-plane material at the forbidden limiting ratio −1

This is an author construction for the scope comparison of (A1) of **edge-plane-ratio.md**. Its finite physical input is the receiver, illumination, positive-width calibration, room controls and independent arc supplied by the finite part of **assemble_couple.py** (the function `base()`). The new induction below uses no prescribed field on an auxiliary interface. As in **coupled.md** it solves equations at successively smaller physical scales, but here the entire wall jet stays planar. We impose the full formal mirror jet of one real projection, and only a preassigned finite jet of the other phase.

## 1. Statement

Work at $k=1$ with incident plane $e^{iz}$ of coefficient one and the usual outgoing scattered part. Take $P=(0,0,b)$, $t=z-b$, $s=y$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$, $M(x,y,z)=(-x,y,z)$. Write $F=\Re U_A$, $G=\Im U_A-\Re U_A$ and $j_B(t,s)=(\partial_x B)(0,s,b+t)$, $B=F,G$. Use
$$
 \lambda_m=\pi/[12(m+1)],\quad e_m=\cos\lambda_m\,e_z+\sin\lambda_m\,e_y,
 \qquad X_j^v=P+\frac{e_m}{D+(2j+v)^{1/3}},
       \qquad j=2^m(2l-1),\ \ l\ge1,\ \ v=0,1 .
$$

For any preassigned finite prefix length $N$, any finite integer $d_0\ge6$ and any sequence of positive finite block lengths tending to infinity, one can take $b,D>0$ and one legal material $A$ with the following properties.

* Its connected smooth complete wall crosses that of $MA$ at right angles along a single smooth seam through $P$, the common exterior is connected, $|A\triangle MA|>0$, and the connected room $MA\setminus\overline A$ has one as a Dirichlet eigenvalue of real multiplicity exactly two in its full space. All scheduled points are visible in a common open cone. The wall is analytic on its exposed side away from the seam.
* Near $P$ the fluid is $a>H(u,s)$ and $H$ has zero Taylor jet at $P$. On a whole half-disk with $u>0$,
$$
       H(-u,s)=(-1+\delta(|Y|))H(u,s),\qquad
       Y=(u,s),\qquad 0<\delta<1/2,\quad \delta(r)\longrightarrow0.
                                                               \tag{E1}
$$
Both $H(u,s)-H(-u,s)$ and $H(u,s)+H(-u,s)$ take both signs in every neighborhood. The graph has no planar open patch in this marked chart and violates the estimate $C\exp[-c/(|Y|\log(e+1/|Y|))]$ for any positive $C,c$.
* The actual pressures into the fluid are $q_F=u+O(|Y|^3)$, $q_G=us+O(|Y|^3)$. The entire fluid-side jet of $F$ is invariant under $M$ and so is that of $G$ through order $d_0+1$. At both endpoints of every index through $N$ one has $\partial_x U_A=0$ exactly. At both endpoints of every index in disjoint blocks $J_n<j\le J_n+k_n$ of the given lengths, beyond the prefix, one has $\partial_x F=0$ exactly. Here $J_n$ are increasing powers of two. Their sizes can be chosen so the sum of $j^{-2/3}$ over the blocks is arbitrarily small.
* Nevertheless $j_F>1/2$ on the mirror arc of radius $(D+1)^{-1}$ and angles in $[0,\pi/12]$, and $|U_A|>1/2$ at an exposed reflected-wall point in $G_A$. The two full far fields differ.

Thus (A1) excludes a class of genuine materials at $c=-1$ that passes the entire real formal test (9), the balance constraints (B1)–(B5) of **balance.md**, the order changes of the sum and difference, and the lower discrepancy test (U2). More precisely those tests are satisfied by the example, while (E1) is inconsistent with (A1) under a true second zero sheet. This is a comparison with the listed tests. It is not a claim of avoiding every other exclusion. The two independent physical checks already certify nonmatching. No conclusion of unequal far fields is being drawn from mere failure of a chosen construction method.

## 2. An analytic exposed side and a straight segment of seam

Use the finite calibration with (K8) and both endpoints of the prefix, as in §3 of **coupled.md**, before analytic approximation. In particular use the full three-entry spectral defect, the independent wall and arc checks, and both true pressure lists through degree $d_0$. For the two lists prescribe the pressures of the regular symmetric Helmholtz solutions with leading terms $au$ and $aus$ vanishing on $a=0$. These solutions are the respective harmonics times a power series in $a^2+u^2+s^2$ starting with one, the successive divisors at radial index $i\ge1$ being $2i(2l+2i+1)$ for harmonic degree $l$. The trace and these pressure jets determine the field jets through degree $d_0+1$ by solving the equation for the second normal derivative and differentiating. The finite equations have a regular solution by the finite calibration there. Only an invertible finite minor and its small smooth family are needed below. Keep the strict margins on the independent tests.

Modify the smooth family inside the unchanging (K8) collar before making any approximation. In the chart of that formula replace $d(z_0)$ by $d(z_0)$ times a smooth cutoff zero for $1-z_0\le\epsilon_0$ and one for $1-z_0\ge2\epsilon_0$, with derivatives bounded by corresponding powers of $1/\epsilon_0$. Still use $f'=d,\ f(1)=1$ for the modified $d$. The change tends to zero in every fixed smooth norm by flatness at the pole, including the constant tail of the change in $f$. Keep the collar interpolation of (K8). The proof of the right angle there still works, since $z_0>0$ in the new zero region and the norm of the indicated tangent stays positive. Now in a small north-pole disk the physical parametrization in coordinates $(v,w,z_0)$ on the parameter sphere is exactly
$$
             X_{\rm aff}=P+\sqrt2 b v\,e_u+b w\,e_s .
$$
Here and below the parameter $v$ is unrelated to the endpoint label. By the finite construction the wall off the seam on the $v>0$ side is the exposed side of $A$. Equivalently it is locally exposed near $P$ by the two graph inequalities, and the label on that entire hemisphere follows by connectedness and absence of other crossings. Small perturbations preserving the seam, transverse orientation and closeness in $C^1$ retain these labels.

To keep analyticity away from the seam on the positive side, subtract the same globally affine expression $X_{\rm aff}$ from the parametrization on the entire sphere. Extend the difference smoothly with compact support in the surrounding $\mathbb R^3$, vanishing in a ball around the north pole. This is possible by radial projection and cutoff, with smooth dependence on the finite parameters. Call the extension $B$. Replace the parametrization on the sphere by
$$
         X_{\rm aff}(\zeta)+
          \pi^{-3/2}\int_{\mathbb R^3} e^{-|z'|^2} B(\zeta+\epsilon v z')\,dz',
                \qquad \zeta=(v,w,z_0).
$$
It converges in all fixed smooth norms, also with fixed parameter derivatives, as $\epsilon\downarrow0$, by differentiation and Gaussian domination. At $v=0$ the position and full first differential are unchanged by symmetry of the Gaussian. For $v\ne0$ the convolution kernel written in source coordinates is locally holomorphic in the complexified parameters $\zeta$ (the quadratic form in the exponential is bilinear), so the parametrization there is real analytic. Near the pole the difference from $X_{\rm aff}$ and each fixed derivative are $O_j(\exp[-c_j/v^2])$ for $v\ne0$ by the support condition. In particular the local tangent projection $Y$ satisfies $Y=(\sqrt2 b v,bw)+O_j(\exp[-c_j/v^2])$ with the same interpretation for derivatives, and the sign of $u$ agrees with that of $v$ on a smaller disk.

On $v>0$ now add in the physical $e_a$ direction
$$
    \varepsilon_f f_0(\sqrt2 b v),\qquad
    f_0(x)=\exp(-x^{-1/4})\sin(x^{-1/4}),\quad x>0,
$$
extended by zero for $v\le0$. On the negative side only, impose (E1) with a constant $\delta_{n_0-1}\in(0,1/2)$ near the pole, using a fixed smooth cutoff $\zeta_0(|Y|)$ supported in a slightly larger disk still inside the straight segment chart, and equal to one on a smaller disk. More precisely let $H_+$ denote the current positive graph, and $H_{\rm old,-}(-u,s)$ the negative graph just after smoothing. The negative graph is assigned for $u>0$ by
$$
 (1-\zeta_0(|Y|))H_{\rm old,-}(-u,s)
           +\zeta_0(|Y|)(-1+\delta_{n_0-1})H_+(u,s).              \tag{E2}
$$
Implement this by vertical displacement in the given tangent projection, leaving it unchanged. Every graph involved is flat in $u$ at $u=0$ along this chart, so the resulting parametrization is smooth across $v=0$ and preserves the seam and its first derivatives. Shrink the disk if needed, then make $\varepsilon_f>0$ small. The change (E2) in any fixed finite smooth norm of interest can be made arbitrarily small, by the Gaussian bounds for the two old graphs (including on cutoff derivatives) and then by the amplitude choice. All operations retain parameter smoothness. Recalibrate the finite equations by the inverse function theorem. In this application the pressure jets and fixed observations are continuous with their first parameter derivatives in sufficiently high finite smooth topology by the exterior Dirichlet problem in pulled-back coordinates and local regularity. The same holds for the spectral matrix by the transverse identification of both faces in (K8). Smallness in just such a finite list of norms suffices.

The parametrizations, including all subsequent changes below, use this same tangent projection for each choice of the finite start parameters. On the negative side the first graph in (E2) always means the smoothed graph before the filling and the subsequent changes, at the current finite parameters. We vary the second term by the current positive graph and a radial coefficient. There is no perturbation of the incident plane.

## 3. The real rows and their exact leading rank

Put $n_0=d_0+2$ and index the prescribed block lengths from $n_0$. On a wall flat to infinite order at $P$ the real total has zero formal trace at $a=0$. It is formally odd in $a$ by the equation. Suppose all its degrees below $n$ are symmetric in $a,u$. Then its degree $n$ antisymmetric part is that of a degree $n$ harmonic polynomial odd in $a$. To see this, subtract from the degree-$n$ term a symmetric particular solution of the recursion with right side $-[F]_{n-2}$. The latter is odd in both variables. Such a particular polynomial is obtained by decomposing $[F]_{n-2}$ into harmonics times even radial powers and increasing each radial power by two with the corresponding inverse Laplacian factor. The operation commutes with the symmetries. Hence on the exact previous equations it suffices to keep independent coordinates of the linear map
$$
        B_n\mapsto [j_{B_n}]_{n-1},\qquad
        B_n\ \text{harmonic homogeneous of degree }n,\quad B_n|_{a=0}=0 .
                                                                  \tag{E3}
$$
Choose fixed linear coordinates injective on the image with number equal to its dimension and apply them to the whole degree-$n-1$ reading even off the exact solutions. Indeed a harmonic polynomial has zero antisymmetric part if and only if its reading vanishes, by the harmonic Cauchy recurrence on the mirror. This justifies the induction with these coordinates. We do not try to control the entire pressure list at every degree.

At a fixed step take $0<\delta_n=\delta_{n-1}/2$ and $c_n=-1+\delta_n$. Use real profiles $h_+$ on $y_1>0$, and set $h(-y_1,y_2)=c_n h_+(y_1,y_2)$ there, with $h=h_+$ on $y_1>0$. First use profiles supported in a disk in $1<|y|<2,\ y_1>1/2$. For the upper half-space $a>0$ the real limiting field is the Poisson integral
$$
      F_h(a,u,s)=\frac{a}{2\pi}
       \int_{\mathbb R^2}\frac{-y_1 h(y)}
          {(a^2+(u-y_1)^2+(s-y_2)^2)^{3/2}}\,dy .                 \tag{E4}
$$
Its full homogeneous degree $n$ gives all possible inputs of (E3). In fact the pressure term of degree $n-1$ uses the order $n-1$ derivatives of $|y|^{-3}$ at points of the disk, paired with $-y_1 h_+$. A derivative with $j$ differentiations in the first coordinate gets the nonzero factor $1-c_n(-1)^j$ from the two disks. The derivatives are independent. In the complex derivative basis the powers of $z,\bar z$ in $(z\bar z)^{-3/2}$ give distinct angular characters at fixed total order with nonzero coefficients, and the common multiplier is nonzero. Hence the pressure jet component is arbitrary. The harmonic Cauchy recurrence with zero trace supplies the claim.

Join to (E3) any finite number of scaled mirror readings $j_{F_h}(\ell e_m)$ and their length derivatives at $\ell=1$, using distinct directions and orders zero through a prescribed last order on each. Here the notation for a reading at a displacement uses its mirror coordinates, with the pole translated to zero. From each reading subtract the Taylor polynomial in the mirror coordinates through degree $n-2$ before taking length derivatives. These joined rows remain independent. The Taylor rows have kernels singular only on $y_1^2+y_2^2=0$ in complex coordinates. A new length reading has singular conics from the positive and reflected source disks,
$$
    Q_\pm=a^2+(u\mp y_1)^2+(s-y_2)^2,\quad
    a=u=\ell\cos\lambda_m/\sqrt2,\quad s=\ell\sin\lambda_m.
$$
At $\ell=1$ all are irreducible and distinct, since the homogenized quadrics are nonsingular and the centers distinct. At the positive-source conic the top numerator of an order-$d$ length derivative of the reading is proportional to $a y_1^2(\partial_\ell Q_+)^d$ with denominator $Q_+^{5/2+d}$, by $\partial_x Q_+=-\sqrt2 y_1$ at the mirror. This is nonzero at a generic point on that conic because the last derivative factor is a nonconstant affine function. In any linear relation continue from the real disk to such a point avoiding the other conics, and approach transversely. The continuation is possible off the finite union of curves by taking generic complex lines and avoiding their finitely many excluded points. Descending from the highest singular order removes all the new rows. The remaining rank was just proved.

We can therefore choose finitely many profiles giving a square invertible matrix for these rows of the form
$$
        h_+(y)=e^{-|y|^2-1/y_1^2} p(y),\qquad y_1>0              \tag{E5}
$$
with real polynomials $p$. Indeed divide each compactly supported test on the disk by $e^{-1/y_1^2}$ and extend by zero. Approximate in Schwartz space by polynomial Gaussians, then multiply by the half-line cutoff-exponential extended by zero and reflect with factor $c_n$. The operations are continuous in Schwartz space. Polynomial Gaussian density follows, for example, by expanding in the Hermite basis of $-\Delta+4|y|^2$: repeated oscillator powers give rapidly decreasing coefficients, while multiplication and differentiation of basis functions have polynomial bounds by the raising and lowering relations and Sobolev embedding. Completeness in $L^2$ follows by taking the entire Fourier transform after Gaussian multiplication of an orthogonal function and using vanishing of all moments. The Poisson jet and fixed interior rows are continuous in Schwartz data, the former also directly by the multiplier $e^{-a|\xi|}$ after differentiation. The finite invertible minor thus persists. No uniform bound on this minor as $\delta_n\to0$ is assumed.

## 4. A displacement with the prescribed two-sided ratio

Suppose the retained equations are exact at a regular point of the old finite chart. Let $r>0$ be the new small scale. On $v>0$ add in the $e_a$ direction
$$
 r^{n-1} h_+((\sqrt2 b v,bw)/r)\exp[-(1-z_0)^2/r^2],
 \qquad h_+=\sum d_i h_{+,i}.                                   \tag{E6}
$$
Use zero at $v=0$. On the other side keep (E2), replacing its coefficient by $-1+\delta^{(n)}(|Y|)$ where, for $R\ge0$,
$$
 \delta^{(n_0-1)}(R)=\delta_{n_0-1},\qquad
 \delta^{(n)}(R)=\delta^{(n-1)}(R)
           -(\delta_{n-1}-\delta_n)e^{-R^2/r}.                    \tag{E7}
$$
In particular $\delta^{(n)}(0)=\delta_n$. Use the new positive graph on the right of (E2). Every change is flat at $P$, and (E6) has all derivatives zero on the seam. For a fixed step all estimates hold with two derivatives on bounded parameter sets, and need not be uniform in the step.

The change (E7) applied to the old positive graph is smaller than every power of $r$ in each fixed smooth norm. Indeed on $|Y|\le r^{1/4}$ the old family is flat to every order at the origin and the Gaussian derivatives cost only fixed powers; outside that disk the Gaussian supplies the bound. In the scaled variables $Y=r y$, $\delta^{(n)}(r|y|)\to\delta_n$ smoothly on compacts. The total height change divided by $r^{n-1}$ tends smoothly on compact sets to $h(y)$ of §3. Its scaled derivatives have rapidly decreasing tails uniformly in $r$ (any fixed inverse power), and off a fixed chart the change with every fixed number of derivatives is smaller than every power of $r$. For these claims use the fixed tangent projection, asymptotic to $(\sqrt2 b v,bw)$ at the pole with flat error, and the Gaussian in (E6). The modifying factor in (E7) and its derivatives in $y$ have polynomial bounds on this scale. The old-family derivatives of the tangent projection vanish to every order at the pole. The term applying the change in (E7) to the old graph costs arbitrarily small powers also with any fixed polynomial weight in $y$ since the chart is bounded. The size of the height in $C^j$ is consequently at most $C_{n,j}r^{n-1-j}$.

Use the old residuals as local coordinates by an invertible minor. Before adding this displacement, assign their values to be bounded variables $c$ multiplied by $r$, except for the two pressure values at $P$, which use $r^{n-1}$. This gives an old complex total which, at $P+rX$, divided by $r^2$, tends smoothly to $(1+i)au$ on compact sets in flattened coordinates. Indeed the pressure values have the exceptional small scales, the prescribed first pressure jet tends to its fixed target and the finite old family has uniformly bounded derivatives of each fixed order. The limit is independent of these bounded parameters.

### Physical limit

Here are details of the one-scale estimate, including its use for the nonlinear equations. At the same old parameters compare the complex total with and without the displacement. Divide the physical change at $P+rX$ by $r^n$. The limit is $(1+i)F_h(X)$ on fixed interior compact sets with every fixed number of spatial derivatives, also for boundary jets at the fixed pole. The convergence holds with up to two bounded-parameter derivatives. In particular for the degree-$j$ homogeneous field terms at the pole,
$$
           \Delta [F]_j=r^{n-j}([F_h]_j+o(1)),\qquad
           \Delta [G]_j=o(r^{n-j}).                              \tag{E8}
$$

To prove it, use an identification from the old to the new exterior which is vertical translation by the height change near the graph, cut off smoothly across a collar of thickness comparable with $r$. Outside the chart use an ordinary collar extension and patch on fixed overlaps where the motion is smaller than every power. In the scaled coordinates the identification is $X\mapsto X+r^{n-2}(B_h+o(1))$ smoothly on compact sets, with $B_h=h(y)e_a$ on the limit boundary and rapidly decreasing tails for the coefficient. Pull back the new truncated exterior problem with its exact outgoing operator on a fixed outer sphere. The old Dirichlet variational inverse in energy space is bounded locally uniformly with its parameter derivatives by the ordinary well-posed exterior problem. The coefficient perturbation has size $O(r^{n-2})$ from energy space to its dual, and the outer data are unchanged. When applied to the old solution the dual bound is $O(r^{n+1/2})$: one gradient of the old field is $O(r)$ times a polynomial in the scaled position in the chart by Taylor's theorem, and the square root of scaled volume supplies $r^{3/2}$. The rapidly decreasing tails absorb such polynomials. The zeroth-order contribution is smaller. These estimates also hold under two parameter derivatives in the identified charts. The inverse perturbation formula therefore bounds the pulled-back difference by $O(r^{n+1/2})$ in $H^1$, also for those derivatives.

After division by $r^n$ and rescaling this gives bounded gradient $L^2$ and value $L^6$ norms, by the three-dimensional Sobolev estimate on the uniformly smooth domains (one may extend across the inner zero trace). In the scaled local equation the load is the difference of the two coefficient forms applied to the old solution. Its coefficients with all fixed scaled derivatives on compact sets are bounded after normalization since the old solution divided by $r^2$ is bounded there and the coefficient change carries $r^{n-2}$. The scaled wave number is $r$. Local interior and zero-boundary elliptic estimates, flattening the smoothly convergent old graph, give compactness through every fixed spatial order. For parameter derivatives one differentiates this equation in the old flattened charts; the extra terms use the same smooth coefficient bounds and the lower derivatives already controlled. One can use fixed smooth identifications for the old family that are vertical translations of the old graph in the local chart, so their scaled parameters converge to the identity there with constant limit. This justifies the estimates also for sequences of bounded parameters converging inside a larger compact parameter box.

Subtract from any scaled pulled-back limit $B_h\cdot\nabla((1+i)au)$ to obtain the fixed-position limit. On interior compact sets this is exactly the inverse-map chain rule. The result is harmonic by the original two equations and has trace $-(1+i)y_1h$ by the pulled-back zero traces. It has finite $L^6$ norm and gradient energy in the whole half-space by the scaled bounds and exhaustion. Its unique value is $(1+i)F_h$: the smooth rapidly decreasing trace has the stated Poisson extension with these bounds (also by Fourier transform), and an $L^6$ harmonic difference with zero trace vanishes by odd reflection and the mean inequality. The same argument after parameter differentiation gives the differentiated limit, since the old chart coefficients tend to the fixed flat ones with vanishing parameter derivatives and the scaled vector field has the claimed differentiated limits. This proves convergence without choosing a subsequence. At the fixed pole all displacement jets are zero and the same chain rule gives (E8) for the one-sided jets. No reality of the outgoing inverse was used.

Changes at old fixed interior observations are $O(r^{n+1/2})$ by the unscaled energy bound and interior estimates. The three spectral entries change by $O(r^{n-2})$: identify both walls by the two transverse defining heights and seam coordinate on a collar as in (K8), and use single graph identifications away from it. The maps change in $C^1$ by $O(r^{n-2})$. This estimate persists under two parameter derivatives in the old charts, since each scaled derivative falling on a profile costs $r^{-1}$ but the differentiated old position is $O(|X-P|)$ near the fixed pole. More explicitly in the transverse chart solve for the two new heights with the same third coordinate by the smooth inverse function theorem, using uniform transversality. The change has size $O(r^{n-1})$ and each spatial derivative costs at most one inverse scale on the rapidly decreasing profiles. Parameter derivatives falling on these compensating small changes are bounded by the same orders by differentiating the inverse identity. Off the pole chart all changes are smaller than any power. The pulled-back forms have the asserted bounds, which pass by a fixed resolvent contour to the projected basis and the defect matrix. The full double cluster stays isolated in a fixed small neighborhood of the initial finite solution.

## 5. Exact solve and limit

After division by the old residual scales the old equations read
$$
                   c+B_n d+o(1)=0                                \tag{E9}
$$
in $C^2$ on fixed bounded sets, with a fixed real matrix at this step. Indeed the pressure coefficients use (E8) one field degree higher, since the graph jets stay zero. Their largest prescribed degree $d_0=n_0-2$ costs at worst $r$. The highest old field degree in (E3) is $n-1$, again costing $r$. The remaining rows were estimated at the end of §4. Solve (E9) by contraction in $c$ on a sufficiently large ball for each fixed bounded $d$-ball, obtaining $c=-B_n d+o(1)$ in $C^2$. In unscaled old parameters the change including first and second derivatives is $O_n(r)$.

On this exact chart the new independent jet rows are their value at the previous exact material plus the map (E3) of $[F_h]_n$ and $o(1)$ by (E8). For readings at scaled lengths $\ell$ near one the normalized equation is
$$
 r^{-(n-1)}j_{F^{\rm new}}(r\ell e_m)
   =[j_{F^{\rm prev}}]_{n-1}(\ell e_m)
                 +(1-T_{n-2})j_{F_h}(\ell e_m)+o(1),             \tag{E10}
$$
with $T_{n-2}$ the Taylor polynomial in mirror coordinates. Here $F^{\rm prev}$ is the previous exact solution. All lower reading terms are exactly zero after the old solve by §3. Thus one can apply $1-T_{n-2}$ first, separately to the smoothly varying old solution and the displacement response at the same old parameters. Taylor's theorem and (E8) including the fixed-position limits give (E10) with any fixed number of length derivatives and two parameter derivatives. Taylor expansion at $P$ uses the true fluid side along visible rays.

For the new block choose $J$ a power of two beyond the previous indices and larger than $2k_n$. Use
$$
 r=(D+(2J)^{1/3})^{-1},\qquad
 \ell_{i,v}=\big[r(D+(2(J+i)+v)^{1/3})\big]^{-1},
       \qquad 1\le i\le k_n,\quad v=0,1 .
$$
The direction of $J+i$ is that of $i$, and on each ray the scaled lengths are distinct and tend to one. Replace the rows (E10) by their Newton divided differences on successive nodes of that ray. This is invertible for each finite $J$. By the simplex integral formula for divided differences the transformed limits are the corresponding length derivatives at one divided by their factorials, with the same two parameter derivatives. Thus the new rows have form $b_n+M_n d+o(1)$ in $C^2$ with $M_n$ invertible by §3. Use a ball of radius $2+2\|M_n^{-1}\|(1+|b_n|)$. For sufficiently large $J$ subtracting $M_n^{-1}$ times the equations is a contraction near $-M_n^{-1}b_n$, mapping the unit ball there into itself. The solution is regular and the full system remains regular by (E9) and the Schur complement. In these coordinates the nonlinear Taylor remainder is bounded by $C_n|\Delta d|^2$. In particular one pays the small rank factor for $c_n$ and the finite cluster cost **before** choosing $J$, with no uniform inverse claim. The physical height of the new profile is bounded by $C_{n,j}r^{n-1-j}$ in each fixed $C^j$, and the old coefficient displacements cost $O_n(r)$.

At each step require the changes in all embedding norms $C^j$, $j\le n-2$, to be less than $\epsilon_*2^{-n}$ for small fixed $\epsilon_*$, and take the corresponding bound on changes of all old coefficients. This is possible since at the step the old family is finite and the scales can be made as small as needed. Keep the finite initial parameters in a compact regular neighborhood. The total $j^{-2/3}$ cost on the blocks can be made as small as stipulated by summable allocations. For later use choose each $r_n=r$ so that on the bounded parameter ball of the step,
$$
          |r_n^{n-1}p_n(y)|\le 2^{-n}e^{|y|^2/2}
                        \qquad(y\in\mathbb R^2),                  \tag{E11}
$$
where $p_n$ is the polynomial in (E5) for the combined displacement. Leave a fixed positive parameter margin inside that ball at the new exact solution and impose summable subsequent changes within the margin. The same size requirements and margins can be imposed on finitely many old compact sets of the complexified parameter sphere at each stage. Indeed on the real positive hemisphere the function
$$
                2 b^2 v^2+b^2 w^2+(1-z_0)^2
$$
is strictly positive. On complex neighborhoods with positive real part of this function and $v\ne0$, the Gaussian in (E5)–(E6) dominates every polynomial in $1/r_n$ uniformly on each compact subset while $\exp[-r_n^2/(2b^2 v^2)]$ stays bounded. The initial Gaussian smoothing has holomorphic continuations there locally on the real positive side; restrict to a common open neighborhood where the filler power has its chosen branch. Choose an exhaustion and require summable bounds on the first finitely many compact sets at each step. This ensures analyticity of the positive limit away from the seam.

The embeddings converge smoothly and the seam and its first derivatives remain fixed after the finite start. By the small $C^1$ bound the full materials stay embedded, connected, one-sided and bounded with connected own exteriors. The same two-height identification gives the connected room, the single transverse seam and connected common exterior; a small closed ball in the initial difference persists. The open cone and physical strict checks persist as well. By continuity of the exterior solution with every fixed order in the pulled-back charts and continuity of the spectral matrix, the limit satisfies all the claimed equalities, including exact multiplicity two by isolation of the full cluster. Either nonzero physical check rules out equality of the full far fields: otherwise reflection covariance, Rellich and continuation imply $U_A=U_A\circ M$ on the common exterior and zero values on the exposed reflected wall from that side.

It remains to verify the offset assertions in the limit. The series in (E7) converges and gives $\delta(R)>0$ for $R>0$ since every factor in the subtractions is strictly below one and the sum of their weights is exactly $\delta_{n_0-1}$. Dominated convergence gives the zero limit at $R=0$. The function is analytic on $R>0$ by normal convergence where $\Re R^2>0$. Equations (E1)–(E2) pass to the limit in the fixed small chart. For $u>0$ tending to zero put $s=\sqrt u$. In the final tangent projection let $u^\circ=\sqrt2 b v$, $s^\circ=bw$. They differ from $u,s$ by $O(\exp[-c/u^2])$. By (E11) each new positive term is bounded by
$$
       2^{-n}\exp[-(s^\circ)^2/(2r_n^2)-r_n^2/(u^\circ)^2]
                      \le 2^{-n}\exp[-c/\sqrt u]
$$
by the arithmetic-geometric mean. The initial smoothing error has the still smaller Gaussian bound. Along the sequences where $\sin(u^{-1/4})=\pm1$ the graph therefore equals
$$
           H(u,\sqrt u)=\varepsilon_f e^{-u^{-1/4}}(\pm1+o(1)).
$$
Both asserted sign changes follow from (E1). Since $|Y|\sim\sqrt u$, this also disproves the stated critical bound. Analyticity on each open half-disk, the zero jet and the nonzero sequences exclude any planar open patch there, including a tilted one.

For the scope comparison, (E1) violates (A1) at $c=-1$, while $|H(u,s)-H(-u,s)|=(2-\delta)|H(u,s)|$ passes (U2). The real mirror jet supplies the formal zero trace needed in (B1), so the balance conclusions apply to the actual pressure of this same material. Neither sign of the sum or the difference is absent. We have not obtained all real readings on an open patch, any divergent critical sampling sequence, or a complete second zero wall. The construction does not claim the infinite complex jet of **coupled.md**: the rank calculation here uses only the $n$ pressure coordinates for a degree-$n$ odd-in-$a$ input, whereas that two-phase proof also uses variable high wall jets. The result is a physical test of the extra content of (A1), not a counterexample to uniqueness.
