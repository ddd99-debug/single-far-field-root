# NIC32-3. A fourth-jet test and a lower bound on actual geometric drift

Use NIC32-2, including its scaled smooth mouths and nonresonant upper limiting room $O=D\setminus\bar C$ at arbitrary spectral position. We do not assume a match for the limiting obstacles. Suppose $B_j$ differs from $D$ within the two parallel-body inclusions of thickness $\delta_j\to0$, and that the **sealed** coat $C_j$ differs from $C$ within the same thickness and agrees with it on a fixed neighborhood of the aperture pole $P$. The coat here is before opening the hole and before attaching the lower room. There is no uniform bound on the oscillation, area or curvature off the fixed upper mouth patch. All limiting and actual domains are those of NIC32-2.

For an infinite sequence of genuine original matches, necessarily
\[
                   \liminf_j\frac{\delta_j}{\epsilon_j^4}>0 .          \tag{1}
\]
This concerns simultaneous movement of the sealed coat and the outer wall. In particular if the sealed coat stays fixed, the actual outer shape cannot approach its limit by $o(\epsilon^4)$ parallel inclusions, regardless of oscillations. No lower-room shape rate is required beyond the convergences of NIC32-2. We also give a separate rigid-translation exclusion below.

## A weak estimate independent of varying surface area

Here is a comparison used twice. In a fixed ambient ball consider either the exterior total cut off at a remote sphere with the exact outgoing Dirichlet-to-Neumann condition, or the sealed upper Dirichlet problem with smooth data lifted off its outer boundary. For the second problem subtract a fixed smooth ambient extension of the data supported away from the coat. Use the zero extensions of the unknowns after this lifting. Put $V_j$ equal to the functions of $H^1$ on the ambient ball zero a.e. off the fluid, without a condition at the remote sphere in the radiation case. Let $V$ be the limit space. Restrict throughout to the axial sector. Write the problems as
\[
                  a(u_j,w)=f(w)\quad(w\in V_j)
\]
and its analogue on $V$. The ambient form is the Helmholtz form, with the term $-\langle\mathcal T u,w\rangle$ on the remote sphere in the exterior problem. The fixed forcing $f$ is either the incident boundary forcing there or a smooth volume forcing obtained from the fixed lifting by integration by parts. It is the same functional for every $j$.

The inverses on the varying spaces are uniformly bounded in the form norm from its dual. Indeed if unit $H^1$ solutions had residuals tending to zero, their weak limit would be an element of $V$ solving the zero-load limit problem by testing on the common interior and near the fixed sphere if present. Smooth-boundary density, uniqueness, compactness in $L^2$ and the uniform Gårding bound give a contradiction, as in NIC32-1 and N225. The same argument treats the adjoint or one may use the inverse adjoint. On the fixed domain the solution is smooth at the moving boundary patches.

Write $\delta=\delta_j$. In a fixed multiple of the $\delta$-strip about each limiting Dirichlet boundary, any $w\in V_j$ has
\[
 \|\operatorname{Tr}_{\Gamma} w\|_{L^2}\le C\sqrt{\delta}\,
          \|\nabla w\|_{L^2(\mathrm{strip})},\qquad
 \|w\|_{L^2(\mathrm{strip})}\le C\delta\,
          \|\nabla w\|_{L^2(\mathrm{strip})}.                         \tag{2}
\]
Use the normal lines of the fixed smooth surface, starting on the side where $w$ is zero by the inclusions. The strips can always be taken slightly wider to contain such starting points. None of these are traces on the oscillating surface.

Cut the fixed zero-extended $u$ off to zero within $2\delta$ of all moving boundaries, using the fixed limit surfaces and retaining the original function farther than $3\delta$ away. The result $u^\delta$ belongs to $V\cap V_j$ and $\|u-u^\delta\|_{H^1}\le C\sqrt\delta$, since $u$ vanishes on the fixed walls. The residual of $u$ on $V_j$ is bounded by $C\sqrt\delta\|w\|_{H^1}$, by integration by parts on the limit domain, (2) for the fixed conormal pairing, and (2) for any volume term in the extra strip. This and the uniform inverse bound show, with $e=u_j-u$,
\[
                \|e\|_{H^1}\le C\sqrt\delta,\qquad
                \|\operatorname{Tr}_{\Gamma}e\|_{L^2}\le C\delta .     \tag{3}
\]
The second estimate follows by the same normal integration for $e$, which is zero on the excluded side of the strip as well.

In fact $\|e\|_{L^2}\le C\delta$. For a unit $L^2$ load $g$, let $z\in V$ solve $a(w,z)=(w,g)$ on the fixed domain. Its $H^1$ norm and its $H^2$ norm in a fixed collar of the moving surfaces are bounded by a common constant, by the fixed inverse and local smooth Dirichlet estimates. Cutting off $z$ in the same manner gives $\|z-z^\delta\|_{H^1}\le C\sqrt\delta$, since the $L^2$ norm of $\nabla z$ in the strip is $O(\sqrt\delta)$ by the fixed collar trace estimates and $z$ has zero trace. Now $a(e,z^\delta)=0$ by common testing. Therefore $|a(e,z)|\le C\delta$. Integrating by parts in the fixed fluid in the second argument, the extra pairing is the adjoint conormal of $z$ with the trace of $e$ on the fixed Dirichlet surfaces, bounded by $C\delta$ by (3). This step can equally be made by subtracting a lifting of the trace of $e$ supported only in those fixed collars and applying the weak adjoint equation elsewhere. The part of $(e,g)$ outside the limit fluid is $O(\delta^{3/2})$ by (2) applied to $e$ and (3). This proves the claimed $L^2$ estimate.

Two consequences will suffice. With $q$ the actual physical pressure, for every fixed smooth axial collar test $\phi$ supported away from all other surfaces,
\[
        \int_{\partial B_j}\phi q_{B_j}-\int_{\partial D}\phi q_D
                         =O_\phi(\delta).                              \tag{4}
\]
Indeed the difference is the evaluation of the zero-extended total difference against $(\Delta+k^2)\phi$. For the sealed Dirichlet upper problem, all the pressure jets near $P$ of the sealed solution with data $\phi$ differ from those of $w_\phi$ by $O_\phi(\delta)$ by the same $L^2$ estimate and the homogeneous, zero-trace local equation on the common patch. Here and below the estimates at identical domains have the evident value zero.

## A test invisible in the limiting span

Define $c_4(\phi)$ as in NIC32-2 by continuing the even Taylor expansion of the weighted sealed inward derivative to its $\rho^4$ coefficient. There is a fixed smooth real axial test $\phi_*$ such that
\[
              c_0(\phi_*)=c_2(\phi_*)=0,\qquad c_4(\phi_*)=1 .         \tag{5}
\]
Indeed the independence argument of NIC32-2 §3 works for the three jets: a vanishing combination yields a zero Green derivative by both zero outer traces. In the forcing approximation there, prescribe the normal coefficient through degree four, cancel the residual through degree ten in the inward normal variable, and approximate in $H^6$ by interior smooth loads. The inverses converge in $H^8$, hence in $C^5$. This gives the needed independence and (5).

Assume now for contradiction a matching subsequence with $\delta=o(\epsilon^4)$. By (1) of NIC32-2 the test (5) pairs to zero with the full limiting pressure. By (4) its two real observed pairings are $o(\epsilon^4)$.

We check carefully what the true upper transfer of this same test does. Let $w_j^s$ be its solution in the sealed room $B_j\setminus\bar C_j$, extended by zero into the attached tube. The open room used to compute $w_{j,\phi_*}$ in NIC32-2 is cut near the **lower** mouth. The difference $w_{j,\phi_*}-w_j^s$ has zero traces on that cut room and a source on the aperture disk equal to the negative sealed conormal with the surface weight. This density is $O(\delta+\epsilon^4)$ on the disk by (4)'s sealed analogue and (5). As a functional on zero-boundary $H^1$ functions its norm is
\[
                O(\epsilon^{3/2}(\delta+\epsilon^4)).
\]
Indeed the disk $L^2$ norm of the load is $O(\epsilon(\delta+\epsilon^4))$ and the $L^2$ trace on that disk is bounded by $C\sqrt\epsilon$ times the gradient norm by scaling the local trace inequality and using the ambient $L^6$ bound. The cut room has a uniform inverse by the compactness in NIC32-2. Therefore the difference has the same $H^1$ order.

When forming the auxiliary locally sealed solution of NIC32-2 §2, replace the open field on the outer half-ball cut by $w_j^s$. The resulting local solution is exactly $w_j^s$ on that half-ball. The error in each sealed derivative near the pole is bounded by $C\epsilon^{3/2}(\delta+\epsilon^4)$: use an extension of the difference in a neighborhood of the cut away from the opening, local coercivity, and then the fixed near-pole boundary estimates. Consequently the **actual** Taylor coefficients $c_{0,j},c_{2,j}$ entering (6) of NIC32-2 are $o(\epsilon^4)$, and the actual fourth coefficient tends to one.

Use the expansion of the scaled local source one term further. The right sides in (3) of NIC32-2 now include $r^4$, with uniformly bounded scaled inverse and convergence as before. The trace pair of the upper solution is therefore
\[
              [H_j(\phi_*)]_{12}=\epsilon^6(M_4^++o(1)),              \tag{6}
\]
where $M_4^+$ is the two-entry vector of section coefficients in the upper harmonic model for the nonnegative source $r^4$. Its first entry is strictly positive by the same maximum principle as for $M_{1,0}$ in that note. No independence between the zeroth and fourth model columns is claimed.

## Both actual projections are essential

Use the two distinguished measurements from NIC32-2 and let $H$ be their two-by-two upper trace matrix. Let $T_j$ be the real two-by-two matrix whose rows are the negatives of the first two lower section coefficients of the two **actual** physical real components, each row multiplied on the right by $\mathcal D$ of (8) in NIC32-2. By (7)–(9) there, for every fixed test $\phi$ its measured pair of pressure components is
\[
                 T_j[H_j(\phi)]_{12}+O_\phi(e^{-c/\epsilon})
\]
for some $c>0$, absorbing polynomial powers by decreasing $c$. In particular $T_jH$ converges to an invertible matrix, since the limiting pressures span both limiting functionals. As $\|H\|\le C\epsilon^2$ it follows that $\|T_j^{-1}\|\le C\epsilon^2$. Applied to (6), the pair of actual pressure integrals must have norm at least $c'\epsilon^4$ for some $c'>0$, contradicting (4)–(5). This proves (1). A single real component could have lost the fourth vector by cancellation. Both independent physical components avoid that inference.

## A separate rigid axial motion exclusion

Even without a drift rate, $B_j=D+t_jd$ with $t_j\to0$ cannot realize a matching sequence in the setting of NIC32-2. The actual exterior solutions for $B_j$ are precisely $e^{ikt_j}U_D(x-t_jd)$ by the original plane and uniqueness. By NIC32-2 the continuation of $U_D$ into the upper room has a nonremovable singularity at $P$. The translated point $P+t_jd$ is in the fluid of $A_j$ for all late indices, since an entire fixed axial interval about the upper pole lies in the bore and the upper room. The translated continuation agrees with the physical field of $A_j$ on the connected part of the translated upper room accessible from outside $B_j$. This part contains the short axial segment immediately above $P+t_jd$: the axis from there to the upper endpoint of $B_j$ stays in both fluids of interest (the translated room and $G_{A_j}$). Near $P+t_jd$ it thus contains a small half-neighborhood of the translated room, since $G_{A_j}$ is open at this point. The smooth actual field there would make the translated continuation locally $H^1$ at the pole, contrary to NIC32-2. In this rigid statement the coat need not agree with its limit on a fixed patch, provided the NIC32-2 mouth conditions and the indicated axial interval hold.

These are exclusions for the controlled inverse construction. Neither the drift bound nor its proof supplies an estimate for a freely moving pair outside this limiting geometry. The fourth-jet argument would persist for other prescribed smooth illuminations with two independent real projections in the complete pressure limit. It is not by itself a detector of a hidden smooth incoming correction.
