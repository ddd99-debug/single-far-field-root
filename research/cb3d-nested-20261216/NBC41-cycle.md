# NBC41-06. Exact cancellation of all closed through transfers on a genuine singular component

Use a finite connected diagram of the physical through steps of NBC41-01. Here the trace limits need not be finite. Keep compact terminal charts and initial regular terms but take an **ordinary interior point**, not the terminal point, as common lower integration limit. Work almost surely on the specified terminal events. All coordinates are analytic functions $x_i=f_i(x)$ through the endpoint after composition on a tree, $f_0(x)=x$. A closed walk gives the identity coordinate germ, since the actual paths agree on a terminal segment and are nonconstant. Use the same local determination of the trace at a vertex whenever it recurs, lengthening the signs on its incidences as necessary.

For a general one-input regular equation of NSC22-01 the same argument works when each input is genuinely nonextendible and the through-coordinate relations hold. A single unknown two-entry trace per vertex and scalar analytic kernels are essential here.

## 1. An operator identity, with no bounded terminal states assumed

Restrict (1) of NBC41-01 to each edge in this common parameter and solve in either direction. The change of variable to $x$ is analytic and invertible. The map carrying input $U$ at one end to the input at the next has form
\[
               U\longmapsto c U+A(x)+\int_{x_0}^x K(x,t)U(t)\,dt .
\]
Here $c$ is a nonzero scalar, $A$ an analytic pair and $K$ a scalar kernel, both through the terminal disk. The lower limit $x_0$ is an ordinary common point chosen sufficiently late. This is the usual Volterra resolvent as in NBC41-03, using the compact histories to change the regular terms, with no uniformity in the word length needed. A closed walk has the same form by composition.

For almost every terminal of this diagram the closed transfer is exactly the identity **on arbitrary inputs**, not just on the actual germ. Indeed its fixed input satisfies
\[
               (1-c)F(x)=A(x)+\int_{x_0}^x K(x,t)F(t)\,dt.            \tag{1}
\]
If $c\ne1$ the second-kind equation continues $F$ through the terminal disk, contrary to nonextension. Suppose $c=1$ and $K$ is not the zero germ. Let $l$ be the order of vanishing along the diagonal, so $\partial_1^l K(x,x)$ is not identically zero. Differentiating (1) $l+1$ times gives
\[
    0=A^{(l+1)}(x)+\partial_1^l K(x,x)F(x)
                        +\int_{x_0}^x\partial_1^{l+1}K(x,t)F(t)\,dt .
\]
The coefficient of $F$ is nonzero at the terminal point almost surely. Here all initial ordinary elements, common lower limits and compact histories can be chosen from countable data: take a common rational interior base in a simultaneous inverse element, reached by an ordinary continuation chain, and take the regular remainders with the histories there. A point on the actual sample path may be connected to such a chart by a short ordinary segment. Equality of continuations on a common germ and the countable rational chart argument of N262 suffice. In particular this coefficient is not being recentered by an unknown boundary value before using point polarity. Avoiding the discrete zeros, choose a still later lower limit, absorbing the compact intervening path into the analytic term. The resulting second-kind equation again continues the trace, impossible. Thus $K=0$ and (1) also gives $A=0$.

For the one-sheet domain, nonextension here follows from the true full-profile maximality in NBC41-01. In applying the argument to a word of marked graphs the sign at a returned vertex is that of the original local determination, since the projection and actual germ agree on an ordinary terminal segment. The conclusion does not grant ordinary marks, a nonzero true input variation in a larger analytic calculus, or the absence of infinitely many different words with very similar but distinct endpoint maps.

## 2. A cycle-rank test without finite trace limits or a free-control hypothesis

The scalar constants around each cycle multiply to one. Normalize vertex and equation constants as in (1) of N266, so an edge has the form of a difference after normalizing its two legs. The first (diagonal) kernel term of a transfer from $i$ to $j$ is
\[
       f_i'(x)J_i(x_j)-f_j'(x)J_j(x_i),
       \qquad J_i(t)=H(x_i-t)-H(x_i-T_i),\qquad
       H(s)=(s^{-1}-k^2s)/4 .
\]
Indeed these are precisely the diagonal memory terms of the local Riemann kernels, with the coordinate change in the source integration variable. Products of two integral operators have kernel zero on the diagonal. Thus §1 implies on every cycle
\[
                \sum_{i\to j} H(x_i-x_j)(f_i'+f_j')=0.               \tag{2}
\]
The individual anchor terms telescope. In the notation of N266, both $v=(f_i')$ and the alternating sign vector $\sigma$ lie in the kernel of $A$. If any edge is not of the form $x_i+x_j=\text{constant}$ then $v,\sigma$ are independent and
\[
                                \operatorname{rank}A\le n-2 .
\]
In particular the maximal-rank branch is excluded on such through diagrams even when the memory norms or the current inputs do not converge. Higher diagonal coefficients are also constrained by the full zero-kernel assertion of §1. These conditions do not supply a bound on all large sparse diagrams without further independence.

A distinction in scope is useful. If the terminal inputs do all have finite limits, then the usual affine elimination on a tree and finite-clock argument also yield convergence of the memories. In the actual differentiated identity calculus one may adjoin the through coordinate functions as in N262. In that reduced calculus the coordinate velocity has one direction, and absence of a free variation would give the one-dimensional holomorphic control ODE through the terminal by the pivot argument of N161, contradicting genuine nonextension. The open case of arbitrary unbounded input is why §1 uses direct linear Volterra elimination, without adding such an ODE assumption.
