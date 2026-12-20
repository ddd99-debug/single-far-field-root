# No depth restriction at a narrow circular opening

HM author proof. This supersedes the depth condition of [mirror-cylinder-general.md](mirror-cylinder-general.md) for the physical problem. It uses the radial multiplier calculations in §§2,4–6 of [mirror-cylinder.md](mirror-cylinder.md) and the zeroth-order calculation of (A6). It does **not** impose a transverse reflection, radiality, or a small overall body.

## 1. Result and normalization

Let the mirror be $x=0$, write $u$ for the horizontal coordinates, $r=|u|$, and take the prescribed unit direction parallel to the mirror. For a smooth real graph $f$ on $r\le R$ vanishing on its rim suppose

* the graph is part of the actual Dirichlet wall, smooth through the rim,
* the region below $h$, where $h=f$ on the disk and $h=0$ outside, lies in the own exterior,
* $x=0,r>R$ lies in the unbounded common fluid of the mirror pair.

There exists an absolute $\epsilon_0>0$ such that **a mirror match is impossible for $kR<\epsilon_0$**. There is no bound on $\max f$ or $-\min f$. The positive cap can contain the entire true closing wall of a hidden chamber. The negative annulus need not have bounded length, slope, curvature or an imposed symmetry. Neither the upper wall nor its outer fold enters the estimate.

Use physical wavelengths as units, so $k=1$, the radius of the opening is $\epsilon=kR$, and $L=\log(1/\epsilon)$. We take $\epsilon$ sufficiently small. Put $t=-x$, so the fluid is $t>-h(u)$ in this argument. The incident plane is $p=e^{id'\cdot u}$, with $d'$ a unit vector. At a match the actual $U$ has zero $t$ derivative at $t=0,r>\epsilon$, and
\[
                     U=\partial_r U=0\quad(t=0,r=\epsilon)         \tag{V1}
\]
by genuine smoothness, the zero graph trace and the zero plane derivative. The lower subgraph includes its whole portion in $t<0$. No replacement of its physical wall will be used to infer a field equation in that portion.


Write $a=U|_{r=\epsilon,t\ge0}$, extended evenly in $t$, and solve $(-\Delta+1)W=0$ in the exterior cylinder with trace $a$ as in (N3). This uses the transverse decaying solution for $p|_{r=\epsilon}$ and the finite-energy solution for the rest. Define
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
Here $b$ denotes the **normalized jump** rather than the separate radial derivative in (N2). Extend it evenly in $t$. All constants below are absolute. The comparison function $P$ is positive and has jump $\lambda/\epsilon$. The operator $\mathcal H$ is the one used for comparison on both sides of the cylinder. The true exterior remains outgoing and will be used to compute the jump.

For each physical candidate $a,b$ are continuous and bounded, with an angular function independent of $t$ plus an $L^2$ part. In fact the outgoing remainder in $a$ and its first derivatives are $O(1/|t|)$, and even reflection gives locally $C^{1,1}$ values at zero. The derivative of the modified extension is continuous by boundary regularity. Its $L^2$ remainder follows by the side multiplier (N3) or the $H^1$ to $L^2$ Dirichlet derivative estimate for the modified equation. For example the multiplier bound $M_m(s)\le C(1+m+\sqrt s)$ for positive $s$ follows by testing the minimum radial energy by $e^{-(1+m+\sqrt s)(r-1)}$ on the unit radial domain. No uniform bound on the derivatives is assumed.


## 2. Comparison and the compact physical source

On the graph domain glue $U$ for $r<\epsilon$ to $W$ outside, calling the result $V$. It solves the comparison equation with jump $(\lambda/\epsilon)b$ on $r=\epsilon,t>0$, Dirichlet graph, exterior Neumann plane. We will use positivity for such comparison problems. On full horizontal slices,
\[
   \int_{r<\epsilon}|v|^2\le C\epsilon \int_{\mathbb R^2}
                      (|\nabla_u v|^2+|v|^2)
\]
by Hölder and the two-dimensional $H^1$ to $L^4$ embedding. This also holds after extension by zero through the graph for tests of zero graph trace. For $t<0$ in the original subgraph all of the boundary of that slice is Dirichlet up to negligible exceptional slices, as follows also from zero extension locally through the smooth graph. Thus the form of $\mathcal H$ controls the $H^1$ norm uniformly for small $\epsilon$. For functions with nonnegative graph data and jump, homogeneous equations and zero exterior Neumann derivative, the same cut-off negative-part test as in (A2) gives nonnegativity provided the squared volume norm in $|t|\le T$ is $O(1+T)$. Throughout this proof such growth bounds at infinity need not be uniform in the candidate.

Take $V_1$ to be the comparison solution with normalized jump one, the same graph and the same Neumann condition. It is obtained by subtracting $P$, lifting the resulting compact graph data and solving the coercive problem for the finite-energy part. Similarly let $F_b$ solve the full-space comparison equation with normalized jump $b$ on the entire side $r=\epsilon$ and no obstacle. Use the transverse solution for the $t$-independent part and the coercive volume problem for the $L^2$ side remainder. The latter is even in $t$. These constructions use standard trace bounds on each fixed Lipschitz domain. Applying comparison to all real projections gives
\[
    0\le V_1\le P,\qquad |V|\le B V_1,\qquad |F_b|\le B P .         \tag{V3}
\]
Here and below $P\le2$ and $\|P\|_{L^1(du)}+\|P\|_{L^2(du)}\le C/L$ by the logarithmic singularity and exponential decay of $K_0$ and the area of the inner disk.


For full-space formulas extend the true field on $t>0$ by zero across the inner graph into the removed portion, then evenly to $t<0$, denoting it by $\widetilde U$. This is **not** the original solution in the hidden cap. Its plane jump must be retained. Likewise extend the glued comparison field from $t>0$ by zero and even reflection, writing $\widetilde V$. Let
\[
            S=(\Delta+1)\widetilde U .
\]
This is a compact finite measure, supported in $r\le\epsilon$, $|t|\le\max(0,-\min f)$. It consists of the actual inward-fluid derivative on the graph portions in $t>0$ and their reflections, plus the plane derivative jump across the remaining disk at $t=0$. To see this without regular-level assumptions on $f=0$, first extend the original smooth Dirichlet field by zero above its graph. This is locally Lipschitz and gives the ordinary graph pressure measure. In the open half-space $t>0$ restrict that identity. In cutting it off at $t=\eta>0$ and sending $\eta\downarrow0$, the one-sided $t$ derivatives converge pointwise for almost every $u$, bounded on compact sets by actual smoothness, and give the plane jump after reflection. Exterior plane derivatives there are zero. Graph portions lying in the plane itself are covered by this one-sided rule. The support need only be compact for the individual candidate.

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

## 3. Exact reduction to two axial amplitudes with uniformly small error

First the nonzero angular orders of $b$ together are $O(B/L)$ in supremum norm. Indeed use (N4) with $c=\epsilon$ after rescaling the radius to one. On the nonzero orders of the incident term the dimensionless bound is $O(\epsilon)$ by the plane series and (N8). On the trace minus its angular mean, the difference of side operators in dimensionless units has norm $O(L^{-2})$ as proved in §4 of [mirror-cylinder-general.md](mirror-cylinder-general.md), by (N9)–(N11) and the full-circle comparison with $M'_0$. Divide by $\lambda$ and use (V3). This step controls all angular orders at once, even for a fully nonradial wall.


For a source at transverse coordinate $u$ put
\[
    D(s,r,u)=\frac1{2\pi}\int_0^{2\pi}
       (\Phi_+-\Phi_-)(s,r\omega(\phi)-u)\,d\phi ,
\]
where $\omega$ parametrizes the unit circle. Define
\[
 K(s,u)=\left.\frac{\epsilon}{\lambda}\partial_r D\right|_{r=\epsilon}
   +\left.\frac{1}{\lambda}\,
         M_0(\epsilon^2(1-\partial_s^2))D\right|_{r=\epsilon}.      \tag{V7}
\]
The second term is a Fourier multiplier in the axial coordinate. With angular mean denoted by a subscript zero, (V4) gives
\[
                 b_0(t)=J_0(\epsilon)-\int K(t-s,u)\,dS(s,u).      \tag{V8}
\]
Indeed the side Cauchy data of $\Phi_-*S$ have zero jump against their own modified exterior solution. Subtract that field inside the kernel before taking the trace. For $\Phi_+-\Phi_-$ the singular $1/|X|$ cancels. The exterior modified solution for the remaining trace has radial derivative $-N_-$ times that trace, giving the plus sign in (V7). The angular mean of the plane is $J_0(r)$, whose normalized jump is exactly $J_0(\epsilon)$. The Yukawa potential of $S$ is finite-energy, for instance by (V4) locally with compact support of $S$ giving $S\in H^{-1}$, and coercivity of $-\Delta+1$. The bounds below justify integration against the finite measure before taking the modified derivative. There are no atoms of $S$ at individual side points.

Here are the needed estimates, uniform for $|u|\le2\epsilon$:
\[
 \begin{split}
 K(s,u)&=\alpha\,\frac{e^{i|s|}}{1+|s|}
                              +O((1+|s|)^{-2}),\\
 \alpha&=\frac{M_0(2\epsilon^2)}{4\pi\lambda}>0,\qquad \alpha\le C,\\
 \|\chi(u/\epsilon)K(t-s,u)\|_{H^1(ds\,du)}&\le C
                                    \quad\text{for every }t.     \tag{V9}
 \end{split}
\]
Here $\chi$ is a fixed smooth cut-off equal to one near the closed unit disk and zero outside the disk of radius two.


**Proof of (V9).** Write $G(\rho)=(e^{i\rho}-e^{-\rho})/(4\pi\rho)$. Its first two scalar derivatives and value are bounded at zero and $O((1+\rho)^{-1})$ at infinity. Its Euclidean Hessian is bounded by $C/\rho$ for $\rho>0$. Consequently for fixed $u$ the averaged $D$ at $r=\epsilon$ has bounded $H^1(ds)$ norm and $H^2$ norm at most $C/\sqrt\epsilon$. For the latter, the $L^2(ds)$ norm of $(s^2+|\epsilon\omega-u|^2)^{-1/2}$ is $C|\epsilon\omega-u|^{-1/2}$ and the angular average is at most $C/\sqrt\epsilon$ by integrability through contact. The radial derivative $\partial_r D$ is uniformly bounded.

For the real multiplier one has
\[
          M_0(\epsilon^2(1+\xi^2))/\lambda
                           \le C(1+L\epsilon^{3/4}|\xi|).
\]
Indeed for $|\xi|\le\epsilon^{-3/4}$ use the small positive argument logarithmic estimate, otherwise the energy upper bound $C(1+\epsilon\sqrt{1+\xi^2})$. Thus the multiplier term is uniformly bounded in $H^1(ds)$ and hence in supremum norm. For the last bound of (V9), the functions
$\chi D$, $\chi\partial_r D$ and $\partial_s(\chi D)$ have bounded $H^1(ds\,du)$ norms, with the argument of $\chi$ scaled as stated. The scaled cut-off derivatives cost $C/\epsilon$ only on area $O(\epsilon^2)$, and the squared Hessian singularity is locally integrable in three dimensions uniformly after translation. The same multiplier estimate gives (V9)'s last assertion. These arguments also justify the use of (V7)–(V8) by integration in the Sobolev norms for the side multiplier and bounded convergence for the direct radial derivative. In particular the averaged kernel is continuous through radial contact, by removing an arbitrarily small angular neighborhood there for the direct term, and by the integrable angular $H^2$ bound for the other term.


To verify the claimed tail, subtract $M_0(2\epsilon^2)/\lambda$ from the multiplier and factor out $\xi^2-1$. By (N6) with $m=0$ the remaining multiplier is
\[
       \frac{\epsilon^2}{\lambda}\int_0^\infty
       \frac{w_0(q)\,dq}{(q+2\epsilon^2)(q+\epsilon^2(1+\xi^2))}.
\]
Its inverse kernel is a nonnegative mixture of $e^{-a|s|}$ with $a\ge1$ and $L^1$ norm at most $\epsilon^2 M'_0(\epsilon^2)/\lambda\le C/L$. Therefore its $e^{|s|/2}$ weighted integral is bounded by $C/L$, and its pointwise values for $|s|\ge1$ are bounded by $C e^{-|s|/2}/L$ by monotonicity. Apply this kernel to $(-\partial_s^2-1)D$. The latter has bounded $L^1$ norm and is $O(|s|^{-2})$ for $|s|\ge1$. At zero use that the second axial derivative of $G(\sqrt{s^2+d^2})$ is a bounded term plus one bounded by $C d^2/(s^2+d^2)^{3/2}$, with uniformly bounded integral. At infinity differentiate the kernel directly, using $d=|\epsilon\omega-u|\le3\epsilon$. The convolution is therefore $O(|s|^{-2})$ for $|s|\ge2$. In the same range $D=e^{i|s|}/(4\pi(1+|s|))+O(|s|^{-2})$ and $\partial_r D=O(|s|^{-2})$. This proves (V9).

Choose a fixed even smooth $\eta(s)$, zero up to $|s|=2$, one for $|s|\ge3$. The contribution of $(1-\eta)S$ to (V8) is $O(B/\sqrt L)$ uniformly in $t$. Indeed use the test $(1-\eta(s))\chi(u/\epsilon)K(t-s,u)$ in (V4). Its $H^1$ norm is bounded by (V9), and the area of the lateral strip is $O(\epsilon)$. The result follows by (V6) and the jump bound. The test is legitimate by smooth approximation in $H^1$ and uniform approximation on the compact support, using its continuity and the fact that $S$ is a finite measure.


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
Indeed the first estimate follows from (V8)–(V9), the central bound, the small nonzero angular orders and summing the $(1+|t-s|)^{-2}$ error by (V5). The second uses the same summability for $f_+'$. For the third, the sum $e^{it}u_+(t)+e^{-it}u_-(t)$ is bounded by $C B$. Its value at $t+\pi/2$ controls the difference at $t$ using the derivative bound. The two traveling amplitudes are therefore separately controlled, and $d_*$ and its first derivative are bounded by $C B$. Up to this point there is **no** smallness assertion for $u_\pm$ themselves.

## 4. A positive comparison density of bounded variation

An auxiliary comparison problem will give an axial density for estimating whole families of pressure integrals. It does not replace the true positive wall in the physical problem.

Consider the closed symmetric set
\[
       \mathcal D=\{r\le\epsilon,\quad |t|\le (-f(u))_+\}.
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
It is even, nonnegative, nonincreasing on the positive ray, and bounded by $C/L$. The following transverse functions will be useful:
\[
          \mathcal H_u\beta=1,\qquad \mathcal H_u q=P,\qquad
          1\le\beta\le1+C\epsilon,\qquad 0\le q\le C/L .           \tag{V12}
\]
Here $\beta-1$ solves with right side $2{\bf1}_{r<\epsilon}$ and lies in $H^1$, as does $q$. The estimates follow by coercivity and then the full-plane $H^2$ estimates for $-\Delta_u+1$ with $L^2$ right sides of sizes $C\epsilon$ and $C/L$ respectively, followed by embedding. The signs follow by the negative-part test.

In $|t|>0$ away from the plane, $\mathcal H Y$ is the positive graph pressure measure $\mu$ of $V_*$. This holds on each strip separated from the plane, by smoothness at the open graph in that strip and cancellation of the side jumps. Let $n_\beta(t)=\int\beta Y\,du$, also even with total variation at most $C/L$. There one has the distributional identity
\[
           \int_{\mathbb R^2}\beta\,d\mu
                         =n(t)\,dt-n_\beta'' .                     \tag{V13}
\]
The left side is a measure in $t$. Test the equation by $\beta$ times a compactly supported smooth function of $t$. Radial cut-offs tending to one are harmless since $0\le Y\le P$ with exponentially decaying transverse bound, and the transverse tests and their derivatives are bounded at large radius. This proves (V13). It also gives $n\in L^1(\mathbb R)$ for each fixed candidate. Indeed outside the finite support of the graph measure on each ray pair the identity with cut-offs equal to one on longer and longer intervals, with derivatives uniformly bounded and supported in end strips. The total variation of $n_\beta$ bounds the integrals of $n$ there, and the remaining interval is bounded. No uniform bound for $\int n$ is available or required.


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
                 \int\psi(s)d_*(s)\beta(u)\,d\mu(s,u)\right|
                                \le C B m_I/\sqrt L .             \tag{V16}
\]
The crucial identity is the bilinear Green difference
\[
   \int\psi P\,dS-\int\psi F_b\,d\mu
             =\int\psi'(s)(Y\partial_s Y_b-Y_b\partial_s Y)\,ds\,du .
\]
On the common graph in that strip $Y=P$ and $Y_b=F_b$. The identity follows by testing the two equations by $\psi Y$ and $\psi Y_b$ respectively and subtracting, with transverse cut-offs removed by their local energy bounds. The right side is at most $C B m_I/\sqrt L$ by (V11) and (V14). On the graph $P=1+O(\epsilon^2)$ and $\beta=1+O(\epsilon)$. Substitute (V15) and use the first line of (V14). This proves (V16). A bound independent of $m_I$ at this step would not suffice for the argument below.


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

We detail the forward case. By definition $u_+(t)$ is the integral of $\alpha f_+(t-s)e^{-is}$ against $\sigma$. Use (V16) to replace $d\sigma$ by $d_*\beta\,d\mu$ away from zero. Here is the precise summability of the error.

Take a smooth partition of unity in $s$ on unit intervals with centers $j/2$, bounded overlap, and uniformly bounded first derivatives, e.g. by normalizing translates of one fixed bump. Keep the intervals $I$ at distance at least four from zero. The omitted integral for $\sigma$ is $O(B/L)$ by (V5) and the removal of the central part by $\eta$. Write $\rho_I$ for the retained partition functions and $s_I$ for the centers. Let
\[
         z_I=\int\rho_I(s)e^{-is}
                       (dS-d_*(s)\beta\,d\mu).
\]
By (V16), $|z_I|\le C B m_I/\sqrt L$. In the error integral, replacing $f_+(t-s)$ by $f_+(t-s_I)$ costs $O(B/L)$ in total. Indeed its variation over a unit interval is bounded by $C(1+|t-s_I|)^{-2}$ and the total variations on each interval are $O(B/L)$ by (V14), (V10), and $m_I\le C/L$. The decay factor is summable uniformly in $t$.


Redistribute each $z_I$ as the measure
\[
          \frac{z_I}{m_I}{\bf1}_{I^{+3}}(s)n(s)\,ds ,
\]
using zero if $m_I=0$. Its mass is exactly $z_I$ and its relative density is bounded by $C B/\sqrt L$. Restoring $f_+(t-s)$ on the enlarged intervals again costs only $O(B/L)$ by the same variation estimate with fixed enlargement. The sum of the relative densities is bounded by $C B/\sqrt L$ by bounded overlap. Replacing $f_+(t-s)$ by $\mathbf1_{s<t}/(1+t-s)$ in this term has a local cost $O(B/L)$, since $n\le C/L$. Thus all errors from the replacement have exactly the form on the right of (V17).

For the retained main term use (V13) with the smooth test $f_+(t-s)e^{-is}d_*(s)\sum_I\rho_I(s)$. The term with $n_\beta''$ costs at most $C B/L$ uniformly, by one integration by parts and the global variation bound on $n_\beta$. These tests and their first derivatives are bounded by $C B$ independently of $t$. A cut-off at infinity can be removed by $n\in L^1$, finite variation and the compact graph. The missing central part of the $n$ integral costs $O(B/L)$. The result, up to errors of the required type, is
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
Since $B=1+\|b\|_\infty$, for all sufficiently large absolute $L$ this bounds $B$ absolutely and gives $\Re b\ge1/2$, including the side rim by continuity. Apply comparison in §2 to $\Re V$ itself on the original graph domain. The graph value is zero, the normalized jump has positive real part, and the exterior plane derivative is zero. Therefore $\Re W\ge0$ in $r>\epsilon,t>0$ and by continuity at $t=0$. It has value zero at $t=0,r=\epsilon$ by (V1). Its one-sided radial derivative is consequently nonnegative there. But $\partial_r U=0$ there, contradicting the strict jump sign in (V2). This proves the claimed exclusion.

The proof is a restriction on the physical plane and the whole graph. In particular the artificial plane jump at the hidden aperture was estimated through the actual glued field in (V6), not set to zero. The auxiliary comparison screen was used only to control the axial variation of the **positive weight** in (V17). The true pressure transfer (V16) used the actual nonradial graph on the negative side. Nothing here implies an obstruction for arbitrary opening size, a zero of the matching equations elsewhere, or general CB uniqueness.


## 8. Removing the circular rim assumption

The artificial side on which (V2) is measured need not coincide with a physical rim. This gives a geometric strengthening.

Let $D$ be a nonempty bounded smooth planar open set, possibly with several components and holes, contained with its closure in a disk of radius $R$. Let $f$ be smooth on $\overline D$ and zero on $\partial D$, let $h=f$ in $D$ and zero off it, and require:

* the graph over $\overline D$ is part of the actual smooth Dirichlet boundary through every rim,
* the subgraph of $h$ lies in the own exterior,
* all plane points outside $\overline D$ belong to the unbounded common fluid.

Then the same absolute smallness condition $kR<\epsilon_0$ excludes a mirror match. The center of the containing disk is arbitrary. A horizontal translation changes the plane by a constant factor of modulus one, which we divide out exactly.

Here are the changes to the proof. Take the artificial side at the boundary of the containing disk, so there is positive clearance for each individual geometry. Impose the resulting zero plane derivative also on the part of the plane **inside** the artificial cylinder outside $\overline D$. The comparison domain is still a Lipschitz subgraph, now with this extra Neumann portion and with the smooth true Dirichlet graph on $D$. The graph extension $h$ is Lipschitz. The positive comparison function $P$ has zero derivative on the extra Neumann portion. In particular the horizontal extension and energy argument in §2 apply unchanged, including in $t<0$ where only genuine wall data are encountered. The even extension of the true field now has no source at all near the artificial side. Inside that cylinder (V4) still includes the graph pressure in $t>0$ and the actual plane jump over the hidden aperture. The support statement uses the minimum of $h$ and the comparison estimate (V6) follows on the enlarged Neumann domain.

For (V11) use the **whole artificial disk** at $t=0$ in the comparison screen and the height $(-h)_+$ for its removed set. On cutting at zero in the interior cylinder, compare against Dirichlet zero of $V_*$ there, regardless of whether the original field was subject to Neumann data on a part of that cut. All comparisons use the nonnegativity or the bound already obtained in the original domain. Away from the plane the negative graph supporting the transfer (V16) is exactly the original graph. The rest of §§3–7 through the sign $\Re b\ge1/2$ and positivity of the glued field is unchanged.


To obtain the final contradiction use an **actual** rim. The real part of $U$ is nonnegative in the subgraph inside the artificial cylinder. It is strictly positive there by the strong minimum principle, since $\Delta\Re U=-\Re U\le0$ and the end contains vertical lines where $\Re p>0$. On the open exterior part of the plane inside the cylinder the same is true by even reflection. Choose any regular point $u_0\in\partial D$. There exists a small horizontal open disk in the complement of $\overline D$, tangent at $u_0$ and contained in the artificial disk. The three-dimensional open ball of that radius centered at the disk center in the plane has horizontal projection in the exterior disk. In the ball the even reflection of $\Re U$ is positive and superharmonic. It is zero at the point of tangency, with **zero full gradient** from the real wall and plane conditions as in (V1). The reflected function has the same first-order expansion there since the one-sided physical field is smooth through the rim from below. Hopf's boundary lemma at this ball gives a nonzero inward directional derivative, a contradiction. Equivalently compare in the concentric half-radius annulus with a positive multiple of the radial harmonic function zero on the outer sphere.

Hence no analyticity of a contour, circularity of an actual crossing or separation lower bound between successive openings is needed. It would be unjustified to apply this conclusion when part of the complementary plane is itself hidden fluid and the plane derivative there has not been established.


## 9. A non-graph hidden chamber

The same conclusion permits a further change which costs a transverse bound on the **chamber only**, much looser than the smallness of the opening. Work in the normalized variables of §8, with $k=1$ and the center of the artificial disk at zero. Retain the subgraph material description on $t>0$ only. In these coordinates it says the working domain in that half-space is
\[
                       t>g(u),\qquad g=(-h)_+ .
\]
Here $g=0$ off $D$ and on the openings of the chamber. Keep the same smooth actual graph where $g>0$, the same smooth true finite-slope rim at $\partial D$, and the same exterior plane hypothesis. Suppose the working domain extends through the chamber apertures to a bounded fluid region in $t<0$ of arbitrary shape, subject to the following explicit conditions:

* the combined working domain is a connected Lipschitz domain in the true own exterior, including the aperture interiors in the domain,
* the only Neumann part used in the comparison is $t=0$ outside $\overline D$, and all other boundary is genuine Dirichlet wall up to negligible edges,
* the closure of the negative-$t$ portion meets $t=0$ only over $\overline D$ and obeys $r\le1$.

The chamber can be longer than any fixed number of wavelengths. It need not be a vertical graph. These hypotheses describe the region used for the physical comparison, not a license to add a fictitious wall to the physical chamber.

Modify the comparison operator only on the original chamber part $t<0$, using $-\Delta-1$ throughout that part. Use $J_0(r)/J_0(\epsilon)$ throughout that chamber for $P$. It is positive bounded by two for $0\le r\le1$ and agrees through the aperture with zero $t$ derivative. Coercivity on horizontal slices in the chamber follows by zero extension through its Dirichlet boundary and the interval Poincaré inequality in one horizontal coordinate on $[-1,1]$, with eigenvalue $\pi^2/4>1$. This replaces the small-disk Sobolev estimate only on $t<0$. The lift of the modified $P$ on the genuine wall is still compact for the fixed candidate. Thus comparison and (V3) hold with this change on the chamber. The free $F_b$ continues to use the full-space $\mathcal H$ of (V2).


The even extensions in (V4) are taken from $t>0$ only. The hidden chamber still provides the actual plane derivative on each aperture. Since the chamber itself now has a larger transverse projection, adjust the energy test of (V6). We need that bound only for $r\le2\epsilon$ by the test used after (V9). Multiply the axial cut-off also by
\[
    \psi_\epsilon(r)=
      \begin{cases}
      1,& 0\le r\le3\epsilon,\\
      \log(1/r)/\log(1/(3\epsilon)),& 3\epsilon<r<1,\\
      0,&r\ge1 .
      \end{cases}
\]
Its squared transverse $L^2$ norm is $O(L^{-2})$ and its gradient energy is $O(L^{-1})$ by integration. Hence the same test with this product cut-off costs at most $C B^2/L$ by the pointwise bound $2B$, including the unchanged side term. This proves the needed localized (V6).

For all subsequent comparison estimates the fields are used only on $t>0$ or by even extension from there. In particular (V11) still follows by comparison on the cut domain, with $V_1$ and $V$ now the original chamber solutions, and $V_*$ the same auxiliary solution with zero comparison screen over the whole artificial disk. Equations (V13)–(V16) are used only away from $t=0$, where the true wall is unchanged. Thus the Volterra estimate and the actual-rim ball contradiction of §8 apply without a graph description of the chamber in $t<0$.

The open problems left by this method include the lack of a narrow containing disk, failure of the monotone negative graph structure, and interior regions not covered by the stated chamber comparison. None of the upper-wall or chamber variations in this note are assumed to move along an equal-data path.

