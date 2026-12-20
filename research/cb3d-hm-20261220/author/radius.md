# Turning the complex transverse radius around an analytic edge

HM author proof, independent of the analytic-cap estimates. The application is to the genuine hidden disk. The smooth **positive** wall need not have any analytic neighborhood or any Gevrey control. In §7 we specify exactly which continuation is needed on the negative side. The proof uses both a real elliptic problem and an evolution in imaginary logarithmic radius. Only the latter is a wave argument.

## 1. The corner lemma

Consider two real-analytic faces up to a common closed real-analytic embedded curve in three dimensions. Assume a constant interior opening $\omega$ strictly between $0$ and $2\pi$, different from $\pi$. Consider the open wedge between them over the curve, truncated at a small transverse radius. No conditions are needed on the remote truncation. Let $u$ be a Helmholtz solution there, with homogeneous Dirichlet data on both faces, smooth up to the edge in the sense that every Cartesian derivative from the wedge extends continuously to its closure. Then $u$ extends as a real-analytic solution to a full neighborhood of every edge point.

The proof allows angular dependence along the edge and does not assume separation into individual modes along it. Complex functions are allowed.

Take arclength $y$ along the curve modulo its length. Choose an analytic orthonormal frame of the normal planes with first vector in the tangent half-plane of the first face, directed into that face, and second vector toward the wedge. For transverse distance $r$ the actual polar angles of the two faces have the form $a_0(r,y)$ and $a_1(r,y)$ with $a_0(0,y)=0,\ a_1(0,y)=\omega$. These are analytic with uniform complex neighborhoods by parametrization of each face in normal slices. More explicitly each face is a graph over the edge and the line in its transverse tangent direction, with vanishing first transverse derivative of height at zero. The signed distance is its linear coordinate times an analytic factor equal to one at zero. Analytic inversion and division by signed radius give the assertion. Write the actual angular coordinate as
$$
        A(r,\theta,y)=a_0(r,y)+(a_1(r,y)-a_0(r,y))\,\theta/\omega,
                 \qquad 0<\theta<\omega.
$$
Let $t=\log r$, $U(t,\theta,y)=u(X(r,\theta,y))$ in these coordinates. Then
$$
 U_{tt}+U_{\theta\theta}
     =\sum_\beta c_\beta(e^t,\theta,y)
                      \partial_{t,\theta,y}^\beta U,             \tag{C1}
$$
where $|\beta|\le2$, $\beta_\theta\le1$, every coefficient is analytic and $O(r)$ uniformly on a fixed complex neighborhood of $r=0,\ 0\le\theta\le\omega$ and the real edge circle.

Indeed the three columns $X_t/r,X_\theta/r,X_y$ form an analytic matrix with orthogonal limit. The metric is $D H D$ where $D=\operatorname{diag}(r,r,1)$, $H=I+O(r)$ analytic. The volume density is $r^2\sqrt{\det H}$. In the divergence formula multiplied by $r^2$ the two transverse principal entries therefore start with one, their cross term with zero, and every entry involving $y$ has at least one extra $r$. All differentiated terms are $O(r)$ because $\partial_t=r\partial_r$ and the leading transverse entries are constant. Divide by the coefficient of $U_{\theta\theta}$. This gives (C1) in the indicated form.

## 2. Starting analyticity in two variables

Write $D^\eta=\partial_t^{\eta_1}\partial_y^{\eta_2}$. On all sufficiently negative real $t$,
$$
  \|D^\eta U(t)\|_{L^2_{\theta,y}}+
  \|D^\eta U_\theta(t)\|_{L^2_{\theta,y}}
                      \le C^{|\eta|+1}|\eta|!.                    \tag{C2}
$$
To verify this, restrict to a sufficiently thin tube wedge $0<r<R$. The boundary data at $r=R$ need only be the trace of the given solution. The homogeneous Dirichlet form with this outer trace fixed is invertible on the space of zero-trace differences. Indeed the angular Poincaré estimate gives $\|w\|_2\le CR\|\nabla w\|_2$ by the metric formula, so coercivity holds for small $R$. Use the changes
$$
             t\mapsto t+\chi(r)b,\qquad
             y\mapsto y+\chi(r)c
$$
with fixed smooth cutoff one for $r<R/3$ and zero for $r>2R/3$. They preserve each face and fix the truncation for small real parameters. They are bi-Lipschitz even at the edge. In the scaled frame of the metric the change is bounded together with its inverse, using that $\chi'$ is supported away from zero. The maps extend continuously to the edge with its arclength translated by $c$. Equivalently one can use the smooth frame along the curve, in which the angular parametrization from the straight wedge is identity plus a displacement of transverse size $O(r^2)$ with bounded first derivatives.

Complexifying the parameters of the pulled-back weak form gives analytic dependence in operator norm on a fixed small bidisk. This follows from the metric formula with ratios of new and old radius equal to $\exp(\chi b)$, and analyticity of the frame, $H$ and the angular parametrization. The cutoff and its derivatives are evaluated at the original variable. Lift the fixed data by $u$ and invert by a norm-convergent Neumann series about zero. For real parameters the solution is the shifted $u$ by the change of variables. Thus Cauchy's estimate gives factorial bounds in the energy space for mixed translations on the inner tube. This energy controls unweighted $L^2(dt\,d\theta\,dy)$ of $\partial_t,\partial_\theta$ of each translated derivative, and its value by angular Poincaré. Taking one further $t$ derivative and using the one-dimensional Sobolev bound gives (C2), with a fixed shrink. Distributional derivatives coincide with the smooth derivatives off the edge.

Consequently $U$ is analytic at each real $t$ with a uniform radius as a function into the angular Dirichlet space with square integrals in $y$. The series also controls all $y$ derivatives on smaller disks. Equation (C1) yields $U_{\theta\theta}$ in $L^2$ and the equality persists after continuation. Every $D^\eta U$ has homogeneous boundary values at both ends of the angular interval.

## 3. A full rotation and a margin

Fix $T>2\pi+1$. At each sufficiently negative real $t$ continue to $t+i\tau$, $|\tau|\le T$. In the following estimates set $r=e^t$, $\epsilon=\sqrt r$, kept constant while differentiating at this base point. All functions in the estimates are evaluated at the shifted argument. Analyticity gives
$$
             U_{\tau\tau}-U_{\theta\theta}
                  =-\sum_\beta c_\beta D_{t,\theta,y}^\beta U .
$$
For $\eta\in\mathbb N^2$ use
$$
    E_\eta^2=\|D^\eta U\|_2^2+\|D^\eta U_t\|_2^2+
       \|D^\eta U_\theta\|_2^2+\epsilon^2\|D^\eta U_y\|_2^2.
$$
Here and below the norm is over the real angle and arclength. The identity $U_\tau=iU_t$ gives the customary wave energy in the middle two terms. Write $e_i$ for the coordinate indices in $(t,y)$.

For $s=|\tau|$ on either side of zero, upper derivatives satisfy
$$
 \frac{d^+ E_\eta}{ds}\le C E_\eta+
 C\epsilon\sum_{\mu\le\eta}\binom\eta\mu C_1^{|\mu|}|\mu|!
      \left(E_{\eta-\mu}+\sum_{i=1}^2 E_{\eta-\mu+e_i}\right).      \tag{C3}
$$
Indeed integrate by parts in $\theta$ in the wave energy. The time derivative is zero at the two Dirichlet endpoints, and the $\theta$ second derivatives of the principal term cancel exactly. The time derivative of the weighted $y$ term costs $\epsilon\|D^{\eta+e_2}U_t\|_2$ in the inequality for the norm. The coefficients have bounds $r C C_1^{|\mu|}|\mu|!$ for $D^\mu$ by holomorphy and the factor $e^{t+i\tau}$. In every remaining differential monomial at most one $\theta$ derivative occurs. Thus a term after the product rule costs at most $\epsilon^{-1}$ times the parenthesis, times this coefficient bound. This proves (C3), also at a zero by regularizing the squared norm. All differentiations can first be made on any compact interval of holomorphic continuation with the mixed analytic bounds, using (C1) for the two angular derivatives.

Put $A_n=\max_{|\eta|=n}E_\eta/n!$. Summing the binomial coefficients at a fixed order gives
$$
 A_n'\le C A_n+
 C\epsilon\sum_{j=0}^n C_1^j
       \left(A_{n-j}+(n-j+1)A_{n-j+1}\right).                    \tag{C4}
$$
Use upper derivatives or the integrated inequalities. Choose $K>2\max(1,C_1)$ sufficiently large for the initial estimates (C2), and put
$$
           S_n(s)=M e^{Bs} K^n e^{B\epsilon n s}.
$$
This is a supersolution for $0\le s\le T$ with $M,B$ fixed sufficiently large and $r$ sufficiently small. In fact $e^{B\epsilon T}\le2$ can be imposed after choosing $B$, and the right side divided by $S_n$ is at most $C+C'\epsilon(1+2K(n+1))$ by geometric summation. The logarithmic derivative is $B(1+\epsilon n)$.

Here is justification of comparison for the infinite system. On any compact interval already reached by local holomorphic continuation with analytic $y$ estimates there are some $C_*,L$ for which $(A_n-S_n)_+\le C_* L^n$ uniformly. They need not be the target constants. Enlarge $L$ above $2C_1$ and $2$. Starting with zero positive differences at a time in the interval, the integrated positive differences are bounded by the time integral of the positive operator on the right of (C4) applied to them. Iterate $m$ times on a subinterval of length $\delta$. The bound is
$$
        C_* L^n (C_L\delta)^m
                    \frac{(n+m)!}{n!\,m!}.
$$
Indeed each application to a geometrically bounded sequence costs at index $l$ at most $C_L(l+1)$ times the geometric envelope there. Induct using the increasing factorial ratio at lower indices and the fact that the largest index called is $l+1$. The time simplex contributes $\delta^m/m!$. For fixed $n$ this tends to zero if $C_L\delta<1$. Subdivide the compact interval and conclude $A_n\le S_n$ there.

At every point reached this bound gives a new Taylor disk in the complex $t$ variable of radius bounded below independently of the reached point, by Taylor summation with coefficients $D_t^j U/j!$ at the current argument. Indeed on a disk with $2K|\Delta t|<1/2$ the extra $y$ derivatives of order $l$ are bounded by a fixed exponential in $l$ times $l!$, by summing $\binom{j+l}l(2K|\Delta t|)^j$. The series converges in the angular Dirichlet space with the same control. It equals the previous germ on their common smaller disk. This proves continuation up to $T$ by the usual supremum argument, since a finite endpoint below $T$ could be passed using the new uniform disks. Continuations agree for nearby base points by overlapping along the translated paths. They give a holomorphic function of $t+i\tau$ on a left half-strip with uniform bounds (C2) there, after decreasing the real upper endpoint.

## 4. The two branches have flat difference

On the real axis the original smoothness and the analytic coordinate map give for each fixed $N$
$$
               U=\sum_{j=0}^N e^{jt}u_j(\theta,y)+O_N(e^{(N+1)t})
$$
uniformly. There is no requirement on the growth of these Taylor bounds in $N$. The same finite sum is bounded on the half-strip for each $N$. On a rectangle of fixed size centered horizontally at a large negative $t$ and with vertical range $[0,T]$ the difference has a fixed $N$-dependent upper bound and on the bottom an $O_N(e^{(N+1)t})$ bound. The two-constants estimate gives on a smaller neighborhood of $t+2\pi i$ the bound $C_N e^{\delta(N+1)t}$ with $\delta>0$ independent of $N,t$. One may apply it to point evaluations, since (C2) gives uniform bounds via one-dimensional Sobolev successively in $\theta,y$. The harmonic measure of the bottom has a fixed positive minimum on the smaller compact rectangle, by the maximum principle and translation. Equivalently use bounded linear functionals on $L^2_{\theta,y}$.

Consequently
$$
                   V(t)=U(t+2\pi i)-U(t)
$$
vanishes to every order in $e^t$. The Taylor sums cancel exactly. Its derivatives in $t,\theta,y$ of all fixed orders do as well. For instance (C1) and the analytic bounds first give uniform mixed derivative bounds of every fixed order by solving for two $\theta$ derivatives and iterating. Sup norm bounds on fixed translated closed cylinders follow by Sobolev embedding. Then finite differences, including one-sided differences at the endpoints, give the flat estimates on smaller cylinders. Explicitly a uniform bound on second derivatives and a bound $O(e^{2Nt})$ for the function give first derivatives $O(e^{Nt})$ by using spacing $e^{Nt}$. Iterate with arbitrarily high initial $N$. In Cartesian coordinates each fixed derivative costs at most a fixed power of $e^{-t}$, so the difference is smooth and flat up to the edge. The coefficients of (C1) are periodic under this imaginary shift. Thus in the original wedge $V$ solves the same Helmholtz equation with homogeneous Dirichlet conditions on both faces.

## 5. Why the difference vanishes

Take a real component of $V$ and lift to a harmonic function by $e^{kz'}$ with one additional coordinate. At an edge point center the coordinates at zero in dimension four. Use analytic defining functions of the two lifted faces, with $g_i<0$ on the interior side along each open face and $|\nabla g_i(0)|=1$. In the reentrant case this is a side convention only, with no assertion about the sign on the far side of the other face. Since the two outward normals are not opposite, choose a real vector $a$ with both $a\cdot\nabla g_i(0)$ as negative as desired. Use
$$
     F(X)=\frac{X-a|X|^2}{1-2a\cdot X+|a|^2 |X|^2}
$$
and the harmonic pullback with factor $(1-2a\cdot X+|a|^2 |X|^2)^{-1}$ in dimension four. This is inversion, translation and inversion with their Kelvin weights. It preserves flatness. The Hessian of $g_i\circ F$ at zero on each tangent hyperplane is that of $g_i$ there minus $2(a\cdot\nabla g_i(0))$ times identity. Choose $a$ making both positive definite. Thus on each boundary face of the transformed wedge near zero, $X\cdot\nu\ge0$ for the outward normal. Indeed the first-order normal component of $X$ there is $O(|X|^2)$ and Taylor expansion of the defining equation gives $X\cdot\nabla(g_i\circ F)=\tfrac12 D^2(g_i\circ F)(0)[X,X]+O(|X|^3)$.

For the transformed harmonic function $v$ put $H(s)=\int_{\partial B_s\cap\mathcal W}v^2$ and $D(s)=\int_{B_s\cap\mathcal W}|\nabla v|^2$ in the transformed domain $\mathcal W$. If $v$ is nontrivial near zero then both are positive at every sufficiently small radius, by integration by parts and continuation. With $d=4$,
$$
 H'=(d-1)H/s+2D,\qquad
 sD'=(d-2)D+2s\int_{\partial B_s\cap\mathcal W}v_s^2+
     \int_{\partial\mathcal W\cap B_s}(X\cdot\nu)(\partial_\nu v)^2 .
$$
The first identity follows by differentiating the zero extension of the squared trace and using $D=\int_{\partial B_s\cap\mathcal W}v v_s$. The second follows from the divergence of $X|\nabla v|^2-2(X\cdot\nabla v)\nabla v$. They hold a.e., with locally absolutely continuous quantities. Integration up to the edge is harmless by the flat estimates, or use a vanishing tube there. Cauchy–Schwarz gives $(sD/H)'\ge0$. Hence the logarithmic derivative of $H$ is bounded above by a constant times $1/s$ for small radii. This gives a power lower bound, impossible for a flat function. Therefore the two branches coincide near the edge and throughout a thinner tube by continuation.

## 6. Cartesian analyticity

Holomorphic uniqueness turns this equality into periodicity on the overlap of the half-strip with its translate by $2\pi i$. Consequently $U$ descends to a bounded single-valued holomorphic function of $r$ on a punctured disk. This includes holomorphy with values in $L^2_y H^1_\theta$ and the uniform factorial estimates in $y$. Removal at zero follows by the Cauchy integral formula, as is seen also by pairing with linear functionals. By the bounds for $y$ derivatives and one-dimensional Sobolev, $U$ for each fixed real $\theta$ is jointly holomorphic in $r,y$ with a fixed smaller radius in $r$ and complex strip in $y$, uniformly bounded there.

To read these estimates in the original Cartesian transverse variables we also need uniform angular analyticity. It follows from (C1). For explicit bounds use complex derivative estimates in $t,y$ for $U$ and $U_\theta$ at real $\theta$, in sup norm. For the latter use (C1) for two angular derivatives, then Sobolev as before. Thus for $i=0,1$
$$
       \|D^\eta\partial_\theta^i U\|_\infty
                \le M B^{|\eta|+i} L^i (|\eta|+i)! .
$$
The same bound holds at every $i$, taking $L$ large and then $B$ large. To verify it, solve (C1) for the second angular derivative. For $i\ge2$ apply $D^\eta\partial_\theta^{i-2}$, and induct first in total order $m=|\eta|+i$, then angular order.

Terms of the same total order with undifferentiated coefficients use at most $i-1$ angular derivatives, gaining $1/L$. For $j$ derivatives on a coefficient we use uniform $C^{j+1}j!$ from analyticity and sum the binomial factors to $\binom{m-2}j$. The remaining derivatives on the solution have order at most $m-j$ and angular order at most $i-1$, so divided by the target the sum is bounded by $C'L^{-1}\sum_{j=0}^{m-2}(C/B)^j$. This closes the induction. These estimates hold along the full imaginary turn, so Taylor summation and removal in $r$ give joint holomorphy with a uniform angular neighborhood on any interior subinterval.

Invert $\theta\mapsto A(r,\theta,y)$ analytically on a fixed smaller real interval of actual angles $\vartheta$. At fixed $\vartheta,y$ the coefficient of $r^m$ in the resulting expansion has size at most $C^{m+1}$, including for complex $y$ in a common smaller strip. For real $y$ it is the homogeneous Cartesian transverse Taylor polynomial at that point evaluated on $(\cos\vartheta,\sin\vartheta)$ by the original smoothness. The polynomial coefficients are analytic in $y$ with the same kind of exponential estimate. Indeed use an interval where $\cos\vartheta$ stays away from zero, divide by $\cos^m\vartheta$, and recover a polynomial of degree at most $m$ in $\tan\vartheta$ on a fixed interval. Its monomial coefficients cost at most $C_2^{m+1}$ by Chebyshev expansion there. The coefficient functionals work also for the complex extension in $y$, with the polynomial identity persisting by analytic uniqueness. Thus the transverse series converges on a genuine complex neighborhood with the arclength as a parameter. It represents the solution on an open subwedge. The analytic frame and tubular map give real Cartesian analyticity, and elliptic continuation identifies the extension everywhere on the local wedge. This proves the lemma.

## 7. Application to the two genuine fluids

Assume the hidden-lip geometry of lip.md with a connected analytic lip $\gamma$, and the continuation in its §1. Assume only that the **negative annular graph** $f$ on the outside of $\gamma$ extends analytically as a graph up to this rim, including an analytic germ at every point of the rim. There is no restriction beyond original smoothness and the specified sign on the actual positive closing graph. The extended graph and the true positive graph need not coincide. Then a match is impossible.

Indeed a match gives the reflected solution on the slit space in lip.md §2. In a narrow tube around $\gamma$ use the wedge
$$
       u\text{ just outside }\bar I,\qquad f(u)<x<-f(u).
$$
Here $u$ again denotes the two planar coordinates. Its two Dirichlet faces are analytic up to the lip by the one-sided hypothesis. They have constant opening $2\alpha<\pi$ by (L2). They are real zero faces of the reflected continuation, since the negative one borders the original fluid where continuation agrees with the actual solution and the positive one is its reflection.

For clarity, the solution on this wedge has the Cartesian smoothness required in §1. At $P\in\gamma$ use the polynomial comparison and rescaled propagation in lip.md §2. The transverse directions in the closed tangent wedge make angle at most $\alpha<\pi/2$ with the exterior planar normal. At scale $s$ and with nearest lip point $P$, every point of the closed wedge has distance at least $c s$ from the slit for a fixed $c>0$, where $s$ is its Euclidean distance to the lip. Thus a uniformly bounded number of rescaled balls of uniformly positive radii in the continued region join all such points to the physical negative comparison ball. For instance first use a negative half-space ball chain to the exterior normal, then a compact arc of transverse unit directions staying at planar exterior distance at least $\tfrac12\cos\alpha$ after scaling. The small curved deviations preserve the clearance. All Taylor bounds to a fixed order are uniform over $P$ by smoothness of the actual field and compactness. The scaled $L^2$ bounds come from the one fixed continued field. Therefore for each fixed derivative, choosing the Taylor order sufficiently large makes the error in its comparison tend uniformly to zero. The derivative tends to the actual smooth jet at the nearest $P$. This proves the required smoothness. No information about the unknown interior trace on the other side of the slit was used.

The corner lemma now continues the solution through $P$. It agrees on the negative half of a sufficiently small ball with the actual negative continuation by interior uniqueness. Its normal derivative on the plane is zero on the outside part, hence is zero on the inside part by analyticity. Thus the true jump $h$ vanishes on an open subset of the connected aperture. By (L1) the only remaining candidate is $p$ itself on a negative open set, impossible. In particular arbitrary smooth changes on the positive side, even changes flat at the lip but with arbitrarily slow departure from its analytic jets, cannot achieve the return under the negative extension and annular hypotheses.

The result also has a local version. For the corner argument it suffices to have an exterior planar collar of the whole rim with propagated zero normal derivative, a uniformly scaled continuing region covering the indicated arcs and chains, and a polynomial rescaled norm bound. Then the same proof gives $h=0$ on $I$. To conclude impossibility one must still have a reason ruling out zero jump. Equation (L1) supplies it under the full negative hypothesis. Alternatively in the true chamber geometry one may use a strict physical lower bound on $\Re\int_I h\bar g$ such as the pressure test of rooms-overhang.md §5 when its hypotheses hold. One must not argue that zero jump in a hidden component implies zero jump on every other sheet.

The full conclusion excludes a **joint** realization of (4), even if the filling calculation and the separated negative equation are resonant. The argument uses smoothness at the lip from the real positive return. It does not imply failure of $Ta=\beta$ by itself for a general weak input. A domain with no negative continuation, or a graph with no analytic annular germ up to the lip, is outside this proof.
