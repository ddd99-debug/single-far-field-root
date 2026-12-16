# NUC44-2. Local persistence, clearance and the impossibility of a constant scaled trace

Use the one-sheet signed continuation of NNT42-1, allowing arbitrarily low ties and arbitrary total charge. First assume $L\Subset K^\circ$, so N323 §1 gives the natural limiting profiles as soon as the anchor trace remains bounded along a finite-length approach. No uniform annular correspondence is assumed. The following local argument also applies if one has the profile properties of NUC44-1 and the ordinary two-loss prohibition on the small disks in question.

Let $a_n\to a_*\in L$, $x_n=a_n-a_*$, and suppose at those points two distinct reduced true joint roots have opposite positions $b_n,c_n$ in a fixed compact subset of $D$. Use ordinary starts, or arbitrary close perturbations through the two local normalizations preserving all errors below. In particular one need not select the same two germs from one $n$ to the next. Pass to subsequences with limits $b_0,c_0$. On fixed buffered opposite disks at these limits, joined to a common anchor $T_0$ by fixed compact tubes in $D$, write
\[
 Z_i(a,t)=Z^0(a,t)+s_i\sqrt{t-a}\,H(a,t)=F(a)+M_i(a,t),\qquad
                   F(a)=Z^0(a,T_0).
\]
This is the convention of N325, with $Z^0$ the weighted cosine and $s_i=\pm1$ constant for each local determination. In coincident disks take identical frames for the square roots. Pass to a fixed choice of signs along the sequence. On the small $a$ disks avoiding the test tubes the determinations use continuations along actual paths; there is no requirement that a full neighborhood of $a_*$ be in $D$. Suppose
\[
 M_i(a_n,t)=\Gamma_i(t)+x_n K_i(t)
       +(j(t)-j(T_0))N_n+o(d_n),\quad
 d_n=\max(|x_n|,|N_n|)\to0 ,                                         \tag{1}
\]
with the analytic data of NUC44-1, uniformly with buffers. Here $N_n$ is a two-entry column. The data are assumed uniformly bounded on the compact test tubes at the starts. Pass to limits $x_n/d_n\to w$, $N_n/d_n\to n_0$, with $\max(|w|,|n_0|)=1$. The root equations give $\Gamma_1(b_0)=\Gamma_2(c_0)=-F_0$ and $F(a_n)\to F_0$ on the chosen sequence.

**Conclusions.** One has $\operatorname{dist}(a_n,L)\ge c d_n$ for some $c>0$. On a whole low disk of radius $c' d_n$ at $a_n$ both selected roots admit continuation on short ordinary paths in compact opposite disks and $F$ is uniformly bounded there. The scaled anchor traces on such disks have **no constant subsequential holomorphic limit** on any open neighborhood of the center. In particular two finite opposite positions, even only on a sequence, are impossible whenever this first variation holds and the trace has a limit along a connected approach arc containing the sequence. No other roots need have a limit, be unramified or even have continuations to the same scale.

## 1. A local exit test

Choose small closed disks about $b_0,c_0$ by the last paragraph of NUC44-1 for $(w,n_0)$. Use the divided coincidence test on an identical-profile identical-disk comparison. An ordinary path starting at $a_n$ of length $o(d_n)$ cannot cause either root to exit its disk before the end of the path. This assertion is uniform over such paths in $D$ along which the two ordinary inverse graphs are continued.

Indeed use the mixed derivative equation for $(Z^0)_t$ as in N325 §1. On the compact system of buffered test disks the primitive $Z^0$ is bounded by $C(1+\|(Z^0)_t\|)$ since its value is known at the first true root. Take a bounded connected system with uniformly bounded internal path lengths, such as a thin neighborhood of a finite tree. The bound holds for the sup norm, or on smaller disks by using a buffered area norm. Thus on the paths in question $Z^0,(Z^0)_t,F$ stay bounded by Gronwall. Moreover
\[
 \partial_a M_i(a,t)=s_i\partial_a(\sqrt{t-a}\,H(a,t))
                       +\int_{T_0}^t V(a,z) Z^0(a,z)\,dz              \tag{2}
\]
is bounded there. Consequently (1) holds at a supposed exit with the same $x_n,N_n$ and $o(d_n)$ error.

Pass to a limit of exiting positions $b',c'$ on the chosen boundary. Subtracting the two actual root equations gives coincidence there. In the identical case divide by the difference of the true positions first; the error remains $o(d_n)$ locally with buffers by Cauchy, so the limiting point lies on the divided coincidence set. One may restrict paths to avoid the countable critical and intersection values. For a collision at an exit use the divided identity by continuity. By the choice of disks the limiting solution lies on a single regular graph $c'=\varphi(b')$ and the two vector derivatives are nonzero. With exiting positions $b_n',c_n'$ one nonzero scalar derivative gives $c_n'-\varphi(b_n')=O(d_n)$. In
\[
 \Gamma_1(b_n')-\Gamma_2(c_n')+
   x_n[K_1(b_n')-K_2(c_n')]+[j(b_n')-j(c_n')]N_n=o(d_n)
\]
take the determinant with $\Gamma_1'(b_n')$. The first difference contributes $O(d_n^2)$ by collinearity along the coincidence graph. Division by $d_n$ contradicts the nonsingular exit test of NUC44-1. This argument also gives some fixed $\epsilon>0$ such that no exit is possible up to lengths $\epsilon d_n$ for all large $n$, since otherwise one can choose a length-$o(d_n)$ sequence.

While the opposite positions stay in the closed disks, there is no loss over a compact subpath of $D$ avoiding exceptional inverse values. The reduced analytic set is closed on this product and locally finite over the base with no vertical component. By ordinary proper local normalization one can continue to the end or to a lateral exit. Paths avoiding the countable exceptional values suffice: approximate any desired short straight segment in an ordinary disk by a polygonal path of arbitrarily small extra length avoiding that set. For example use a generic intermediate vertex, excluding countably many lines. These facts give the asserted local trace bound once clearance is proved.

## 2. Clearance is a conclusion

If $\operatorname{dist}(a_n,L)=o(d_n)$, start ordinary planar Brownian motion in the $a$ coordinate at $a_n$, continuing the selected true pair up to the first opposite exit, the hit of $L$, or a time $T_n d_n^2$, with $T_n\downarrow0$ sufficiently slowly. With probability tending to one the unrestricted motion hits $L$ by this time while remaining at distance $o(d_n)$ from $a_n$. For instance first compare the distance of the start to $L$ with an intermediate radius $R_n=o(d_n)$ much larger than that distance. The continuum crosses all annuli from twice the distance to $R_n/2$, so the planar loop estimate used in N311 gives probability $o(1)$ of leaving the disk of radius $R_n$ before hitting $L$. The mean exit time of that disk is $O(R_n^2)$; choose $T_n\gg(R_n/d_n)^2$. The estimates below may include that disk exit as another stopping rule.

Up to the indicated stops, (1) persists with the same initial coefficients and error $o_{\Pr}(d_n)$ uniformly on smaller buffered disks. To see this, use the area norm of $(Z^0)_t$ on the fixed compact test system, with $T_0$ and the two root disks well inside. The primitive bound follows by the fixed paths from the known root, the area mean estimate on compact interior paths, and the bounded holomorphic primitive operator on a disk, as in N323 §4. One can take a finite collection of overlapping buffered disks and the sum of their area norms, joining their centers by compact interior paths. Stop at a large fixed derivative norm. Then $d(Z^0)_t=V Z^0\,da$ and the stopped squared maximal inequality imply a squared expected increment bound $O(T_n d_n^2)$, so the additional norm stop is negligible. Applying the same estimate to (2) yields the desired $o_{\Pr}(d_n)$ for $M_i$, including on the smaller disks by the mean bound. The complex derivatives give holomorphic stochastic integrals with no extra drift. Neither the low trace nor its derivative was estimated by dividing by a vanishing difference of roots.

The deterministic exit contradiction of §1 applies on a sequence of exits with these small errors. Thus the probability of an opposite exit first tends to zero. But hitting $L$ first with both ordinary continuations in the test disks has probability zero at each ordinary start, by NRS-2 through NRS-4 as in N323 §3. In particular equal limiting physical positions cannot bypass this result: two distinct normalized inverse germs continued over the same low motion have distinct opposite endpoints almost surely by applying point polarity to their difference on the fiber product. The mixed equation has a common anchor trace and separated regular remainders; its extension would violate the first-inward maximality at a point of $L\Subset K^\circ$. This contradiction proves clearance and $w\ne0$.

## 3. Propagation of a constant scaled limit to a forbidden circuit

Suppose the scaled limit of $F$ at the starts is the constant $F_0$ on some open neighborhood. The boundedness of §1 and holomorphic uniqueness give this convergence on smaller compacta of the full local scaled disk. We will move the starts around the circle of scaled radius $|x_n|/d_n$ centered at $a_*$. It is important not to assume an existing full collar. During this procedure the possible limiting first variations at the new centers are
\[
       (w',\,n_0+F_0(w'-w)),\qquad |w'|=|w|>0 .                      \tag{3}
\]
The profiles $\Gamma_i,K_i$, signs and limiting opposite positions remain the same.

For these data the positive lower bounds on the scaled clearance and local persistence radius in §§1–2 can be taken uniformly at all prospective starts satisfying (1) with $d_n$ as the reference scale and normalized states approaching the compact set (3). Indeed, if the infimum were zero, choose violating starts by diagonal selection approaching that compact set with errors $o(d_n)$, positions tending to $b_0,c_0$, and initial profile and derivative bounds uniform on the fixed buffers. Pass to a limiting state in (3) and repeat §§1–2, which only require a nonzero state. For persistence in preassigned small opposite disks use the exit test on smaller disks at the limiting state. A uniform bound for $F$ on the resulting low disks follows from the primitive estimate in §1, using fixed initial derivative bounds. All constants here are local to the chosen limiting data.

Take a mesh with a fixed finite number of steps along the indicated circles, of successive distances much smaller than those two uniform radii times $d_n$. Perturb each next target by $o(d_n)$ to an ordinary point and reach it by a path in the preceding disk of controlled length avoiding the countable exceptional values. Use local planar disks with ample overlap. On each step both roots persist and stay near their respective limits: on the preceding disk $F\to F_0$ uniformly in the scaled compact neighborhoods used and $M_i\to\Gamma_i$ by (2). Each $\Gamma_i(t)+F_0$ has an isolated zero at its specified center, so continuity from the preceding lift forces convergence to that center throughout the path. The compact test derivatives change by $O(d_n)$ on each step, by the mixed equation. At the new point integrate (2) along the short path. The integrand has uniform limit
\[
                       K_i(t)+(j(t)-j(T_0))F_0 ,
\]
since $(Z^0-F)_*$ is the normalized limiting trace and $F\to F_0$. This gives exactly (1) with the updated state (3) and $o(d_n)$ errors. There are only finitely many steps. The new disk has the same type of trace bound by §§1–2, and the constant limit propagates to it by normal convergence and the overlap, using the incoming determination. A sign picked up on a hypothetical completed circuit is irrelevant.

Induction provides ordinary disks of the uniform relative size at all mesh points. These disks cover the entire circle of radius $|x_n|$ around $a_*$ in $D$ for large $n$. This contradicts connectedness and nondegeneracy of $L$, since $a_*\in L$ and there is a point of $L$ at fixed positive distance. This proves the nonconstant-limit assertion. If $F$ has a limit along a connected arc ending at $a_*$ and containing the starts, take an initial subarc leaving a smaller relative disk about each start. Such an exit occurs since $|x_n|/d_n$ is bounded below. These subarcs give scaled sets with accumulation points in the ordinary disk and the same limiting value of $F$ on them. Identity forces a constant normal limit, impossible.

## 4. An immediate application beyond N323

Suppose the anchor trace $F$ is bounded on a finite-length approach to $a_*$; write $r$ for remaining length and assume $r^2=o(|a-a_*|)$ on a selected sequence. In (1) one can take
\[
             N_n=\int_{a_*}^{a_n} F(a)\,da
\]
along the approach. Indeed propagate the mixed equation on every fixed compact opposite test tube from its known trace at $T_0$, with the bounded forcing $F$. The derivative of the weighted cosine converges with error $O(r)$ and the normalized primitive $Z^0-F$ does also. Integration of (2) gives error $O(r^2)$ after the two first-order terms in (1), with $K_i'=j'\Gamma_i$. The estimates on the large exterior and naturality are exactly those of N325 §1: the compact anchor input is bounded, so the last low arc and the large opposite path cost $\exp(C\sqrt{|t|})$ by the two ordered factorials after subtracting the plane. If the normalized limiting trace through-extended elsewhere on $L$, transport it back on the last low arc using $F$ as the bounded forcing and then to a fixed exterior anchor by the mixed equation. This would violate interior first-inward maximality. These arguments require no interior analytic coordinate profile for any other active root.

Consequently if $F$ has a finite limit along that arc, two true opposite roots in any fixed compact of $D$ at the selected points are impossible. A limit of the full root multiset is unnecessary. In particular N323 follows under its short-arc hypotheses even after deleting the proper correspondence and multiset assumptions, since following just one continuously convergent compact true root on the arc gives bounded $F$ and a finite limit by the primitive argument of N323 §1. This uses both actual signs through the determinant obstruction in NUC44-1.
