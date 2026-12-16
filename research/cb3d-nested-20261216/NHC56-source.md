# NHC56-1. One source for both high profiles, with only polynomial growth in the disk order

Work in the true finite expanding one-sheet setting, in the real disk chart $x=z+i\rho=\psi(X)$, $y=z-i\rho=\psi(Y)$, $\psi(X)=c/X+\psi_0(X)$, $0\in L$, $D=\mathbb C\setminus L$. Use the actual coefficient-one incident and only its true outgoing perturbation $V$. Assume the pressure tail premise
\[
                 p(n)\le C e^{-c_0 n}.                             \tag{1}
\]
The contour identity itself will not require this quantitative assumption. The growth control will use it. We keep positive axial-end determinations, with signs chosen so the scattered part on this determination is the sum of the cosine and sine. The physical conjugate entry is obtained by conjugating and interchanging the physical arguments.

## 1. A single axial germ with no essential pole

Let $a(s)=V(s,s)$ be the diagonal trace taking the determination from the positive axial end. This is single-valued in $D$, by the product continuation of NRS-8 and cancellation of the cosine sign when both coordinates go around $L$. Put
\[
                   F(s)=e^{-iks}a(s),\qquad A(Z)=F(\psi(Z)).
\]
Then $F$ is holomorphic at infinity and vanishes there, so $A$ is holomorphic in the disk and $A(0)=0$. This statement uses the actual Sommerfeld solution. For instance the outgoing layer formula gives the distance from a source point $z',\rho'$ to the complex axial point $s$ as $\sqrt{(s-z')^2+\rho'^2}=s-z'+O(1/s)$ on this branch with a convergent expansion at infinity, uniform on the compact source. Removing $e^{iks}$ gives the claimed holomorphic germ. An incoming or additional smooth incident term is not included.

For a function $g$ holomorphic near the whole omitted continuum define
\[
 \mathcal Q[g]=\frac1{2\pi i}\int_{\Gamma_r}
                              F(t)e^{ikt}g(t)\,dt,\qquad
 \Gamma_r=\psi(\{|Z|=r\})
                                                                  \tag{2}
\]
with the **positive physical orientation** around $L$ and $r<1$ sufficiently close to one. The interior of this Jordan curve together with its boundary eventually lies in any prescribed open neighborhood of $L$, by compact exhaustion of $D$ from infinity. The value is independent of such $r$ by Cauchy's theorem on the intervening annuli. It is an analytic functional, with a constant times the supremum bound on each fixed such neighborhood. No finite distribution order in the physical $t$ coordinate is asserted.

For $x,y\in D$ let $R_t^2=(x-t)(y-t)$, choosing the root on the enclosed simply connected domain and starting with $R_t=s-t$ at $x=y=s$ on the positive remote axis. Then
\[
 \begin{split}
       V(x,y)&=\mathcal Q[e^{ikR_t}/R_t],\\
       S(x,y)&=i\mathcal Q[\sin(kR_t)/R_t],\qquad
       C(x,y)=\mathcal Q[\cos(kR_t)/R_t],\\
       V_\infty(\mu)&=\mathcal Q[e^{-ik\mu t}].
 \end{split}                                                       \tag{3}
\]
The far coefficient uses $V=e^{ikR}V_\infty(\mu)/R+O(R^{-2})$ at real spatial radius $R$. Both entries of the cosine and sine are fixed by this one source and conjugation, with the sign of $C$ tracked along the actual continuation.

Indeed the first integral solves the genuine three-dimensional equation, since for fixed $t$ it is the continued distance kernel with source on the complex axis. Its axial restriction is
\[
            e^{iks}\frac1{2\pi i}\int_{\Gamma_r}\frac{F(t)}{s-t}\,dt
                  =e^{iks}F(s)
\]
by the exterior Cauchy formula with the zero at infinity. A regular analytic axially symmetric solution is uniquely determined near this axis by its trace: for the coefficient of $\rho^{2j}$ the next coefficient is its negative $(\partial_z^2+k^2)$ derivative divided by $4(j+1)^2$. Equality at the positive end consequently gives equality on the product by continuation. The root in the integral changes sign on a single circuit in either variable and the sine does not, so the separate formulas follow by splitting the two continued determinations. For the last formula expand on the fixed contour at real infinity, $R_t=R-\mu t+O(R^{-1})$. The regular recurrence and the actual pole condition were essential here.

## 2. Polynomial control of the diagonal in disk coordinates

There are constants $C,P$ such that
\[
                   |A(Z)|\le C(1-|Z|)^{-P}.                       \tag{4}
\]
We include the diagonal step since a fixed compact opposite test alone is insufficient.

By (1) first-hit angular measures on the input circles and the short value definition, each fixed short modulus has uniformly bounded circular $p$ moment on the collar for sufficiently small $p>0$. This applies to the two determinations in absolute value, without a single-valued sign. Applying the area submean inequality on a disk of radius proportional to $1-|Z|$ and integrating the circle bounds over its radial range gives a pointwise power bound. For the full remote anchor circles in the low-leg calculations of N454 the same power bound follows from its formula (1). Indeed after the last small-circle crossing the radial leg length is $O(1+\log(1/(1-|Z|)))$ by the Cauchy derivative estimate on $\psi$, and the short log price on that leg is bounded by that same order. This proof includes a whole fixed exterior compact annulus of anchors; alternatively use the fixed-test transfer with the two factorials of N353.

Fix $X$ of depth $\delta=1-|X|$ small and take $|Y-X|=\delta/4$. Both endpoint depths are comparable to $\delta$. The disjoint bent legs of NNT42-2 §1 give a bound by $C\delta^{-P_1}$ for the unweighted cosine at every such pair. For clarity the endpoint separation used there follows here without requiring different radial levels. Use the two legs from a small common chart radius $r_*$,
\[
 z_j(r)=r\exp(i(\theta_j\pm\kappa(R_j-r))),
           \quad r_*\le r\le R_j,\quad 0<\kappa<1/10,
\]
where $R_j,\theta_j$ are the two endpoints and the signs separate the angles backwards. At all two leg parameters $r,r'$ one has separation at least $c\max(1-r,1-r')$. For depths much larger than $\delta$ this follows from a large radial difference or the sum of the two backward distances. At comparable depths, if that sum is less than a small constant times $\delta$, use the specified final separation, and otherwise use the increase of the smaller angle. Angles initially near $\pi$ remain uniformly separated. This proves the assertion and gives separation of each opposite starting anchor as well.

Here are the kernel bounds used with these legs. Write $x,y$ for the physical endpoints and $b,c_1$ for the starting anchors. For the meridian weight $\sqrt{x-y}$ the mixed multiplier is $-k^2/4+1/(4(x-y)^2)$. On the first initial-data leg the Riemann kernel of NAP36 and NNT42-2 has
\[
 P_0=(x-\xi)(y-c_1),\quad D_0=(x-y)(\xi-c_1),\quad
 \theta=P_0/D_0,\qquad
 \sum_{n\ge0}\frac{(-k^2 P_0/4)^n}{(n!)^2}
       {}_2F_1(1/2,1/2;n+1;\theta)
\]
with the regular start at zero. The other leg exchanges the arguments. A sufficiently short terminal piece of chart length $c'\delta$ has physical length $\le Cc'|x-y|$ by local distortion, so the series is controlled initially. Earlier on the leg the chart distances to both endpoints are $\gtrsim1-r$. Koebe covering on the chart disks then bounds $|d\xi|/|\xi-x|+|d\xi|/|\xi-y|+|d\xi|/|\xi-c_1|$ by $C\,dr/(1-r)$. In particular $\int(|d\log\theta|+|d\log(1-\theta)|)=O(1+\log(1/\delta))$ outside the initial piece. The first-order system for the Gauss function $F_0={}_2F_1(1/2,1/2;1;\theta)$ uses $dF_0=(\theta F_0')d\log\theta$ and $d(\theta F_0')=(\theta F_0'+F_0/4)d\theta/(1-\theta)$. It therefore costs only a power of $\delta^{-1}$. For $n>0$ use
\[
      P_0^n F_n(\theta)
           =D_0^n n\int_0^\theta(\theta-u)^{n-1}F_0(u)\,du .
\]
This identity follows by the regular series and continuation, with the indicated path. The factors $|D_0|\le C|x-y|$, $\sup|\theta|\le C/|x-y|$ and total variation of $\theta$ at most $C(1+\log(1/\delta))/|x-y|$ give a bound by $C^n(1+n)^3\delta^{-C}$ for these terms and their first variation by direct differentiation. The two factorials sum. Here $|x-y|^{-1}\le C\delta^{-6}$ for example, by applying the univalent distortion and covering inequalities to $1/\psi$ and using the separation in the chart. Thus the initial data, the Riemann integrals and the removal of the weight all cost just powers. This verifies the claimed bound on the whole small $Y$ circle.

The unweighted cosine on the product is regular also at $Y=X$ on the chosen local determination. Use the ordinary maximum principle in that $Y$ disk and add the bounded entire sine. The demodulating exponential on the bounded low collar costs a fixed factor. This proves (4). In particular the argument does not require that near-boundary axial limits extend through a smooth physical boundary chart.

## 3. Whole source recovery by the angular jet at the physical pole

Write $A(Z)=\sum_{j\ge1} a_j Z^j$. Then $|a_j|\le C(1+j)^P$ by (4) on radius $1-1/(j+1)$. All $a_j$ are determined successively by the derivatives of $V_\infty$ at $\mu=1$. In fact
\[
 F(s)=\sum_{n\ge0} s^{-n-1}
                (-ik)^{-n} V_\infty^{(n)}(1)
\]
for sufficiently large $|s|$, by expanding the first equation of (3) on the positive axis and then continuing. Substitution of $s=\psi(Z)$ gives a triangular determination through order $n+1$ with nonzero diagonal factor $c^{-n-1}$. Hence the same entire angular jet fixes **both** the actual nonplane cosine and its entire sine. This uses the prescribed unit plane subtraction first. As in the mixed countertests, an unremoved incident correction normally has no such decaying holomorphic axial germ.

Equivalently in (3) substitute the sum of $a_j \phi(t)^j$, $\phi=\psi^{-1}$. For each compact family of physical ordinary pairs in the open product the tail after degree $N$ is bounded by $C_r(1+N)^P r^N$, with any fixed $r<1$ enclosing those pairs in the sense $r>\max(|X|,|Y|)$. This follows by evaluating (2) on that fixed contour, where the kernels and required finitely many derivatives have bounded determinations. It does **not** make a finite jet into an exact test.

The functional in (2) does have a finite-order representation on a *disk* circle in Fourier terms. For example $A(Z)e^{ik\psi_0(Z)}\psi'(Z)$ has only nonnegative powers, by (4) and Cauchy bounds, except for a possible simple pole at zero, and its coefficients have at most polynomial growth. On $\Gamma_r$ the remaining test factor is $e^{ikc/Z}g(\psi(Z))$. This last factor need not have a smooth boundary limit on the circle. No distributional pairing between arbitrary rough angular tests is licensed, nor does (4) convert to a bound by a power of the inverse physical distance to $L$ in a possible fjord. The expression at every fixed contour remains exact.
