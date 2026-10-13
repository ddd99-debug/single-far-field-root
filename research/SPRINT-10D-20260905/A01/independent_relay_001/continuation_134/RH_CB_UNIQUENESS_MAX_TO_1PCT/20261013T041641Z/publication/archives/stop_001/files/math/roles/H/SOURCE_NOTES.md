# Exact primary-source audit and proof boundary

Two substantive sources only. Full downloaded PDF bytes, extracted full text,
request records and necessary rendered pages are in LOCAL_ONLY. They are not
authorized for publication by this role. No abstract/title is a proof premise.

## I2012: positive-supersolution restriction

Masaru Ikehata, Inverse Problems 28 (2012), 035007,
DOI 10.1088/0266-5611/28/3/035007, arXiv:1912.05139v1.
URL: https://arxiv.org/pdf/1912.05139
paper_id=I2012; theorem_id=Theorem 1.2 and Lemma 2.1.

Complete statement in fresh notation: in dimension 2 or 3, consider bounded
C^2 sound-soft obstacles with connected exterior, whose closures lie in a
fixed connected open set O. If a real v in C^2(O) is positive throughout O
and satisfies Delta v+k0^2 v<=0 for some k0>0, then for fixed 0<k<=k0 and
fixed incident direction the complete complex far field of the unit plane
wave determines the obstacle within that class. O need not be bounded.
Lemma 2.1 says a Helmholtz solution continuous on the closure of a bounded
connected U with cl(U) subset O and zero boundary values must vanish when
0<k<=k0. This closure condition was checked visually on the source, not
inferred from OCR, which loses overbars.

Read: complete seven-page body; in particular Theorem 1.2 (p.3), Proposition
2.1/Lemma 2.1 and full proof (p.5), energy alternative (p.6), and Appendix
proof of Proposition 1.1 (pp.6-7). The proof divides u by v and applies the
maximum principle. PROOF_001 independently gives the energy version for
our smooth shell, retaining the strictly positive lower bound on its closure.
Its FF1 coefficient is J-U001's FF4 coefficient divided by 4pi, so equality
of data is unaffected. No estimate is transferred without that conversion.

The full general discrepancy-cell reduction quoted in the source is not
re-proved or used here; strict nesting directly gives the smooth shell.
This is the exact applicability boundary. It is not a new general-N theorem.
The source also identifies the earlier conjugate-independence multiplicity
argument; FIRST_PROPOSITION is not claimed as novel. Gintides's paper itself
was not downloaded or used as an additional proof dependency.

## AG2020: full-operator monotonicity and its actual proof

Annalena Albicker and Roland Griesmaier, Inverse Problems 36 (2020), 085014,
DOI 10.1088/1361-6420/ab98a3. No arXiv id relied on.
paper_id=AG2020; theorem_id=Theorem 5.3; proof input=Theorem 4.1.
URL: https://ianm.math.kit.edu/downloads/rg-ip/griesmaier/monotonicityhelmholtzobstacle.pdf

Precise source statement: in dimension 2 or 3, let B,D be bounded open
Lipschitz sets, with connected exterior of the sound-soft D. With H_B the
boundary Herglotz map and F_D the whole far-field operator, cl(B) subset D
implies Re F_D <=_fin -H_B^*H_B; B not subset D implies failure of that
inequality. Here A<=_fin C means C-A has only finitely many negative
eigenvalues, equivalently its quadratic form is nonnegative on the
orthogonal complement of some finite-dimensional L^2 space. No assertion
for the remaining contact-only configuration is supplied by those clauses.
The closure distinction was read on the rendered p.13.

Source definitions read: sections 2-3, pp.3-7, including FF4 C_3=1/(4pi),
the unitary scattering operator, exterior Dirichlet data-to-far-field map G,
boundary single-layer S, and the Herglotz/adjoint relations. Source proof read:
Theorem 4.1 with Lemmas 4.2-4.3, pp.7-9, and all of Theorem 5.3, pp.13-14;
finite-order definition and Lemma 5.2, p.12. Unused mixed/Neumann and numerical
parts are preserved in the full body but are not counted as proof dependencies.

### Independent reconstruction for the exact strict-separation use

To avoid ambiguous dual-adjoint compositions, fix X_D=H^-1/2(partial D) with
a Hilbert norm and use explicit Riesz maps when moving between it and its
dual. Let H_B^0:L^2(S2)->L^2(partial B) be the boundary Herglotz map and
T_B=(H_B^0)^*H_B^0 using Hilbert adjoints. This is an explicitly typed
L^2-boundary version of the probing operator, not an assertion that different
Sobolev choices of Riesz map are identical. The following reconstruction is
only needed when cl(B) is strictly inside D, or B is a disjoint ball outside D.

Let G:H^1/2(partial D)->L^2(S2) map Dirichlet boundary data to the unique
radiating field's far field; let G^dagger:L^2->X_D be its dual adjoint.
The single-layer far-field formula gives H_D^dagger=G S_D: both sides equal
integral exp(-ik omega.y)q(y) ds(y). The scattered boundary data are -H_D g,
so F_D=-G H_D=-G S_D^* G^dagger, without inverting S_D at a resonance.

The real part of S_D is coercive up to a compact form on X_D. To see the
coercive part, use the Yukawa kernel exp(-|x-y|)/(4pi|x-y|). For the surface
distribution Q=q delta_partialD its quadratic form is
integral |Qhat(xi)|^2/(1+|xi|^2) dxi (with a fixed positive Fourier constant).
The trace theorem and a bounded right inverse identify this H^-1(R3) norm
with the H^-1/2 boundary norm. The Helmholtz-minus-Yukawa kernel cancels the
leading singularity and gives a compact boundary map. This last mapping
fact is standard smooth-surface layer regularity, also explicitly isolated
as Theorem 3.2(d,e) by the source; no inversion at an interior eigenvalue is
used. These are the remaining standard functional-analysis dependencies.

For cl(B) subset D, propagate the outgoing solution from partial B to partial
D. The positive separation makes this trace map compact. Factoring H_B^0
through G^dagger then gives

    <(Re F_D+T_B)g,g>
        <= -c ||G^dagger g||_X^2 + <C G^dagger g,G^dagger g>_X,

with compact self-adjoint C. Take E to be the finite-dimensional spectral
space of C with eigenvalues >c. The correct exceptional input space is

    V=(G^dagger)^* E

using Hilbert adjoints at this step. For g perpendicular to V, G^dagger g is
perpendicular to E, hence the displayed form is nonpositive. This states
the orthogonality pullback explicitly. The printed proof describes a space
using preimages of eigenvectors; that wording alone does not justify the
required orthogonality. We use the explicit pullback above, not that inference.
Nor is the compact operator -Re F coercive on all L^2: coercivity is on the
boundary factor before the compact exterior map.

For a ball B disjoint from cl(D), choose a proper open boundary patch Gamma
with connected complement of Gamma union cl(D). The ranges of its layer
far-field map H_Gamma^* and G have zero intersection. A common far field
would give two outgoing solutions agreeing off these supports by Rellich;
gluing each across the other's support produces an entire outgoing solution,
hence zero. The patch layer map has infinite-dimensional range: zero far
field implies zero field off the patch and zero density by the jump relation.
This reasoning needs no nonresonance in either actual obstacle.

For any finite-dimensional V in L^2, range H_Gamma^* cannot be contained in
range G+V. Otherwise its quotient modulo range G would be finite-dimensional,
contradicting its zero intersection and infinite dimension. The elementary
adjoint range/norm lemma (Douglas factorization) then gives densities with
H_Gamma norm arbitrarily large while G^dagger and projection onto V tend
to zero; rescale and subtract that projection. This supplies psi_n in V^perp
with ||H_B^0 psi_n||->infinity and ||G^dagger psi_n||->0. The factorization
bounds |<Re F_D psi_n,psi_n>| by C||G^dagger psi_n||^2; hence
Re F_D+T_B cannot be nonpositive on any such finite-codimensional space.

For J-U001 choose cl(B) inside the strict shell. The inclusion reconstruction
applies to D2 and the disjoint-ball reconstruction to D1. Thus the *complete*
operators differ. The actual single-plane hypothesis asserts only equality
on delta_d, and provides none of the freely selected psi_n data needed in
the contradiction. See PROOF_001 sections 3-6 and RECIPROCAL_COUNTERTEST_002.

## What was not found or imported

Neither of these full texts proves regularity of all generalized incoming
profiles at relative eigenvalue 1 for a genuine nested double-zero pair.
No general scattering-phase/domain-deformation monotonicity theorem is
imported. A proposed positive phase generator is tested algebraically in
RECIPROCAL_COUNTERTEST_002, where it still fails to exclude delta profiles.
The unproved physical boundary-realization implication is kept open.

Search hits about polygonal geometry, penetrable media and other models were
not used as theorems. Sleeman's 2009 landing page was inspected only for
navigation; no statement from its abstract was used. No physical
counterexample search or private query text was sent to public services.
