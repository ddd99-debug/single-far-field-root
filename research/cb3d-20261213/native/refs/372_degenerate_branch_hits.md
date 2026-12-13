# A finite count from the Taylor polynomials at all contacts on one continued path

Use one original three-dimensional sound-soft plane and a proper real analytic embedded curve \(\gamma\). Suppose the single measured total-field germ continues from the positive and negative ends to respective real analytic tubes about the two closed half-curves, giving \(V_+\) and \(V_-\). Their middle germs differ, and each has nonzero value there. These are the hypotheses of the [two-ended path theorem](./resume-two-ended-analytic-path-count-12.md), before any simple-root assumption.

Let \(Z_+\) and \(Z_-\) be the finite sets of positive and negative real parameter zeros of the corresponding \(V_\pm\circ\gamma\). For \(z\in Z_\pm\) write \(P_z(h)\) for the lowest-degree nonzero homogeneous Taylor term of \(V_\pm(\gamma(z)+h)\), and define
\[
 \lambda_z=\#\{H\subset\mathbb R^3:\ H\text{ is a two-dimensional vector plane and }
                                        P_z|_H\equiv0\}.
\]
In particular \(\lambda_z=0\) when the spatial Taylor polynomial has no real linear factor. It can be computed from the one measured germ, using its local Cartesian derivatives.

**Theorem.** The total number of distinct original CB materials which give the prescribed column is at most
\[
               \sum_{z\in Z_+\cup Z_-}\lambda_z
             \ \le\ \sum_{z\in Z_+\cup Z_-}\deg P_z
             \ \le\ \sum_{z\in Z_+\cup Z_-}
                    \operatorname{ord}_z(V_{\operatorname{sgn}z}\circ\gamma).       \tag{1}
\]
There is no transversality or nondegeneracy assumption on the field or its path zeros. The length of a strictly nested chain, counting materials, is at most
\[
       \max_{\pm}\#\{z\in Z_\pm:\lambda_z>0\}.                         \tag{2}
\]
Consequently a single allowed parameter on each side excludes every strictly nested pair even if the corresponding field zero has arbitrary order. An attainable datum with sum one in (1) determines a unique original obstacle.

**Proof.** Nonvanishing of the incident modulus at infinity and outgoing decay exclude roots on both distant tails. Nonvanishing at the middle and the analytic one-variable identity theorem give finiteness on the remaining compact intervals. The full Helmholtz germ cannot vanish identically at any point, since continuation in its tube would contradict the measured tail. Thus all \(\deg P_z\) are finite.

The physical total of a realizer \(A\) would identify the two middle germs if its closed material missed the curve. If it met only the middle, continuity from a tail would make the corresponding middle value zero. Thus at least one signed path extremum is available, the positive maximum parameter of its intersection with the curve or the negative minimum. At that extremum \(z\), the approaching arc from the corresponding far end belongs to the true one-body fluid. Rellich and continuation there identify its total with the indicated \(V_\pm\); continuity makes \(z\) a counted zero.

At \(x=\gamma(z)\) the same continued field vanishes on the whole local wall of \(A\), since it is analytic throughout a small ball and agrees with the genuine total on its connected local fluid side. A smooth curve in the wall through \(x\) with any specified tangent vector \(v\in T_x\partial A\) has the form \(x+sv+O(s^2)\). The coefficient of \(s^{\deg P_z}\) in the Taylor expansion of the continued field there is \(P_z(v)\). Thus \(P_z\) vanishes identically on the real tangent plane.

If two distinct realizers assign the same signed extremum \(z\), the curve from its indicated far end approaches \(x\) entirely in their unbounded common fluid. Hence \(x\) lies in their exposed boundary intersection. For distinct original matching materials the exposed-contact theorem forces their tangent planes there to be distinct and transverse; a same-normal contact would identify the complete materials, and an opposite-normal contact is impossible. This conclusion also holds for a tangent approach of \(\gamma\). The realizers assigning \(z\) thus inject into the \(\lambda_z\) possible tangent planes through \(x\). Each real plane in this definition is the kernel of a real linear form, which divides the complex polynomial \(P_z\): put the plane at \(h_3=0\) by a real linear coordinate change and use polynomial uniqueness in the two real variables there. Distinct such planes give pairwise nonassociate linear factors. Their number is bounded by \(\deg P_z\). The restriction to \(\gamma\) vanishes to order at least this spatial degree. These facts prove (1). [Exposed-contact theorem, part 1](./pharos/facts/e069ec44db95bf21.md)

For a strictly nested chain choose a signed extreme of its innermost member. Every successive larger open material contains the preceding extremal point in its interior, so its farthest contact of the same sign advances strictly toward that end of the parameter line. Each resulting signed root supports an actual wall plane and has \(\lambda_z>0\). This proves (2). The proof counts possible physical first contacts from one true incident plane and requires no continuation through a competing wall.
