# Actual open-face and radiation tests on the same all-orders triple

## EX1. Scope

In the all-orders construction N one may take a sequence of finite final members, selecting the initial small central scale $b\downarrow0$ and taking the physical straight tube radius $\eta$ sufficiently small at each selection. All subsequent infinite iterations are completed **at those fixed scales**. Keep one fixed location $12<R<14$ of the distant ends as in F. There are a fixed small spherical cap $P$ on the negative end, constants $c,c'>0$ and the following simultaneous conclusions on all sufficiently late final members.

1. The true exterior pressures and two actual conormals in Theorem N agree to every order on the whole circle. The **same** pair of modes has
$$
   \inf_{|a|=1}
       \|a\cdot(\partial_\nu v^*-g)\|_{L^2(P)}
                       \ \ge\ \exp(c/\eta),                       \tag{EX1}
$$
where $a\in\mathbb R^2$. Even the best fit from the entire triplet, without the seam requirements, has error at least $c'$ on this cap for each unit direction of the true pressure pair. There is a positive uniform lower bound on the $L^2(S^2)$ norm of the **actual far-field difference** of the two materials.

2. For **every** smooth buried completion of each of these envelopes in the prescribed one-room setting, a mirror match is impossible. No symmetry of the new buried arm other than the defining relation to the competitor is needed. Moreover there is a fixed small open inward collar $K$ on $P$ such that on *all* such replacements with $K\subset Q$,
$$
  \Phi\ge \frac{c'}{1+\|q\|_{L^2(\Sigma)}^2},\qquad
           \inf_{Q,\ C}\frac{\Phi}{\eta}\longrightarrow+\infty .   \tag{EX2}
$$
The infimum in the second formula uses this same inclusion and each current envelope. Throughout (EX2), use fixed bounds $\|C\|\le C_0,\ H\ge c_0\mathrm{Id}>0$. They cover the power choices with the size condition in (5) adjusted by an upper bound on the finite-rank terms for each fixed envelope. Neither statement needs summing decreases for changing impedances. The all-orders chambers themselves contain $K$.

These results distinguish the full three-dimensional pressure error from all its seam coefficients on the **same actual pair**, even under optimization over the whole resonant eigenspace. We give the tests independently of any failure of analyticity at a graph cutoff.

## EX2. End limits

We detail the geometric limits used here. By F2 the end changes have fixed supports away from both poles and may be taken in a fixed middle band. Choose such a band leaving open polar neighborhoods. The initially corrected rotational end converges smoothly off its attachment point to the sphere of radius $r_*$ as $\eta\to0$ for each small $b$, and the F5 retunings are bounded by (F.9). Choose $\eta$ small enough that the combined physical size of the end coefficients tends to zero. The same applies to the reflected end. The centered portion lies within a ball of size $O(b)$ with bounded rescaled $C^2$ charts at the seam, and the two end junctions of each tube have uniformly smooth profiles at scale $\eta$. These properties follow from the chosen profiles in F2, the localized supports and small low norms in M and N. For a simultaneous sequence take the finite thresholds first and the central scale sufficiently small, then shrink $\eta$ further whenever a condition with constant depending on $b$ is imposed. The conditions (F.5)–(F.9) and the low estimates used for M hold for all sufficiently small $\eta$ given $b$. The subsequent steps in N cost arbitrarily little in the requisite fixed low norms.

Denote the limiting balls by $B_+,B_-$ and the limiting exterior total for both balls by $Z_\infty$. For the actual envelope the exterior fields converge strongly in $H^1$ after zero extension on fixed truncations to $Z_\infty$ extended by zero. For the individual physical materials they converge in this sense to their respective single-ball totals. Here and below the balls are solid for the exterior problem. One proof is the vanishing-tube compactness proof of O4. For specificity, truncate by a fixed large sphere and retain the exact outgoing operator there with incident load $\partial_r p-T_{\rm sph}p$. A bounded weak limit of extended totals vanishes inside the limiting balls in the relevant configuration by compact interior inclusion. Compact exterior tests up to the truncation can be recovered away from balls by deleting neighborhoods of the limiting axis segments and center. Use cutoff zero for distance below $\epsilon^2$ to the segments, linear in log distance through $\epsilon$ and one thereafter, and let $\epsilon$ decrease sufficiently slowly. The Dirichlet cost is $O(1/|\log\epsilon|)$ by cylindrical integration and the end hemispheres. The limit problems follow by density. Unbounded norms are impossible since normalized limits would solve a homogeneous outgoing problem and vanish by uniqueness. The real energy identity, nonpositive real part of the sphere operator and compact mass convergence would then contradict normalization. For ordinary limits the same identity and weak lower semicontinuity of the nonnegative form $-\Re T_{\rm sph}$ give the upper limit bound on gradient norms and hence strong convergence. The common radiation comparison on a sphere implies convergence of the far fields. Smooth convergence holds on smaller, unchanged spherical patches by local boundary estimates.

The two single-ball amplitudes differ. Translating a ball multiplies its far field by $\exp(i(e_z-\omega)\cdot X_0)$ at displacement $X_0$, by direct substitution. Its far field cannot vanish identically since the incident plane alone fails the Dirichlet condition. The two multipliers differ on an open dense set. This gives the asserted uniform far-field bound.

There is a uniform pressure estimate
$$
                      \eta\,\|q\|_{L^2(\Sigma)}^2\to0.              \tag{EX3}
$$
Indeed choose a bounded smooth multiplier vector on the fluid with component at least a fixed positive constant along the outward fluid normal on both boundary faces, supported within $C\eta$ of the boundary with gradient bounded by $C/\eta$. Use graph charts on balls of radius proportional to $\eta$ (a fixed smaller fraction if needed), and the common exterior bisector at the perpendicular seam. The rescaled slopes are uniformly controlled on still smaller balls by the smooth profiles, common low-norm bounds, and the fixed separation outside the indicated junctions. More explicitly the central receiver away from its attachment uses scale $b\gg\eta$ and the two quadrant charts, its attachment and both end flares use the fixed rescaled charts, straight tube sections use scale $\eta$, and the remaining spherical charts are uniform. Choose a separated net and normalize bump cutoffs on this cover, cutting off outside a narrower union, to obtain the stated vector and derivative bound. In the real part of the Helmholtz stress identity this bounds the squared normal derivative integral by $C/\eta$ times the integral of $|\nabla Z|^2+|Z|^2$ on this neighborhood. Indeed integrate the divergence of $2\Re((X\cdot\nabla\bar Z)\nabla Z)-X(|\nabla Z|^2-|Z|^2)$; the boundary integrand is $(X\cdot n)|\partial_n Z|^2$. This is valid by $H^2$ at the right edge from E. The support has volume tending to zero since it collapses onto two spheres and finitely many segments. Strong energy convergence proves (EX3).

## EX3. The exact modes

Choose the cap inside the unchanged spherical region near the outward pole, with closure away from the altered band. One may and will take a smaller cap where the limiting complex conormal is nonzero, by Cauchy uniqueness, shrinking to a disk about one such point. Every unit real mode of the final chamber has conormal on $P$ of norm bounded below by a fixed positive number. Otherwise use a sequence, extending by zero into a common ball and using compactness, the identity of gradient norm and mass norm, and interior testing. The limit is a unit eigenmode in $B_-$ with Dirichlet condition and eigenvalue one. It is in the degree-one triplet by D4. The conormals converge on $P$ by estimates at the unchanged larger spherical patch. This contradicts Cauchy uniqueness. The best-fit lower bound follows similarly. An approximating sequence on $P$ for directions $a$ of unit length would have bounded mode norms by this same bound, and thus a subsequence yielding a limiting triplet member with conormal equal to a real unit projection of the two-ball pressure. The traces are both zero. The triplet member extends as a decaying entire Helmholtz solution by D4, so continuation into the connected limiting exterior would contradict the nondecay of the corresponding incident projection. This proof applies to the entire eigenspace at one.

Next the two normalized base leading amplitudes $a_0,a_1$ of F4 satisfy
$$
           |a_i|\le C(b)e^{-\alpha L_b^*/\eta}.
$$
Indeed use (F.5) and the leading extraction estimate of F1 on the fixed scaled central chart for the rotational base. The low coefficients and chart bounds here are independent of $\eta$ for fixed $b$, since the seam neighborhood of the central base does not change with $\eta$. The moment map $\ell$ on the unit base modes has smallest singular value bounded below by a fixed positive constant by convergence to the triplet and the fixed interior tests in F5. In the final chamber the chosen two modes in the scaled comparison frame have **exactly** the base moments divided by $a_i$, followed by an invertible two-by-two change close to identity. The latter has a bounded inverse throughout N. The change back to physical pressure comparison has smallest singular value $\ge c b$ by F3. Consequently
$$
       \inf_{|a|=1}\|a\cdot v^*\|_{L^2(Q)}
               \ge c b\, C(b)^{-1} e^{\alpha L_b^*/\eta}
$$
with adjusted constants, since the test norms are bounded and supported strictly in the fixed ball core. The right side exceeds $2\exp(c_1/\eta)$ for some fixed $c_1>0$ by taking $\eta$ sufficiently small after $b$ ($L_b^*$ is bounded below). The previously proved conormal bound and uniform boundedness of the true pressure on $P$ prove (EX1) with a smaller exponent constant. No estimate of a full pressure error by finitely many seam readings was used.

## EX4. Exclusion of replacements and a uniform estimate without distant priors

There is a smaller fixed cap neighborhood $U$ meeting the inside of the sphere in a connected set $K$, with the following property for every late member. On $U$ the actual $Z$ has a Helmholtz continuation, nonvanishing in $K$. Use the local analytic estimate in the appended cap argument D3, with convergence from EX2. The limiting conormal is nonzero on a compact subpatch. On a small connected wall disk choose one real projection of fixed strict derivative sign, and integrate inward on the short normal segments to obtain the assertion. This is a fixed positive-depth choice since the spherical patch is unchanged and the continued solutions converge in $C^1$. The all-orders room contains $K$, since its end motions are absent near this cap and its buried side is in the central part. If any other completion gives a match, then its physical field equals $Z$ outside by Rellich and uniqueness. The cap lies in the interior of that material's own exterior. Continue into $K$, following paths there until any first contact with the material. Such a contact is impossible by the zero trace and nonvanishing continuation. Hence $K\subset Q$ for every hypothetical match.

We prove the first inequality of (EX2) by contradiction for the current envelopes using only $K\subset Q$ for the tested rooms. If the asserted uniform estimate fails on every tail, choose a subsequence of completions and admissible impedances with
$$
            \sqrt\Phi\,(1+\|q\|_2)\to0.
$$
On $D=O\cap\{x<0\}$ zero extend the two auxiliary room solutions through the buried wall. They then belong to $H^1(D)$, with zero trace off $\Sigma$, by zero trace on $I$ and the local partition. Let $\psi$ be the real normalized positive first Dirichlet eigenfunction of the **limiting ball** $B_-$ extended by zero. Choose a real unit vector $a$ so that the real part $u$ of $\sum a_i v_i$ is orthogonal to $\psi$. Write
$$
                w=u/\sqrt{1+\|u\|_2^2},\qquad
                h=a/\sqrt{1+\|u\|_2^2}.
$$
Then $\|w\|_2^2+|h|^2=1$, $\|\gamma w\|_{L^2(\partial D)}\to0$ and
$$
                      \|\nabla w\|_2^2\le\|w\|_2^2+o(1).          \tag{EX4}
$$
Indeed the bound on the combined trace is $(\Phi/c_0)^{1/2}$. In the real equation the load is $h\cdot g$ plus a term of boundary $L^2$ norm at most $C_0(\Phi/c_0)^{1/2}$. Use $w$ as test to obtain (EX4). On the cap the same real equation with any smooth $\varphi$ compactly supported in $U$ gives
$$
                 \int_D w(\Delta+1)\varphi
                  +\int_\Sigma(h\cdot g)\varphi\to0.               \tag{EX5}
$$
Here the boundary term with the derivative of the test tends to zero by the trace bound. No unknown normal derivative on a buried surface enters because of the inclusion.

To handle compactness across the changing thin neck note the domain-independent estimate
$$
 \|w\|_{L^3(D)}^2
       \le C\left(2\|w\|_2\|\nabla w\|_2
                         +\|\gamma w\|_{L^2(\partial D)}^2\right).
$$
For clarity extend $w^2$ by zero. Its distributional derivatives have total variation bounded as indicated by integration by parts on the Lipschitz half. Convolve with a positive smooth approximate identity. For a smooth compactly supported function $f$ bound $|f|$ pointwise by the full line integral of each $|\partial_i f|$ along coordinate $i$. Multiplying the three bounds to power $1/2$ and integrating gives $\int |f|^{3/2}\le\prod\|\partial_i f\|_1^{1/2}$ by two applications of Cauchy–Schwarz (first integrate in coordinate one, then jointly in the other two). Pass to the limit by Fatou. This proves the estimate without a uniform extension constant.

Thus the zero extensions in mass have a subsequence strongly convergent in $L^2$ to $w_*$ supported on $\bar B_-$, by local compactness inside the limiting ball and Hölder on the remaining sets of vanishing volume, taking an interior exhaustion. Extended interior gradients converge weakly along a subsequence. They give the distributional gradient of $w_*$, since the boundary term tends to zero by the trace bound and uniformly bounded area of $\partial D$ (tube area $O(\eta)$, scaled central area $O(b^2)$, bounded ends). Hence $w_*\in H^1_0(B_-)$, $w_*\perp\psi$, with $\|\nabla w_*\|_2^2\le\|w_*\|_2^2$. The exact ball spectrum forces $w_*$ to lie in the degree-one triplet, allowing zero. Passing to the limit in (EX5) gives agreement of its conormal on the cap with $h_*\cdot g_\infty$, where $h_*=\lim h$ on a subsequence. The same Cauchy contradiction as in EX3 forces $h_*=0$ and then $w_*=0$. This violates the preserved mass normalization. The first bound of (EX2) follows. The second follows from (EX3). A match would give zero Robin traces by restricting the true field with its two real components to the room, which solve the respective impedance problems uniquely. Since it also forces $K\subset Q$, the estimate rules it out. This completes the test.
