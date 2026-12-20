# CB with one prescribed unit plane: from a smooth inner-envelope field at one analytic right-angle edge to a true outer zero trace

Author-side proof for C-inner-one. No independent verification was submitted. The proof first gives a local result with no radiation hypothesis. Its application at the end uses the **actual exterior Dirichlet total of the inner envelope**. The main point is to obtain zeros on the physical fluid side. Direct analytic continuation of an arbitrary corner expansion is not assumed.

## 1. Local assertion

Let two real analytic surfaces $\Sigma_A,\Sigma_B$ in three-space meet transversely along an edge arc, orthogonally at every point of that arc. Choose material sides $A,B$ and let $C=A\cap B$ locally. The exterior of $C$ has transverse angle $3\pi/2$. Suppose $u$ satisfies
\[
                 (\Delta+k^2)u=0
\]
on this exterior near an edge point, with zero Dirichlet data on both adjoining faces of $\partial C$. Assume $u$ is smooth up to the edge in a neighborhood of the point, in the sense that all derivatives extend continuously to the closure from the fluid side. No uniform quantitative bounds on these derivatives are prescribed. Then $u$ vanishes also on the two **continued** surface patches in the fluid, after shrinking the neighborhood.

The smoothness here is full one-sided smoothness on an open neighborhood up to the edge. Smoothness of the restricted value on the edge alone would say nothing, since that value is already zero. The conclusion concerns the analytic continuations of the given wall germs, so when the original walls are analytic across the edge these are the actual wall patches.

The proof has two parts. Transverse Taylor estimates imply a real-axis bound $O(\exp(-c/\rho^2))$ for the continued trace at edge distance comparable to $\rho$. A ball inside the true fluid, tangent to the other wall at the edge, allows holomorphic continuation of this single trace to a sector of opening greater than $\pi/2$, with polynomial growth. A slit comparison then makes the trace zero.

## 2. Analytic coordinates with quadratic transverse principal error

Use a short analytic arclength parameter $s$ along the edge $\gamma$. Take the orthonormal pair $e_1=-\nu_B,\ e_2=\nu_A$ there, with normals directed out of the respective materials. In the preliminary coordinates
\[
                \gamma(s)+X e_1(s)+Y e_2(s)
\]
the two surfaces have graphs $Y=f(s,X)$ and $X=g(s,Y)$ respectively, where $f=f_2(s)X^2+O(X^3)$, $g=g_2(s)Y^2+O(Y^3)$. The interior of $C$ is locally on the sides $Y<f,\ X>g$. All charts here exist after shrinking by analytic transversality and the inverse function theorem.

Write $w=x+iy$ and $c=c_1+i c_2=-g_2+i f_2$. Define $X,Y$ for real $s,x,y$ by
\[
 \begin{split}
 X+iY={}&w+c w^2
    +g(s,y-c_2 y^2)-g_2 y^2\\
    &+i\big(f(s,x+c_1 x^2)-f_2 x^2\big).
 \end{split}                                                       \tag{I1}
\]
This is an analytic change of real coordinates with transverse derivative the identity at $x=y=0$. Its restrictions to $y=0$ and $x=0$ give precisely the two graphs, since there $X=x+c_1 x^2$ and $Y=y-c_2 y^2$ respectively. The two corrections to $w+c w^2$ start at order three. In polar coordinates $x+iy=\rho e^{i\theta}$ the fluid is now the product wedge
\[
       |s|<S,\qquad 0<\rho<R,\qquad 0<\theta<\alpha=3\pi/2 .
\]
The faces at $\theta=0,\alpha$ have zero data. Their continuations lie at $\theta=\pi,\pi/2$.

In the pulled-back metric the transverse block is $(1+4\Re(cw))I+O(\rho^2)$, since the quadratic jet in (I1) is conformal. The longitudinal-transverse entries are $O(\rho)$ and the longitudinal entry is $1+O(\rho)$. The inverse transverse block is therefore a positive analytic scalar times $I$ plus $O(\rho^2)$, by taking the Schur complement. Divide the Helmholtz operator by that scalar. In the resulting operator $L$ the pure transverse principal part is $\Delta_{x,y}$ plus terms with coefficients $O(\rho^2)$, the mixed terms with $\partial_s$ have coefficients $O(\rho)$, and all coefficients are analytic. The original pullback also has a uniformly elliptic divergence form with analytic density and zero-order term.

Put $E=\rho\partial_\rho$ and $D=\partial_\theta$. With $\partial_\perp^\beta$ a Cartesian derivative in $(x,y)$, $p=|\beta|$, the resulting exact convergent expansion is
\[
 \rho^2 L=E^2+D^2+
     \sum_{\beta,j,g} \rho^g b_{\beta jg}(s,\theta)
                          \rho^p\partial_\perp^\beta\partial_s^j .     \tag{I2}
\]
Here $p+j\le2$, and the gains $g$ obey
\[
 \begin{array}{c|c}
 (p,j) & \text{allowed }g \\ \hline
 (2,0),(1,1),(0,2),(0,1),(0,0)&g\ge2\\
 (1,0)&g\ge1 .
 \end{array}                                                       \tag{I3}
\]
Indeed homogeneous transverse coefficient degree $l$ gives $g=2+l-p$. On a smaller fixed strip
$\|\partial_s^b b_{\beta jg}\|_\infty\le M^{g+b+1} b!$
for a fixed $M\ge1$, by the absolutely convergent analytic series or Cauchy bounds on smaller complex polydisks. This controls all coordinate dependence including motion and twisting of the normal frame. We use the same symbols for functions in these coordinates.

## 3. Tangential and conormal analytic estimates from the weak equation

Put $d\mu=ds\,d\theta\,d\rho/\rho$. On a smaller fixed product wedge we claim
\[
   \sum_{a+b\le2}\| E^a D^b\partial_s^q u\|_{L^2(d\mu)}
          \le C_0 C_1^q q!\qquad(q\ge0).                            \tag{I4}
\]
We give details because the vertex cannot be covered by balls of a fixed positive size in the fluid.

First, for $q,l\ge0$ let $v_{q,l}=\partial_s^q E^l u$. On any fixed smaller wedge,
\[
   \|v_{q,l}\|_{H^1(ds\,dx\,dy)}
             \le C_2 C_3^{q+l}(q+l)!.                               \tag{I5}
\]
To see this, use the family $u(s+\sigma,e^\eta x,e^\eta y)$ and its pulled-back divergence equation on a fixed slightly smaller wedge. For small real parameters these maps preserve both zero faces. Its coefficients and density are analytic in $(\sigma,\eta)$ with bounded parameter derivatives of order $b$ at zero by $C^{b+1}b!$, uniformly on the wedge. Differentiating the weak equation at zero is justified by the assumed smoothness. There is no edge term, since integration on $\rho>\epsilon$ has artificial boundary area $O(\epsilon)$ and each fixed derivative is bounded. Equivalently the zero-face equation holds for $H^1$ tests supported away from the outer and longitudinal ends and with trace zero on both faces, by approximation in the Lipschitz wedge.

Use nested wedges $\mathcal D_\tau$ with increasing radial and longitudinal radii, affine in $0\le\tau\le1$, all contained in this fixed wedge. Write $\nu=(q,l)$, $v_\nu=v_{q,l}$, and let $H^1,L^2$ in the next display use $ds\,dx\,dy$. For $0\le\tau'<\tau\le1$ the cutoff energy estimate gives
\[
 \begin{split}
 \|v_\nu\|_{H^1(\mathcal D_{\tau'})}\ \le{}&
 \frac{C}{\tau-\tau'}\|v_\nu\|_{L^2(\mathcal D_\tau)}\\
 &+\sum_{0<\mu'\le\nu}\binom{\nu}{\mu'}
       C^{|\mu'|+1}|\mu'|!\ \|v_{\nu-\mu'}\|_{H^1(\mathcal D_\tau)} .
 \end{split}                                                       \tag{I6}
\]
For clarity, the differentiated weak equation has right-hand terms pairing coefficient derivatives times $\nabla v_{\nu-\mu'}$ with the test gradient and lower-order coefficient derivatives times $v_{\nu-\mu'}$ with the test. Insert $\chi^2\overline v_\nu$, $\chi=1$ on the smaller wedge, $|\nabla\chi|\le C/(\tau-\tau')$. Ellipticity bounds $\|\chi\nabla v_\nu\|_2^2$ by a constant times the sum of the right-hand norms in (I6) multiplied by $\|\chi\nabla v_\nu\|_2+(\tau-\tau')^{-1}\|v_\nu\|_2$. Absorption gives (I6). No derivative of the cutoff multiplies the commutator norms in the resulting estimate.

For $|\nu|>0$ the first $L^2$ norm is bounded by a fixed constant times $\|v_{\nu-e}\|_{H^1}$ on that same wedge, where $e$ lowers one positive index. This uses bounded coefficients of $E=x\partial_x+y\partial_y$. Fix a target order $n\ge1$ and take $\tau_j=1-j/n$. For $|\nu|=j\le n$ induction in (I6) gives
\[
        \|v_\nu\|_{H^1(\mathcal D_{\tau_j})}
                 \le C_* (K n)^j .
\]
Indeed $\sum_{|\mu'|=b,\ \mu'\le\nu}\binom{\nu}{\mu'}b!\le j^b$. After division by the proposed bound the right side is at most $C/K+\sum_{b\ge1}C^{b+1}K^{-b}$, made smaller than one by choosing $K$ large. The base uses the fixed $H^1$ norm of $u$. Taking $j=n$ and $n^n\le e^n n!$ proves (I5).

The transverse Dirichlet energy is the sum of squared $L^2(d\mu)$ norms of $E$ and $D$ derivatives. The angular Dirichlet inequality also controls the function itself in $L^2(d\mu)$ because the $v_{q,l}$ have zero face traces. Applying (I5) for $l=0,1$ proves (I4) except for $D^2$. For the latter solve (I2) for $D^2 u$. Indeed $\rho^p\partial_\perp^\beta$ is a linear combination of $E^a D^b$, $a+b\le p$, with bounded trigonometric coefficients. The coefficient of $D^2$ in (I2) is $1+O(\rho^2)$, so its reciprocal and all rearranged coefficients have uniform $s$-derivative bounds $C^{b+1}b!$ on a smaller wedge. Every remaining term uses at most one $D$, at most two total derivatives in $E,D,\partial_s$, and is estimated by the preceding bounds, allowing the index $q$ to increase by at most two. Differentiating the rearranged equation $q$ times in $s$ and using the binomial rule proves (I4), increasing $C_1$ to absorb fixed powers of $q+1$.

## 4. A full-wedge Mellin estimate after subtraction of Taylor polynomials

Restrict to a fixed open longitudinal interval $I$ compactly inside the preceding strip. Choose a smooth radial cutoff $\chi$ equal to one near $\rho=0$ and zero for $\rho\ge R_0$, inside the range of (I4), with $M R_0<1/2$. Let $v=\chi u$ on the whole wedge $0<\rho<\infty$, using zero beyond the cutoff. Then $\rho^2Lv=F$ with $F$ supported in a fixed radial annulus, defined there by the commutator $\rho^2[L,\chi]u$ and zero elsewhere. Formula (I2) on this function is understood by its supported terms. Estimate (I4) holds for $v$ on the whole wedge and
\[
           \|\partial_s^q F\|_{L^2(d\mu)}\le C_4 C_5^q q!.
\]
This uses only finitely many radial derivatives of the cutoff.

Let $T_m v$ be the degree-$m$ transverse Taylor polynomial at $x=y=0$, evaluated **without a cutoff at infinity**, and put $\mathcal R_m v=v-T_m v$. For $m<0$ put $\mathcal R_m v=v$. The one-sided jet and its Taylor remainder exist along the rays by smoothness on the closed wedge. In particular both $T_m v$ and $\mathcal R_m v$ have zero traces on the faces, since each homogeneous coefficient vanishes there. Fix $\delta=1/6$, $\lambda_m=m+\delta$, and define for $m,q\ge0$
\[
   \|f\|_m=\|\rho^{-\lambda_m} f\|_{L^2(d\mu)},\qquad
   M_{m,q}=\sum_{a+b\le2}(m+1)^{-a-b}
             \|E^a D^b\mathcal R_m\partial_s^q v\|_m .
\]
These norms are finite for each fixed $m,q$. At zero the remainder and the indicated conormal derivatives are $O(\rho^{m+1})$. At infinity the uncut polynomial growth is at most $O(\rho^m)$.

For $w=\mathcal R_m\partial_s^q v$ we have
\[
      M_{m,q}\le \frac{C}{m+1}\|(E^2+D^2)w\|_m .                  \tag{I7}
\]
Indeed in $\tau=\log\rho$ conjugate by $e^{-\lambda_m\tau}$ and take the Fourier transform in $\tau$ and the Dirichlet sine series on $(0,\alpha)$. For angular index $l\ge1$ let $\nu_l=2l/3$. The multiplier has modulus
\[
  |(\lambda_m+i\xi)^2-\nu_l^2|
       =\sqrt{(\lambda_m-\nu_l)^2+\xi^2}\,
        \sqrt{(\lambda_m+\nu_l)^2+\xi^2}.
\]
The distance $|\lambda_m-\nu_l|$ is at least $1/6$. For $|\xi|+\nu_l\le4(m+1)$ the product is at least $c(m+1)$, and for $|\xi|+\nu_l>4(m+1)$ it is at least $c(|\xi|+\nu_l)^2$. These two bounds imply (I7) by Plancherel, including the normalized first and second derivatives. For one $D$ derivative use the corresponding cosine series. The Dirichlet conditions justify the second derivative multiplier by integration by parts. The longitudinal variable is only integrated in this estimate.

The subtraction commutes with $E^2+D^2$ since these operators preserve each homogeneous degree. For each term of (I2) there is the exact rule
\[
 \mathcal R_m\!\left(\rho^g b_{\beta jg}\rho^p
             \partial_\perp^\beta\partial_s^j v\right)
       =\rho^g b_{\beta jg}\rho^p
             \partial_\perp^\beta\partial_s^j\mathcal R_{m-g}v .    \tag{I8}
\]
The coefficient $\rho^{g+p}b_{\beta jg}$ is the restriction of a homogeneous polynomial of degree $g+p$, and the derivative reduces degree by $p$. This proves (I8), including terms annihilating low degrees. The identity is used on the whole wedge. For $g\le m$ it includes polynomial tails outside the support of $v$, and for $g>m$ the term on the right has compact radial support. In particular it does not require convergence of the full coefficient series at infinity.

Apply (I7) to (I2) after subtracting Taylor polynomials and differentiating in $s$. There are constants $C,H,J\ge1$, independent of $m,q$, such that
\[
 \begin{split}
 M_{m,q}\le{}& C H^m J^q q!\\
 &+\frac{C}{m+1}\sum_{\beta,j}\sum_{\substack{1\le g\le m\\
                                    g\ \mathrm{as\ in}\ (I3)}}
       \sum_{b=0}^q
       H^{g+b}\frac{q!}{(q-b)!}(m-g+1)^p
                     M_{m-g,q-b+j}.                               \tag{I9}
 \end{split}
\]
For $g\le m$, use (I8) and the identity of weights $\rho^{g-\lambda_m}=\rho^{-\lambda_{m-g}}$, then the conormal expression for $\rho^p\partial_\perp^\beta$. For $g>m$ the additional weight $\rho^{g-m-\delta}$ is bounded on the support by $R_0^{g-m-\delta}$. Thus the geometric sum in $g$ of $M^g R_0^{g-m-\delta}$ is bounded by $C M^m$. Formula (I4) bounds each remaining conormal factor, with up to $q-b+2$ longitudinal differentiations. Summation over $b$ costs at most $C J^q q!$ since
\[
      \frac{q!}{(q-b)!}(q-b+j)!\le q!\,(q+2)^2,\qquad j\le2,
\]
with an enlargement of the exponential constant for the sum and polynomial factors. The annular $F$ gives the same first line in (I9). This also covers $m=0$.

## 5. Closing the factorial estimate

We claim for sufficiently large fixed $C_6,B_0,D_0$,
\[
              M_{m,q}\le C_6 B_0^m D_0^q
                             \frac{(m+q)!}{\sqrt{m!}} .            \tag{I10}
\]
The induction is in $m$ simultaneously for every $q$. For $1\le g\le m$ put $l=m-g$. The numerical factor from the second line of (I9) after division by the proposed bound and removal of exponential constants is
\[
       \frac{(l+1)^p}{m+1}
       \frac{q!}{(q-b)!}
       \frac{(l+q-b+j)!}{(m+q)!}
       \sqrt{\frac{m!}{l!}} .                                    \tag{I11}
\]
It is at most one. First,
\[
       \frac{q!}{(q-b)!}(l+q-b+j)!\le(l+q+j)! .
\]
Since $g\ge j$, the remaining factorial ratio $(l+q+j)!/(m+q)!$ is at most $(l+j)!/m!$. So (I11) is bounded by
\[
         \frac{(l+1)^p}{m+1}\,
               \frac{\prod_{a=1}^j(l+a)}
                    {\sqrt{\prod_{a=1}^{g}(l+a)}} .
\]
For $g=1$ the only allowed case is $p=1,j=0$, giving the claim. For $g\ge2$ the numerator factor $(l+1)^p\prod_{a=1}^j(l+a)$ is at most $(l+1)(l+2)$ since $p+j\le2$. The denominator including $m+1$ is at least $(l+3)\sqrt{(l+1)(l+2)}$. This explains the role of removing the linear transverse principal error.

Choose $D_0>\max(J,2H,1)$ first. For each differentiated coefficient the exponential factor left after division is $(H/B_0)^g(H/D_0)^b D_0^j$. The sum over the fixed derivative types, $g\ge1$ and $b\ge0$, times the fixed constant in (I9), is smaller than $1/2$ for $B_0$ sufficiently large. With $B_0\ge H$ and $C_6$ large, the first line of (I9) uses at most the other half, since $(m+q)!/\sqrt{m!}\ge q!$. This proves (I10).

Apply one-dimensional $H^1$ embedding successively in $s\in I$, $\theta\in(0,\alpha)$ and $\log\rho\in\mathbb R$ to $\rho^{-\lambda_m}\mathcal R_m v$. All mixed derivatives of order at most one in each variable have $L^2(d\mu)$ norms bounded by $C(m+1)^2(M_{m,0}+M_{m,1})$. Indeed the log-radius derivative introduces $E-\lambda_m$ and at most one $D$ is used with it. We obtain after increasing constants
\[
          |\mathcal R_m v|\le C_7 C_8^m\sqrt{m!}\,\rho^{m+\delta}. \tag{I12}
\]
Every homogeneous Taylor term vanishes on both whole coordinate axes, since it vanishes on the two face half-rays and is polynomial. Consequently for $\theta=\pi,\pi/2$ and small positive $\rho$ the left side in (I12) equals $|u|$. Choose $m=\lfloor c_0/\rho^2\rfloor$ with $C_8\sqrt{c_0}<1/2$, and use $\sqrt{m!}\le m^{m/2}$. On both continued half-rays we have
\[
                   |u|\le C_9\exp(-c_1/\rho^2).                   \tag{I13}
\]
We have not inferred vanishing merely from a flat Taylor series.

## 6. A tangent ball gives a sufficiently wide complex sector

Fix $s\in I$ near the chosen point and take the continued half-ray $\theta=\pi$. In physical space it is an analytic curve $X(\rho)$ with
\[
         X(\rho)=p+\rho n+O(\rho^2),\qquad p=\gamma(s),\qquad
         n=-e_1(s)=\nu_B(p).
\]
The continuation is along wall $A$, but its initial velocity is the outward normal of wall $B$. The open ball $\mathcal B$ of a sufficiently small radius $a$ centered at $p+a n$ lies in the fluid side of $B$, hence in the fluid side of $C$, and its closure except for $p$ is also there. This follows in coordinates tangent to $B$ by bounding the graph by a constant times squared tangential distance and choosing $1/(2a)$ larger than that constant. Take the ball sufficiently small to stay in the original local patch. The real curve lies in $\mathcal B$ for small positive $\rho$ because $|X(\rho)-p-a n|^2=a^2-2a\rho+O(\rho^2)$.

Green's representation inside $\mathcal B$ uses the single and double layer kernels of $\Gamma(X-y)=e^{ik|X-y|}/(4\pi|X-y|)$ against the true Cauchy data of $u$ on its sphere. These data are bounded by the smoothness assumption. The representation holds by Green's formula on concentric smaller balls and passage to the boundary, including at the unique contact point. We show that the restriction $u(X(\rho))$ extends holomorphically to
\[
                     0<|\rho|<\epsilon,\qquad |\arg\rho|<\pi/3,
                                                                    \tag{I14}
\]
with bound $C|\rho|^{-2}$.

Use the complexification of the analytic curve $X$ and the bilinear square $Q_y(\rho)=(X(\rho)-y)\cdot(X(\rho)-y)$. On the sphere write $Y=y-p$, so $2a n\cdot Y=|Y|^2$. Uniformly on the sphere,
\[
    Q_y(\rho)=\rho^2+|Y|^2
             +O\!\left(|\rho|\,|Y|^2+|\rho|^2 |Y|+|\rho|^3\right).
\]
The constant may depend on $a$. For $|\arg\rho|<\pi/3$,
$|\rho^2+|Y|^2|\ge\frac12(|\rho|^2+|Y|^2)$, by projecting onto the angular bisector of the two summands. The error is bounded by $C|\rho|(|\rho|^2+|Y|^2)$, so $|Q_y|\ge c(|\rho|^2+|Y|^2)$ for sufficiently small $\epsilon$. Choose the holomorphic square root on the simply connected sector with positive value for positive $\rho$. It depends continuously on the boundary point by that choice, for example by integrating the logarithmic derivative from a positive reference point. The exponential factor is uniformly bounded there. The kernel is bounded by $C(|\rho|^2+|Y|^2)^{-1/2}$, and its boundary normal derivative by $C(|\rho|^2+|Y|^2)^{-1}$, using $|X(\rho)-y|\le C(|\rho|+|Y|)$ for the complex vector norm. These uniform bounds give holomorphy of the integrated formula on compact subsectors and the claimed polynomial bound on the full sector.

For $\theta=\pi/2$ the curve has initial tangent $e_2=\nu_A$, so use the exterior ball of $A$ in the same way. All choices can be made on a shorter compact subarc by the analytic charts and uniform local curvature bounds.

## 7. A slit barrier excludes a nonzero holomorphic trace

Let $f$ denote either holomorphic trace from (I14), with the real-axis estimate (I13). Choose a sufficiently large $T>0$ and on the closed right half-plane set
\[
               g(\zeta)=c_2 (T+\zeta)^{-4/3}
                         f\big((T+\zeta)^{-2/3}\big),
\]
using the branch positive on the real axis and a nonzero constant $c_2$ sufficiently small. This is holomorphic on the open half-plane and continuous up to its finite boundary, with $|g|\le1$ by the polynomial bound. On the positive real axis for large $x$,
\[
                         \log|g(x)|\le -c_3 x^{4/3}.
\]
We prove $g=0$. On the right half-plane slit along $[R,2R]$ use the nonnegative harmonic function
\[
             h_R(\zeta)=\frac1R\int_R^{2R}
                       \log\left|\frac{\zeta+t}{\zeta-t}\right|\,dt .
\]
It vanishes on the imaginary axis, tends to zero at infinity for fixed $R$, and is bounded above by a constant $C_*$ independent of $R$, also on the slit by continuity of the integrated logarithm. Indeed rescale by $R$. On a fixed compact set the negative logarithm of the denominator is controlled in the integral by the positive part of $-\log|\Re(\zeta/R)-t/R|$, which has uniformly integrable singularity. At infinity the integrand tends uniformly to zero. The numerator stays away from zero in the closed right half-plane after rescaling.

On the slit the logarithm of $|g|$ is bounded above by $-c_3R^{4/3}$ and elsewhere by zero. Apply the subharmonic maximum principle off the slit to
\[
                  \log|g|+\frac{c_3 R^{4/3}}{C_*} h_R .
\]
The boundary upper limits are at most zero, including at infinity by truncation. Hence at any fixed $x_0>0$ and $R>2x_0$ sufficiently large,
\[
 \log|g(x_0)|\le -\frac{c_3R^{4/3}}{C_*}h_R(x_0),\qquad
 h_R(x_0)\ge\frac{2x_0\log2}{R}.
\]
The second inequality follows from $\log((1+y)/(1-y))\ge2y$ for $0<y<1$. Letting $R$ tend to infinity forces $g(x_0)=0$ for every such $x_0$. The identity theorem gives $g=0$ and then $f=0$. Applying this to both continuations at each $s$ proves the local assertion.

## 8. Return to one true plane wave

Take an admissible pair $A,B=RA$ with $R$ a half-turn preserving the incident plane and $C=A\cap B$ the inner envelope. Assume the exterior of $C$ is connected and the local setup of §1 holds at one edge point. In the transverse graph applications $C$ is Lipschitz and its exterior is the union of the two own exteriors, which meet near infinity. Let $U_C$ be the actual exterior Dirichlet solution for the unit incident plane with outgoing correction. Suppose $U_C$ is smooth up to the edge on the small neighborhood in §1. The inner face of $A$ already has zero trace from the boundary condition of $C$. By §§1–7 its **actual outer face** $\partial A\cap G_B$ has a nonempty open patch of zero trace adjacent to the chosen edge point.

If that whole outer face is a connected real analytic surface, the restriction of $U_C$ to it is real analytic because it lies in the open fluid of $C$. The zero trace continues along this surface. With separate components this argument needs one such patch on each component or an independently justified continuation to each. Assume the full wall of $A$ consists of these faces and their transverse seams as in the stated templates. Then $U_C$ restricted to the own exterior of $A$ has zero trace on the entire wall in the Sobolev trace sense. Indeed it has zero trace on each open face, and the smooth seam curves have zero surface area. Local $H^1$ regularity for the original Dirichlet field gives the needed trace on the smooth own wall. Exterior uniqueness with the same incident plane and radiation condition gives $U_C=U_A$ there. Since $C$ and the incident wave are $R$-invariant, $U_C$ is also $R$-invariant by exterior uniqueness. Its far field, hence that of $A$, is $R$-even. Rotation covariance then gives $F_A=F_{RA}$. The strict geometric inequality $A\ne RA$ remains required for a counterexample.

This is a sufficient test on the **actual inner-envelope field** under the stated analytic-wall and right-angle hypotheses. No example of a nonsymmetric pair meeting the smoothness hypothesis has been produced here. The test does not settle CB. It does not use a prescribed chamber eigenfunction, a field solving only near the seam, or decay of a truncated corner residual in place of true one-sided smoothness.

## 9. Failure checks

1. The nonanalytic smooth crossing of historical Proposition 102 in the supplied P-all.md prescribes its walls by a flat perturbation of a nodal equation. These walls do not satisfy analytic transverse charts (I1). The coefficient expansion with uniform exponential bounds used in (I8)–(I9), as well as holomorphic complexification of the **actual continued wall**, cannot be inferred from its real smooth data. That example is consistent with the present proof.
2. Merely flattening both walls by an arbitrary analytic straightening could leave a transverse second derivative term with $g=1$. The factor in (I11) for $p=2,j=0,g=1$ grows like $\sqrt m$. The quadratic conformal jet in (I1) avoids this loss. The exact right angle along the arc also fixes the transverse Dirichlet exponents used in (I7).
3. Flatness of a trace by itself is insufficient. For example $e^{-1/\rho}$ is bounded and holomorphic on the sector in (I14) and flat on the positive ray. The bound in (I13) has a stronger exponent, and the wide sector comes from a full tangent ball on the true fluid side. A narrow interior continuation with uncontrolled opening would not justify §7.
4. The algebraic Taylor subtraction in (I8) uses the whole-wedge polynomial tail. Cutting off that polynomial introduces extra commutators with the very jet coefficients one is trying to bound. The only cutoff commutator here involves the original field on a fixed annulus.
