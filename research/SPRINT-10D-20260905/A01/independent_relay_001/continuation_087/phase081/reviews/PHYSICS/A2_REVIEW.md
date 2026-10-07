# Independent physical review of the frozen A2 packet

Terminal review verdict: **CHECKPOINT**.

Review outcome: no critical physical, sign, domain, or quantifier error found in the scoped mathematical assertions of PROOF.md sections 1–5. One noncarrying cutoff-domain clarification is recorded below. The original terminal implication is explicitly unproved in section 6. This report does not promote the original inverse problem, certify literature priority, or replace the independent verifier.

## 1. Exact inputs, independence and scope

The author PROOF.md was hashed before substantive checking:

    47da7d13f2a47593d0626826f19833de8d5a3aedeeac32aee5fc0084464191aa

Author RESULT.md:

    6f9898cf30fe6bbe564015781aa0c948eabe86a3ae324b4d09e4fe3f866d79c2

A2_INPUT_BINDING.json records the complete input paths, lengths and hashes. Exact copies of the selected frozen author files are preserved in A2_FROZEN_INPUT/. The author files were not edited. An early message manually omitted one character in the proof hash; this was corrected explicitly, and the binding uses the directly computed value. No source-byte change occurred.

Before reading this candidate, I independently prepared HOSTILE_TESTS.md, including physical-source, resonant-density and exact-incidence tests. Those prior artifacts and their first manifest remain preserved. I then read the full A2 PROOF.md, RESULT.md, computational source/output and reproduction notes. I read the complete carrying Appendix B F1–F4 and the adjoining F5 scope note in phase_080/SUBMITTED_PROOF_REQ1.md; its full-file hash is bound in A2_INPUT_BINDING.json. I did not import a prior verifier verdict. I inspected the actual native search outputs and the relevant Martin2017 primary-source definitions, three-dimensional force discussion and Appendix.

The reviewed physical class is exactly nonempty admissible original obstacles: bounded open D in R^3 with complete one-sided smooth boundary and connected exterior; k>0; the same coefficient-one p_d; only the scattered field outgoing; no convexity, topology, symmetry or spectral restriction. The pair in section 3 is hypothetical and unchanged, assumed to have the exact same complete far field. The cavity in section 4 is explicitly auxiliary.

## 2. Original-plane shifted derivatives and outgoing differentiation

For a real constant vector a, let P_a=a dot grad-ik(a dot d). The exact identity P_a p_d=0 is the only incident-field cancellation needed. Since P_a commutes with Delta+k^2,

    v_a=P_a U=P_a s

is a homogeneous Helmholtz field on its actual exterior. No field is evaluated through a solid, and no new physical incidence is asserted.

The inherited first-derivative far-field statement alone would not permit blind differentiation of a big-O term. A2 supplies the needed reason: use the fixed enclosing-sphere Green representation. Its evaluation and source points remain separated; differentiating the kernel twice gives, uniformly in theta,

    partial_j s = ik theta_j exp(ikr)f(theta)/r+O(r^-2),
    partial_l partial_j s = -k^2 theta_l theta_j exp(ikr)f(theta)/r+O(r^-2).

These imply

    v_a = exp(ikr) ik[a dot(theta-d)]f(theta)/r+O(r^-2),
    grad v_a = ik theta exp(ikr) ik[a dot(theta-d)]f(theta)/r+O(r^-2).

Thus the radiation assertion and outgoing flux limit are justified by the complete carrying representation, including the needed second differentiated kernel. This step passes the incoming-coefficient test: P_a removes the original plane exactly; it is not being applied to a smooth Herglotz surrogate and called outgoing.

## 3. Wall geometry, phase current and positivity

Let alpha=a dot n and beta=a dot d. On the complete physical wall, grad U=q n. In the signed-distance collar with n extended constantly along its normal lines,

    Hess U(n,n)=-Hq.

For every tangent vector t,

    t(q)=Hess U(t,n)+grad U dot D_t n=Hess U(t,n),

because D_t n is tangent and grad U is normal. Hence

    v_a=alpha q,
    partial_n v_a=a_T dot grad_Gamma q-H alpha q-ik beta q.

The sign of H is consistent with n pointing out of material: for a sphere H=2/a. No missing second-fundamental-form contraction remains.

The exterior integration region has inner outward normal -n. Therefore the imaginary Green identity is

    Im integral_(S_R) conjugate(v_a) partial_r v_a
      = Im integral_Gamma conjugate(v_a) partial_n v_a.

Substitution gives, with j=Im(conjugate(q)grad_Gamma q),

    Im(conjugate(v_a)partial_n v_a)
      = alpha(a dot j)-k alpha beta |q|^2.

The curvature term is real. The outgoing limit is k times the far-field squared norm of v_a, producing exactly the factor k^3 in A2 (5). Real polarization gives the stated symmetric matrix, with neither a missing factor of two nor a sign reversal.

Strict positive definiteness is also justified. The physical scattered far field cannot vanish identically: otherwise exterior uniqueness would make the nowhere-zero plane satisfy the whole sound-soft wall condition. A continuous nonzero f is nonzero on an open spherical patch. For a nonzero real a the function a dot(theta-d) cannot vanish on an open patch of S^2. Therefore the integral of its square times |f|^2 is strictly positive. No additional incidence or analyticity of the obstacle is needed.

Taking the trace uses n dot j=0 and |theta-d|^2=2(1-theta dot d), giving the exact stated sign and coefficient in (2). The two-sign local-trace test in section 2 is correct: extrema of x dot d on the compact material closure have outward normals +d and -d; continuity gives wall patches with both signs of d dot n. The physical q cannot vanish identically on such a patch, by the zero-extension Cauchy argument in the carrying foundations. Thus the density has both trace signs. The author does not infer pointwise positivity from an integrated positive matrix.

The preparatory resonant-density attack does not invalidate this proof. A2 defines q as the actual exterior normal derivative, rather than an arbitrary solution of a first-kind layer equation. A shift q -> q+c at resonance would fail that defining physical Cauchy condition and is not licensed here.

## 4. Original wall sources, stress signs and the hidden Gram matrix

For real components z^alpha,z^beta, independent differentiation of the stated stress tensor gives

    div T = [(Delta+k^2)z^alpha grad z^beta
              +(Delta+k^2)z^beta grad z^alpha]/2 = 0

in the actual fluid. At an original Dirichlet wall,

    T n = (g^alpha g^beta/2)n.

The zero-extension distribution has sign

    div(1_G T)=(g^alpha g^beta/2)n delta_Gamma.

This agrees with the independent half-space/source sign test; it is not the negative of that source. Pairing the difference with X therefore gives minus twice the volume contraction in A2 (8). No source on any original wall has been erased. Equal data imply equal fields only in the unbounded common exterior, and hence make the stress difference compact; no equality is assumed in any bounded common-fluid chamber.

For dilation, write h=grad z^alpha dot grad z^beta and m=z^alpha z^beta. In three dimensions trace T=-h/2+3k^2m/2. Subtracting the two exact original-domain Green identities at a common exterior sphere gives Delta integral(h)=k^2 Delta integral(m), because all outer Cauchy data agree and every inner Dirichlet trace is zero. Consequently

    integral trace(Delta T)=k^2 Delta G,

and the dilation traction difference is -2k^2 Delta G, exactly as stated. The subtraction is of pointwise differences with compact support; no divergent separate whole-space mass has been assigned a value.

The decomposition (11) has the correct signs: z_2 z_2^T on material 1/fluid 2, minus z_1 z_1^T on material 2/fluid 1, and z_2 z_2^T-z_1 z_1^T on each bounded common-fluid component. It retains both hidden fields. Countably many such components create no gap: they are disjoint open sets and the bounded fields on a containing ball give absolute integrability entrywise. No smoothness of their artificial interfaces is assumed.

**Minor cutoff wording.** The statement allows X to be defined on any neighborhood N of the compact union of the walls and support of Delta T. The proof says to multiply by a cutoff equal to one on a containing ball, which could extend beyond N. The exact formulation is to choose eta in C_c^infinity(N) equal to one near that compact union and extend eta X by zero outside N. Terms containing grad eta vanish on the support in question. This is an elementary domain clarification, not a false identity or a new physical assumption. It should be stated this way if the packet is selected for complete proof-service submission. I have not edited the author packet.

Translations and rotations now follow because DX is zero or skew while Delta T is symmetric. Taking the two diagonal component sums produces the total-force equality used with the matrix identity in (14). No full scattering operator is inferred from one input.

## 5. Complete auxiliary cavity countertest

For rho in (pi,3pi/2) solving tan(rho)=rho, j1(rho)=0 and cos(rho) is nonzero. The identity

    j1'(t)=j0(t)-2j1(t)/t

gives j1'(rho)=cos(rho). At the origin j1(t)=t/3+O(t^3), so V(x)=j1(k|x|)(x1+i x2)/|x| extends smoothly and has independent real and imaginary degree-one modes.

On the complete sphere r=R=rho/k, q_V=k cos(rho)(omega1+i omega2). Since integral_(S^2)(omega1^2+omega2^2)=8pi/3, the boundary dilation integral equals (8pi/3)k^2 R^3 cos(rho)^2. The radial primitive used in the author code differentiates exactly to t^2 j1(t)^2. Its lower endpoint vanishes, since j0(t)=1+O(t^2), j1(t)=t/3+O(t^3), j2(t)=t^2/15+O(t^4); its value at rho is rho^3 cos(rho)^2/2. This confirms the full norm and factor 2k^2 in section 4. Translation balance follows by oddness.

This test disproves deletion of a cavity dilation-mass term in the stated auxiliary setting. It does not exhibit the two original physical scattering fields, prove that an original hypothetical pair has this cavity, or resolve the original problem. A2 makes these limitations explicit.

## 6. First-order classification and its quantifiers

Substituting every plane exp(ik theta dot x) in the commutator (18) gives

    -2k^2 theta^T sym(DX) theta
      +ik(Delta X+2grad c) dot theta+Delta c=0.

The odd part in theta forces Delta X+2grad c=0. The even part makes sym(DX)=lambda I and Delta c=2k^2lambda, including for complex coefficients because the real sphere tests each complex component. Diverging the conformal-Killing equation in dimension three gives Delta X=-grad lambda. Diverging again gives 3Delta lambda=-Delta lambda. Hence Delta lambda=0, then Delta c=0, and k>0 forces lambda=0. Thus c is constant and the differentiated Killing equation gives Hess X=0. Connectedness makes X=b+Ax globally on O, with A skew. The converse and the fixed-plane restriction A d=0, c=-ik b dot d follow by direct substitution.

This correctly uses preservation of **every local fixed-k Helmholtz solution**. It says nothing against an operator tailored to one unknown field or pair, higher-order operators, nonlocal operators, or a differential operation that does not preserve the equation. It does not assert invariance of an unknown defect's Dirichlet eigenspace. These restrictions are essential, and the author's terminal discussion retains them.

An independent native theorem search for this precise classification returned off-target conformal-Killing and KdV results. None was imported. The classification is audited by the explicit algebra above, not a search snippet.

## 7. Known method, new packet content and evidence level

Quadratic Green fluxes, momentum/stress conservation and dilation identities are established methods. Martin2017 explicitly discusses the force calculation and the sensitivity of mixed incident/scattered far-field terms to subleading contributions. A2 avoids that specific truncation issue because v_a is purely outgoing. Martin's principal three-dimensional force discussion assumes axisymmetry, while its Appendix broadens the optical identity; A2 does not import the axisymmetric force formula as a general theorem.

The new content supplied for this project is an explicit original-plane matrix, its whole-wall localization obstruction, retained polarized hidden Gram accounting, and the bounded first-order repair classification. This review checks these formulas and their physical scope. It does not establish that none has appeared elsewhere, and “new” should mean new to this packet unless a separate priority search establishes more.

I reran the frozen exact_checks.py with the permitted installed interpreter. A2_EXACT_CHECKS_REPRO.log matches the archived exact output: the ODE and radial primitive identities pass, as do the 49 rational tensor instances. Those 49 instances are supplementary checks only; the all-variable tensor identities are justified by the symbolic reconstruction above. No physical scattering residual or numerical certificate is claimed. No installation, service change, model-session launch, formalization or independent-verifier call occurred.

## 8. First unsupported terminal line and recommendation

The exact first open implication is the one in author section 6:

    Equal complete exterior field plus the complete coupled wall tensors
      implies that signed hidden Gram/stress contributions cannot cancel
      unless D_1=D_2.

The scoped identities do not prove this implication. Local matrix positivity is unavailable by the author's own actual-physical countertest; complete dilation includes a signed unknown Gram matrix; universal first-order classification does not control a pair-specific nonlinear cancellation. Missing proof of this implication is not evidence that it is false.

Recommend retaining the scoped formulas as independently reviewed physical mathematics, subject to the lead's other reviews and any selected proof-service gate. Correct the small cutoff-domain wording if constructing a complete submission. Do not promote the original target or infer that these far-field-determined identities provide a new independent measurement. No substantive author-side repair was produced by this reviewer; the reconstruction confirms the existing assertions and flags the local wording point for the author/lead.
