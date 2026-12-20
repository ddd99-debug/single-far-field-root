# Angular strips and all reciprocal columns with a fixed nonsymmetric exterior

HM author proof. Use mirror-tree.md and mirror-tree-stability.md. The exterior assembly can be entirely nonanalytic. We show that the compactly supported angular twists and the central return estimate (TS5) give the hypotheses of the Fourier block iteration in guide-control.md and guide-iteration.md. The normal derivatives appearing in the tests are computed at the actual mixed solution with the actual attached material. The physical far-field matching conditions beyond the first edge term are not supplied by this argument.

## 1. Localized angular pullback

Write $T_s g(r,\ell)=g(r,\ell+s)$ for real rotations or complex translations when available. The shift $S_\tau$ in guide-control.md is $T_{i\tau}$. Keep the ordered widths of mirror-tree.md §4. The reference chart has the original parabolic graph inside the disk and plane outside it up to a full neighborhood through $0\le t=\sqrt2(1-r)<\delta_3$. Take rotationally invariant open sets in successively smaller rim neighborhoods with the following inclusions:

* $U\Subset U^+$ of mirror-tree-stability.md lie within the region with this common mixed reference, away from the stem. All passive displacements have been pulled back. On $U^+$ the background form is that of a known passive vertical displacement $a=\alpha L(r^2)e^z$, with an $x$ cutoff equal to one near the actual control collar.
* A real axisymmetric cutoff $\chi(x,r)$ has support compactly in $U$, with $0\le\chi\le1$ and $\chi=1$ in a full inner neighborhood $U_c$ of the rim. It vanishes before $t=\delta_2$ and equals one near the graph through $t=\delta_1$. Here $t$ denotes the wall width, or its radial extension just for specifying bands.
* The active vertical displacement $\eta(x,r)h(u)$ is supported in a smaller set where $\chi=1$, with $\eta=1$ near the graph on the active band and near the rim. The height $h$ is supported in $0\le t\le\delta_0$ and flat through the rim. The cutoff for the passive term also equals one in the inner collar used for all sector estimates. The support of the model singular functions below is compactly in this collar. Take $\delta_0$ sufficiently small that the graph parts of all columns and slightly enlarged supports are within the collar used for the sector estimates.

These choices are possible by first reserving the common band and then shrinking the active band and its vertical support before choosing columns. The cutoffs are independent of the distant cloud. In what follows $t$ off the wall in sector formulas has the conformal meaning of guide-primal.md, agreeing with $\sqrt2(1-r)$ on the wall.

For real small $s$ use the diffeomorphism
$$
        \Theta_s(x,r,\ell)=(x,r,\ell+s\chi(x,r))
$$
of the reference domain. Here the reference is the assembled fluid in its fixed coordinates **before** the passive displacement. Within the support of $\chi$ it has the radial opening and plane, and outside that support the twist is the identity. The exterior end load and all remote geometry stay fixed. Denote the passive vertical cutoff by $\eta_p$. For the unknown use $H=T_s h$ in the rotated coordinates. The composite from reference coordinates to the changed physical opening, first twisting and then moving vertically, is given by
$$
 (x,r,\ell)\longmapsto
 \big(x+\eta_p(x,r)\alpha L(r^2)\exp(r\cos(\ell+s\chi(x,r)))
                         +\eta(x,r) H(r,\ell),\ r,\ \ell+s\chi(x,r)\big).
                                                               \tag{TA1}
$$
In particular this really is the physical displacement $h=T_{-s}H$ on the untwisted opening for real $s$. On the support of the active term $\chi=1$ identically. No evaluation of a rough height at a variable complex angle is needed. Off $U$ the formula reduces to the already fixed passive chart. The polar variables are used only away from the axis.

The difference $D(s,H)$ of the form from the passive pullback is supported inside $U$. Formula (TS6) defines it holomorphically for small complex $s,H$ independently, with
$$
           \|D(s,H)\|_{Y\to Y^*}\le C(|s|+\|H\|_{C^1}) .            \tag{TA2}
$$
This follows directly by differentiating (TA1) in real coordinates and using the positive real Jacobian at the reference. For complex angles use the sine and cosine coordinate expressions. There are no complex translations of a nonanalytic cutoff in $r,x$. In particular a fixed positive disk of $s$ and a fixed control ball are admissible once (TS7) and its assembled version hold with small tolerance, since (TS5) only requires a bound on the local return. All these choices use the isolated device. Use $b$ for the normalized drive in the same chart and write
$$
     u_{s,H}=(I+R D(s,H))^{-1} b,\qquad
          R_{s,H}=(I+R D(s,H))^{-1} R .                           \tag{TA3}
$$
The field and the operator are uniformly bounded and holomorphic on these balls. They are close to $b_*,R_*$ in the indicated local norms when the comparison tolerance, $|s|$ and $\|H\|_{C^1}$ are sufficiently small. The estimate for the field uses only the normalized local drive. The local return is not divided by the gain.


## 2. Comparison with one isolated problem on the identical inner collar

On a smaller collar inside $U_c$ the operator and both boundary conditions in the reference domain are exactly those of the isolated device pulled back with graph
$$
                    f_* + e,\qquad
       e= H+\alpha L(r^2)\exp(r\cos(\ell+s)).                      \tag{TA4}
$$
Here $e$ may be defined throughout the disk by this formula. The assertion for real data follows because the rotation is a constant rigid rotation there. For complex data it follows by the analytic formula for the coefficients. Thus we can compare on the inner collar with the isolated device at (TA4), with input $J_0(kr)$ in the primal problem. For short notation write $u^{\rm iso}_e$ for that pulled-back solution. The isolated comparison has the same sector coordinates, graph trace, Neumann trace and pressure formula there. The cutoff for its vertical pullback can differ elsewhere.

On the common collar $u_{s,H}-u^{\rm iso}_e$ is an energy solution of the **homogeneous** local equation with homogeneous mixed conditions. Its energy norm there tends uniformly to zero as
$$
     \|R-R_*\|+\|b-b_*\|_Y+|\alpha|+|s|+\|H\|_{C^{100}}\longrightarrow0
                                                               \tag{TA5}
$$
by (TA3) and isolated continuity. The local estimates in guide-primal.md §§2–4 apply directly to this difference. In fact their angular difference quotients use nested radial cutoffs, the strip right sides use only local coefficients and the solution energy and the weight shifts determine estimated free coefficients by comparison on fixed strips. No prescribed global incident data enter these operations. The same holds with 16 azimuthal derivatives in the wall $L^2$ estimates of guide-control.md, by the derivative counts there. Consequently the expansion (C3), the wall bounds (C4) and their small-difference estimates hold for $u_{s,H}$, including uniform closeness of $A,C,D$ to $0,C_*,D_*$ on a small fixed ball. Its edge maps are holomorphic in the parameters with bounded first and second derivatives on a smaller ball. For example apply the local estimates to the energy Cauchy formula on a slightly larger ball, as in guide-primal.md. In particular no differentiability of the incoming field near the far satellites is needed.

For the singular reciprocal test of signed order $n$ use $Z_n(s,H)$ with leading singularity $e^{in\ell}t^{-\lambda}\phi_0(\theta)$, $\lambda=2/3$, in the **reference** collar and outgoing end. Its pressure on the active face is denoted by $Q_n(s,H)$. We give a local comparison that avoids any uniform pressure estimate on thin distant materials. Inside the common collar choose the same cutoff model $S_n^N$ in both devices, supported compactly within it, from (H12), (H16) of rooms-oblique-high.md with $R=1$ there, say $N=32$ for $|n|$ large. In particular the model uses the conformal meridian sector, the cylindrical square-root weight and the same carrier. Its residual off the edge belongs to $L^2$ and satisfies
$$
        \|l_n\|_{L^2}\le C(1+|n|)^{\lambda-32}.                    \tag{TA6}
$$
Here $l_n$ is the volume load for the energy correction, with sign taken to cancel the model residual in the form for $-\Delta-k^2$. The estimate follows from (H16), which uses just the Taylor jets and local differential expression on the support of the model. There is no face load because the cutoff is a function of conformal distance, the reference rays have Dirichlet and Neumann conditions and the local vertical graph change leaves the exterior plane condition unchanged. The local vertical translation and rigid rotation have unit determinant. For bounded $|n|$, including zero, one may simply use the cut off $r^{-1/2}e^{in\ell}t^{-\lambda}\phi_0(\theta)$ in the coordinates of (C2). The flat principal part cancels, the smooth potential gives $O_n(t^{-\lambda})$ and the errors from the changed coefficients vanish to high order. Thus (TA6) holds after enlarging a finite constant. The models are singular solutions modulo energy with the stated density, by the coordinate check in (H8) and the model construction there.

Add the outgoing energy correction using $R_{s,H}$ on the actual device. It is bounded in the collar by (TA6) times a uniform constant. The same holds for the isolated comparison correction by the isolated mixed inverse. The two models cancel on subtraction, so
$$
             Z_n(s,H)- Z_n^{\rm iso}(e)
$$
is a homogeneous energy solution on the common collar, of energy at most $C(1+|n|)^{\lambda-32}$. There is no distributional assertion about applying the energy form directly to the separate nonenergy models. The difference of the two regular corrections solves the homogeneous weak equation there because the two weak loads are identical. For fixed $n$ the difference also tends to zero in energy as (TA5) tends to zero. Indeed the residual depends continuously on $e$ in $L^2$, the actual local return tends to $R_*$, and the isolated return applied to this interior residual has the same limit in the common coordinates.

Apply the same local energy-to-pressure estimates as above to the homogeneous difference on a smaller collar containing all active columns. In particular
$$
 \sum_{d=0}^{16}\|\partial_\ell^d(Q_n-Q_n^{\rm iso})\|_{L^2(dt\,d\ell)}
                    \le C(1+|n|)^{\lambda-32}.                   \tag{TA7}
$$
The difference for fixed $n$ tends to zero also in this norm. After removing the carrier the bound costs at most $(1+|n|)^{16}$ more. Together with the isolated bounds this gives (C11), with room in its powers. Thus a real-rotation derivative estimate on the shrinking edge of the complex strip is unnecessary.


The near-diagonal formula (H7) including six demodulated angular derivatives is also unchanged. For $M$ large, $||n|-M|\le M/2$ and $Mt$ in a fixed compact subinterval of $(0,\infty)$ on the wall, take balls of radius $c/M$ meeting just that face. In the rescaled ball the $H^1$ norm of the homogeneous difference is bounded by $C M^{1/2}$ times its collar energy, using the local $H^1\to L^6$ bound for the function and direct scaling for its gradient. Smooth single-wall estimates on smaller balls then give a pressure bound $C M^{3/2}(1+|n|)^{\lambda-32}$, with each ordinary angle derivative or carrier derivative costing at most $C M$. After division by $M^{\lambda+1}$ this is $O(M^{1/2+6-32})$ through order six. This is below the error of (H7). The estimate uses the local smooth rescaled coefficients uniformly on the complex parameter ball, by the coercive difference quotient argument of rooms-oblique-high.md §6. Neither (TA7) nor this estimate asserts a uniform normal trace on the entire remote apparatus.

## 3. Green identity and the conjugate equation

Write $A(s,H)$ for the scalar first coefficient of the normalized total and $\mathfrak A(s,H)$ for the two real components in the fixed real basis $(C_*,D_*)$, complexified as in guide-control.md. For an active control $h_1$ with compact support off the rim the same formula as (C6) holds:
$$
     (D_H A(s,H)[h_1])_n
       =\frac{1}{2\lambda}\int h_1\,q(s,H)\, Q_{-n}(s,H)
                                          \,\frac{du}{2\pi}.       \tag{TA8}
$$
Here $q$ is the actual normalized mixed pressure, in the constant-rotation region. At $s=0$ with real data the outgoing shape derivative has Dirichlet trace $-h_1 q/J_f$ on the active face and zero trace on the rest of the Dirichlet boundary. The Neumann plane is fixed and its condition homogeneous. The bilinear outgoing Green flux cancels at the end by symmetry of the spherical map. All additional ball and tube terms vanish, since both the derivative and the reciprocal test have zero Dirichlet trace there. The only edge flux is the one at the original rim and is precisely the flux of (C6). For real $s$ use the same identity with the physical input change $T_{-s}h_1$ and reparameterize the collar. The reciprocal test with density $e^{-in\ell}$ in the new coordinates is the pulled-back physical test multiplied by $e^{ins}$ to restore that density. This factor cancels the change of output coefficient. Equivalently the calculation is the Green formula for the pulled-back symmetric form. Holomorphy proves (TA8) on the full small ball. No variation of a Dirichlet value on a fixed distant piece has entered.

For the other component use the holomorphic partner
$$
       A^\sharp(s,H)=\overline{A(\bar s,\bar H)},\qquad
       Q_{-n}^\sharp(s,H)=\overline{Q_n(\bar s,\bar H)} ,
$$
where conjugation of functions is pointwise on the real angular variable. The partner pressure is defined similarly. The model profiles are real after the carrier is removed, so both versions have the **same signed carrier** in (TA8), and all local estimates apply to the partner by conjugation. The complexified two components are formed by taking the half sum and the difference divided by $2i$ of $A,A^\sharp$ and applying the fixed real basis change. This is not conjugation of an individual Fourier coefficient at the same signed index.

For the synthesis $\mathscr R$ of guide-control.md write
$$
       L_N(s,H)=P_N D_H\mathfrak A(s,H)\,\mathscr R P_N .
$$
The matrix proof of (C10) now applies without any exterior symmetry. More explicitly, (TA7) and the isolated estimates give the 16-derivative bounds for the integration by parts of (C12). The near-diagonal expansion retains both the $|n|-|m|$ shift of $D_1$ and the first $G_1$ term. Thus the same real moments (C7)–(C8) cancel the two growing powers in the second column. The pressure remainder on a dyadic face is still $O(t^{5/2})$ in the measure $dt/t$ by (C4), and the additional error in (H7) just proved is smaller than its stated order. The row and column sums of (C13) are therefore uniformly small on sufficiently high columns. The finitely many low columns have their radial reference values at the limiting comparison and converge to them entrywise by (TA5), (TA7), (TA8). After separation of the $A$ terms the summable off-diagonal estimate gives convergence in column norm. The regular multiplication by $C,D$ is close to the identity in the chosen basis. Choosing the low cutoff, then the reference tolerance, angular radius and control sizes sufficiently small as in (C10), one obtains
$$
 \|L_N(s,H)-P_N\|_{\ell^2\to\ell^2}
              \le \tfrac14+C(1+N)^{12}
                 \big(\|A(s,H)\|_{C^2}+\|A^\sharp(s,H)\|_{C^2}\big).
                                                                  \tag{TA9}
$$
The constants here use the central device and fixed widths. Estimates for high columns use only a fixed bound on the return and normalized drive close to the central pair. Thus the high cutoff and all low controls are fixed before taking the final accuracy in (TS7).


## 4. Exact angular similarity and the initial residual

For real $s$ one has, on the edge and for each active polynomial $h$,
$$
 \begin{split}
    \mathfrak A(s,T_s h)&=T_s\mathfrak A(0,h),\\
           L_N(s,T_s h)&=T_s L_N(0,h) T_{-s}.
 \end{split}                                                       \tag{TA10}
$$
Indeed (TA1) pulls back the **same** physical mixed solution with active height $h$ by a constant rotation near the edge, and the synthesis uses fixed radial factors. Differentiate the first relation with input variation $T_s h_1$ for the second. For each individual output index $n$ the first relation multiplies its Fourier coefficient by $e^{ins}$ and the entry in column $m$ of the second acquires $e^{i(n-m)s}$. Both identities continue for complex $s$ on the connected small neighborhood with translated data in the ball. The continuation of the first relation is coefficientwise, so it does not assume angular analyticity of the output in advance. Boundedness of the left side in $L^2$ gives the weighted bounds for the right side by Parseval. Restrict to $s=i\tau$ as in (C16). The conjugate partner in §3 is essential to this argument. There is no requirement to rotate the real satellite array or to continue it analytically.

Fix a sufficiently small **positive** initial width $\sigma_0$ within this disk. The initial residual for $h=0$ tends uniformly to zero for $|\tau|\le\sigma_0$ as the return and drive tolerances and $|\alpha|$ tend to zero, **without shrinking $\sigma_0$ again**. To see this, compare (TA3) with the same localized twist of the isolated reference $(R_*,b_*)$, with $H=\alpha=0$. The difference of form perturbations tends to zero uniformly by (TA1)–(TA2), so the difference of local fields does also. The reference pulled-back mixed total is exactly $b_*$ for all real $s$, since the isolated total is radial and the twist changes only angle. Holomorphy gives that equality on the entire disk. In the inner collar one can again use the comparison (TA4), now with $H=0$ and $e\to0$ uniformly in $s$. The local homogeneous difference argument then proves uniform convergence of the coefficients to the radial ones and of the first coefficient to zero. This handles both real components. Simply bounding the twist error by $O(|s|)$ at a fixed width would not suffice for arbitrary initial accuracies.

Use $\ell_j=\sigma_0(j+10)^{-2}$, $\sigma_{j+1}=\sigma_j-2\ell_j$ in guide-iteration.md, so the limiting width is positive. For every real iterate the full Fourier matrices and residual at the shifted heights are given by (TA10). Estimate (TA9) and (C16) give inverse norm at most two on the intermediate strip under (C17), after choosing $N_0$ sufficiently large depending on $\sigma_0$ and the fixed constants. The Taylor remainder in (C18) uses the uniform holomorphic estimates in $H$ at fixed $s$ of §2. Real data at $s=0$ give real controls, and for a $J$-even apparatus, $J$-even inputs yield $J$-even updates by uniqueness on the full blocks. Thus all the estimates of the iteration apply, with the initial tolerances chosen **after** $N_0$. The factor $\sigma_0$ in $\ell_j$ changes no summability argument since it is fixed and strictly positive.

Consequently the connected material and the unit plane can be used for the exact vanishing of the first edge coefficient whenever the referenced radial device, the cloud estimates and the stated iteration are used. The gain only normalizes the equations, and multiplying the solution back restores the coefficient-one unit plane. The nonzero $D_*$ from (C5) persists uniformly for the normalized solution by the same estimates. In particular this solves the energy-derivative test in the modified restriction of mirror-tree.md §3 while the local $C^4$ obstruction of guide-primal.md still excludes the physical match for these outputs.

## 5. Transfer for the longer finite lists of focus-two.md and focus-jets.md

The geometry and the two local comparisons also apply verbatim with the isolated radial graph of focus-two.md, any prescribed fixed number of rows, and the isolated mixed response to the smooth three-dimensional axial even Herglotz field of hm95-focus-N.md as $b_*$. For this use §5 of focus.md in (TS7). The angular invariance used at the end of §4 concerns the **isolated total**, which is still radial. Its dependence on $x$ is immaterial. The actual physical input at infinity on the assembly is again only $p$. In these applications use the finite graph norm and jet orders required by the respective strip and dual estimates in place of 100 and, at each frequency, the corresponding finite family of controls in place of two. The support rule for large orders and the finite number of small-frequency columns are unchanged.

Three functional details for those applications are as follows.

1. In (TS4)–(TS7) one may use for $Y$ the closed subspace of $H^1(U\cap L_*)$ with zero trace on the true Dirichlet face in the chart. All restrictions already have this property, and the proof of (TS4) works identically on this space with its full antidual. Equivalently extend its loads using orthogonal projection onto this subspace. In particular a volume source $l$ supported in the inner sector with $t l\in L^2$ acts continuously on $Y$, since
   $$
               \|v/t\|_{L^2(\mathrm{sector})}\le C\|v\|_Y
   $$
   by angular Poincaré on $\theta$ with the Dirichlet endpoint, using the reference volume density comparable to $t\,dt\,d\theta\,d\ell$. This includes a strip residual of strictly positive order, allowing any fixed powers of $\log t$, after converting back to volume units. Thus all the energy corrections to the higher singular tests are inside the domain of the restricted inverse. The singular functions themselves need not be in energy.

2. For any prescribed finite list, the local homogeneous solution estimates are precisely those of the strip recursion in focus-jets.md §3 and rooms-oblique-any.md §2. Hence the comparison by the homogeneous difference with the isolated problem at (TA4) gives smallness and holomorphy for **all** the required positive free coefficients in fixed finite angular norms. For the corresponding negative tests use identical cutoffs and the same scaled negative-term convention throughout the inner collar of the actual and isolated problems. The weak residuals coincide there and vanish outside their common support. The energy parts are given by the restricted inverse on those residuals. The fixed finite-frequency entries thus have the same continuity as in §2. More generally, whenever a scaled cutoff construction gives a residual bounded in the local dual by $C(1+|n|)^{-D}$, the two tests differ by a local homogeneous energy solution of size at most $C'(1+|n|)^{-D}$. The annular scaling proof following (TA7) applies to that difference for every fixed derivative count. Hence all energy-inverse inputs of rooms-oblique-two.md and rooms-oblique-any.md use only (TA3), including at complex shifts. The additional powers and the negative-order Green computations themselves are in those papers. Their finite triangular row changes and real frequency weights commute with (TA10) because they act separately at each signed Fourier order.

3. If using a fixed negative-power cutoff to obtain a rough off-diagonal bound as in (F26), the number of **demodulated** angular derivatives need not enter the polynomial power in $|n|$. To see this at a fixed small complex pair $(s,H)$, choose a second real twist $\ell\mapsto\ell+\gamma\chi_1(x,r)$, compactly supported inside the region of constant first rotation, and equal to the rigid rotation by $\gamma$ on the full singular cutoff, the active supports and their slightly enlarged neighborhoods. Take nested collars with this space reserved. For signed density $e^{in\ell}$ rotate the full test by this second real change of variables and multiply by $e^{-in\gamma}$. The cutoff terms, including their logarithms and lower prescribed free powers, then have exactly the original carrier and coefficients. In particular they are not differentiated in $\gamma$. Their residuals use the coefficients of the newly pulled-back operator. In the support of the cutoff these coefficients have only the ordinary real angular translation of (TA4). On the transition they are given by the smooth change of variables of the local operator. All $\gamma$ derivatives through any fixed order $d$ are bounded by the corresponding additional smooth norms of the local coefficients. The perturbed inverse follows from (TS5) applied at $R_{s,H}$, so its $\gamma$ derivatives through order $d$ are bounded independently of $n$. This argument works also for complex $(s,H)$ because the second twist is a real change of variables of the already complex coefficient problem.

   In particular if the weighted residual has a polynomial bound obtained by multiplying the finitely many singular powers and character derivatives by flat coefficient errors, its $\gamma$ derivatives have that **same** polynomial bound. The required flatness estimates hold also after those angular derivatives by reserving the corresponding jets. In the singular cutoff the physical normal-pressure formula is just rotated. Differentiating in $\gamma$ at zero there thus gives ordinary derivatives of the pressure with its character removed, after multiplication by the unchanged unit carrier. On $t\asymp r_*>0$ one can use the local scaled $H^2$ estimate and trace on each differentiated correction. The equations for these derivatives have additional terms with bounded coefficient derivatives multiplying first and second spatial derivatives of previous corrections. After unit rescaling the estimate is recursive in the same scaled $H^2$ norm, so there is no additional power of $r_*^{-1}$ at each angular differentiation. Use a nested sequence of enlarged patches for the finitely many derivatives. This is the local version of the fixed-order argument for (F26). It requires no bound on $H$ on a wider complex strip than that available in an iteration.

Thus the single fixed housing and its deformations give the same localized inverse and angular comparison for every **fixed** order requested in focus-jets.md. The width, perturbation size, geometry and constants need not be uniform in the number of rows. The conclusion about the persistent $D$ in §4 pertains only to the first-coefficient construction with the seed (C5).
