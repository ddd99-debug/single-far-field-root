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
