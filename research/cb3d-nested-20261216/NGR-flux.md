# N-GR. Interior first-crossing flux and exact lifetime deficits

This note uses the actual Green first-inward surface of N129, with the pole $o$, $-\Delta g=2\pi\delta_o$, meridian projection $\pi$, and the finite projected spherical clock of N165. Write $E$ also for the unique physical exterior lift, $I=\pi^{-1}(K^\circ)$ for the open first inward material, and $J$ for the union of true entrance arcs. Thus away from the pole the surface is partitioned into $E,I,J$. This is the axis-meeting case of the physical profile surface. No change of surface to identify nonphysical returns is made.

Let $\tau$ be the projected lifetime of Brownian motion started at $o$. Define
\[
 p_I=\Pr_o\{X_t\in I\text{ for every sufficiently late }t<\tau\},
 \qquad p_E=1-p_I .
\]
Almost surely the event of probability $p_E$ is that there are **visits to the open exterior arbitrarily close to death**. Indeed an interior point on a genuine entrance chart is regular on both sides of a smooth curve. At the first hit of an entrance arc after a rational restart the projected motion takes values on both sides immediately, almost surely, by the ordinary Brownian sign oscillation in the signed distance (the drift is bounded locally and the quadratic variation is ordinary time in flat clock). Countably many charts and restarts suffice. Thus a path eventually avoiding $E$ also eventually avoids the entrance arcs. There is no assertion that the projected path must eventually stay on one side of a nonanalytic rim point.

## NGR-1. The accessible first entrance pays at least the inward terminal probability

Let $\alpha$ be the flux of the descending Green trajectories from the pole which ever enter $I$, as in NOL-1. Then
\[
                   \alpha\ \ge\ 2\pi p_I .                           \tag{1}
\]
In particular the supremum of the genuine physical initial charges in N129, taken over finite regular arc selections as in N125, satisfies
\[
             \sup_\nu \nu(S)\ \ge\ 4\pi+2\alpha\ \ge\ 8\pi-4\pi p_E. \tag{2}
\]
In the completely analytic case $p_I=1$ would follow if every late visit to $E$ forced a compact visit. This does hold for a completely analytic rim: the entire physical closed exterior together with the pole is a compact subset of $X$ by the true entrance collars. Brownian motion with its minimal Green function tends out of compact sets almost surely. Hence $p_E=0$ in that case and (2) gives $8\pi$.

To prove (1), for regular $s>0$ put
\[
                 F_I(s)=\int_{\{g=s\}\cap I}|\nabla g|\,d\ell .
\]
With any consistent conformal metric, $F_I(s)\le\alpha$. Almost every point of this level in transverse flux reaches the pole chart on ascent. In detail take a countable cover by compact regular level arcs. For an arc at level $s$, the compactly supported approximate units of NMX-4 obtained from $\min(g,s/2)$ have energy tending to zero on $\{g>s/2\}$ and values tending uniformly to one on the arc. The integral of their variation on the ascending lines between $s$ and a fixed high pole level $T$ is bounded by
\[
  \|\nabla \psi_j\|_{L^2(g>s/2)}\,
                 \|\nabla g\|_{L^2(s<g<T)}\longrightarrow0.
\]
This uses disjoint ordinary flow coordinates, as in NMX-4. Ascents escaping all compacts below $T$ require variation approaching at least one. Ascents ending at critical points are a countable null family by the harmonic power charts. The pole level can be taken above all the material by the same Green comparison as there. Reversing the remaining lines maps the level arcs injectively up to null sets into the pole flux of lines ever reaching $I$. A line crosses the **level** only once even when it crosses the wall repeatedly. Conjugate Green coordinates preserve this flux. This proves the upper bound for $F_I$, with no assertion that the last and first visits in the material agree.

For the converse comparison needed in (1) use the scalar Green martingale on $X$. On paths eventually in $I$, the clock estimate of NRS-1 gives
\[
 \liminf_{T\to\infty}\frac1{2T}
       \int_0^\tau {\bf1}_{I}(X_t)
          {\bf1}_{e^{-T}<g(X_t)<1}\frac{d[g]_t}{g(X_t)^2}\ \ge\ 1 .
\]
This uses $g\to0$ at death and the time change of $-\log g$ with drift half its quadratic variation, starting after a positive time clear of the pole. The finite initial part does not enter the lower bound. Occupation from a unit mass at $o$ has density $g/\pi$ relative to area for generator $\Delta/2$. Fatou and coarea therefore give
\[
  p_I \le \liminf_{T\to\infty}\frac1{2\pi T}
               \int_0^T F_I(e^{-s})\,ds \le \alpha/(2\pi).
\]
No limiting trace of $\partial_n g$ on the nonanalytic rim is required. The lower charge calibration in (2) uses only first physical crossings on ascent-accessible real germs, exactly as NOL-1 and N129 §5. In particular no pressure source is inserted on a hidden returning determination.

## NGR-2. Subtract the largest price within each exact lifetime

Keep the hypotheses of N165, in particular the tail assumptions (1) and (2) there or their stated grouped versions. For a common spherical future from a projected point $b$, partition all lifts $x\in\pi^{-1}(b)$ according to the **exact** common-clock lifetime $\tau_x$. For each nonempty such class of finite lifetime $t$, let
\[
                M_t=\sup_{\tau_x=t} g(x),\qquad
                S_t=\sum_{\tau_x=t}g(x).
\]
The classes are countable. These quantities and sums over the classes can be computed by enumerating a countable atlas of inverse elements, using first occurrences of equal lifetimes. Infinite sums are interpreted by monotone exhaustion. Then in the notation of (4) of N165 one can use
\[
 \sum_{\mathrm{accepted}\ z:\tau_z<h}v(z)
       \ \le\ 2\sum_{x:\tau_x<h}g(x)-
                               \sum_{t<h} M_t .                       \tag{3}
\]
Indeed every eligible label for a given $z$ has the same lifetime, so the layer-cake proof of N165 applies **separately** at each exact value. In particular an arbitrarily large collection of labels dying earlier cannot absorb the subtraction for a later one. The same proof with threshold $v/(1+\epsilon)$ applies to the eventual estimates of N167; take $\epsilon\downarrow0$ after the time-window estimate.

Let
\[
              D(h)=\frac2h\int \mathbb E_b\sum_{t<h}M_t\,dA(b).
\]
The spherical metric is used identically on both sides. Then
\[
                           \liminf_{h\downarrow0}D(h)\ge2\pi p_E .    \tag{4}
\]
In fact if a lift $x$ visits $E$ before dying, it is alone in its exact lifetime class. A second lift still alive at that visit would have to coincide there by the uniqueness of the physical exterior lift, and hence have the same start by path reversal. The sum in (3) that is subtracted is thus at least the sum of $g(x)$ over such lifts of lifetime less than $h$. The pole occupation calculation of N165 §(5) identifies the corresponding normalized integral with $2\pi$ times the expected fraction of the last window of length $h$ for which the remaining path has a visit to $E$ before death. On paths of probability $p_E$ that fraction tends to one, including the paths which visit both sides arbitrarily late. On paths of probability $p_I$ it tends to zero. This proves (4). In particular replacing $p_E$ by just the probability of a final exterior interval could lose part of the discount.

Equivalently when $0<S_{\tau_x}<\infty$ assign to each lift $x$ the weight $M_{\tau_x}/S_{\tau_x}$. This assignment is a function of the remaining projected future and the current projected point. The same pole occupation identity gives the exact formula
\[
    D(h)=\frac{2\pi}{h}\mathbb E_o
        \int_{(\tau-h)_+}^{\tau}
                 \frac{M_{\tau-t}}{S_{\tau-t}}\,dt,                  \tag{5}
\]
where on the right the lift classes are formed at the current point from the remaining projected path. Null exceptional sums or zero classes are immaterial by the occupation estimate of N165. The stopped process can be continued in projection by ordinary Brownian motion, though exact equality of a competing lifetime with $\tau-t$ only needs the path up to this death.

Under the tail conditions of N165 covering the entire source mass by the union of the two sides, their two upper bounds are therefore at most $8\pi-4\pi p_E$. The lower bound (2) meets this number. **Strictness anywhere** in the two inequalities or in an additional inward subtraction in (5) would give a contradiction. If the events for the two sides overlap on positive source mass, their union bound also gains that overlap. These are conditional comparison statements. The full tail hypotheses are not asserted here.

## NGR-3. Consequences of exact saturation in the ungrouped price argument

Here is a conditional alternative which avoids assuming a finite bound on the number of terminal lifts. It applies to the **ungrouped** rank hypothesis, or to a version which also allows the additional measures below. It does not simply replace the grouped reverse estimate of N125 by an assertion for arbitrary added sources.

Let $\nu_0$ be the full increasing-limit source of the first transverse $B$ crossings and first true entrance crossings used in NOL-1. Restrict to the connected components of the marked normalization $S$ carrying these sources. They have the unchanged N129 parameters and the physical projected charge is assigned at most once over each signed wall point. We have
\[
 |\nu_0|=4\pi+2\alpha,\qquad
 \nu_0\le -\Delta\lambda,\qquad
 \nu_0\le -\Delta m,\qquad
 m=\min(g(x),g(y)).
\]
Pass to the limit from a countable exhaustion by compact regular arcs; tangent, pressure-singular and critical points have zero transverse flux. Here $x,y$ are the two odd lifts. The first-crossing class is the physical one of N129. Denote the minimal potential of $\nu_0$ by $v$.

Assume the two-sided coverage by accepted tails and the **individual** rank and survival hypotheses of N165, with the comparison of each accepted state made with $\lambda$ instead of $v$ asymptotically as in N167. Assume the ungrouped common-future assumption holds for the participating states at almost every projected starting point. Under these assumptions, either there is already a strict contradiction in NGR-1–2, or
\[
    \alpha=2\pi p_I,\qquad -\Delta\lambda=\nu_0,\qquad
              v=\lambda=m \quad\text{on these components}.           \tag{6}
\]

First, any compact positive residual of $-\Delta\lambda-\nu_0$ on these components can be added to the initial measure. Its total potential with $\nu_0$ is still bounded by $\lambda$ by exhaustion. The property that eventually the path is accepted on at least one side is a terminal event, unchanged by deleting a proper initial segment. Its probability is harmonic on each component by the Brownian mean value property (use an ordinary nonsingular conformal clock). Probability one from the charged paths gives probability one everywhere on each charged component by the maximum principle. Thus the same two upper bounds with the same subtractions apply. If desired use an asymptotic $1+\epsilon$ factor throughout, as in NGR-2. The added measure can avoid the discrete critical values: the uniformly bounded nonnegative price $\lambda\le g(T)$ has atomless Riesz measure by local logarithmic comparison. This contradicts (2)–(4) if the residual is nonzero. Consequently $-\Delta\lambda=\nu_0$, and $\lambda-v$ is bounded, nonnegative and harmonic. The limit $\lambda\to0$ along Brownian paths in N129 and bounded convergence show that this harmonic difference is zero. This also gives continuity of $\lambda$. Alternatively the source is bounded on compact charts by the Riesz measure of the minimum of two harmonic functions, locally supported on a finite set of analytic arcs with bounded density, whose logarithmic potential is continuous.

To see the last equality in (6), let $F=g(x)-g(y)$. It is a nonconstant harmonic function on each charged component by the calibrated transversal. The regular source germs belong to its zero set, and have neighborhoods with $\lambda=m$. On each component of the complement of the support of $\nu_0$, the function $\lambda$ is harmonic. Each such component contains an open set adjacent to a regular source germ: its nonempty boundary lies on the analytic zero set of $F$, and cannot consist only of the discrete critical points of $F$, since deleting a closed discrete subset from the connected surface does not disconnect it. At a regular boundary point of the support use a coordinate rectangle cut by $F=0$. At least one open half is in the component under consideration, and the rectangle contains regular charged arcs by the definition of support. This gives the required open set. Hence by harmonic uniqueness $\lambda$ is identically one of $g(x),g(y)$ on the component. Since $\lambda\le m$, that function must be the smaller one throughout. The equality extends to the support by continuity, proving (6).

One consequence is that every tie of the two odd heights has to be in the real charged support. Indeed the Riesz measure of $m$ on a regular zero arc is $|\nabla F|$ times arclength and such arcs accumulate at every isolated critical zero. Thus every tie lies over an actual real wall pair and has $c=-\bar a$. Even angular histories cannot make another uncharged tie in this equality case.

## NGR-4. Saturation forces a two-sheet bound for the active projection over the inner disk

Assume (6). On a charged component call the $a$ side active where $g(x)<g(y)$ with the labels of NGR-3; exchange $a,c$ on the other side. Away from the projected analytic walls, critical values and the excluded fixed points, the number of distinct active points of $S$ over an ordinary fixed lift $x$ is bounded as follows, for either projection:
\[
 \begin{array}{c|c}
   \text{location of }x&\text{number of active points}\\ \hline
   \text{over the open material }K^\circ& 2\\
   \text{in the physical exterior between }A\text{ and }B&1\\
   \text{in the physical exterior outside }B&0 .
 \end{array}                                                        \tag{7}
\]
These are upper bounds, counted over all the charged components together. They are counts on the **odd lift**, not counts on the projected plane forgetting that lift.

To justify the use of regular tie arcs, take a regular physical wall interval on which the normal derivative of $g$ is nonzero and the physical pressure is nonzero. At any tie over that interval where the inverse germ is regular in the first projection, its entire local projected arc is real by (6), thus the inverse branch over the arc is the physical Schwarz graph. Its tie density in this clock is $2|\partial_n g|$ by reflection. There is at most one such tie germ over a given regular point: two distinct ones would project onto a common interval with both positive densities, contrary to the single assignment in $\nu_0=-\Delta m$. Moreover around a designated regular charged point there is a fixed local inverse chart in which the entire nearby wall arc supplies the unique ties for regular values. One may choose the inner crossing in each participating entrance component on an open interval with either such a chart or no ties at all. Indeed if there is a regular transverse tie it gives that chart. If none, tie hits over pressure zeros, critical inverse values or isolated tangent zeros of an analytic entrance can be avoided by Brownian polarity. In the case of an identically tangent open interval there is no transverse tie there. The same remarks hold on the analytic outer wall, which is a real zero of a field extending from the inner obstacle. The nonanalytic entrance endpoints are not used for crossings.

Take a finite family of distinct active lifts over the specified $x$. In the open material choose a compact initial path in its inward component to an actual entrance, crossing the true wall in a selected regular interval, and then a path in the physical annulus to $B$. In the second row of (7) start in the annulus. Continue through a regular $B$ interval and then outside $B$ to a high pole chart point with $g>g(T)$. In the third row the entire path stays outside $B$. The paths exist by the true connected entrance construction and the signed Jordan geometry for axis-meeting bodies. The chosen intervals can be approached from either adjacent side in one small disk. The path may avoid the fixed anchor and pole themselves. Choose a thin open path tube and a time subdivision so that a motion tracking the path can meet each indicated wall only in a single time block inside the indicated chart, although it may recross the wall many times within that block. All the motions in the tube have $g(x)$ bounded below by a common positive constant and end strictly above $g(T)$.

Use the common projected Brownian motion from $x$ and its unique lift to $X$ tracking that tube. This event has positive probability by the Brownian support property in finitely many projecting charts, and critical values are avoided almost surely. Until an active lift on $S$ hits its first tie, $\lambda=g(x)$ along it. It cannot die before that hit during this event, since N129 gives $\lambda\to0$ on every dying lifted Brownian path almost surely. It must actually hit a tie by the end of the event since $\lambda\le g(T)$. At most one of the initial lifts can make its first tie hit in any one chart block. Indeed from its first hit the entire inverse path through this block is given by the fixed local inverse chart, including in reverse to the beginning of the block. If two initial lifts make such hits at different times, reversing to the beginning of the block identifies their inverse lifts, then reversing the preceding path identifies the initial points. This uses no assumption of only a single Brownian wall crossing. Counting the blocks proves (7).

An extra consequence is obtained if a component of the inward surface has an open genuine entrance interval with no ties. Then the first row bound for that component drops to one by using that interval in the path test. This statement is about the active projection, and does not use any a priori choice of label at a different future. The bounds still allow two active inverse germs over one ordinary inward lift in the general case.


## NGR-5. Full analytic entrance: exact saturation on every sufficiently low level

Still under (6), suppose the true inner rim is completely analytic. Then the following **exact** conclusion holds, not just a statement in the asymptotic clock: for almost every inward lift with $g$ sufficiently small there are two different active points for each of the two projections. Moreover the count is two at almost every ordinary lift throughout the inward surface.

Here are the details. All the genuine closed exterior and the entire genuine wall of $A$ are compact in $X$ after adding $o$. The Green function is bounded from below by a positive constant there. Choose $\delta>0$ strictly below this lower bound. By (1) and the full analytic assumption $|\nu_0|=8\pi$, and the source is supported at $v>\delta$ by the calibration and continuity. For $0<t<\delta$,
\[
                  \int_{\{v<t\}} |\nabla v|^2\,dA
                         =\int_S\min(v,t)\,d\nu_0=8\pi t .           \tag{8}
\]
To verify the energy identity one may exhaust the surface by smooth relatively compact domains, using Dirichlet potentials of increasing compact source restrictions. Their energies equal their integrals against the restricted measures by integration by parts, justified on compact charts by smoothing the real arcs or the local weak equation with bounded arc density. These energies converge to $\int v\,d\nu_0$ by monotone convergence. The gradients are Cauchy in $L^2$: the scalar product of a later and an earlier gradient equals the integral of the earlier potential against the later restriction, at least the earlier energy. The limit is $\nabla v$. Testing the finite equations with the truncation at $t$ and passing to the limit gives (8). Indeed the truncated gradients converge in $L^2$ by convergence of gradients and pointwise convergence of values away from the level; the gradient of $v$ vanishes almost everywhere on a constant level. These arguments can also be made on the countable union by taking finite subunions in the exhaustion.

Off the ties, $v=m$ is exactly the Green function of the active projection. Let $k_a(x),k_c(x)$ be the active counts, using the same $X$ for both, identifying by the reflection convention if necessary. Conformal area change and (7) give
\[
 \begin{split}
     8\pi t &=
       \int_{\{g<t\}} (k_a+k_c)|\nabla g|^2\,dA\\
           &\le 4\int_{\{g<t\}}|\nabla g|^2\,dA\ \le\ 8\pi t .
 \end{split}                                                         \tag{9}
\]
The last inequality is the truncated Green energy bound by exhaustion. All the points in $\{g<t\}$ are inward. The two counts must therefore each be two almost everywhere there, since the critical points of the Green function are isolated.

For the extension of this count, the inward surface over the disk is connected: its whole true rim collar is connected, and every other inward point joins that collar by definition. Starting on any two active inverse germs over an ordinary point found in (9), run the common projected Brownian motion within this component. Almost surely neither lift can die before the first exit of the base path from it, by the argument of (7) and compact containment on each earlier interval. Neither encounters a tie in the inward open disk. They cannot merge before that exit by reverse uniqueness. Thus at almost every point in the inward component the count is at least two. To see the last assertion without assuming a global covering, the Brownian occupation of any positive-area subset in this connected open surface is strictly positive from the given start, by the positive Dirichlet Green kernel on a connected compact exhaustion neighborhood containing the start and a positive-area part of the subset. This would contradict almost sure continuation of the two lifts if the count were smaller on a positive-area set.

In particular, under all the preceding hypotheses there can be no open genuine entrance interval on this full analytic wall with no transverse ties: the final observation of NGR-4 would force a smaller count. This rigidity concerns the geometric count of active odd projections. It does not reduce the number of distinct even profile inputs contributing to either of the two actual germs.

## What is not established

Formula (5) gives a strict inward gain if a positive-probability set of inward terminal paths eventually has a uniformly bounded number of lifts of *exactly the same remaining lifetime*, or more generally a positive lower bound for their largest weight relative to their sum. For the former assertion a bound depending on the path is sufficient, by countable selection. The same holds after averaging a positive fraction of each final window. A countable fiber at each fixed time does not establish this: the normalized largest weight can tend to zero as the remaining time tends to zero. Finiteness of a particular transported list in N167 is also insufficient to bound the size of the full synchronous lifetime class in (5).

The use of a residual extra source in NGR-3 has not been justified for arbitrary groups of repeated analytic germs assigned to even labels. Even under the ungrouped hypotheses, (9) is consistent at this stage with two active roots over an inward lift using distinct additional singular inputs. There is no proof that the two roots have only that one input, nor that every terminal is covered by N163. These are restrictions of the argument. The Green comparison by itself is not a pure-only test, and cannot be applied to infer a contradiction for a genuine mixed example.
