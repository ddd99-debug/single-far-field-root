# A wavelength-scale lower bound for shared material and hidden fluid

## Statement

Let \(A,B\) be any two original bounded connected sound-soft CB materials with complete connected smooth one-sided walls and connected own exteriors, with any permitted topology. Use the prescribed \(k>0,d\in S^2\), the single plane \(p=e^{ikd\cdot x}\) and the entire complex FF4 pattern. Write \(\Omega\) for the unbounded common-fluid component and \(\mathcal V=(G_A\cap G_B)\setminus\Omega\) for the union of all bounded common-fluid components. Put
\[
 E=k\big((\bar A\cap\bar B)\cup\overline{\mathcal V}\big),\qquad
 \alpha(E)=\sup_x\sum_{i\in\mathbb Z^3}
 \frac{\operatorname{cap}_N(E\cap\overline{B(i,2)})}{1+|x-i|}.
\]
Here Newtonian capacity has the normalization \(\inf\int|\nabla\phi|^2\) with test functions at least one near the compact set. There exists a universal \(c>0\) such that \(\alpha(E)<c\) and equality of the measured far fields imply \(A=B\). No agreement of the two physical fields in any hidden fluid chamber is assumed. Neither whole obstacle is required to be dilute. This is a necessary geometric size condition on any distinct equal-data pair and leaves the unrestricted conjecture open.

The proof uses the verified distributed-capacity singleton proof, original source SHA256 430aebf0755bc54ed854247f32f2cf9648bacfc48c5c5a32408de2e15b511918, run 20261128T215647Z_2f0d6128275d, for the stated Euclidean lattice estimates. It also uses the archived exposed-contact theorem e069ec44db95bf21 for the fact that in a distinct equal-data pair the visible wall intersections, if any, consist of finitely many smooth transverse curves. These uses and the coupling in the hidden chambers are detailed below.

## Proof

Dilation reduces to \(k=1\), preserving equality of the two complete data. Suppose that the bodies are distinct and the data equal. Rellich and continuation give a common total field on \(\Omega\). By the quoted visible-intersection result \(\partial\Omega\) has smooth faces, meeting along at most finitely many transverse curves. Locally at an intersection each own fluid is one side of its smooth wall, their intersection is a single quadrant, and because the point is visible that quadrant lies in \(\Omega\). Thus \(\Omega\) is Lipschitz there and integration by parts has no edge measure. Away from the curves \(\partial\Omega\) is locally a true wall. There are no regularity assumptions on the hidden chambers.

Let \(U_A,U_B\) be the two physical fields and \(U_\Omega\) the common restriction. Extend each by zero beyond its indicated open set, denoting these extensions with tildes. The extensions are continuous and locally Lipschitz: all three traces are zero, the gradients are locally bounded on the indicated open sets, and zero extension is locally \(W^{1,\infty}\) (or use the line-segment bound up to the first boundary crossing). Set \(T=\widetilde U_A+\widetilde U_B-\widetilde U_\Omega\). The compact distribution \(\sigma=(-\Delta-1)(T-p)\) is a finite measure, by integration by parts on the three indicated domains with bounded conormals on compact walls. Its support is contained in \(E\). Off \(E\), the two fields agree wherever both are present, and near every point there is a single true continuation for \(T\): on a wall off \(E\), the other body is absent and the adjacent common-fluid side lies in \(\Omega\). In \(\mathcal V\), \(T=U_A+U_B\), and in the shared closed material its value is zero. At infinity \(T-p\) is outgoing, hence \(T-p=G_+*\sigma\), with \(G_+(x)=e^{i|x|}/(4\pi|x|)\).

Take a bounded smooth open neighborhood \(O\) of \(E\) whose closure has \(\alpha(\bar O)\) arbitrarily close to \(\alpha(E)\) from above. Indeed decreasing compact distance neighborhoods intersected with each closed lattice ball converge down to the indicated compact intersection. Newton capacity is continuous from above on compacts, and there are only finitely many relevant sites for the fixed bounded pair. Smooth intermediate neighborhoods follow by smooth cutoffs and regular values. They can be chosen transverse to the true walls by a sufficiently small generic displacement within the neighborhood margins (or by a regular level also on their restrictions). Empty \(E\) can be treated directly since then \(\sigma=0\), which would give \(T=p\) on the visible zero boundary. Henceforth let \(c_i=\operatorname{cap}_N(\bar O\cap\overline{B(i,2)})\), \(\alpha=\alpha(\bar O)\), \(a_j=\sum_{|i-j|\le8}c_i,\ s_j=\sum_i e^{-c_1|i-j|}c_i\), for a fixed small universal \(c_1>0\).

Use \(Y=e^{-|x|}/(4\pi|x|)\), \(G=1/(4\pi|x|)\), \(L=G_+-Y\). The screened equilibrium potential \(V\) is one on \(\bar O\), solves \((-\Delta+1)V=0\) outside it, and decays. The positive measure \(\lambda=(-\Delta+1)V\) is volume on \(O\) plus the nonnegative exterior flux measure on its walls, and \(V=Y*\lambda\). Its Newtonian potential \(P=G*\lambda\) is continuous and superharmonic, \(P\ge V\). The estimates proved in the cited distributed-capacity proof give
\[
 \lambda(B(i,2))\le C c_i,\quad
 \|V\|_{L^2(B(j,4))}\le C s_j,\qquad
 \sup_x\|P\|_{L^2(B(x,4))}\le C\alpha.                          \tag{1}
\]
For the mass estimate compare \(G\le e^4Y\) between points of one ball and use energy-capacity duality; the local \(L^2\) estimates follow from the local square integrability of \(1/r\) and the exponential or reciprocal-distance tail. This works for any smooth \(O\), with no connectedness requirement. The Sobolev capacity bound gives \(|O\cap B(i,2)|\le C c_i^3\), also \(|O\cap B(j,4)|\le C a_j^3\). Let \(J=2Y*\mathbf1_{\mathcal V}\). Then
\[
 0\le J\le 2V,\qquad \|J\|_\infty\le C(\alpha^2+\alpha^3).       \tag{2}
\]
In fact \(\mathcal V\subset O\), and \(\lambda\ge\mathbf1_O\,dx\). At near sites use \(\sup_x\int_F |x-y|^{-1}dy\le C|F|^{2/3}\) by radial rearrangement (or splitting at \(|F|^{1/3}\)). For far sites sum the exponentially weighted \(c_i^3\). Each \(\sup c_i\le\alpha\).

**The two actual values in a hidden chamber.** Define
\[
 h=p+L*\sigma,\qquad M=\|h\|_{W^{1,\infty}},\qquad
 u_j=U_j-h \text{ on }G_j,\quad j=A,B .
\]
For a fixed physical pair \(M\) is finite, since \(L\) is bounded Lipschitz and \(\sigma\) has finite mass variation. Globally \((-\Delta+1)h=2T\), hence
\[
 (-\Delta+1)u_A=-2\mathbf1_{\mathcal V} U_B\ \text{on }G_A,\qquad
 (-\Delta+1)u_B=-2\mathbf1_{\mathcal V} U_A\ \text{on }G_B.       \tag{3}
\]
On \(\Omega\) both \(u_j\) coincide, denoted \(u_\Omega\). At infinity \(u_\Omega=Y*\sigma\). Let \(D_0=\sup_{\mathcal V}\max(|U_A|,|U_B|)\), zero if empty. It is finite by boundedness and physical smoothness up to each own wall.

For integrals over the sheets we add the integrals over \(G_A,G_B\) and subtract the one over \(\Omega\), always with identical integrands on the common visible fluid. Denote this operation by \(I\). It counts each actual branch once, hence preserves nonnegativity of branchwise nonnegative integrands. In particular \(I(f)\le2\int f\) for nonnegative Euclidean \(f\). At a visible open face, the normal derivative from its terminating own domain equals the one from \(\Omega\), with the same domain-outward normal. Thus the boundary terms of that own domain and the subtracted domain cancel whenever the tests coincide there. Every other own-wall point belongs to \(E\), except for visible faces already counted: away from the shared material such a point is in the other own fluid and its adjacent common-fluid side is visible or hidden. Edge curves have surface measure zero. These facts justify use of the three ordinary Green formulas; no integration over an individual hidden chamber is needed.

For an arbitrary constant phase \(\theta\), consider on each sheet
\[
 w_j=\operatorname{Re}(e^{i\theta}u_j)-M V-D_0J .
\]
By (3), \((-\Delta+1)w_j\le0\) as a measure on that own fluid, since \((-\Delta+1)J=2\mathbf1_{\mathcal V}\). On true walls inside \(E\), \(u_j=-h,\ V=1\), so the positive part of \(w_j\) vanishes. Test by \((w_j)_+\), combining the three Green identities by \(I\). Boundary terms on visible faces cancel as above; any other true boundary contributes zero. The nonpositive interior measures are counted once per coincident visible branch and twice on distinct hidden branches, so the total interior right side is nonpositive. Screened potentials have the asserted weak Green identities, equivalently split at the smooth wall of \(O\); its positive jump measure contributes with the same sign. Cutoff errors at infinity vanish by Yukawa decay. The sum counted with \(I\) of the nonnegative energy of the positive parts is therefore zero. Varying \(\theta\) gives \(|u_j|\le M V+D_0J\) everywhere. Taking the supremum in the hidden chambers yields \(D_0\le2M+D_0\|J\|_\infty\). By (2), for universal small \(\alpha\) one has \(D_0\le4M\), and
\[
 |u_j|\le 9M V,\qquad |Y*\sigma|=|T-h|\le C M V.                \tag{4}
\]
For the latter inequality, in the ordinary single-valued fluid \(T-h=u_j\), in the hidden fluid it is \(u_A+u_B+h\), and on the shared material it is \(-h\). In the last two sets \(V=1\); continuity treats boundaries.

**Energy near the actual compact source.** Take a fixed smooth cutoff \(\zeta\) supported in \(B(j,4)\), equal to one on \(B(j,2)\), with uniformly bounded derivatives. Use a real clipped capacitary cutoff for \(\bar O\cap\overline{B(j,4)}\), supported in \(B(j,6)\), equal to one near that compact set. Its \(H^1\) norm is bounded by \(C\sqrt{a_j+\epsilon}\) by subadditivity, the fixed cutoff and \(\dot H^1\hookrightarrow L^6\). Multiply it by \(-h\) to obtain a lift \(l\), with \(|l|\le M\) and \(H^1\) norm \(\le CM\sqrt{a_j+\epsilon}\). Test (3) with \(\zeta^2\overline{(u_j-l)}\) on the three domains using \(I\), here using \(j=A,B,\Omega\) for the branch index inside the integrand. The tests vanish on the terminating walls in \(E\), while the other boundary terms cancel. The forcing on the hidden chambers contributes at most \(CM^2 |O\cap B(j,4)|\) by (4) and \(D_0\le4M\). Expansion of the gradients, Cauchy–Schwarz and absorption of half the localized gradient energy give, as \(\epsilon\downarrow0\),
\[
 I_{B(j,2)}(|\nabla u|^2+|u|^2)\le C M^2 (a_j+s_j^2+a_j^3).
\]
Indeed the remaining terms are bounded by the squared \(H^1\) norm of \(l\) and the \(L^2\) norms of \(u\) in \(B(j,4)\), the latter controlled by (4) and (1). On the hidden sheets and in the shared material the extra \(\nabla h\) term in the Euclidean derivative of \(T-h\) costs at most \(M^2 |O\cap B(j,2)|\). Finite overlaps, (4), and \(a_j\le C\alpha\) give
\[
 \|Y*\sigma\|_{H^1(B(j,2))}\le C M(\sqrt{a_j}+s_j).              \tag{5}
\]
All derivatives of the continuous, locally \(H^1\) function \(T-h\) are ordinary weak derivatives; splitting only the Lebesgue integrals introduces no wall derivative.

Choose the smooth lattice partition \(\chi_i\) supported in \(B(i,2)\) from the cited proof and let \(b_i=\|\chi_i\sigma\|_{\dot H^{-1}}\). Testing \((-\Delta+1)(Y*\sigma)=\sigma\) and using (5) gives \(b_i\le CM(\sqrt{a_i}+s_i)\). Also
\[
 |\langle\chi_i\sigma,F\rangle|\le C\sqrt{c_i}\,b_i
                \|F\|_{W^{1,\infty}(B(i,3))}
\]
by a clipped cutoff equal to one near the localized support, as \(\operatorname{supp}\sigma\subset\bar O\). Locally the Hessian of \(L\) is \(O(1+1/r)\) and square-integrable, while far away all its derivatives through order two are \(O(1/r)\). Near any target, the cut-off kernel and its first target derivatives therefore pair at cost \(C\sum_{\rm near}b_i\). Far sites cost \(C\sum_i\sqrt{c_i}b_i/(1+|x-i|)\). Using \(2\sqrt{c_i a_i}\le c_i+a_i\) and the bounded first moments of the exponential weights in \(s_i\) gives, exactly as in the cited Euclidean estimate,
\[
 \|L*\sigma\|_{W^{1,\infty}}\le
       C M(\sqrt\alpha+\alpha+\alpha^{3/2}).
\]
Thus \(h=p+L*\sigma\) gives \(M\le C\), then \(\|L*\sigma\|_\infty\le1/2\) by reducing the universal threshold.

Finally let \(H=\mathbb R^3\setminus\Omega\). On \(\partial H\), all three zero-extended total fields have zero trace, so \(T=0\) and \(|G_+*\sigma|=1\). By (4), \(P\ge V\ge c_2>0\) there. Continuity and the superharmonic minimum principle give \(P\ge c_2\) throughout \(H\). Equation (1) now gives \(\sup_x |H\cap B(x,4)|\le C\alpha^2\). A distinct pair has a nonempty bounded component of some \(G_j\setminus\bar\Omega\), carrying a nonzero true restriction with zero boundary values and Dirichlet energy equal to its squared \(L^2\) norm at unit frequency. Indeed some open exclusive material lies in the other fluid, the boundary of the resulting component is on its own wall or \(\partial\Omega\), and continuation in the connected own exterior excludes the identically zero restriction. Truncating real and imaginary parts away from zero proves \(H^1_0\) membership without smoothness of this component. For its zero extension \(w\) the local \(H^1\to L^6\) estimate on unit cubes, Hölder on its support in \(H\), and bounded overlap yield \(\|w\|_2^2\le C\alpha^{4/3}(\|\nabla w\|_2^2+\|w\|_2^2)\), impossible at sufficiently small \(\alpha\). Choosing the original threshold with room for the approximation \(O\) proves the result.
