# Stable exclusion of bounded Dirichlet zero domains near the two-window limit

Status: AUTHOR_CANDIDATE_UNVERIFIED. This is a new exact compactness strengthening. No frozen candidate has been changed and no native verifier has been launched by this helper. The original equal-far-field uniqueness problem remains unresolved.

## 1. Abstract stability theorem

Fix k>0. Let F be a nontrivial complex solution of (Delta+k^2)F=0 in the centered ball B_R in R^3. Suppose its zero set contains no nonempty embedded C-infinity two-dimensional surface patch. Let K be any fixed compact subset of B_R, and choose rho<R with K contained in B_rho.

There is delta>0 such that every nontrivial complex Helmholtz solution G in B_R satisfying

    ||G-F||_(C1(closure(B_rho))) < delta

has the following property: there is no nonempty bounded open set Omega with closure(Omega) contained in K and G=0 pointwise on the entire topological boundary of Omega.

No smoothness, connectedness, uniform area, curvature, reach, or convergence assumption is imposed on Omega or its boundary. In particular this excludes all smooth added-obstacle components compactly contained in K. The fixed frequency and compact containment are essential hypotheses of the proof.

The theorem is proved in sections 2--6. Sections 7--8 apply it to the exact two-window leading field and explain the additional dependencies for physical fields.

## 2. An elementary analytic zero-set lemma

We first prove that the zero set Z={F=0} has two-dimensional Hausdorff measure zero in B_R. This avoids any reliance on an unstated analytic stratification theorem.

A basic analytic fact used below has an elementary proof: a nontrivial real analytic function on a connected open subset of R^m has an m-dimensional Lebesgue-null zero set. At any point some finite-order derivative is nonzero, since infinite-order vanishing would give a zero Taylor series and then the identity theorem. A suitable directional derivative of that finite order is nonzero as well, because the associated nonzero homogeneous derivative polynomial cannot vanish on every direction. It stays nonzero in a sufficiently small box. On every line in that direction through the box, repeated Rolle's theorem gives at most that many zeros of the function, unless its order is zero, when there are no zeros. Fubini proves that the zero set in the box has measure zero. A countable cover proves the assertion. The same statement holds in real analytic manifold charts; smooth local coordinate changes preserve null sets on compact subcharts.

Choose a nontrivial real component f of F, either Re F or Im F. For each x in Z, let m>=1 be its order of vanishing there. Choose a multi-index alpha of length m with D^alpha f(x)!=0, and an index j with alpha_j>0. For beta=alpha-e_j,

    D^beta f(x)=0,      grad(D^beta f)(x)!=0.

Consequently Z is covered by the countable collection of regular analytic hypersurfaces

    H_beta={x in B_R:D^beta f(x)=0,
                         grad(D^beta f)(x)!=0},

over all multi-indices beta. Each H_beta has a countable collection of connected real analytic coordinate charts, by the analytic implicit function theorem and second countability.

On any such chart, the restrictions of Re F and Im F cannot both vanish identically, because the chart would then be a smooth two-dimensional patch in Z, contrary to the hypothesis. At least one restriction is a nontrivial real analytic function. Its zero set has surface measure zero by the preceding elementary fact, and it contains Z intersected with that chart. Countable subcharts with bounded smooth metric coefficients identify surface null measure with two-dimensional Hausdorff null measure. Taking the countable union gives

    H^2(Z)=0.                                                (2.1)

Helmholtz solutions are indeed analytic: for a weak solution the function exp(kt)F(x) is weakly harmonic in four variables. Harmonic regularity and analyticity then give the required analytic representatives and continuation. No analyticity assumption on a hypothetical Omega is involved.

## 3. The complement of the limiting zero set is path connected

Let a,b be any two points of B_R\Z. Radial projection from a is locally Lipschitz away from a. In fact Z stays a positive distance from a, since F(a)!=0 and F is continuous, so its restriction to Z is Lipschitz, with some finite constant. Equation (2.1) implies that the projection of Z onto the unit sphere about a has surface measure zero.

The set of points q in B_R for which the segment from a to q meets Z lies in the cone over that spherical null set. Polar coordinates, with radial distance bounded by 2R, show that this set has three-dimensional Lebesgue outer measure zero. The same is true with b in place of a. Select q in B_R outside the union of those two null sets. Convexity of the ball puts both segments [a,q] and [q,b] in B_R, and the choice of q makes them avoid Z. The two segments provide a path in B_R\Z.

Thus

    B_R\Z is path connected.                                (3.1)

This argument requires neither a global description of analytic strata nor a tubular neighborhood of the zero set. The same reasoning applies in the smaller concentric ball B_rho.

## 4. Zero extension over an arbitrary open zero-boundary domain

Let G be smooth in a neighborhood of closure(B_rho), and suppose Omega is a nonempty bounded open set with closure(Omega) contained in K and G=0 on its whole topological boundary. Set

    v(x)=G(x) for x in Omega, and v(x)=0 otherwise.

Write L=sup_(B_rho)||D G||, with the real derivative norm for the map to C. Then v is globally Lipschitz on R^3 with constant at most L.

For two points in Omega, this follows by applying the derivative bound to the segment between them in the convex ball B_rho. For two points outside Omega it is immediate. If x lies in Omega and y lies outside, take the first exit z from Omega along the segment from x to y. Then z belongs to the topological boundary, the segment from x to z lies in closure(Omega), and

    |v(x)-v(y)|=|G(x)-G(z)| <= L|x-z| <= L|x-y|.

This also proves continuity of the zero extension at every boundary point. No boundary regularity was used.

The restriction G|Omega belongs to H1_0(Omega), and its zero extension belongs to H1(R^3). Here are details that avoid a rough-domain trace theorem. Let s(x)=dist(x,R^3\Omega). The same boundary estimate gives |G(x)|<=L s(x) for x in Omega. Choose a Lipschitz cutoff chi_h(s) equal to zero for s<=h, one for s>=2h, and with derivative bounded by 1/h. Then chi_h(s)G is an H1 function compactly supported in Omega. It can be mollified inside Omega, so it belongs to H1_0(Omega).

As h tends to zero, these functions converge to G in H1(Omega). All derivative and value errors are supported in the inner strip {x in Omega: s(x)<2h}; this strip has measure tending to zero, since Omega has finite volume and every point of Omega has positive s. The only additional derivative term is bounded by |G|/h<=2L on the transition strip. The other terms are bounded by G and its derivative. Thus their H1 error tends to zero by absolute continuity. The H1_0 density assertion follows. The standard zero-extension isometry for H1_0, proved first for compactly supported smooth functions and then by completion, gives

    grad v=1_Omega grad G almost everywhere,
    support(v) contained in K.                               (4.1)

If G solves the Helmholtz equation and is not identically zero, analytic continuation ensures G is not zero on the nonempty open Omega. Testing its weak equation by G|Omega, now justified by H1_0 density, gives

    ||grad v||_L2(R3)^2=k^2||v||_L2(R3)^2,
    ||v||_L2(R3)>0.                                         (4.2)

For complex fields this identity is obtained by the usual conjugated test; it is real and exact.

## 5. A fixed-frequency lower bound that survives irregular geometry

Use the ordinary homogeneous Sobolev inequality in R^3,

    ||v||_L6 <= C_S ||grad v||_L2.

It applies to compactly supported H1 functions, including the zero extensions above; for a complex field it follows by applying the real inequality to |v|. Holder and (4.2) give

    ||v||_L2^2
       <= |Omega|^(2/3)||v||_L6^2
       <= C_S^2 |Omega|^(2/3) k^2 ||v||_L2^2.

Dividing by the nonzero norm proves

    |Omega| >= m_0 := (C_S k)^(-3) >0.                       (5.1)

The numerical best Sobolev constant is unnecessary. This inequality needs no boundary smoothness and applies even to a disconnected Omega.

Suppose G_n tends uniformly to the nontrivial analytic F on K, and such domains Omega_n exist. The analytic zero set of F has volume zero (also a consequence of (2.1)). Choose a>0 so small that

    |{x in K:|F(x)|<=2a}| < m_0/2.

For all sufficiently large n, uniform convergence gives |G_n|>=a on {x in K:|F(x)|>2a}. The volume bound implies

    integral_(Omega_n) |G_n|^2 >= a^2 m_0/2.                 (5.2)

Thus the normalized fields cannot become negligible on their entire bounded zero-boundary domains. This step rules out a vanishing limit without presuming any geometric compactness of those domains.

## 6. Compactness contradiction and proof of the stability theorem

If the theorem in section 1 were false, choose nontrivial Helmholtz solutions G_n with C1 distance to F less than 1/n on closure(B_rho), and corresponding nonempty open Omega_n with closure contained in K and zero values on the whole boundary. Let v_n=1_(Omega_n)G_n, extended by zero to all R^3.

The C1 bounds and section 4 give a uniform global Lipschitz constant. The fields are uniformly bounded and have common compact support K. Arzela--Ascoli therefore gives a subsequence converging uniformly on R^3 to a continuous compactly supported v. Equation (5.2) and dominated convergence on K imply ||v||_L2>0.

For every x in B_rho,

    v_n(x) is either 0 or G_n(x),

so uniform convergence gives v(x) in {0,F(x)}. On B_rho\Z the quotient v/F is a continuous function with values in the discrete set {0,1}; it is therefore locally constant. The complement is connected by section 3, so this quotient is constant. There is a point in B_rho\K at which F!=0, since B_rho\K contains a nonempty open annulus and a nontrivial analytic function cannot vanish there. At that point v=0. Hence v/F=0 everywhere on B_rho\Z. On Z the pointwise alternatives already give v=0. Outside B_rho the support condition gives v=0 as well, contradicting ||v||_L2>0.

This proves the asserted C1 neighborhood and completes the abstract theorem. The proof is sequential only in deriving existence of delta; it does not ask for convergent boundaries or for a limit domain.

## 7. Standalone verification of the hypothesis for the two-kernel limit

Fix a nonresonant radius R, meaning j_l(kR)!=0 for every l>=0. For two nonparallel unit directions omega_1,omega_2 let

    K_j(x)=1/(4 pi R^2) sum_(l>=0)(2l+1)
          [j_l(k|x|)/j_l(kR)]P_l(xhat dot omega_j).

These are the real interior Helmholtz Poisson kernels at the two boundary points. Their expansions converge with all derivatives on compact interior balls. Let c_1,c_2 be complex numbers with Im(conjugate(c_1)c_2)!=0, and put

    F=c_1 K_1+c_2 K_2.

Then F satisfies the hypothesis of section 1. For completeness the required no-surface argument is reproduced here, so it is not an opaque dependency on a previous candidate.

The coefficient matrix from (K_1,K_2) to (Re F,Im F) is invertible. Thus F=0 is equivalent to K_1=K_2=0. Each K_j is nontrivial, real analytic, and axially symmetric about omega_j; its value at zero is 1/[4 pi R^2 j_0(kR)]!=0.

If they shared a smooth surface patch M, the rotation field X_j(x)=omega_j cross x would be tangent to M wherever grad K_j is nonzero, because X_j K_j=0 and grad K_j is normal to M. The nonzero-gradient points are dense on M: otherwise a relatively open patch would have both zero value and zero normal derivative, and zero extension across that patch followed by the analytic continuation argument of section 2 would make K_j identically zero. Continuity therefore makes each X_j tangent everywhere. Their Lie bracket is, up to sign, the rotation field with axis omega_1 cross omega_2 and is tangent as well. The three axes span R^3. Thus at every nonzero point of M its tangent plane is x-perp, and r=|x| is locally constant on M. The origin is not on M since K_j(0)!=0. A connected subpatch therefore lies in a centered sphere S_b, 0<b<R.

Its inclusion in S_b is relatively open. Real analyticity on the connected sphere makes K_1 vanish on all S_b. The degree-zero and degree-one spherical projections then force j_0(kb)=j_1(kb)=0. This is impossible: j_0(z)=sin(z)/z and j_1(z)=sin(z)/z^2-cos(z)/z have no common positive zero. Hence F has no smooth two-dimensional zero patch. It is also nontrivial, since K_1,K_2 cannot both vanish identically and the complex coefficient matrix is invertible.

Applying section 1 now gives an unconditional, fixed-R conclusion for any exact Helmholtz fields C1-close to this explicitly stated F. No screen or physical-scattering theorem is needed for that abstract implication.

## 8. Consequence for the exact screen and smooth physical families

The separately frozen physical-vortex proof establishes the following small-window limit at each fixed nonresonant R, for separated windows centered at R omega_j:

    epsilon^(-3) U_(R,epsilon)
       -> F_R := kappa [g_R(R omega_1)K_1+g_R(R omega_2)K_2]

in C1 on every compact interior ball, where kappa>0 and g_R is the physical closed-sphere total-field normal derivative. Assume the two displayed physical coefficients are real-linearly independent, as in that construction.

Conditional on that separately submitted exact convergence theorem, for every fixed compact K inside B_R there is epsilon_0>0 such that no exact screen field with 0<epsilon<epsilon_0 has a nonempty bounded open zero-boundary domain Omega with closure contained in K. Apply the C1 stability neighborhood from sections 1 and 7 to the normalized field epsilon^(-3)U_(R,epsilon). The nonzero normalization changes no zero boundary.

The same exclusion passes to the actual smooth physical obstacles in the established sequential regime. First choose epsilon small enough that the normalized screen field is within half the stability tolerance. For that fixed epsilon, the separately submitted thickening theorem gives C1 convergence of its physical smooth-obstacle fields U_(R,epsilon,eta) to the screen field as eta tends to zero. Hence there is eta_0(epsilon)>0 such that for all 0<eta<eta_0(epsilon),

    epsilon^(-3) U_(R,epsilon,eta)

stays in the stability neighborhood on the chosen compact ball. These physical fields also admit no such Omega in K. All their physical incident fields remain the same coefficient-one plane wave and their scattered parts remain outgoing; only a comparison scalar was introduced.

This rules out the proposed operation of adding a nonempty obstacle wholly inside that fixed K while preserving the same total field, once the sequential parameters are sufficiently small. It makes no assertion about domains approaching the shell or the apertures, nor about simultaneous R-to-resonance and epsilon-to-zero limits, nor about more general independent original obstacle pairs. No original uniqueness or original counterexample is claimed.

## 9. Source and verification boundary

The new arguments supplied in full are: derivative-hypersurface covering and Hausdorff-null zero set; elementary two-segment path avoidance; Lipschitz zero extension and H1_0 density on arbitrary open domains; fixed-frequency volume and nonvanishing mass bounds; the compactness contradiction; and the full two-axis kernel rigidity needed for application.

Classical analytic foundations are the homogeneous Sobolev inequality in R^3, Arzela--Ascoli, Fubini, Rolle's theorem, smooth chain/product rules, and harmonic analyticity/continuation. An accessible primary source is [Hunter, Notes on Partial Differential Equations](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf): Theorem 3.28, printed p.63, gives the inequality for smooth compactly supported functions, and the density passage in Theorem 3.31, printed pp.66--67, gives its Sobolev extension. These exact locations were reopened and checked during this subtask. Theorem 2.10/Corollary 2.11, printed pp.24--25, supply harmonic analyticity and continuation. Spherical conventions and recurrences are those in [NIST DLMF 10.47](https://dlmf.nist.gov/10.47) and [10.51](https://dlmf.nist.gov/10.51), already read during the phase construction. No analytic stratification, nodal-domain regularity, or capacity theorem is silently imported.

Sections 1--7 are a standalone exact candidate. Section 8 explicitly imports the separately frozen window/thickening convergence theorem and must retain its actual verification status. This helper has not called a fresh native verifier, performed a Lean formalization, or established the original full uniqueness conjecture.
