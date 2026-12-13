# Finitely many collision frequencies for all similarities of a smooth obstacle

Fix two original smooth, sound-soft CB bodies \(B,T\subset\mathbb R^3\), of arbitrary admissible topology. Take the complete complex FF4 for the single coefficient-one plane \(e^{ikd\cdot x}\). For \(K<\infty\) set
\[
 \mathcal C_K=\{(k,d)\in(0,K]\times S^2:
       F_B(k,\cdot;d)=F_A(k,\cdot;d)
       \text{ for some }A=t+sQT\ne B,\quad
       t\in\mathbb R^3,\ s>0,\ Q\in O(3)\}.
\]
Each fiber \(\{k:(k,d)\in\mathcal C_K\}\) is finite. Its cardinality is bounded uniformly in \(d\). The set \(\mathcal C_K\) is compact subanalytic and has dimension at most two. These statements allow all positive scales, positions and orientations, including nonnested bodies and exact symmetries of \(T\). They apply in particular to comparisons of \(B\) with an arbitrarily placed strictly interior similarity of \(T\). For two fixed strictly convex smooth templates with everywhere positive principal curvatures, the assertions hold on the whole positive frequency axis.

## A common ball for physical matches

For \(0\le k\le K\) and \(d\in S^2\), the true exterior scattered field of the fixed \(B\) satisfies
\[
                   |U_B(k,d,x)-e^{ikd\cdot x}|\le C_{B,K}/|x|,
                   \qquad |x|>2R_B,
\]
where \(\bar B\subset B(0,R_B)\). Indeed its single-layer representation uses the physical conormal on the fixed smooth wall. Its \(L^1\) norm is uniformly bounded by compact parameter continuity, including at zero where the exterior Dirichlet problem becomes the decaying electrostatic problem for the scattered part. For example take the outgoing combined double and single layer with a fixed nonzero imaginary coupling. The Fredholm equation is invertible for \(k\ge0\) by exterior uniqueness and the corresponding interior impedance uniqueness, also at \(k=0\) by the energy identity. The kernels and boundary solution are continuous at zero. Smooth boundary regularity gives the asserted conormal bound. The real outgoing kernel has modulus \(1/(4\pi|x-y|)\).

Choose \(R\) large enough that the displayed bound is strictly less than one for \(|x|\ge R\). Every original obstacle \(A\) matching \(B\) at any of these positive frequencies is contained with its closure in \(B(0,R)\). Otherwise a point \(x_*\) maximizing \(|x|\) over \(\bar A\) has \(|x_*|\ge R\) and lies on \(\partial A\). The open ray from \(x_*\) radially outward lies in the unbounded common fluid, hence has \(U_B=U_A\) by Rellich and continuation. At its endpoint \(U_A=0\), whereas \(|U_B|>0\). This gives a single housing independent of all competitor shapes and placements on a bounded frequency band.

For completeness, all distinct matches in that housing have \(k\ge\pi/R>0\). Let \(E\) denote the unbounded common fluid, and let \(G_j\) denote either own connected exterior. For distinct bodies at least one open set \(W=G_j\setminus\bar E\) is nonempty. Otherwise both \(\bar G_j\) equal \(\bar E\), and regular openness of the smooth exteriors gives equal materials. This \(W\) lies in \(B(0,R)\). The actual \(U_j\) is zero on \(\partial W\). Points there on its own wall have the physical trace zero. Boundary points in \(G_j\) lie on \(\partial E\), hence on the other wall, and its zero value follows by taking limits from \(E\). The field is nonzero on the nonempty open set \(W\) by unique continuation in \(G_j\). Its restriction to \(W\) belongs to \(H^1_0(W)\). In detail, each real component is smooth up to its own wall with bounded gradient on the fixed housing for this particular obstacle and extends continuously with zero trace on \(\partial W\). Truncating away values of absolute size at most \(\epsilon\) gives compactly supported \(H^1\) functions in \(W\), converging in \(H^1\) since the weak gradient vanishes almost everywhere on the zero level. Choose a nonzero component. Testing its Helmholtz equation and extending it by zero into the ball yields \(k^2\ge\lambda_1(B(0,R))=\pi^2/R^2\). Hidden common-fluid components are allowed.

## Compactness and local uniqueness of the placement

Center \(T\) at its volume centroid. Its orthogonal stabilizer \(L=\{Q:QT=T\}\) is closed. Its distinct similarities are parametrized once each by the real-analytic manifold
\[
             M=\mathbb R^3\times(0,\infty)\times O(3)/L .
\]
The placement map is locally real analytic as a family of smooth embeddings of a fixed template. This follows in local analytic lifts of the compact Lie group quotient by applying each matrix to the coordinates of the base embedding. The wall itself may be smooth. Infinitesimal similarities have velocity \(X(x)=a+\sigma x+\Omega x\), \(\Omega^T=-\Omega\). If \(X\) is tangent on the entire wall, its flow preserves that wall and its bounded material. Its volume scaling forces \(\sigma=0\). The centroid of the material is fixed, and the remaining rotation about the centroid belongs to its continuous stabilizer. The class of the velocity in \(T_uM\) is therefore zero.

Write \(u=(t,s,[Q])\), \(A_u=t+sQT\), and \(H=F_{A_u}-F_B\) with all source variables as above. This map is real analytic in the positive frequency, the incident-direction charts, and \(u\), with values in \(C(S^2;\mathbb C)\). Explicitly,
\[
 F_{A_u}(k,\theta;d)=s e^{ik(d-\theta)\cdot t}
                        F_T(sk,Q^T\theta;Q^Td).
\]
The fixed-template forward map is real analytic in \(k,\theta,d\) at positive frequencies by the boundary representation, the entire dependence of the plane, and local analytic invertibility of the boundary problem. The dependence in the Banach sup norm follows from the same integral representation on the compact observation sphere.

At any \(u\), the real-linear derivative \(D_uH\) is injective. A parameter velocity with normal component \(h\) yields an outgoing field derivative with physical trace \(-h\,\partial_\nu U_{A_u}\). Zero derivative far field forces the outgoing derivative to vanish in its entire own exterior. The true conormal cannot vanish on any open wall patch by Cauchy uniqueness and the incident wave at infinity. Continuity gives \(h=0\), so the parameter velocity is zero by the previous paragraph. Hence finitely many real or imaginary observation evaluations define a real linear map \(P\) such that \(P D_uH\) is invertible at any specified parameter point. The analytic implicit function theorem makes all local zeros of \(P H\) a single analytic graph \(u=\varphi(k,d)\). [Full derivative and observation-selection argument](./resume-compact-family-frequency-03.md)

The parameters of actual distinct matches with \(0<k\le K\) form, together with \(k,d\), a compact subset of the regular manifold. The housing bounds \(s\operatorname{diam}(T)\le2R\) and \(|t|\le R\), since the volume centroid belongs to the convex hull of the housing. The scale cannot tend to zero. In fact the covariance above gives \(\|F_{A_u}\|_\infty\le C s\) uniformly for sufficiently small \(s\), by fixed-template boundedness down to wave number zero. On the compact positive band \([\pi/R,K]\times S^2\) the norm \(\|F_B\|_\infty\) has a positive minimum. At a zero column the scattered field would vanish on the entire exterior by Rellich, contradicting its trace \(-e^{ikd\cdot x}\) on the wall. Consequently every matching sequence has a nondegenerate convergent subsequence, with a true matching parameter at its limit.

It remains to exclude convergence of distinct matches to a parameter \(u_0\) with \(A_{u_0}=B\). At any limiting \(k_*,d_*\) the local graph for \(P H=0\) above is identically \(u_0\) because \(H(k,d,u_0)=0\) for every \(k,d\). It contains every full match in this neighborhood. Thus no distinct matches converge to this trivial parameter. This proves the asserted compactness of the distinct-match set without restrictions on the mutual positions of the obstacles.

## Frequency continuation and the exceptional set

Fix \(d\). If distinct matching frequencies \(k_j\) accumulate at \(k_*>0\), compactness on a slightly larger finite band gives convergent matching parameters with a distinct limit. The local graph just constructed then has \(H(k,d,\varphi(k,d))=0\) throughout an open frequency interval about \(k_*\), by the identity theorem applied to each true observation on the graph. The obstacles near this limit remain distinct from \(B\). Let \(O\subset(0,\infty)\) be the frequencies that have an open interval of distinct matches about them. The same argument shows that every positive boundary point of \(O\) lies in \(O\), using the common compactness just proved on each finite band. Thus \(O\) is open and relatively closed. The low-frequency housing estimate makes \(O\) empty on a nonempty interval, so \(O=\varnothing\). There are consequently no positive accumulation points. Together with the positive gap at zero this gives the finiteness assertion.

On a compact positive frequency band the distinct-match set is the zero set of the real analytic function \(\int_{S^2}|H(k,d,u)(\theta)|^2\,d\theta\), restricted to \(u\ne u_0\) when such a trivial parameter exists. By its compactness it is covered by finitely many relatively compact coordinate boxes excluding \(u_0\). The projection in those charts is compact subanalytic. Subanalytic cell decomposition gives dimension at most two and a uniform bound on the finite frequency fibers over \(S^2\). For strictly convex, everywhere positively curved \(B,T\), the [global dimensionless size bounds](./convex-similarity-global-band.md) supply \(k\le C(B,T)\) when the reference \(B\) is fixed. Applying the finite band result at this value proves the all-frequency conclusion. [Bierstone and Milman, §§2–3](https://www.numdam.org/article/PMIHES_1988__67__5_0.pdf)

The restriction to a fixed template supplies a regular finite-dimensional parameter space and prevents positive-capacity degenerations of smooth shapes there under isotropic scaling. The argument does not exclude an isolated matching frequency for this template pair. Unrestricted original CB uniqueness remains OPEN and NOT_LEAN_FORMALIZED. This candidate has status AUDIT_FINDING_ONLY.
