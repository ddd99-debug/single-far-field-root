# One Fixed Plane Wave and the Missing Cauchy Matching Step

*Three-dimensional sound-soft obstacle identification — an unsent mathematical brief, 29 October 2026.*

This note isolates a question for specialist assessment. The material assembled here provides necessary structures and a matching formulation, but establishes neither general uniqueness nor a counterexample in the class below. The source and evidence distinctions are given in the accompanying short appendix; no access to the private archive is needed to understand the question.

**The original problem.** Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing the obstacles. The only physical incident field is
\[
p(x)=e^{ikd\cdot x},
\]
with coefficient exactly one. An admissible CB obstacle \(D\subset\mathbb R^3\) is a nonempty bounded open set whose material is path connected, whose entire boundary is a connected compact one-sided embedded \(C^\infty\) surface, and whose complete exterior \(G_D=\mathbb R^3\setminus\overline D\) is connected. Handles are allowed. No convexity, star-shapedness, analyticity, size, or nonresonance hypothesis is imposed.

The actual total field is \(U_D=p+s_D\), with
\[
(\Delta+k^2)U_D=0\quad\text{in }G_D,\qquad
U_D|_{\partial D}=0.
\]
Only \(s_D\) is outgoing. Our far-field convention is
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}).
\]
The question is whether equality of the complete complex functions \(F_{D_1}=F_{D_2}\) on \(\mathbb S^2\) forces \(D_1=D_2\). A proof for this full class or a distinct admissible pair with exactly equal data would resolve the alternative. Additional incident waves, intensity data, finite angular matching, and arbitrarily accurate approximations do not satisfy that alternative.

**A bounded component of an actual field [H1].** For a hypothetical distinct equal-data pair, let \(E\) be the unbounded component of \(G_1\cap G_2\). Rellich uniqueness identifies the fields on \(E\), without identifying them in bounded common-fluid pockets. After interchanging indices if necessary,
\[
\mathcal O=G_2\setminus\overline E
\]
is bounded and nonempty. The recorded necessary-condition theorem supplies a bounded component \(V\) of the global set \(\{x\in G_2:U_2(x)\ne0\}\), lying in \(\mathcal O\), such that
\[
U_2|_V\in H^1_0(V;\mathbb C).
\]
Its real and imaginary parts are independent real Dirichlet eigenfields at \(k^2\). No regularity of \(\partial V\) is assumed: the proof uses the Lipschitz zero extension at the original smooth wall and distance cutoffs. For \(J=\operatorname{Im}(\overline{U_2}\nabla U_2)\), it also gives \(\int_VJ=0\), both signs of \(J\cdot d\), and a loop with nonzero integer phase winding. These are necessary structures, not an incompatibility with the original exterior response or a construction of a second complete wall.

**What component recombination retains [H2].** A separate historical theorem works in the broader class of smooth obstacles with connected exteriors, allowing disconnected material and boundary. For \(\mathcal K=\mathbb R^3\setminus E\), it selects complete original material components inside the finitely many connected filled components of \(\mathcal K\). Open gluing constructs nonempty smooth equal-data hybrids with connected exteriors, and localizes a hypothetical ambiguity to one differing filled component while retaining the unchanged physical background.

The theorem does not state that every hybrid retains the material and whole-boundary connectivity required here. No CB-preserving reduction is used in this brief. Moreover, the compactly supported localized difference \(w\) is source-bearing, not a homogeneous cavity eigenfield. With \(W_j=U_j\) in \(G_j\) and zero in its own solid,
\[
(\Delta+k^2)W_j=q_j\,\delta_{\partial D_j},\qquad
q_j=\partial_{\nu_j}U_j,
\]
where \(\nu_j\) points from material into fluid. The localized difference retains the signed original-wall sources. Hidden-fluid values and normal derivatives, as well as common-background responses, remain coupled. Zero pairing with entire Helmholtz tests is automatic for such compact differences and does not erase those sources.

**The selected consultation interface [A1].** Consider only strictly nested CB obstacles
\[
\overline{D_-}\Subset D_+,\qquad
\Omega=D_+\setminus\overline{D_-},\qquad
\Gamma_\pm=\partial D_\pm.
\]
Keep every component of \(\Omega\). Let
\[
E_\Omega=\{v\in H^1_0(\Omega;\mathbb C):(\Delta+k^2)v=0\},
\qquad N_+v=\partial_{\nu_+}v|_{\Gamma_+}.
\]
The equation is weak and the normal trace is understood in \(H^{-1/2}(\Gamma_+)\). On the outer boundary \(\nu_+\) is also the outward normal of \(\Omega\); the inner shell normal is \(-\nu_-\). The full eigenspace, including every multiplicity, is retained.

Define \(\Lambda_+^{\mathrm{out}}f\) as the \(\nu_+\)-derivative of the unique outgoing exterior Helmholtz solution with complete trace \(f\) on \(\Gamma_+\). The actual outer-obstacle normal response is
\[
q_+[p]=\partial_{\nu_+}p-
\Lambda_+^{\mathrm{out}}(p|_{\Gamma_+}).
\]
Thus this datum is fixed by the same physical problem, not freely chosen. An existing author-side trace calculation supports the historical matching formulation
\[
F_{D_-}=F_{D_+}
\quad\Longleftrightarrow\quad
q_+[p]\in N_+(E_\Omega). \tag{M}
\]
Its precise source chain is identified in the appendix; this brief does not independently certify it or present it as new progress. It is complete Cauchy matching in another notation. Two real phases and spectral multiplicity alone do not settle membership. The first missing substantive step is an actual restriction excluding, or a legal realization establishing, this membership for the prescribed plane wave. A realized member would give a CB counterexample; exclusion of nested pairs alone would not prove general CB uniqueness. Intersecting walls and hidden-fluid configurations remain outside this selected subproblem. No exhaustive nested/intersecting classification is assumed.

**A recent limited diagnostic [L1].** A physical fixed-plane-wave construction on a smooth flat-patch body and its small translate realizes the previously known defect in the unaltered printed Appendix B.2 identity of Diao–Liu–Tao, arXiv:2604.12835v1. The full finite-expression residual is rigorously nonzero. The two far fields are unequal. This tests one local transfer rule; it neither rejects the polyhedral main theorem nor supplies a separator for equal-data CB obstacles. Corrected ATD identities remain distinct objects.

We would welcome assessment of three specific questions:

1. Is (M), with these complete spaces, normals and exterior data, covered by an established theorem or counterexample mechanism for a preassigned plane wave?
2. Do the actual-field component conditions [H1] impose information on (M) beyond what matching already entails, particularly at multiple resonances?
3. What precise additional statement would be needed to use [H2] as a reduction within CB, rather than within its broader obstacle class?
