# Relative phase multiplicity for every bounded difference chamber of an original pair

## Statement

Let \(A,B\) be any **distinct** original smooth CB obstacles matching a single prescribed coefficient-one plane and the full complex FF4. Let \(E\) be their unbounded common fluid, \(G_j\) their own exteriors and \(\mathcal W_j\) the connected components of \(G_j\setminus\bar E\), for \(j=A,B\). Distinct hidden-fluid fields are permitted. There are only finitely many of these components. For either \(j\), hard-fill the closures of any subset \(I\subset\mathcal W_j\) into that material, meaning that its open remaining fluid is \(G_I=G_j\setminus\bigcup_{W\in I}\bar W\). This is a connected Lipschitz exterior with the original single-plane far field. The intermediate fills need not themselves belong to CB.

Choose any other chamber \(W\in\mathcal W_j\setminus I\), and any bounded positive real profile \(w\) on it bounded away from zero. Using the hard base with fluid \(G_I\), raise the repulsive potential \(\lambda w\mathbf1_W\) from zero to infinity; the hard limit adds \(W\) to \(I\). Denote the base and evolving scattering unitaries by \(S_0,S_\lambda\), \(V_\lambda=S_0^*S_\lambda\), \(V_\infty=S_0^*S_{\rm hard}\), with \(c=k/(8\pi^2)\) in \(S=1+ic\mathcal F\). The precise forward operators are as in the appended full proof with the indicated fluid and \(W\).

Every phase \(e^{-i\alpha}\), \(0<\alpha<2\pi\), occurs as a relative eigenvalue at finite positive strength. For every such phase outside the (at most countable) spectrum of \(V_\infty\), the **sum of the multiplicities over finite positive strengths is at least two**. More generally it is at least \(m\) whenever \(m\) linearly independent angular distributions give identical full responses for the starting and hard endpoint. At every finite crossing the phase passes in the clockwise sense, with positive first angular speed including at a multiple eigenvalue (positive definite compression). With \(H_\lambda g=\sqrt{w}\, U_\lambda[g]|_W\),
\[
 c\int_0^\infty \mathrm{Tr}(H_\lambda^*H_\lambda)\,d\lambda\ge 2\pi m .
\]
In particular \(4\pi\) is required for **each** chamber addition, even starting from one physical pure-plane match. The operator-norm and prescribed-column length inequalities of the attached argument apply on every such addition. At least one original side has a chamber. All of these are necessary conditions on the original experiment, with auxiliary mathematically defined barriers; they do not decide existence.

## Proof

**Separate original fluids and chambers.** By Rellich the fields agree throughout \(E\). Use the full original exposed-contact result attached below. For distinct bodies with connected whole walls its claims 1–3 say that joint exposed points form finitely many transverse circles, with no shared oriented component and no other exposed contacts. At such a point the original walls give transverse half-spaces in smooth local coordinates, and the intersection of the fluid halves is a single quadrant. Because the point is in \(\partial E\), that quadrant belongs to \(E\). At every point of \(\partial E\) on just one wall the fluid half-neighborhood belongs to \(E\). These charts show that \(E\) is Lipschitz.

Within \(G_j\), every point of \(\partial E\) is on the other wall alone and has a smooth face chart with one side \(E\) and the other side in a single component \(W\). Each component of \(G_j\setminus\bar E\) has some boundary in \(G_j\), since \(G_j\) is connected, contains \(E\), and that component is a nonempty proper open subset. Such boundary points are in \(\partial E\): at any point of the open \(G_j\setminus\bar E\) a small ball cannot meet two different components. Every chamber thus adjoins a face open patch leading directly into \(E\). There are finitely many possible connected exposed open faces of the other wall in \(G_j\). Indeed cut the compact other wall along the finitely many exposed transverse circles. In each resulting connected open surface piece membership in \(\partial E\cap G_j\) is open by the half-space description and closed relative to the piece by closedness of \(\partial E\) and the exclusion of any remaining exposed joint point. Each such connected face adjoins just one chamber by its local charts. Compact surfaces cut along finitely many disjoint smooth circles have finitely many pieces. The chambers are bounded since the unbounded far exterior lies in \(E\).

After filling any subset, \(E\) remains, and every unfilled component is joined to \(E\) across its smooth face inside \(G_j\). The closures of two different chambers cannot meet in \(G_j\), by the one-face chart at each boundary point there. This proves connectedness, including remaining interface points which lie in these open neighborhoods. The new boundary is Lipschitz: in \(G_j\) any new boundary point lies on a smooth filled face; near an exposed joint point either the original fluid half-space remains or only the common quadrant remains. On the original wall away from \(\partial E\) a small connected fluid half-chart lies in a single chamber, so it is either left intact or entirely filled. Near an exposed point on the original wall alone the original fluid half-chart remains. Thus the full exterior Dirichlet problem is legitimate. The true \(U_j\) restricted to \(G_I\) vanishes on the new faces by its equality on the adjacent \(E\) side and continuity. On its own old faces it is already zero. Radiation and uniqueness identify it with the physical field on \(G_I\). This retains the actual \(U_j\) everywhere it is used. The two own fields have never been identified in a hidden component. For distinct regular-open materials, some point of one material lies outside the closure of the other; it lies in a nonempty chamber on the corresponding other side.

**Two or more distributions.** The hard-limit proof, differentiable identities and norm bounds in the attached proof require a bounded truncation of a Lipschitz base, the zero extension into the added open set \(W\), and uniqueness in the connected Lipschitz hard exterior. They hold for the just-proved local charts even where the base and the added chamber have a common face. One can extend the truncated \(H^1\) fields through the old core by zero using its Dirichlet trace. The weak bounded-energy limit is also zero in \(W\), hence has zero trace on the new Lipschitz boundary. Compactness and uniqueness then identify the hard limit exactly as in the attachment. In particular convergence is in smoothing norms in the angular variables.

Write \(F\) for the common single-plane data of both endpoints. Two independent matching inputs are
\[
       g_1=\delta_d,\qquad g_2=\delta_{-d}-ic\,\overline{F(-\,\cdot\,)} .
\]
For \(g_2\) the total field is \(\overline{U_j}\) restricted to each applicable exterior. In fact for smooth angular density \(a\), stationary phase in the free Herglotz integral has incoming coefficient \(-2\pi a(-\theta)/(ik)\) and outgoing coefficient \(2\pi a(\theta)/(ik)\) in front of \(e^{\mp ikr}/r\). For \(a=-ic\,\overline{F(-\,\cdot\,)}\) the incoming coefficient is exactly \(\overline{F(\theta)}/(4\pi)\). Subtracting this entire Herglotz field from the conjugate scattered field leaves an outgoing homogeneous solution outside a large ball, with the differentiated Sommerfeld expansion as well. This proves the assertion by exterior uniqueness, and the two endpoint scattered fields for \(g_2\) agree outside a housing ball. Independence follows from the distinct unit atoms at \(d,-d\) and a smooth remainder. Equivalently both distributions satisfy \(V_\infty g_i=g_i\).

Let \(K\) be any \(m\)-dimensional space of matching angular distributions. Take one common finite negative Sobolev order containing all of \(K\). For each nonzero \(g\in K\), \(H_0g\ne0\): otherwise its physical field vanishes in open \(W\), hence on the connected base exterior. Its entire incident wave would then be outgoing outside a ball, hence identically zero, and injectivity of the Fourier transform of a distribution supported on the wavevector sphere gives \(g=0\). The same injectivity holds for \(H_\lambda\) on nonzero \(L^2\) data at every finite strength, by unique continuation for the bounded potential in the connected base exterior.

**Count finite phase passages.** Fix \(e^{-i\alpha}\ne1\) outside \(\operatorname{spec}V_\infty\). Being \(I\) plus compact, \(V_\infty\) has at most countable spectrum. On every finite real strength interval the family is real analytic as bounded operators, with smoothing remainders. Exceptional strengths where the phase is attained are isolated: local holomorphic extensions and analytic Fredholm reduction give a discrete set or universal singularity, and at \(\lambda=0\) the phase is absent. More directly at any individual crossing the finite-dimensional Schur complement calculation below proves isolation. There are finitely many on each compact interval and none for all sufficiently large strengths by the hard-limit operator norm convergence and the chosen endpoint gap.

At a crossing let \(P\) be the orthogonal projection onto its smooth finite-dimensional eigenspace. With \(Z=e^{i\alpha} V\), the compression of \(Z'\) there is \(-iPQP\), where \(Q=iV^*V'=cH^*H\) is positive definite on the eigenspace. The complement of \(P\) has an invertible \(Z-I\) block. Its Schur complement on \(P\) has zero value with invertible first derivative \(-iPQP\): the off-diagonal blocks vanish at the crossing. Thus \((Z-I)^{-1}\) has only a simple pole, whose residue has its range and co-range in \(P\). The finite eigenangles have positive first derivatives in the clockwise parameter \(\theta\) of \(e^{-i\theta}\), given by the eigenvalues of \(PQP\) (the same block expansion or the local self-adjoint analytic spectral reduction). Smoothness of the eigenspace allows these meromorphic finite-rank decompositions on all the fixed Sobolev orders by the scalar-plus-smoothing inverse.

If the sum of the ranks of the crossing projections were smaller than \(m\), there would be a nonzero \(g\in K\) pairing to zero with every one of their ranges. Off the crossings take the Cayley variable from the attachment,
\[
  C=i(Z+I)(Z-I)^{-1}-\cot(\alpha/2)I .
\]
The scalar \(\langle Cg,g\rangle\) is real, has removable singularities at every crossing by the residue calculation, and is nondecreasing between them since \(C'=2(Z-I)^{-*}Q(Z-I)^{-1}\). Approximation in the fixed negative Sobolev space justifies positivity on \(g\) at ordinary strengths. Removability makes it nondecreasing over the entire half-line. Its value is zero at the start, and its initial derivative is \(2c\|H_0g\|^2/|e^{i\alpha}-1|^2>0\). At the endpoint the Cayley coordinate is regular and converges in smoothing norms; \(V_\infty g=g\) gives limit zero. This contradiction proves the multiplicity count. For a cut that belongs to the hard spectrum, the single-passage assertion still follows from the bounded Cayley coordinate in the attachment, applied to \(g_1\).

**Trace cost.** On a finite strength interval \([0,T]\), denote by \(N_T(\alpha)\) the number of passages of \(e^{-i\alpha}\), counted with the finite multiplicities above. Endpoint choices at single phase values do not affect angular integrals. For \(0<\epsilon<\pi\),
\[
 \int_\epsilon^{2\pi-\epsilon} N_T(\alpha)\,d\alpha
       \le \int_0^T \mathrm{Tr}\, Q_\lambda\,d\lambda .
\]
Here are details avoiding any labeling at the essential accumulation point 1. Away from 1 the angular portion of each spectrum is locally contained in finitely many isolated finite-rank clusters. On small strength intervals their analytic spectral projections can be reduced to finite self-adjoint analytic matrices using a regular local angular logarithm and a unitary frame. Their real eigenangles admit local real-analytic branches by the finite-dimensional one-parameter self-adjoint perturbation theorem. Almost everywhere the sum of their positive angular speeds is precisely the trace of the compression of \(Q_\lambda\) to the corresponding spectral subspace, by differentiation of eigenvectors or the crossing block calculation. This is at most \(\mathrm{Tr}\,Q_\lambda\). Cover the compact strength interval by finitely many such local descriptions for the closed arc, using a slightly larger arc avoiding 1 with endpoints chosen off the spectrum at each chart center, then subdivide in strength. Change of variables on each monotone local real eigenangle branch, counting only portions in \([\epsilon,2\pi-\epsilon]\), gives the displayed inequality with multiplicity. \(Q_\lambda=cH_\lambda^*H_\lambda\) is positive trace class since the smooth incident family on bounded \(W\) gives a square integrable kernel. Finally take \(T\to\infty\) and \(\epsilon\downarrow0\) using monotone convergence. Almost every angular cut has at least \(m\) passages, which proves the trace bound. It applies independently on every directed chamber addition, even if the absolute trace cost over the infinite ramp is not known in advance to be finite.

## Attached single-return spectral proof and original exposed-contact proof

# A full relative scattering phase turn forced by any strictly nested original collision

## Statement

Suppose \(\bar A\Subset B\) are two original CB obstacles at a preassigned \(k>0,d\in S^2\) with identical complete FF4 for the coefficient-one plane \(p_d=e^{ikd\cdot x}\). No convexity, wall analyticity, isotopy or equality of topology is assumed. Put \(\Omega=B\setminus\bar A\). Choose ANY real bounded measurable \(w\) on \(\Omega\) with \(0<c_0\le w\le C_0\) a.e. In the fluid of \(A\) consider the mathematical comparison family with potential \(\lambda w\mathbf1_\Omega\), \(0\le\lambda<\infty\), Dirichlet wall \(A\), and the outgoing condition. The equation is \((\Delta+k^2-\lambda w\mathbf1_\Omega)U_\lambda=0\). Write \(F_\lambda(\theta;e)\) for its full FF4 kernel, \(\mathcal F_\lambda\) for its integral operator with usual sphere area measure on \(L^2(S^2)\), \(c=k/(8\pi^2)\), and \(S_\lambda=I+ic\mathcal F_\lambda\). Thus \(S_0=S_A\). Define
\[
 V_\lambda=S_A^*S_\lambda,\qquad
 (H_\lambda g)(x)=\sqrt{w(x)}\int_{S^2} U_\lambda(x;e)g(e)\,de\quad (x\in\Omega).
\]
For every \(0<\alpha<2\pi\) there is some **finite strictly positive** \(\lambda_\alpha\) and a nonzero smooth angular density \(h_\alpha\) with
\[
        S_{\lambda_\alpha}h_\alpha=e^{-i\alpha}S_A h_\alpha .
\]
In addition, define the arclength of the true prescribed column through strength \(T\) by \(L(T)=\int_0^T\|\partial_\lambda F_\lambda(\cdot;d)\|_{L^2(S^2)}d\lambda\), and the scalar energy \(E(T)=\int_0^T\int_\Omega w|U_\lambda(x;d)|^2\,dx\,d\lambda\). Then
\[
 \liminf_{T\to\infty}\frac{L(T)^2}{E(T)}\ge\frac{2\pi}{c},
 \qquad c\int_0^\infty\|H_\lambda\|_{L^2(S^2)\to L^2(\Omega)}^2\,d\lambda\ge2\pi .
\]
The second integral may have value \(+\infty\). This bound uses operator norm and the first uses only the evolving original column. The comparison family gives necessary consequences of one hypothetical original equality. No extra measurement, potential, or incidence is added to its hypotheses. General CB uniqueness remains open.

## Proof

We use the inner product linear in the first entry and the FF4 convention \(s=e^{ikr}F/(4\pi r)+O(r^{-2})\). A real bounded compactly supported potential exterior to the soft core has the usual unique outgoing solution. One may truncate on an enclosing sphere with the exact outgoing Dirichlet-to-Neumann map. Fredholm follows from its elliptic principal part, and uniqueness from the imaginary Green flux, Rellich and unique continuation for a bounded zeroth-order potential. The inhomogeneous data on the sphere account for the entire incident, leaving an outgoing scattered part. Dependence on \(\lambda\) is differentiable on all finite intervals by the bounded potential perturbation and local analytic inversion. In both angular variables the far kernel and its \(\lambda\)-derivative are smooth: incidence derivatives are fixed incoming entire solutions, and observation derivatives can be taken in the compact enclosing-surface representation. The operators \(\mathcal F_\lambda\) are smoothing.

**Hard outer limit.** On a ball \(B_R\) strictly containing \(\bar B\), work in \(B_R\setminus\bar A\) with zero inner trace and the exact outgoing outer sphere condition \(\partial_r U-T_k U=(\partial_r-T_k)p\). We record the compactness estimate as \(\lambda\to\infty\). The real energy estimate bounds \(\|\nabla U\|_2^2+\lambda\|\sqrt w U\|_{L^2(\Omega)}^2\) by \(k^2\|U\|_2^2+C\|U\|_{L^2(\partial B_R)}^2\) plus the absolute boundary forcing pairing. Here \(\Re\langle T_k f,f\rangle\le C\|f\|_{L^2(\partial B_R)}^2\), by the outgoing spherical harmonic eigenvalues \(k h_l^{(1)\prime}(kR)/h_l^{(1)}(kR)=-(l+1)/R+O(1)\) at fixed \(kR\) and high order. If bounded incoming boundary data allowed unbounded \(H^1\) norm for \(\lambda_n\to\infty\), divide by that norm. Weak \(H^1\) compactness, strong volume \(L^2\) and strong boundary \(L^2\), with the displayed bound, give a limit zero throughout \(\Omega\). On the exterior of \(B\) it has zero Dirichlet trace at \(\partial B\), the homogeneous outgoing condition on the sphere and the homogeneous Helmholtz equation. Test functions zero in \(B\) give this problem, and exterior uniqueness gives zero. The energy estimate then forces the normalized full \(H^1\) norm to tend to zero, a contradiction. Actual solutions are bounded and converge weakly to the hard outer solution extended by zero into \(\Omega\), by the same limit argument with the real forcing. Elliptic interior regularity in a free annulus between \(\partial B\) and the truncation sphere upgrades convergence on an intermediate enclosing sphere to \(C^j\) for all finite \(j\). Applying this proof also to differentiated incident waves and to convergent varying direction sequences proves uniformity over the compact direction sphere. Differentiation of the far formula on the intermediate sphere gives \(F_\lambda\to F_B\) with both angular variables in every finite \(C^j\). In particular smoothing operators converge in \(H^{-s}\to H^s\) norms for fixed finite \(s\). The argument requires no regularity for \(w\) beyond the stated bounds.

**Flux and monotone unitary path.** For \(g,h\) smooth angular densities, use the total field for \(h\) as the conjugate test in Green's identity against the derivative for \(g\). The derivative has zero incident part and its equation has right side \(w\mathbf1_\Omega U_\lambda[g]\). On the core wall both traces vanish. At infinity the flux against the conjugate incident is \(-\langle\mathcal F_\lambda' g,h\rangle\), by the plane Green representation and integration in directions. The flux against the outgoing scattered field conjugate is \(ic\langle\mathcal F_\lambda' g,\mathcal F_\lambda h\rangle\). Thus
\[
 (I-ic\mathcal F_\lambda^*)\mathcal F_\lambda'=-H_\lambda^*H_\lambda .
\]
Taking two undifferentiated fields in the same flux calculation gives \(\mathcal F_\lambda-\mathcal F_\lambda^*=ic\mathcal F_\lambda^*\mathcal F_\lambda\). This gives \(S_\lambda^*S_\lambda=I\); \(S_\lambda=I+\text{compact}\) of Fredholm index zero is unitary. Consequently
\[
        iV_\lambda^*V_\lambda'=iS_\lambda^* S_\lambda'=cH_\lambda^*H_\lambda\ge0.                 \tag{1}
\]
These identities of smooth kernels and scalar identity terms apply to distributional angular inputs with the indicated smoothing factors. Fix \(g=\delta_d\), for instance in \(H^{-s}(S^2)\) with \(s>1\). Although \(g\) has no Hilbert norm in \(L^2\), \((V_\lambda-I)g\) is smooth and \(H_0g=\sqrt w U_A(\cdot;d)\ne0\) in the open shell by unique continuation and \(p_d\) at infinity. By the assumed equality, \(V_\infty g=g\) where \(V_\infty=S_A^*S_B\).

Fix \(0<\alpha<2\pi\). Suppose \(e^{-i\alpha}\) is absent from \(\operatorname{spec}V_\lambda\) for every finite \(\lambda\). Put \(Z=e^{i\alpha}V_\lambda\) and introduce the self-adjoint bounded operator
\[
 C_\lambda=i(Z+I)(Z-I)^{-1}-\cot(\alpha/2)I.
\]
On a scalar phase \(e^{-i\theta}\), with \(\alpha-2\pi<\theta<\alpha\), this is \(\cot((\alpha-\theta)/2)-\cot(\alpha/2)\), which is increasing in \(\theta\) and vanishes at zero. \(C_0=0\). Differentiating the inverse and using \((Z-I)^{-1}Z=-(Z^*-I)^{-1}\) gives
\[
 C_\lambda'=2(Z-I)^{-*}(iV_\lambda^*V_\lambda')(Z-I)^{-1}\ge0.
\]
Thus \(C_\lambda\ge0\) and the entire finite-strength spectrum is in the oriented arc \(e^{-i[0,\alpha)}\). By norm convergence the limit spectrum lies in its closure (unitary normal operators have norm-continuous compact spectrum). To handle possible contact with the missing phase only in the hard limit, set \(D_\lambda=C_\lambda(I+C_\lambda)^{-1}\). It is smoothing, starts at zero, and
\[
 D_\lambda'=(I+C_\lambda)^{-1} C_\lambda'(I+C_\lambda)^{-1}\ge0.
\]
It is a rational function of \(V_\lambda\) whose scalar value is \(f/(1+f)\) for \(f=\cot((\alpha-\theta)/2)-\cot(\alpha/2)\). This rational function has no pole on the closed arc, extends at \(e^{-i\alpha}\) with value 1, and vanishes at 1. Hence \(D_\lambda\to D_\infty\) in smoothing norms sufficient to pair with \(g\) twice. More explicitly a rational function with these properties factors as \((z-1)b(z)\) with \(b\) rational and regular on the spectra; inverses of nonzero scalar multiples of \(I\) plus smoothing kernels have the same form and converge in each fixed Sobolev operator norm by inversion. Combine with the smoothing convergence for \(V_\lambda-I\). Since \(V_\infty g=g\), \(D_\infty g=0\).

Positivity of the smooth derivative kernel remains valid on \(g\) by smooth approximation in \(H^{-s}\) and duality. At zero its quadratic form on \(g\) is \(2c\|H_0g\|^2/|e^{i\alpha}-1|^2>0\). Thus the real scalar \(\langle D_\lambda g,g\rangle\) increases initially strictly and is nondecreasing for every finite strength. Its zero hard-limit value is impossible. The phase is therefore attained at finite positive strength. Since \(V_\lambda-I\) is compact smoothing and the phase differs from 1, it is a genuine eigenvalue, and the eigenvector is smooth by its eigenvalue equation. This proves the first conclusion without treating the original plane as an \(L^2\) angular density.

**Length of the original column.** Put \(F_\lambda^d=F_\lambda(\,\cdot\,;d)\). The same differentiated flux calculation on the single plane gives
\[
 (F_\lambda^d)'(d)-ic\langle (F_\lambda^d)',F_\lambda^d\rangle
 =-\|\sqrt w\,U_\lambda(\cdot;d)\|_2^2 .
\]
Let \(X_\lambda=F_\lambda^d-F_0^d\), \(\ell(H)=H(d)-ic\langle H,F_0^d\rangle\). Integration and real parts give
\[
 E(T)=-\Re \ell(X_T)-c\operatorname{Im}\int_0^T\langle X_\lambda',X_\lambda\rangle\,d\lambda .
\]
Close the Hilbert-space path \(X\) by the straight chord back to zero. This chord contributes no imaginary integral. For any rectifiable piecewise smooth closed curve of length \(L_*\) in a complex Hilbert space, the absolute value of that imaginary integral is at most \(L_*^2/(2\pi)\). Indeed use constant-speed arc length on period one, subtract the mean, apply Cauchy–Schwarz and the mean-zero period-one Wirtinger inequality in Hilbert space (Fourier series). This also follows by approximation if the path has stationary segments. Hence
\[
 E(T)\le |\ell(X_T)|+\frac{c}{2\pi}\big(L(T)+\|X_T\|_2\big)^2 .
\]
Here \(X_T\to0\) in \(C^\infty\); \(E(T)\) is nondecreasing and is bounded below by a positive constant once \(T\) is bounded away from zero. Dividing and taking lower limits gives the asserted lower bound on \(L(T)^2/E(T)\), without presupposing either integral finite over the full half-line. Finally the operator identity above gives \(\mathcal F_\lambda'=-S_\lambda H_\lambda^* H_\lambda\). Unitarity bounds the prescribed derivative norm by \(\|H_\lambda\|\,\|\sqrt w U_\lambda(\cdot;d)\|\). Integrating and applying Cauchy–Schwarz gives \(L(T)^2\le E(T)\int_0^T\|H_\lambda\|^2\,d\lambda\), proving the operator-norm claim.

The same argument works no matter which positive profile \(w\) is chosen. The necessity of these relative phases does not assert that any one such spectrum, or even all those phase attainments, constructs an original collision.


# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.

