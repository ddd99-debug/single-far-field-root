# The first frequency variation at any exact original collision

## Statement

Let \(A,B\) be distinct original smooth connected CB bodies with equal full complex FF4 at a single prescribed \(k>0\), for \(p=e^{ikd\cdot x}\). Write \(G_j\) for their own fluids, \(E\) for the unbounded common fluid, \(Q_j=G_j\setminus\bar E\), and \(q_j=\partial_{\nu_j}U_j\) with material-outward normal. Let \(\Gamma_j\) denote the part of \(\partial E\) on the \(j\)-th wall alone. For these distinct bodies the rest of \(\partial E\) is area-null. Different hidden common-fluid fields are retained on the two sides.

Vary the frequency \(t\) near \(k\) with \(A,B,d\) fixed and incident \(e^{itd\cdot x}\). In the first derivative also allow an arbitrary common entire Helmholtz illumination correction \(g\) at the original frequency, with no restriction to square-integrable Herglotz densities. Write \(V_j=\partial_t U_j(t)|_k+U_j[g]\), where \(U_j[g]\) is the field with incoming \(g\) and outgoing correction. On \(E\), \(Z=V_A-V_B\) is outgoing homogeneous, with far field \(H=\partial_t(F_A-F_B)|_k+F_A[g]-F_B[g]\). Then
\[
 \int_{\Gamma_B}Z\,\bar q_B\,dS=2k\int_{Q_A}|U_A|^2,\qquad
 -\int_{\Gamma_A}Z\,\bar q_A\,dS=2k\int_{Q_B}|U_B|^2 .                       \tag{1}
\]
At least one right side is strictly positive. Thus the complete original frequency derivative difference cannot be canceled by *any* first variation in the incoming illumination, including turning the incident direction at any speed. In particular an exact equality at a fixed pair is a first-order zero of its far-field difference as a function of frequency.

Writing \(F\) for the common original FF4, the signed difference of the two stored intensities is given by
\[
 H(d)-\frac{ik}{8\pi^2}\int_{S^2}H(\theta)\overline{F(\theta)}\,d\theta
       =2k\left(\int_{Q_A}|U_A|^2-\int_{Q_B}|U_B|^2\right).                  \tag{2}
\]
For a strictly nested candidate \(\bar A\Subset B\), the right side is \(2k\|U_A\|_{L^2(B\setminus\bar A)}^2>0\). Hence even allowing arbitrary \(g\), \(\|H\|_\infty\) is bounded below by this positive quantity divided by \(1+k\|F\|_{L^1(S^2)}/(8\pi^2)\). For crossing geometries (1) still prevents exact cancellation when the two masses in (2) happen to agree. These are consequences of one putative physical equality, not a proof against an isolated equality at the prescribed frequency.

## Proof

At fixed smooth bodies the exterior Dirichlet problem and its far field depend analytically on frequency near a positive real \(k\), e.g. by analytic inversion of a uniquely solvable combined layer equation. At \(k\) the stated data equality gives \(U_A=U_B=:U\) on \(E\) by Rellich and continuation. The differentiated equations are
\[
  (\Delta+k^2)V_j=-2k U_j\ \text{on }G_j,\qquad V_j|_{\partial j}=0 .
\]
The term with illumination \(g\) solves the homogeneous equation and has zero total boundary values; on the exterior of a housing ball the two copies of its incident part cancel. Also the frequency-derivative difference there is outgoing: choose a fixed enclosing surface, represent the difference of scattered fields by the outgoing single and double layers of its Cauchy data there. The undifferentiated difference of *both* traces is zero at \(k\), so differentiating the kernels contributes zero. The remaining fixed-\(k\) representation is outgoing and has the differentiated far field. Thus \(Z\) satisfies the claimed homogeneous equation throughout \(E\) and is the outgoing field with FF4 \(H\).

For the geometric boundary used below, the original exposed-contact theorem, full source git blob ea6128eca8aca5a3e794922fabfc5f129869ebbc, says that for a distinct pair with connected complete walls any exposed double-wall contacts are transverse, along finitely many compact curves. The visible faces are smooth away from those edges. At an edge the common fluid is locally the intersection of two transverse smooth exterior half-charts, hence a Lipschitz wedge. There is no edge surface measure, and both solutions and their first derivatives from \(E\) remain bounded up to it by their own smooth-boundary regularity. Each singly owned visible face lies in the other own fluid: the other field there agrees on its \(E\)-side and has the same conormal relative to the visible body's normal. This is precisely the normal of \(U\) used in the integration on \(E\). These statements do not identify the fields on a bounded common-fluid component.

Choose \(R\) containing both bodies. Apply the second Green identity to \((V_A,\bar U_A)\) on \(G_A\cap B_R\), and to their restrictions on \(E\cap B_R\). The sphere flux cancels in the difference. In the first integral the boundary contribution at the material is zero since both functions vanish. In the second integration the fixed outer normal of \(E\) along its visible wall points into the material. The volume difference is \(-2k\int_{Q_A}|U_A|^2\), since \(\partial E\) has zero volume. On \(\Gamma_A\), \(V_A=0\). On \(\Gamma_B\), \(V_B=0\), so \(V_A=Z\). The inner boundary contribution of the second Green identity on \(E\) is \(\int_{\Gamma_B}Z\,\bar q_B\) and is subtracted. This proves the first identity of (1). Interchanging \(A,B\) changes \(Z\) to \(-Z\) and proves the second. At least one \(Q_j\) contains an open set because distinct smooth regular-open materials have a point in one material outside the closure of the other. Such a point lies in the other own fluid and away from \(\bar E\). The true field there cannot vanish on an open set by unique continuation and the unit plane at infinity. If \(H=0\), \(Z=0\) in \(E\) and has zero trace on every visible face. This contradicts (1), independently of \(g\). These subtractions require no regularity description of the hidden boundary beyond the actual regularity of \(G_j\) and the visible Lipschitz faces of \(E\).

On \(E\cap B_R\) apply the homogeneous second Green identity to \(Z,\bar U\). The inner boundary term is \(\int_{\Gamma_A}Z\bar q_A+\int_{\Gamma_B}Z\bar q_B\). The outer sphere term tends to
\[
 -H(d)+\frac{2ik}{(4\pi)^2}\int_{S^2} H\,\bar F .
\]
Indeed the Green flux \(\int_{S_R}(\partial_r Z\,\bar p-Z\partial_r\bar p)\) is \(-H(d)\). This follows, for example, by cutting \(Z\) smoothly off to zero within a housing sphere: the negative of its Helmholtz image is a compact source with Fourier transform at \(kd\) equal to FF4 \(H(d)\), and Green's identity gives the indicated minus sign. The flux against \(\bar s\) follows by inserting the two Sommerfeld expansions and their radial derivatives. The sum of inner and outer terms vanishes. Substitution of (1) gives (2), including its imaginary part and normalization. In the nested case \(E=G_B\), \(Q_B\) is empty and \(Q_A\) agrees in volume with \(B\setminus\bar A\). Taking absolute values yields the lower bound.