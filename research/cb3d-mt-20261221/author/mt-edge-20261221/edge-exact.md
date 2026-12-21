# Real pressure coefficients controlled from a shrinking annulus

This is a local inverse theorem for the **actual exterior problem**. It treats only the real projection of the pressure. Neither the other phase nor any spectral row is assumed to be preserved by this inverse.

## Statement

Use the prescribed single incident plane with coefficient one and fixed real $K>0$. Fix $|\eta|=1$. Let $P$ be on a smooth legal wall. In physical orthonormal coordinates $(a,Y)=(a,U,S)$ centered at $P$, $a$ points along the normal into the fluid. In the application $a=(t-x)/\sqrt2$, $U=(t+x)/\sqrt2$, $S=y$, $P=(0,0,b)$ and $\eta=1$. Translation of coordinates retains the original phase. In $B_{20r}(P)$ require that the **old** wall be the fixed analytic paraboloid $|X|-x=b$ of the application (written $a=H(Y)$, fluid above), or any fixed analytic graph with $H(0)=dH(0)=0$. No analyticity outside this ball is required.

Let $q=\partial_\nu U_A$ on the actual wall, $\nu$ directed from material into fluid, in the tangential graph variables. Assume
$$
              \Re(\eta q)(0)=0,\qquad
          \nabla_Y\Re(\eta q)(0)=(1,0).                        \tag{E1}
$$
In particular the first term is $U$ and the imaginary pressure may have a nonzero constant. Assume uniform fixed-order physical estimates as specified below. Fix any nonempty open patch $\mathcal A\subset\{1<|y|<2\}$ in the two scaled tangential variables $y=Y/r=(u,s)$. Use real heights $f$ compactly supported in $\mathcal A$ to change the graph to $H(Y)+f(Y/r)$, leaving all other wall points unchanged. Let $q_f$ be the new actual pressure, still evaluated near the **unchanged** point $P$. For integer $L\ge1$ use ordinary Taylor coefficients (including the factorial divisors), and put
$$
    \mathcal F(f)_\beta=r^{|\beta|}[Y^\beta]\Re\{\eta(q_f-q)\},
                       \qquad 0\le|\beta|\le L .               \tag{E2}
$$
Thus heights are in physical length units and their norms below are in the scaled variables. Row vectors have Euclidean norm.

**Theorem.** There are constants $r_0,C>0$, an integer $J$, and constants $C_j$ for $j\ge0$ such that, for all $0<r\le r_0$ and all $L\ge1$ independently, the derivative at zero has a continuous choice of real right inverse $R$ with
$$
 \begin{aligned}
  \|D\mathcal F(0)f\|&\le e^{C L}\|f\|_\infty,\qquad D\mathcal F(0)Rz=z,\\
  \|Rz\|_{C^j(\mathcal A)}&\le C_j e^{C L}|z|.
 \end{aligned}                                                   \tag{E3}
$$
There is a continuous choice of real height $f(z)$ for
$$
       |z|\le r^J e^{-C' L},\quad
       \mathcal F(f(z))=z,\quad
       \|f(z)\|_{C^j(\mathcal A)}\le 2 C_j e^{C L}|z|             \tag{E4}
$$
for a sufficiently large $C'$. All heights use one fixed compact subpatch. In particular one can set any subset of the real coefficient changes to zero, paying for the new rows while preserving every included old real coefficient. Continuity means in the target and in the old material for smooth continuous families, at fixed $L$ and positive $r$ (also with $r$ varying continuously and the cap present). A single exponent $C$ serves all fixed orders $j$. In a schedule such as $r=\delta L^{-p}$ **none** of $C,C',J,r_0,C_j$ depends on $p$ or on $\delta$. A uniform physical family and the same local analytic graph and patch must be used for this assertion.

The physical uniformity required is a common bounded housing and regular wall charts, a bounded inverse in the truncated exterior $H^1$ problem below, and bounds in a sufficiently large **fixed finite** smooth norm of those charts. These hold, for example, on a small fixed high-finite-order neighborhood of a smooth compact family of legal embedded walls, using smooth members of the neighborhood. Only local analyticity of the fixed graph in the indicated shrinking ball is used to handle large orders or arbitrarily many fixed profile derivatives. The constants may depend on those fixed bounds, the graph, $K$ and the patch.

## 1. True Green function and fixed-order estimates

Take $G$ satisfying $-(\Delta+K^2)G(\cdot,Y)=\delta_Y$, zero wall value and outgoing radiation. One can solve on a large truncated exterior with the exact outgoing spherical boundary operator. Its spherical harmonic multipliers at radius $R_*$ are $K(h_l^{(1)})'(KR_*)/h_l^{(1)}(KR_*)=-(l+1)/R_*+O(1)$. Indeed the outgoing radial solution is proportional to
$$
      \frac{e^{it}}{t}\sum_{j=0}^l
            \frac{i^j(l+j)!}{j!(l-j)!(2t)^j}
$$
by substitution. Dividing the sum by its last term gives coefficients of $(-it)^m/m!$ equal to $\prod_{j=0}^{m-1} 2(l-j)/(2l-j)$ for $m\le l$. They are at most one and tend to one at fixed $m$, giving convergence to $e^{-it}$ with first derivatives on compact intervals. The Wronskian with the conjugate rules out a positive real zero. Thus the form for $-\Delta-K^2$ on $H^1$ with zero inner trace is coercive plus compact, using the positive multiplier $(l+1)/R_*$ in the coercive part and compactness of the volume and trace embeddings into $L^2$. Its kernel is zero by outgoing flux and interior continuation. This gives the inverse bound for loads in the dual space. Inhomogeneous wall data use a lift. Green's function is obtained by correcting the free kernel, and $G(X,Y)=G(Y,X)$ by bilinear Green identity with cancellation of the outgoing flux at infinity.

The inverse bounds persist under small $C^1$ changes by pullback fixed near the outer sphere and the inverse perturbation series. Local fixed-order derivative bounds up to homogeneous walls on smaller charts follow from local $L^2$ bounds and fixed finite smooth chart bounds. In detail, flatten the wall, apply the energy estimate with a cutoff, then tangential difference quotients with the zero trace condition. The gradient of each quotient on a smaller patch is bounded by its $L^2$ norm and the previous energies times coefficient derivative bounds, by testing with the cutoff square times the quotient. The equation recovers the second normal derivative. Iteration and Sobolev embedding give the assertion at any fixed order with a finite increase in required smoothness. Smooth data can first be lifted with a vertical cutoff. For the actual total the forcing at the outer sphere is prescribed by the incident field. These estimates give in particular a uniform $C^2$ bound on that total. Pullbacks also give differentiability in finite smooth shape parameters by differentiating the form and its inverse.

Use scaled coordinates $X=(a,y)$ without changing the directions of the frame, $g(y)=H(ry)/r$, and $G_r(X,Y)=rG(P+rX,P+rY)$ in this frame. The scaled wave number is $Kr$. On fixed bounded **separated** sets in the scaled chart $G_r$ has uniform local $L^\infty$ bounds up to the wall. Indeed a scaled $L^2$ source of norm one in a bounded set corresponds to a physical load $r^{-2}f((\cdot-P)/r)$ of $L^{6/5}$ norm $O(r^{1/2})$. The inverse and Sobolev embedding give bounded scaled $L^6$ norm and Dirichlet energy for the solution. Local homogeneous estimates at separated targets give bounded evaluation. By duality this bounds the kernel in $L^2$ in the load variable. Use the homogeneous equation also in that variable by reciprocity to get pointwise bounds on smaller separated charts. The same argument with fixed physical separations controls kernels and their first derivatives at an enclosing sphere with an inner pole near $P$.

For the imaginary part there is a uniform improvement on the entire local chart, **including the diagonal**:
$$
                      |\Im G_r(X,Y)|\le C r^3 .                  \tag{E5}
$$
In physical coordinates $2i\Im G(X,Y)$ equals the enclosing-sphere integral of
$\overline{G(Z,Y)}\partial_\nu G(Z,X)-G(Z,X)\partial_\nu\overline{G(Z,Y)}$
by Green's identity. Each factor is smooth in its own interior variable up to the homogeneous wall and zero there. This gives one power of $r$ from each, in addition to the scaling factor, and extends the imaginary part smoothly through the diagonal as a homogeneous solution in both variables. No estimate treating the real part as an independently outgoing field is used.

## 2. Analytic estimates on a fixed scaled chart

We record details for uniformity in the order. On any fixed smaller local patch inside scaled radius 20 the dilated graph $g$ has a holomorphic extension with all fixed derivatives $O(r)$, since $H$ is fixed analytic with zero first jet. A bounded scaled homogeneous solution $w$ with zero graph trace extends holomorphically through each smaller graph patch on fixed complex balls, bounded by $C\sup|w|$ there. The radii may depend on the real clearance from other boundaries, including poles, but not on $r$. Interior versions also follow by the harmonic lift $e^{Kr q}w(X)$ with an extra real variable.

To prove the graph assertion flatten by $t=a-g(y)$. The equation becomes
$$
 \mathcal L w=(1+\nabla g\cdot\nabla g)w_{tt}
 -2\nabla g\cdot\nabla_y w_t+\Delta_y w-(\Delta g)w_t+(Kr)^2w=0 .
$$
The coefficients are independent of $t$ and have derivative bounds $C_0^{j+1}j!$ by Cauchy. Normalize the real supremum to one. On concentric half-balls write $\|\cdot\|_d$ for $L^2$. For a zero-flat-trace $v$ use
$$
 \|D^2 v\|_d\le C\big(\|\mathcal L v\|_{d+\lambda}
                +\lambda^{-1}\|Dv\|_{d+\lambda}
                +\lambda^{-2}\|v\|_{d+\lambda}\big).
$$
Cut off radially and extend the cutoff product oddly. Its first derivatives have matching traces, so use $\|D^2\cdot\|_2=\|\Delta\cdot\|_2$ by Plancherel. Absorb the small second-order perturbation before expanding the cutoff. The smoothness for these calculations at any fixed order follows by the local procedure of §1 on the analytic graph.

For fixed small $d_0$ and $d_0/2\le d<d_0$ induction on $m$, then on $p$, gives
$$
 \|\partial_t^p\partial_y^\beta w\|_d
       \le A B^m D^p m!(d_0-d)^{-m},\qquad p+|\beta|=m .
$$
Take $D$ large, then $B$ large, with the initial orders zero and one by the energy estimate on a slightly larger half-ball. For $p\le1$ apply the second-derivative estimate to a tangential derivative of order $m-2$ using $\lambda=(d_0-d)/m$. The smaller-order gap loss is bounded by $e$. Relative to the proposed bound the cutoff terms cost $C D^2(B^{-1}+B^{-2})$, and commutators cost at most $C D^2\sum_{j=1}^{m-2}(C_0/B)^j$, using $\binom{m-2}j j!(m-j)!\le m!$. For $p\ge2$ solve the differentiated equation for that derivative. Other top derivatives cost $C/D$ since they have fewer normal derivatives, and smaller terms cost $C/B+C\sum_{j\ge1}(C_0/B)^j$ since no normal derivative hits a coefficient. This closes the induction. Sobolev embedding on a fixed shrink absorbs fixed factorial shifts into an exponential. Taylor's remainder with the resulting $C^{m+1}m!$ bounds gives the claimed extension, followed by the analytic inverse flattening.

We shall also use the elementary analytic Cauchy estimate in the converse direction. A prescribed holomorphic normal derivative $J(y)$ with zero value data determines a regular local solution. On the graph the vertical derivative is $J/\sqrt{1+\nabla g\cdot\nabla g}$, using the root positive on real points. In flattened coordinates solve the equation for $w_{tt}$ and form the Taylor series in $t$. On scaling a fixed input disk to unit size with data norm bounded by $M$ the successive Cauchy coefficients satisfy
$$
       \|\partial_t^j w(0,\cdot)\|_\rho
                   \le C M C_1^j j! (1-\rho)^{-j},\qquad \rho<1 ,
$$
where these norms are suprema on complex tangential polydisks. For index $j+2$ use tangential Cauchy estimates with gap $(1-\rho)/(j+2)$ on the right side of the equation. Derivatives of index $j+1$ require at most one tangential derivative and those of index $j$ at most two. Gap shrink costs at most $e$, giving relative bound $C(C_1^{-1}+C_1^{-2})$. This proves the estimate and local convergence with norm at most $C M$ on a fixed smaller ball. It applies to analytic solutions already present by Taylor uniqueness. We use only fixed small balls, never continuation from a small disk to a larger disk by a Cauchy estimate.

Here is a useful consequence of analyticity along a finite chain. Suppose a sequence of functions is holomorphic on uniform complex balls along the chain with bounds $\le e^{C L}$, where $L\ge1$ may vary along the sequence. Say a quantity is negligible if it is $\le e^{-A L}$ eventually for **every** fixed $A>0$. If the functions are negligible on a fixed real open box, then they are negligible on a smaller complex neighborhood and along fixed finite chains of overlapping smaller balls carrying the same analytic germs, including any fixed derivatives there. For the first step truncate at degree $\lceil B L\rceil$ on a small box centered inside the known complex ball. A polynomial of degree $m$ on a comparable complex ball has norm at most $C_2^{m+1}$ times the supremum on the box. This follows by tensor Chebyshev expansion, since cosine integration bounds each coefficient by $2^d$ times the real supremum in dimension $d$, and the recurrence bounds each Chebyshev polynomial exponentially on a fixed scaled disk. Shrink the box so the Cauchy tail times $C_2^{m+1}$ decreases geometrically in $m$, apart from the original $e^{C L}$. For each desired $A$ take $B$ large, then use the negligible real error. Iterate and use Cauchy estimates on smaller balls. This reasoning also applies to bounded $L$ and errors tending to zero.

## 3. The dual row and its two parts

Write $\partial_n$ for the true unit normal derivative, pointing into the fluid in scaled coordinates, and
$$
 \mathcal J_\beta(w)=[y^\beta](\partial_n w)(g(y),y),\qquad
 W(Y)=\sum_{|\beta|\le L}\gamma_\beta \mathcal J_\beta^X G_r(X,Y)
$$
for a real unit vector $\gamma$. Put $W_1=\Re W$, $W_2=\Im W$, and $Q(y)+i I(y)=\eta q(ry)$. A variation by physical vertical height $f(y)$ has normal speed $f(y)/\sqrt{1+\nabla g\cdot\nabla g}$. Its Eulerian derivative $V$ solves the homogeneous equation with trace minus this speed times $q$ and is outgoing. Indeed the wall trace is obtained by differentiating the zero value on the graph, and the prescribed plane stays fixed at infinity. In the scaled exterior the Green representation has positive derivative of $G_r$ into the fluid, by the opposite orientation of the fluid's outward normal. The surface Jacobian cancels the denominator in the speed. At the observation graph the physical normal derivative introduces one factor $r^{-1}$. Thus
$$
 \gamma\cdot D\mathcal F(0)f=-\int f(y)B_\gamma(y)\,dy,\qquad
 B_\gamma=\frac Qr\,\partial_n W_1
                    -I\,\partial_n(W_2/r)                        \tag{E6}
$$
on the scaled support. The observation and its full germ are fixed in this differentiation.

The following bounds hold uniformly. The sizes denoted by $e^{C L}$ can have different fixed constants at different occurrences.
 
* On any fixed half-shell bounded away from zero inside scaled radius four, $W_1$ solves the homogeneous equation and has zero graph value. It and its holomorphic extensions on smaller fixed neighborhoods are bounded by $e^{CL}$. Use the separated bound of §1, then §2 in the first variable and the Cauchy coefficient bound on the graph, and finally §2 in the other variable. The number of rows is polynomial in $L$. The inner radius of the shell may be any sufficiently small **fixed** number, with constants depending on it.
* On a full half-ball about zero, $W_2/r^3$ solves the homogeneous equation, vanishes on the graph and has the same type of bounds through the graph, this time including the pole, by (E5) and §2 successively in the two variables.
* The two scaled real fields $\Re(\eta U_A(P+rX))/r^2$ and $\Im(\eta U_A(P+rX))/r$ are uniformly bounded in a fixed smaller scaled half-ball containing the support. This follows from the uniform physical $C^2$ bound, the wall trace and (E1), which gives zero real gradient at $P$. Taylor bounds at a boundary point can be taken in flattened coordinates. By §2 their normal derivatives $Q/r$ and $I$ have bounded holomorphic extensions on fixed local disks including a disk about zero. In particular
$$
          Q(u,s)/r=u+O((|u|+|s|)^2)
$$
on a small fixed complex disk, uniformly. This uses the actual real projection as a real solution before continuing it. No complex-variable real-part operation is used.

These statements already prove the upper estimate and bounds $C_j e^{C L}$ for the actual density on compact subpatches in fixed $C^j$ norms, with a common $C$, by Cauchy estimates. They also show that
$$
                     T=I\,\partial_n(W_2/r)
$$
is holomorphic on a fixed full disk about zero with exponential bound. In particular a possibly nonzero imaginary pressure at zero costs no negative power of $r$. This does not warrant dropping $T$ at large orders.

## 4. Lower bound by regular Cauchy data and a small hemisphere

Fix any smaller nonempty open subpatch with compact closure. We prove
$$
                 \sup_{\text{subpatch}}|B_\gamma|\ge e^{-C L}.    \tag{E7}
$$
If it fails, take a sequence of allowed $r,L$, bases and unit vectors for which $B_\gamma$ is negligible on that subpatch in the sense of §2. In every fixed closed subannulus of $0<|y|<3$ the identity
$$
                  (Q/r)\partial_n W_1-T
                       \quad\text{is negligible}                  \tag{E8}
$$
holds on fixed small complex neighborhoods by §2, using finite chains covering the intervening real graph annulus. We **do not** propagate this assertion through $y=0$.

Use a small fixed complex polydisk about zero where $Q/r$ and $T$ are holomorphic and
$$
                    Q(u,s)/r=(u-\zeta(s))D(u,s)
$$
with $D$ holomorphic, bounded and bounded away from zero, $\zeta(s)=O(s^2)$ holomorphic and real for real $s$. Indeed $\partial_u(Q/r)$ is uniformly close to one there and the expansion at the origin is uniform. The zero follows by contraction in $u$ at fixed $s$ on a sufficiently small disk, and $D$ is the integral of the $u$ derivative along the segment from that zero.

For $s$ in a small fixed real interval of **positive** values, $(\zeta(s),s)$ is in a fixed real subannulus. Thus $T(\zeta(s),s)$ is negligible by (E8). This single-variable holomorphic function has exponential bound on its full disk. Propagate through zero in this regular function by §2. It is negligible on a smaller fixed disk. Hence
$$
             J(u,s)=\frac{T(u,s)-T(\zeta(s),s)}{Q(u,s)/r}
$$
is holomorphic and bounded by $e^{C L}$ on a fixed smaller polydisk, by the same divided-difference formula. The subtraction is essential. Simply using $T/(Q/r)$ could introduce a pole.

Solve the regular local Cauchy problem with zero cap value and normal derivative $J$, obtaining $Z$ on a fixed ball about zero by §2 with exponential bound. Choose $\sigma>0$ small enough that all such Cauchy constructions are regular on the closed ball of radius $4\sigma$, including the monomial tests below. Choose it also small enough that $|Q/r|$ is bounded below by a fixed positive number on a small uniform neighborhood of $(u,s)=(\sigma,0)$. The choice is possible by the uniform linear term. At this patch (E8) and the subtraction formula show that $\partial_n(W_1-Z)$ is negligible on a smaller complex graph neighborhood. The trace itself is zero. The analytic Cauchy estimate of §2 shows that $W_1-Z$ is negligible in an interior ball there. Analytic propagation around the fixed small hemisphere
$$
          \Sigma=\{|X|=\sigma,\ a>g(y)\}
$$
makes the difference and its first derivatives negligible throughout $\Sigma$, up to its edge by analytic extension across the graph. This uses only an annular shell bounded away from the pole, for instance $\sigma/3<|X|<3\sigma$, with the unit-order observation annulus joined to it as in (E8). Uniform chains exist by flattening and the uniform small slope of $g$, with fixed interior and through-graph analytic radii on smaller sets. The hemisphere may be very small. No estimate assumes that analytic continuation from a radius of order one automatically gives a regular field on the unit hemisphere.

For every $|\tau|\le L$ let $p_\tau$ be the regular local Cauchy solution with zero cap value and normal derivative $y^\tau$. Its data on the fixed complex disk cost at most an exponential in $L$, so it has that bound with first derivatives on $\Sigma$. Green representation with the **real** Green kernel in this local domain has only the spherical part since the graph traces are both zero. Applying $\sum\gamma_\beta\mathcal J_\beta$ to it is permitted by separation of $\Sigma$ from the observed point. Using the radial outward derivative $\partial_R$ on the sphere gives
$$
 \gamma_\tau
       =\int_{\Sigma}(W_1\partial_R p_\tau-p_\tau\partial_R W_1)\,dS .
$$
Replacing $W_1$ by $Z$ costs negligible error uniformly in $\tau$. The resulting integral is zero by Green's identity for two regular solutions on the cap with zero graph values. Thus every $\gamma_\tau$ is negligible. Their number grows only quadratically, contradicting unit norm. This proves (E7).

## 5. Continuous inverse and finite shape payment

Choose a fixed nonnegative $\chi\in C_c^\infty(\mathcal A)$ at least one on a neighborhood of the closure of the subpatch of §4. Write $B$ for the column of scalar row densities in (E6) and put
$$
          \Gamma=\int\chi B B^{\mathsf T},\qquad
                 Rz=-\chi B^{\mathsf T}\Gamma^{-1}z .
$$
The first derivative upper bound on $B_\gamma$ preserves half of the lower bound (E7) on a disk of radius at least $e^{-CL}$, after enlarging $C$. Thus $\gamma^{\mathsf T}\Gamma\gamma\ge e^{-CL}$ uniformly over unit vectors. The formula gives the continuous right inverse in (E3). The $C^j$ bounds follow by the common analytic estimates on the support and fixed derivatives of the cutoff. Smooth variation of the kernels and their required traces at fixed separated points follows by the inverse perturbation argument of §1 and local regularity, with the poles separated from the observation chart of the other variable. Equivalently the differentiated Green kernel can be recovered by duality with separated loads and the uniform interior and graph estimates in §1–2. This gives continuity in smooth families, with no eigenvector or variable minor selection.

For some fixed integers $s_*,J_0$ the following second derivative estimate holds for smooth real heights:
$$
 \|D^2\mathcal F(f)[g_1,g_2]\|
       \le r^{-J_0} e^{C_0 L}\|g_1\|_{C^{s_*}}\|g_2\|_{C^{s_*}},
                       \qquad \|f\|_{C^{s_*}}\le c r^{s_*}.        \tag{E9}
$$
To check this, an ambient vertical cutoff realizes the chart by a diffeomorphism with small fixed $C^{s_*}$ displacement when $c$ is small. One may use a cutoff in a collar of thickness comparable with $r$. Every physical derivative of the cutoff or of the scaled height costs at most a factor $C/r$. Thus the fixed-order inverse bounds persist and the material stays legal. Differentiating the zero trace at fixed horizontal variables, the first variations $V_i$ have data $-g_i(Y/r)\partial_a U_f$. The mixed Eulerian second derivative has data
$$
    -g_1(Y/r)\partial_a V_2-g_2(Y/r)\partial_a V_1
                    -g_1(Y/r)g_2(Y/r)\partial_a^2 U_f
$$
on the displaced graph, all vertical derivatives now in physical coordinates. All variations are outgoing. To control the mixed derivative in $H^1$ it suffices to bound these data in $C^1$ via a lift. This uses the first variations in $C^2$ and the total in $C^3$ or higher fixed norm. Estimate the total first in the fixed order required for those first-variation data, then the first variations and then the mixed derivative, by the local procedure of §1. This takes only finitely many derivatives, fixing $s_*$ large enough throughout. Only fixed powers of $r^{-1}$ occur. On the unchanged inner chart $|X|<1/2$ in scaled variables one consequently has a sup bound for the mixed variation on a smaller chart with at most a further fixed power of $r^{-1}$ by the local homogeneous estimates. The original **analytic** cap is still present on this smaller chart. Section 2 then gives all its normal Taylor coefficients up to $L$ at cost $e^{C_0 L}$ times a fixed power, including $r^{-1}$ for the physical normal derivative. This proves (E9) without any assumption of analyticity on the newly displaced annulus.

Write $f=Rt$. The derivative of $t\mapsto\mathcal F(Rt)$ is the identity at zero. Its second derivative is bounded by $r^{-J_0} e^{C_2 L}$ by (E9) and (E3). Take $J,C'$ sufficiently large so the ball $|t|\le2|z|$ lies in the permitted region of (E9) and the derivative differs from the identity there by at most $1/2$ whenever (E4) holds. Then
$$
                  t\longmapsto t+z-\mathcal F(Rt)
$$
is a contraction of that ball into itself. Its fixed point, obtained from zero by iteration, depends continuously on the data and old material by uniform geometric convergence. This includes $z=0$ by the norm bound. Equation (E3) now yields (E4).

All large-order estimates used only the fixed local graph in scaled coordinates, a fixed finite covering of scaled sets and fixed physical bounds. In particular the power $J$ is independent of angular or Taylor order. The theorem does not provide a bound on the actual residual in the coordinates (E2). That must be supplied separately in any iterative use.
