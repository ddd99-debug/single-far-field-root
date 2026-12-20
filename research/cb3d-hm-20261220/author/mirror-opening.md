# Narrow planar openings exclude an exact mirror match at arbitrary depth

HM author proof. This note is self-contained apart from standard elliptic, Hilbert-space and Fourier facts. It concerns the actual unit plane and the complete three-dimensional radiating solution. In particular neither the pressure of the wall nor the phase of an incident cylindrical wave is a free input.

## 1. Theorem

Let the mirror be $x=0$, with $u\in\mathbb R^2$ the horizontal coordinates. The unit direction $d=(0,d')$ is parallel to it. Let $A$ be a legal sound-soft obstacle of the CB problem, $M$ the mirror, and $E$ the unbounded common fluid of $A$ and $MA$. Suppose a nonempty bounded planar open set $D$, smooth and possibly with several components or holes, is contained with its closure in a disk of radius $R$. Take a real smooth graph $x=f(u)$ on $\overline D$ with $f=0$ at the rim $\partial D$. Put $h=f$ in $D$, zero off $D$. The theorem uses the following three hypotheses.

* the graph over $\overline D$ is part of the genuine Dirichlet wall smooth through every rim,
* $\{x<h(u)\}$ lies in the own exterior of $A$,
* $x=0,\ u\notin\overline D$ lies in $E$.

There exists an **absolute** $c_0>0$ such that for $kR<c_0$ the complete complex far fields of $A$ and $MA$ for $p=e^{ikd'\cdot u}$ cannot be equal. The bound is on the opening alone. There are no bounds on the graph heights on either side, slopes, curvatures, number of chambers, or the size of the rest of the body. In particular the positive part of the graph can be the entire closing wall of a deep hidden chamber. No rotational or additional reflection symmetry is required. Section 8 allows a non-graph hidden chamber under a separate transverse confinement assumption.

The main issue is the continuous axial spectrum of a long thin cylinder. An absolute-value bound on the outgoing interaction over its whole length can grow logarithmically in the length. We will retain the two propagating axial phases and control the nonoscillatory parts by one-sided integral equations. It is important to prove that the **actual pressure** supplies the right sign in these equations. A positive comparison solution for a different equation will be used to do so.

Rescale lengths to $k=1$ and center the disk by a horizontal translation. Divide the total by the resulting constant incident phase to retain the incident wave $p=e^{id'\cdot u}$ exactly. In the new coordinates put
\[
             t=-x,\qquad r=|u|,\qquad
             \epsilon=2kR,\qquad L=\log(1/\epsilon),
\]
where $kR$ on the right is the original product. The physical graph and functions are now in scaled variables. Work for $\epsilon$ sufficiently small. The **artificial** cylinder $r=\epsilon$ is separated from all graph sources by at least $\epsilon/2$.

Assume equality of the far fields. The equal incident plane under reflection, direct uniqueness, Rellich and continuation in $E$ give $U=U\circ M$ there for the actual total field of $A$. On $t=0$, off $\overline D$, its $t$ derivative is zero. In fact
\[
                       U=\nabla U=0
                   \quad\text{on }t=0,\ u\in\partial D .           \tag{V1}
\]
By genuine smoothness through the rim the plane derivative tends to zero at every rim point. Together with the two tangential derivatives of the zero graph trace this gives the full gradient condition. Write $\mathcal L=\{t>-h(u)\}$. The argument keeps the true field on all of $\mathcal L$, including its part in $t<0$.

Write $a=U|_{r=\epsilon,t\ge0}$, extended evenly in $t$, and solve $(-\Delta+1)W=0$ in the exterior cylinder $r>\epsilon$ with trace $a$. Use the transverse decaying solution for $p|_{r=\epsilon}$ and the finite-energy solution for the remainder. Both exist by lifting the data and coercivity, respectively on the exterior of the disk and of the cylinder. The remainder in $a$ and any fixed derivatives along the side are $O(1/|t|)$ for large $|t|$ by the outgoing representation from a large sphere. The trace is smooth at zero by reflection. The real modified equation is used for comparison only.

Use $J_0$ for the regular Bessel function equal to one at zero and $K_m$ for a positive decaying modified Bessel function of order $m\ge0$. Put
\[
    M_m(s)=-\sqrt s\,K_m'(\sqrt s)/K_m(\sqrt s),\qquad s>0 .
\]
Define

\[
 \begin{split}
  \mathcal H&=-\Delta+1-2{\bf1}_{r<\epsilon},\qquad
        \mathcal H_u=-\Delta_u+1-2{\bf1}_{r<\epsilon},\\
  P(r)&=\begin{cases}
        J_0(r)/J_0(\epsilon), & r\le\epsilon,\\
        K_0(r)/K_0(\epsilon), & r\ge\epsilon,
         \end{cases}\\
  \lambda&=\epsilon J_0'(\epsilon)/J_0(\epsilon)+M_0(\epsilon^2)
            =L^{-1}+O(L^{-2}),\\
  b(t,\phi)&=\frac{\epsilon}{\lambda}
           (\partial_r U-\partial_r W)|_{r=\epsilon},\qquad
     B=1+\|b\|_\infty .                                            \tag{V2}
 \end{split}
\]
Here $b$ denotes the **normalized jump**. Extend it evenly in $t$. All constants below are absolute. The comparison function $P$ is positive and has jump $\lambda/\epsilon$. The operator $\mathcal H$ is the one used for comparison on both sides of the cylinder. The true exterior remains outgoing and will be used to compute the jump.

We record the elementary estimates for this comparison problem. With $\rho>1$ let $v_{m,s}(\rho)=K_m(\rho\sqrt s)/K_m(\sqrt s)$. Then
\[
   M_m(s)=\min_{v(1)=1}\int_1^\infty
      \left(|v'|^2+(m^2/\rho^2+s)|v|^2\right)\rho\,d\rho
     \le C(1+m+\sqrt s).
\]
The minimizer is $v_{m,s}$ by its equation and decay. Integrating by parts gives its boundary derivative. Use $e^{-(1+m+\sqrt s)(\rho-1)}$ for the upper bound. Also
\[
 \begin{split}
     M_0(s)&=(\log(1/\sqrt s)+O(1))^{-1} \quad(s\downarrow0),\\
     \|v_{0,2\epsilon^2}\|_{L^2(\rho\,d\rho)}^2
           &\le C/(\epsilon^2 L^2),\\
     \|v_{m,2\epsilon^2}\|_{L^2(\rho\,d\rho)}^2
           &\le C L\qquad(m\ge1).
 \end{split}
\]
For the first estimate one can use the positive decaying solution $K_0(z)=\int_0^\infty e^{-z\cosh q}\,dq$, whose equation follows by differentiation and integration by parts. At zero it has the form $A\log z+B_0+O(z^2(1+|\log z|))$, $A\ne0$, with derivative error $O(z(1+|\log z|))$. This follows by reduction of order using the regular solution $1+O(z^2)$ and its even power series. The regular solution alone cannot decay, by the positive energy identity. The order-one solution can be taken to be $-K_0'$, so is comparable to $1/z$ at zero. Both decay exponentially at infinity by the integral. These estimates after scaling give the displayed squared norms for $m=0,1$. For $m>1$ use $0<v_{m,s}\le v_{1,s}$ by the ordinary differential equation comparison with the larger nonnegative potential. Finally $J_0(z)=1+O(z^2)$ and $J_0'(z)=O(z)$ by its regular power series. This proves the estimate for $\lambda$ in (V2).

For each fixed candidate $a,b$ are continuous and bounded, with an angular function independent of $t$ plus an $L^2$ remainder. The modified derivative is continuous and bounded by local boundary regularity on unit patches with the fixed radius, the smooth side data, and the finite-energy bound on the nonconstant-in-$t$ part. Its $L^2$ remainder follows from the bound on $M_m$ using the Fourier representation in §3. No uniform physical derivative bound is assumed.

## 2. Comparison and the compact physical source

On the graph domain glue $U$ for $r<\epsilon$ to $W$ outside, calling the result $V$. It solves the comparison equation with jump $(\lambda/\epsilon)b$ on $r=\epsilon,t>0$, Dirichlet graph, Neumann plane off $\overline D$, including its part inside the artificial cylinder. We will use positivity for such comparison problems. On full horizontal slices,
\[
   \int_{r<\epsilon}|v|^2\le C\epsilon \int_{\mathbb R^2}
                      (|\nabla_u v|^2+|v|^2)
\]
by Hölder and the two-dimensional $H^1$ to $L^4$ embedding. This also holds after extension by zero through the graph for tests of zero graph trace. For $t<0$ in the original subgraph all of the boundary of that slice is Dirichlet up to negligible exceptional slices, as follows also from zero extension locally through the smooth graph. Thus the form of $\mathcal H$ controls the $H^1$ norm uniformly for small $\epsilon$. For functions with nonnegative graph data and jump, homogeneous equations and zero exterior Neumann derivative, comparison gives nonnegativity provided the squared volume norm in $|t|\le T$ is $O(1+T)$. Indeed test by the negative part times a squared cut-off in $|t|$ and $r$ up to $2T$, equal to one up to $T$, with gradient bounded by $C/T$. The form on the cut negative part is at most the integral of the squared gradient of the cut-off times the squared negative part. This is $O(1/T)$, and coercivity gives the assertion. Throughout this proof such growth bounds at infinity need not be uniform in the candidate.

Take $V_1$ to be the comparison solution with normalized jump one, the same graph and the same Neumann condition. It is obtained by subtracting $P$, lifting the resulting compact graph data and solving the coercive problem for the finite-energy part. Similarly let $F_b$ solve the full-space comparison equation with normalized jump $b$ on the entire side $r=\epsilon$ and no obstacle. Use the transverse solution for the $t$-independent part and the coercive volume problem for the $L^2$ side remainder. The latter is even in $t$. These constructions use standard trace bounds on each fixed Lipschitz domain. Applying comparison to all real projections gives
\[
    0\le V_1\le P,\qquad |V|\le B V_1,\qquad |F_b|\le B P .         \tag{V3}
\]
Here and below $P\le2$ and $\|P\|_{L^1(du)}+\|P\|_{L^2(du)}\le C/L$ by the logarithmic singularity and exponential decay of $K_0$ and the area of the inner disk.

For full-space formulas extend the true field on $t>0$ by zero across the inner graph into the removed portion, then evenly to $t<0$, denoting it by $\widetilde U$. This is **not** the original solution in the hidden cap. Its plane jump must be retained. Likewise extend the glued comparison field from $t>0$ by zero and even reflection, writing $\widetilde V$. Let
\[
            S=(\Delta+1)\widetilde U .
\]
This is a compact finite measure, supported in $r\le\epsilon/2$, $|t|\le\max(0,-\min f)$. It consists of the actual inward-fluid derivative on the graph portions in $t>0$ and their reflections, plus the plane derivative jump across the portion of the plane over $\overline D$ at $t=0$. To see this without regular-level assumptions on $f=0$, first extend the original smooth Dirichlet field by zero above its graph. This is locally Lipschitz and gives the ordinary graph pressure measure. In the open half-space $t>0$ restrict that identity. In cutting it off at $t=\eta>0$ and sending $\eta\downarrow0$, the one-sided $t$ derivatives converge pointwise for almost every $u$, bounded on compact sets by actual smoothness, and give the plane jump after reflection. Exterior plane derivatives there are zero. Graph portions lying in the plane itself are covered by this one-sided rule. The support need only be compact for the individual candidate.

Let $\Phi_\pm(X)=e^{i|X|}/(4\pi|X|),e^{-|X|}/(4\pi|X|)$ respectively. The exterior evenness at a match identifies the full outgoing end of $\widetilde U$, so
\[
     \widetilde U=p-\Phi_+*S,\qquad
     \mathcal H\widetilde V=(\lambda/\epsilon)b\,dS_{r=\epsilon}-S. \tag{V4}
\]
The second identity follows from the same extension, since $W$ is even and the glued derivative has exactly the jump (V2). It will control the central plane term without guessing its sign or treating the two physical fields in the hidden chamber as equal.

Two estimates will be useful. First for each longitudinal interval $I$ of length at most four, inside $t>0$ and at distance at least one from zero,
\[
                         |S|(I\times\mathbb R^2)\le C B/L .       \tag{V5}
\]
Indeed $V_1$ has nonnegative inward-fluid derivative at the smooth graph. On that open graph (V3) bounds $|S|$ by $B$ times this positive pressure. Extending $V_1$ by zero on $t>0$ gives $\mathcal H(P-V_1)$ equal to the positive pressure there. Pair with a nonnegative cut-off of $t$ equal to one on $I$, supported in $t>0$ with bounded derivatives and support length at most eight. The result is at most $C\int P\,du$ by (V3), using radial cut-offs tending to one. Reflection gives the same estimate on the other side.

Second,
\[
                  \|\widetilde V\|_{H^1(|t|\le 5)}\le C B/\sqrt L .
                                                                         \tag{V6}
\]
Test the comparison equation for $V$ on the **original** graph domain by its conjugate times a squared cut-off in $|t|\le6$, equal to one up to five. The side term is bounded by $C B^2\lambda$ by (V3), and the volume terms can be absorbed up to $C B^2/L^2$ by the bound on $P$. The zero extension on $t>0$ and its even reflection preserve the estimate. No derivative of the graph occurs in these two bounds.

## 3. The complete radiating side map and its two axial phases

Let $N$ be the side operator giving minus the radial derivative at $r=\epsilon$ of the modified decaying solution. Thus on angular order $m\in\mathbb Z$ and axial frequency $\xi$ (phase $e^{-i s\xi}$ in the transform),
\[
                   \epsilon N=M_{|m|}(\epsilon^2(1+\xi^2)).
\]
This follows by separation in the finite-energy problem, with $\xi=0$ on $s$-independent data. The outgoing field will be calculated from the three-dimensional **outgoing** kernel in (V4). There is no imposition of a modified radiation law on it.

For a unit horizontal vector $\omega(\phi)$ and transverse source coordinate $u$ put
\[
  G(\rho)=\frac{e^{i\rho}-e^{-\rho}}{4\pi\rho},\qquad
  Q(s,r,\phi,u)=G\left(\sqrt{s^2+|r\omega(\phi)-u|^2}\right).
\]
Define
\[
         K(s,\phi,u)=
           \frac{\epsilon}{\lambda}
               \left( \partial_r Q|_{r=\epsilon}
                         +N[Q|_{r=\epsilon}]\right),               \tag{V7}
\]
where $N$ acts in $s,\phi$. Then
\[
    b(t,\phi)=b_p(\phi)-\int K(t-s,\phi,u)\,dS(s,u),\qquad
        b_p=\frac{\epsilon}{\lambda}(\partial_r p+Np)|_{r=\epsilon}.
                                                                         \tag{V8}
\]
Indeed in the exterior cylinder the Yukawa potential $\Phi_-*S$ is the modified extension of its own trace. It is smooth there with positive distance to the compact source and decays exponentially. Thus its derivative plus $N$ applied to its trace vanishes. Subtract it inside the potential of (V4) before taking the jump. The remaining potential gives (V7)–(V8) by linearity. The estimates below also justify integration against the finite measure $S$ in this formula. From the plane series $p(\epsilon\omega)=1+O(\epsilon)$ in each fixed angular $C^l$ norm, and its angular mean is $J_0(\epsilon)$. The mean of $b_p$ is exactly $J_0(\epsilon)$ by (V2). Using $M_m(\epsilon^2)\le C(1+m)$ on the nonzero orders and the convergent differentiated angular series gives
$\|b_p-1\|_\infty\le C\epsilon L$.

Uniformly for $|u|\le3\epsilon/4$ and all $s,\phi$ we have
\[
 \begin{split}
 K(s,\phi,u)&=\alpha\,\frac{e^{i|s|}}{1+|s|}
                              +O((1+|s|)^{-2}),\\
 \alpha&=\frac{M_0(2\epsilon^2)}{4\pi\lambda}>0,\qquad \alpha\le C,\\
 \|\chi(u/\epsilon)K(t-s,\phi,u)\|_{H^1(ds\,du)}&\le C
                         \quad\text{for every }t,\phi .           \tag{V9}
 \end{split}
\]
Here $\chi$ is a fixed smooth cut-off equal to one near the closed disk of radius $1/2$ and zero outside the disk of radius $3/4$.

### Proof of (V9)

Write $Q_m$ for the angular Fourier coefficients at $r=\epsilon$, with the usual normalization $1/(2\pi)$. In this paragraph and the kernel calculation use $m\ge0$ since the bounds depend only on absolute angular order. We detail three parts of the estimate.

**Absolute estimates.** The function $G$ and its first two ordinary derivatives are bounded up to zero and $O((1+\rho)^{-1})$ at infinity. In differentiating the three-dimensional function, the Euclidean Hessian can additionally cost $C/\rho$ at zero. Here $d=|\epsilon\omega-u|$ satisfies $\epsilon/4\le d\le2\epsilon$. For any fixed $j\ge1$ and $\rho=(s^2+d^2)^{1/2}$ one has $|\partial_\phi^j \rho|\le C_j\epsilon^2/\rho$ since all nonconstant derivatives of $d^2$ are $O_j(\epsilon^2)$ and $\rho\ge\epsilon/4$. Consequently
\[
 \begin{split}
   |Q_0|&\le C/(1+|s|),\\
   |Q_m|&\le C_N m^{-N}\epsilon/(1+s^2)\quad(m\ge1),\\
   \|Q_m\|_{H^1(ds)}+\sqrt\epsilon\,\|Q_m\|_{H^2(ds)}
                        &\le C_N(1+m)^{-N}                        \tag{V9a}
 \end{split}
\]
for each fixed integer $N\ge1$.

Indeed the nonconstant modes use integration by parts in $\phi$. In $|s|\le2$, a first spatial derivative in $s,u,r$ of $Q$ remains bounded after any fixed number of angular derivatives, and a second costs at most $C_j/\rho$. This follows by the chain rule since each angular differentiation of the position contributes $O(\epsilon)$ and $\epsilon\le4\rho$. The squared integral of $\rho^{-1}$ in $s$ costs $O(1/\epsilon)$. In $|s|\ge2$ these fixed-order derivatives are all $O_j(1/|s|)$, and the nonconstant angular derivatives of $Q$ itself are $O_j(\epsilon^2/s^2)$. The direct term $\partial_r Q$ is bounded everywhere and $O(|s|^{-2})$ at infinity.

For $m=0$ the positive multiplier estimate of §1 gives
\[
          M_0(\epsilon^2(1+\xi^2))/\lambda
                           \le C(1+L\epsilon^{3/4}|\xi|).
\]
Indeed up to $|\xi|=\epsilon^{-3/4}$ use the small positive argument logarithmic estimate, then the energy upper bound $C(1+\epsilon\sqrt{1+\xi^2})$. Its application to $Q_0$ is bounded in $H^1(ds)$ by (V9a), hence in supremum norm. For $m\ge1$ use instead the multiplier bound $C L(m+\epsilon|\xi|)$. Interpolating the $L^2(ds)$ and $H^2(ds)$ bounds in (V9a) for $m\ge1$ bounds the $H^1(ds)$ norm of $Q_m$ by $C_N m^{-N}\epsilon^{1/4}$, which suffices as well. Thus the multiplier outputs sum absolutely in $H^1(ds)$ with a uniform bound.

**Test norm.** The scaled cut-off $\chi(u/\epsilon)$ costs one inverse power of $\epsilon$ upon differentiation, but sits on transverse area $O(\epsilon^2)$. With this convention, the preceding derivative estimates give
\[
 \begin{split}
  \|\chi Q_0\|_{H^1(ds\,du)}
             +\|\chi\partial_r Q\|_{H^1(ds\,du)}&\le C,\\
  \|\chi Q_m\|_{H^1(ds\,du)}&\le C_N\epsilon m^{-N}\quad(m\ge1),\\
  \|\chi\partial_s Q_m\|_{H^1(ds\,du)}&\le C_N(1+m)^{-N}.
 \end{split}
\]
For instance the second line uses the $O(\epsilon)$ size of the nonconstant modes against the scaled cut-off derivative and bounded first derivatives of $Q$ on $|s|\le2$. The last line uses at worst $C_j/\epsilon$ pointwise for second derivatives on this interval, which is enough by the area factor. The bounds for large $|s|$ are square integrable. The same multiplier bounds now prove the last assertion of (V9) by summation. The kernels are smooth on this separated test region for each $\epsilon>0$, as follows by keeping finitely more derivatives for the Fourier estimates.

**Tail.** We need a localized bound on the difference of the multiplier from its value at axial frequency one. For each $m$ let $A_m$ be the nonnegative radial Dirichlet operator $-\partial_\rho^2-\rho^{-1}\partial_\rho+m^2/\rho^2$ on $\rho>1$ with measure $\rho\,d\rho$, defined by its closed energy form. For $s_0>0$ and $s>0$, integration by parts and the radial equation give
\[
   M_m(s)-M_m(s_0)=(s-s_0)
                 \int_1^\infty v_{m,s}v_{m,s_0}\rho\,d\rho .
\]
The difference of the two solutions has zero boundary value, so
\[
     v_{m,s}=v_{m,s_0}-(s-s_0)(A_m+s)^{-1}v_{m,s_0}.
\]

Use $s_0=2\epsilon^2$. By the spectral theorem the multiplier
\[
       \frac{M_m(\epsilon^2(1+\xi^2))-M_m(2\epsilon^2)}
                      {\lambda(\xi^2-1)}
       =\frac{\epsilon^2}{\lambda}\int_0^\infty
           \frac{q+2\epsilon^2}{q+\epsilon^2(1+\xi^2)}
                                     \,d\nu_m(q)
\]
has a nonnegative inverse Fourier kernel $R_m$, a mixture of exponentials $e^{-a|s|}$ with $a\ge1$. Here $\nu_m$ is the positive spectral measure of $v_{m,2\epsilon^2}$ with total mass equal to its squared norm in §1. In fact the inverse of $(a^2+\xi^2)^{-1}$ is $e^{-a|s|}/(2a)$. Evaluating the positive multiplier at zero and using §1 gives
\[
    \|R_m\|_1\le(2\epsilon^2/\lambda)\|v_{m,2\epsilon^2}\|_2^2
       \le \begin{cases} C/L,&m=0,\\
                         C\epsilon^2 L^2,&m\ge1.
             \end{cases}
\]
The $e^{|s|/2}$-weighted integral is at most twice this bound, and the pointwise values on $|s|\ge1$ are bounded by $C e^{-|s|/2}\|R_m\|_1$ by monotonicity.

Apply $R_m$ by convolution to $(-\partial_s^2-1)Q_m$. For $m=0$ the input has bounded $L^1$ norm. Indeed the second derivative of $G(\sqrt{s^2+d^2})$ on $|s|\le2$ is a bounded term plus one bounded by $C d^2/(s^2+d^2)^{3/2}$, with integral bounded independently of $d$. For $|s|\ge1$ the input is $O(|s|^{-2})$, by direct differentiation. Thus the convolution is $O(|s|^{-2})$ for $|s|\ge2$. For $m\ge1$ the input is bounded by $C_N m^{-N}\epsilon^{-1}/(1+s^2)$ by the same local derivative bounds and angular differentiation at infinity. The convolution bound then costs $C_N m^{-N}\epsilon L^2/(1+s^2)$, summable uniformly.

The terms left after these convolutions are $M_m(2\epsilon^2)Q_m/\lambda$. For nonzero orders their absolute sum is at most $C\epsilon L/(1+s^2)$ by (V9a). For $m=0$ and $|s|\ge2$ we have $Q_0=e^{i|s|}/(4\pi(1+|s|))+O(|s|^{-2})$. This yields the tail and completes (V9).

### Extraction of the two amplitudes

Choose a fixed even smooth $\eta(s)$, zero up to $|s|=2$, one for $|s|\ge3$. The contribution of $(1-\eta)S$ to (V8) is $O(B/\sqrt L)$ uniformly in $t,\phi$. Indeed use the test $(1-\eta(s))\chi(u/\epsilon)K(t-s,\phi,u)$ in (V4). Its $H^1$ norm is bounded by (V9), and it vanishes at $r=\epsilon$. The result follows by (V6). The test is legitimate by smooth approximation in $H^1$ and uniform approximation on the compact support, using its continuity and the fact that $S$ is a finite measure.

Let $d\sigma(s)$ be the projection of $\eta(s)\,dS(s,u)$ to the $s$ axis. Fix a smooth function $f_+(x)$ equal to zero for $x\le0$ and $1/(1+x)$ for $x\ge1$, with bounded derivative on the transition. Put
\[
 \begin{split}
   u_+(t)&=\alpha\int f_+(t-s)e^{-is}\,d\sigma(s),\\
   u_-(t)&=\alpha\int f_+(s-t)e^{is}\,d\sigma(s),\\
   d_*(t)&=1-e^{it}u_+(t)-e^{-it}u_-(t).
 \end{split}
\]
Then
\[
  \|b-d_*\|_\infty\le C B/\sqrt L,\qquad
       \|u_\pm'\|_\infty\le C B/L,\qquad \|u_\pm\|_\infty\le C B.   \tag{V10}
\]
Indeed the first estimate follows from (V8)–(V9), the central bound, the estimate for $b_p-1$ and summing the $(1+|t-s|)^{-2}$ error by (V5). The second uses the same summability for $f_+'$. For the third, the sum $e^{it}u_+(t)+e^{-it}u_-(t)$ is bounded by $C B$. Its value at $t+\pi/2$ controls the difference at $t$ using the derivative bound. The two traveling amplitudes are therefore separately controlled, and $d_*$ and its first derivative are bounded by $C B$. Up to this point there is **no** smallness assertion for $u_\pm$ themselves.

## 4. A positive comparison density of bounded variation

An auxiliary comparison problem will give an axial density for estimating whole families of pressure integrals. It does not replace the true positive wall in the physical problem.

Consider the closed symmetric set
\[
       \mathcal D=\{r\le\epsilon,\quad |t|\le (-h(u))_+\}.
\]
It includes a screen at $t=0$ over the entire disk. Use the same full-space comparison operator $\mathcal H$. Let $V_*$ be its solution with normalized jump one at $r=\epsilon$ and Dirichlet zero on $\mathcal D$, extended by zero there. Precisely $Y=P-V_*$ is in $H^1(\mathbb R^3)$, agrees with $P$ on $\mathcal D$, and solves the homogeneous variational equation against all tests vanishing on $\mathcal D$.

Here the condition means equality almost everywhere in the volume and equality of the trace on the disk in the plane. These conditions give a closed affine space and include the true graph traces on the two sides by slicing. The space is nonempty by cutting $P$ off at large heights. Existence and uniqueness follow by the coercivity of §2. The solution is even, and $0\le V_*\le P$ by comparison. No regularity of an intersection of the two faces is needed.

For $t>0$ the original $V_1$ is at least $V_*$. Indeed their difference has zero side jump and nonnegative graph data, zero exterior plane derivative and nonnegative trace on the rest of the lower cut $t=0$. Apply the same comparison to $t>0$ on the true fluid, now imposing zero trace for tests on the interior cut. In particular on extending by zero in the solid portion of $t>0$,
\[
                  0\le P-V_1\le Y,\qquad
                   |F_b-\widetilde V|\le 2B Y.                    \tag{V11}
\]
For the latter inequality, compare the real projections of $F_b-V$ to $2B Y$ on that same cut domain. They have zero side jump and exterior Neumann derivative. The graph bound is (V3), and on the disk cut $Y=P$ while both separate fields are bounded by $B P$. In the solid portion $Y=P$ as well. Extend the inequality by reflection.

In addition $Y(t,u)$ is nonincreasing in $t>0$. For $\tau>0$ compare $V_*(t+\tau,u)$ with $V_*(t,u)$ on $t>-\tau/2$. There $|t+\tau|\ge |t|$, so the shifted removed set is contained in the original one. The two fields agree at $-\tau/2$ by evenness. Their side jumps agree, and the difference in the indicated order is nonnegative on the original removed set. The negative part, extended by zero through the comparison plane, is an admissible test for both problems. Indeed on the removed set the negative part has zero trace and is zero in its volume, including the shifted conditions by the inclusion and the vertical trace property. The difference is in $H^1$ since the two background terms $P$ cancel. Coercivity gives the inequality. This proves monotonicity, with measurable monotone representatives as needed.

Set
\[
          n(t)=\int_{\mathbb R^2}Y(t,u)\,du .
\]
It is even, nonnegative, nonincreasing on the positive ray, and bounded by $C/L$. We use the two auxiliary transverse functions defined by the equations below, whose estimates are given alongside.
\[
          \mathcal H_u\gamma=1,\qquad \mathcal H_u q=P,\qquad
          1\le\gamma\le1+C\epsilon,\qquad 0\le q\le C/L .           \tag{V12}
\]
Here $\gamma-1$ solves with right side $2{\bf1}_{r<\epsilon}$ and lies in $H^1$, as does $q$. The estimates follow by coercivity and then the full-plane $H^2$ estimates for $-\Delta_u+1$ with $L^2$ right sides of sizes $C\epsilon$ and $C/L$ respectively, followed by embedding. The signs follow by the negative-part test.

In $|t|>0$ away from the plane, $\mathcal H Y$ is the positive graph pressure measure $\mu$ of $V_*$. This holds on each strip separated from the plane, by smoothness at the open graph in that strip and cancellation of the side jumps. Let $n_\gamma(t)=\int\gamma Y\,du$, also even with total variation at most $C/L$. There one has the distributional identity
\[
           \int_{\mathbb R^2}\gamma\,d\mu
                         =n(t)\,dt-n_\gamma'' .                     \tag{V13}
\]
The left side is a measure in $t$. Test the equation by $\gamma$ times a compactly supported smooth function of $t$. Radial cut-offs tending to one are harmless since $0\le Y\le P$ with exponentially decaying transverse bound, and the transverse tests and their derivatives are bounded at large radius. This proves (V13). It also gives $n\in L^1(\mathbb R)$ for each fixed candidate. Indeed outside the finite support of the graph measure on each ray pair the identity with cut-offs equal to one on longer and longer intervals, with derivatives uniformly bounded and supported in end strips. The total variation of $n_\gamma$ bounds the integrals of $n$ there, and the remaining interval is bounded. No uniform bound for $\int n$ is available or required.

## 5. Local transfer from the actual pressure

Fix an interval $I$ of length one with distance at least four from zero. Use $I^{+j}$ for its enlargement by $j$ at both ends and $m_I=\int_{I^{+3}}n$. The following estimates hold on either ray. In the notation $Y_b=F_b-\widetilde V$,
\[
 \begin{split}
    \mu(I^{+2}\times\mathbb R^2)+B^{-1}|S|(I^{+2}\times\mathbb R^2)
                                                           &\le C m_I,\\
    \int_{I^{+1}\times\mathbb R^2}Y^2                         &\le C m_I/L,\\
    \int_{I\times\mathbb R^2} (|\nabla Y|^2+B^{-2}|\nabla Y_b|^2)
                                                           &\le C m_I. \tag{V14}
 \end{split}
\]
For the first line integrate $\mathcal H Y$ against a nonnegative $t$ cut-off equal to one on $I^{+2}$, supported in $I^{+3}$, using the positivity of $\mu$. For $S$ repeat (V5) but now use $P-V_1\le Y$. For the second inequality test $\mathcal H Y=\mu$ with $\psi(t)q(u)$ using (V12), $\psi\ge0$ equal to one on $I^{+1}$ and supported in $I^{+2}$. Then
\[
                 \int\psi Y^2\le\int\psi P Y
                         =\int\psi q\,d\mu+\int\psi''q Y
                         \le C m_I/L .
\]
For the last line test the two equations $\mathcal H Y=\mu$, $\mathcal H Y_b=S$ locally with squared cut-offs times the conjugate solutions. The pressure terms are bounded using the first line, (V11) and $P\le2$. The volume terms use the second line and (V11). The fields here have continuous traces on the smooth supporting graphs. Equivalently these tests follow by Green's formula from both sides of each graph and the energy identities away from it.

We next recover the leading **actual complex** factor on the graph. Uniformly for $r\le\epsilon$,
\[
                  |F_b(t,u)-d_*(t)P(r)|\le C B/\sqrt L .          \tag{V15}
\]
Fix $t$ and use $s$ as axial variable. The side forcing difference from the constant $d_*(t)$ is at most $C B(L^{-1/2}+|s-t|)$ by (V10), hence at most $C B L^{-1/2}(1+L(s-t)^2)$. The full comparison solution for the polynomial factor is
\[
                     P(r)(1+L(s-t)^2)+2L q(r).
\]
Indeed the second term cancels the second axial derivative of the first one by (V12), and adds no side jump. Use this nonnegative function for comparison of all projections. Although the upper bound grows quadratically, the negative part for the comparison test is supported in a bounded $s$ interval because (V3) already bounds $|F_b-d_*(t)P|$ by $C B P$. Cut off in radius and pass to infinity, or use the finite-energy negative part directly. Evaluating at $s=t$ proves (V15).

For any complex $C^1$ function $\psi$ supported in $I$ with $\|\psi\|_{C^1}\le1$, we claim
\[
        \left|\int\psi(s)\,dS(s,u)-
                 \int\psi(s)d_*(s)\gamma(u)\,d\mu(s,u)\right|
                                \le C B m_I/\sqrt L .             \tag{V16}
\]
The crucial identity is the bilinear Green difference
\[
   \int\psi P\,dS-\int\psi F_b\,d\mu
             =\int\psi'(s)(Y\partial_s Y_b-Y_b\partial_s Y)\,ds\,du .
\]
On the common graph in that strip $Y=P$ and $Y_b=F_b$. The identity follows by testing the two equations by $\psi Y$ and $\psi Y_b$ respectively and subtracting, with transverse cut-offs removed by their local energy bounds. The right side is at most $C B m_I/\sqrt L$ by (V11) and (V14). On the graph $P=1+O(\epsilon^2)$ and $\gamma=1+O(\epsilon)$. Substitute (V15) and use the first line of (V14). This proves (V16). A bound independent of $m_I$ at this step would not suffice for the argument below.

## 6. One-sided integral equations with a small relative error

Define the forward and backward operators
\[
    (A_+v)(t)=\alpha\int_{s<t}\frac{n(s)v(s)}{1+t-s}\,ds,\qquad
    (A_-v)(t)=\alpha\int_{s>t}\frac{n(s)v(s)}{1+s-t}\,ds .
\]
Each is bounded on $L^\infty$ for the individual graph. Its norm need not be bounded independently of the graph. We will prove
\[
        (I+A_\pm)u_\pm=g_\pm+A_\pm e_\pm,\qquad
        \|g_\pm\|_\infty+\|e_\pm\|_\infty\le C B/\sqrt L .         \tag{V17}
\]
Keeping the error inside $A_\pm$ in this form is important.

We detail the forward case. By definition $u_+(t)$ is the integral of $\alpha f_+(t-s)e^{-is}$ against $\sigma$. Use (V16) to replace $d\sigma$ by $d_*\gamma\,d\mu$ away from zero. Here is the precise summability of the error.

Take a smooth partition of unity in $s$ on unit intervals with centers $j/2$, bounded overlap, and uniformly bounded first derivatives, e.g. by normalizing translates of one fixed bump. Keep the intervals $I$ at distance at least four from zero. The omitted integral for $\sigma$ is $O(B/L)$ by (V5) and the removal of the central part by $\eta$. Write $\rho_I$ for the retained partition functions and $s_I$ for the centers. Let
\[
         z_I=\int\rho_I(s)e^{-is}
                       (dS-d_*(s)\gamma\,d\mu).
\]
By (V16), $|z_I|\le C B m_I/\sqrt L$. In the error integral, replacing $f_+(t-s)$ by $f_+(t-s_I)$ costs $O(B/L)$ in total. Indeed its variation over a unit interval is bounded by $C(1+|t-s_I|)^{-2}$ and the total variations on each interval are $O(B/L)$ by (V14), (V10), and $m_I\le C/L$. The decay factor is summable uniformly in $t$.

Redistribute each $z_I$ as the measure
\[
          \frac{z_I}{m_I}{\bf1}_{I^{+3}}(s)n(s)\,ds ,
\]
using zero if $m_I=0$. Its mass is exactly $z_I$ and its relative density is bounded by $C B/\sqrt L$. Restoring $f_+(t-s)$ on the enlarged intervals again costs only $O(B/L)$ by the same variation estimate with fixed enlargement. The sum of the relative densities is bounded by $C B/\sqrt L$ by bounded overlap. Replacing $f_+(t-s)$ by $\mathbf1_{s<t}/(1+t-s)$ in this term has a local cost $O(B/L)$, since $n\le C/L$. Thus all errors from the replacement have exactly the form on the right of (V17).

For the retained main term use (V13) with the smooth test $f_+(t-s)e^{-is}d_*(s)\sum_I\rho_I(s)$. The term with $n_\gamma''$ costs at most $C B/L$ uniformly, by one integration by parts and the global variation bound on $n_\gamma$. These tests and their first derivatives are bounded by $C B$ independently of $t$. A cut-off at infinity can be removed by $n\in L^1$, finite variation and the compact graph. The missing central part of the $n$ integral costs $O(B/L)$. The result, up to errors of the required type, is
\[
    \alpha\int f_+(t-s)n(s)
        \big(e^{-is}-u_+(s)-e^{-2is}u_-(s)\big)\,ds.
\]
The middle term gives $-A_+u_+$ up to a local $O(B/L)$ error. In each other term integrate the displayed oscillation once by parts. Differentiating the cut-off kernel costs $O(B/L)$ since $f_+'\in L^1$. Differentiating $n$ in the measure sense costs $O(B/L)$ by monotonicity on the two half-lines. In the last term differentiating $u_-$ gives an integral of $f_+(t-s)n(s)$ times a bounded function of norm $O(B/L)$ by (V10), hence again $A_+$ of a small function plus a local error. This proves (V17) for the forward direction. The backward calculation follows by $s,t\mapsto-s,-t$, interchanging the two amplitudes and their phases.

## 7. Damping of the two resonant terms and contradiction

For $A=A_+$ or $A_-$ one has the absolute estimates
\[
            \|(I+A)^{-1}\|_{\infty\to\infty}\le2,\qquad
            \|(I+A)^{-1}A\|_{\infty\to\infty}\le1.                \tag{V18}
\]
Here the plus sign in $I+A$ comes from the outgoing potential **subtracted** in (V4) and the positive coefficient $\alpha$ in (V9).

For a proof use the forward direction, $a_*(s)=\alpha n(s)\ge0$, $k_0(x)=(1+x)^{-1}$ for $x\ge0$. The series inverse exists for each fixed $a_*\in L^1\cap L^\infty$ by the ordered integral bound $\|A^j\|\le\|a_*\|_1^j/j!$. Its resolvent $(I+A)^{-1}A$ has kernel $r(t,s)a_*(s)$ for $t>s$, where
\[
      r(t,s)=k_0(t-s)-
            \int_s^t k_0(t-v)a_*(v)r(v,s)\,dv .
\]
This follows by the same ordered series. For fixed $s$, $r(s,s)=1$ and the function is locally absolutely continuous. As long as $r$ has been nonnegative,
\[
 \begin{split}
     \partial_t r(t,s)
       &=-k_0(t-s)^2-a_*(t)r(t,s)
           +\int_s^t k_0(t-v)^2 a_*(v)r(v,s)\,dv\\
       &\ge -\big(k_0(t-s)+a_*(t)\big) r(t,s)
 \end{split}
\]
almost everywhere, by $k_0(t-v)\ge k_0(t-s)$ and the integral equation. Thus there is no first finite zero. Likewise $v=(I+A)^{-1}1$ tends to one at the negative end and satisfies $v'\ge-a_* v$ as long as it has been nonnegative, by differentiating its integral equation. Consequently $v\ge0$. The resolvent has positive kernel and sends one to $1-v\le1$. This proves both bounds, the backward case by reflection.

Applying (V18) to (V17) gives $\|u_\pm\|_\infty\le C B/\sqrt L$. Thus (V10) implies
\[
                         \|b-1\|_\infty\le C B/\sqrt L .
\]
Since $B=1+\|b\|_\infty$, for all sufficiently large absolute $L$ this bounds $B$ absolutely and gives $\Re b\ge1/2$, including the side at zero by continuity. Apply comparison in §2 to $\Re V$ itself on the original graph domain. The graph value is zero, the normalized jump has positive real part, and the exterior plane derivative is zero. Consequently the real part of the entire glued field is nonnegative in its comparison domain.

To obtain the final contradiction use an **actual** rim. The real part of $U$ is nonnegative in the subgraph inside the artificial cylinder. It is strictly positive there by the strong minimum principle, since $\Delta\Re U=-\Re U\le0$ and the end contains vertical lines where $\Re p>0$. On the open exterior part of the plane inside the cylinder the same is true by even reflection. Choose any regular point $u_0\in\partial D$. There exists a small horizontal open disk in the complement of $\overline D$, tangent at $u_0$ and contained in the artificial disk. The three-dimensional open ball of that radius centered at the disk center in the plane has horizontal projection in the exterior disk. In the ball the even reflection of $\Re U$ is positive and superharmonic. It is zero at the point of tangency, with **zero full gradient** from the real wall and plane conditions as in (V1). The reflected function has the same first-order expansion there since the one-sided physical field is smooth through the rim from below. Hopf's boundary lemma at this ball gives a nonzero inward directional derivative, a contradiction. Equivalently compare in the concentric half-radius annulus with a positive multiple of the radial harmonic function zero on the outer sphere.

Hence no analyticity of a contour, circularity of an actual crossing or separation lower bound between successive openings is needed. It would be unjustified to apply this conclusion when part of the complementary plane is itself hidden fluid and the plane derivative there has not been established.

The proof is a restriction on the physical plane and the whole graph. In particular the artificial plane jump at the hidden aperture was estimated through the actual glued field in (V6), not set to zero. The auxiliary comparison screen was used only to control the axial variation of the **positive weight** in (V17). The true pressure transfer (V16) used the actual nonradial graph on the negative side. Nothing here implies an obstruction for arbitrary opening size, a zero of the matching equations elsewhere, or general CB uniqueness.

## 8. A non-graph hidden chamber

The same conclusion permits a further change which costs a transverse bound on the **chamber only**, much looser than the smallness of the opening. Work in the normalized variables of §1, with $k=1$ and the center of the artificial disk at zero. Retain the subgraph material description on $t>0$ only. In these coordinates it says the working domain in that half-space is
\[
                       t>g(u),\qquad g=(-h)_+ .
\]
Here $g=0$ off $D$ and on the openings of the chamber. Keep the same smooth actual graph where $g>0$, the same smooth true finite-slope rim at $\partial D$, and the same exterior plane hypothesis. Suppose the working domain extends through the chamber apertures to a bounded fluid region in $t<0$ of arbitrary shape. The following hypotheses specify the extension.

* the combined working domain is a connected Lipschitz domain in the true own exterior, including the aperture interiors in the domain,
* the only Neumann part used in the comparison is $t=0$ outside $\overline D$, and all other boundary is genuine Dirichlet wall up to negligible edges,
* the closure of the negative-$t$ portion meets $t=0$ only over $\overline D$ and obeys $r\le1$.

The chamber can be longer than any fixed number of wavelengths. It need not be a vertical graph. These hypotheses describe the region used for the physical comparison, not a license to add a fictitious wall to the physical chamber.

Modify the comparison operator only on the original chamber part $t<0$, using $-\Delta-1$ throughout that part. Use $J_0(r)/J_0(\epsilon)$ throughout that chamber for $P$. It is positive bounded by two for $0\le r\le1$ and agrees through the aperture with zero $t$ derivative. Coercivity on horizontal slices in the chamber follows by zero extension through its Dirichlet boundary and the interval Poincaré inequality in one horizontal coordinate on $[-1,1]$, with eigenvalue $\pi^2/4>1$. This replaces the small-disk Sobolev estimate only on $t<0$. The lift of the modified $P$ on the genuine wall is still compact for the fixed candidate. Thus comparison and (V3) hold with this change on the chamber. The free $F_b$ continues to use the full-space $\mathcal H$ of (V2).

The even extensions in (V4) are taken from $t>0$ only. The hidden chamber still provides the actual plane derivative on each aperture. Since the chamber itself now has a larger transverse projection, adjust the energy test of (V6). We need that bound only for $r\le 2\epsilon$ by the test used after (V9). Multiply the axial cut-off also by
\[
    \psi_\epsilon(r)=
      \begin{cases}
      1,& 0\le r\le3\epsilon,\\
      \log(1/r)/\log(1/(3\epsilon)),& 3\epsilon<r<1,\\
      0,&r\ge1 .
      \end{cases}
\]
Its squared transverse $L^2$ norm is $O(L^{-2})$ and its gradient energy is $O(L^{-1})$ by integration. Hence the same test with this product cut-off costs at most $C B^2/L$ by the pointwise bound $2B$, including the unchanged side term. This proves the needed localized (V6).

For all subsequent comparison estimates the fields are used only on $t>0$ or by even extension from there. In particular (V11) still follows by comparison on the cut domain, with $V_1$ and $V$ now the original chamber solutions, and $V_*$ the same auxiliary solution with zero comparison screen over the whole artificial disk. Equations (V13)–(V16) are used only away from $t=0$, where the true wall is unchanged. Thus the Volterra estimate and the actual-rim ball contradiction of §7 apply without a graph description of the chamber in $t<0$.

The open problems left by this method include the lack of a narrow containing disk, failure of the monotone negative graph structure, and interior regions not covered by the stated chamber comparison. None of the upper-wall or chamber variations in this note are assumed to move along an equal-data path.

## 9. Allowing overhangs on the negative side

The direction $t>0$ was the negative $x$ side of the physical experiment. This section replaces its single-graph requirement by a bound on the number of intervals of nested horizontal sections, or alternatively a bound on the depth alone. No uniform control of slopes, curvatures or changes of shape within an ordered interval is imposed.

### Geometry and statements

Use the normalized variables of §1. Suppose the working domain $\mathcal L$ is a connected Lipschitz domain in the own exterior, with
\[
     \mathcal L\cap\{t>0\}=\{t>0\}\setminus K,\qquad
         K\subset\{r\le\epsilon/2,\ 0\le t\le H_*\}
\]
for a compact removed set $K$ and some finite $H_*$. In the open half-space require $K$ to be closed material with actual smooth one-sided Dirichlet wall, locally the closure of its interior. Retain the same hypotheses for the rest of the working domain as in §8, including the small projection for the possible hidden apertures at $t=0$, the visible complementary plane outside $\overline D$, and the confinement $r\le1$ in the chamber part $t<0$. Require a genuine smooth finite-slope graph near the rim $\partial D$, with its lower-fluid side in $\mathcal L$ below the plane and clear of material there just outside $\overline D$, so the same tangent ball is available. Any boundary in the plane except the indicated Neumann part must be genuine Dirichlet, and the only other points on the plane used in the open domain are actual chamber apertures. Thus we do not place a zero condition at a fictitious internal section.

For sufficiently small $\epsilon$ either of the following two conditions gives the same exclusion, with sufficiently small absolute constants $c_1,c_2$.

1. The positive ray in $t$ is split into at most $J$ intervals. On each interval the sections $K_t=\{u:(t,u)\in K\}$ are nested by inclusion in one fixed direction of $t$, either increasing or decreasing, **or** the interval is designated exceptional. Assume the total length of the exceptional intervals is at most $E_*$ and
\[
                           J+E_*\le c_1 L .                       \tag{V19}
\]
In particular with any fixed number of reversals no total depth bound is needed. It suffices to have nested representatives agreeing with the given sections in area for almost every slice of each ordered interval.
2. With **no** ordering assumption on the sections, suppose
\[
                      \log(2+H_*)\le c_2 L .                      \tag{V20}
\]
This permits polynomial growth of the physical depth in units of $k^{-1}$ while the containing disk shrinks.

### Unchanged tests and the depth-only argument

Sections 1–3, with the adjustment of §8, still give (V1)–(V10). The zero extension on each positive slice is now through $K_t$ and is legitimate for the same Dirichlet trace reason. All actual wall portions inside the positive half-space contribute their true pressure to $S$. No fiber formula for that pressure was used. To be precise about the plane term in (V4), in a bounded region the total extended by zero through its own smooth material is locally Lipschitz. For almost every plane point the one-sided derivatives along $t\downarrow0$ either have ordinary fluid or material limits, or have the indicated one-sided wall limit. Indeed wall points with a nonhorizontal tangent plane lie locally in curves on the plane. At points with horizontal tangent plane the graph description in the $t$ direction gives the one-sided limit directly. Thus the cut-off argument for (V4) still applies. Away from $t=0$ the positive reference pressure in (V5) remains available by comparison on the whole working domain.

Under (V20), directly sum (V5) with the weight $C/(1+|t-s|)$ on the support $|s|\le H_*$ of $\sigma$. This gives $\|u_\pm\|_\infty\le C B\log(2+H_*)/L$, by the harmonic sum of unit intervals on either side of $t$. With (V10) and small $c_2$ the same absorption yields $\Re b\ge1/2$.

In the presence of overhangs the part of the physical domain inside the cylinder may not be connected. Strict positivity for the rim-ball argument still holds wherever the comparison gives $\Re U\ge0$ in open interior fluid. Otherwise vanishing at an interior point forces vanishing on its open component and hence in the entire connected own exterior by continuation of the real Helmholtz solution. This is impossible for the real incident plane part plus the decaying scattered part, for example along a ray normal to the mirror. The same applies after reflection in the local ball. Thus the contradiction of §7 follows.

### A finite-shift bound for (V19)

For (V19), replace the comparison removed set in §4 by $K$, its reflection in $t=0$, and the comparison screen $t=0,\ r\le\epsilon$. Continue to use the variational convention of §4. On strips separated from the plane the true and comparison wall sets still coincide. The existence, positivity and comparison estimates (V11), and the signs, size and evenness of $Y,n,n_\gamma$ remain valid. We do **not** assume monotonicity or bounded total variation with the previous bound.

The distributional identity (V13) holds on the two rays. To see $n\in L^1$ without using a variation bound, test (V13) beyond the compact graph support with cut-offs equal to one on arbitrarily long intervals and having uniformly bounded $L^1$ norms of their second derivatives. Then use $\|n_\gamma\|_\infty\le C/L$. The proofs of (V14)–(V16) use only local comparisons away from the plane, including the coincidence of the actual and comparison walls there. They apply unchanged. In particular the Wronskian transfer is still from the actual pressure.

For $a=\pi,\pi/2$ we claim
\[
  \int_{\mathbb R}\big(|n(s+a)-n(s)|
                   +|n_\gamma(s+a)-n_\gamma(s)|\big)\,ds
                         \le C(J+E_*)/L .                          \tag{V21}
\]
In a positive ordered interval $I$, consider the slab $s,s+a\in I$. First suppose $K_{s+a}\subset K_s$. Put $Z=V_*(s+a,u)-V_*(s,u)$ there, and $w=Z_-$. The function $w$ vanishes on both removed sets by inclusion and nonnegativity. The two equations have the same side jump, so $Z$ satisfies the homogeneous comparison equation against tests vanishing on both sets in the slab. It follows that
\[
                         \mathcal H w\le0
\]
distributionally on the **whole** slab. Indeed test the equation for $Z$ by $\psi\min(1,w/\delta)$, where $\psi\ge0$ is smooth with compact support there. The negative-part chain rule and the nonnegative gradient term on $0<w<\delta$ give the inequality in the limit. This uses only zero volume restrictions in the slab, since the comparison plane is outside it.

We have $0\le w\le P$. For a nonnegative smooth compactly supported cut-off $\zeta(s)$ in this slab, testing by $\gamma(u)\zeta(s)$ using (V12) gives
\[
       \int \zeta(s) w(s,u)\,du\,ds
            \le \int \zeta''(s)\gamma(u) w(s,u)\,du\,ds
            \le C\|\zeta''\|_1/L .
\]
Use transverse cut-offs as for (V13). Choosing $\zeta=1$ except for unit end regions with uniformly bounded second derivative integral yields $\int w\le C/L$ on the slab, including its ends by $w\le P$.

For semi-infinite slabs apply the argument to arbitrarily long finite subintervals. Slabs of length at most two use just $w\le P$. The opposite ordering uses $-Z$. In either case we have bounded the integral of one signed part of $Y(s+a)-Y(s)$. The signed integral of the full difference has magnitude at most $2a\sup n$ by the end intervals, first on finite subintervals. Thus the integral of the absolute difference in $s,u$ is $O(1/L)$ per slab. Multiplication by the bounded function $\gamma$ is now harmless. The portions whose shift crosses a subdivision endpoint cost $C J/L$, and the exceptional intervals cost $C E_*/L$. Reflection treats the negative ray and the neighborhood of zero. This proves (V21).

### Replacing the variation step in the amplitude equations

The redistribution following (V16) is unchanged. The new bound for (V17) is
\[
       \|g_\pm\|_\infty+\|e_\pm\|_\infty
               \le C B\big(L^{-1/2}+(J+E_*)/L\big).               \tag{V22}
\]
Here are the changes. In addition to (V10), $\|u_\pm''\|_\infty\le C B/L$ by the same summable bound on $f_+''$. Use (V13) as before but move **both** derivatives of $n_\gamma''$ onto the test $f_+(t-s)e^{-is}d_*(s)\sum\rho_I(s)$. All terms differentiated on the fixed central cut-off cost $O(B/L)$, as do terms with $f_+'$ or $f_+''$ by integrability and $n_\gamma\le C/L$. These equalities follow by removing the cut-off at infinity using $n_\gamma\le C n\in L^1$. In the undifferentiated $f_+$ term the remaining axial factor is
\[
         e^{-is}d_*(s)=e^{-is}-u_+(s)-e^{-2is}u_-(s)
\]
or its second derivative. Terms with any derivative on $u_\pm$ have the form $A_+$ of a function bounded by $C B/L$ up to the local change of $f_+$, since $n_\gamma/n$ is bounded where $n>0$. Thus $-u_+$ from the undifferentiated term still supplies exactly the resonant term $-A_+u_+$, and no new undifferentiated $u_+$ is produced by moving the two derivatives.

It remains to handle integrals of
\[
            f_+(t-s)m(s)e^{-i\ell s}v(s),
\]
where $m=n$ or $n_\gamma$, and $(\ell,v)=(1,1)$ or $(2,u_-)$. With $a=\pi/\ell$, twice the integral equals the integral of $e^{-i\ell s}$ times
\[
      f_+(t-s)m(s)v(s)-f_+(t-s-a)m(s+a)v(s+a).
\]
In this difference, first change $v$ alone. This gives $A_+$ of a function of size $C B/L$, up to a local error, by (V10) and $m\le C n$. Next change $m$ at cost $C B(J+E_*)/L$ by (V21). Finally change the kernel at cost $C B/L$ by the integrable derivative of $f_+$. This proves (V22), with the backward estimate obtained by reflection. The resolvent bound (V18) used only $0\le n\in L^1\cap L^\infty$. It gives the same right side as (V22), up to an absolute constant, for the amplitudes. With $c_1$ sufficiently small and $L$ sufficiently large, the same absorption gives $\Re b\ge1/2$ and the actual-rim contradiction. This proves the stated overhang extensions.

The argument still needs the narrow horizontal projection of the removed part on the negative $x$ side. For an unbounded number of shape reversals over unrestricted depth there is no uniform small right side in (V22). Neither the overhang estimates nor the earlier chamber comparison give a result for a large arbitrary footprint.

