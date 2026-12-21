# A real pressure moment bound at the scale of (10)

MT author manuscript, physical exterior problem. The estimates concern finite blocks of true shape derivatives and a local nonlinear inverse. They do not assert existence of a sequence of materials solving (9). The cap estimates used below are proved in edge-critical.md §§2–3. The endpoint uniqueness theorem itself is not assumed.

## 1. Quantifiers and normalization

Fix the true legal smooth material, real $K>0$, the prescribed incident plane with coefficient one, and a fixed $|\eta|=1$. Write $P=0$ in local coordinates $(a,y)\in\mathbb R\times\mathbb R^2$, $a$ along the normal into the fluid, and let the true fluid near zero be $a>h(y)$, $h(0)=0,\ dh(0)=0$. Translation of coordinates does not change the phase of the incident experiment. Assume (10) at zero with fixed $\alpha>0$ and constants. Set
$$
 b_N=[N\log(e+N)]^{1/\alpha},\qquad h_r(y)=h(ry)/r .
$$
The two real vertical derivatives on the actual wall are
$$
 q_1(y)+i q_2(y)=\eta\,\partial_a U(h(y),y).
$$
They are the complex normal pressure times $\eta/\sqrt{1+|\nabla h|^2}$. Require the following local conditions at the base material.

* The first nonzero homogeneous Taylor term of $q_1$ has degree $\ell$ and is $P_\ell$, a real nonzero constant times a product of $\ell$ real linear forms. Repetitions are allowed. This includes a nonzero value or any simple zero.
* The order of $q_2$ is at least $\ell-3$, automatic for $\ell\le3$. The two phases need not have the same order, zero set, or derivative.

Take **any fixed nonempty open patch** $\mathcal A\subset\{1<|y|<2\}$. For a real height $f\in C^\infty_c(\mathcal A)$ deform the wall vertically to $h(y)+f(y/r)$, leaving the other points fixed. These are heights in physical units. Use a scalar multiplier when taking derivatives. The wall near zero itself stays fixed. On scaled fields $w(a,y)$ put
$$
 J_\beta(w)=[y^\beta](\partial_a w)(h_r(y),y),\qquad |\beta|<N ,
$$
where brackets mean the Taylor coefficient at zero, with factorials divided out. For a physical field $U$ write $U^r(X)=U(rX)$. Thus $J_\beta(U^r)$ is $r^{|\beta|+1}$ times the unscaled coefficient. The map of interest is
$$
 \mathcal F_{r,N}(f)=r^{-\ell}
       \big(J_\beta(\Re[\eta(U_f^r-U^r)])\big)_{|\beta|<N}.            \tag{D1}
$$
Here $U_f$ solves the actual exterior problem on the deformed material. No variable incident field, auxiliary angular illumination, or interior standing wave is used.

**Theorem.** There are $C,\epsilon_0>0$ and $N_0$ such that for all $N\ge N_0$ and **all** $0<r\le\epsilon_0/b_N$,
$$
 \begin{aligned}
 \|D\mathcal F_{r,N}(0) f\|_2 &\le e^{CN}\|f\|_\infty,\\
 D\mathcal F_{r,N}(0)R_{r,N}z&=z,\qquad
 \|R_{r,N}z\|_{C^j(\mathcal A)}\le C_j e^{CN}|z| \quad(j=0,1,\ldots).
 \end{aligned}                                                    \tag{D2}
$$
The output norm is Euclidean. The same linear right inverse works at every fixed smoothness order and takes values supported in one fixed compact subset of $\mathcal A$. The constants in (D2) are independent of how small $r b_N$ is within this interval. There is no uniformity over arbitrary walls or arbitrary patches. Uniformity for compact families is described below.

For some fixed integer $J$ and a larger $C$, any $z$ with
$$
                      |z|\le r^J e^{-CN}                           \tag{D3}
$$
is achieved exactly by (D1) with height norm $\|f\|_{C^j}\le C_j e^{CN}|z|$ in scaled tangential coordinates. In using this statement the radius can be decreased with a separate constant in the exponent. All old coefficients included with target zero are then preserved as exact equalities. A fixed finite number of extra physical observables may also be included under the explicit hypotheses of §6. No rank claim for an arbitrary set of extra rows is made.

In particular this is a bound on gain **after** imposing all earlier pressure coefficients. It is stronger in that respect than a pointwise singular-kernel scaling for a single row. The radius and sensitivity are separate estimates. Infinitely many separate inversions do not suffice to solve the prescribed all-order problem.

## 2. Physical Green function and the real dual

Here are the exterior estimates needed in the proof. Use the outgoing Green function $G$ with $(\Delta+K^2)G(\cdot,X)=-\delta_X$ and zero Dirichlet trace. Its reciprocity is the bilinear Green identity with outgoing-outgoing flux tending to zero. The same identity gives the physical Dirichlet formula with **positive** derivative of $G$ in the material-to-fluid normal, since the outgoing domain has the opposite outward normal. The Eulerian derivative has data $-f(y/r)\partial_a U$ by differentiating the vertical graph condition at fixed $y$ and is outgoing since the incident field stays fixed.

For completeness the solution operator can be taken on a large truncated exterior with its exact outgoing spherical boundary operator. In spherical harmonics of degree $l$ at radius $R$ this operator has multiplier $K(h_l^{(1)})'(KR)/h_l^{(1)}(KR)=-(l+1)/R+O(1)$. Indeed the outgoing radial solution is a constant times
$$
 \frac{e^{it}}{t}\sum_{j=0}^{l}\frac{i^j(l+j)!}{j!(l-j)!(2t)^j},
$$
as follows by substitution into the radial equation. Dividing the sum by its last term gives coefficients of $(-it)^m/m!$ equal to $\prod_{j=0}^{m-1} 2(l-j)/(2l-j)$ for $m\le l$. They tend to one and are bounded by one, giving convergence to $e^{-it}$ with first derivative on compact intervals. The outgoing radial solution has no positive real zero by its Wronskian with its conjugate. This proves the multiplier estimate. On $H^1$ functions with zero material trace the truncated form is coercive plus compact by the compact volume and $L^2$ trace embeddings, taking the positive multiplier $(l+1)/R$ in the coercive form for $-\Delta$. Its kernel is zero by outgoing flux and continuation. Thus the inverse has fixed $H^1$ bounds for volume loads in the dual space, and for wall data using a lift. The Green function is obtained for interior poles by subtracting the outgoing solution with free-kernel trace from the free kernel.

These estimates persist in bounded smooth charts and on smooth compact families of legal domains, by pulling back with local diffeomorphisms fixed at the outer sphere and using continuity of the inverse. For the physical total use the known incident term at the outer sphere. All fixed local smooth norms up to a homogeneous wall on smaller charts are controlled by local $L^2$ norms and smooth bounds on the chart and data. One proof flattens the graph, lifts smooth data by constant extension with a cutoff, uses the energy estimate on a smaller half-ball, then differentiates tangentially by difference quotients with zero trace and recovers two normal derivatives from the equation. Iteration followed by Sobolev embedding costs finitely many coefficient and data derivatives at each fixed order. This uses only fixed orders. Large orders at the observed point are treated separately in §3. The same pullback argument differentiates the solution in each smooth shape parameter since the pulled-back form and forcing are differentiable there and the inverse has a convergent local perturbation series. Thus the differentiated boundary condition and outgoing solution just used agree with the actual exterior derivative.

Write $G_r(X,Y)=rG(rX,rY)$. On fixed bounded separated sets in the scaled variables, including approach to the local wall, $G_r$ has uniform bounds at all fixed derivative orders. Indeed a scaled source $g$ with $L^2$ norm one in such a bounded set corresponds to $r^{-2}g(\cdot/r)$ with physical $L^{6/5}$ norm $O(r^{1/2})$. The preceding inverse and the $H^1$ to $L^6$ embedding give uniformly bounded scaled $L^6$ norm and Dirichlet energy for its solution. Local homogeneous estimates away from the load give bounded evaluation and bounded differentiated evaluation. By duality these are $L^2$ bounds for the kernel in the load variable. Use the homogeneous equation in that variable (reciprocity) and smaller separated charts for the uniform kernel bounds.

There is an improvement for $G_r^I=\Im G_r$. On any fixed scaled chart, including the diagonal,
$$
                      \|G_r^I\|_{C^j}\le C_j r^3 .                 \tag{D4}
$$
In physical coordinates Green's identity for $G(\cdot,X)$ and $\overline{G(\cdot,Y)}$ gives $2i\Im G(X,Y)$ as the enclosing-sphere integral of
$\overline{G(Z,Y)}\,\partial_\nu G(Z,X)-G(Z,X)\partial_\nu\overline{G(Z,Y)}$. Both factors are smooth functions of their respective arguments up to the wall, with zero trace there. This extends the imaginary part smoothly through the diagonal and gives one factor $r$ from each variable, besides the scaling factor. Fixed derivatives in scaled variables keep these factors. This step retains the finite outgoing response of the other phase.

For a unit real coefficient vector $\gamma=(\gamma_\beta)$ set
$$
 W(Y)=\sum_{|\beta|<N}\gamma_\beta J_\beta^X G_r(X,Y),\qquad
 \mathcal N_h=\partial_a-\nabla h_r\cdot\nabla_y
$$
with $\mathcal N_h$ evaluated on the scaled graph. For $W_1=\Re W,\ W_2=\Im W$, and $Q_i(y)=r^{-\ell}q_i(ry)$ the paired derivative of (D1) is
$$
 \gamma\cdot D\mathcal F_{r,N}(0)f
          =-\int f(y) B_\gamma(y)\,dy,\qquad
 B_\gamma=Q_1\mathcal N_h W_1-Q_2\mathcal N_h W_2 .               \tag{D5}
$$
Indeed $\mathcal N_h$ includes the surface Jacobian, $G_r$ supplies the scaled Dirichlet kernel, and $J_\beta$ is taken at unchanged wall points disjoint from the shape support. In particular the last term in (D5) is not discarded.

## 3. Estimates on a sequence of scales

We give the estimates on arbitrary sequences
$$
           N\longrightarrow\infty,\qquad r b_N\longrightarrow0 .
$$
A bound $e^{O(N)}$ will be called exponential, and an error is called negligible here if it is at most $e^{-L N}$ eventually for **every** fixed $L>0$. Products by exponential quantities and fixed positive powers of negligible errors preserve negligibility. None of these terms refers to machine precision. An estimate of the form $e^{O(N)}$ for an upper bound, or $e^{-O(N)}$ for a positive lower bound, along all such sequences gives some uniform constants in (D2). Otherwise for each $j$ one could choose $N\ge j$, $r b_N\le1/j$ violating the estimate with exponent $j$. We will in particular never absorb a negative power of $r$ into an exponential bound without an explicit compensating estimate.

Work in fixed bounded scaled charts. The radii, even very large ones, are chosen independently of $r,N$. A function holomorphic on a fixed complex ball with exponential bound and negligible on a real open box is negligible on fixed smaller complex neighborhoods along a fixed compact path of such balls. Locally scale a real box down to a sufficiently small box inside the known ball. Truncate the Taylor series at order $\lfloor C_*N\rfloor$. The degree-$l$ polynomial comparison on a complex ball with a comparable real box costs $C_1^{l+1}$ by the tensor Chebyshev argument in edge-critical.md §3. Make the fixed box small enough that this cost times the Taylor tail still decreases geometrically in $l$. For any desired decay choose $C_*$ large, using the negligible real error against the polynomial factor. This proves the first step. Iterate along a finite cover, using Cauchy's formula for fixed derivatives on smaller balls. The same proof with a finite smallness parameter gives a bound $C M^{1-\theta}\delta^\theta$ with $0<\theta<1$ from upper bound $M$ and real-box error $\delta$ on fixed smaller sets, by taking degree a small multiple of $\log(M/\delta)$.

### 3.1. Polynomial graph and jets

Put $g=T_{2N-1}h_r$. On any fixed complex coordinate ball $g=O(r)$ with all fixed derivatives on a smaller ball. On the real chart, $h_r-g$ is negligible even after multiplication by $r^{-J_0}$ and any fixed number of differentiations, for each fixed $J_0$. Indeed the sup error on a ball of fixed radius $R$ is bounded by $C r^{-1}(C_R r b_{2N})^{2N}$. Any fixed power $r^{-s}$ is absorbed by lowering $2N$ in that last power by $s$ and paying a polynomial in $N$. Complex bounds follow by polarization and summation as in (A3).
 Derivative errors follow on smaller real boxes by finite differences and the bounded fixed higher derivatives of $h_r,g$ (for example interpolate one derivative at a time using a bound for two derivatives). The compensated estimates survive these operations.

Let $w$ solve the scaled equation $\Delta w+(Kr)^2w=0$ on the true side of a fixed chart, zero on the graph, with exponential bound. The chart may be a ball or a shell meeting the wall. There is a solution $w^c$ for the graph $g$ in that chart after a fixed shrink, zero on $g$, holomorphic through it on fixed smaller neighborhoods, with exponential bounds and negligible differences in all fixed derivatives on the real side, including comparison of traces on the two graphs. Even after multiplication of these errors by any fixed power $r^{-s}$ they stay negligible if the original field has exponential bound.

Here and below graph comparison can be made by evaluating the extension of $w^c$ at the actual real points. To construct it, first shrink away from artificial boundaries so all fixed derivatives of $w$ are bounded exponentially there by the fixed-order estimates. Extend $w$ across the true wall by a finite normal Taylor extension of order at least three. On the domain cut out by $g$ the residual in the equation is bounded by the graph discrepancy times an exponential, as is the trace on $g$. Solve the homogeneous equation there with the extension as boundary datum minus its trace on $g$ extended back into a collar. The collar extension is constant in the vertical variable times a smooth cutoff. In a shell keep that collar thinner than a fixed small fraction of the inner radius so it stays in the comparison charts near the graph. The corrected datum is zero on $g$. Comparison on the bounded Dirichlet domain is valid since $Kr\to0$, by extension by zero, Poincaré and the positive-part test. A positive constant times $C-|X|^2$ with $C$ larger than the squared outer radius bounds the correction in supremum as in (A4). The analytic extension follows by the analytic half-ball estimates (A5) and interior estimates, on a fixed shrink. In particular the coefficients after flattening have uniform holomorphic bounds and their principal perturbation is small since $g=O(r)$. Overlapping analytic extensions agree by their common real interior on a sufficiently small tubular neighborhood. Differences at points in the discrepancy strip have the same small bound by the zero traces and a first derivative bound. Fixed higher derivatives of differences then follow by real interpolation in a smaller closed true chart, using the analytic extension of the cap there. This proof uses no high-order bounds on the real wall off the observation point.

When the chart contains the origin the comparison also holds for all graph coefficients $J_\beta$ up to order $N-1$, using $g$ for $w^c$. In particular
$$
 \max_{|\beta|<N}|J_\beta(w)|\le e^{O(N)},\quad
 \max_{|\beta|<N}|J_\beta(w)-J_\beta^g(w^c)|
                      \ \text{is negligible}.                     \tag{D6}
$$
Here is the large-order detail. Set $n_j=2^{j+1}N$ and $s_j=b_{2N}/b_{n_j}$ for $j\ge0$, and repeat the caps at scales $s_j$ within the scaled chart with graph polynomials of orders $n_j-1$. Consecutive ratios have a positive lower bound and upper bound below one. After scaling to these caps the error parameter $r s_j b_{n_j}=r b_{2N}$ is unchanged. The comparison above gives an exponential cap bound times
$$
            (C r b_{2N})^{c_1 n_j}
$$
for the error, with $c_1>0$ fixed. Powers of $s_j^{-1}$ or $(r s_j)^{-1}$ introduced in rescaling are absorbed here by reducing $c_1$, as $s_j^{-1}\le C e^{Cj}$ and $(r s_j)^{-1}=b_{n_j}/(r b_{2N})$. Comparing consecutive caps on a common real box and then its complex shrink by the polynomial estimate gives the same form of bound with a smaller $c_1$. The initial cap is the preceding $w^c$, or an equally accurate one differing on a smaller complex ball by a negligible amount. Consecutive graph polynomials agree in jet to order $2N-1$. Hence in estimating changes of the coefficients $J_\beta$ one can compose both continued fields with the next graph polynomial before applying Cauchy bounds. This costs at most $(C/s_j)^{N+1}$ including the vertical derivative, uniformly absorbed in the geometric sum because $n_j=2^{j+1}N$ and $\log(1/(r b_{2N}))\to\infty$. The fixed-order limits as $j\to\infty$ are the true coefficients by the real comparison with fixed derivatives at the origin. This proves (D6), including the option of a fixed extra loss $r^{-s}$ in its error. Exponential bounds for single coefficients and all derivatives of fixed order follow without differentiating the true wall to uncontrolled orders. Cauchy estimates alone at a single scale would not prove the second part of (D6).

### 3.2. Applying the estimates

Use (D6) in the pole variable of $G_r$ on charts separated from a fixed real half-shell in the other variable. Thus $W_1$ is exponentially bounded on each such scaled half-shell, with zero wall trace. By (D4), $W_2/r^3$ is exponentially bounded on every fixed scaled ball and is smooth through the pole. Both solve the homogeneous scaled equation on their respective sets. Their fixed-order derivative estimates on smaller charts follow also from the equation. Obtain analytic caps $W_1^c$ on a shell containing the unit hemisphere and the annulus of observation, and $W_2^c/r^3$ on a full cap as large as required. All use the same polynomial $g$. We may take the latter holomorphic on any required fixed complex ball about zero by starting on a sufficiently larger real ball. These balls and shells are fixed before the limit.

Similarly $Q_1$ and $r^3Q_2$ have analytic approximations $Q_1^c,r^3Q_2^c$ on arbitrarily large fixed complex disks. They are bounded there and the first converges locally uniformly to $P_\ell$. Indeed apply the cap construction to the scaled physical total, then take the vertical derivative along $g$ and use the factors $r^{-\ell-1}$ or $r^{2-\ell}$ required by scaling. On real tangential charts the approximation errors are negligible even after these fixed powers of $r^{-1}$. To check the bounds in complex charts, before division the analytic traces have a uniform bound there by the cap estimates. Approximate the unscaled real derivatives $q_i(ry)$ times $r$ by their ordinary Taylor polynomial to any fixed order $s$, with real error $O_s(r^{s+2})$ plus the compensated negligible error. The real-box to complex estimate of §3 on a smaller disk gives error $O_s(r^{\theta(s+2)})$ plus a negligible error still tolerating the fixed powers. Choose $s$ large before division. The asserted limits and bounds now use just the leading orders of $q_1,q_2$.

Consequently $B_\gamma$ on the real observation annulus is exponentially bounded and is approximated with negligible error by
$$
          B^c_\gamma=Q_1^c\mathcal N_g W_1^c
                        -Q_2^c\mathcal N_g W_2^c ,                \tag{D7}
$$
where $\mathcal N_g=\partial_a-\nabla g\cdot\nabla_y$ on $g$. The second product extends holomorphically to arbitrary fixed complex disks about zero, with exponential bounds, by pairing $r^3 Q_2^c$ with $W_2^c/r^3$. The first product at this stage is needed only in a complex neighborhood of the real tangential annulus. On compact subannuli the bounds on actual $B_\gamma$ in each fixed real $C^j$ norm have the form $C_j e^{C N}$ with a common exponent.

## 4. Recovering the singular real part

We prove a lower bound on the norm of the paired row on any fixed smaller nonempty open patch of $\mathcal A$. To handle extra rows later, allow a subtraction $T_0$ from (D7) holomorphic on arbitrarily large fixed tangential disks with exponential bounds. The claim here is that if $B^c_\gamma-T_0$ is negligible on that patch, then every entry of $\gamma$ is negligible, even when $\|\gamma\|\le1$ in place of equality. We will subtract only finite combinations of smooth physical rows with such approximations.

Set $T=Q_2^c\mathcal N_g W_2^c+T_0$. On the graph annulus we have
$$
                  Q_1^c\mathcal N_g W_1^c-T
                    \ \text{negligible}.                         \tag{D8}
$$
This holds on small fixed complex neighborhoods of every point of the real annulus by §3 and finite chains. The strip need not reach zero. We shall construct a regular analytic conormal $J$ near zero so that $\mathcal N_g W_1^c-J$ is negligible on at least one such patch. Direct division in (D8) would have a pole and would not justify regular continuation.

### 4.1. Division at the projected pressure zeros

If $\ell=0$, $Q_1^c$ stays away from zero on every prescribed fixed complex disk for large $N$. Take $J=T/Q_1^c$. If $\ell>0$, rotate the two tangential coordinates for this division only and write them as $(z,s)$. By the real splitting assumption,
$$
                  P_\ell=p_0\prod_{j=1}^{\ell}(z-c_j s),
           \qquad p_0\ne0,\quad c_j\in\mathbb R .
$$
One can arrange that all $c_j$ are finite. Take a large fixed $S$, and $U$ much larger than $(1+\max|c_j|)S$. Work with $Q_1^c,T$ holomorphic on a neighborhood of $|s|\le S,\ |z|\le U$. First choose the shell for $W_1^c$ large enough that it includes the graph over every point $(c_j,1)$, as well as the observation annulus and the unit hemisphere, with inner radius for example $1/8$. The shell is fixed, regardless of the size of $S,U$. The large disks for $T$ and the pressure are then obtained as above.

For each $s$, $Q_1^c(\cdot,s)$ has exactly $\ell$ zeros inside the $U$ circle counted with multiplicity, by uniform convergence and the argument principle. The monic polynomial $P(z,s)$ with these roots has holomorphic coefficients, given by power sums from the contour integral of $z^j\partial_z Q_1^c/Q_1^c$. It converges uniformly to $P_\ell/p_0$. The quotient $Q_1^c/P$ and its inverse are holomorphic and bounded after a fixed shrink. For instance write the one-variable Cauchy integral of each boundary quotient, removing the matched zeros for each $s$ before application. Define the polynomial of degree below $\ell$ in $z$
$$
  R(z,s)=\frac1{2\pi i}\int_{|\zeta|=U}
    T(\zeta,s)\frac{P(\zeta,s)-P(z,s)}{P(\zeta,s)(\zeta-z)}\,d\zeta .
$$
It has exponentially bounded analytic coefficients in $s$. The Cauchy integral shows that $J=(T-R)/Q_1^c$ is holomorphic with exponential bound on a smaller large bidisk.

In fact the coefficients of $R$ are negligible on $|s|\le S/2$. First take $s$ in a small real interval near one. The contour may be replaced by the union of disjoint fixed small circles around the distinct real roots $c_j$ at $s=1$. Their closed disks are in the neighborhood where (D8) holds. As $N$ increases the polynomial zeros stay inside these circles for that interval, bounded away from the contours. With $T$ replaced by $Q_1^c\mathcal N_g W_1^c$ the local integrals vanish, since $Q_1^c/P$ is holomorphic, and $(P(\zeta,s)-P(z,s))/(\zeta-z)$ is a polynomial. The error is negligible by (D8), also coefficientwise. Propagate in $s$ via §3. This proves the assertion without assuming simple roots.

We conclude on a fixed open patch in the real annulus away from the zeros of $P_\ell$, and a complex neighborhood of a smaller such patch, that
$$
                   \mathcal N_g W_1^c-J
                         \ \text{is negligible}.                 \tag{D9}
$$
The assumption of completely real factors was used to reach every root cluster by continuation close to the real annulus. No result for general complex root directions is inferred.

### 4.2. Continuation of the regular part

There is a regular solution $Z_0$ of the scaled Helmholtz equation on a neighborhood of the closed ball of radius three, zero on the cap and with conormal $J$ there, of exponential size. Here and below use the common graph $g$ where it lies in the stated balls. The size of the available disk for $J$ may be fixed as large as needed. To see the uniform Cauchy estimates, set $t=a-g(y)$. In these variables the equation is
$$
 (1+\nabla g\cdot\nabla g)Z_{tt}
   =2\nabla g\cdot\nabla_y Z_t+(\Delta_y g)Z_t-\Delta_y Z-(Kr)^2 Z .
$$
The vertical data are zero and $J/(1+\nabla g\cdot\nabla g)$, since the conormal of a zero trace multiplies the vertical derivative by that factor. On rescaling a large but fixed input disk to unit size the coefficient bounds after solving for $Z_{tt}$ are uniform, since $g=O(r)$ on the complex disks and $Kr$ tends to zero. If the input analytic norm is $M$, the successive $t$ derivatives at zero satisfy
$$
       \|\partial_t^p Z(0,\cdot)\|_\rho
             \le C M C_0^p p!(1-\rho)^{-p},\qquad 0<\rho<1 .
$$
Indeed for order $p+2$ apply the displayed equation and tangential Cauchy estimates on disks enlarged by $(1-\rho)/(p+2)$. The smaller-order norms incur at most a factor $e$ from the gap shrink. The resulting terms, divided by the target, are bounded by $C(C_0^{-1}+C_0^{-2})$, since at most one additional tangential derivative acts on order $p+1$ and two on order $p$. Thus the Taylor series gives a fixed fraction of the input radius. Constant rescalings of the data do not affect exponential bounds. This also proves the needed uniqueness and local bound for the Cauchy problem on small fixed patches.

Apply the local version to $W_1^c-Z_0$ using (D9) and zero trace. It is negligible in a fixed real ball and by analytic propagation on the whole unit cap hemisphere
$\Sigma_g=\{|X|=1,\ a>g(y)\}$, with first derivatives, including its edge by the analytic continuation through the graph. In detail use the connected real shell with a fixed analytic neighborhood at its wall in the portion inside the large Cauchy ball. Take the patch for (D9) in $1<|y|<2$ and connect to the hemisphere by fixed overlapping balls there. Only a finite cover is needed since $g$ converges to zero and the same fixed complex clearances can be used in smaller charts. No continuation through the actual possibly nonanalytic wall has occurred.

## 5. Recovering all jet coefficients, and the right inverse

For any $|\sigma|<N$ construct a regular cap field $p_\sigma$ solving the scaled equation near the closed ball of radius three, zero on $g$ and with **vertical** derivative $y^\sigma$ there. The same Cauchy estimates apply since on any fixed large disk the monomial costs $e^{O(N)}$. Its scalar coefficients satisfy $J_\beta^g(p_\sigma)=\delta_{\beta\sigma}$.

Compare with a true local solution $p_\sigma^h$ on the ball of radius two cut by the true graph, zero on that graph. One can obtain it by solving with the boundary values of $p_\sigma$ corrected by subtracting its trace on the true graph extended vertically. The correction is negligible since the graphs are negligibly close and $p_\sigma$ is regular with exponential bound. Use the comparison argument of §3.1. Then $p_\sigma^h-p_\sigma$ and all fixed derivatives are negligible on the smaller true chart. In addition
$$
                 J_\beta(p_\sigma^h)=\delta_{\beta\sigma}
                            +\text{negligible error}.              \tag{D10}
$$
Indeed (D6) compares the true jets with those of the cap constructed from $p_\sigma^h$ near the origin. This cap and $p_\sigma$ differ negligibly on a fixed real interior box, hence on a fixed complex ball about zero by §3. Cauchy estimates for their graph derivatives through order $N$ cost only $e^{O(N)}$. All bounds above are uniform in $\sigma,\beta$.

On $\Sigma_h=\{|X|=1,\ a>h_r(y)\}$ Green representation of $p_\sigma^h$ near zero uses just the spherical part because both the Green function and $p_\sigma^h$ vanish on the graph. Use the **real** part of the Green function, which has the same unit pole, and apply $\sum\gamma_\beta J_\beta$ in the observation variable. The spherical integrands are smooth in that variable up to the wall. Therefore
$$
 \gamma_\sigma+\text{negligible error}
       =\int_{\Sigma_h}(W_1\partial_\nu p_\sigma^h-
                           p_\sigma^h\partial_\nu W_1)\,dS.
$$
The difference when using $\Sigma_g,W_1^c,p_\sigma$ is negligible. Indeed the two spherical domains differ by a strip of negligible area by graph convergence and transversality at the edge of the sphere. All fixed derivatives used on the common part agree to negligible error and have exponential bounds.
 Replace $W_1^c$ by $Z_0$ by §4.2. The integral then vanishes identically by Green's identity, since both fields are regular in the entire cap and zero on its graph. Thus every $\gamma_\sigma$ is negligible. This completes the claim of §4.

For the pressure rows alone take $T_0=0$. If there were no uniform exponential lower bound on the supremum of $|B_\gamma|$ on a fixed smaller observation patch, the diagonal sequence of §3 would give negligible $B_\gamma$ for unit vectors. This contradicts §5 since the number of coefficients is only $N(N+1)/2$. The upper bound follows from (D5)–(D7). For precision concerning fixed derivatives, first take the uniform bound $e^{C N}$ for $W_1$ on a slightly broader half-shell and $W_2/r^3$ on a broader true chart, by (D6) and the sequence argument. All fixed derivatives on the smaller patches are bounded by $C_j e^{CN}$ by real local estimates, with this same $C$. The scaled $Q_1,r^3 Q_2$ are bounded in each fixed $C^j$ norm by their real Taylor orders and smoothness. This gives the common exponent in all derivative bounds for $B_\gamma$.

Choose $\chi\ge0$ smooth and compactly supported in $\mathcal A$, at least one on a neighborhood of the closure of the smaller observation patch. The supremum lower bound and the first derivative upper bound give a lower bound $e^{-C N}$ for $\int\chi B_\gamma^2$ for unit $\gamma$, after enlarging $C$. Indeed the value remains at least half the lower bound in a disk of exponentially small radius. With $B$ the column of row densities and $G_*=\int\chi B B^\top$, the right inverse is
$$
                        Rz=-\chi B^\top G_*^{-1}z .
$$
This proves (D2) with real heights in a fixed patch and one exponent for all fixed $C^j$ bounds. In particular a prescribed new scalar coefficient with unit Euclidean size can be produced at cost at most $C_j e^{CN}$ with **all** other coefficients through this order held at zero variation.

## 6. Additional old rows and moving bases

Suppose finitely many further real scalar readouts have derivatives given by
$$
                       -\int f(y/r) k_i(y)\,dy
$$
on this chart, with real smooth density germs. Assume that a fixed invertible real recombination gives leading homogeneous polynomials $P_i$ at finite degrees $d_i$ which are linearly independent as polynomials. This is equivalent to independence of the formal jets of the germs, by elimination in a finite Taylor truncation. Assume also that $r^{-d_i} k_i(ry)$ have analytic approximations on every required fixed complex disk with exponential bound and negligible errors on fixed real disks along the sequences of §3. Normalize the corresponding recombined readout differences by $r^{-d_i-2}$. Then (D2) holds with these extra rows. Indeed their analytic linear combination with coefficient vector of norm at most one can be included in $T_0$ up to sign. After §5 has forced the jet coefficients negligible, the remaining combination must be negligible on the real patch. The independent polynomial limits force its coefficients to tend to zero, contradicting joint normalization. The upper and derivative bounds follow from the fixed real Taylor orders.

Fixed exterior point readouts and their fixed derivatives with positive clearance, and local volume changes, have the stipulated analytic approximation. The former have densities given by multiplication of a true wall derivative by the wall derivative of a Green kernel with separated pole, followed by a real projection. The kernel, differentiated if necessary in its separated variable, solves the homogeneous physical equation with zero trace near the origin. Apply §3.1 to each factor and use the graph polynomial for the elementary surface factors. Fixed powers from returning to physical coordinates and from the normalization are allowed in the errors, and boundedness after cancellation on complex disks follows as in §3.2 by finite Taylor comparison. Local volume in vertical coordinates simply uses constant density. The independence premise must still be checked. A set of old point readouts growing with $N$ or approaching the wall is not covered by this statement.

The same estimates are uniform for compact smooth families of legal bases with common chart, fixed $\ell$, the same order condition on the second phase, the stated splitting, nonzero leading polynomials bounded away from the zero polynomial, uniform (10), and uniform hypotheses for any extra rows. For if a diagonal sequence existed, pass to a subsequence with convergent data, including the leading polynomials and a limiting admissible smooth base. The proof applies with the limiting split polynomial in the division step, choosing coordinates and fixed radii after taking this subsequence. The local exterior inverse bounds used in §2 hold uniformly on such a family. For extra rows this requires fixed degrees and an independent limiting polynomial list. Families in which those degrees change are outside this assertion.

## 7. Nonlinear estimate

For a small vertical displacement supported on the scaled annulus there are fixed integers $s,J_0$ and a constant $C$ such that
$$
 \|D^2\mathcal F_{r,N}(f)[g_1,g_2]\|_2
        \le r^{-J_0}e^{CN}\|g_1\|_{C^s}\|g_2\|_{C^s},
        \qquad \|f\|_{C^s}\le c r^s .                            \tag{D11}
$$
We justify the use of a fixed differentiability order. The graph deformations admit ambient diffeomorphisms by adding the vertical displacement times a fixed smooth cutoff in the normal chart. Their derivatives through any fixed order $s$ are bounded by a constant times $r^{-s}$ times the scaled height norm for the displacement part. A fixed small $c$ in (D11) gives uniform inverse bounds and uniform boundary charts to that order. The pulled-back inverse of §2 gives uniform fixed low-order bounds for the true totals. In physical coordinates the first derivatives have boundary values $-g_i(y/r)\partial_a U_f$, and the mixed second derivative has boundary value
$$
 -g_1(y/r)\partial_a V_{g_2}-g_2(y/r)\partial_a V_{g_1}
             -g_1(y/r)g_2(y/r)\partial_a^2 U_f
$$
on the displaced graph. All are outgoing variations. Each spatial differentiation of a height factor costs at most $r^{-1}$. For example to control the mixed derivative in $H^1$ it suffices to control its displayed trace in $C^1$, hence the first variations in $C^2$ and the total in $C^3$. The fixed-order estimates of §2 give these by using a finite larger order $s$ for charts and data. First solve for the total to the fixed order needed for the first-variation data, then estimate the two first variations, then lift the displayed trace. Only a fixed power of $r^{-1}$ occurs. In scaled variables any further loss to obtain a supremum on $|X|<1/2$ is a fixed power, by local homogeneous estimates on this unchanged true chart. Apply (D6) divided by that supremum bound to estimate all the coefficients through order $N$. This uses (10) only on the unchanged chart around zero. As in §3 the uniform conclusion follows from the absence of a violating sequence. This proves (D11) including the fixed factor $r^{-\ell}$ in (D1). Extra readouts require corresponding finite-power second derivative bounds, which follow in the same way for the fixed exterior points and volume of §6.

Write $f=Rt$ for the right inverse of §5 or §6. The map $t\mapsto\mathcal F_{r,N}(Rt)$ has derivative the identity at zero and on its permitted ball has second derivative at most $r^{-J_0}e^{C_1 N}$ after enlarging constants. For $|z|\le r^J e^{-C_2N}$ with $J,C_2$ sufficiently large, $\{|t|\le2|z|\}$ lies in that ball and the derivative differs from the identity by at most $1/2$ there. The map $t\mapsto t+z-\mathcal F_{r,N}(Rt)$ is a contraction into the ball. This proves (D3), with height bound $2C_j e^{C_3N}|z|$ for the exponent of (D2). Taking $C_2$ larger can pay any prescribed further exponential margin on the height. Thus the argument takes account of readjustment of all the included old rows. It gives no uniform inverse on an unconstrained infinite list.

## 8. Translating the rows to mirror jets in three dimensions

At the fixed crossing the actual zero trace and all real vertical Taylor coefficients through degree $n-1$ determine the full projected field jet through order $n$. Flatten the unchanged graph and solve the differential equation for the two normal derivatives, as in §4.2, now formally on the true smooth wall. This recursively determines the full jet. In particular freezing the pressure coefficients through degree $n-2$ freezes all rows (9) of field degree below $n$. With those data fixed, the possible changes in field degree $n$ are precisely the homogeneous harmonic polynomials of degree $n$ vanishing on the tangent plane. Their normal derivatives there are arbitrary homogeneous polynomials of degree $n-1$ in the tangential variables, by the same recursion for the flat Laplace equation. Thus (D2)–(D3) apply to genuine free Cauchy coefficients, rather than to an assumed independent list of mirror rows.

More explicitly use the coordinates of the question, $t+i x=\rho e^{i\phi}$, edge variable $s$, and $\delta=\theta_E/2$ with the original tangent plane at $\phi=\delta$ modulo $\pi$. A basis of those real harmonic polynomials is
$$
  H_{n,m}=\sin[m(\phi-\delta)]\sum_{j=0}^{\lfloor(n-m)/2\rfloor}
                c_j \rho^{m+2j}s^{n-m-2j},\qquad m=1,\ldots,n ,
$$
where $c_0=1$ and
$$
    c_{j+1}=-\frac{(n-m-2j)(n-m-2j-1)}
                          {4(j+1)(m+j+1)}c_j .
$$
The recurrence is obtained by applying the full three-dimensional Laplacian. The leading longitudinal powers distinguish the $n$ polynomials, equal in number to the dimension of the free normal data.

Taking the mirror-odd part replaces $\sin[m(\phi-\delta)]$ by $\cos(m\delta)\sin(m\phi)$. Equivalently $\partial_x$ at $x=0,t>0$ produces the leading term $m\cos(m\delta)t^{m-1}s^{n-m}$ followed by terms with smaller powers of $s$. Thus the true free image loses exactly the indices $\cos(m\delta)=0$, in particular $m=2\bmod4$ at the right angle. The missing outputs of an affine problem are determined by the already fixed lower jets, the wall Taylor data, and the equation. They need not have the desired value. At a change of degree $n$ with earlier coefficients frozen no free pressure choice can correct the complementary residual. Article edge-orders.md calculates examples of these complementary conditions along a circular seam. It is not enough to count angular indices in a planar slice.

There is no extra superexponential loss on the compatible block at the right angle, in Taylor coefficients. To see this, use spherical $L^2$ norms. The displayed modes of distinct $m$ are orthogonal by angular integration and have the same norm before and after replacing their sine factor by $\sin(m\phi)$. The nonzero $|\cos(m\delta)|$ are at least $1/\sqrt2$. The spherical and ordinary coefficient norms of a homogeneous harmonic polynomial of degree $n$ compare up to $e^{Cn}$. For one direction simply sum the absolute coefficients. For the other, the dimension-$2n+1$ space on the unit sphere has sum of squared values of an orthonormal basis constant by rotation invariance, hence the supremum costs at most $\sqrt{(2n+1)/(4\pi)}$ over the $L^2$ norm. Real polarization or polynomial coefficient comparison then costs at most $e^{Cn}$. Recovering a flat odd harmonic polynomial from its plane derivative $P$ uses the series $\sum_{j\ge0}x^{2j+1}(-\Delta_{\parallel})^j P/(2j+1)!$. The falling factorials divided by $(2j+1)!$ and the binomial expansion of the Laplacian cost at most $e^{Cn}$. These facts give the asserted bound in either pressure or mirror coordinates on the free image. At arbitrary angles one must additionally divide by the smallest **nonzero** relevant $|\cos(m\delta)|$.

## 9. What a critical flat annulus can pay

If the graph perturbation preserves the complete Taylor jet at zero and both graphs satisfy (10) with common constants, then on $r<|y|<2r$ the height has bound
$$
                 A(r)=C\exp[-c r^{-\alpha}/\log(1/r)] .            \tag{D12}
$$
Indeed use the difference of the two remainders and choose the integer part of $\delta r^{-\alpha}/\log(1/r)$ for sufficiently small $\delta$, using $n!\le n^n$. Conversely this sort of bound near zero for a flat perturbation implies the required remainder estimate with enlarged constants. To verify it, put $t=1/|y|$ and maximize $t^n\exp(-c t^\alpha/\log t)$ at large $t$. The logarithmic derivative implies $t^\alpha/\log t\le C n$ at an interior maximum after increasing the fixed starting threshold. By monotonicity $t\le C(n\log(e+n))^{1/\alpha}$, and $n^n\le e^n n!$ gives the estimate. Pointwise decay alone would not guarantee that an infinite sum of changes is smooth. For summable constructions the fixed derivative costs still matter.

At $r=\epsilon/b_N$ with fixed $0<\epsilon\le\epsilon_0$, (D12) has exponential scale in $N$, with constants depending on $\epsilon$. Taking the exponent of the allowed height sufficiently large in §7 preserves a bound of this type. A normalized output of size $e^{-C' N}$ is attainable in the full pressure problem for a sufficiently large $C'$ at this radius. Indeed $r^{-J}$ is only polynomial up to logs here. Each fixed derivative of the physical height costs at most $C_j r^{-j} e^{CN}|z|$. With an exponentially small normalized target, chosen sufficiently small compared with the inverse loss, these costs are summable along geometrically increasing orders. With disjoint supports, or bounded overlap, (D12) can be kept uniform. Equations (D2) and (D12) also give the converse size constraint for a single linear step: even without preserving any old rows, a physical pressure Taylor coefficient of degree $n-1$ can change by at most
$$
             C e^{C N} r^{\ell-n}\exp[-c r^{-\alpha}/\log(1/r)]
                 \quad(1\le n\le N).                             \tag{D13}
$$
The corresponding ordinary derivative includes its multi-index factorial. If both total real and imaginary pressure orders are known along a uniformly admissible interpolation, the derivative bound integrates. More conservatively, along small smooth graph changes on this annulus with fixed compact geometric bounds the same estimate with $\ell=0$ on the right follows just by (D6) on the unchanged inner chart and a fixed bound on physical pressure in (D5).

### A check on passing to the next block

Here is the loss in a straightforward induction using these estimates. Fix $\gamma>1$, let $N/L\to\gamma$, $S=\epsilon/b_L$, $r=\epsilon/b_N$, with $\epsilon$ sufficiently small for $S b_N\le\epsilon_0$. Suppose the step at $S$ had height at most $e^{-B L}$ and assume uniform base and interpolation bounds as above. The difference it creates in degrees $L<n\le N$, now measured at $r$ in the normalization of (D1), has upper bound
$$
           C r^{-J_1} e^{C_1 N} e^{-BL}(r/S)^{L+1}.              \tag{D14}
$$
Indeed the degree-$n$ coefficient at $r$ is $(r/S)^n$ times its coefficient at $S$. Apply the upper estimate through order $N$ there and allow the fixed factor $r^{-\ell}$ and polynomial row count. This concerns the *contribution of that step*, independent of the rest of the residual. Passing between the free pressure and compatible mirror blocks can cost another exponential.

To infer from this majorant alone that a height of at most $e^{-BN}$ suffices at the next step using the inverse bound $e^{C_2 N}$, one would need, at exponential order,
$$
        \frac{\log\gamma}{\alpha}
                      \ \ge\ B(\gamma-1)+(C_1+C_2)\gamma .         \tag{D15}
$$
Here $r/S\to\gamma^{-1/\alpha}$, and the fixed powers and row count cost only $e^{o(N)}$. In particular for $B\ge1/\alpha$ this sufficient comparison fails even without the two exponential losses. At $\gamma=1+\delta$ the gain in the left side is at most $\delta/\alpha$, whereas a fixed inverse loss remains. A smaller actual residual, shared cancellation, or a different joint solve is not ruled out. This is a failure of the stated **majorant argument**, not a lower bound on the residual of a true iterate or an obstruction to any matched material. Neither compatibility of the missing rows nor sufficient smallness of the remaining right-hand sides has been obtained from (D2).
