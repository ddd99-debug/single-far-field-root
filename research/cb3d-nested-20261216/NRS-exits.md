# NRS. Charging ordinary exits by common projected paths

Research status. The results below do not resolve strict nesting. In the angle argument the input is the *actual* common curve and its nonnegative real contact measure, not an arbitrary topological graph. The new step compares the whole future of projected motions, so the opposite roots can be synchronized without selecting values at a prime end. No density, valence or rectifiability of a frontier is used in this step.

## NRS-1. Terminal path multiplicity and logarithmic occupation

Let $S$ be a countable union of second-countable Riemann surfaces with a nonconstant holomorphic map $\pi:S\to D$ into a Riemann surface, nonconstant on each component. Take $u:D\to(0,\infty)$ harmonic. On $S$ write $u$ also for its pullback. Let $f$ be a continuous positive superharmonic function on $S$ bounded above by $u$, and $0\le\nu\le-\Delta f$ a finite measure. The Laplacian measure here is the ordinary chart Laplacian times chart area. Start Brownian motion of generator $\Delta/2$ on $S$ with initial measure $\nu$, without normalizing the total mass. One may use any complete smooth conformal metric and the full lifetime. All quantities below are invariant under the Brownian changes of clock. We use $d[u]$ for the quadratic variation of the real process $u$.

Let $\mathcal E$ be a measurable event of paths reaching the end of their lifetime with $u\to0$, unchanged by dropping any initial segment strictly shorter than the lifetime. Suppose that for almost every $x\in D$ and a Brownian path from $x$, the number of lifts from distinct points of the fiber $\pi^{-1}(x)$ satisfying $\mathcal E$ is at most $m(x)$ almost surely. This counts only lifts with their maximal continuation from the stated starting point. Lifts can stop before the projected Brownian lifetime. Away from the discrete critical points on $S$ use the usual inverse elements of $\pi$. Paths started outside the critical values in $D$ avoid their countable set almost surely. Each lift has the ordinary conformally changed Brownian law, up to its lifetime, by local inverse charts. Equivalently start all lifts with this same base Brownian motion stopped separately at their respective maximal lifetimes. A countable exhaustion by relatively compact charts realizes each such lift measurably.

Then
\[
 \int_S\Pr_z(\mathcal E)\,d\nu(z)
 \ \le\ \liminf_{T\to\infty}\frac1T
       \int_{\{e^{-T}<u<1\}\subset D}
             m(x)\frac{|\nabla u|^2}{u}\,dA(x).                       \tag{1}
\]
In particular on a planar exterior uniformized by $w=\exp(u+i\theta)$ with $u>0$, a path multiplicity of one costs at most $2\pi$. A collar on which the integral of $|d^cu|$ on almost every level is at most $L$ gives the analogous bound $L$ for multiplicity one (one can replace the fixed upper cutoff 1 by the collar height). Equivalently the level integral is $\int|\nabla u|\,ds$.

### Proof

The expected occupation measure of the motion with initial measure $\nu$ is bounded by $2f\,dA$ on $S$. Indeed, on any smoothly bounded relatively compact exhaustion region use the positive symmetric Dirichlet Green kernel for $-\Delta$; the Green potential of $\nu$ restricted to the region is at most $f$ by comparison with $-\Delta f$ and the nonnegative boundary values. Symmetry and the factor two for the Brownian generator give the claimed inequality up to the first exit. Exhaustion gives it for the lifetime. This potential comparison for continuous $f$ with a measure Laplacian also follows directly from the disk mean value inequality by exhausting and subtracting its harmonic extension in each smooth region.

For a path in $\mathcal E$, almost surely
\[
 \liminf_{T\to\infty}\frac1{2T}
           \int{\bf1}_{e^{-T}<u<1}\,\frac{d[u]}{u^2}\ \ge\ 1 .
\]
In fact $-\log u$ is a real local martingale plus half its martingale clock $\int d[u]/u^2$ and the starting constant. This clock must be infinite since $u\to0$, and the martingale divided by the clock tends to zero by the Brownian strong law. At the first time $-\log u$ reaches $T$, the clock is therefore $2T+o(T)$. The initial times with $u\ge1$ cost only a finite part of it. This argument uses a pathwise lower bound, not concentration of the occupation on one short collar.

By the Markov property and invariance under deleting an initial segment, with $p(z)=\Pr_z(\mathcal E)$ the expected integral in the last display before division is bounded above by
\[
          2\int_S {\bf1}_{e^{-T}<u<1}\,p(z)
                       \frac{|\nabla u|^2}{u}\,dA(z).
\]
Indeed insert the terminal indicator into the path integral, condition at each current time, and use the preceding occupation estimate with $f\le u$. Conformal change of variables gives the base integral with multiplicity $\sum_{\pi z=x}p(z)$, which is at most $m(x)$ by the common future coupling. Singular projection points do not contribute. Fatou proves (1).

## NRS-2. Ordinary exits with a genuinely singular characteristic profile

Here is one application avoiding any choice of values of a function on an irregular boundary. In signed meridian coordinates $a=r+iz,\ b=r-iz$, let $E$ be the exterior of a nondegenerate compact full continuum $K$ with simply connected exterior on the sphere, invariant under $a\mapsto-\bar a$. Use the given axial pure total and its reflected pair. Suppose on $E\times\bar E$ they have the two-sheet continuation of the axis-meeting case of R1860, with determinations differing by the simultaneous cosine sign flip. In particular the half-sum is the entire pair from NAG-04, with a compact spatial source, and $S$ is the normalization of the reduced one-dimensional zero components. No smooth boundary values on $K$ are needed. For a general $K$ this continuation is a premise; it is available from the original continuation when $K$ is the actual smooth signed inner disk. All projected maps used are nonconstant, as on a component carrying a real wall arc; it suffices to keep just those components. Put
\[
         u=\log|\Phi(a)|,\qquad v=\log|\widehat\Phi(b)|,\qquad
                         f=\min(u,v)
\]
where the exterior maps have image $|w|>1$. Call a terminal path a **singular ordinary exit on the first side** if $a\to a_*\in\partial E$, $u\to0$, $b\to b_*\in\bar E$ strictly interior, and the characteristic profile has no through-extension along the tail at that endpoint. Here a through-extension means that on a product of open disks about $(a_*,b_*)$ there is a holomorphic two-component function agreeing with the arriving determination on a neighborhood of all sufficiently late points. We exclude $a_*+b_*=0$, which also follows from the symmetry. The event is intrinsic to the arriving germ, not to whether a chosen slit has been hit. It is measurable by a countable disk test: at rational tail times in a chart use the Taylor series with rational polyradii, the condition that the terminal point and the rest of the path stay strictly inside those radii, and equality on that tail by analytic continuation.

For every finite $0\le\nu\le-\Delta f$ the terminal mass of these exits is at most $2\pi$. The same holds for the second side.

### Proof

Couple all lifts from one starting $a$ by its planar Brownian future, using the first projection. At ordinary exits both coordinates have finite clocks almost surely: they converge to finite limits, and an infinite planar Brownian clock precludes this. The $a$ endpoint is therefore at the first exit of the common base motion from $E$. In particular two ordinary exits for the same future use the same terminal time in this clock. For two distinct active lifts write their opposite coordinates as $b,c$. Their difference is holomorphic on the local fiber product over $a$, and has finite clock on the event. Unless they agree identically, their limits differ almost surely, by polarity of a point for planar Brownian motion; the statement includes a constant nonzero difference. Agreement as germs would give the same reduced normalized point at regular values or a common zero curve on both sheets. The latter is impossible by NAG-04 applied to the half-sum. The distinct lifts thus have separated limiting opposite coordinates.

Near their terminal values join the two opposite points by a fixed thin simply connected tube $D$ compactly inside the opposite exterior, avoiding $-a_*$ by a positive margin. The weighted two-entry profile $Y(a,t)=\sqrt r\,\mathcal U(a,t)$ on this tube satisfies
\[
           Y_{at}= -\tfrac14(k^2+(a+t)^{-2})Y .
\]
Choose the initial determination from the first lift. If the second lift uses a different determination after transport through this tube, its zero is $Y(a,c)=H(a,c)$ with $H$ twice the weighted entire half-sum, the correct local square-root branch being understood. Otherwise $H=0$. These choices persist on the tail. One may continue the tube profile locally in $a$ along the common future. The active lifts give the two endpoint conditions and the exact differential
\[
 dY(t)=-Y_t(b)\,db+
    \left(\int_b^t-\tfrac14(k^2+(a+s)^{-2})Y(s)\,ds\right) da.
\]
No estimate up to the unknown frontier has been used. On every interior chart this is holomorphic with values in the Bergman space on the fixed bounded tube. The two projective derivatives are nonconstant on their respective root curves by noncharacteristic Cauchy uniqueness: any constant annihilating row would make the corresponding combination identically zero, impossible by the two plane asymptotics on continuing back. At a nonzero generic derivative of the coordinate map these curves are noncharacteristic; a constant coordinate was excluded. The same holds for the other determination by analytic continuation. Thus N09 applies directly on the fiber product. Its localization by rational charts and time restarts is valid for the coupled future, since the projected process in local $a$ charts is precisely planar Brownian motion. It gives a through-extension of both profiles, contradicting the terminal condition. Countably many pairs of lifts suffice at each starting point.

NRS-1 with multiplicity one proves the asserted bound. Notice that we did not conclude that all ordinary exits of an arbitrary projected domain satisfy the singular condition. If the boundary cuts through an open analytic determination, a large number can fail it.

## NRS-3. Two disjoint opposite disks with a common active-characteristic input

The following is a local substitute for the single connecting profile in N09. In particular the two accessible endpoint determinations need not themselves be continuable through a common opposite tube. A hypothesis on the active input replaces that requirement.

Let $a,b,c$ be the holomorphic coordinates of N09 along a Brownian path on a Riemann surface of joint continuation, with finite clocks and terminal points $a_*,b_*,c_*$. Assume $b_*\ne c_*$, $a_*+b_*,a_*+c_*\ne0$. Take a small disk $D$ about $a_*$ and separate small disks $D_i$ about the two opposite points, all with a spare margin. Put $b_1=b,b_2=c$ and $V(x)=-\tfrac14(k^2+x^{-2})$. Use actual weighted pairs $Y_i=\sqrt r\,(U,\bar U)$ with the two respective determinations. They satisfy $(Y_i)_{at}=V(a+t)Y_i$ and $Y_i(a,b_i)=0$. Assume the two endpoint derivatives $P_i=(Y_i)_t(a,b_i)$ have nonconstant projective directions as in N09. On a tail suppose there is a common continued vector germ $F(a)$ and formulas
\[
  Y_i(a,t)=F(a)+H_i(a,t)
            +\int_{a_0}^a K_i(a,t,\xi)F(\xi)\,d\xi,\qquad t\in D_i.       \tag{2}
\]
Here $a_0$ is a point of the tail. The integral means continued primitive along the lifted path, not a pathwise variation integral. The $H_i$ are holomorphic in a neighborhood of $\bar D\times\bar D_i$ and the scalar $K_i$ are holomorphic on neighborhoods with the third coordinate also in $\bar D$. Take
\[
         K_i(a,t,a)=\int_T^t V(a+s)\,ds                                  \tag{3}
\]
for a common fixed $T$ with $-T$ outside the disk. The primitive is rational in its endpoints. Equations (2)–(3) may also be used after dividing a whole root equation by a fixed nonzero scalar.

As with N09, the data of the representations must be actual analytic germs on the starting charts, available at a countable selection of restart times or open charts, not nonadapted auxiliary processes fitted to each Brownian trajectory. With these hypotheses, almost surely $F$ and both root germs extend holomorphically across the limiting value of $a$ along that path. This statement refers to regular branches with $a$ as local parameter.

### Origin of (2)

For a local Goursat rectangle, use the Riemann function of R2437 §1. Take the common horizontal initial trace $F(\xi)$ at the opposite coordinate $T$. Its term in the representation is the integral of $R(a,t;\xi,T)F'(\xi)$. Since $R(a,t;a,T)=1$, integration by parts gives (2) with $K=-\partial_\xi R$ after absorbing the fixed endpoint terms in $H$. At $\xi=a$, integration of $R_{\xi s}=V(\xi+s)R$ from $T$ to $t$ on the line $R=1$ gives (3), with the sign from the reversed integration. Alternatively solve the mixed equation for the kernel by the ordinary double Volterra construction in a thin chain of charts, with a formal $t$ path from $T$ to each $D_i$ away from $-a_*$ and the initial traces prescribed only at the respective final disk. The kernel itself uses no solution profile there. Near $a=\xi$ it is holomorphic by the local Riemann expansion. One must still establish that the regular remainder $H_i$ extends; the kernel by itself does not prove this after a moving-pole circuit.

### Closure of the evolution

Carry the two states
\[
       M_i(x,t)=H_i(x,t)+\int_{a_0}^a K_i(x,t,\xi)F(\xi)\,d\xi .
\]
Here $x$ is a future evaluation variable independent of current $a$. Then $dM_i=K_i(x,t,a)F(a)\,da$. Define
\[
  P_i=(M_i)_t(a,b_i),\qquad
  L_i=(M_i)_x(a,b_i)+J_i F,\qquad J_i=K_i(a,b_i,a).
\]
The root equations give
\[
              dF=-P_i\,db_i-L_i\,da,\qquad
              P_1 db-P_2 dc=(L_2-L_1)\,da .                          \tag{4}
\]
Treat the states and $F$ as a Hilbert-space process using the two Bergman spaces of the product disks. On smaller disks all evaluations through any fixed order are bounded. The system for $F,M_1,M_2$ before any division is linear with bounded holomorphic coefficients driven by $a,b$. Thus all three have finite norm limits almost surely by the same stopped Itô isometry argument as N09. Explicitly stop also at a large bound for the joint state, restrict the starting norm and total remaining clocks, and subdivide by the accumulated clock. On a clock subinterval of length $\eta$ the expected squared supremum of the increment is at most $C\eta$ times the expected squared supremum of the stopped state, by the martingale maximal inequality. Absorb for small $\eta$ and iterate finitely many times. Removing the large state bound then gives finite quadratic mean and martingale convergence. Localizing by countably many data bounds and charts handles the almost-sure assertion.

All holomorphic pivots below, if not identically zero, have nonzero terminal values almost surely after clearing previous denominators, by the finite-limit and point-polarity observation of N09. If $P_1,P_2$ are independent use (4). Otherwise comparing projective derivatives gives $dc=h\,db$ with $h$ the quotient of the two nonzero projective speeds computed from $P_i$ and $(M_i)_{tt}(a,b_i)$. Indeed $dP_i=(M_i)_{tt}(a,b_i)\,db_i$ by the mixed equation at a zero. If $P_1-hP_2$ has a nonzero component use that row. In the remaining case $L_2-L_1=0$. The terms with $db_i$ in $dL_i$ vanish because the derivative in $t$ of $L_i$ at $b_i$ is $V(a+b_i)Y_i(a,b_i)=0$. Hence
\[
     dL_i=D_i^*\,da+J_i\,dF,\qquad
 D_i^*=(M_i)_{xx}(a,b_i)
       +\left[(\partial_x K_i)(a,b_i,a)
             +\partial_a\{K_i(a,b_i,a)\}_{b_i\ {\rm fixed}}\right]F .
\]
This yields
\[
      J P_1\,db=\big(D_2^*-D_1^*-J L_1\big)\,da,\qquad
      J=J_2-J_1=-\tfrac14(c-b)\left(k^2+\frac1{(a+b)(a+c)}\right).
\]
If $J$ vanishes identically, use $c=-a-1/(k^2(a+b))$ and $dc=h\,db$ as in N09. This gives $(h-q)db=(q-1)da$, $q=1/(k^2(a+b)^2)$, hence a solved derivative or $q=1$ identically and $db=-da$.

All cases yield a holomorphic ordinary differential equation over $a$ with invertible pivots near the limiting states. Starting sufficiently late gives a uniform disk containing the terminal point and the whole remaining path. Uniqueness of the continued germ proves the assertion. The only coupling of the two opposite charts required in the exceptional last differentiation is the explicit difference (3). In particular no value of $Y$ on the segment from $b_*$ to $c_*$ was used.

## NRS-4. Removing interior slits on the actual first inward part

Work here with the axis-meeting inner body, in the first inward piece of NBM-1. This is a restricted continuation argument and does not reduce either topology in the problem. Let $K$ be its actual closed signed section, $E$ its exterior. An ordinary crossing at a real-analytic inner subarc, as in NBM-1, supplies an inward profile at $a_0\in K^\circ$ over the whole opposite fluid $\bar E$, with the two marked zero germs $b,c$ of NBM-1. In the proof it suffices to assume this starting datum, and all claims below are within the inward part, not after an arbitrary exterior return.

Choose any fixed opposite $T\in\bar E$ and a marked horizontal germ $F(a)=Y(a,T)$ of the weighted two-entry field. Let $\mathcal X$ be its maximal unramified surface of simultaneous analytic continuation over $K^\circ$, retaining the actual pair of germs. This means that each point records a local analytic element reached by continuation inside $K^\circ$, and elements agreeing as germs are identified. Ordinary uniqueness gives a Hausdorff surface, with countably many charts reached by finite overlapping disk chains using rational centers and radii within local disks of convergence. The coordinate projection has no critical points. Take its simply connected uniformizing cover $X$, a disk since $a$ is bounded and nonconstant on it. No Green function on a prescribed slit domain is used.

On $X$ times the universal cover of $\bar E$ the solution with horizontal datum $F$ and original vertical datum $Y(a_0,t)$ is globally holomorphic. Indeed $-a\in\overline{K^\circ}$ in the opposite material (here the bar means the complex conjugate set), and $V(a+t)$ is holomorphic throughout this product. Use the double Volterra integral of the equation with the two initial traces and subtract their common corner. Along compact paths in the two projections the iterates converge absolutely by the ordered integration estimate with factorials in both variables. Each iterate is independent of the chosen paths by simple connectivity and the primitive theorem. Locally bounded compact families of paths give normal convergence. These fields agree with the initial determination by uniqueness. Two turns in $t$ about the opposite disk preserve the profile and one turn acts by the originally known switch of the cosine part, with the additional sign of the weighted square root. These identities persist by analytic continuation on $X$, as they hold on an open starting chart by the actual angular representation. Thus for root counting we use the two marked values, identifying lifts that only repeat the same sheet. Distinct marked values cannot give the same varying root germ in both determinations by NAG-04.

Use the normalized nonconstant common curves in this product, with the two t markings. At any regular starting point $x\in X$, couple all the lifts by a single Brownian path of $X$. Call a surviving root one whose lift exists up to the lifetime on $X$ and whose $b$ projection converges to a point strictly inside $\bar E$. Almost surely
\[
     {\bf1}_{\{a_{\rm end}\in K^\circ\}}
                        \cdot\#\{\text{surviving roots}\}\ \le 1.          \tag{5}
\]
In fact $a$ is bounded and converges almost surely with finite clock. An opposite coordinate in the exterior has finite clock, since planar Brownian motion hits any fixed omitted disk almost surely. If two lift paths survive, their limits are distinct by the fiber product argument of NRS-2. The common $a$ limit is interior to $K$, and a fixed thin tube around an opposite path joining their limiting values, and including a chart at $T$, avoids $-a$ throughout the final portion. Use an abstract bounded simply connected tube in the opposite covering surface if the lifts of $T$ or the two roots require it. It can be taken smooth with compact closure there. The mixed derivative primitive and Bergman evaluations used in N09 work in this tube: on compact inner charts evaluation is bounded, and the primitive has bounded $L^2$ norm by Poincaré with a fixed interior normalization and bounded evaluation there. Alternatively one can keep any one root chart and account for a differing marking by the entire half-sum. On a covering tube both root values are zeros on the single continued profile. The hypotheses on projective derivatives follow as in NRS-2 by noncharacteristic Cauchy uniqueness and continuation to the physical germ.

N09 now continues the whole profile across $a_{\rm end}$, in particular its original marking at $T$. This is a contradiction in the **maximal surface** $\mathcal X$ since the arriving path in that surface must stay in a single continuation disk near the end, and lifting again would give an interior limit on $X$. This proves (5). Critical points and starting values at which the projection is singular can be discarded as in NRS-1. For a finite family of $n$ starting roots the sum of the probabilities of loss before the end or noninterior opposite limit is at least
\[
             (n-1)\Pr_x\{a_{\rm end}\in K^\circ\}.
\]
In this form the inequality involves actual analytic elements and does not depend on how a single-valued cut is drawn.

For instance take $u$ to be the disk Green function in $X$ with pole at an arbitrary interior point, and $v=\log|\widehat\Phi(b)|$ the ordinary opposite exterior Green coordinate. Apply NRS-1 to $f=\min(u,v)$ on the common curves. One can remove the discrete preimages of the pole for this purpose; they are polar for Brownian motion, and on every chart through such a point $f=v$ nearby. On $X$ the Green function is $-\log|\zeta|$ in a disk coordinate taking the pole to zero. Its terminal level cost is $2\pi$. Thus the *total* probability mass of the interior $a$ frontier and surviving opposite root event under every finite part of $-\Delta f$ is at most $2\pi$. This allows unbounded valence of the projected $a$ surface and infinitely many artificial cuts on its drawing.

The lower cost from the actual real ovals in R1860 concerns a different harmonic function on a different domain. It cannot be placed in this last inequality without an argument joining the exterior to this inward surface. In particular the pole of the disk Green function here was put inside the inward surface, not at physical infinity. When $a$ returns to $\partial K$ on a different determination, or $b$ meets its real wall, the above price need not be paid.

## NRS-5. A positive mass that must be lost at joint or through-extendible exits for the true nested walls

Assume, for this assertion, that a strict physical pure match has an axis-meeting $A$. The real body $B$ is coaxial by differentiating the rotational invariance of the inner total and using boundary Cauchy uniqueness on $B$. It meets the axis because it contains the inner material. On the signed meridian of $A$ let $m$ be the exterior angular length of the union of its open real-analytic arcs, in its *own* exterior conformal angle. This is the union, not the closure in NZ-1. In particular $m>0$ by the ordinary exit and analytic subarc of NBM-1.

For every $\eta>0$ there is a smooth signed disk core $K$ obtained by indenting $A$ under analytic arcs, with the true physical exterior continuation, for which a finite measure supported on regular real wall germs has the following property. On the normalized common curve continuation outside this $K$, at least
\[
                                   2m-\eta                                \tag{6}
\]
of its Brownian terminal mass reaches either a joint exit or an ordinary exit with a through-extension as defined in NRS-2. The latter concerns the marked characteristic profile. We do not assert agreement across arbitrarily many different drawings of one cut.

Here are the details. Select compactly many subarcs (a finite union) inside the analytic open set of the signed wall with exterior angle length greater than $m-\eta/8$, avoiding poles. Add their signed reflections. Analytic Dirichlet regularity gives a full analytic continuation of $U_A$ across a collar of these arcs. Use a nonnegative smooth normal indentation, supported inside slightly longer analytic subarcs and strictly positive on those selected, respecting signed symmetry. With depth tending to zero this gives admissible smooth disk cores $K$ carrying the actual free continuation, smooth to the edge, without asserting a hard condition at the new edge. The exterior Green functions with pole at infinity converge with first derivatives in the moving smooth collars after pullback. To see this, invert the planar exterior about a fixed point in the core. In the resulting bounded moving domain subtract the common logarithmic pole. The smooth Dirichlet data converge in a fixed collar chart; the pulled-back operators are smooth uniformly elliptic perturbations of the invertible fixed Dirichlet Laplacian, so convergence with first derivatives follows by the inverse identity in the usual Dirichlet Hölder norms. In particular on the selected portions of the true wall, with material normal $n$, one has
\[
                       \int_{\rm selected} |\partial_n g_K|\,ds
                                                >m-\eta/4 .
\]

Use the physical two-sheet representation of R1860 over this core. On each regular real arc in the open product take the local complex zero germ. Zeros of the physical pressure on a nontrivial analytic arc are isolated by Cauchy uniqueness; the required outer arcs are analytic by N99 or the real-component zero argument there. These real germs are on the tie $u=v$ of NRS-2. The density of $-\Delta f$ is $2|\partial_n g_K|\,ds$ there, by the reflection of the normal in the real Schwarz graph, as in R1860 §7. This formula follows by taking the jump of the normal derivative across the regular tie, and points with zero normal derivative contribute zero to the lower bound. The selected inner arcs therefore cost more than $2m-\eta/2$, in addition to at least $4\pi$ for the distinct outer oval from $\int_{\Gamma_B}\partial_n g_K\,ds=2\pi$. Take the measure $\nu$ on these real germs with these densities, discarding isolated poles and critical points. It is finite, and $\nu\le-\Delta f$ on the indicated components.

Both coordinates of the Brownian paths have finite clocks since each exterior omits a disk, so both have finite limits. At least one arrives on its boundary, since a limit inside the open product off the exceptional axis would give an interior limit in a finite sheet chart of the locally proper normalization. The exceptional axis is avoided almost surely by polarity applied to $a+b$. For rigor one can first pass to a simply connected uniformizing disk (the bounded nonconstant projected conformal coordinate rules out the plane); convergence inside the normalization would also give convergence in this disk, contradicting Brownian exit. Thus every terminal mass is charged. NRS-2 bounds the total of the two types of singular ordinary exits by $4\pi$, proving (6).

The added cost is not by itself a contradiction. The indentation under a genuine analytic patch deliberately allows ordinary crossings with full continuation there. For example the inner Schwarz germ itself can reach such a patch while its other coordinate is still on the open side. There is no bound here on how much of (6) is taken by those through-extensions. An argument interpreting the through-extendible contribution as a second *singular* exit at the same price would count an artificial stop.

## NRS-6. A common physical terminal budget for different first inward sheets

This concerns the axis-meeting body, with physical signed disk $K$, exterior $E$, and ordinary exterior angle $m$ of the open analytic parts of its own wall as in NRS-5. Consider common zero germs of the two physical totals, normalized at the curve and continued by the following allowed procedures.

* Over the physical $b$ exterior $\bar E$, use the actual profiles over $a\in E$ with either marking.
* Allow crossing in $a$ through any analytic open arc of the true wall where the physical germ continues. Include its actual profile over the opposite exterior, then continue the $a$ element on arbitrary first inward paths inside $K^\circ$ using NRS-4. Keep the marking, with its $b$ continuation. Many different entrance arcs and histories are allowed. We can include points still in such a crossing chart.

Keep only components with both projections nonconstant. Count as one any identical normalized curve germs with identical local two-entry solution germs up to multiplication by a common nonzero constant. This identification is made for whole germs on a product, not just their traces on the root or on one section. Equivalently, the following assertion applies to any countable family of these normalized curves over $\bar E$ with no such repetitions in the fibers at regular values. A surface of analytic elements with these identifications is constructed by gluing equal germs in local product charts. Equal analytic elements continue to agree wherever both stay in the same connected chart, which separates distinct germs over a point. The curve normalization separates different local branches. Countably many initial charts and rational continuations give a countable atlas. Real germs of different walls have not been identified by this convention.

Start the same physical Brownian $b$ future from all regular lifts over a given $b$ in $\bar E$. Consider exits for which $b$ hits a **nonanalytic** point $b_*$ of the physical signed wall, and the opposite $a$ arrives in an **interior profile chart** of the above continuation. Thus the opposite projection has an interior limit in a specific physical chart, an analytic entrance chart, or an interior chart of its first inward profile surface, not merely a finite planar limit in $K^\circ$. The condition on an interior profile chart refers to the $a$ variable, without assuming any analytic extension in $b$ through its terminal point. Then at most one such lift survives almost surely, over the whole family. Consequently the cost of these exits is at most
\[
                                   2\pi-m                                  \tag{7}
\]
for every finite $\nu\le-\Delta f$ as in NRS-1 with $f\le v=\log|\widehat\Phi(b)|$. No boundary analyticity or regularity of a maximal continuation frontier in the material is assumed.

### Common data through distinct entrances

Fix any $T\in E$. Ignore axis endpoints, which have probability zero. Assume two lifts survive with $a$ projections $a_1,a_2$. The $b$ clock to physical exit is finite. Each $a_i$ has finite clock almost surely on the event of convergence as in NRS-2. Opposite terminal points differ from $-b_*$ because $-b_*$ lies on a nonanalytic arc locus by the signed reflection symmetry of $K$, whereas an opposite terminal on the physical wall is required here to have an analytic crossing chart.

For each of the arriving determinations we have a *fixed* compact path in the $a$ coordinate from $T$ to the indicated terminal chart avoiding $-b_*$. For a physical chart join within $E$. For an inward chart use its entrance through a real analytic patch, then an interior continuation path reaching the chart, with no later geometric return. The crossing point differs from $-b_*$ by reflection, and compactness gives a positive margin along the entire path. The initial inward profile is the one obtained by crossing from the physical exterior, on a full opposite exterior cover as in NBM-1. It may equivalently be obtained by continuation on a smaller indented core under the entry patch. On each compact piece of the inward path the profile persists over the $b$ exterior by NRS-4. Thus for any $b_0$ sufficiently close to $b_*$ on the open side the vertical traces on the two fixed paths are actual continued holomorphic profiles at $b_0$. Changing a marking in the $b$ cover can be made at the start, since the crossing and inward paths use the full opposite profile. On an entrance chart choose it small enough to use an indented core. A different $b$ lift only switches the sign of the cosine cycle in the unweighted physical pair. Consequently at $T$ the two inputs, after choosing local square roots and multiplying by constant signs, differ by a holomorphic vector across $b_*$. This follows from the entire half-sum, with the local weight holomorphic and nonzero there. Use one as common input $F(b)$, retaining the full regular correction for the other.

On a sufficiently small disk about $b_*$ the coefficient $V(a+b)$ is holomorphic along both fixed compact paths, including the two endpoint disks. Apply the rectangular mixed equation from $(b_0,T)$ along each path; one can use thin abstract tubes in their continuation charts. The initial traces in $a$ at $b_0$ are fixed and holomorphic along the paths. All terms from these traces and from the regular correction are holomorphic through $b_*$ in the endpoint rectangles, by the double Volterra series. The common input gives precisely (2) with $b$ as active variable, by integration by parts. This argument uses the ordinary physical profile on the open side near $b_*$ at $T$, not an unphysical continuation chosen independently at the two arriving points. On a small one-sided disk the exterior is connected, and the continuations just constructed coincide with the arriving profiles by uniqueness.

In fact for the *same projected* endpoint the kernels in (2) can be chosen equal on an endpoint disk even when the marked histories differ. In the Riemann formula of R2437 §1 the argument
\[
                 \frac{(b-\xi)(t-T)}{(b+t)(\xi+T)}
\]
has modulus less than $1/2$ all along both compact paths once the active disk for $b,\xi$ is small enough. The regular series therefore has just one value there, independent of the path, as does its derivative in $\xi$. There is no analogous assertion after a sweep of the pole through the opposite profile on a later layer.

All charts and path choices here can be taken from a countable atlas of the profile surfaces and rational subdisks, polygonal paths in lifted charts, and a countable choice of $b_0$ on the open side. In particular the data obtained are fixed analytic functions on each such choice, not random functions prescribed at the future terminal point. Nonconstant projective derivatives follow from the actual continuation and Cauchy uniqueness as in NRS-2.

### Exclusion of two lifts

If the two $a$ projections differ as germs, their terminal values are distinct almost surely by polarity as in NRS-2. The two representations now satisfy NRS-3 with arbitrary separate endpoint disks. Thus $F$ has a holomorphic through-extension.

If the two projections agree as germs, use the equal kernels just proved. After the constant normalizations the difference of the two profiles is a holomorphic vector on the endpoint product disk, namely the difference of the regular terms in (2). It vanishes along the common graph. It cannot vanish identically on that product, since then the whole profiles are proportional, and continuation back along the two lifts would give the same normalized marked germ at the start. Projected inverse germs are taken at regular values here.

Take a nonzero entry of this difference. The reduced plane zero set through the limit has only isolated singularities and on each nonvertical branch only isolated critical points of the $b$ projection. Vertical branches give isolated $b$ values locally. This follows also by Weierstrass preparation and the discriminant of the square-free polynomial after removing vertical factors. The resulting exceptional values are countable over the fixed charts and are avoided by polarity. Hence the common root graph $t=a_1(b)=a_2(b)$ extends through $b_*$. In (2) substitute this graph and set the left side equal to zero. Restart the integral at a sufficiently late $b_1$, absorbing the initial primitive in the holomorphic remainder. This gives a linear Volterra equation of the second kind for $F(b)$ on a small disk through $b_*$, with holomorphic kernel and right-hand side. Its iterates from $b_1$ converge by the factorial estimate, proving through-extension in this case as well.

### Return to the physical wall

Through-extension at $T$ forces physical analyticity at the wall point. Indeed take $a_0\in E$ close to $\bar b_*$ and $b_0=\bar a_0$, and connect $T$ to $a_0$ through $E$ away from $-b_*$. One may arrange a common disk of active $b$ values for all sufficiently close such $a_0$ in a collar: the fixed path to a neighborhood of $\bar b_*$ and the final collar are separated from $-b_*$ since the wall point is off the axis. The same mixed equation gives a horizontal trace through $b_*$ at $a_0$. Adjust the sheet to the physical one by the entire half-sum if needed. The pair consists of the total and its conjugate, so conjugation and exchange of the coordinates yield the other trace through $\bar b_*$ at $b_0$. Their Goursat rectangle has no pole. Uniqueness puts the resulting analytic pair on the actual physical determination near $(\bar b_*,b_*)$.

A nonzero real component of the total is thus real analytic through the wall. Its first nonzero homogeneous term is a planar harmonic polynomial at this nonaxis point by the axial equation. Its zero directions are simple. In coordinates tangent and normal to the smooth wall substitute $(s,sw)$ and divide by the first nonzero degree in $s$. The analytic implicit function theorem at the tangent direction forces the actual graph to be analytic, contradicting the choice of $b_*$. This excludes the two lifts.

Finally in NRS-1 the path multiplicity is bounded by the indicator that the base physical Brownian endpoint belongs to the nonanalytic set. Thus the deterministic weight $m(x)$ in (1) can be replaced by the harmonic measure of that set from $x$ (the proof there only uses the expectation). On every level of $v$ its integral in exterior conformal angle is $2\pi-m$, by rotational symmetry of Brownian exit on the uniformizing disk. This proves (7).

The cost (7) is shared by physical and first inward histories with the same active physical exterior. It cannot charge an arrival whose opponent approaches the boundary of its own profile surface, an analytic part of the physical wall, or a determination beyond a first geometric return for which the common-input proof is unavailable.

## NRS-7. Charging from physical infinity across the first inward sheets

Here $A$ meets the axis and an actual pure strict match is assumed. The following construction dispenses with the *artificial indentation stop* of NRS-5 at the price of restricting the available product. Its main limitation is that two simultaneous inner continuations are not included.

Construct an unramified surface $X$ over the $a$ sphere as follows. Take a single copy of $E$ including its conformal point at infinity. Glue in the actual analytic open arcs of the true wall and their inward profiles from NRS-4. In $K^\circ$ take all continuations reached from these entries by paths staying there, with their full opposite profiles on the physical $b$ cover. Only the data of the unweighted two-entry germs up to the marking switch are retained; points on interior sheets are identified just for identical such profiles as germs in the two variables. Equivalently use a local $b$ chart at one fixed opposite $T$ and its full two-variable germ, modulo the marking switch. The mixed equation and the full $b$ continuation in NRS-4 give the same identification. Include a point projecting to the actual wall only in the physical entrance chart of an analytic arc. In particular do not glue a second determination returning to a wall point to the physical one merely by equality of the plane point.

The switch of unweighted profiles is $U\mapsto 2H-U$ with $H$ the entire two-entry half-sum. It is realized by a $b$ loop around the disk on the inward pieces. This follows at each entrance from an indented physical core and persists by the full opposite continuation. There are no extra identifications of different inward elements coming from proportionality in NRS-6: if locally $U_1=\lambda U_2$ with a nonzero constant, the same loop gives $2H-U_1=\lambda(2H-U_2)$, hence $\lambda=1$, since $H$ is not identically zero. In the physical exterior only one base point over each projection is used in any case. Countable charts, separation and continuation follow from the analytic-element construction as in NRS-4, now using whole profiles and a two-element switch. More explicitly, charts projecting to disks strictly inside $K$ are glued on equality of germs, a condition both open and closed on connected overlaps by the identity theorem applied to the two possible comparisons. Entrance charts are mutually consistent on a collar of their common real arcs by the physical continuation. They may be shrunk to a smooth variable-width collar, to avoid disconnected overlaps across different nonanalytic stops. Separation at an entrance is automatic as there is only one included point over that planar point. There is just one exterior sheet and no chart at infinity for the *fields* is required. These specifications give a connected Riemann surface. Write $\widehat X$ for the reflected surface for $b$, given by conjugation and exchange of the two entries. Its entrances and marks are the reflected ones by the physical symmetry.

### Scope of the Green hypothesis

Suppose that $X$ has a finite positive minimal Green function $u$ at physical infinity, normalized by the singularity $\log|a|+O(1)$. In particular **this always holds if the first inward projection is many-to-one**.

Indeed in this last case $X$ is noncompact since a compact unramified cover of the sphere has degree one. If the increasing Green functions $u_j$ on smooth relatively compact exhaustion domains diverge, normalize them by $M_j=u_j(x_0)\to\infty$ at a fixed ordinary point. On compacta off infinity normalized values are bounded by Harnack chains. For $L>0$ the energy of $\min(u_j,L)$ extended by zero off the exhaustion domain is $2\pi L$ by the Green identity. Thus the normalized functions have energies tending to zero on each compact set away from infinity by taking $L=C M_j$ there. Interior harmonic estimates and connectedness give $u_j/M_j\to1$ locally uniformly. Dividing by the maximum on the boundary of a small disk about infinity now gives, outside that disk, a lower bound tending to one for the probability of reaching the disk before leaving the exhaustion domain. Take the disk entirely in the unique physical sheet. Two distinct lifts of the same spherical Brownian path would both reach this disk almost surely, necessarily at the same time in the base clock. They cannot meet there by uniqueness of path lifting in reverse. This contradiction proves the assertion. The argument claims no such deduction for a one-to-one surface with polar missing set.

In the Green case the following transfer holds. Take the actual marked common curves over
\[
       (X_{\rm fin}\times\bar E)\ \cup\ (E\times\widehat X_{\rm fin}),
       \qquad X_{\rm fin}=X\setminus\{\infty\},
\]
where $E,\bar E$ in this product denote finite exterior coordinates. They are the physical determinations on the overlap, the first inward profiles in the first product and the reflected ones in the second. In addition, continue the regular physical inner wall germs through the real analytic entrance arcs off the axis. These seam germs make sense even though at the real point neither projection is strictly exterior. Indeed in a regular physical Schwarz graph the two sides exchange exterior and interior by reflection, so all its other nearby points lie in the indicated union. This adds local disks of the normalized curve, without requiring continuation over the full double interior product. As before normalize and identify equal marked germs, keeping components with both projections nonconstant. The addition at real analytic arcs uses precisely the physical branch with regular zero curve, hence can be made by adjoining that arc in each local Schwarz coordinate disk. Denote the resulting curve surfaces by $S$. Set
\[
          v=\widehat u(b),\qquad f=\min(u(a),v(b)),
\]
where the arguments now denote points of the two surfaces. The two Green functions have genuine physical poles.

There exists a finite initial measure $\nu\le-\Delta f$ on the real wall germs having mass strictly greater than $4\pi$. Yet all the following kinds of exits **together** cost at most $4\pi$, considering both active variables.

1. The active projected motion on $X$ ends over a point of $K^\circ$, while the opposite projection ends in a physical exterior chart.
2. The active motion ends over a nonanalytic wall point, eventually staying in the physical exterior, and the opposite one reaches any interior profile chart of $\widehat X_{\rm fin}$.
3. The same two cases with the variables interchanged.

In 1 and 2 an active end means leaving all compact sets of the active surface. In particular a positive mass is forced outside this list. This conclusion includes the *true infinity pole and the true walls* in the same cost inequality. It does not control all ends of $S$.

### Lower bound at the real walls

In the physical exterior $u$ is harmonic off its pole and smooth on analytic seam charts. On some nonempty regular analytic inner subarc the ordinary material normal derivative of $u$ is nonzero. To prove this, assume it vanished on all analytic seams. Let $X_0$ be the open part projecting into $K^\circ$. It is nonempty by NBM-1. Its relative boundary in $X$ consists just of the analytic seams. The Green function is bounded on $X_0$: bound each exhaustion Green function outside a fixed small disk of infinity by its supremum on that circle and use convergence there. Choose $L$ larger than this bound. The gradients of $h_j=\min(u_j,L)$ extended by zero are bounded in global $L^2$ by the preceding energy identity and converge weakly to the gradient of $\min(u,L)$ by local convergence and uniqueness of a weak limit. In particular $\nabla u$ is square integrable on $X_0$. Integration by parts on $X_0$ gives
\[
                        \int_{X_0}\nabla u\cdot\nabla h_j=0 .
\]
Only compactly supported Sobolev tests are involved, with smooth boundary charts wherever their support reaches a seam. The boundary term vanishes by the assumed normal condition. Weak convergence would give zero energy of $u$ on $X_0$, contrary to unique continuation to its pole. This proves the existence of the asserted subarc after deleting axis points and isolated pressure zeros.

On a compact portion of this subarc, the tie density of $-\Delta f$ is $2|\partial_n u|\,ds$ by reflection, exactly as in NRS-5. Its integral is strictly positive. The outer wall adds at least $4\pi$ since the flux in the unique exterior from the physical pole is $2\pi$. These are distinct real germ arcs. Deletion of the isolated singular points of the physical zero graphs, or axis points, loses no mass. This gives the required $\nu$.

### Terminal cost

For the base Brownian motion on $X$ the Green function tends to zero at its lifetime, almost surely. Here are details to localize this assertion. Average the Green kernel in the pole variable over a sufficiently small circle centered at infinity in its chart, using uniform angle. The resulting positive continuous superharmonic potential agrees with $u$ outside the disk by symmetry and the mean property. At the first exit from an exhaustion domain its expectation equals the value of the full potential minus that of the corresponding exhausted one at the start, by harmonic subtraction in the domain. This tends to zero by monotone convergence. Nonnegative supermartingale convergence gives a zero limit and excludes infinitely late visits to any compact set since the potential has a positive minimum there. Thus $u$ also tends to zero. These arguments can be performed with a complete conformal clock and stopping at successive relatively compact domains.

The projection on the sphere has finite Brownian clock almost surely: infinite clock would make infinitely many visits to a fixed small closed disk in the sole physical exterior by spherical recurrence. The compact set of its lifts has just been excluded. A projected path therefore has a limit, which is almost surely finite by point polarity. A Brownian path on $S$ projects after conformal time changes to initial pieces of the Brownian paths on $X,\widehat X$. Thus each projection either has an interior limit or ends on its surface, and each has a finite plane limit almost surely. The countable projection branch values are harmless.

For the first type couple over $X$. The assumed planar end in $K^\circ$ puts the active path eventually in an inward profile component. If two distinct surviving lifts have exterior opposite endpoints, their endpoints are distinct almost surely by the fiber product argument of NRS-2 and the half-sum exclusion. Apply N09 in the fixed opposite tube as in NRS-4. It continues the horizontal trace through the arriving point and hence the full profile by the mixed equation on a small active disk times the opposite cover, since $-a$ stays out of the opposite exterior there. This gives an interior chart in $X$ by maximality within $K^\circ$, a contradiction.

For the second type use NRS-6 after restarting on a final segment lying in the physical exterior. The arbitrary entrances on the opposite side cost no additional copy. Countably many deterministic clock restarts before the lifetime suffice: on the event of interest there is some such restart after which the base stays in the exterior until the nonanalytic hit, and the conditional future on that side until the hit is ordinary exterior Brownian motion. The multiplicity statement can be applied to a pair of surviving lifts at that restart. Regular common inverse germs cannot merge at a restart. Thus the common-future multiplicity over $X$ is at most one for the union of 1 and 2, whose base futures are disjoint by their terminal locations.

Finally
\[
             \int_{\{e^{-T}<u<1\}}\frac{|\nabla u|^2}{u}\,dA
                            \le 2\pi T .
\]
For each $u_j$ equality holds by the flux identity on its regular levels and the coarea formula. Fatou and interior derivative convergence prove the inequality. The NRS-1 price is therefore at most $2\pi$ on this side, and reflection proves the same on the other side. This proves the transfer.

### What the price does not cover

The continuation domain used in this proof is a union of products and regular real Schwarz seams. Its omitted portion cannot be charged as a single singular frontier. Both profile trajectories may end at once. An active profile may return to a planar wall point from inside on a nonphysical determination, or alternate near a nonanalytic point. A root in the other variable may arrive at the seam of its own inward continuation at the same time. Even two interior profile limits can meet a missing boundary of the union when a second inward continuation is required. The proof gives no classification or estimate eliminating those possibilities, and gives no inference of a contradiction from positive unclassified mass. The argument on the common active input does not apply if a continuation would require moving a pole through its history.

## NRS-8. The full product when the first inward surface is one-to-one

Continue to assume that $A$ meets the axis, with the signed physical section, complete regularity and exterior conditions used above. Now suppose the projection of the glued surface $X$ of NRS-7 is **one-to-one**. No Green hypothesis, no size, number, or regularity condition on the omitted set is made here. Identify its finite part with a planar domain $D\supset E$, and let $L=\mathbb C\setminus D\subset K$. The set $L$ is compact. The physical real symmetries give $D=-\bar D$. In detail, reflection of signed radius takes $(a,b)$ to $(-b,-a)$ and conjugation with entry exchange takes $(a,b)$ to $(\bar b,\bar a)$. Their composition gives the reflected profiles at $(-\bar a,-\bar b)$. It preserves exterior continuations, analytic crossings and the class of first inward continuations, so it preserves the projected domain. The opposite surface in $b$ has finite domain $\bar D$.

Write $c=-b$. Let $H$ be the entire unweighted half-sum on the original physical product and put
\[
          W(a,c)=\mathcal U(a,-c)-H(a,-c).
\]
This is the cosine part of the two-entry pair of actual fields, with a simultaneous sign switch. Then:

* The unweighted $W$ continues as holomorphic germs over **all** of $D\times D$, changing at most by a common sign on loops. In particular $J=W\otimes W$ is single-valued and holomorphic there. This includes $a=c$, the complex axis, and does not require assuming single-valuedness of $W$ itself.
* The actual real determination $\mathcal U=H+W$ has a single-valued real spatial Helmholtz continuation on the rotational region with signed $a$ in $D$, regular on its axis. It has the original prescribed plane and radiation on the end. No Dirichlet condition on $L$ is asserted.
* The analytic set $J=H(a,-c)\otimes H(a,-c)$ includes the real wall germs in the open domain, and off $H=0$ its branches locally mean a genuine common zero at one of the two determinations. No arbitrary linear combination of the two entries, or independently chosen signs on them, is allowed.

### Starting cross and fixed marks

By construction $W$ has local holomorphic branches with transitions in $\{1,-1\}$ on
\[
                      (D\times E)\ \cup\ (E\times D).
\]
In the first product this uses **whole** inward profiles, all opposite continuations and the marking quotient in $X$. Since the projection is one-to-one there is no selection of a planar cut for these profiles. The second product follows by reflection and conjugation; their branches agree up to the same sign on the physical overlap. At the exterior axis this uses R1860 §2, before introducing any square root weight. Each branch of $W$ solves the homogeneous axial equation since the entire half-sum also does. At the base point $P_0=(p,q)$ in $E\times E$ choose $q=-\bar p$ with $\Re p>0$ and take the actual physical germ. The scalar sign here is for the **entire two-entry germ**, even if an entry vanishes at the base point.

### Transport of the two traces

Let $\mathcal C=\{(a,c)\in D^2:a\ne c\}$. We first prove continuation along every path in $\mathcal C$ from $P_0$. Fix one such path $(a_s,c_s)$, $0\le s\le1$. Choose distinct anchors $P,Q\in E$ remote from the compact traces of the moving points and different from $p,q$. Choose disjoint smooth simple compact arcs in $E$ from $P$ to $p$ and from $Q$ to $q$. One can first join the first pair by a polygonal embedded arc avoiding the other two points, and then join the second in its complement. A path crossing an embedded polygonal arc compact inside the domain can be detoured around its endpoint inside a small tubular neighborhood. Round the arcs if needed.

Transport these two arcs continuously in $D$, keeping their initial endpoints fixed and moving their other endpoints to $a_s,c_s$, with disjoint images throughout. For clarity, there is a continuous family of diffeomorphisms of the plane, initially the identity, supported in $D$ away from the anchors and carrying the moving endpoints as prescribed. Subdivide time into finitely many pieces on each of which the two moving points stay in disjoint small disks about their starting positions for that piece, with larger disjoint disks compact in $D$ away from the anchors. Use translation by the corresponding displacement times a smooth cutoff equal to one on the smaller disk, supported in the larger one. Taking the displacements small makes the perturbation of the identity have derivative norm below one. Compose on successive pieces. This construction works for continuous paths. The two transported arcs at each time therefore have disjoint simply connected open tubes $P_s,Q_s$ compactly contained in $D$.

At $(P,Q)$ choose the determination which gives the specified germ at $(p,q)$ by the initial pair of arcs inside $E\times E$. On $P_s\times Q_s$ choose a holomorphic branch of $\sqrt{(a-c)/2}$ fixed at the anchors. Use the mixed equation for
\[
 Y=\sqrt{(a-c)/2}\,W,\qquad
 Y_{ac}=\tfrac14\big(k^2+(a-c)^{-2}\big)Y.
\]
The two initial traces at $c=Q$ and $a=P$ are the **actual continued traces of $W$**, with this weight, from the common anchor germ on the starting cross. They exist on the entire respective tubes by simple connectivity and the sign transition law on the cross. They agree at the corner. The rectangular Goursat solution exists on $P_s\times Q_s$ by the double Volterra equation. On compact families of integration paths the $n$th iterate of its integral term is bounded by the data bound times $C^n(\ell_1\ell_2)^n/(n!)^2$, where the $\ell_i$ bound the path lengths. The integrals are independent of paths inside the two simply connected tubes, so convergence and uniqueness are local uniform on the product.

At nearby times both arc pairs fit in a common pair of disjoint tubes. On any smaller common tubes containing the arcs the same anchor data and the same mixed equation give identical germs by uniqueness. Thus the germ at the varying endpoint is a continuation of the initial germ. This argument supplies the path continuation without asserting that arbitrary fixed histories avoid a moving pole.

### Loops in the configuration space

The preceding argument gives continuation along every path from $P_0$; continuation along homotopic paths with endpoints fixed gives the same germ by the monodromy theorem. The fundamental group of $\mathcal C$ at $P_0$ is generated by loops of the two types
\[
              (\alpha(s),q),\qquad (p,\gamma(s)).
\]
Here $\alpha$ is a loop in $D\setminus\{q\}$ based at $p$, and $\gamma$ is in $D\setminus\{p\}$ based at $q$. Indeed projection to the first coordinate is a locally trivial bundle with fiber a once-punctured $D$: small cutoff translations as above supply local trivializations. Any first projected loop is homotopic in $D$ to one avoiding $q$ by a polygonal perturbation. Removing its lift of the first displayed type leaves a loop projecting to a null-homotopic one. By lifting the contraction it is represented by a loop in the fiber. Equivalently one may lift a based contraction of the first coordinate by cutoff translations depending continuously on the loop parameter and successive small intervals of contraction time. At the two fixed ends the translations are the identity, so the second coordinate stays based at $q$ and always avoids the moving first coordinate. This proves generation without any finite-connectivity assumption on $D$.

For either generating type the fixed coordinate is in $E$, so the **original** germ comes back up to sign by its continuation on the starting cross. Analytic continuation is linear, so the same is true after any word of such generators. Hence $W$ has at most this common sign monodromy on $\mathcal C$, including for paths built with different remote anchors. In particular one does not obtain an arbitrary period depending on the transport of the two arcs.

### Axis and return to real space

A small meridian circle about the diagonal $a=c$ has trivial sign. At a point of the exterior diagonal this follows from R1860 §2. All such circles along the diagonal are conjugate up to orientation by a chain of diagonal charts since $D$ is connected. On each small bidisk in the coordinates $(c,a-c)$ about the diagonal one therefore has a holomorphic unweighted branch away from $a=c$. The negative Laurent coefficients in $a-c$ are holomorphic in $c$, and vanish on the exterior axis charts. By a chain of overlapping charts along the diagonal they vanish everywhere, since on connected overlaps the branches differ by at most sign. Hence $W$ itself extends in each chart and still has at most the sign monodromy, now on the whole product.

This is a statement for the unweighted field. In $(r,z)=((a-c)/2,(a+c)/(2i))$ its local equation is
\[
          W_{rr}+r^{-1} W_r+W_{zz}+k^2W=0 .
\]
Writing $W=\sum w_n(z)r^n$ gives $w_1=0$ and $(n+2)^2w_{n+2}=-(\partial_z^2+k^2)w_n$. All odd coefficients vanish. This gives real spatial analytic regularity across the axis by substituting $x_1^2+x_2^2$ for $r^2$, and the Helmholtz equation extends by continuity. The entire part $H$ has the same regularity.

The sign on the full product is a character of $\pi_1(D,p)\times\pi_1(D,q)$. At the chosen physical base point conjugation and exchange of entries with $(a,c)\mapsto(-\bar c,-\bar a)$ give the same physical two-entry germ, including for the half-sum. Continuing this identity along a loop in the first coordinate shows that the sign of $\alpha$ there equals the sign of $-\bar\alpha$ in the second. Every real loop has $c=-\bar a$ and thus has sign $+1$. The resulting determination is single-valued on the real signed section. It respects the reflection of signed radius since this identity holds initially on the physical exterior and both sides are single-valued real analytic on the connected domain $D$. This proves the assertion for the actual three-dimensional rotational region. In particular this passage does not implicitly assume a complex phase or an axis regularity condition at a missing point.

Finally equality of the two rank-one symmetric tensors means $W=\pm H$ with the **same** sign for both entries whenever $H\ne0$, by taking a nonzero coordinate of $H$. When $H=0$ it means $W=0$. The actual outer zero curve is therefore carried by a closed analytic set in the full product. This argument alone does not prohibit a curve ending with one variable at a polar missing point and the other at infinity.

### Checks on use

One-to-one projection was used to move two disjoint arcs in a common planar domain. With several sheets a planar isotopy need not lift along the entire histories, and disjoint arcs on an abstract surface need not have disjoint projections. In that situation the argument does not restore a full product. The full product result is a continuation theorem. It also makes sense for mixed incidences with the corresponding entire part and cannot on its own be a pure double-wall contradiction.

## NRS-9. A polar single-valued missing set reduces to one axial point

In NRS-8 suppose in addition that $L$ is polar, meaning that its logarithmic capacity is zero. Then
\[
                                  L=\{i h\}
\]
for some real $h$. This is a statement about an available continuation of the **actual scattered field**. It need not have a finite-order singularity there.

### Preliminaries on the marks

For a physical base $(p,-p)$ in $(a,c)$ with $p$ large real positive, a large counterclockwise $a$ circle enclosing $K$ in $E$ at fixed $c$ has sign $-1$ on $W$ by R1860 §2 (one may take radius strictly less than $p$ and a short outer connector). The germ of $W$ is nonzero. Otherwise the scattered field would agree in the end with an entire solution, since $H$ and the plane are entire. An entire outgoing solution vanishes and the plane cannot satisfy the actual Dirichlet wall. Thus this sign is nontrivial and $L$ cannot be empty.

Both rectangular projections of a polar compactum have zero line measure. For example if its horizontal projection had positive length, lift normalized Lebesgue measure of the projection to the points of minimum vertical height in each fiber. This selection is Borel by compactness. The positive logarithmic energy of the lift is bounded by that of the line measure since distances only increase on lifting, and the latter energy is finite by integration of $\log^+(1/|s|)$. This contradicts zero capacity. In particular one can cover $L$ by interiors of finitely many mutually disjoint closed rectangles of arbitrarily small diameter, symmetric as a collection under $a\mapsto-\bar a$. Use a symmetric fine grid with all grid lines missing $L$, with a central column about the axis, then shrink its finitely many relevant rectangles a little. We retain only rectangles meeting $L$.

### Separating two source groups

Suppose $L$ contained two different orbits of the signed reflection. Take rectangles small enough to place these orbits in different orbits of rectangles. Split the rectangles into a first reflection orbit and the remaining collection. Both collections meet $L$. Surround the first collection by a smooth simple closed curve $\gamma$ enclosing it and excluding every other rectangle. For two rectangles in the first collection one can join them by a simple arc avoiding the others and use the rounded boundary of their union with a thin connecting strip. Everything can be done within a large disk, and $\gamma$ itself need not be symmetric.

On the real rotational region supplied by NRS-8 take the actual scattered field $s=U-p_{\rm inc}$. Multiply it by a smooth rotational cutoff which is zero near $L$ and one outside the interiors of the rectangles, and extend by zero over $L$. For example construct an even signed cutoff by smooth bumps inside the rectangles, chosen constant near the compact parts of $L$ and with even reflection in the central column. Even smooth radial cutoffs give smooth spatial cutoffs, or one can take the central bumps as smooth functions of squared radius directly. The Helmholtz defect of this extension is smooth, compactly supported and a sum of two rotational densities supported in the respective groups. By outgoing uniqueness the cut-off scattered field is their sum of outgoing potentials $s_1+s_2$. At the exterior germ write the respective **unweighted cosine parts** as $W_1,W_2$, using both the potential and its conjugate. Their sum is exactly the original $W$: the difference of the two source representations is the compactly supported difference of the smooth extensions of $s$. Its defect has zero convolution with the free entire sine kernel by integration by parts. Thus the entire half-sum has not changed in this operation.

Choose radii so the rectangles and $\gamma$ lie strictly in $|a|<R<p$, $p$ as above sufficiently large. At fixed $c=-p$ connect $a=p$ to $\gamma$ on its outside, avoiding all rectangles and avoiding $c$, and run $\gamma$ once then return. Choose the connector to start radially to radius $R$ and then remain in that disk away from the inside of $\gamma$. In particular it may be chosen simple until the terminal contact. The entire loop lies in $D$.

For a particular meridian source $y=u+ih'$ with $u>0$, the two singular $a$ coordinates of the angular formula are $y$ and $-\bar y$, and the further forbidden value $c=-p$ is outside the disk. The other coordinate is fixed far from the sources. If the source is in the first group, **both** marked points are inside $\gamma$. For this individual source the based loop just constructed is homotopic to the large radius-$R$ circle with its radial connector: in the annulus between $\gamma$ and that circle the inner boundary with any outside connector represents the outer boundary generator. No restriction involving the other sources is needed for this individual homotopy. The large circle flips precisely the sign of the unweighted cosine integral. For a direct check, on that large circle the two marked points can be moved continuously to one axial point by reducing $u$ to zero, staying inside the disk and keeping $c$ outside. As in R1860 §2, on the compact target path the real angular contour works for small $u$, and there the square root flips. The homotopy class comparison is locally constant as $u$ increases back, since the two angular roots never collide on the path and the comparison at the real base uses the original real contour. At an axial source the square-root assertion is immediate. For a source in the second group neither marked point lies inside $\gamma$, so the based loop contracts relative to this source and the cosine integral is unchanged.

This comparison uses the outside connector for the enclosed pair. Merely specifying two winding numbers on a path allowed to thread between marked points would not justify the conclusion. The actual loop avoids all source projections and the diagonal. The finite-chart contour continuation in R1860 §2 therefore allows integration over the compact sources, also near $u=0$. It gives the terminal germ
\[
                               -W_1+W_2 .
\]
On the other hand NRS-8 says the same germ is $\pm(W_1+W_2)$. Hence one whole $W_j$ vanishes. Then $s_j$ agrees in the exterior with the entire sine part of that potential. The latter must vanish by whole-space outgoing uniqueness. Thus $p_{\rm inc}+s_{3-j}$ represents the physical total in the end without group $j$.

### A removed group cannot contain missing points

The complement of the remaining rectangles in the plane is connected. Removing in addition the polar $L$ does not destroy path connectivity there. For example cover a polygonal connecting route by finitely many overlapping open boxes within that complement and join intermediate points by horizontal and vertical segments on lines missing $L$, available densely by the projection observation above. The initial and final points off $L$ are joined to that grid in small disks missing $L$. Hence by real analytic continuation the total in NRS-8 agrees with the remaining potential plus the plane wherever the signed coordinate is off $L$ and outside the remaining rectangles. In particular it has regular real continuation around the omitted points of the removed group. At a true wall point this implies a real analytic wall patch by the harmonic leading-term argument, including the zonal argument at a pole in N99. Such a patch belongs to the entrance surface: a small smooth signed indentation at it, rotationally regular at a pole, gives the original exterior continuation on a smaller disk core, so R1860 gives the full opposite profile. This excludes missing wall points of the removed group.

For a point of this group strictly inside $K$ take a small disk in $K^\circ$ avoiding all remaining rectangles and a point of $D$ in it. Keep the other coordinate fixed near $c=-p$ and join the base exterior point to this nearby point in $D$ outside the remaining rectangles as above, avoiding $c$. Along this path the remaining angular formula continues by the ordinary contour transport for each source. It agrees with the continued physical germ, and its cosine half-sum is the same, since the removed potential and its sine part both vanish in the end. Inside the small disk the formula continues also to the proposed missing point, on a chart at the fixed opposite coordinate. By one-to-one projection the starting profile in the small disk is the one of $X$, up to the allowed sign. In $K^\circ$ the mixed equation has no pole over the opposite physical exterior, so this trace continuation supplies the full profile by NRS-4. Concatenate with the first inward history already reaching the nearby point, staying inside $K^\circ$ for this last disk. Maximality in the construction of $X$ includes the missing point after all. This contradiction excludes two distinct reflection orbits of $L$.

### The residual orbit is axial

If $L$ were a single pair off the axis, the signs of the two single-puncture loops in the first coordinate would be equal. Indeed the signed reflection combined with conjugation and exchange of entries preserves the physical cosine germ and takes the two punctures into one another. It reverses orientation, immaterial for signs. Changing the base point within the exterior has no effect on the character, which is abelian. A large circle has sign equal to their product, hence $+1$, contradicting the initial sign $-1$. This proves the claim.

This argument uses a finite partition of **regions**, not a truncation of a continuous source to point multipoles. It yields no estimate on the number or order of multipoles at the single remaining point. In particular the singularity of an exterior solution that happens to extend about an axis point can be essential in a complex variable.

## NRS-10. Failure and scope record

The attempt was to force two complete real wall charges into a single pair of singular terminal budgets by using the actual continuation surface. The NRS-7 argument achieves the initial and terminal comparison for specified kinds of exits in the Green case; NRS-8 restores the full product if the projection is one-to-one. The following attempts to finish the comparison fail.

* The ordinary bound in NRS-2 prices singular endpoints, and NRS-5 necessarily creates through-extendible endpoints by its choice of core. Even the abstract disjoint curves $ab=e^{L_j}$ for distinct positive $L_j$ over $|a|,|b|>1$ have real ovals and $4\pi$ of mass per oval for $\min(\log|a|,\log|b|)$. Both ordinary cuts are locally extendible with no singular terminal cost. This simpler example and N68, which also permits sparse ordinary contacts, are not Helmholtz examples.
* On a genuinely many-to-one first inward $X$ the configuration homotopy in NRS-8 does not lift automatically. An opposite profile arc can meet the reflected projection of an active history from a different lift. Avoiding an actual endpoint collision is insufficient. Even the elementary integral $\int F(s)/(s+t)\,ds$ can acquire a term $2\pi i F(-t)$ after a winding, so the regular remainders required in NRS-3 are substantive. NRS-7 leaves positive unclassified mass and cannot say that an actual exterior determination is reached after a return.
* In the one-to-one case a nonpolar complement can still present simultaneous frontier contacts. If the complement is polar, NRS-9 gives one point but no uniform expansion order there. A large-coordinate estimate on compact opposite subsets cannot price motion with the opposite variable approaching a missing point. The sphere illustrates the geometry through its Schwarz graph $ab=R^2$ centered at zero. This is a real single-wall test only. No second sphere, equal data, or finite-order expansion follows.
* The first inward surface used here concerns the axis-meeting signed disk. The two separated signed disks of a toroidal obstacle require more general marks. No assertion here identifies those marks by a scalar sign. None of the arguments yields uniqueness for the original general pair.
* Pure incidence enters the ordinary root comparisons through the two actual entries and the NAG-04 entire-pair obstruction, not just the number of ovals. NRS-8 and the sign/source part of NRS-9 are continuation results and do not use a plane-only contradiction. Adding a genuine entire incident correction changes the half-sum, and retaining the physical fields in R998 therefore cannot be bypassed by an assertion about two analytic walls alone.

Status for the original question: **INCOMPLETE — OPEN**. No independent verification has been requested for these exploratory results.
