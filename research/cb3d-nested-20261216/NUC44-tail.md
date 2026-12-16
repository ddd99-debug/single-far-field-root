# NUC44-5. No transient ordinary companions on bounded-trace Brownian tails

Assume the one-sheet axis-meeting Green case with $L\Subset K^\circ$ and the genuine two physical entries as in NUC44-2. No lower bound on the Green height of ties and no finite-list assumption are used. Take the ordinary first-projection Brownian path $a$ in $D$, stopped on $L$. Fix the opposite anchor $T_0\in D$, and a determination of $F(a)=Z^0(a,T_0)$ in the final collar. On the event $F$ is bounded along a final path interval, the following holds almost surely.

* In every fixed compact opposite test $Q\subset D$, there is **at most one** actual reduced opposite root over $a$ at every sufficiently late path time. This includes distinct transient roots, without a positive-price or survival hypothesis on those roots.
* At almost every corresponding input angle the same exclusion holds throughout each fixed Stolz cone sufficiently close to its vertex. The late cutoff can depend on $Q$, aperture and angle.

In particular this applies on ordinary losses in NLT43-4. There the one surviving root and its cone graph occupy the whole eventual compact allowance. Other possible roots must leave each compact test towards the excluded continuum or infinity. The bounded-trace hypothesis here is a condition on the projected history, **not** an assertion that all low-charge histories of the actual problem meet it.

## 1. Ordinary angular limits and profiles

The bounded-trace event implies a finite limit along the path almost surely, by localization of a bounded complex local martingale on the final interval. Work in physical Brownian time and fix a compact opposite disk-and-path system at positive distance from $L$ as in NUC44-2. On the tail, $a$ is disjoint from it. The weighted cosine in the test coordinate $z$ has derivative $P=(Z^0)_z$ with
\[
                 dP=V(a,z)(F+M^0)\,da,\qquad
                  M^0(a,z)=\int_{T_0}^{z}P(a,\xi)\,d\xi .
\]
Use the primitive bound and stopped Hilbert maximal inequality of NUC44-2 §2 with $F$ as bounded forcing. The derivative, and hence the normalized primitive, have finite limits uniformly on smaller compacta. Countable compact systems, buffer sizes and restarts suffice. One may choose test paths with the desired determinations, including both turns. The same estimates give convergence of the normalized profiles $M_i$ for each physical mark.

For clarity about conditioning, the finite-limit event and each terminal evaluated value in a fixed cap determination are tail data of projected Brownian motion. Use the tail zero-one argument of NLT43-1 §2 in the disk chart and the cone test of NLT43-4 §3. For almost every angle with this event, $F$ and all the compact normalized profiles have the very same limits throughout fixed nontangential cones. This uses the analytic maps on the underlying first-projection cap, independently of any root graph. For determinations, choose countably many simply connected outer caps and fixed determinations on each, taking both signs as needed; the projected Brownian tail is in one of them. Equivalently one can apply the tail argument to the limits of these fixed maps themselves.

At Lebesgue almost every terminal angle $\eta$, in the disk coordinate $x=e^{-t+i\theta}$ with $|x-\eta|\le C t$, one has
\[
             |\psi'(x)|=t^{o(1)},\quad
   |\psi(x)-a_*|\ \ge\ \operatorname{dist}(\psi(x),L)\ \gtrsim t^{1+o(1)} .
                                                                    \tag{1}
\]
Here $\psi$ is the inverse uniformization and $a_*=\psi(\eta)$ the angular limit. The first line of NCY43-02 (1) for Lebesgue measure uses only the harmonic gradient estimate for $\log|\psi'|$ by distortion, followed by its exponential moment estimate and Borel-Cantelli. The second inequality follows by Koebe on an ordinary disk of radius comparable to $t$ in the collar. In particular the image of the last radial arc to $\eta$ has length at most $t^{1-o(1)}$. A final transverse segment to any point of the fixed cone has this bound too, using an enlarged fixed cone. Projected harmonic measure from any fixed start is absolutely continuous with respect to Lebesgue measure.

Use that radial arc to identify the limiting profiles $\Gamma_i$. It is rectifiable, $F$ is bounded there, and §4 of NUC44-2 gives all the profile properties of NUC44-1, including naturality, plane growth and the primitive relations $K_i'=j'\Gamma_i$. No assertion of naturality is being inferred from a stochastic path alone. Formula (1) of NUC44-2 holds throughout the fixed cone with $o(|a-a_*|)$ remainder by (1) above and the deterministic arc bound. The two-root exclusion there follows from NUC44-2: a sequence of compact pairs would give bounded scaled disks of radius at least a constant times $|a-a_*|$ and a nonconstant normal limit, whereas along the connected cone arcs the trace converges. In detail from each point run towards the vertex on the indicated segment and radial path until leaving a smaller relative disk about the point; use the identity argument of NUC44-2 §3. This needs neither a globally rectifiable physical boundary nor a bound on the number of untested roots.

## 2. The stochastic first variation at all late path times

The Brownian path itself need not stay in any fixed cone. Use physical time $u$ up to the terminal time $\tau$. It is finite almost surely for the Brownian motion hitting the nondegenerate continuum, or by the bounded final collar and finite Brownian clock there. For every fixed sufficiently small $\epsilon>0$, eventually
\[
           |a_u-a_\tau|\ \ge\ \operatorname{dist}(a_u,L)
                                \ \gtrsim\ (\tau-u)^{1/2+\epsilon}.   \tag{2}
\]
Indeed at the first hit of distance $\delta=2^{-m}$ use the continuum-loop estimate of NUC44-2 §2 in a disk of radius $\delta^{1-\alpha}$ at that stopping point, with $0<\alpha$ small. Failure to hit the continuum before leaving costs at most $C\delta^{c\alpha}$ by iteration over the intervening annuli. The time to leave the disk exceeds $\delta^{2-3\alpha}$ with probability at most $C\delta^\alpha$ by the mean exit time. Borel-Cantelli on these first hits gives $\tau-u\le C\operatorname{dist}(a_u,L)^{2-3\alpha}$ at all sufficiently late times, proving (2) on taking $\alpha$ small enough.

Put $J_a(z)=\int_{T_0}^z V(a,\xi)\,d\xi$ and
\[
 B_i(a,z)=s_i\partial_a(\sqrt{z-a}H(a,z))
                  +\int_{T_0}^z V(a,\xi) M^0(a,\xi)\,d\xi .
\]
Then $dM_i=(B_i+J_a F)\,da$. At the endpoint $B_i$ tends to the same $K_i$ obtained along the radial arc, and $J_{a_\tau}=j(z)-j(T_0)$. On stopped compact systems both $B_i$ and $J_a$ are continuous conformal martingales against $da$ with bounded Hilbert integrands. For $B_i$ this follows by differentiating the displayed compact-test integrals, using the bounded derivative of $V$ there and $dM^0=\int_{T_0}^z V(a,\xi)(F+M^0(a,\xi))\,d\xi\,da$. No estimate on $F'$ is needed.

We give explicitly the integration estimate used with random terminal values. If $R$ is a Hilbert-valued martingale with bounded Brownian integrand and $A$ scalar of the same kind, then almost surely, simultaneously for all times $u<v$ of a fixed bounded interval,
\[
         \left\|\int_u^v R_s\,dA_s-R_v(A_v-A_u)\right\|
                                   \lesssim_\epsilon |v-u|^{1-\epsilon}.
                                                                    \tag{3}
\]
For a dyadic interval $[u,v]$ use first $R_u$ instead of $R_v$. The maximal martingale inequalities for increments of $R$ and then for the integral give $p$-th moment bounded by $C_p|v-u|^p$ for arbitrarily large $p$. The same argument for each separate increment gives the usual Hölder bounds of exponent $1/2-\epsilon/3$. Summation over dyadic intervals and Borel-Cantelli give the integral error bound with exponent $1-\epsilon$ on all dyadic intervals. Split any interval into maximal contained dyadic intervals, at most two at each scale, and sum these errors. The change from each left endpoint coefficient to $R_v$ adds at most a constant times $|v-u|^{1/2-\epsilon/3}$ times the sum of dyadic lengths to power $1/2-\epsilon/3$, which also suffices. Continuity handles the two endpoint remainders. The estimate is pathwise and involves no anticipative integral. Use countably many norm and clock localizations and the mean bound on smaller test disks.

Apply (3) first with $R=B_i$, $A=a$, then with $R=J_a$, $dA=F\,da$. The latter integrand is bounded after localization. This yields
\[
 M_i(a_u,z)=\Gamma_i(z)+(a_u-a_\tau)K_i(z)
                 +(j(z)-j(T_0))(A_u-A_\tau)
                 +O((\tau-u)^{1-\epsilon}).                         \tag{4}
\]
By (2) this gives the required first variation of NUC44-2 on **every** sequence $u\uparrow\tau$, even on tangential excursions. Now apply NUC44-2 with $N_u=A_u-A_\tau$. The trace has a limit on the connected Brownian tail. If pairs occurred arbitrarily late, their scaled local disks would have a nonconstant normal limit, contrary to convergence on the connected path segments exiting those disks. This proves the first assertion.

The proof concerns ordinary projected Brownian law. On a charged lift, projection and time change up to the actual lifetime are those of that Brownian motion up to an earlier stop. If the projection itself reaches its ideal boundary, the entire preceding terminal path is present, so its exceptional null sets remain null under restriction to the lifted event. In particular this covers NLT43-4 without assuming that every input reaches its boundary or that all other germs survive there.
