Run_id: 20261219T113532Z_317d94718566. Statement: Use the legal material, k, d, unit plane, true total and spaces of Lemma 1 without symmetry, comparison geometry or spectral assumptions. Allow any real $g\in L^2(H)$ with $g/R\in L^2(H)$, values on null sets immaterial. Use the finite nonzero regions of Lemma 2 and put
\[
 b_i=\int_{W_i}g,\qquad c_{ij}=\frac{1}{\pi}\int_{S_{ij}}|q|\,dS\quad(i\ne j).
\]
Orient each non-loop sheet from the lower label to the higher, and all self-sheets locally with any measurable choice. Then
\[
 \lim_{\epsilon\downarrow0}\epsilon {\cal R}_\epsilon(g)
 = \max_{a\in\mathbb R^{n+1},\ a_0=0}
 \left(2\sum_{i>0} b_i a_i-\sum_{i<j}c_{ij}(a_i-a_j)^2\right)
 = \min_J\sum_{i<j:c_{ij}>0} J_{ij}^2/c_{ij}.                       \tag{12}
\]
Here $J_{ij}=-J_{ji}$ is zero on missing edges and self-loops, with $\sum_jJ_{ij}=b_i$ for $i>0$. The empty network has value zero. The minimum on the right can be approached in leading cost by feasible fluxes independent of $\epsilon$, using successively larger compact portions of regular sheets. The cost is $O(1)$ before scaling if all interior $b_i$ vanish, including whenever the true nonzero set is connected. In particular the single-body source of Lemma 1 has zero scaled limit exactly for connected nonzero set. A unit positive ball deposit has zero scaled limit exactly when it belongs to the outer nonzero region.

In the homogeneous field annihilator (11) there are in particular all sheet weights $\chi=a_i-a_j$ on $S_{ij}$ in the chosen orientation with $a_0=0$, including zero on self-sheets. Their adjoints are the trapped fields $a_i U$ on $W_i$ with zero continuation past the outer sphere. For the ball deposit their pairings are $\sum_i a_i b_i$. Thus their constraints survive the point calibration (10). For any two actual legal materials matching in the single complex column the value in (12) is strictly positive for every ball deposit as in Lemma 1 on every nonempty oriented difference. The assertions of Lemmas 1–3 above, including the finite-scale tests, full sheet limit and homogeneous trace characterization, are part of this theorem. No general positivity or vanishing for arbitrary distinct pairs is asserted.. Proof:
# Lemma 1. Physical flux and the obstruction from a bounded component

## statement
Fix $k>0,\ d\in S^2,\ p=e^{ikd\cdot x}$ of coefficient one. A legal material D is nonempty, bounded, open and path connected in three dimensions with compact connected embedded one-sided smooth complete boundary and connected own exterior $G=\mathbb R^3\setminus\bar D$. Take arbitrary topology. Write $U=p+v$ for the Helmholtz total on G with zero trace on the entire wall, v Sommerfeld outgoing and $v(r\omega)=e^{ikr}F(\omega)/(4\pi r)+O(r^{-2})$. Put $R=|U|$, $H=G\cap B_L$, $\Sigma=\partial B_L$ with $\bar D$ well inside the ball and $|v|<1/2$ on and outside the sphere. Use real $X=\{h\in H^1(H):h|_\Sigma=0\}$. For a real $g\in L^2(H)$ define
\[
 {\cal R}_\epsilon(g)=\sup_{0\ne h\in X}
 \frac{(\int_H gh)^2}{\int_H(R^2+\epsilon^2)|\nabla h|^2},\qquad\epsilon>0 .
\]
It equals the minimum of $\int_H|F_0|^2/(R^2+\epsilon^2)$ over real square-integrable fluxes with $\operatorname{div} F_0=g$, zero normal component on the true wall and free output at $\Sigma$.

Write $u_1=\Re U,u_2=\Im U$, $C_H=(2/\pi)k^2\int_H(|u_1|+|u_2|)$. If W is a bounded component of $\{U\ne0\}$ in G then
\[
 \liminf_{\epsilon\downarrow0}\epsilon{\cal R}_\epsilon(g)
       \ \ge\ (\int_Wg)^2/C_H.                                      \tag{3}
\]
For two different legal materials at least one order $(D,B)$ has $B\setminus\bar D\ne\varnothing$. Choose any small closed ball P there with $m_P=\min_P R>0$ and any smooth nonnegative g of integral one supported in its interior. On equality of the full complex far fields at this single incidence, the component containing P is bounded and
\[
 \epsilon{\cal R}_\epsilon(g)
    \ge [(2/\pi)\arctan(m_P/\epsilon)]^2/C_H                         \tag{4}
\]
for every $\epsilon>0$, using L enclosing both bodies. For the single-body choice $g=((\Re(\bar p U))_-)^2$, each such bounded component has $\int_W g>0$.

## proof
Use the classical exterior Dirichlet and Rellich theorems in the following form. For a smooth bounded obstacle with connected exterior, each smooth prescribed trace has a unique outgoing homogeneous Helmholtz extension, smooth up to the wall, and an outgoing solution outside a ball with zero far amplitude vanishes there. We also use interior analyticity for constant-coefficient Helmholtz solutions and ordinary smooth-boundary elliptic regularity. These standard scattering facts apply without interior nonresonance (see e.g. Colton and Kress, *Inverse Acoustic and Electromagnetic Scattering Theory*, chapters 2–3).

H is connected. Paths to infinity can be stopped at a spherical collar outside D inside the ball and joined there. The collar of $\Sigma$ is nonzero by compactness and the choice of L. There is one unbounded nonzero component and the others lie inside H. Its intersection with H stays connected by the same collar argument. Poincaré with the outer trace fixed makes the denominator coercive for each positive $\epsilon$. Solve the Riesz problem with the weighted gradient inner product and right side $\int gh$ for $w\in X$. Then $F_0=-(R^2+\epsilon^2)\nabla w$ satisfies
\[
               -\int_H F_0\cdot\nabla h=\int_H gh\qquad(h\in X).
\]
This is exactly the flux constraint with weak normal trace in $H(\operatorname{div})$, including free outer trace. The total outward flux on $\Sigma$ is $\int_Hg$. The cost equals the squared dual norm. Cauchy–Schwarz gives the opposite inequality for every feasible field.

Each $u_j|_W$ belongs to $H^1_0(W)$. Cut it off with a Lipschitz function of R zero up to $\delta$, one from $2\delta$ on and with slope bounded by $2/\delta$. The support in W is compact by continuous zero values on its frontier, including true wall points. The extra gradient term is bounded by $4|\nabla R|$ on a shrinking band. Approximation inside W and dominated convergence prove the assertion. This works also for $\alpha_\epsilon(R)=(2/\pi)\arctan(R/\epsilon)$ with $\epsilon$ fixed. Test the real equations in W with $\arctan(u_j/\epsilon)$ to get
\[
 \int_W\frac{\epsilon|\nabla u_j|^2}{u_j^2+\epsilon^2}
  = k^2\int_W u_j\arctan(u_j/\epsilon)
  \le(\pi/2) k^2\int_W |u_j|.
\]
Thus $h={\bf1}_W\alpha_\epsilon(R)\in X$ has energy at most $\epsilon C_H$, using $|\nabla R|^2\le\sum|\nabla u_j|^2$ and $R\ge |u_j|$. One can replace H in this constant by W in the bounded-component argument. This proves (3) and the stated finite-scale inequality for a deposit in W.

A smooth one-sided material is the interior of its closure by its local boundary charts. Mutual containment in the two closures therefore gives equality. On a nonempty difference, nontriviality and analyticity supply P. On equality of far fields, Rellich and continuation give equal totals on the unbounded common component E. The relative boundary of E in G lies on $\partial B$: an interior point of the common fluid has a connected common neighborhood and an interior point of B is not in $\bar E$. The D total is zero on this relative boundary by continuity from E. A nonzero path from P to the outer collar cannot cross it. No identification in bounded common fluid has been made. This proves (4).

For the single-body test the negative part is supported after closure in $\overline{\{|v|>1\}}$. To see the strict mass directly, set $w+iy=\bar p U$ on W. These are zero-trace $H^1_0(W)$ functions with $\Delta w=2k\partial_d y$, $\Delta y=-2k\partial_d w$. Suppose $w\ge0$. Testing the second equation against y gives $\|\nabla y\|_2\le2k\|w\|_2$, which alone is insufficient. Instead we invoke the following earlier result precisely where needed. R2158, (X1), at commit f23bc632ba13319e2ef2b1f93ea702ba9976a109, file research/cb3d-20261213/native/refs/2158_a_sharp_threshold_for_two_signs_in_every_room_and_a_lower_bound_on_physical_overshoot.md, gives for every bounded connected open W, nonzero Dirichlet Helmholtz solution in $H^1_0(W;\mathbb C)$, real unit d and modulation k, both sign norms of $\Re(\bar p U)$ at least
$10^{-10}(\lambda_\perp/k^2)^6\|U\|_2/16$,
where $\lambda_\perp=\|\nabla R-d\partial_d R\|_2^2/\|U\|_2^2$. It is positive by slicing the zero extension in a transverse direction in a bounded slab. The hypotheses were checked above. Thus $w\ge0$ is impossible. This is the only use of this historical input.

# Lemma 2. Measures and interfaces without regularity of the nodal domains

## statement
In the setting of Lemma 1 let $W_0,\ldots,W_n$ be the components of $\{R>0\}\cap H$, the outer one numbered 0. Their number is finite. Let S consist of points in H where the common zero set is locally a smooth surface and the complex normal derivative q is nonzero. Choose a local unit normal on the surface. Let $S_{ij}$ denote the part with side labels $i,j$ in either order ($i=j$ allowed). Let $B_i$ be the true wall points of nonzero complex normal derivative having adjacent label i. Then $\int_S|q|\,dS<\infty$. On $\bar H$, for each i,
\[
 {\bf1}_{W_i}\frac{\epsilon|\nabla R|^2}{R^2+\epsilon^2}\,dx
 \ \longrightarrow\
 \frac{\pi}{2}\bigg(\sum_{j\ne i}|q|\,dS|_{S_{ij}}
              +2|q|\,dS|_{S_{ii}}+|\partial_\nu U|\,dS|_{B_i}\bigg)
                                                                    \tag{7}
\]
weakly as measures. The graph with distinct labels joined when $S_{ij}$ has positive area is connected.

## proof
For a bounded W the zero extension of its nonzero eigenfunction has Dirichlet quotient $k^2$ on H. Distinct components give mutually orthogonal normalized extensions bounded in $H^1_0(H)$, so compactness implies finiteness. U is nontrivial and analytic inside H, hence its zero set has volume zero.

Take a fixed nontrivial real component u. The part of its zero set where its gradient vanishes has Hausdorff two-measure zero inside H. Indeed, stratify by first nonzero derivative order $m\ge2$, finite by analyticity. At such a point the homogeneous leading Taylor polynomial is harmonic. The gradients of the derivatives of order $m-1$ have rank at least two. Otherwise symmetry forces the nonzero leading tensor to be a pure power of a real linear form, contradicting trace freedom. The stratum locally lies on the common regular zero curve of two such derivatives, with a countable subcover. The regular zero surface of u is covered by countably many connected analytic charts. On each, the other real component either vanishes identically or vanishes on a set of surface measure zero by analytic uniqueness on the chart. Thus the common zero set outside S has Hausdorff two-measure zero. H remains path connected upon deleting this relatively closed exceptional subset. In a ball two remaining points can be joined through a generic intermediate vertex: the bad directions from either endpoint have spherical measure zero by radial projection on countably many annuli. Join along a finite chain of balls in H. On this punctured domain the graph-component label is locally constant, also at every point of S since a sheet joins its two side labels. This proves connectivity.

To control concentration let u be either real component and use the measures $\epsilon|\nabla u|^2/(u^2+\epsilon^2)\,dx$. Their total masses are bounded by
\[
  (\pi/2)\left(k^2\int_H|u|+\int_\Sigma|\partial_n u|\right)          \tag{8}
\]
by integration by parts with $\arctan(u/\epsilon)$, zero on the true wall. Near $\Sigma$ we only need estimates for the complex denominator, bounded away from zero there. Away from this collar any weak limit of these scalar measures is supported on $u=0$ and gives zero mass to $\nabla u=0$ on that zero set, even on the true wall. Indeed insert a smooth cutoff supported away from $\Sigma$ times $\chi(|\nabla u|/\delta)$ in the same integration by parts, with $\chi$ one up to 1 and zero from 2. The volume terms from $u$ and from the fixed cutoff derivative vanish in the limit by dominated convergence or the gradient bound on the support (the u term is integrated against the cutoff and may persist at nonzero critical points, which have volume zero by analyticity for nonconstant u). The moving derivative costs at most $C\int_{\delta<|\nabla u|<2\delta}|\nabla^2u|$, tending to zero. Here $\epsilon$ first goes to zero and then $\delta$ does. The identically zero scalar has zero measure. At regular zeros the implicit function theorem and one-dimensional substitution give the usual $\pi|\nabla u|$ times surface measure, with half that on the true wall.

Both $\epsilon|\nabla U|^2/(R^2+\epsilon^2)$ and the densities on the left of (7) are dominated by the sum of these scalar measures. Every subsequential limit is supported on the common zero set, has no mass at the exceptional interior subset and none where the true pressure vanishes. Locally at any remaining point write $U=t(q+O(t))$ in signed normal distance t, with smooth divided factor and nonzero q. On either side $|\nabla R|\to |q|$. Substitution $t=\epsilon s$ and domination by $C/(1+s^2)$ give $\pi|q|/2$ per incident side, including just one side at a true wall. The side labels are locally constant, and this identifies all limits, proving (7) and finiteness.

# Lemma 3. Physical flux, calibration and the full homogeneous trace obstruction

## statement
Use the preceding setting and choose a measurable unit normal on S, smooth locally up to sign, with $q=\partial_n U$. For the single-body source let $f=-p(\Re(\bar p U))_-$, and for the ball source let $f=gU/R^2$ on P extended by zero. Write Z for the outgoing zero-wall solution of $(\Delta+k^2)Z=-f$. Then
\[
 F_Z^{\,r}=\Re(Z\nabla\bar U-\bar U\nabla Z)
\]
is feasible and
\[
 \lim_{\epsilon\downarrow0}\epsilon\int_H
       \frac{|F_Z^{\,r}|^2}{R^2+\epsilon^2}
       =\pi\int_S\frac{[\Re(Z\bar q)]^2}{|q|}\,dS .                 \tag{9}
\]
For the ball source one may instead take $f_b=g/U$ on P extended by zero, its outgoing solution $Z_b$, and $F_b=\Re(Z_b\nabla U-U\nabla Z_b)$. Then (9) holds with $Z_b q$ in place of $Z\bar q$. The underlying complex vector has divergence g and the FF4 far field of $Z_b$ satisfies
\[
                          F_{Z_b}(-d)=1 .                           \tag{10}
\]

In the real Hilbert space $\mathcal T=L^2(S,|q|\,dS;\mathbb R)$ put $T_Y=\Re(qY)/|q|$ with Y ranging over all complex linear combinations of Dirichlet totals of D for auxiliary plane waves at k. For $\chi\in\mathcal T$ let $V_\chi$ be the outgoing zero-wall solution with right side $-\chi q\,dS|_S$ under $\Delta+k^2$. The full real annihilator for these homogeneous field corrections is
\[
 \{T_Y\}^{\perp}=\{\chi\in\mathcal T: V_\chi=0\text{ outside a ball}\},
 \qquad
 \langle\chi,T_{Z_b}\rangle=\Re\int_P f_b V_\chi .                  \tag{11}
\]
The infimum of the limiting costs for fixed corrections $Z_b+Y$ is $\pi$ times the squared norm of the projection of $T_{Z_b}$ onto this annihilator.

## proof
For specificity, compactly supported data in the closure acting continuously on the $H^1$ space with zero wall trace have outgoing solutions by truncation on a larger sphere of radius b. The exterior outgoing Dirichlet-to-Neumann operator there has multipliers $k(h_l^{(1)})'(kb)/h_l^{(1)}(kb)$ by the separated radial solution in spherical harmonics. These are $-(l+1)/b+O(1)$ as $l\to\infty$ at fixed argument by the classical Bessel large-order formulas (DLMF 10.19.1–2, 10.47, 10.51, using the derivative recurrence with order $l-1$). Denominators do not vanish by the real Bessel Wronskian. With zero wall trace the form for $-\Delta-k^2$ subtracts this operator on the sphere. Replacing its multipliers by $-(l+1)/b$ and the mass by $+1$ gives coercivity. The difference is compact into the dual by compact volume and boundary $L^2$ embeddings. The kernel is zero by extending with the outgoing exterior sphere solution and applying exterior uniqueness. Hence the inverse exists on the whole dual.

The volume sources vanish outside a ball and $\Re(\bar U f)=g$ with the stated sign. The first is Lipschitz up to the wall, the ball sources are smooth. Local elliptic regularity up to the smooth wall gives bounded first derivatives on $\bar H$. The flux formulas follow by differentiation. Both fields in each bracket have zero trace, so the flux vanishes on the true wall component by component. An upper estimate not requiring any nonzero path follows directly from (8):
\[
 \epsilon{\cal R}_\epsilon(g)\le
 \pi\|Z\|_{\infty,H}^2
 \sum_{j=1}^2\left(k^2\int_H|u_j|+\int_\Sigma|\partial_n u_j|\right)
      +2\epsilon\|\nabla Z\|_{2,H}^2 .
\]
Indeed $|F_Z^{\,r}|^2\le 2|Z|^2|\nabla U|^2+2R^2|\nabla Z|^2$. This pointwise bound and Lemma 2 show that the limit measures in (9) lose no mass into the exceptional set or the wall, since Z vanishes on the latter. On S the vector value is normal with coefficient $\Re(Z\bar q)$, so the same normal substitution on both sides proves (9). The bilinear proof is identical and works also after adding any fixed Y. For an arbitrary continuous vector the regular-sheet integrand contains its full squared norm. The exceptional-set estimate above uses the special form of the flux.

If $Z_f$ has right side $-f$ and $U_e$ is the total for the auxiliary incident $p_e=e^{ike\cdot x}$, integrate $Z_f\nabla U_e-U_e\nabla Z_f$ bilinearly. Its divergence is $f U_e$. The wall term vanishes and the outgoing-outgoing terms cancel at infinity by the differentiated outgoing expansion. On a large sphere with outward normal n,
\[
 \int (Z_f\partial_n p_e-p_e\partial_n Z_f)\,dS=F_{Z_f}(-e).
\]
Indeed exterior Green representation uses kernel $e^{ik|x-y|}/(4\pi|x-y|)$ with Helmholtz source $-\delta_y$ and integrand $Z_f\partial_{n_y}G_k-G_k\partial_{n_y}Z_f$. In FF4 the far coefficient of $G_k$ is $e^{-ik\omega\cdot y}$, hence the displayed sign and no extra factor. Taking $f_b$ and $e=d$ proves (10). With incident $p+\mathcal H h$, $\mathcal H h=\int_{S^2}p_e h(e)\,de$, using the corresponding mixed total in the denominator on a nonzero ball, the unit output instead fixes $F_{Z_b}(-d)+\int h(e) F_{Z_b}(-e)\,de$. These are identities with auxiliary fields, not requests for extra measurements.

For (11), on smooth tests up to the walls,
\[
                 \int_S|q||\psi|^2dS\le C\|\psi\|_{H^1(H)}^2 .
\]
Use (8)'s integration by parts with $|\psi|^2\arctan(u_j/\epsilon)$ for both components. The derivative of the weight costs at most $\pi\|\nabla u_j\|_\infty\int|\psi||\nabla\psi|$, and the outer term is bounded by the trace inequality. Pass to the limit by the domination of Lemma 2, whose summed complex modulus-gradient measure has weight $\pi|q|$ on S. Density extends the trace, locally the ordinary sheet trace. Thus $\chi q\,dS|_S$ acts continuously by Cauchy–Schwarz, even with sheets accumulating on the wall.

Green pairings with $V_\chi$ are valid in the weak formulation above since the tests have zero wall trace and are smooth at the truncating sphere. Bilinear Green with $U_e$ gives $F_{V_\chi}(-e)=\int_S\chi q U_e\,dS$. Because both $U_e$ and $iU_e$ are allowed, real annihilation is exactly vanishing of this whole complex far field, equivalent by Rellich to exterior vanishing. Green between $V_\chi$ and $Z_b$ gives the second identity in (11) since the two outgoing terms cancel. Orthogonal projection onto the complement of the closed trace span proves the assertion on the infimum. There is no exchange of limits and infima. For the sesquilinear construction replace q in the trace and source of the adjoint by $\bar q$ and use f.

# Theorem. Exact leading cost for the full physical variational problem

## statement
Use the legal material, k, d, unit plane, true total and spaces of Lemma 1 without symmetry, comparison geometry or spectral assumptions. Allow any real $g\in L^2(H)$ with $g/R\in L^2(H)$, values on null sets immaterial. Use the finite nonzero regions of Lemma 2 and put
\[
 b_i=\int_{W_i}g,\qquad c_{ij}=\frac{1}{\pi}\int_{S_{ij}}|q|\,dS\quad(i\ne j).
\]
Orient each non-loop sheet from the lower label to the higher, and all self-sheets locally with any measurable choice. Then
\[
 \lim_{\epsilon\downarrow0}\epsilon {\cal R}_\epsilon(g)
 = \max_{a\in\mathbb R^{n+1},\ a_0=0}
 \left(2\sum_{i>0} b_i a_i-\sum_{i<j}c_{ij}(a_i-a_j)^2\right)
 = \min_J\sum_{i<j:c_{ij}>0} J_{ij}^2/c_{ij}.                       \tag{12}
\]
Here $J_{ij}=-J_{ji}$ is zero on missing edges and self-loops, with $\sum_jJ_{ij}=b_i$ for $i>0$. The empty network has value zero. The minimum on the right can be approached in leading cost by feasible fluxes independent of $\epsilon$, using successively larger compact portions of regular sheets. The cost is $O(1)$ before scaling if all interior $b_i$ vanish, including whenever the true nonzero set is connected. In particular the single-body source of Lemma 1 has zero scaled limit exactly for connected nonzero set. A unit positive ball deposit has zero scaled limit exactly when it belongs to the outer nonzero region.

In the homogeneous field annihilator (11) there are in particular all sheet weights $\chi=a_i-a_j$ on $S_{ij}$ in the chosen orientation with $a_0=0$, including zero on self-sheets. Their adjoints are the trapped fields $a_i U$ on $W_i$ with zero continuation past the outer sphere. For the ball deposit their pairings are $\sum_i a_i b_i$. Thus their constraints survive the point calibration (10). For any two actual legal materials matching in the single complex column the value in (12) is strictly positive for every ball deposit as in Lemma 1 on every nonempty oriented difference. The assertions of Lemmas 1–3 above, including the finite-scale tests, full sheet limit and homogeneous trace characterization, are part of this theorem. No general positivity or vanishing for arbitrary distinct pairs is asserted.

## proof
Connectedness in Lemma 2 makes the grounded quadratic form positive definite on the interior coordinates. Its maximizing vector satisfies $\sum_j c_{ij}(a_i-a_j)=b_i$ for $i>0$. Taking $J_{ij}=c_{ij}(a_i-a_j)$ realizes the minimum by completing the square, since $\sum_{i<j}J_{ij}(a_i-a_j)=\sum_{i>0} b_i a_i$ for any feasible J.

**Lower bound without cutting the true wall.** For fixed a and a smooth real function z on $\bar H$ vanishing near $\Sigma$ set on $W_i$
\[
 h_\epsilon=z+(a_i-z)\alpha_\epsilon(R).
\]
This is a single member of X. The second term separately on each component can be extended by zero in H by the cutoff argument of Lemma 1 (for the outer component its multiplier vanishes near $\Sigma$). The functions converge boundedly a.e. to the component constants. The derivative term $(1-\alpha_\epsilon)\nabla z$ has energy divided by $\epsilon$ tending to zero since $(R^2+\epsilon^2)(1-\alpha_\epsilon)^2\le C\epsilon^2$. The remaining term has scaled energy
\[
 \frac4{\pi^2}\sum_i\int_{W_i}(a_i-z)^2
                      \frac{\epsilon|\nabla R|^2}{R^2+\epsilon^2}.
\]
It is bounded and has the limit given by (7), so the cross term vanishes. On each sheet prescribe z to be $(a_i+a_j)/2$, on $B_i$ to be $a_i$. These prescriptions need hold only in the limit in $L^2$ of the finite sum of the measures in (7). Smooth functions on the closure are dense there by regularity of finite Borel measures and uniform approximation of continuous functions. A cutoff near $\Sigma$ does not change this as all supporting zeros stay away from it. Taking this second limit after $\epsilon\downarrow0$, one obtains exactly $\sum_{i<j}c_{ij}(a_i-a_j)^2$. Indeed each incident side contributes $2/\pi$ times its squared deviation integrated against $|q|$. The true wall and the self-sheets cost zero. Using the supremum representation of $\epsilon{\cal R}_\epsilon$ as $2\int gh$ minus energy divided by $\epsilon$ (by scalar optimization) proves the lower bound.

**Finite cost of the interior remainders.** For a smooth real $h|_\Sigma=0$ write $A_i(h)$ for the $R^2$-weighted mean on $W_i$ if $i>0$, and set $A_0(h)=0$. Then
\[
 \int_{W_i}R^2|h-A_i(h)|^2\le C_i\int_{W_i}R^2|\nabla h|^2.           \tag{13}
\]
Indeed put $w={\bf1}_{W_i}U(h-A_i(h))$. The cutoff argument gives $w\in H^1_0(H)$ also in the outer case, by its zero sphere trace. Testing the Helmholtz equation for U by the corresponding restriction of $\bar U(h-A_i(h))^2$ gives
\[
 \int_H(|\nabla w|^2-k^2|w|^2)=\int_{W_i} R^2|\nabla h|^2.
\]
If (13) failed, normalize a sequence of w to unit mass with right side tending to zero. Its strong $L^2$ limit along a weak $H^1_0$ subsequence is supported a.e. on $W_i$ and divided by U is constant inside that region. Indeed on each compact interior ball the quotients converge in $L^2$ and their gradients tend to zero. For interior i the mean condition gives $\int_{W_i}\bar U w=0$ in the limit. For the outer region the trace of the limiting constant times U on the nonzero sphere collar is zero. Both imply zero mass, a contradiction. By density (13) holds for all h in X, giving the uncentered estimate on the whole of H for connected nonzero set.

If $r/R\in L^2$ and r has zero integral on every interior region, (13) and Cauchy–Schwarz bound $-\int rh$ by $C\|R\nabla h\|_2$. Represent this functional on the closure of $\{R\nabla h:h\in X\}$ by a real vector field Y of finite $L^2$ norm. Then $F_r=RY$ has divergence r and the correct wall constraint in the global weak sense. Its cost is bounded by $\|Y\|_2^2$. This also proves the claimed unscaled bound in the zero-demand case.

**Upper bound by actual fluxes.** For a feasible J, on each nonempty distinct-label sheet union $S_{ij}$, $i<j$, choose a smooth real density j' of compact support there with total $J_{ij}$. One may approach
\[
 \pi\int_{S_{ij}} (j')^2/|q|\,dS
         \longrightarrow J_{ij}^2/c_{ij}
\]
by taking smooth compact cutoffs tending boundedly to one times $|q|$ and normalizing. For zero total take zero. Compact portions lie in smooth embedded hypersurfaces away from other zeros off those sheets, with continuous normal from i to j. There are finitely many label pairs. For each fixed choice use sufficiently small disjoint tubular neighborhoods of the compact supports for the different pairs, shrinking the thickness so the only zeros in each tube are on its central sheet. This is possible by the local description at every point of S and compactness, even if a full sheet is noncompact. Write $x=s+t n(s)$ and $dx=D(s,t)dS_s\,dt$ with $D(s,0)=1$. Put
\[
 F_{\rm tube}(x)=n(s)\, j'(s)\,\zeta(t)/D(s,t),
\]
where $\zeta$ is a smooth thickness cutoff equal to one near 0 and supported strictly inside the tube. Extend by zero and sum. The divergence in the tube is $j'\zeta'/D$, away from zeros. Its integral on side i is $J_{ij}$, on j its negative. The cost multiplied by $\epsilon$ tends to $\pi\int (j')^2/|q|$ by the same normal substitution. The remainder $r=g-\operatorname{div} F_{\rm tube}$ meets the preceding conditions. Add $F_r$. Its scaled cost tends to zero and so does the mixed term by Cauchy–Schwarz. This proves the upper bound by first fixing the compact cutoffs and then exhausting the sheets. It controls the actual minimum, including arbitrary $\epsilon$-dependent competitors. The two stated g's meet $g/R\in L^2$, since in the single-body case $g\le R^2$. The consequences for each source now follow from Lemma 1 and the positive definiteness of the grounded form.

**Trapped adjoints.** Set $V=\sum_i a_i{\bf1}_{W_i} U$ with $a_0=0$ and extend in G by zero beyond the sphere. The cutoff argument gives local $H^1$ and zero wall trace. In G,
\[
              (\Delta+k^2)V=-\chi q\,dS|_S.                         \tag{14}
\]
Off the exceptional set of Lemma 2 this is ordinary Green integration, since the normal derivative jump in the chosen direction is $(a_j-a_i)q$. To justify the identity everywhere inside G, the exceptional set on each compact subset away from the wall has Hausdorff two-measure zero. The weak gradient of V is locally bounded. For a compactly supported smooth test cover the compact exceptional part on and near its support by finitely many balls of radii below $\delta$ with sum of squared radii below $\delta$. Cut out the balls by smooth cutoffs supported in their doubles with total gradient $L^1$ cost $O(\delta)$, e.g. multiply the complementary cutoffs. The terms involving V and its gradient therefore converge to the full weak expression. The removed surface measure weighted by $|q|$ tends to zero by finiteness and shrinking to the exceptional set (take centers there). This proves (14) distributionally. It holds on zero-wall tests by density and the sheet trace bound. No flux is assigned across the physical boundary in (14). Thus $V=V_\chi$ and (11) gives exactly the stated pairing since $Uf_b=g$. In particular these obstructions do not rely on assuming homogeneous traces are dense on a separating sheet.

For a matching pair apply Lemma 1 in either nonempty orientation. The argument used only E for comparison, including when there is hidden common fluid. For a strictly nested pair only the inner material has a nonempty deposit side. Equations (9)–(12) do not establish a strict escape estimate in either geometry.


Use AGENTS.md to verify the above proof for the statement.