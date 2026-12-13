# An arbitrarily localized bulge of one true wall cannot be compensated by retuning both frequency and direction

## Statement

Let \(A\ne B\) be original three-dimensional CB sound-soft solids with arbitrary topology, and let \(I\Subset(0,\infty)\) be a compact interval. Use exactly one coefficient-one plane \(e^{i\kappa d\cdot x}\) in each experiment, \(\kappa\in I,\ d\in S^2\), with the full complex \(e^{i\kappa r}/(4\pi r)\) normalization.

Suppose the undeformed pair has a matching experiment in \(I\). Let \(Q\) be a nonempty bounded comparison component of \(G_j\setminus\bar E\), \(E\) the unbounded common fluid. Choose any regular relatively open face of \(\partial Q\) on a true wall disjoint from the other wall, and any nonempty subpatch compactly contained in it. Such a face exists in strict nesting and in the exposed crossing situation. Then one can deform **only that true wall**, leaving the other body fixed, by a nonnegative smooth outward normal bump of arbitrarily small support in the subpatch, so that for small nonzero height \(t\)
\[
 \inf_{\kappa\in I,\ d\in S^2}\ \max_{i}
 \big|F_{A(t)}(\theta_i;\kappa,d)-F_{B(t)}(\theta_i;\kappa,d)\big|\ \ge c|t|.
                                                                            \tag{1}
\]
Here the finite ordinary receivers can all be selected in any prescribed nonempty open aperture. The constants may depend on the original pair, the frequency band, the chosen bump and the aperture. All near-base shapes are original legal ones, including for small negative \(t\). Near an undeformed real match \((\kappa_*,d_*)\) the same observations can also control \(|\kappa-\kappa_*|\) linearly. In a compact interval with no base match there is already a uniform positive gap, which persists for small perturbations.

There is a multivariable version. Write \(m(\kappa)\) for the Dirichlet multiplicity of \(\kappa^2\) on this same \(Q\), and let \(\mathcal K\) be the finite nonempty set of base matching frequencies in \(I\). For any
\[
     1\le p\le \min_{\kappa\in\mathcal K}(m(\kappa)-1)
\]
one may use \(p\) independently variable bump heights \(\tau=(\tau_1,\ldots,\tau_p)\), each supported in its own arbitrarily prescribed disjoint open subpatch of that face. A dense open set of ordered choices of centers works; sufficiently concentrated normalized nonnegative smooth bumps at these centers give (1) with \(|\tau|\) in place of \(|t|\). At every real matching base input the joint local holomorphic ideal of the actual receiver differences is
\[
                 (\tau_1,\ldots,\tau_p,\kappa-\kappa_*,J_{\rm ang}),             \tag{2}
\]
where \(J_{\rm ang}\) is the original pair's unmoved fixed-frequency angular observation ideal. In particular even a multiple angular zero cannot absorb any of these shape changes through a simultaneous frequency and direction adjustment. Each individual measured number still concerns just the original pure plane at that input.

## Proof

**The common finite list and the two real phases.** The geometric entrance and the comparison-component argument in the appendix give a bounded Lipschitz \(Q\), including when the original walls have arbitrary unseen intersections. Such a component has at least one free other-wall face: its relative boundary in the connected \(G_j\) is nonempty because \(E\) supplies a nonempty open subset outside it. At a relative boundary point in \(G_j\), an exposed other-wall face is smooth and is disjoint from \(\Gamma_j\); the adjacent half of that chart is in the component. Equivalently the component is reached by following a path in \(G_j\) to \(E\). A nested shell also has its two separate walls. On any chosen regular free face the modes have smooth conormals by local smooth elliptic boundary regularity.

At equality the true restriction \(u=U_j|_Q\) is a nonzero Dirichlet eigenfunction of \(-\Delta_Q\) for \(\kappa^2\). Its real and imaginary parts are linearly independent: a vanishing real quadrature propagates from \(Q\) to all of the connected own fluid, contradicting the order-one oscillation of that quadrature of the incident plane along the incident axis at infinity, where the outgoing part is \(O(1/r)\). In particular \(m(\kappa)\ge2\). There are finitely many such frequencies on \(I\) by compact resolvent. At each such frequency, the traces in \(Q\) of distinct matching directions are complex linearly independent. A vanishing finite linear combination would propagate to the full own exterior and make the corresponding finite plane sum \(O(1/r)\). On a ray with distinct projected directions the long-interval mean of the squared modulus is the sum of the squared coefficients. It cannot tend to zero except for the zero combination. Consequently there are at most \(m(\kappa)\) matching directions and only finitely many base inputs to address.

**Rank from one surface patch.** At one such input select a real \(L^2(Q)\)-orthonormal basis \(\psi_1,\ldots,\psi_m\) of the eigenspace. Write \(u=\sum b_l\psi_l\), with \(b\in\mathbb C^m\). The independence just proved means that \(b\) is not a scalar multiple of a real vector. Set \(w(x)=(\partial_{n_Q}\psi_l(x))_{l=1}^m\), with \(n_Q\) the outer normal of \(Q\), and \(q(x)=w(x)^\mathsf T b\). On every nonempty open subset of the face the real vectors \(w(x)\) span \(\mathbb R^m\). Otherwise a nonzero real eigenmode would have both Dirichlet and Neumann trace zero there and vanish in \(Q\) by Cauchy uniqueness. The same gives complex spanning over \(\mathbb C\), and the nonzero set of \(q\) is open dense.

Successively choose centers \(x_i\) in their assigned subpatches to have the columns
\[
                  b,\quad q(x_i)w(x_i)\quad (1\le i\le p)                       \tag{3}
\]
complex linearly independent for every input on the finite list. At a given step the current span is a proper complex subspace. Outside the zero set of \(q\), failure would require \(w(x_i)\) to lie in this subspace, a closed constraint with empty interior on each open subpatch by the spanning property. For all finitely many matches the allowed choices remain dense open. Continuity of (3) gives openness for complete tuples, and the same argument starting in arbitrarily smaller prescribed product neighborhoods gives density. At \(p=1\), already any nonzero \(w(x)\) with \(q(x)\ne0\) is independent of \(b\), because it is real.

Choose smooth nonnegative bumps of integral one on that true wall concentrating at these centers, supported in the assigned patches. Extend their outward normal velocities \(X_i\) smoothly with compact support in disjoint free collars avoiding the other wall. For \(\Phi_\tau(x)=x+\sum_i\tau_iX_i(x)\) all sufficiently small real parameters give global diffeomorphisms fixing the other complete wall and an outer housing collar. They transport the whole comparison geometry, including hidden fluid. The derivative of the pulled-back form \(-\Delta-\kappa_*^2\) on its real eigenspace, as a matrix of form pairings in the \(L^2\) basis, is the Hadamard matrix
\[
 (C_i)_{ab}=-\int_{\partial Q} (X_i\cdot n_Q)
                    \partial_{n_Q}\psi_a\,\partial_{n_Q}\psi_b\,dS .
\]
Only the smooth chosen face contributes. To verify the identity without edge regularity, differentiate the two metric terms in the pulled-back form and the Jacobian mass term. In the smooth support collar the resulting volume density is the divergence of
\[
 X_i(\nabla\psi_a\cdot\nabla\psi_b-\kappa_*^2\psi_a\psi_b)
       -(X_i\cdot\nabla\psi_a)\nabla\psi_b-(X_i\cdot\nabla\psi_b)\nabla\psi_a
\]
by the eigen-equations. On the face the two tangential gradients of the functions vanish. Integrating gives the stated negative normal pairing. Faces outside the collar have zero vector field there. The sign of \(X_i\cdot n_Q\) is a fixed material-to-chamber orientation sign times the nonnegative bump. Hence \(C_i b\) approximates the same fixed sign times \(q(x_i)w(x_i)\), up to the immaterial minus sign. For sufficiently concentrated *finite* bumps,
\[
                          [\,b,C_1 b,\ldots,C_p b\,]
\]
has rank \(p+1\) at every input on the list.

**Recovering every shape coordinate and the frequency as germs.** At a base matching experiment put \(\rho=\kappa^2-\kappa_*^2\), a regular local coordinate. Complexify the bump parameters and two angular coordinates near the real base. The fixed-housing pulled-back own Dirichlet problems are holomorphically invertible near the base, using the outgoing sphere DtN at the varying \(\kappa\), which is analytic near positive real \(\kappa_*\). The shape and frequency analyticity can also be read directly in [Dalla Riva, Luzzini and Musolino, *Multi-parameter analysis of the obstacle scattering problem*](https://arxiv.org/abs/2110.05393). Let \(J\) be the actual aperture observation ideal in this local ring, and \(R\) its further quotient by the \((r+1)\)st power of the maximal ideal, for arbitrary \(r\).

In \(R\), all far-field differences vanish at all observation angles, by testing coefficient functionals and angular analyticity as in the appendix. The frequency now varies. Outside the housing each outgoing spherical harmonic of the difference at fixed radius is its harmonic far-field coefficient times a scalar analytic in \(\kappa\) near \(\kappa_*\) (the spherical Hankel multiplier in the chosen normalization). It too vanishes in \(R\). Throughout the pulled-back \(E\), equality follows by induction on the nilpotent maximal-ideal filtration, using homogeneous Helmholtz unique continuation on each graded part. As in the appendix the selected total restricts to \(v\in H^1_0(Q)\otimes R\) satisfying the pulled-back variational equation \(L(\tau,\rho)v=0\), with base value \(u\).

Split off the eigenspace using the fixed energy inner product. Solve the complementary equation analytically and test the reduced equation against \(\psi_a\) in the \(L^2\)-orthonormal basis. The Schur matrix vanishes at \((0,0)\); its differentiated entries are precisely the form pairings on the kernel since the cross blocks vanish there. Its \(\rho\) derivative is \(-I\) from the mass and its \(\tau_i\) derivatives are \(C_i\). Thus it has an analytic expression
\[
               D(\tau,\rho)=-\rho\,B(\tau,\rho)
                         +\sum_{i=1}^p\tau_i A_i(\tau,\rho),
        \qquad B(0,0)=I,\quad A_i(0,0)=C_i .
\]
Taylor expansion, or integration of the first derivatives along the radial segment in parameter space, gives the exact factorization. If \(b_R\) is the coordinate vector of the projected \(R\)-valued field, then \(D b_R=0\) and its constant term is \(b\). Among the columns \(-B b_R,A_1 b_R,\ldots,A_p b_R\) some \((p+1)\)-row square minor has nonzero constant determinant by (3) and the bump choice. It is invertible over \(R\). The equation forces \(\rho=\tau_1=\cdots=\tau_p=0\) in every truncated quotient. Krull intersection gives \(\rho,\tau_i\in J\). At these coordinates zero the observed rows are exactly the original angular rows. Subtracting that restriction puts their difference in \((\rho,\tau)\), hence (2). This proof uses a single complex physical solution in the Artinian ring. Its two real phases are needed only at the real base point; no antiholomorphic continuation of a perturbed far field is used.

Each coordinate on the left of (2) has an expression through finitely many actual observations with bounded holomorphic coefficients locally. These yield the linear bound for \(|\tau|+|\kappa-\kappa_*|\) at a base match. At any nonmatching base input in \(I\times S^2\), angular analyticity supplies a receiver in the aperture with a nonzero difference, and continuity gives a neighborhood with positive lower bound. A finite subcover of \(I\times S^2\) proves (1) and its multivariable version. Variation of frequency and direction in the theorem describes its uniform quantifiers; the far field in each comparison is still measured at one frequency and one incident direction.

## Boundary of the conclusion

The common isotropic scaling of both obstacles and the reciprocal rescaling of the frequency give exact covariance, including at any hypothetical match. A local deformation of a single true wall acts on a real eigenspace through its patch conormal, and one true plane already excites two independent real phases. This is the source of the additional observable shape coordinates in (2). The theorem excludes persistence under these local changes and gives a first-order discrepancy. It does not decide whether the starting undeformed pair with equality exists.



# Appendix. Shape-parameter reduction and the complete original geometry theorem

# Uniaxial stretching separates every exact one-plane pair even after angular retuning

## Statement

Fix the original real \(k>0\). Let \(A\ne B\) be arbitrary original three-dimensional sound-soft CB solids. Their materials, complete compact smooth one-sided walls and own exteriors are connected. Allow arbitrary topology and hidden common fluid. For each real unit \(d\) the physical incident is exactly \(e^{ikd\cdot x}\), and \(F_C(\theta;d)\) denotes its complete complex far field with coefficient \(e^{ikr}/(4\pi r)\).

Let \({\cal P}=\{H=H^\mathsf T\ge0:\operatorname{tr}H=1\}\). Put \(C_{t,H}=(I+tH)C\) for \(C=A,B\). In any nonempty open receiver aperture there are finitely many ordinary directions \(\theta_i\) and constants \(c>0,\eta>0\), depending on the fixed pair, \(k\) and the aperture, such that for all \(H\in{\cal P}\), \(d\in S^2\) and \(0<|t|<\eta\),
\[
 \max_i |F_{A_{t,H}}(\theta_i;d)-F_{B_{t,H}}(\theta_i;d)|\ \ge\ c|t| .           \tag{1}
\]
The input direction can be chosen afresh for each strain and each \(t\). Uniaxial \(H=ee^\mathsf T\) is included for every real unit \(e\). In particular even the most favorable retuning of the incident direction cannot preserve a hypothesized original collision through first order under any of these stretches. At a matching base direction, holding that direction fixed also gives the reverse \(O(|t|)\) upper bound for the complete far-field difference, uniformly over \(H\).

There is a local analytic statement for common motions. Choose a real matching base incidence \(d_0\) for the fixed distinct pair. Let \(E\) be its unbounded common fluid and choose a nonempty connected bounded component \(Q\) of \(G_j\setminus\bar E\), where \(G_j\) is either own exterior. Let \(\Phi(t,h)\) be a real family of common smooth diffeomorphisms, analytic in the finite real parameters \(t,h\) in the needed coefficient norms, with \(\Phi(0,h)=I\). The family can be taken to equal the identity outside a housing ball. Pull the Dirichlet form of \(-\Delta-k^2\) on \(\Phi(t,h)Q\) back to \(H^1_0(Q)\). If the \(t\) derivative of this form at \((0,h_0)\), restricted to the complete \(k^2\) eigenspace of \(Q\), is nonsingular, the holomorphic ideal of physical far-field differences in local strain and incident coordinates is exactly
\[
                 (t,J_0),                                                        \tag{2}
\]
where \(J_0\) is the angular observation ideal for the original unmoved pair at \(d_0\), extended to the joint ring. The observations in any nonempty open aperture suffice. The diffeomorphism may move both complete walls and all their exposed faces.

As a nonaffine example (2) and the linear lower bound hold for simultaneous motions \(x\mapsto x+t\nabla\phi(x)\) on a housing of the two solids with
\[
              \phi(x)=\sqrt{|x-z|^2+a^2},\qquad z\in\mathbb R^3,\quad a>0 .
\]
They hold uniformly for \((z,a)\) in any fixed compact parameter set with \(a>0\). This includes centers in the physical comparison chamber. No added physical illuminations are used in testing a single prescribed direction.

## Proof

**Moving the comparison component.** If there is any real match at \(t=0\), the complete original-pair entrance theorem reproduced in the audit appendix gives strict nesting or a finite transverse exposed crossing. Some \(Q\) is nonempty and bounded. In strict nesting it is a component of the shell. In crossing, away from \(\partial E\) its own boundary is simply the true own wall with the fluid on one side. At a smooth exposed face in \(G_j\) its boundary is the other wall, with its local component on the material side. At an exposed transverse circle use the two defining functions of the walls: the unbounded common fluid occupies the common open quadrant and a comparison region occupies one exclusive quadrant. Consequently \(Q\) is Lipschitz. Hidden contacts of the original walls are not additional cuts in this own comparison component. For the base matched incidence, \(U_j=p+s_j\) agrees with the other total on \(E\). Its restriction \(u_0\) to \(Q\) is in \(H^1_0(Q)\) and solves the Dirichlet eigen-equation, by the own Dirichlet condition, equality on \(E\) at the other faces, and the Lipschitz trace theorem. It is nonzero: unique continuation from the open \(Q\) through its connected own exterior otherwise gives a plane canceled by an outgoing field at infinity. Common diffeomorphisms carry the whole \(E\), the complete \(Q\) and its exposed faces to the corresponding sets for the moved pair.

**Analytic equations with all observed rows.** In a fixed sufficiently large ball use the outgoing sphere DtN condition on its boundary and the pulled-back variational problem on each fixed perforated own-fluid ball. The inner trace is zero. Change the deformation outside the housing if necessary to fix an outer collar. For small real parameters the physical problem is the ordinary unique exterior Dirichlet problem, and at the base its variational realization is boundedly invertible by the Fredholm alternative and exterior uniqueness. The form coefficients and the incident trace are holomorphic after complexifying the finite motion parameters and the two local coordinates of \(d\) on \(z\cdot z=1\). Analytic inversion gives holomorphic pulled-back solutions and outgoing fields. Deformations are required analytic only in parameters, with smooth spatial coefficients.

Write \({\cal O}\) for the local holomorphic parameter ring and \({\mathfrak m}\) for its maximal ideal. Let \(J\) be the ideal of all point receiver differences on the chosen aperture. Fix \(r\) and the finite-dimensional local algebra \(R={\cal O}/(J+{\mathfrak m}^{r+1})\). View the truncated Taylor expansions of the two pulled-back fields as fields with values in \(R\). On the far sphere their differences vanish in \(R\) for every direction. Indeed this is true on the aperture by definition, and testing against every linear functional on \(R\) extends it to the full sphere by angular analyticity. Outside the housing, Rellich's lemma applied coefficient by coefficient gives equality, since \(k\) is fixed and the incident cancels. Throughout \(E\) the difference satisfies the same pulled-back homogeneous differential equation. Reduce modulo the maximal ideal of \(R\) and apply usual homogeneous unique continuation on \(E\). If the difference belongs to the \(m\)th power of that ideal, reduce modulo its \((m+1)\)st power: the base Helmholtz operator acts on this graded part, since all coefficient perturbations raise the degree. Unique continuation gives equality there as well. Nilpotence then gives equality in \(R\) on all of \(E\).

Restrict the \(R\)-valued field of the chosen label to \(Q\), calling it \(u\). Its trace vanishes coefficientwise on the own faces. On the other exposed faces the equal fields from \(E\) give zero trace: the chosen field lives across that face in its own fluid and the other has the true Dirichlet trace. The Lipschitz trace theorem gives \(u\in H^1_0(Q)\otimes R\). The weak homogeneous pulled-back equation on \(Q\) follows first against compactly supported tests and then by density. Its constant term is the nonzero \(u_0\).

**Reduction to the actual Dirichlet eigenspace.** Identify \(H^1_0(Q)\) with its dual using its usual fixed energy inner product and denote the analytic family of bounded operators representing the forms by \(L(t,h)\). Complexification uses transposes on holomorphic geometric coefficients and a fixed antilinear test slot. At \(t=0\) the operator \(L_0\) is selfadjoint Fredholm, since its principal energy form is coercive and the \(L^2\) mass form is compact. It is independent of \(h\). Its kernel \(P\) is exactly the \(k^2\) Dirichlet eigenspace. In the fixed orthogonal splitting \(P\oplus P^\perp\), the complement block stays analytically invertible. The Schur complement on \(P\) has the form
\[
               D(t,h)=t\,C(t,h),\qquad
   C(0,h_0)=L_t(0,h_0)|_{P\times P}.
\]
This follows since both cross blocks vanish at \(t=0\) for every \(h\). The hypothesis makes \(C\) invertible as a matrix over \({\cal O}\), hence over \(R\). Solving the complement equation in \(R\) and then the kernel equation gives \(tP u=0\), where \(P u\) denotes the kernel component. Its base value is \(u_0\). Select a constant continuous linear functional nonzero on \(u_0\); its value on \(P u\) is a unit in \(R\). Thus \(t=0\) in \(R\) for every \(r\). The holomorphic local ring is Noetherian and Krull intersection for the cyclic module \({\cal O}/J\) now gives \(t\in J\). The elementary facts used here are [Weierstrass division and Noetherianity](https://jirilebl.github.io/scv/scv.pdf) and [Krull intersection, Stacks Project, Lemma 10.51.4](https://stacks.math.columbia.edu/tag/00IP).

At \(t=0\) every observation is precisely the original angular row, independently of \(h\). Each row differs from that value by a multiple of \(t\). Together with \(t\in J\) this proves (2). In particular finitely many actual row germs from the aperture have a bounded-coefficient analytic linear combination equal to \(t\); this yields their linear lower bound in a real neighborhood of the base point. An estimate only on eigenvalues of the bounded component would not by itself provide this bound on the measured amplitudes.

**Rank-one strains and a smooth radial motion.** For the affine strain use spatial cutoff equal to one on a ball containing \(Q,A,B\) and smaller than the outer housing. For sufficiently small \(|t|\) the cutoff extension is a global diffeomorphism. On \(Q\) the forms are those for the exact affine map. For real symmetric \(H\) on the kernel the mass and principal terms from differentiating the constant Jacobian cancel. The remaining derivative on a mode \(v\in P\) is
\[
                    -2\int_Q \overline{\nabla v}\cdot H\nabla v .
\]
For normalized \(H\ge0\) choose an eigenvector \(e\) at an eigenvalue at least \(1/3\). A nonzero \(v\in H^1_0(Q)\) cannot satisfy \(\partial_e v=0\), since its zero extension would then be an \(L^2\) function constant along that direction. Equivalently the one-dimensional Poincaré bound on lines gives \(\|\partial_e v\|_2\ge \pi\|v\|_2/\operatorname{diam}(Q)\). Thus the compressed form is strictly negative definite, including at rank one. For analytic neighborhoods of a boundary point of \({\cal P}\) we let the independent entries of \(H\) vary freely; nondegeneracy persists there by continuity.

For any smooth \(\phi\) the derivative for the common velocity \(\nabla\phi\) on \(Q\) restricts on \(P\) to
\[
 -2\int_Q \nabla^2\phi[\overline{\nabla v},\nabla v]
                  +\tfrac12\int_Q(\Delta^2\phi)|v|^2.
\]
Indeed the Jacobian derivative contributes \(\int(\Delta\phi)(|\nabla v|^2-k^2|v|^2)\). Testing the weak eigen-equation against \((\Delta\phi)v\), taking real parts, and integrating \(\nabla|v|^2\) by parts gives the displayed mass term. The zero trace permits this calculation without edge terms. For \(s=(|x-z|^2+a^2)^{1/2}\) the Hessian is positive definite (eigenvalues \(1/s,1/s,a^2/s^3\)) and \(\Delta^2s=-15a^4/s^7\). This proves strict negative definiteness and hence (2) also for the stated genuinely spatially varying motions.

Finally \({\cal P}\times S^2\) is compact. At any base point with unequal full data there is an ordinary receiver in the aperture with nonzero difference, by angular analyticity, and this persists locally. At any matching base point apply (2). A finite neighborhood subcover gives a common receiver list, \(c\) and \(\eta\), proving (1). The same proof applies to the compact family of radial centers and widths. At a collision the upper bound follows by analytic dependence in a sphere norm on a compact parameter set. All comparisons and angular retunings here have the one fixed real frequency and exactly the prescribed plane for the experiment concerned.

## Role of the result

The archive's common isotropic dilation test reduces to the frequency variable by similarity, and its joint frequency–angle ideal proves membership of the frequency displacement for fixed walls or fixed supplying faces. A rank-one stretch changes the two complete shapes and their common comparison geometry; a nonaffine radial motion also changes the metric differently at different points. Compressing the pulled-back Dirichlet form yields the corresponding exact ideal and first-order gap even if the incident direction is adjusted. No conclusion about equality at the undeformed shapes follows from (1).



# Appendix. Original CB entrance and full source proof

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
