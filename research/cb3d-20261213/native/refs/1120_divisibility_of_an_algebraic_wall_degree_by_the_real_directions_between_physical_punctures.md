# The directions between isolated physical singularities divide the degree of every algebraic wall

## Statement

Use exactly the original three-dimensional sound-soft CB experiment, with fixed \(k>0\), fixed \(d\in S^2\), incident field \(e^{ikd\cdot x}\), and complete complex far field. Suppose its scattered germ has a single-valued Helmholtz continuation on \(\mathbb R^3\setminus E\), where \(E\) is the finite set of genuine nonremovable singularities. Let \(Y\) be any irreducible complex algebraic surface defined over the reals containing a regular open wall disk of any original realization. Write \(m=\deg Y\). For \(q\in E\), let \(L_q\) be the number of unoriented real lines joining \(q\) to the other members of \(E\).

If \(|E|\ge2\), then
\[
       2^{1+\min_{q\in E} L_q}\ \mid\ m .
\]
In particular \(4\mid m\) for two or more singularities, \(8\mid m\) for noncollinear singularities, and \(2^{|E|}\mid m\) if no three are collinear. The bound holds simultaneously for the degrees of patches of all competing realizations. This is a necessary condition in the finite-continuation class.

## Proof

We prove the algebraic step with its two physical inputs stated explicitly, so that its dependence on each input can be checked independently. The real-phase end assignment in one-spherical-real-phase-determines-every-physical-obstacle-with-an-algebraic-wall-patch.md identifies the infinity set of the projective closure of \(Y\) with the null conic \(\mathcal Q=\{[Z]\in\mathbb P^2: Z\cdot Z=0\}\). For each prime divisor \(D\) above the conic in the projective normalization it supplies \(q_0\in E\) for which \(Q_{q_0}/t\) has positive order on \(D\), where \(Q_q=(z-q)\cdot(z-q)\), \(t=B(z)\) and \(B\) is a generic real linear form. The square-center input in every-isolated-physical-far-field-singularity-is-a-square-distance-center-of-every-algebraic-candidate.md gives \(r_q\in\mathbb C(Y)\) with \(r_q^2=Q_q\) for **each** genuine \(q\). No classification of the essential singularities occurs in the argument below.

Let \(e_D=-\operatorname{ord}_D t>0\) and \(f_D=[\mathbb C(D):\mathbb C(\mathcal Q)]\). On the chart \(B(Z)\ne0\), the vector \(z/t\) restricts on \(D\) to the pullback of \(n=Z/B(Z)\). For \(q\ne q_0\) the identity
\[
  Q_q=Q_{q_0}+2(q_0-q)\cdot z+|q|^2-|q_0|^2
\]
gives \(\operatorname{ord}_D Q_q=-e_D\) and the residue of \(Q_q/t\) is \(2(q_0-q)\cdot n\). This is nonzero in the function field since no projective line contains \(\mathcal Q\). Thus \(e_D\) is even. Choose \(q_1,\ldots,q_L\) representing the \(L=L_{q_0}\) distinct lines. For \(j\ge2\), \(r_{q_j}/r_{q_1}\) is a unit at \(D\) whose residue squares to the pullback of
\[
       h_j=\frac{(q_0-q_j)\cdot Z}{(q_0-q_1)\cdot Z}
                   \quad\text{on }\mathcal Q .
\]
Each numerator cuts the complex conic at two distinct simple points. Indeed the restriction of the Euclidean quadratic form to the real perpendicular plane of the nonzero real vector is positive definite of rank two, and over \(\mathbb C\) its two null lines are distinct. No zero of one of these linear forms on the conic is a zero of another. Their two nonparallel real vectors have a common perpendicular space spanned over \(\mathbb C\) by their real nonzero cross product, which is not null. Valuation at one zero of each numerator now proves independence of \(h_2,\ldots,h_L\) modulo squares in \(\mathbb C(\mathcal Q)^*\). By the elementary multiquadratic extension formula, adjoining their square roots gives degree \(2^{L-1}\). It embeds in \(\mathbb C(D)\) by the displayed residues. This also covers \(L=1\) using the ground field itself. Hence \(2^{L-1}\mid f_D\).

For completeness the degree identity here is
\[
                       m=2\sum_D e_D f_D .
\]
The divisor of the infinity hyperplane pulled back to the normalization has coefficient \(e_D\) on \(D\), since \(1/t\) is a local equation over the generic point of the conic. Intersect with the pullback of a general second hyperplane. The intersection has degree \(m\), by the finite birational normalization and the definition of the projective degree. On \(D\) this second hyperplane has degree \(2f_D\), since \(\mathcal Q\) has degree two. Equivalently one may take the two transverse generic points of the conic cut out by the second hyperplane and sum the multiplicity \(e_D\) over their degree-\(f_D\) fibers. Thus \(2e_D f_D\) is divisible by \(2^{1+L_{q_0}}\) for each \(D\). Summation proves the assertion. If \(E\) is not collinear, at least two lines pass through each \(q\in E\). If no three points are collinear, exactly \(|E|-1\) do. These observations give the stated specializations.

