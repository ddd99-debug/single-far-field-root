# Finite pressure rows and cumulative payment on moving genuine rooms

## FC1. Low-order setting

Use the circular right-angle model with the signed wall in OP1. Fix the actual envelope $O$, with connected analytic open $\Sigma$. Assume the positive graph has (OP.1) around the circle with a common margin; for convenience assume $H=O(|z|^3)$ in that holomorphic region. Use arclength $y$ centered at a marked point as in OP. The measurements, Taylor polynomials and costs at that point always use the same coordinates. The incoming plane, the exterior $Z$ and its pressure $g$ are fixed.

Use the safe closed graph ball of HR1 for the buried motion, with a common $C^8$ bound on the complete physical walls in those charts. In particular the identifications are precompact in $C^1$ with embedded limits, and fixed on the positive face, with uniform chart sizes up to the right angle. The fields and walls at each finite measurement are smooth as specified next. The higher norms need not be uniform. Use one fixed impedance as in (1).

Given $J\ge2$, suppose a member admits two real Dirichlet solutions in its **whole** room at one such that
* both exterior and both room fields are $C^{2^J+2}$ in the closed quadrant charts near the marked point;
* the two actual conormal discrepancies have all mixed derivatives zero at that point through total order $2^J$.

An individual neighborhood of such regularity need not have a uniform radius; away from it the fields always solve the weak finite-energy Dirichlet problems. In applying OP's Taylor-polynomial estimate if closed-annulus smoothness near other rim points is unavailable, we use the $H^2$ extension argument below. There is no bound on the size of the two modes, no isolation assumption, and no postulated quantitative cost for recovering them. Set
$$
       S_J=\sum_{j=2}^J \frac1{jB_{2^j}}
$$
for this member. Terms with infinite denominator are zero. If some bound is infinite use the previous finite prefix. In particular $S_J$ can be zero.

**Theorem FC.** For $S_J$ sufficiently large the mode norms in $L^2(Q)$ are bounded by a common constant. On each fixed compact subface of $\Sigma$ the conormal errors have supremum at most $C e^{-c S_J}$. On the entire face they yield
$$
              \sqrt{\Phi}\le C(1+S_J)^{-a},\qquad a>0 .          \tag{FC.1}
$$
If the two measurement hypotheses are imposed at every rim point, with $B_N$ the supremum over centers at each order, then
$$
                        \sqrt{\Phi}\le C e^{-c S_J}.              \tag{FC.2}
$$
Both estimates for $\sqrt\Phi$ extend to bounded $S_J$ by increasing $C$. Constants depend on the fixed geometry and stipulated priors but not the higher norms, spectral gaps, $J$, or choices of modes. No independently imposed bound on any derivatives of the fields is needed.

In particular if such actual finite experiments are obtained with $S_{J_j}\ge c j$ in the whole-rim case, or $S_{J_j}\ge \exp(c j)$ in the one-point case, and with HR's spatial resolution hypothesis (HR.3) in the fixed graph norm, the wall increments are summable in every fixed smooth order. The legal limit is a true counterexample to full three-dimensional CB. Even $S_J\to\infty$ without the resolution hypothesis would force a $C^{1,1}$ completion in the closure. In a safe family excluding such a completion, the best **finite** $B_{2^J}$ for the measurements must grow at least as $c\log J$ for large $J$, including for the one-point test. These are conditional implications.

## FC2. Uniform field estimates

Write
$$
       L_*=1+\|v_1\|_{L^2(Q)}+\|v_2\|_{L^2(Q)}
$$
for the two real modes. Temporarily divide **all** four fields and pressure errors by $L_*$. The room fields now have uniformly bounded energy, by the Dirichlet equation. The exterior energy in fixed bounded truncations is bounded since it is fixed. Constants until unnormalization refer to these bounds.

For completeness the local $H^2$ regularity used for the real-field cutoffs in OP follows on each smooth right-angle chart from elementary reflection. In local coordinates given by the two smooth signed distances and nearest seam arclength, the second-order weak gradient matrix is identity on the seam. To make its mixed normal terms zero on both coordinate planes $x_i=0$, $i=1,2$, add to each other coordinate $x_k$ on a collar of the $i$th side the correction
$$
  -x_i \zeta(x_i/x_{3-i})\frac{A_{ik}(x|_{x_i=0})}
                                      {A_{ii}(x|_{x_i=0})}
$$
where $A$ is the gradient matrix, and $\zeta$ is one near zero and supported at ratios less than $1/3$ in absolute value. The two collars do not overlap. The quotient is $O(x_{3-i})$ with bounded first two derivatives. The corrections extend $C^{1,1}$ to the edge with zero differential there and uniformly bounded second derivatives, by differentiating on the two collars. The near-identity transformation preserves each side and eliminates each indicated mixed term by its differential on the plane. Reflect the solution oddly in both planes, the matrix by coordinate reflections acting on its indices and the mass evenly. The result is a Lipschitz elliptic gradient coefficient, and the weak equation across the planes follows by taking the odd parts of tests, which vanish on the planes. Interior difference quotients give $H^2$, uniformly on smaller charts by the common Lipschitz and ellipticity bounds. Returning to the original chart preserves $H^2$. The reflection argument in (OP.4) applies as well to $H^2$ annular solutions with zero trace by the trace theorem for each plane. All the identities for Taylor polynomials use only the assumed finite regularity near the center.

The constants in OP3 can be used uniformly through the available prefix. Here is the initial bound in place of a uniform smooth estimate for the fields. Use first the **unscaled** small real ball and a fixed cutoff, supported inside a radius $\epsilon$. For this cut-off solution the norm $\mathcal E_2(W)$ is finite individually by the regularity and the two zero faces at the point. In (OP.4) at $n=2$ the term from $\mathcal D W$ costs at most $C\epsilon\mathcal E_2(W)$, since the second-order coefficients are $O(r)$ and the others bounded. The cutoff commutator costs a fixed constant from the preceding energy estimates. Absorb the first term by a uniform choice of $\epsilon$. This bounds $\mathcal E_2$ on a fixed neighborhood of zero. Upon scaling by $A=A_N$, the weighted second norm on a fixed small scaled ball costs at most $C A^{-3/2}$, since $r^j\nabla^j$ and the measure defining the norm are invariant. New cutoff terms on fixed scaled annuli have bounded $H^1$ from this bound, and $\mathcal E_1$ is bounded as well. This verifies the start and the forcing estimates in OP3. Equations (OP.6)–(OP.10) now hold with common constants, for $4\le N\le2^J$ with $B_N$ finite. In the real chart the low-order bounds needed here use only the stated real prior.

## FC3. A short angular change after meridian continuation

We need an open two-real-dimensional patch from the one-point estimate. Use $D(z,y)$ for the **difference** of signed $Y$ derivatives of either normalized pair evaluated at the boundary, as in OP4, before the common conormal factor and without taking angular derivatives. The same letter $D$ in (OP.1) is a disk constant, not this function. First, uniformly over the full circle,
$$
     |D(z,y)|\le C |z|^{-M},\quad
     \Re z>D_0 |z|^2,\qquad |\Im y|<c_1\Re z .                  \tag{FC.3}
$$
This is a joint holomorphic continuation. We detail a small-width version of the simultaneous tilt in HC5 to make the uniformity transparent.

Work in the periodic real quadrant boxes. Set $\delta=\kappa\sqrt t$, $f=\delta\eta(X/t)\beta(Y/(L\delta))$ as in OP4, without angular cutoff, and $g=(t/\delta) f$. Make the two-parameter change
$$
 Z'=X+\lambda f,\quad y'=y+\mu g,\qquad
 u=Z'+H(\sigma Y,y),\quad a=\sigma Y+H(Z',y'),
                  \qquad y_{\rm phys}=y'.                        \tag{FC.4}
$$
The last symbol denotes the physical arclength coordinate, with the same constant scale $b$. The negative-arm term has **real** variables throughout. Take the rectangle for $\lambda$ in OP4 and $|\mu|<c_2$ small. On the supports $X\asymp t$ and $|Z'|\le C\delta$, $\Re Z'\asymp t$. The holomorphic chart margins are comparable with $t$ after choosing $c_2,\kappa$ small. In particular the first derivatives of the positive graph are $O(\delta^3/t)=O(\delta)$ by the cubic assumption, Cauchy's estimate and fixed $\kappa$. More precisely the bound is $C\kappa^3\sqrt t$ for small enough $t$, with $C$ independent of sufficiently small $\kappa$. For real parameters this is a small $C^1$ reparametrization of the same real box, preserving all boundary images, since on $Y=0$ it simply changes the graph parameters and on all other faces it is fixed. This also follows by interpolation from the identity chart through locally invertible maps and the boundary restrictions.

To check coercivity let $J_0$ denote the triangular change for $(Z',Y,y')$ and $d_1=1+\lambda f_X$. First set $\mu=0$; the weighted computation in OP4 applies. For general $\mu$, $\det J_0=d_1$. The inverse changes only in the last row, by
$$
       \left(-\frac{\mu g_X}{d_1},\
                    \frac{\mu g_X\lambda f_Y}{d_1}-\mu g_Y,\ 0\right)
                 =O(|\mu|/|d_1|),
$$
using $|d_1|t/\delta\le C$. Thus in the matrix $d_1J_0^{-1}J_0^{-t}$ weighted by $\mathrm{diag}(|d_1|,1,1)$ on both sides the error is $O(|\mu|)$, since the weighted inverse has bounded norm. The full physical Jacobian factors as $(\mathrm{diag}(1,\sigma,1)+O_L(\delta))J_0$, since the first derivatives of $H(\sigma Y,y)$ are $O_L(\delta)$ before multiplication by the bounded inverse. The cylindrical metric and density in these coordinates are identity and one at the seam with $O_L(\delta)$ changes. Hence the further weighted error, and the mass error relative to $d_1$, are $O_L(\delta |d_1|)$. This suffices as in OP4. Outside the support the charts are unchanged.

The local solution and boundary estimates of PD4 now give (FC.3), using only a fixed number of derivatives. Specifically for first derivative evaluation take up to four derivatives of the field in the half-balls about $X=t,Y=0$, using differentiated coefficients through order at most four. These use at most five derivatives of the real wall and polynomial bounds on positive complex charts from Cauchy. The lift has uniform energy. At evaluation the changes $f,g$ are locally constant so that the derivative relation is still the signed physical $a$ derivative. Analyticity in the two parameters gives (FC.3) by the rectangles for $z=t+\lambda\delta$ and disks for $y'=y+\mu t$. These continuations agree by the real identity, taking overlapping rectangles and angular disks with real centers.

Second, for real $|y|\le c_3\sqrt t$ at the marked point, where $c_3$ is a sufficiently small fixed number, (OP.11) holds for $D(z,y)$ with the **same** conditions on $t,N$. Here we use the localized meridian change of OP4 with no angular tilt. The cutoff is constant on this interval and the fixed-power estimates hold on half-balls of radius comparable to $t$ about every such point. The polynomial cancellation takes place on the entire interval: the two signed derivative polynomials in the variables $X,y$ agree, by mixed Taylor equality through degree $N-2$ at the marked point. The proof of (OP.12) therefore applies unchanged on this interval. For its interpolation only a uniform $H^4$ estimate up to polynomial factors is needed for first derivatives; this follows for the actual deformed and undeformed fields by the same local argument as for (FC.3). The fixed bound on real derivatives at complex meridian arguments in OP4 uses the cubic assumption exactly as above. No common high-order $C^m$ bound on the buried walls or on the modes is used.

Consider the line functions
$$
                  z\longmapsto D(z,\tau z^2),\qquad
                         |\tau|\le\tau_0,\quad \tau\text{ real}. \tag{FC.5}
$$
Choose a fixed small $\tau_0>0$ and decrease the tangent disk. At $t=\Re z$ the imaginary angular part is bounded by $2\tau_0 t |z|$, and the real part by $C t$. The exponential estimate extends from the real interval to this value by a two-constants argument. Indeed on the disk of angular radius $c_1 t/2$ about $\Re(\tau z^2)$ use (FC.3) as the upper bound. On the real diameter use (OP.11) with the uniform bounds just proved. On either half-disk the harmonic measure of the diameter has a fixed positive lower bound on its concentric half-radius part (by scaling and the elementary maximum principle, or the sine barrier on an inscribed rectangle near the center). We can require $|\Im(\tau z^2)|\le c_1 t/8$. Applying the maximum principle to the log modulus gives an estimate of the form (OP.11), with possibly a smaller fixed exponential rate and larger polynomial, for (FC.5). This use of a quadratic line keeps the angular shift small even next to the imaginary directions. All constants are uniform in $\tau$.

## FC4. Paying the finite sum

On a fixed disk $|z-h|<h$ as in OP5 multiply (FC.5) by a fixed power $z^M$ and a fixed constant so the modulus is bounded by one, and increase $M$ to absorb all prefactors with negative powers. Write $G$ for the result. The boundary except at zero is interior to the continuation. The proof of OP5 gives for each available $N=2^j$ above a fixed starting order, on disjoint arcs of length at least $c/(NA_N)$, the bound
$$
                     -\log|G|\ge c N .
$$
Constants are uniform, and boundedly many initial orders contribute just a fixed constant to $S_J$. The supermean inequality for $-\log |G|$ gives the Poisson-weighted lower bound from any finite selection of these arcs. One can first take smaller concentric circles then use Fatou's lemma on nonnegative integrands. Vanishing identically causes no problem. At any real $s\in[h/2,h]$ the Poisson kernel is bounded below by a positive constant. Thus on the fixed real patch
$$
                h/2<s<h,\qquad |y|<\tau_0 s^2
$$
both normalized pressure errors are bounded by $C\exp(-c S_J)$ after restoring the ordinary real geometric factor.

This estimate passes to each compact subface with possibly different constants. We give the quantitative justification. On compact subsets the test surface has fixed analytic charts with common complex neighborhoods on a finite cover. Each point has a two-sided ball meeting only the two required phases of the geometry in the sense of the two domains $E,Q$, with no buried wall, uniformly by the safe choice of the buried graphs. Flatten the test face by its analytic real graph and use each half-box separately. A small constant translation in the two tangential coordinates times a cutoff equal to one near the center and supported off the other sides is a real reparametrization, with analytic dependence of the weak coefficients on the two translation parameters. For complex parameters in a fixed small polydisk the gradient form remains coercive after absorption of the mass on the zero-boundary space by the small box size. Taking the original normalized fields as boundary lifts and applying the half-box estimates as before gives bounded holomorphic pressure functions in uniform complex chart neighborhoods. Smallness on a real chart subdisk propagates to a smaller complex polydisk by applying the two-constants estimate above successively in the two coordinates, losing only a fixed positive power. A finite chain of overlapping real subdisks then propagates the estimate by the ordinary three-circle inequality on complex lines through the centers. On chart changes use smallness on the real overlap to restart. Compactness, connectedness and fixed paths provide finite chains covering the desired compact portion. This proves the stated normalized bounds.

Now $L_*$ is uniformly bounded whenever $S_J$ is sufficiently large. Otherwise take a subsequence with both $S_J,L_*\to\infty$. At least one normalized room mode has mass bounded below. The safe graph ball with the stated bounds gives a subsequence of rooms with identifications converging in the bi-Lipschitz sense to a limit, i.e. the transition maps from the limit tend to identity in $W^{1,\infty}$. This follows by $C^1$ precompactness and the cutoff identifications in HR1. Alternatively, use the separate signed graph coordinates on the common corner charts and extend the small displacement with smooth cutoffs away from the seam. The modes are bounded in $H^1$; their pullbacks converge weakly in energy and strongly in mass along a subsequence. The weak equation passes to a nonzero Dirichlet solution in the connected limit. On the fixed patch its normal derivative is zero because the normalized exterior pressure tends to zero and the difference tends to zero. This follows by local Green tests supported away from the other faces, or by ordinary local compactness there. Its zero Cauchy data imply it is zero by zero extension and continuation, a contradiction. Equivalently the lower bound for the norm of the conormal on that fixed patch per unit mass is uniform by this same compactness argument. The normalized estimates henceforth give the original estimates for large $S_J$.

## FC5. From the patch to the full loss

For all real angular positions the meridian continuations in (FC.3) are polynomially bounded and the unscaled differences of interest on the positive real line are bounded uniformly. To see the latter near the edge without charging high norms, use the real Dirichlet zero values and right-angle geometry. We detail a power estimate, which will also be used for (FC.2).

At an arbitrary seam point use a fixed small real quadrant chart and a cutoff, as in FC2. One need not assume $C^2$ of the solution there. The chart $H^2$ bound gives a Hölder bound with exponent $1/2$, and the function is zero at that point. We claim for the cut-off function a uniform bound
$$
      \sum_{j=0}^2\|r^{-3/2} r^j\nabla^j W\|_*\le C.              \tag{FC.6}
$$
Here use real unscaled charts. To verify it, the same sum with weight $r^{-1/4}$ is finite and bounded. For the zeroth term use the Hölder estimate, for the first derivative use the local $L^6$ bound and Hölder on annuli, and for the second use the $L^2$ bound. After multiplication by $r^2$ the right side in the cut-off equation (OP.5) gains one power in these norms, plus a fixed outer annulus term. We may therefore pass first to weight $r^{-1}$ and then to $r^{-3/2}$ by the inverse for the comparison Laplacian. Here are details of that shift. Oddly reflect the cut-off solution as in OP2. All spherical harmonics appearing have degree at least two by oddness in two planes. For each mode of degree $l\ge2$ the inverse on the logarithmic line of $(\partial_s-l)(\partial_s+l+1)$ is convolution with
$$
    -\frac1{2l+1}\big(e^{ls}\mathbf1_{s<0}
                     +e^{-(l+1)s}\mathbf1_{s>0}\big).
$$
This follows by differentiation and the unit jump in the derivative. It is the same convolution for all three weights since they have exponents strictly between $-l-1$ and $l$. For each of these exponents the conjugated multiplier estimate of OP2 is uniform in $l$ for the two derivative norm, with no pole. The old solution thus has the new estimate whenever the weighted right-hand side does. Two applications yield (FC.6) in a uniform small chart.

On half-balls of radius proportional to $s$ at positive real $X=s,Y=0$ in the corresponding chart, (FC.6) gives an $O(s^{3/2})$ rescaled mass norm (use ordinary volume on the rescaled ball). Uniform regular boundary estimates after rescaling, as in PD4 or by difference quotients through order four, give
$$
                       |D(s,y)|\le C s^{1/2}                     \tag{FC.7}
$$
uniformly around the circle by centering at that meridian.

For the one-point assertion, the estimate on real $[h/2,h]$ is already uniform on the whole angular circle by the compact subface result. By the two-constants argument on a fixed half-disk it holds with a modified exponential constant on a small interior complex disk, which we may center at $h$ by taking a slightly larger real compact interval. Apply the three-circle inequality centered at $h$ to the bounded holomorphic functions $c z^M D(z,y)$ of each real angle. One can use outer radius tending to $h$ and fixed inner radius. At $s\in(0,h/2)$ on the positive real axis the smallness exponent is bounded below by $c s$, because $\log(h/(h-s))\ge s/h$. Hence for all real angles
$$
                   |D(s,y)|\le C s^{-M} e^{-c s S_J}.
$$
Combine with (FC.7) by cutting at $s=S_J^{-1/2}$ for large $S_J$. This proves a uniform $C S_J^{-1/4}$ bound on the full face, increasing constants for the region outside the collar.

In the uniform whole-rim case apply the arc estimates directly to the meridian at each angular center. Here the common $A_N$ can be used even when the individual constants are smaller. At $s<h/2$ the Poisson kernel of the tangent disk on a boundary point $z$ with $|z|\le s$ is at least $c/s$, by the formula $(h^2-|s-h|^2)/|z-s|^2$. The indices whose arcs are not wholly in $|z|\le s$ contribute at most $C(1+\log(1/s))$ to $S_J$, since their dyadic orders $2^j$ are at most $C/s$ and each term is bounded. If $s\ge e^{-\epsilon S_J}$ with sufficiently small fixed $\epsilon$, at least half the sum for large $S_J$ is therefore paid on arcs inside $|z|\le s$. This gives
$$
                   |D(s,y)|\le C s^{-M} e^{-c S_J/s}.
$$
For smaller $s$ use (FC.7). These two estimates give uniform exponential decrease on the whole face.

In either case restore the real conormal factor. Subtract the room modes from the actual auxiliary Robin solutions with the same two loads. The differences have the conormal discrepancies as Robin right sides. The imaginary part identity and Cauchy give $\sqrt\Phi\le C\|(f_1,f_2)\|_{L^2(\Sigma)}$, since the room modes have zero trace. For bounded $S_J$ use the same inequality with zero comparison modes and fixed $g$. This proves (FC.1)–(FC.2).

Now the sequences in FC1 have true Robin losses bounded by $C e^{-c'j}$. The conclusions and costs follow from HR. If there is no $C^{1,1}$ completion even in the closure, then $S_J$ is uniformly bounded by the same result and (FC.1). But $S_J\ge c(\log J)/B_{2^J}$ for large $J$ by monotonicity, yielding the asserted finite-prefix obstruction.

The estimate measures how the *actual* full error would have to shrink under simultaneous enlargement of the jets and control of the signed wall. The measured ranges involve only geometry through a finite number of orders at each step and two actual Dirichlet modes at that step. Producing a sequence with the stated divergent payments and resolution in a single safe graph ball remains a separate problem.
