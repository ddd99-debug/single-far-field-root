# Does one prescribed plane determine every legal three-dimensional Dirichlet obstacle?

## A curved array cannot close, even when the period admits every low order

This author proof removes both the period restriction of [roots-shift.md](roots-shift.md) and the depth threshold of [roots-convex.md](roots-convex.md) for a repeated local motif on a cylindrical supporting patch. Only the **one preassigned plane** is used on the bounded obstacles. Its tangential component varies over the patch. A family of cell equations will be a consequence of exact matching for that plane. They are never imposed as auxiliary measurements.

## 1. Result

We use the original legal smooth materials, complete walls and own exteriors, frequency one by change of units, incident wave $p=e^{id\cdot X}$ with $|d|=1$ and coefficient one, and the true Sommerfeld outgoing scattered fields. Each material is nonempty, bounded, open and path-connected with a compact connected embedded one-sided smooth boundary and connected exterior. We ask whether the full complex far columns can agree. A common coordinate translation is accompanied by removing the common scalar incident phase only.

Let $R\to\infty$ and assume the local exposed-patch conditions of §1 of [roots-convex.md](roots-convex.md) **through (K1)**, including (Z2) of [roots-flat.md](roots-flat.md). For precision, both obstacles lie in $B_{C R}$ and their true own squared energies in the ball $B_{(C+5)R}$ are $O(R^3)$. This estimate holds for star-shaped obstacles about possibly different centers by (152)–(153) of [radial-gap.md](radial-gap.md). In a fixed coordinate rectangle with margins write
\[
       X_R(y,t)=R\Gamma(y)+t n(y),\qquad
                \Gamma(y)=\gamma(y_1)+y_2 e_2 .                    \tag{C1}
\]
Here $e_2$ is a unit vector, $\gamma$ is a fixed smooth unit-speed plane curve in $e_2^\perp$, $n=n(y_1)$ its outward normal there and $n'=\kappa\gamma'$ with $\kappa>0$. The embedded normal chart extends to $|t|<s_0R$ for a fixed small $s_0>0$. We assume $-d\cdot n\ge\beta_->0$ on the rectangle, and
\[
             \sup_{Y\in\bar A\cup\bar B} n(y)\cdot(Y-R\Gamma(y))
                                             \le o(R)
\]
uniformly. For $-H-2<t<s_0R$ the materials are respectively $t<a_R(y)$, $t<b_R(y)$, with $-H\le a_R,b_R\le0$ and $H$ fixed. We retain the smooth local graphs and transverse crossings when present. The rest of the geometry may be different on every obstacle.

Let $\mathbb T$ be the two-dimensional torus of periods $L_1,L_2>0$ in the two developed directions of (C1). Fix two Lipschitz functions $c,o$ on $\mathbb T$ with
\[
              -H\le c\le o\le0,\qquad c\not\equiv o.
\]
Assume on a fixed smaller open rectangle the **sorted** local profiles satisfy
\[
 \sup_y\left(
       |\min(a_R,b_R)(y)-c(Ry)|+
       |\max(a_R,b_R)(y)-o(Ry)|\right)\longrightarrow0 .           \tag{C2}
\]
The periods, profile height and transverse slopes of the limiting motif can be large. There is no uniform slope bound on the physical graphs. Arbitrarily small height errors are allowed without any rate. The labels of the two sheets may exchange, subject to the original requirements on the actual graphs. Adding a common fixed smooth height $h(y)$ to the two comparison functions on the right of (C2), keeping the physical height bounds, is also permitted as explained at the end.

**Claim.** The true complete complex far fields cannot be equal throughout such a sequence. In particular for a half-turn pair in these hypotheses the full odd column cannot vanish for all sufficiently large designs, even along a subsequence. There is no condition $\beta H<\pi$, no bound on the number of propagating orders and no exclusion of simultaneous grazing frequencies. This is a restricted obstruction, not a solution of unrestricted CB.

## 2. Taking the cell limit of the actual fields

Assume equality for a sequence. Above the higher local sheet, the outward rays reach infinity in the common exterior by the collar assumption and (K1). Hence the two own fields are equal there by Rellich uniqueness and continuation. On the local upper fluid let $Z_R$ be this common total, zero below the higher sheet. Let $Y_R$ use the two own solutions where they are defined, agreeing on the overlap, zero below the lower sheet. In particular
\[
          Y_R=U_A+U_B-Z_R
\]
with zero extensions. Both fields are Dirichlet on their respective sorted graphs. They solve Helmholtz above them throughout the chart, since for $Y_R$ at least one true solution is available locally at every such point. This construction makes no assertion about hidden common fluid away from the chart. In normal coordinates put
\[
 \begin{split}
       \phi(y)&=d\cdot\Gamma(y),\qquad
       \xi(y)=D_y\phi=(\alpha(y_1),b),\\
       \alpha(y_1)&=d\cdot\gamma'(y_1),\qquad b=d\cdot e_2,\qquad
       \beta(y_1)=-d\cdot n(y_1)=\sqrt{1-b^2-\alpha(y_1)^2}.
 \end{split}                                                        \tag{C3}
\]
In particular $\alpha'=\kappa\beta>0$, so the actual fixed experiment presents an **interval** of tangential components. This is the only reason a parameter will vary in the continuation argument.

### 2.1. Spatial averaging in the developed coordinates

Fix a free upper section $t=T=2$. Use the normal volume factor $J_{t/R}$ of §2 of the convex calculation. Here $g_0=I$, $J_{t/R}=1+\kappa(y_1)t/R$ in the chart. Define, for either total $U=Y_R,Z_R$,
\[
       v_R(y,t)= e^{-iR\phi(y)} J_{t/R}^{1/2} U(X_R(y,t)).
\]
By (K8) and the piecewise formula above, $v_R,\partial_t v_R,R^{-1}D_y v_R$ have uniformly bounded mass over smaller rectangles times $(-H-1,T+1)$. The same holds for the tangential derivatives of the demodulating factor at the indicated scale. The local upper trace and its normal derivative at $T$ have bounded mass by the fixed-slice estimate after (K9), since the fields there are both the own totals.

We describe the averaging used below to avoid assuming periodicity of an actual solution. Use the probability area measure on $\mathbb T$. After subsequences there are functions $V(y,\theta,t)$ on the product with $\mathbb T$ such that
\[
  \int v_R(y,t)\overline{f(y,Ry,t)}\,dy\,dt\ \longrightarrow\
                    \int V(y,\theta,t)\overline{f(y,\theta,t)}\,dy\,d\theta\,dt
                                                                    \tag{C4}
\]
for smooth compactly supported slow tests, smooth and periodic in $\theta$. Indeed the squared norms of $f(y,Ry,t)$ tend to those of $f(y,\theta,t)$ by Fourier expansion and the elementary oscillatory integral for each nonzero reciprocal vector. Take a countable dense smooth family and use the bounded field norms and this limiting isometry. The resulting bounded functional is represented by an $L^2$ function. Smooth tests outside the countable family follow by approximation and the same norm limit. Integrating by parts with the two derivative bounds identifies the limits of $\partial_t v_R$ and $R^{-1}D_y v_R$ as $\partial_t V$ and $D_\theta V$; the slow derivative of the test costs $1/R$. This argument also gives the upper trace of $V$ as the weak averaged limit of the traces at $T$ by integration by parts in $t$ with a test fixed at $T$. In the original phase the physical horizontal gradient therefore corresponds to
\[
                             D_\theta+i\xi(y).
\]
All these conclusions hold simultaneously for the two totals.

Call the limits $Y(y,\theta,t)$ and $Z(y,\theta,t)$. By (C2) they satisfy, almost everywhere,
\[
       Y=0\quad(t<c),\qquad Z=0\quad(t<o),\qquad
                        Y=Z\quad(t>o).                             \tag{C5}
\]
Indeed tests with positive distance from the corresponding graphs meet the same regions in the finite experiment for large $R$. The zero extensions and the $H^1$ bounds in $(\theta,t)$ give the zero traces for almost every $y$. For such $y$, the lower solution is defined in
\[
            \Omega_c=\{(\theta,t)\in\mathbb T\times\mathbb R:
                                                   c(\theta)<t<T\}.
\]
The upper solution is defined in the analogous $\Omega_o$. The equations are
\[
            \big(\partial_t^2+(D_\theta+i\xi)^2+1\big)Y=0
                             \quad\text{in }\Omega_c,              \tag{C6}
\]
and similarly for $Z$ in $\Omega_o$. Test the physical equation in the pulled coordinates with $e^{iR\phi(y)} f(y,Ry,t)$ inside the respective limit fluid, with compact distance from the graph and top. The coefficients of the angular energy form are $I+O(1/R)$ on this fixed layer, and the normal potential from (K5) is $O(R^{-2})$. Equation (C4) passes the energy form including all first derivatives. Tensor tests in the slow variable and a countable dense family in the cell give the assertions for almost every $y$. In particular the physical single plane has not been replaced by independently selectable periodic input data.

### 2.2. The true upper load in the limit

Write $G_m=(2\pi m_1/L_1,2\pi m_2/L_2)$ for $m\in\mathbb Z^2$ and put
\[
          \gamma_m(\xi)=\sqrt{1-|\xi+G_m|^2}
\]
with the nonnegative real value on propagating orders and the positive imaginary value for strictly evanescent orders. Zero is allowed. We claim that for almost every $y$, the Fourier coefficients in the periodic variable satisfy
\[
        Y_m'(T)-i\gamma_m(\xi)Y_m(T)
                   =-2i\gamma_0(\xi)e^{-i\gamma_0(\xi)T}
                                                   \mathbf1_{m=0}. \tag{C7}
\]
The derivative is with respect to increasing $t$. This is the full outgoing top equation with just the given incident term.

Here is how the normalization and radiation enter (C7). The metric extension in the proof of (K9) can be chosen with $g_0=I$ on the entire auxiliary coordinate torus. Thus $\mathcal T_0$ there has the ordinary plane multiplier $\tau(|\eta|^2/R^2)$ of (K9). Apply (K9) to an angular cutoff equal to one on the support of a smooth smaller test $f(y)$. Move the multiplier to the test in the sesquilinear pairing. On
\[
                      f(y)e^{iR(\phi(y)+G_m\cdot y)}
\]
its adjoint acts, up to an $o(1)$ mass error, by the coefficient $\overline{i\gamma_m(\xi(y))}$. In detail, the scaled angular operator $-R^{-2}\Delta_y$ applied to this test gives the scalar $|\xi+G_m|^2$ times the same test plus $O_m(1/R)$ in mass. The same holds for any smooth slow amplitude in place of $f$. Invert $1-R^{-2}\Delta_y$ after dividing the amplitude by $1+|\xi+G_m|^2$ and iterate. Approximate the continuous multiplier by polynomials in this inverse, with scalar error weighted by $(1+\lambda)^{-1}$ on $0\le\lambda<\infty$. The tests have bounded scaled order-two norm for each fixed $m$. This proves the mass assertion even if the square root touches zero, by uniform scalar approximation. The continuous coefficients of the resulting tests are allowed in (C4) by approximating them in the slow variable. The original operator error in (K9) is small against these tests in scaled order one.

The physical plane after demodulation has trace tending to $e^{-i\beta T}$ and outward derivative tending to $-i\beta e^{-i\beta T}$ in the cut chart. The factor $J^{1/2}$ tends to one and its derivative to zero. Thus the plane contribution under $\partial_t-\mathcal T_0$ is the right side of (C7), by $\gamma_0=\beta$. The upper derivative limit is indeed the derivative of the cell solution: test (C6) up to $T$ by the same smooth Fourier tests times a fixed vertical cutoff supported in the free upper slab and equal to one at $T$. Integration by parts expresses the derivative pairing by bulk and trace data already identified in (C4). This yields (C7) one order at a time on a **common** set of full measure, since the orders are countable. The top equation in trace spaces follows by linearity and density since $|\gamma_m|\le C(1+|G_m|)$. The same equation holds for $Z$. No truncation of the propagating or evanescent terms was made.

## 3. A cell problem and its dependence on one complex component

The periodic gauge is used throughout: the full local wave equals $e^{i\xi\cdot\theta}$ times the periodic unknown on the covering plane. Fix the constant $b=d\cdot e_2$. For a real $\alpha$ in the illuminated interval of (C3), let $V_\alpha$ be the solution of (C6)–(C7) with lower boundary $c$, and let $W_\alpha$ be the corresponding solution for $o$.

### 3.1. Unique solvability on the physical sheet

We justify this including the angular thresholds. On $\Omega_c$ use the periodic $H^1$ space with zero trace on its bottom as form domain. The variational form has volume part
\[
       \int\big(v_t\bar z_t+
         (D_\theta+i\xi)v\cdot\overline{(D_\theta+i\xi)z}-v\bar z\big)
\]
and top term $-\sum_m i\gamma_m v_m(T)\overline{z_m(T)}$. The prescribed right side is the scalar forcing in (C7) paired with the test's zeroth upper coefficient. The trace term is bounded by the $H^{1/2}$ estimate in the fixed upper free collar. For real $\xi$ the real part becomes coercive after addition of a sufficiently large mass term. The torus has finite area and the lower graph is Lipschitz, so the mass perturbation is compact by extension into the fixed enclosing box. Fredholm solvability will follow from uniqueness.

For the homogeneous problem the imaginary part forces every strictly propagating top coefficient to vanish. In the free collar every remaining order is then either decaying toward increasing $t$ or constant in $t$ at threshold. This follows by solving the scalar ordinary differential equation with the homogeneous outgoing top condition. Thus in that collar the vertical stress
\[
       E(t)=\int_{\mathbb T}
            (|v_t|^2+|v|^2-|(D_\theta+i\xi)v|^2)\,d\theta
\]
is zero by Parseval. The zero extension below the graph has nondecreasing stress in all slices. Here is a direct check without smooth corner regularity. For a nonnegative smooth compact vertical weight $\eta$ below $T$ test the equation by $\eta(t)(v(t)-v(t-h))$ for small $h>0$. The delayed value has zero trace on the lower graph. Polarize the real form. Drop the nonnegative squared full gradient difference and use that the squared mass difference is $O(h^2)$. Changing variable in the shifted terms and dividing by $h$ gives
\[
      -\tfrac12\int\eta'
            (|v_t|^2+|(D_\theta+i\xi)v|^2-|v|^2)
                   +\int\eta' |v_t|^2\le0
\]
in the limit. Indeed $(v(t)-v(t-h))/h\to v_t$ in local mass by the $H^1$ zero extension. Thus $\int\eta' E\le0$ and $E$ is nondecreasing. It begins at zero below the graph, so it is identically zero. Adding its integral to the real homogeneous form identity yields
\[
           2\int |v_t|^2
                 =\Re\sum_m i\gamma_m |v_m(T)|^2\le0 .
\]
The bottom zero trace gives $v=0$. This proves both uniqueness and existence. The proof holds for the other sorted profile as well.

### 3.2. Analytic continuation without a simplicity assumption on the thresholds

For complex $\alpha$ write
\[
        \gamma_m(\alpha)^2
           =1-(\alpha+m_1 g)^2-(b+m_2 g')^2,\qquad
                        g=2\pi/L_1,\quad g'=2\pi/L_2 .              \tag{C8}
\]
The union of all the zero sets in (C8) is locally finite in the complex plane. Indeed on a compact set real and imaginary parts of $\alpha$ are bounded while the real part of the sum of squares tends to infinity with $|m|$. Begin on a real open subinterval $I$ of (C3) whose closure avoids these zeros. Such a subinterval exists. The physical choices of all square roots extend analytically there. Along any fixed bounded path avoiding the zeros we can continue the square roots order by order. Outside finitely many orders the branches remain the usual analytic perturbations of $i|G_m|$ on bounded neighborhoods of the path. We allow either sign on the finitely many remaining orders. In particular we do not assume that crossing several simultaneous thresholds preserves the physical sheet for every order.

The same two cell variational problems have meromorphic solutions along this continuation. We give details. For complex $\alpha$ expand the real form's horizontal factors using $(D+i\xi)v\cdot(D-i\xi)\bar z$, so the parameter is not conjugated. The volume perturbation from a fixed real invertible point is compact from the form space into its dual. Every changed term contains an undifferentiated argument, and the mass embedding and its adjoint are compact. The changes of the upper multipliers are bounded in $m$ on bounded pieces of the continuation, since the two large-order roots differ by $O(1)$ there. Thus this perturbation is compact as well, by taking finite upper Fourier sums and using the $H^{1/2}$ trace estimate for the remaining orders. The analytic dependence in operator norm follows from the same locally uniform tail bound and the finite analytic terms. The force in (C7), with $\gamma_0$ on its continued branch, is analytic.

For clarity, after composition with the fixed inverse the resulting operators are identities plus analytic compact families. Locally at any parameter, approximate the compact part in norm by a fixed finite-rank operator, within $1/3$ on a small disk. The identity plus the error is invertible there by the geometric series. Factoring it off reduces invertibility and the inverse to a finite analytic matrix on the fixed finite-dimensional factor space. The determinant is not identically zero on a disk reached from regular points. Its zeros are isolated and the inverse is meromorphic by cofactors. Propagating over overlapping disks along the path proves the assertion, beginning with §3.1. This argument permits isolated poles and does not require global invertibility on nonphysical sheets.

## 4. Why continuation forces infinitely many chamber vectors at one fixed momentum

For almost every $y$ the pair supplied by §2 must be $V_{\alpha(y_1)},W_{\alpha(y_1)}$ by §3.1. Their restrictions to $\Omega_o$ agree by (C5). Thus
\[
                        V_\alpha|_{\Omega_o}=W_\alpha             \tag{C9}
\]
for a subset of $I$ with an accumulation point there. This uses the nonzero derivative of the actual incidence component in (C3) and Fubini in the axial coordinate. The identity theorem applies in the fixed Sobolev space on $\Omega_o$, for instance by pairing with continuous linear tests. Hence (C9) holds on $I$ and continues as a meromorphic identity along **every common continuation path** of §3.2.

We now use the exact lattice shift in (C8). Pick $\alpha_*$ in $I$. Take an integer $N_0$ so large that
\[
              \alpha+N_0g>\sqrt{1-b^2}+1\quad(\alpha\in I).
\]
For each $N$ in the sequence $N_0,2N_0,3N_0,\ldots$, continue from $\alpha_*$ to $\alpha_*+Ng$ along a path following the real segment, detouring around any zeros of (C8). Use small disjoint semicircles about the distinct real zeros along the segment and avoid all nonreal zeros. Several orders can have a zero at the same detour. The real part of the path stays in the segment. At the zero $\sqrt{1-b^2}$ of the forced root $\gamma_0$ take the detour through the **lower** half-plane. This makes its final value at the target the positive imaginary square root, since $1-b^2-\alpha^2$ then passes from positive to negative through the upper half-plane. The other real zero of that forced root is to the left of the starting point. Poles of the solutions do not change the meromorphic identity; they can equally be avoided by small further deformations away from the branch points.

The translated interval $I+Ng$ has no zeros of (C8), by reindexing. Each chosen continuation therefore gives meromorphic germs along that entire translated interval. For each $N$ the poles there are discrete, and we may choose one $\alpha_0\in I$ for which neither solution has a pole at any of the countably many targets $\alpha_0+Ng$ on their respective branches. In going from the central target to this target within $I+Ng$ no square root meets zero. Denote the continued solutions there by $V^{(N)}$ and $W^{(N)}$ and set
\[
       \widetilde V_N(\theta,t)=e^{iNg\theta_1}V^{(N)}(\theta,t),
        \qquad
       \widetilde W_N(\theta,t)=e^{iNg\theta_1}W^{(N)}(\theta,t).
\]
The multiplier is periodic. All these functions now solve the same volume equation at the single real momentum $\xi_0=(\alpha_0,b)$ on their respective cell domains. They have zero bottom values and satisfy (C9) after the gauge change.

Write
\[
    {\cal D}=\{(\theta,t):c(\theta)<t<o(\theta)\},\qquad
    {\cal H}=\{v\in H^1(\mathbb T\times(-H-1,T)):
                              v=0\ \text{a.e. off }{\cal D}\}.
\]
These spaces and the volume equation use no analytically continued boundary operator. Extend the two cell solutions by zero below their own bottom graphs. Their differences
\[
                   d_N=\widetilde V_N-\widetilde W_N
\]
belong to $\mathcal H$. Indeed the equality on $\Omega_o$ and the lower zero extensions give the required support. For every $z\in\mathcal H$ one has
\[
    \int_{\cal D}\left\{
        \partial_t d_N\,\partial_t\bar z+
        (D_\theta+i\xi_0)d_N\cdot\overline{(D_\theta+i\xi_0)z}
                                             -d_N\bar z\right\}=0 . \tag{C10}
\]
To see it, use $z$ as a test for $\widetilde V_N$ on $\Omega_c$. It has zero bottom trace there by the ambient zero extension and the Lipschitz graph, and vanishes in the free upper collar. Inside $\mathcal D$ the upper solution is zero. Functions and gradients of the test vanish almost everywhere in the complementary region. Thus (C10) holds even if the difference set has several components or pinches at contacts.

The full space satisfying (C10) is finite dimensional. An orthonormal sequence in its mass norm would have bounded ordinary $H^1$ norms in the fixed enclosing box, by testing (C10) with the same function and using $|\xi_0|<\infty$. This contradicts compact mass embedding. No estimate or hypothesis on the multiplicity is required.

### 4.1. The triangular test

We prove that the $d_N$ are nevertheless linearly independent. For a positive target index $M$ in the above sequence consider the physical positive-imaginary value
\[
               \beta_M=i\sqrt{(\alpha_0+Mg)^2+b^2-1}
\]
and the linear top functional on the **lower** cell fields
\[
             L_M(V)=\partial_t V_{(M,0)}(T)
                                     -i\beta_M V_{(M,0)}(T).
\]
The derivative is taken on the indicated single Fourier coefficient, which is a smooth scalar solution in the upper collar. At $N=M$ the coefficient is the forced row zero before the gauge shift. Our chosen detour and (C7) give
\[
              L_M(\widetilde V_M)
                             =-2i\beta_M e^{-i\beta_M T}\ne0 .      \tag{C11}
\]
For $N<M$, this row came from $(M-N,0)$ before the shift. Along the earlier path it began far to the right of its two real branch points, since $\alpha_*+(M-N)g>\sqrt{1-b^2}+1$. The entire path stays to the right in the corresponding variable, and the terminal adjustment within $I+Ng$ does also. The root therefore remains the analytic continuation of its original positive imaginary value and has final value $\beta_M$. It is an unforced row for $N<M$, so
\[
                      L_M(\widetilde V_N)=0\qquad(N<M).             \tag{C12}
\]
This is why it does not matter which other diffraction orders changed signs at any simultaneous threshold. Only a new forced row and its values on earlier fields are used.

If a finite linear combination of the chamber vectors vanished, the same combination of the lower fields would vanish in $\mathcal D$. This set contains an open subset since $c,o$ are continuous and different. The region $\Omega_c$ is connected by its free collar. Local unique continuation for the ordinary Helmholtz equation after removing the real gauge on the covering space forces that combination of lower fields to vanish in all of $\Omega_c$. Choosing $M$ to be the largest index with nonzero coefficient contradicts (C11)–(C12). This proves independence and contradicts the full finite-dimensional conclusion from (C10).

The large evanescent coefficients at these continued arguments are **not** asserted to be incident waves on any original material. They are consequences of an analytic identity forced by the one original column and the continuous variation in (C3). No continuation through a physical wall or continuation of the original scattered solution in the incident direction has been used.

## 5. Allowed common offsets, examples and scope

If the sorted profiles in (C2) have the same added fixed smooth offset $h(y)$, the limit uses cell graphs $c+h(y)$ and $o+h(y)$ at each slow point. The support and trace step follows as in §2 by uniform continuity and local tests, first in small slow neighborhoods, or directly with tests supported where $t>c(\theta)+h(y)$ and similarly for the other sheet. For fixed $y$ translate $t$ down by $h(y)$ and divide the periodic field by the incident factor $e^{-i\beta h(y)}$. The new incoming coefficient is one, and the outgoing boundary condition is unchanged in form at the translated top. To set one fixed upper section, extend each upper collar by the outgoing expansion plus the incident mode. For each real parameter the upper evanescent orders decay and the propagating orders are finite, including the constant extension at a threshold. The $H^{1/2}$ trace at the first section implies an $H^1$ extension on every fixed additional finite height by the elementary exponential integrals. This gives (C9) on a common higher section and common cell domain. The full argument applies there.

A particular supporting geometry is an arc of a circular cylinder, with its axis not parallel to the single incidence direction, and a regular rectangular array of cells written in developed length along the circle and along the axis. Use any fixed nonempty illuminated subarc bounded away from grazing. One may place additional lobes or other crossings off this patch if (K1) and the physical energy bounds are retained. The discrepancy from (C2) may depend on every angular and axial position and may have arbitrarily large derivatives. The contradiction uses neither a finite fitted set of angular data nor an approximate vanishing of the physical field. It only applies when one fixed motif of the two sorted heights is approached on the tested cylindrical patch. A single isolated patch of constant orientation or a motif changing freely with the incidence angle is not covered. It leaves the full CB problem open.
