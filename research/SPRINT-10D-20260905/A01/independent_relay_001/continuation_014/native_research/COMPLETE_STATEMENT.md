# C014 native research: complete scoped statement packet

All three author components are reproduced below in full. The every-component phase-winding result independently rederives prior A M8; it is not a new original-goal theorem. Mechanism tests use precisely their auxiliary incidences, and the physical small-sphere bound has its explicit size condition. The original unrestricted alternatives remain unresolved. Scan output is exploratory, not certified.


# Complete author file: STATEMENT.md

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


# Complete author file: MECHANISM_TESTS_STATEMENT.md

# C014 mechanism tests: normalized statements

These are auxiliary statements, not an original obstacle counterpair or a proof of original uniqueness. Complete proofs appear in MECHANISM_TESTS_PROOF.md. Fix the original \(k>0\) and \(d\in S^2\). Put \(z=x\cdot d\) and \(r=|x|\).

## M1: radiation does not eliminate phase winding

For every \(R>0\), the field
\[
V(x)=e^{ikz}-\frac Rr e^{ik(r-R)},\qquad r>0,
\]
solves Helmholtz away from the origin and is the exact coefficient-one target plane wave plus an outgoing monopole. Its zero set is exactly
\[
\{r=R,\ z=2\pi n/k,\ n\in\mathbb Z,\ |2\pi n/k|\le R\}.
\]
Every small positively oriented transverse loop linking its equatorial ring \(r=R,z=0\) has phase winding \(+1\). Nevertheless this field cannot be the physical sound-soft field of any nonempty admissible obstacle with the singularity hidden inside it: its zero set contains no two-dimensional boundary patch.

## M2: complete Dirichlet zero spheres do not eliminate phase winding

Choose orthonormal \(e_1,e_2,d\). Let
\[
j_1(t)=\frac{\sin t-t\cos t}{t^2}
\]
and let \(\alpha_1<\alpha_2\) be its first two positive zeros. Set
\[
\Omega=\{\alpha_1/k<r<\alpha_2/k\},\qquad
Z(x)=j_1(kr)\frac{x\cdot e_1+i\,x\cdot e_2}{r}.
\]
The field \(Z\) extends smoothly across the origin as an entire Helmholtz solution, vanishes on both complete analytic boundary spheres of \(\Omega\), and belongs to \(H^1(\Omega)\). Its nonzero set in \(\Omega\) is connected and has phase winding \(+1\) along every positively oriented latitude circle off the axis. Its current is divergence free and vanishes on both boundary spheres. It is not the physical total field for the target plane wave, because \(Z-e^{ikz}\) is not outgoing.

## M3: a precise linear obstruction to deforming the real standing-wave pair

For any \(0<a<b\), there is no
\[
V\in C^2(\{|x|>a\})\cap C(\{|x|\ge a\})
\]
with the following three properties:

1. \((\Delta+k^2)V=0\) for \(r>a\);
2. \(V\) is real-valued on both spheres \(r=a\) and \(r=b\);
3. \(\operatorname{Im}V(x)=\sin(kx\cdot d)+O(r^{-1})\), uniformly in direction as \(r\to\infty\).

In particular set \(a=\pi/k\), \(b=2\pi/k\), \(w_0(x)=\sin(kr)/(kr)\), and \(p_t=(1-t)w_0+t e^{ikz}\). Both balls \(B_a,B_b\) have zero scattered field at \(t=0\) for incident field \(w_0\). There is no family of equal-far-field obstacle pairs through these two balls for incidence \(p_t\) whose first exterior total-field variations exist, have the differentiated Dirichlet traces, agree in the common exterior, and have outgoing scattered variations. These explicit variation properties are, for example, the usual ones required of a smooth domain-differentiable family.

This corollary excludes that differentiable lifting mechanism. It makes no claim about arbitrary incident fields, nondifferentiable families, unrelated starting configurations, or isolated physical counterpairs.

## M4: a real-incident control for the failed lifting mechanism

With the same \(a,b,w_0\), put
\[
f_t=(1-t)w_0+t\cos(kx\cdot d).
\]
For all sufficiently small real \(t\), there exist two distinct bounded real-analytic star-shaped obstacles \(D_a(t),D_b(t)\), with connected individual exteriors and boundaries given by positive radial graphs near the spheres \(r=a,b\), such that \(f_t\) vanishes on their entire boundaries. For the auxiliary incident field \(f_t\), both scattered fields are exactly zero. The two radial graphs vary smoothly in \(t\).

This is an exact counterexample to extending M3 to arbitrary real incident perturbations. It is not alternative B: \(f_t\) is not the target coefficient-one plane wave.


# Complete author file: helper/STATEMENT.md

# Normalized bounded-helper statement

Fix the original \(k>0\), \(d\in S^2\). Let \(R>0\), \(D=B_R(0)\), and let
\(U=e^{ikx\cdot d}+u^s\) be its physical sound-soft field with coefficient-one
incidence and outgoing scattered field. If \(0<kR\le1/4\), then
\[
|\partial_\nu U(R\omega)|\ge \frac4{31R}>0
\quad\text{for every }\omega\in S^2.
\]
The outward normal is radial. PROOF.md contains the full proof, preceding
special-function identities, convergence arguments and diagnostic limitations.
This is a sphere-only bound, not the original uniqueness theorem. It has not
been represented as accepted by a fresh native verifier.
