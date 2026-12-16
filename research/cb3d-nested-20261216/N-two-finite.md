# N323. No two finite opposite limits on a short terminal approach

This note concerns an **exceptional** approach, including the actual real axial ray. It need not have any positive angular measure. Use the one-sheet setting of N301 with a nondegenerate full omitted continuum $L\Subset K^\circ$, $D=\mathbb C\setminus L$, signed coordinates $a=\rho+iz$, $t=-\rho+iz$, and the actual NRS-8 cosine and entire terms. Put $h=k/2$ and
\[
 V(a,t)=h^2+\frac1{4(t-a)^2}.
\]
Assume a proper finite active correspondence of degree $d\ge2$ in a whole outer chart collar as in NNT42-1. Along a simple arc ending at $a_*\in\partial L$ suppose:

* With remaining length $r$, $|a-a_*|\ge c r$ for a fixed $c>0$.
* The full multiset of opposite disk coordinates along the arc has a limit.
* Two distinct lifted roots can be followed continuously there, with their true determinations, and both tend to finite points of $D$.

These three conditions cannot hold together. In degree two the multiset condition is automatic if the last condition holds. The two limits need not be distinct. In using branches at isolated collisions it suffices that the actual determination be continuous and the two reduced germs be distinct at ordinary starts arbitrarily late.

## 1. Limiting true trace, including its rigidity

Fix the sign of the weighted cosine pair $Z^0=\sqrt{t-a}\,W(a,t)$ by a common anchor. Use test charts in $t$ on compacta of $D$. For every finite set of paths used to join them, $a$ is off the paths on a sufficiently late tail. The two root equations have respective profiles
\[
    Z_i(a,t)=Z^0(a,t)+s_i\sqrt{t-a}\,H(a,t),\qquad
    s_i\in\{1,-1\},\qquad (Z_i)_{at}=V Z_i,\quad i=1,2 ,
\]
where $H$ is the unweighted entire half-sum (the two planes plus the actual sine corrections). The signs and square roots are chosen using fixed tubes. Indeed a large loop of $t$ enclosing $L$ and the approaching $a$ changes both the square root and the cosine signs. More generally on any fixed loop of $D$ at late enough times the index about $a$ equals that about $L$, and the weighted cosine is unchanged by the NRS-8 character, determined on the large loop. Thus the limiting weighted cosine and its derivative use a single $t$ determination. Near the two finite limits $b_0,c_0$ take buffered disks, identical with identical frames if the limits coincide. The relative signs are fixed on the tail. Write $b,c$ for the selected roots and $b_1=b,b_2=c$.

The first profile has a limit $\Gamma_1(t)$ locally uniformly near $b_0$, with $\Gamma_1(b_0)=0$, and likewise $\Gamma_2(c_0)=0$. Both extend by continuation along every path of $D$ as a single-valued weighted cosine plus the indicated signed square-root term. For verification, on any fixed compact connected tube with a buffer joining the anchor, the first disk and the tests, the derivative $(Z^0)_t$ evolves by $d(Z^0)_t=V Z^0\,da$. Its primitive is bounded by a constant times one plus its sup there, integrating from $b$ where the true $Z_1=0$. Use a finite collection of connected test disks with bounded internal path lengths. The coefficient is bounded for late $a$. Gronwall with finite remaining length gives a uniform bound and convergence of the derivative. The zero at $b$ fixes the limit of the primitive since $b\to b_0$. This works also on compact path chains on either turn. The second zero then gives its claimed value.

On the exterior of a large disk, on each turn, each $\Gamma_i$ has the form
\[
 \Gamma_{i,\pm}(t)=s_i\sqrt{t-a_*}\exp(\pm h(t+a_*))
                              +O(\exp(C\sqrt{|t|})) .                \tag{1}
\]
Here $\pm$ indexes the two components. The sine correction has the indicated estimate by the compact real source. For the cosine, start at a fixed late low position with the compact-position bound in N303 and continue over the remaining low path and any radial test path with bounded turns. The bounded mixed potential, the just-proved bounded anchor and the two ordered factorials give the estimate also at the limit. In particular neither $\Gamma_i$ is confined to an affine line, by sending $t$ to infinity on the positive and negative real rays.

The following naturality property is essential. No continued $\Gamma_i$ extends along a path to any $\xi\in L\setminus\{a_*\}$ ending at a finite boundary point, with a holomorphic germ through the endpoint. Otherwise subtract the known half-sum, and transport the weighted cosine backwards to an ordinary late $a$ using the rectangular equation on the last low arc and a short test disk around $\xi$. Take the disk disjoint from that low arc. The data needed are the asserted limiting trace on this disk and the bounded trace on the low arc at an ordinary point of the terminal test path inside the disk. The integral starts at the limiting edge, which is legitimate by the finite path length and local convergence on the ordinary side. Its ordered series gives continuation in the full test disk, agreeing near the ordinary final leg by uniqueness. This yields continuation across $\xi$ at an ordinary anchor. As in NRS-4 and N285, move this anchor along a compact path of $D$ to the exterior, always separated from a smaller disk about $\xi$. The same rectangular formula, starting at an ordinary test point and the extended trace, transports the extension. Exchange the variables and undo the weight. This violates maximality of the first inward profile at an interior material point. The argument uses only fixed determinations along a terminal leg, not global continuity at a prime end.

## 2. A rational coincidence is impossible

Set
\[
           j(t)=h^2(t-a_*)-\frac1{4(t-a_*)},\qquad j'=V(a_*,t).
\]
There is no nontrivial open graph of distinct arguments in $D^2$ on which
\[
         \Gamma_1(b)=\Gamma_2(c),\qquad j(b)-j(c)=C                  \tag{2}
\]
for a constant $C$. Take its algebraic branch from the second equation over $b$, excluding the finitely many branch and exceptional values of this rational relation. We can continue along any path of $b$ in $D$ avoiding a finite set. Indeed the opposite argument cannot approach $a_*$ or infinity at a finite ordinary $b$, by the equation. A boundary crossing at any other point would give extension of the limiting trace there by the first equation, using the local inverse of the algebraic branch. Exclude also projections of critical points of either rational coordinate, again a finite set. This uses naturality, not a connectedness assertion about an intersection of complements.

In particular take $b$ out to the full large exterior. Both algebraic branches for $c$ near this end are single-valued. The one tending to $a_*$ would map the large exterior onto a set containing a punctured neighborhood of $a_*$ entirely in $D$, impossible since $L$ is a nondegenerate continuum. On the other branch
\[
                     c=b-C/h^2+O(b^{-2}).
\]
Use the growing component of (1) on the positive real ray. The two leading terms agree after division by the first to within $O(\exp(-h b/2))$. The quotient is analytic in $1/b$ at infinity, including the ratio of the chosen roots and the exponential of $h(c-b)$. Its coefficient of $1/b$ relative to its nonzero constant is $-C/(2h^2)$, forcing $C=0$. Then the exterior branch is $c=b$, hence identical along the original germ. At identical arguments equality of both profiles excludes the opposite signed half-sums by (1) or the entire identity theorem. Only the tautological same-profile diagonal remains.

## 3. A physical experiment at the scale of the remaining arc

Take ordinary starts $a_n$ on this arc with remaining lengths $r_n\downarrow0$. Follow the ordered reduced pair by ordinary Brownian motion in the low physical clock. Use small equal-radius closed disks about $b_0,c_0$ with buffers in $D$. Stop on the first exit by either opposite position, additionally stopping if $|a-a_*|\ge R r_n$ or after low time $T r_n^2$. Here $R,T$ are fixed sufficiently large. Away from the radial and time stops, the pair cannot be lost a.s. before leaving these disks. This is the two ordinary end prohibition of NRS-2 through NRS-4, applied at each start, and properness on compact subsets. The shrinking low ball remains in the required collar within $D$. Choice of $R,T$ can ensure that the opposite exit occurs with probability at least $.8$ for all large $n$: the loop argument of N311 from initial distance at most $r_n$ excludes reaching the large radius with high probability, and then disk exit time controls the time cutoff. Also the probability of approaching $a_*$ to within $\epsilon r_n$ before stopping can be made less than $.1$ by choosing $\epsilon$ small, by the logarithmic annulus bound and $|a_n-a_*|\ge c r_n$.

In this experiment
\[
 \int_0^{\tau_n}
 \big(|b-b_0|^2+|c-c_0|^2\big)\,\frac{d\langle a\rangle}{r_n^2}
                             \ \longrightarrow0
                            \quad\hbox{in probability}.             \tag{3}
\]
The supremum of each difference need not tend to zero. To prove (3), rescale by $u=(a-a_*)/r_n$, passing to any subsequence and then to convergence of starting positions and local Hausdorff convergence of the closed complements. One may use bounded larger balls and uniform convergence of the distance functions there. If the starts approach the scaled complement, all remaining rescaled time is negligible by the same loop and disk argument. Otherwise let $G$ be the component of the limiting open set containing the limiting start (use a ball of radius $2R$). On its compact subsets the elementary symmetric functions of the $d$ opposite **disk** coordinates are bounded and holomorphic at this scaling for all large $n$. Pass to normal limits. These limits are constant: on a fixed smaller ball around the starting point the original approach arc contains a connected portion traveling a fixed scaled distance toward its end, and the full multiset has the given limit all along those portions. The limiting points have an accumulation point inside the ball, so use holomorphic uniqueness. On compact subsets of $G$ each labeled position initially near $b_0$ or $c_0$ therefore stays near its own limit by continuity and separation of the finitely many different limiting values.

For fixed $\delta>0$ and paths before reaching scaled distance $\delta$ to $L$, with $|u|\le R$, the visited portion is contained in a common compact subset of $G$ for all large $n$, if the start is at distance $>2\delta$. Indeed the path has limiting clearance at least $\delta/2$ for those $n$, so lies in that component with fixed clearance in the larger ball. From the first such near approach onwards the remaining rescaled clock tends to zero in probability as $\delta\downarrow0$, uniformly by the loop test and a small disk exit bound, even if stopped earlier. This proves (3). This argument allows arbitrary ramification of the finite correspondence.

## 4. The first variation and its obstruction

Use a common fixed test $T_0$ for $Z^0$. Write $Z_i(a,t)=F(a)+M_i(a,t)$ with $F=Z^0(a,T_0)$ and define
\[
 L_i(t)=s_i\partial_a(\sqrt{t-a}\,H(a,t))|_{a=a_*}
              +\int_{T_0}^{t}V(a_*,v) Z^0_*(v)\,dv ,
\]
where $Z^0_*$ is the limiting weighted cosine. The derivative here holds $t$ fixed. Use the chosen tubes. In particular $L_i'=V(a_*,t)\Gamma_i(t)$. At the ordinary exit in §3, uniformly on smaller buffered test disks, one has
\[
 M_i(a,t)=\Gamma_i(t)-F_*+(a-a_*)L_i(t)+o_{\Pr}(r_n),
              \qquad F_*=\lim_{\rm arc} F .                          \tag{4}
\]
This formula does not assert the corresponding first variation of $F$.

Indeed along the initial arc one has $\partial_a M_i=s_i\partial_a(\sqrt{t-a}\,H)+\int_{T_0}^t V(a,v) Z^0(a,v)\,dv$ by the mixed equation, with uniform convergence to $L_i$. The remaining length gives (4) at the start. On the experiment the test derivative $(Z^0)_t$ differs from its initial value by $o_{\Pr}(1)$ uniformly on compact buffered tests and at all times. To justify this, take a bounded connected open union of finitely many buffered test disks enclosing the required paths, including paths from the first root disk to the anchor. One may take a simply connected thin neighborhood of a finite tree connecting the disks, using a single disk in the coinciding case. Use the area norm of the derivative there. By integrating from $b$ on fixed compact inner paths and then on radial segments in each disk, the primitive has norm bounded by $C(1+\|(Z^0)_t\|)$. The compact paths use area mean bounds for the derivative, and the radial integration from a disk center is bounded on the holomorphic area space by the Taylor coefficient formula. The bounded coefficient equation $d(Z^0)_t=V Z^0\,da$, stopped at an enlarged norm bound, and the clock cutoff give expected squared maximal increment $O_T(r_n^2)$. This removes the extra cutoff with probability tending to one. The initial larger tests can be chosen compactly inside the domains of §1.

Since $Z_1(a,b)=0$, the remaining additive constant of $Z^0$ differs from the limiting one by at most $C |b-b_0|+o_{\Pr}(1)$ uniformly, using the derivative bound and the smooth signed term. Thus the squared norm of $\partial_a M_i-L_i$ integrated against $d\langle a\rangle/r_n^2$ tends to zero in probability by (3). Apply the stopped isometry to the difference integral in $a$, first at an arbitrarily small bound on the rescaled bracket, using area norm on buffered smaller disks and then mean inequalities. This proves (4). The integral uses holomorphic differentials, with no drift in the planar clock.

Choose the disk radii before the experiment as follows. In small bidisks consider the analytic coincidence set $\Gamma_1(b)=\Gamma_2(c)$ at $(b_0,c_0)$. Neither projection on a one-dimensional branch is constant by (1). In the same-disk same-profile case divide the vector difference by $b-c$, excluding the tautological component. Then an intersection with the diagonal requires $\Gamma_1'(b)=0$. For any isolated extra points or intersections away from the center, shrink by local analytic structure. Each remaining curve passes through the center. Away from the center it has regular local graphs with both derivatives nonzero after shrinking, by local parametrization. Distinct profiles at an identical argument cannot coincide identically by (1) and the signs. Consider also the scalar test
\[
           \det(\Gamma_1'(b),L_1(b)-L_2(c))=0.                      \tag{5}
\]
No curve kept above can obey it identically. In fact write $c=\phi(b)$ on a regular subarc, $\Gamma=\Gamma_1(b)=\Gamma_2(\phi(b))$, $M=L_1(b)-L_2(\phi(b))$. Then
\[
          M'=(j(b)-j(\phi(b)))'\,\Gamma .
\]
Consequently (5) gives $(\det(\Gamma,M))'=0$. The constant is zero by continuation to the center where $\Gamma=0$. Since $\det(\Gamma,\Gamma')$ cannot vanish identically by (1), the two determinants force $M=0$, so $j(b)-j(\phi(b))$ is constant. This contradicts §2. Thus for sufficiently small fixed disk radii the exit boundary has no such simultaneous point. This uses only local analytic sets with the indicated finite data, not jets of the actual wall at the missing point.

Select exits with $|a-a_*|\ge\epsilon r_n$ and (4) with relative error tending to zero, possible by §3. Take a convergent subsequence of the two exiting positions. At the limit the profiles coincide by subtracting the two actual zero equations. In the identical-profile case use also the divided difference, since the error in (4) is holomorphic with buffers and the same $M_i$ is used for both arguments. Distinct lifts have unequal positions there a.s. by polarity. The limiting point must therefore be on a retained regular graph. Near it
\[
 \Gamma_1(b)-\Gamma_2(c)+(a-a_*)[L_1(b)-L_2(c)]=o(r_n).
\]
A nonzero component of $\Gamma_2'$ first gives $c-\phi(b)=O(r_n)$. The determinant with $\Gamma_1'(b)$ then cancels the linear term of the profile difference since $\Gamma_2'(\phi(b))$ is collinear with $\Gamma_1'(b)$. Division by $a-a_*$ yields (5) at the exit limit, the contradiction.

This argument is conditional on the stated arc, multiset limits and finite opposite values. In particular it gives no general assertion of convergence along a prescribed diameter of the chart. The two physical signs are used for independence of the limiting pair, the pure exterior expansion in (1) is used to rule out rational deck relations, and the mixed potential enters both (4) and the exact rational function $j$. Neither angular a.e. stopping alone nor an analogous statement for smooth auxiliary mixtures is used.
