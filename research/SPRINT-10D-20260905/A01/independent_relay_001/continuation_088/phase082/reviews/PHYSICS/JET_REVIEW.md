# Independent PHYSICS review of actual jets and normal-test obstruction

**CHECKPOINT**

This is a new bound review. It does not inherit an acceptance from the early interface packet. No verifier, formalization, descendant or author-file edit was performed.

## Bound inputs and outcome

Lead input: `LEAD_ACTUAL_JET_NORMAL_TEST.md`, SHA256 `78ca652ad168b129f11e89e4c73f392de311a5c4ace502bd1e3f318a630b039a`.

R3 input read and preserved: `tasks/R3/NORMAL_TEST_PROOF.md`, SHA256 `2a49500dcf9b8e85cc8890424cbf1958ca3eebd149d8de187320def98ed4e7bc`. This hash was reported to the lead for freeze confirmation. Exact copies are under JET_FROZEN_INPUT; later bytes do not inherit this review.

The substantive physical mechanism passes independent reconstruction: actual distorted Herglotz 2-jets have precisely the Helmholtz trace relation; the differential classification is valid on this actual testing family; all shell Green signs and the full eigenspace normal Gram obstruction are correct. No actual extra measured incidence is introduced. The conclusions are restrictions on a proposed class of tests, not uniqueness or nonexistence of original matching pairs.

Before a selected theorem is frozen, make the lead statement's wall-domain and regularity assumptions explicit. Its first-order local theorem starts with V,a defined only on an open O inside G; a later wall-preservation assertion needs those coefficients to extend to the relevant whole wall collars. The normal-lift statement should require smooth psi up to both walls, as the complete R3 proof already does, or state the weak dualities. These are statement-completeness repairs, not a discovered counterexample to the intended smooth assertion.

## Independent reciprocity and actual-jet reconstruction

Let Gamma be the complete physical boundary with material-outward normal, and let Lambda be the outgoing exterior Dirichlet-to-Neumann map. For two smooth boundary values f,g, their actual outgoing solutions have zero limiting **bilinear**, unconjugated Wronskian at infinity. Green's identity therefore gives

    integral_Gamma f Lambda g = integral_Gamma g Lambda f.

This symmetry concerns the complete obstacle, all components included. It is not an isolated-component approximation or an assumption that the total field is outgoing.

If v_f is the outgoing solution with boundary f, its far-field amplitude in the normalization v_f=exp(ikr)A_f(theta)/(4 pi r)+O(r^-2) is

    A_f(theta)=integral_Gamma [f partial_nu p_-theta-p_-theta Lambda f]
             =integral_Gamma f[partial_nu p_-theta-Lambda p_-theta]
             =integral_Gamma f q_D^-theta.

Here q_D^-theta is the normal derivative of the actual total field p_-theta+s_D^-theta: its scattered field has boundary -p_-theta and derivative -Lambda p_-theta. This checks both the sign and the 4 pi normalization.

Construct Phi_D(x,y)=Phi(x,y)+v_f(x), f=-Phi(.,y), for y in the true exterior. The boundary is zero on every physical wall, and the only point singularity is the original free source at y. The preceding formula and the actual total-field single-layer representation give

    Phi_D^infty(theta,y)
       =exp(-ik theta·y)-integral_Gamma Phi(z,y)q_D^-theta(z)
       =U_D(y,-theta).                                      (J1)

The kernel and its scattered correction are smoothly differentiable in y on any compact subset of G; all original boundaries are a positive distance from such a source compact. Thus differentiating (J1) in y is legitimate. No point source is inserted into a material component, and no hidden-domain continuation is used.

Fix x0 in G. If J=alpha+b·grad+B:Hess, with B symmetric, annihilates the 2-jet of U_D^h for every smooth h, then the continuous angular kernel J U_D(x0,omega) is zero for every omega. Equation (J1) says that v(x)=J_y Phi_D(x,y)|_(y=x0) has zero full far field. It is outgoing and homogeneous on G minus {x0}. Rellich gives v=0 near infinity. Removing one interior point from a connected open subset of R³ leaves it connected, so unique continuation gives v=0 throughout G minus {x0}.

Near the source, the scattered correction to Phi is smooth in x and y. The leading Hessian singularity is

    [3 omega·B omega-tr B]/(4 pi r³).

Its vanishing for every real unit omega forces B=beta I. The next dipole term, of order r^-2, then forces b=0. Away from the source, Delta_y Phi=-k² Phi. The remaining r^-1 coefficient is (alpha-k²beta)/(4 pi), forcing alpha=k²beta. Thus J=beta(Delta+k²). Conversely this J annihilates every actual solution jet.

The surviving source distribution is -beta delta_x0; the proof claims zero only away from x0. Discarding that residual delta would incorrectly rule out the genuine Helmholtz jet relation. The lead draft explicitly preserves it. Complex finite-dimensional annihilator duality now proves that the actual jet image is the full nine-dimensional hyperplane tr Hess=-k²u. The finite-dimensional image is automatically closed; this statement supplies no bounded-cost approximation of whole solutions or arbitrary boundary traces.

## Commutator, physical wall preservation and geometric scope

For P=V·grad+a,

    [Delta+k²,P]u
       =2 sym(DV):Hess u +(Delta V+2grad a)·grad u +(Delta a)u.

The actual-jet result, pointwise in O, implies sym(DV)=lambda I, Delta V+2grad a=0, Delta a=2k²lambda. In dimension three the conformal Killing equation yields Delta V=-grad lambda. Then grad a=grad lambda/2, and taking divergence gives 3 Delta lambda=-Delta lambda. Consequently Delta lambda=0, Delta a=0, and k>0 forces lambda=0. The derivative identity for a Killing field gives V=b+Omega x, Omega skew, and a constant on the connected O. No reality of the scalar a is needed. The regularity C³ for V and C² for a in the lead draft suffices for these displayed differentiations; the C⁴ assumptions in R3 are more than sufficient.

For the wall corollary assume in addition that V,a have the stated one-sided regularity on collars of every physical wall, and that the equation-preservation hypothesis applies on the relevant connected exterior region. On a wall, P U_D^h=(V·nu)q_D^h because both U and its tangential derivative vanish. If V·nu were nonzero at a point, continuity would make it nonzero on a patch, forcing q_D^h=0 there for every h. For any one nonzero smooth h, zero Cauchy data on that patch and exterior connectedness force U_D^h=0 in G. The incoming part of a nonzero entire Herglotz field cannot be canceled by an outgoing scattered field. Contradiction. This argument proves tangency without any unsupported assertion that q never vanishes at a point.

A globally affine Killing field tangent to every wall generates an isometry flow preserving the bounded obstacle. A translation or a screw with nonzero axial translation has unbounded orbits, so it cannot preserve a nonempty bounded set. A nonzero remaining flow is rotational. Thus the lead's nonrotational-obstacle statement is correct once the global/collar setup is specified. The scalar constant multiplication remains allowed and supplies no outward normal test.

For any complete closed target boundary, the affine Killing field has divergence zero, hence its total normal flux is zero. A strictly positive normal component is impossible. In R3's possibly disconnected shell, separate componentwise affine coefficients are allowed; the complete divergence theorem and tangency on all inner walls still give zero total outer normal flux. No material or boundary connectedness was silently added.

## Shell forcing and full eigenspace audit

R3 assumes a smooth strict shell Omega=D2 minus closure(D1), with all walls and all components present, and smooth fields up to its boundary. The shell outward normal is nu2 on Gamma2 and -nu1 on Gamma1. For a full Dirichlet eigenfunction phi and a Helmholtz test psi zero on Gamma1, Green's identity gives

    integral_Gamma2 (P psi) conjugate(partial_nu2 phi)
      -integral_Gamma1 (V·nu1)(partial_nu1 psi)conjugate(partial_nu1 phi)
      =-integral_Omega conjugate(phi)[L,P]psi.            (J2)

Both signs match the physical normals. Setting V=0 on the inner wall and V=rho nu2 on the outer wall yields the claimed normal pairing with the **negative** commutator volume pairing. At psi=phi and rho>0 this pairing is nonzero for phi≠0.

The complete outer normal map N:E→L²(Gamma2) is injective even when Omega is disconnected: extend eta in E by zero to the actual outer exterior G2, obtaining a function on G1. If N eta=0, no wall source is created at Gamma2 because both value and normal traces match zero. The extension is homogeneous on connected G1 and vanishes on open G2, so eta=0. The untouched Gamma1 remains a boundary, rather than a deleted source. This independently validates R3's full positive-definite Gram form G_rho(eta,zeta)=integral_Gamma2 rho Neta conjugate(Nzeta).

Fredholm compatibility for a zero-wall repair Lz=-[L,P]phi requires that its right-hand side be orthogonal to **every** element of E. Testing already against phi gives the positive normal self-pairing, so no such repair exists. Altering the lift in the shell interior, adding a scalar a, or adding a homogeneous eigenfunction to a putative correction does not change that obstruction. The lower bound on approximating rho q2 by actual outer value traces follows directly from their orthogonality to q2 and Cauchy–Schwarz. This is a trace-range obstruction in the fixed geometry, not extra measured equality.

The repaired radial commutator is independently correct:

    [d_r²+2r^-1 d_r, chi d_r]f
      =2chi' f''+(chi''+2chi'/r+2chi/r²)f'.

The positive 2chi/r² term is essential. The earlier rejected minus sign is not inherited. For the auxiliary concentric shell resonance, the endpoint Wronskian gives the volume pairing -16 pi² and the outer normal self-pairing +16 pi² exactly. The constant Herglotz incident field differs from the original unit plane, as the source proof repeatedly states.

## Independent executed checks, sources and novelty

`jet_exact_checks.py` performs exact rational checks: nine independent local Helmholtz jets in the ten-coordinate ambient jet space; rank five of the traceless Hessian singularity equations; and direct expansion of the repaired radial commutator. The latter gives -5977/21168 for both the expansion and repaired formula, versus -27847/21168 for the rejected sign. The script's free-space jet samples are only an algebra calibration; the full-background proof (J1) supplies the actual distorted-jet result.

Actual native and web searches for mixed reciprocity are preserved in JET_SEARCH_RECIPROCITY.json and JET_WEB_RECIPROCITY.json. They returned rough-surface/layered-medium variants and other contexts. No such theorem is imported. Equation (J1) is proved above with the actual complete Dirichlet obstacle and the current normalization. The primary Ivanyshyn–Kress–Serranho PDF already downloaded for this review lane supplies the matching actual single-layer sign convention; its Section 3 linearized density results do not imply this packet's global endpoint.

The classification is classical fixed-frequency symmetry theory, and the compatibility identity is classical Green/Fredholm theory. The actual-jet argument is a local completeness application of mixed reciprocity and point multipoles. I find no basis here for claiming a new general inverse-obstacle uniqueness theorem or a new global normal-density restriction. The useful outcome is the precise exclusion of the attempted universal local first-order positive normal-test repair while retaining the actual background, original inner walls and full shell eigenspace.

## First unsupported implication and review limits

No false physical line was found in the intended smooth, full-background scope. The draft needs explicit wall/collar and test-regularity wording before a standalone final statement; its mixed-reciprocity sentence should include the short derivation or an exact applicable source. These findings were sent to the lead.

The first unproved original arrow is unchanged: a universal statement excluding the actual fixed-plane paired data from the actual joint trace annihilator for every distinct admissible pair. The proof does not assert that an operator preserving one chosen field preserves all actual tests. It does not rule out nonlocal tests, higher-order operators, field-dependent coefficients, or controlled extra source terms. Extending its conclusion to any of those would be unsupported.

This review establishes no fresh-service verdict and promotes no canonical claim. Reproduce from the bound copies, (J1)–(J2), and the exact script/output/stdout files. Later revised bytes require an explicit delta review.
