# C014: a phase-circulation obstruction for an original counterpair

This is a scoped necessary-condition theorem, not either original terminal alternative. Its proof is in `PROOF.md`. Fresh native verification is owned by the controller and has not been represented as completed here.

Fix the original real number $k>0$ and $d\in S^2$, in $\mathbb R^3$. Let $D_1,D_2$ be distinct bounded open sets with $C^\infty$ boundary and connected individual exteriors $G_j=\mathbb R^3\setminus\overline{D_j}$. Neither obstacles nor their boundaries are required to be connected. For each $j$, let
\[
U_j(x)=e^{ikx\cdot d}+u_j^s(x)
\]
be the physical sound-soft solution with coefficient-one incidence, zero total trace on the entire boundary, and outgoing Sommerfeld scattered field. Suppose their full complex far fields agree at this same $k,d$, in the same normalization.

Relabel the obstacles, if necessary, so that $D_2\setminus\overline{D_1}\ne\varnothing$. Let $H$ be the unbounded connected component of $G_1\cap G_2$, and define
\[
W=G_1\setminus\overline H.
\]
Then $W$ is a nonempty bounded open set, $U_1\in H^1(W)\cap C(\overline W)$, and $U_1=0$ on $\partial W$. Its nonzero set in $W$ is nonempty.

For **every** connected component $Q$ of
\[
\{x\in W:U_1(x)\ne0\},
\]
there exist a closed piecewise $C^1$ curve $\gamma\subset Q$ and an integer $n\ne0$ such that
\[
\frac1{2\pi}\oint_\gamma
\operatorname{Im}\!\left(\frac{\nabla U_1}{U_1}\right)\cdot dx=n.
\]
In particular, no such $Q$ is simply connected, and the map $U_1/|U_1|:Q\to S^1$ has no global continuous real-valued phase lift.

There is no smoothness assumption on $\partial W$ or $\partial Q$, and no hypothesis about spectral multiplicity, normal-derivative nonvanishing, nesting, convexity, size, or obstacle topology.

## Scope and first open arrow

The theorem makes the winding necessary. It does not make winding impossible. The first unresolved implication is:

> The physical coefficient-one incident wave, outgoing condition, and complete admissible zero boundaries exclude the bounded phase-winding discrepancy configuration described above.

No proof of that implication or exact original obstacle counterpair is supplied.
