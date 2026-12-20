# At one smooth crossing point, when must a convergent formal wall be the true exposed wall?

**Author result for the original single-plane CB problem.** Fix any $k>0$ and unit $d$, the sole coefficient-one wave $p=e^{ikd\cdot X}$ and the full complex FF4 column for the [original legal materials](../problem.md). We give a local necessary condition for matching at an exposed orthogonal crossing. There is no reflection, rotational, analyticity, or incidence alignment requirement on the actual walls. The estimates imposed at *one* point do not give a decision on general CB.

## 1. The point test

Suppose $A,B$ give the same column. Let $P$ be a transverse seam point with local common exterior sector in the unbounded common component $E$. Suppose $N_A(P)\cdot N_B(P)=0$. Place $P$ at zero, let $x$ be distance coordinate along $N_A(P)$ pointing into $G_A$, and $Y\in\mathbb R^2$ tangential. Write $\partial A$ as $x=h(Y)$ near zero and $T_{N-1}h$ for its Taylor polynomial at **zero** through degree $N-1$. Assume, on one fixed disk, for every positive integer $N$,
\[
    |h(Y)-T_{N-1}h(Y)|
           \le C^{N+1}N!\,(\log(e+N))^N\, |Y|^N .                           \tag{G1}
\]
No neighboring point is required to have this property. In particular no bound on derivatives of $h$ with varying order on that disk is assumed. A Gevrey-2 wall near the point suffices. The formal series of $h$ need not converge.

Suppose the graph of $\partial B$ over its tangent plane has a Taylor series at $P$ with positive convergence radius. Let $S$ be the **sum germ**, an analytic surface. There is no requirement on the rate of flatness of the true $B$ graph relative to $S$. Then

* $U_A$ is exactly zero on the connected local part of $S$ in $G_A$ adjacent to the crossing.
* The exposed $B$ wall equals $S$ on a full one-sided neighborhood of $P$ as a relative graph. Thus if the surface differs there arbitrarily close to $P$, the far fields differ.
* On either [half-turn template](core.md) this also excludes a formal sum surface with zero Gaussian curvature throughout a neighborhood. More generally any independent obstruction on a real exposed patch can be applied to this sum surface.

There is a useful weaker input on $B$. Suppose it has just a **formal analytic transverse arc** through $P$ along $N_A(P)$, meaning a real analytic curve $X(z)=(z,Y_*(z))$, $Y_*(0)=Y_*'(0)=0$, whose formal series lies on the graph of $\partial B$. Then $U_A(X(x))=0$ on that true arc for small positive $x$. If this real analytic arc can be continued within $G_A$ to an unbounded sequence, matching is impossible for the given plane, because $U_A=p+O(|X|^{-1})$ there. The arc need not be a subset of the actual $B$ wall.

Compare [the single exposed ray test](pressure-ray.md). That argument makes **no** quantitative assumption on $A$ but requires a faster-than-critical flat change of $B$ on its exposed side. Here only the Taylor germ of $B$ at one point is used. The case of a plane from [spectrum-point.md](spectrum-point.md), II, also has an alternative comparison hypothesis on $A$ and gives its actual local reflection, which we do not assert for curved $S$.

The proof is by approximation with *auxiliary local analytic Dirichlet problems*, using real errors on shrinking balls. No analyticity of a true solution through the rim, or controlled class of its full jet, is postulated. All approximations are of the true solution at the originally prescribed experiment.

## 2. Small analytic caps and actual real errors

Use $n_j=2^j$, $\ell_j=\log(e+n_j)$ and
\[
            r_j=\delta/(n_j\ell_j),\qquad h_j=T_{n_j-1}h
\]
for a fixed sufficiently small $\delta>0$. The ratios $r_{j+1}/r_j$ are bounded below by a positive constant and above by $1/2$. The following statements hold for large $j$ with positive constants independent of $j$.
\[
\begin{split}
 &\sup_{|Y|\le r_j,\;Y\ \mathrm{real}} |h_j-h|\le C e^{-c n_j},\\
 &|h_j(Y)|\le C |Y|^2 \qquad (Y\in\mathbb C^2,\ |Y|\le 4 r_j).             \tag{G2}
\end{split}
\]
For the first bound use (G1) and $n_j!\le n_j^{n_j}$. For the second, the homogeneous term of degree $m$ has real unit-sphere bound $C^{m+1}m!(\log(e+m))^m$ by (G1) along real rays at zero. Its complex bound costs only another constant to the power $m$ by the polarization formula for the symmetric multilinear form, with cost at most $2^m m^m/m!$ for complex unit arguments. The terms $m=0,1$ vanish. For $2\le m<n_j$ the remaining sum is bounded after division by $|Y|^2$ by a converging geometric series times a polynomial in $m$, since $m\log(e+m)|Y|\le4\delta$. This proves (G2).

Locally write $u=U_A$ and choose a fixed smooth extension $\tilde u$ through the true graph, preserving all boundary derivatives. The extension is only used for estimates. For example one may sum normal Taylor terms on the missing side with cutoffs successively small enough for convergence in each fixed order. Its Helmholtz residual vanishes on the true side and is Lipschitz up to and across the wall. In
\[
              D_j=B_{r_j}\cap\{x>h_j(Y)\}
\]
that residual has size $O(e^{-c n_j})$ by (G2). The same bound holds for $b_j(Y)=\tilde u(h_j(Y),Y)$ by the true zero trace. Solve
\[
         (\Delta+k^2)v_j=0\text{ in }D_j,\qquad
         v_j|_{\partial D_j}=\tilde u-b_j(Y).
\]
This has a unique energy solution by coercivity on the small domains, using zero extension for $H^1_0(D_j)$ and the ball Poincaré inequality. Its graph trace is zero. Moreover
\[
        \|v_j-\tilde u\|_{L^\infty(D_j)}\le C e^{-c n_j}.                     \tag{G3}
\]
Indeed for the real and imaginary differences compare both signs with a sufficiently large multiple of $e^{-c n_j}(2-|X|^2/r_j^2)$. The negative Helmholtz operator on this barrier dominates the residual. The weak comparison follows by testing with a positive part and the same coercivity. This proof uses no high derivatives of the error graph.

## 3. Uniform complex balls for the approximating fields

We verify that $v_j$ extends analytically from its fluid side into the complex ball $|X|<a r_j$ about zero with a bound independent of $j$, where $a>0$ is fixed. Rescale by $r_j$ and flatten the wall by $x=t+g(Y)$ in scaled coordinates, $g(Y)=h_j(r_jY)/r_j$. On a fixed small real half-ball $t>0$ the flattened solution $v$ is uniformly bounded, has zero trace on the flat face and solves
\[
    L v=(1+|\nabla g|^2)v_{tt}-2\nabla g\cdot\nabla_Y v_t+
       \Delta_Y v-(\Delta_Y g)v_t+(kr_j)^2 v=0 .                             \tag{G4}
\]
In the analytic coefficients the squares are ordinary sums of squares. The holomorphic bound in (G2) and Cauchy give bounds $C_0^{m+1}m!$ for derivatives of order $m$ of all coefficients. The principal coefficients differ uniformly little from the identity for large $j$. Smoothness up to the interior of this flat face follows by ordinary tangential difference quotients and (G4) recovering two normal derivatives, iterated locally. More explicitly, the divergence form of (G4) has the same principal matrix and a bounded constant zeroth term. Testing tangential differences against their cutoff squares times themselves bounds their gradients by the previous $H^1$ bounds and coefficient derivatives on a larger half-ball. Tangential differences have zero trace on the flat face. Passing to limits gives $H^1$ for each localized tangential derivative by induction, and (G4) then recovers all remaining derivatives. The initial uniform local $H^1$ bound follows by testing with a cutoff times $\bar v$ and using (G3).

For clarity we give the factorial bound rather than use a qualitative analyticity assertion. For a smooth $w$ zero on the flat face let $\|\cdot\|_r$ denote the $L^2$ norm on the half-ball of radius $r$ there. For $r$ bounded below by a fixed positive number and $r+\lambda$ in a fixed small half-ball,
\[
       \|D^2 w\|_r\le C\bigl(\|Lw\|_{r+\lambda}
           +\lambda^{-1}\|Dw\|_{r+\lambda}+\lambda^{-2}\|w\|_{r+\lambda}\bigr).
\]
Multiply by a radial cutoff between the radii, extend oddly across the flat face and use the whole-space estimate of second derivatives by the Laplacian from Fourier transformation. The odd extension of a smooth zero-trace function is $H^2$ locally, with no measure on the plane in the second derivatives. The small principal error is absorbed, and expanding the cutoff terms gives the estimate.

Fix $R_*$ small enough. For $R_*/2\le r<R_*$, $d_*=R_*-r$ and each derivative of total order $m$ with $p$ normal derivatives we claim
\[
       \|\partial_t^p\partial_Y^\alpha v\|_r
                \le A B^m K^p m!\,d_*^{-m},\qquad |\alpha|+p=m .           \tag{G5}
\]
Choose $K$ large fixed first, then $B$ large and $A$ for the initial orders zero and one. Induct on $m$, and within $m$ on $p$. For $p\le1$ and $m\ge2$ use the second derivative estimate on a pure tangential derivative of order $m-2$, with $\lambda=d_*/m$. The cost of shrinking the gap in previous orders is at most $(1-1/m)^{-(m-1)}\le e$. After division by the target bound, the cutoff terms cost $C K^2(B^{-1}+B^{-2})$. The commutators cost at most
\[
                 C K^2\sum_{j'=1}^{m-2}(C_0/B)^{j'} ,
\]
enlarging $C_0$ if needed. Indeed the sum of multi-binomial factors at derivative order $j'$ is $\binom{m-2}{j'}$ and $\binom{m-2}{j'}j'!(m-j')!\le m!$. The differentiated solution in those terms has at most two normal derivatives. Lower order terms satisfy the same bounds.

For $p\ge2$ differentiate (G4) $m-2$ times using $p-2$ normal derivatives and isolate the order-$m$ term with $p$ normal derivatives. Its coefficient is at least one. Other order-$m$ terms have strictly fewer normal derivatives and cost $C/K$ in (G5). The coefficients depend only on $Y$, so all commutators involve at most $p$ normal derivatives and cost $C\sum_{j'\ge1}(C_0/B)^{j'}$, with the lower order undifferentiated coefficient terms costing $O(1/B)$. The choices of $K,B$ close the induction. Thus (G5) holds uniformly. Sobolev embedding after a fixed further shrink gives pointwise $C^{m+1}m!$ bounds, absorbing a fixed number of extra factorial factors into the exponential. Taylor's formula on the half-ball and convergence in a full complex ball give the asserted extension. Undoing the flattening costs a uniform shrink by (G2), and then undoing the rescaling gives $|X|<a r_j$.

In particular this argument pays for the analytic collar of each auxiliary cap. It makes no such claim about the genuine wall.

## 4. Coherence of the analytic caps at the edge

The analytic extensions satisfy, with a smaller fixed $a_1>0$,
\[
       \sup_{|X|<a_1 r_j,\ X\in\mathbb C^3}
               |v_{j+1}-v_j|\le C e^{-c_1 n_j}.                            \tag{G6}
\]
Indeed, after scaling by $r_j$ the difference is uniformly holomorphic and bounded on a fixed complex ball by §3. It is exponentially small on a fixed real box in that ball on the positive $x$ side by (G2)–(G3). Here is the extrapolation argument. Take the real box $\lambda([1,2]\times[-1,1]^2)$ and the complex ball of radius $\lambda$ for a sufficiently small fixed $\lambda>0$. A polynomial of degree $\le m$ is bounded on the latter by $C_*^{m+1}$ times its real box bound, with $C_*$ independent of $\lambda$. This follows by tensor Chebyshev expansion on the rescaled real box. Each coefficient is bounded by eight times the real supremum by cosine integration, and the one-dimensional polynomials on the fixed complex target grow at most exponentially by their recurrence. The Taylor polynomial of order $m$ of the bounded holomorphic difference about zero has error $\le C(C'\lambda)^{m+1}$ on both sets by the original fixed complex radius. First make $C_*C'\lambda<1/2$ and then take $m=\lfloor c' n_j\rfloor$ with $c'>0$ small compared to the exponent in (G3). This gives (G6).

For each derivative order, the Taylor coefficients of $v_j$ at zero therefore converge, since at each fixed degree the Cauchy losses in (G6) are only powers of $r_j^{-1}$. They converge to the actual one-sided jet of $u$. To check this, for each fixed $m$ all derivatives through $m+1$ of $v_j$ on the smaller ball $|X|<a_1 r_j/2$ are bounded uniformly in $j$ by the telescoping series of (G6) and Cauchy estimates. Their coefficients at zero differ from the limits by $O_m(e^{-c_1n_j/2})$. Evaluate the Taylor formula through order $m$ at $X=r_j V$ on a fixed small open set of real $V$ with $V_x>0$. By (G3) the value is that of $u$ up to an exponentially small error. Comparing the two asymptotic polynomials successively in increasing powers of $r_j$ gives agreement at each degree on the open set, hence as polynomials. This proves the assertion, without differentiating a small sup norm error across a moving wall.

Here is the use of convergence of the **formal** second graph. Let $\mathcal X(\zeta)$ be any analytic chart through zero, one or two parameters, whose formal composition with the true jet of $u$ vanishes. Let $g_j=v_j\circ\mathcal X$. For a fixed small $a_2>0$ these functions are uniformly bounded on $|\zeta|<a_2 r_j$ and
\[
       |g_{j+1}-g_j|\le C e^{-c_1 n_j}
                  \quad (|\zeta|<a_2 r_j)
\]
by (G6) after a fixed shrink. Each coefficient of $g_j$ tends to zero by the preceding jet identification. We claim that
\[
              |g_j(\zeta)|\le C e^{-c_2 n_j},\qquad
                              |\zeta|\le a_2 r_j/4 .                        \tag{G7}
\]
To prove this, restrict to each complex line of unit direction in parameter space. For $m\le\epsilon_0 n_j$ sum the successive differences of the degree $m$ coefficients from $j$ to infinity. Cauchy on radius $a_2r_l/2$ at stage $l$ bounds the value of that homogeneous term on the requested disk by
\[
     C\sum_{l\ge j} e^{-c_1 n_l}(r_j/(2r_l))^m .
\]
Since $\log(r_j/r_l)\le C_1(l-j)$ and $n_l=2^{l-j}n_j$, choose $\epsilon_0$ sufficiently small so this is $O(e^{-c_1 n_j/2})$. The tail $m>\epsilon_0 n_j$ is exponentially small by the uniform analytic bound for $g_j$ at its own scale. Summation proves (G7). The control through a positive fraction of $n_j$ is needed here. Merely knowing each fixed coefficient tends to zero would not suffice.

For our two applications the formal composition vanishes because the two physical fields have the same one-sided jets at $P$. Indeed they agree on $E$ by Rellich and unique continuation, and all their derivatives agree there and have limits to $P$ by the smooth own-wall regularity. The physical $B$ trace vanishes on its entire wall. Thus the formal jet of $u$ vanishes on the analytic sum surface or on the specified formal arc.

## 5. A genuine complex normal direction

Use the chart $\mathcal X(z,s)=(z,Y(z,s))$ of $S$ with $s$ tangential along the seam direction at zero and $Y(z,0)=O(z^2)$. This is possible because $N_A(P)$ is tangent to $S$. In the arc version omit $s$ and use $Y=Y_*(z)$. For each fixed integer $m\ge0$ in the surface case and $m=0$ in the arc case, consider the real function on small positive $x$
\[
                    f_m(x)=
                  \left.\partial_s^m u(\mathcal X(x,s))\right|_{s=0}.
\]
We show it extends holomorphically to $\Re(1/z)>D$ for fixed large $D$ and satisfies
\[
             |f_m(z)|\le C_m \exp[-c_m\Phi(1/|z|)],
                \qquad \Phi(v)=v/\log(e+v).                               \tag{G8}
\]
The full half-plane after inversion, without a fixed loss of aperture, matters here.

Write $z=x+i\tau$. Then $x>D|z|^2$. For $|Y|\le 3|z|$ real, the disk at this $x$ has a physical collar of radius $c_0 x$ inside $G_A$ by $h(Y)=O(|Y|^2)$. The same is true in $D_j$ by (G2) when $4|z|<r_j$. Choose the largest $j$ with $|z|\le a_3 r_j$ for sufficiently small fixed $a_3$. Then $|z|\asymp r_j$ and $n_j\asymp\Phi(1/|z|)$. All the stated real disks with their collars fit in $D_j$ and in the analytic ball of §3. By (G3) the true difference $w=u-v_j$ solves Helmholtz on these real collars with supremum $C e^{-c n_j}$.

For completeness the following continuation works directly with the true field, and with this difference for its bound. On the disks the functions $w$ and any fixed number of their derivatives extend holomorphically in the two base coordinates to imaginary shifts of size $c_4 x$, with estimates $C_m x^{-C_m} e^{-c n_j}$. This follows by lifting $w$ by the factor $e^{kt}$ in one new variable to a harmonic function and using the Poisson formula on balls of radius $c_0x/2$. The complexified kernel is uniformly bounded after scaling to unit radius on a fixed smaller complex ball, and its differentiated bounds lose only fixed powers of the scale. The extensions agree on overlaps. For $u$ alone the same applies without the small factor.

For any such small imaginary base shift solve the wave Cauchy problem in the real base coordinates
\[
        V_{\tau\tau}=(\Delta_Y+k^2)V,\qquad
        V(x,0,Y)=w(x,Y),\quad V_\tau(x,0,Y)=i w_x(x,Y),                       \tag{G9}
\]
using the shifted data. By finite propagation only the disk of radius $|\tau|$ around the evaluation center is used. There is room for differentiation in the parameters, using any local smooth cutoffs outside that disk. The differences $V_\tau-iV_x$ and the imaginary-shift derivatives minus $i$ times the corresponding real-base derivatives solve the same wave equation with zero data on the disk, by Helmholtz and the base holomorphy. They vanish. Thus the resulting values are holomorphic in $z$ and the base argument on the indicated open set. The solution for $u$ gives the continuation from real points. For $v_j$ the construction coincides with evaluation in its complex ball by wave uniqueness, since the holomorphic continuation solves (G9). The solution for their difference and every fixed base derivative is bounded at the evaluation points by
\[
                        C_m |z|^{-C_m}e^{-c n_j} .
\]
Indeed a base cutoff at a fixed multiple of $|z|$ equal to one on the backward disk costs powers of $|z|^{-1}$ only, and $x>D|z|^2$. Apply the wave energy after a fixed number of derivatives and Sobolev embedding on the base. The energy of $|V_\tau|^2+|\nabla_Y V|^2+|V|^2$ on a shrinking unit-speed disk has nonpositive flux term and its remaining derivative is bounded by a constant times the energy. This gives finite propagation and the fixed-time bounds in both signs of time. Full-base existence follows by Fourier transformation of cutoff data.

Since $|\Im Y(z,0)|\le C|z|^2$, the evaluation at $Y(z,0)$ fits these estimates by choosing $D$ large. The real center is also $O(|z|^2)$. Taking any fixed number of $s$ derivatives at $s=0$ uses just finitely many of the base derivatives and bounded chart derivatives. On the other hand (G7) and the Cauchy estimate in $s$ for the cap give
\[
       |\partial_s^m g_j(z,0)|\le C_m r_j^{-m} e^{-c_2 n_j}
\]
after fixing $a_3$ small. Adding the bounds proves (G8). The continuation is of the same true function on all scales. The changing index $j$ is only used in the estimates.

By (G8), $F(w_*)=f_m(1/w_*)$ is bounded holomorphic on $\Re w_*>D$ and must be zero. To see this without invoking an endpoint asymptotic uniqueness theorem, suppose $F(w_0)\ne0$ at some real $w_0>D+1$. Map the unit disk to this smaller half-plane by
\[
          w_*=D+1+(w_0-D-1)(1+\zeta)/(1-\zeta).
\]
Divide by a constant so the modulus is at most one. The circular means of the negative logarithm of the modulus are bounded by its finite value at the center by subharmonicity of the logarithm. But at boundary angles $\theta\ne0$ the values lie on the line $\Re w_*=D+1$ interior to the original half-plane. There the negative logarithm is bounded below by $c'\Phi(1/|\theta|)-C'$ near zero. The integral diverges, contradicting Fatou. Thus every $f_m$ is zero.

## 6. Recovering the actual sheet and scope

For the arc, $m=0$ already proves the asserted identity on its real fluid side. For the surface, at each fixed small positive $x$ the composition is analytic in $s$ near zero and all its derivatives there vanish, by §5. Hence $u$ vanishes on an open part of $S$ in $G_A$ and by analyticity on its connected local fluid side after a graph shrink.

To see equality of the true $B$ wall, first take a narrow cone around $N_A(P)$ in its tangent plane, with the vertex removed. On a small part of this cone both graphs, and the segments between them, lie in $G_A$ and the $B$ graph is exposed. Write their difference in a common graph direction as $b$. It has zero full jet at zero. In smooth coordinates with $S$ at $v=0$, write $u$ in the chart as $\widetilde U$. Its traces at $v=0$ and $v=b$ vanish. On the open set $b\ne0$ in the cone,
\[
       \partial_v\widetilde U(\cdot,0)
          =-b\int_0^1(1-\lambda)\partial_v^2\widetilde U(\cdot,\lambda b)
                  \,d\lambda .
\]
If changed points in this cone accumulated at $P$, differentiating on that open set and taking limits would give a zero tangential jet of the displayed first derivative. The trace jet is already zero. The transformed equation has strictly positive coefficient of the second derivative in the graph direction, so differentiated equations give a zero full field jet at $P$. This is impossible for a nontrivial smooth Dirichlet solution, by the elementary tilted boundary estimate (C3) of [spectrum-point.md](spectrum-point.md), §§2,5, or the finite-order argument of [edge.md](edge.md), §1. Nontriviality follows from the connected own exterior and the coefficient-one incident plane. Thus the graphs agree on an open part of the exposed $B$ wall.

Finally that exposed graph is analytic at each interior point because it is a smooth zero graph of the nonzero interior analytic Helmholtz solution $U_A$ there. The argument allowing critical points is given in [one-patch.md](one-patch.md), §1. In brief, for a nonzero real component let $H$ denote its first homogeneous harmonic Taylor term at that interior point. In coordinates flattened to the tangent plane by a rigid motion, $H$ vanishes on the plane but its plane-normal derivative does not identically vanish there by harmonic recursion. On an open interval of unit tangent directions where this derivative stays nonzero, dividing the solution by the leading radial power and using the implicit function theorem gives analytic radial roots with a common positive radius on a smaller interval. Their Taylor coefficients are homogeneous Taylor sections of the smooth graph, bounded exponentially on this interval, thus on a real box by homogeneity, and on complex unit arguments by polynomial extrapolation as in §4. This gives a convergent candidate graph. Its substitution into the analytic solution gives zero by the Taylor identity. Any residual flat discrepancy from the smooth zero graph would, by the same divided difference argument, force the full jet of the interior solution to vanish. Hence the graph is analytic there. The exposed part near $P$ in the common graph plane is connected after shrinking, since the intersection is transverse and the side is given by one strict graph inequality. Analytic agreement propagates throughout this part. This proves the one-sided assertion, with no continuation claim for the hidden side.

For instance if the formal sum carries a nonempty open piece of a plane, a cylinder, a cone, or any regular developable surface, the actual patch triggers [the zero-curvature obstruction](one-patch.md), §1, on the two specific templates. If the sum is a curved analytic patch that bends away from all such tests, one still obtains an **exact** exposed surface. A nonzero flat deformation of it on the exposed side with no protected collar is disallowed. A hidden-side deformation is not ruled out by this implication alone.

The argument retains the full PDE and places no lower bound on the pressure. The estimates are local and free of any uniform geometric constants across different proposed pairs. Neither the two caps at different $j$ nor any analytic comparison patch supplies an extra physical illumination. Nothing here shows that (G1) holds at some orthogonal point of an arbitrary matching pair, that the other Taylor series has to converge, or that an oblique direction admits (G1) without a change of rate. Section 7 supplies its angle-dependent version.

## 7. Every transverse angle with its own pointwise rate

The preceding result has the following oblique version. Let $e$ be a unit tangent of the analytic comparison curve into the $A$ fluid, or in the surface case the unit projection of $N_A(P)$ onto the tangent plane of $B$. Write
\[
      \alpha=\arccos(e\cdot N_A(P))<\pi/2,\qquad
      \beta=\pi/2-\alpha,\qquad q=\pi/(2\beta).
\]
Replace (G1) by
\[
 |h(Y)-T_{N-1}h(Y)|
       \le C^{N+1}\big[N!\,(\log(e+N))^N\big]^{1/q}|Y|^N .                 \tag{G10}
\]
Keep the formal analytic germ hypothesis on $B$ or the single analytic formal arc with this tangent. Then the corresponding conclusions of §1 hold at this crossing. In the surface case if the field vanishes on the analytic comparison patch, the proof of §6 now uses a narrow real cone about $e$ instead of $N_A(P)$. In particular no rational-angle restriction other than strict transversality is needed for this implication.

Here are the changes. Use $r_j=\delta(n_j\ell_j)^{-1/q}$ instead. The bound (G2) follows by the same argument with $(m\log(e+m))^{1/q}|Y|$ in the homogeneous term estimate. The ratios of successive radii remain uniformly above zero and below one for fixed $q$. Sections 2–4 go through with unchanged exponential bounds in $n_j$. The degree estimates there use only those geometric radius ratios. At $|z|\asymp r_j$ one now has $n_j\asymp\Phi(|z|^{-q})$.

Parametrize the comparison by $\mathcal X(z,0)=ze+O(z^2)$ with real Taylor coefficients, writing its real and imaginary parts as $U$ and $V$ at each $z$. We use the bent sector of [pressure-ray.md](pressure-ray.md), §2,
\[
          z=\zeta-D\zeta^2,\qquad |\arg\zeta|<\beta .
\]
Take $D$ large and then the radius small. For $n=N_A(P)$ one has
\[
 n\cdot U-|n\times V|\ \ge\
 |\zeta|\cos(|\arg\zeta|+\alpha)
      -D|\zeta|^2\cos(2|\arg\zeta|+\alpha)-C|\zeta|^2 .
\]
The linear coefficient is nonnegative, and the cosine in the quadratic term equals $-\sin\beta$ at the edge directions. Thus the left side can be made at least any prescribed constant times $|\zeta|^2$. Choose it to dominate the errors from the real walls in (G2) and $h(Y)=O(|Y|^2)$, for real points of size at most $4|\zeta|$.

For $V\ne0$ use (G9) **in the direction $V/|V|$**, centered at $U$, with the base plane perpendicular to $V$ and time $|V|$. The full real disk
\[
               \{U+Y':Y'\perp V,\quad |Y'|\le |V|\}
\]
has normal height at least the displayed lower bound, so the disk with a collar of radius $c|\zeta|^2$ is in the two genuine comparison fluids $G_A$ and $D_j$ at scale $|\zeta|\asymp r_j$, choosing the same sufficiently small $a_3$. For $V=0$ use the real value. Local holomorphic dependence on the *complex point* matters now because the direction varies. We spell out why the evaluations are coherent.

At a fixed $U+iV$, the entire family of disks for the segment $U+i tV$, $0\le t\le1$, has the same positive collar. Keep this direction fixed and allow a tiny complex displacement of the evaluation point. Translate the Cauchy direction coordinate and the base real coordinates by the real parts of that displacement, and make the remaining small imaginary base translation by the local harmonic Poisson formula of §5. The wave argument with the fixed axis gives a holomorphic extension to a neighborhood of the entire segment, with Cauchy–Riemann identities in all three coordinates. It agrees with the real solution near $U$. A sufficiently close point $U'+iV'$ has its own segment entirely in that neighborhood. Its evaluation along its own axis agrees with the first one by uniqueness of analytic continuation along the nearby segment starting at the real $U'$. The same reasoning uses a real ball when $V=0$. This proves local holomorphy and consistency, allowing differentiation in the comparison parameter $s$. It uses only the small-real-disk condition at every evaluation, not a rotation of the measured experiment.

The energy estimate now uses a cutoff on the disk with transition width $c'|\zeta|^2$ rather than a fixed multiple of the disk radius. Its losses and the local complex derivative losses are still only fixed powers of $|\zeta|^{-1}$ for each fixed order. Thus (G3), (G7) and the wave bound give
\[
       |f_m(\zeta-D\zeta^2)|
                     \le C_m\exp[-c_m\Phi(|\zeta|^{-q})]
\]
throughout the bent sector, with $f_m$ now defined via $\mathcal X(z,s)$. Substitute $\zeta=w_*^{-1/q}$ on the right half-plane $\Re w_*>D_1$ with the principal branch, $D_1$ large. The same disk-mean contradiction proves vanishing. This establishes (G10), with the real power and logarithmic loss depending on the actual crossing angle. The orthogonal rate in (G1) is recovered at $q=1$.
