# The measured field at every patch of the first housing sphere

## Statement

Use the three-dimensional original sound-soft CB class, with one coefficient-one incident plane, one prescribed frequency, full complex far field, connected material, complete connected one-sided smooth boundary and connected own exterior. Allow arbitrary topology. Normalize any common enclosing ball to \(B_1\) by a similarity and removal of the constant incident phase. Let \(A\ne B\) have exactly equal data, \(\kappa=kR\), \(t\) the first positive zero of the spherical Bessel function \(j_1\), and \(\delta=\kappa^2-t^2\). Let \(U\) be their common total field outside the closed housing ball.

For each \(0<r<1/4\) there are positive \(c_r,\eta_r\) such that for \(0<\delta<\eta_r\), every \(y\in S^2\) and every Helmholtz solution \(V\) throughout \(B_r(y)\) agreeing with \(U\) on its portion outside the closed unit ball satisfy
\[
                  \|V\|_{L^2(B_r(y))}\ \ge\ \exp(c_r\delta^{-1/6}).
\]
This includes crossing and nested matches, uniformly in the single incident direction. It makes no existence assumption on such a continuation. The same conclusion with a reduced \(c_r\) holds for the scattered field.

Consequently an exposed patch of the filled union cannot have a uniform one-sided analytic graph chart along a sequence of distinct matches with \(\delta\downarrow0\). Precisely, in rigid coordinates a disk \(|x'|<h\) in such a chart has graph \(z=f(x')\) on the boundary of the unbounded common fluid \(E\), and the prism \(0<z-f(x')<h\) over that disk lies in \(E\). The graph has one holomorphic extension to a complex neighborhood of width \(h\) of the disk with modulus at most \(M\). For each fixed \(h>0,M<\infty\), such a chart anywhere is excluded for \(0<\delta<\eta(h,M)\). In particular this applies to the outer obstacle of a nested pair, even if the inner obstacle has uncontrolled curvature or topology.

## Proof

We first establish the inputs from the ball comparison, recording below the native text of Propositions 71 and 72 and the archival exposed-contact theorem. Write \(\widetilde U_E\) for the total field on \(E\) extended by zero through its bounded complement. Write \(U_0(\kappa,d)\) for the true unit-ball total and \(\widetilde U_0\) for its zero extension. On a fixed enclosing ball,
\[
 \|\widetilde U_E-\widetilde U_0(\kappa,d)\|_{H^1}\le C\delta^{1/4}. \tag{2}
\]
Indeed the comparison chamber occupies all but \(O(\sqrt\delta)\) of the unit ball by Proposition 71, and the Dirichlet variational comparison in the proof of Proposition 72 bounds the squared \(H^1\) difference by the small fluid volume. All constants are uniform for \(\kappa\) near \(t\) and \(d\in S^2\). The ball field has an analytic extension across its sphere in a uniform fixed collar, with bounded derivatives of every fixed order there, uniformly in these parameters. For instance its separated expansion uses \(j_\ell(\kappa)/h_\ell^{(1)}(\kappa)\) multiplying the outgoing radial factors. Their large-degree bounds on any small fixed compact collar away from the origin give factorial decay after the product and retain convergence with derivatives. Alternatively rotate the direction to a fixed axis and use local analytic Dirichlet regularity on the fixed analytic sphere for \(\kappa\) in a compact real interval. Its exterior normal derivative \(q_0(\omega)\) at \(t,d\) has spherical mean \(e^{-it}\) by the radial mode \(j_0(tr)-j_0(t)h_0^{(1)}(tr)/h_0^{(1)}(t)\) and the Wronskian. Set \(p_d=\Re(e^{it}q_0)\). This real-analytic function has mean one.

We need both materials near the *same* regular sphere point on a shrinking scale. Call a body thin here if its own exterior has a nonempty comparison chamber outside \(\overline E\). For small \(\delta\) there is just one such component \(Q\) on that side by Proposition 71. The difference \(w=\Re(e^{it}(\widetilde U_D-\widetilde U_E))\) belongs to \(H^1_0(Q)\) by restriction and zero extension, and is a true eigenfunction at \(\kappa^2\). The two real quadratures are independent on \(Q\) by unique continuation in the connected own fluid and the pure incident plane at infinity. The lowest eigenvalue on \(Q\) tends to \(\pi^2\) by the capacity recovery for compact ball tests in Proposition 71. Its normalized positive ground state \(g\), together with the two quadratures \(W\), spans three directions. In the two-dimensional subspace of this span orthogonal to the ball ground mode every \(L^2\)-unit \(z\) has energy
\[
 t^2\le\|\nabla z\|_2^2=\kappa^2-(\kappa^2-\lambda_1(Q))|\langle z,g\rangle|^2 .
\]
Thus projection along \(g\) onto \(W\) changes vectors by \(O(\sqrt\delta)\) in \(H^1\); it is an isomorphism there for small \(\delta\), since the spaces have dimension two. The ball spectral gap above its first dipole eigenspace shows that these \(z\), and hence all of \(W\) at unit norm, are within \(C\sqrt\delta\) in \(H^1\) of a ball dipole. With \(b=1/\max(1,\|w\|_2)\), let \(a\cdot\omega\) be the normal derivative of a dipole approximating \(bw\) at this accuracy. Its normalization and the fixed dipole space give \(c\le b+|a|\le C\).

Inside the ball use this dipole and outside use \(b\Re(e^{it} U_0(t,d))\). The zero traces make their union \(H^1\) and their distributional source on the sphere is \(J=b p_d-a\cdot\omega\). Equation (2), the smooth dependence of the ball field on frequency, and the dipole estimate bound the \(H^1\) error of this union from \(b\Re(e^{it}\widetilde U_D)\) by \(C\delta^{1/4}\) on a fixed collar. Testing the true equation with any smooth collar test supported off \(\overline D\) gives
\[
              \left|\int_{S^2}J\psi\right|\le C\delta^{1/4}\|\psi\|_{H^1}. \tag{3}
\]
The change from \(t^2\) to \(\kappa^2\) costs \(O(\delta)\) on these bounded normalized fields. For a thick body (no chamber) its own fluid is \(E\) up to boundary null sets, and \(|B_1\setminus D|\le C\sqrt\delta\); equivalently this is the outer body in the strict-nesting alternative. The other alternative has two thin bodies.

In any prescribed cap centered at \(y\) of Euclidean radius \(r/8\), choose \(\omega_*\) where \(|p_d|\) and \(|J|\) for every thin member are all at least a common \(m_r>0\). Each \(J\) is real analytic and cannot vanish identically: its mean is \(b\), and when \(b=0\) its dipole is nonzero. The finite product of the functions is nonzero on some point of any open cap. Compactness of \(y,d\) and of the normalized coefficient sets gives the uniform bound, using the smaller concentric cap, continuity, and the uniformly bounded individual factors. The functions have uniformly bounded first derivatives.

Put \(\epsilon=L\delta^{1/6}\), with \(L=L_r\) large and fixed below. Both actual closed materials meet \(B_\epsilon(\omega_*)\). Otherwise for a thin material a nonnegative bump in this empty ball equal to one on its half ball has \(H^1\) norm \(O(\sqrt\epsilon)\), whereas its pairing with \(J\) is at least \(c_r\epsilon^2\) in absolute value. This violates (3) for large \(L\). For a thick material the missing volume would be \(\ge c\epsilon^3\), also impossible. This argument uses the actual materials, including in crossing configurations.

Let \(H=V-U_0(\kappa,d)^{\rm cont}\). Choose a fixed \(a=a_r>0\) so small that the ball of radius \(3a\) about \(x_0=(1+a)\omega_*\) lies in the reference analytic collar and in \(B_r(y)\), and \(3a\kappa<1\). Put \(M_V=1+\|V\|_{L^2(B_r(y))}\). By interior Caccioppoli, the \(L^2\) norm of \(\nabla H\) on \(B_{2a}(x_0)\) is at most \(C_r M_V\). On \(B_{a-20\epsilon}(x_0)\), wholly exterior, it is at most \(C\delta^{1/4}\) by (2). The three-ball bound for each derivative at radii
\[
              R_1=a-20\epsilon,\quad R_2=a+20\epsilon,\quad R_3=2a
\]
has exponent \(\theta=\log(R_3/R_2)/\log(R_3/R_1)\ge1-C_r\epsilon\). For completeness, for any regular Helmholtz solution in this ball its volume norm squared at radius \(s\le R_3\) is bounded above and below by fixed multiples of \(\sum c_\ell s^{2\ell+3}\) with nonnegative coefficients independent of \(s\). Expand in regular spherical waves; the power series for \(j_\ell(u)\) gives uniform two-sided bounds by fixed multiples of \(u^\ell/(2\ell+1)!!\) for \(0\le u\le1\). Orthogonality and radial integration supply \(1/(2\ell+3)\) in the coefficients. Hölder interpolation gives the asserted estimate. At points in \(B_{9\epsilon}(\omega_*)\), local interior \(L^2\)-to-sup estimates on \(\epsilon\)-balls at this bounded frequency now give
\[
       |\nabla H|\le C_r\epsilon^{-3/2}\delta^{\theta/4}M_V^{1-\theta}. \tag{4}
\]
If \(\log M_V\le 1/\epsilon\), the right side is at most \(C'_rL^{-3/2}\), since \(\delta^{-C_r\epsilon}\to1\). Choose \(L\) large enough for this and the estimates below, independently of the actual bodies. The exterior \(L^6\) bound \(C\delta^{1/4}\) for \(H\) from (2) and Sobolev gives \(|H|\le C\epsilon^{-1/2}\delta^{1/4}=CL^{-3/2}\epsilon\) at the top of the following prism. This follows by the local \(L^2\)-to-sup bound and Hölder on an exterior ball of radius \(\epsilon\).

Take vertical direction \(\omega_*\), with origin at \(\omega_*\), horizontal disk \(|x'|<3\epsilon\), and heights \(-4\epsilon<z<4\epsilon\). The reference real quadrature \(\Re(e^{it}U_0^{\rm cont}(\kappa,d))\), oriented by a possible change of sign, has vertical derivative at least \(m_r/2\) throughout. This follows from the choice of \(\omega_*\), \(\kappa-t=O(\delta)\) and the uniform collar derivatives. It is zero on the sphere, whose height here is \(O(\epsilon^2)\), and therefore has opposite signs with magnitudes at least \(m_r\epsilon\) at the two ends. Equations (4) and the top estimate, integrated vertically, preserve the strict end signs and positive vertical derivative for the same quadrature of \(V\). It has a single smooth zero graph \(z=h(x')\) strictly between the ends.

For each true material \(D=A,B\), its first contact from the top of any vertical line meeting its closure within the open prism is on this graph. Indeed the top lies in the known exterior of the housing, and unique continuation identifies \(V\) with the true \(U_D\) on the fluid along that segment up to first contact. The set of horizontal points with such a hit is closed relative to the disk: hit heights are \(h(x')\) and the material closure is closed. It is open there as well. At a hit the true smooth one-sided wall bounds a connected local fluid half-neighborhood meeting the incoming segment. The continued field agrees with the true field on this side and vanishes on the entire local wall. This smooth two-surface contained in the regular graph of the real quadrature is locally the same graph. The incoming side is fluid and the opposite side is material. The disk is connected and both sets of hits are nonempty by the shrinking-window argument. Hence the two walls coincide on the graph, exposed to infinity through the upper prism and the exterior of the housing. The exposed-contact rigidity theorem for the original smooth class then gives \(A=B\), a contradiction.

It follows that \(1+\|V\|_2>\exp(1/(L_r\delta^{1/6}))\). Absorbing the additive constant and the bounded incident plane in a reduction of the coefficient proves both asserted norm bounds.

Finally suppose fixed graph charts exist and pass to a subsequence. The centers lie in the closed housing. The frames have a convergent subsequence and the analytic charts have uniform derivative bounds on smaller disks by the Cauchy estimates. Every point on the smaller limiting graph lies in the unit sphere: it is in the closed housing and a strictly interior point would give a fixed positive volume of the upper fluid prism inside the ball, contradicting \(|E\cap B_1|\le C\sqrt\delta\). In particular the limiting graph is a sphere patch and its upper side is the exterior side, since the opposite choice also leaves a positive interior fluid volume. In the flattened upper half-box the Dirichlet field has uniform \(H^1\) norm by (2), uniform analytic coefficient bounds by the chart hypotheses, and uniform ellipticity and complementing Dirichlet condition. The local analytic elliptic boundary estimates on a smaller box give \(\|\partial^\alpha U_E\|_\infty\le C K^{|\alpha|}|\alpha|!\) there with uniform constants. These are the nested-local-set estimates for analytic elliptic Dirichlet systems, e.g. Costabel, Dauge and Nicaise, *Corner Singularities and Analytic Regularity for Linear Elliptic Systems I*, §2.7, with coefficient bounds, ellipticity and fixed box margins as above. Returning to Euclidean coordinates and taking Taylor series yields a uniformly bounded Helmholtz continuation in a fixed ball about a point of the limiting sphere. On a subball above the graphs outside the housing it is the true common field. Analytic uniqueness on the connected exterior portion of a smaller sphere-centered ball identifies it with the required germ there. This contradicts the norm bound.

The proof uses a single observed column throughout. Below are the native ball comparison inputs and the historical contact proof in their original scope.

## Native ball comparison proofs

# Proposition 71. Concentration at the first possible housing radius

## statement

Normalize a ball containing two distinct equal-data bodies to \(B_1\), and put \(\kappa=kR\) for its original radius \(R\). Let \(t_1\) be the first positive zero of \(j_1\), and \(\delta=\kappa^2-t_1^2\). Then \(\delta>0\). For each nonempty component \(Q\) of \(G_A\setminus\overline E\) or \(G_B\setminus\overline E\), every \(r<1\), and \(0<\rho<1/4\), as \(\delta\downarrow0\),
\[
 \operatorname{cap}(\overline B_r\setminus Q)
 \le C_r\left(\delta/\rho^2+1/|\log\rho|\right),\qquad
 |B_1\setminus Q|\le C\sqrt\delta .
\]
Here capacity is Newtonian. Along any such sequence of crossing pairs, one actual bounded common-fluid component \(V\) satisfies \(\operatorname{cap}(\overline B_r\setminus V)\to0\) for every fixed \(r<1\). The two branches in \(V\) may differ.

## proof

The positive ground state and two independent true quadratures at eigenvalue \(\kappa^2\) on \(Q\) give a real three-dimensional trial space in \(H^1_0(B_1)\) by zero extension, with Rayleigh quotients at most \(\kappa^2\). In the unit ball the ground eigenvalue is \(\pi^2\) and the next eigenspace is
\[
 E_1=\{c\,j_1(t_1|x|)\,e\cdot x/|x|:e\in\mathbb R^3\}.
\]
This follows by spherical harmonic separation, the strictly increasing centrifugal term for the first radial mode in each \(l\), and \(\pi<t_1<2\pi\). There is a strict gap above this three-dimensional eigenspace. Choose an orthonormal real two-frame \(w_1,w_2\) in the trial space orthogonal to the ball ground mode. Expanding in ball eigenfunctions gives \(\delta\ge0\) and shows that the squared \(H^1_0\) norms of both components outside \(E_1\) are \(O(\delta)\). Equality of the eigenvalues would force both frame elements to belong to \(E_1\) and vanish on the open original material, which is impossible.

Orthonormalize the two projections for small \(\delta\). This gives \(v_1,v_2\in E_1\) with \(\sum\|\nabla(w_i-v_i)\|_2^2\le C\delta\). The corresponding directions in \(\mathbb R^3\) are orthonormal when the common radial factor is normalized. Denote their perpendicular line by \(\ell\). On \(\overline B_r\), \(\sum |v_i|^2\ge c_r\operatorname{dist}(x,\ell)^2\), while \(w_i=0\) quasi-everywhere off \(Q\). Truncate \(|w_i-v_i|/(c'_r\rho)\) at one for each \(i\) to bound capacity off the \(\rho\)-tube about \(\ell\) by \(C_r\delta/\rho^2\). On the tube itself a logarithmic transverse cutoff, with a fixed longitudinal cutoff beyond both ends of the diameter, costs \(C/|\log\rho|\) in energy. This proves the first estimate and yields local capacity convergence on taking \(\rho=\delta^{1/4}\).

On the full ball \(j_1(t_1s)/s\ge c(1-s)\), by positivity in the interior and the simple first Bessel zero. The Dirichlet Hardy inequality on the ball therefore gives
\[
 \int_{B_1\setminus Q}\operatorname{dist}(x,\ell)^2\le C\sum_i
 \int_{B_1}\frac{|w_i-v_i|^2}{(1-|x|)^2}\le C\delta .
\]
The Hardy estimate follows from its one-dimensional integration-by-parts proof in a radial collar, with the inner cutoff controlled by Poincaré. The tube of radius \(\rho\) has volume \(O(\rho^2)\). This gives the stated volume estimate with the same \(\rho\).

A side with any comparison chamber has only one for small \(\delta\), since two disjoint chambers cannot each occupy almost the whole ball. In a crossing pair both sides have one, and \(Q_A\cap Q_B\) consists only of bounded common fluid. Its complement has vanishing capacity on compact interior subballs by subadditivity. Fix \(r<r'<1\). The first eigenvalue of \(O=B_{r'}\cap Q_A\cap Q_B\) converges to that of \(B_{r'}\). For the upper bound multiply a smooth compactly supported ball test by a cutoff vanishing near its missing set, of arbitrarily small \(H^1\) cost; the lower bound is monotonicity. Choose a normalized nonnegative first eigenfunction supported in one component of \(O\), which exists by the compact embedding and the componentwise splitting of energy. After extension by zero, simplicity of the ball ground state, compactness and convergence of the energies imply strong \(H^1_0(B_{r'})\) convergence to that positive mode. On \(\overline B_r\) it is bounded below, so the same capacitary truncation shows that the complement of this component has vanishing capacity there. Pass to the full hidden component containing it. The choices for different fixed \(r\) eventually agree by the volume occupied in a common smaller ball.

# Proposition 72. The limiting measured field and the true boundary openings

## statement

In the setting of Proposition 71, for every fixed \(m\),
\[
 \|F-F_{B_1}(\cdot;d,\kappa)\|_{C^m(S^2)}\le C_m\sqrt\delta
\]
in normalized coordinates for small \(\delta\). For every \(\epsilon>0\) there are \(\eta_\epsilon,c_\epsilon>0\) such that \(0<\delta<\eta_\epsilon\) implies
\[
 \operatorname{cap}(\overline D\cap\overline B_\epsilon(y))\ge c_\epsilon
 \quad(y\in S^2,\ D=A,B).
\]
Consequently both convex hulls approach the housing ball along any threshold sequence. The shapes, true conormals and private field energies need satisfy no compactness assumptions.

## proof

First let \(D_0\) be a fixed smooth reference material, and enlarge its fluid to a hard exterior \(E\supset G_{D_0}\) allowing a small fluid volume \(v=|E\cap D_0|\) in the reference material. Use a fixed enclosing sphere and the usual zero-extended Dirichlet spaces with its exact outgoing boundary condition. For \(v\) sufficiently small, the inverse of the truncated Helmholtz form is bounded uniformly on these spaces for frequencies in a compact positive interval. Otherwise take unit \(H^1\) functions with dual residual tending to zero. Their weak limit vanishes in \(D_0\) by the uniform \(L^6\) bound and the small fluid volume. All exterior reference tests remain available, including near the outer sphere. Thus the limit is a zero-Dirichlet homogeneous outgoing exterior solution, hence is zero. Strong \(L^2\) convergence, compactness of the outer \(L^2\) trace and the fixed-sphere Helmholtz Gårding bound contradict normalization.

The zero extension of the reference field \(U_0\) is an admissible comparison, by its collar approximation in \(G_{D_0}\). The equation for \(w=U_E-U_0\) has forcing equal up to sign to the reference conormal paired with the test trace on \(\partial D_0\). The \(W^{1,1}(D_0)\) trace estimate gives
\[
 \|\gamma\phi\|_{L^1(\partial D_0)}\le C\sqrt v\,\|\phi\|_{H^1}
\]
on the enlarged-fluid test space because both \(\phi\) and its gradient vanish almost everywhere on the removed material. The inverse bound gives \(\|w\|_{H^1}\le C\sqrt v\); applying the trace estimate again gives \(\|\gamma w\|_1\le Cv\). On the fixed exterior \(G_{D_0}\), Green reciprocity pairs this trace with the smooth reference conormal at each reciprocal observation direction. Its angular derivatives are uniformly bounded, so the \(C^m\) far-field difference is \(O_m(v)\). In the actual problem \(D_0=B_1\) and the common field on \(E\) is its hard exterior solution by Rellich and zero trace. The visible transverse charts of reference 17 ensure the variational restriction, without a uniform chart estimate. Proposition 71 gives \(v\le C\sqrt\delta\).

Suppose the capacity assertion fails at points \(y_n\to y\) for materials \(D_n\) along a threshold sequence. If \(D_n\) is the larger material in a nested pair, it contains the smaller body's comparison chamber, and hence almost all of a fixed interior subball of this window. This contradicts a capacity tending to zero. In the other cases \(D_n\) has a nonempty comparison chamber, so its material loses capacity on every strict interior subball by Proposition 71. It also loses capacity in the assumed fixed window about \(y\), after decreasing the radius. Smooth tests supported in either type of region can be multiplied by cutoffs of vanishing \(H^1\) cost to become admissible tests for the true \(D_n\)-fluid.

If the individual zero-extended total-field norms in the truncating ball diverge, normalize by those norms. The weak limit is zero outside \(B_1\) by the preceding estimate and the bounded common exterior fields. It solves the free Helmholtz equation inside \(B_1\) and across the window by the test recovery just proved. Continuation makes it zero throughout. The fixed Gårding inequality again contradicts normalization. With the resulting boundedness, an unnormalized subsequential limit equals the true sphere field outside and is a regular Helmholtz solution inside, with zero interior trace on the whole sphere by global \(H^1\). Its normal derivative agrees with the outer sphere conormal in the window. Both are real analytic on the full sphere, by the finite-dimensional ball Dirichlet eigenspace and the spherical exterior expansion for the plane. They agree everywhere, giving an entire glued solution with the pure plane plus outgoing asymptotics. Outgoing uniqueness makes it the plane, which cannot vanish on the sphere. This proves uniform aperture saturation, and the convex hull conclusion follows. For an original center \(c\), the normalized total field is \(e^{-ikd\cdot c}U(c+Rz)\) and its FF4 coefficient is \(R^{-1}e^{ik(\theta-d)\cdot c}F(\theta;d,k)\).


## Historical exposed-contact theorem

---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.

## intuition
The actual finite boundary order excludes every accessible tangent secondary zero wall. This closes the transverse set before applying compactness. When the exposed transverse set is empty, CB boundary connectedness makes each original whole boundary either exposed or unexposed; two exposed boundaries would glue the actual fields to an impossible entire outgoing solution, so exactly one exposes the original outer obstacle and forces strict nesting. Hidden fluid is never silently identified.
