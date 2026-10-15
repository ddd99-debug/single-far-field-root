# C141 exact dependency boundary

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
All files read are in this workspace. The measured 26 historical source
bindings match the supplied bytes, SHA-256 and Git-blob SHA-1; C048 request 1
matches its complete supplied statement and proof. See SOURCE_CHECK.json and
check_sources.ps1. This is local byte identity with supplied remote declarations,
not a fresh remote GitHub authentication by this author.

## D1. Fixed smooth-obstacle outgoing foundation

Source: C048_P.md, the complete Appendix F, read in full.
Repository: ddd99-debug/single-far-field-root.
Fixed commit: 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848.
Path:
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/P.md
SHA-256: 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd.

Complete used statement: for a fixed bounded smooth sound-soft obstacle with
connected exterior, an enclosing sphere S_R and real k>0, the exact outgoing
spherical DtN with multipliers k h_l'(kR)/h_l(kR) is bounded
H^(1/2)(S_R)->H^(-1/2)(S_R). The sesquilinear form
integral(grad u.grad conjugate(v)-k^2u conjugate(v)) minus the outer DtN pairing,
on H1 functions with zero whole inner trace, is a bounded isomorphism onto
the dual. It gives unique outgoing Dirichlet solutions, smooth one-sided
boundary traces for smooth data, O(1/r) outgoing fields and the Rellich
implication: zero complete complex far field gives zero throughout the
connected exterior. This holds for every real k>0, including interior
Dirichlet resonances. It asserts no uniform inverse over varying obstacles.

The source proves explicit outgoing polynomial formulas and nonzero real
denominators by the Wronskian, then a coercive zero-frequency form, compact
perturbation, Fredholm index zero, positive imaginary flux and continuation.
The stale alternative amplitude pointer is not used; the complete Wronskian
argument is. Parameter analyticity is not used. C141 PROOF §4 defines its
fixed norm and inverse constants, proves the full-m lift with the extra
m^2/P term, and performs the exact Green pairing. Therefore no target
continuation norm is hidden in this dependency.

## D2. Full angular compact-form construction and coordinate formulas

Source: the same exact C048_P.md §§1–2, read together with the complete file.
Complete used statement: on the full sphere the closed form
integral(|grad Y|^2+q^2 eta^2|Y|^2), domain H1, defines a nonnegative
selfadjoint operator with compact shifted inverse and a complete smooth
orthonormal eigenbasis. It commutes with axial rotations, so one may choose
every eigenfunction in an integer m-sector. Restricting to a sector has
unperturbed orthonormal degrees l>=|m| and eigenvalues l(l+1); bounded
potential 0<=q^2eta^2<=q^2 and min-max yield (2.1) in the new proof.
All multiplicities and both signs of m are retained. The source reconstructs
compactness from spherical-harmonic tails. It does not supply C141's new
joint leakage, complex angular growth or actual factorial coefficients.

The exact prolate metric and separation identity used are (1.2)–(1.3) in
PROOF, with Lambda=lambda_DLMF+q^2. Their full m^2/P contribution is retained.
The product coordinates include both real axes; longitude is only a chart.

## D3. Compact-segment analytic-curve rigidity

Source: C140_PROOF.md Lemmas 5.1 and 5.2, with its complete §§1–7,
DEPENDENCIES.md, DOMAIN_AND_ENDS.md, ACCEPTANCE.json and actual response read.
The actual proof is candidate_001, fixed commit
c7189317c2cfe897a3077d80c41489dd2d02114f, path
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_140/activations/20261015T110126Z/publication/archives/candidate_001/files/math/PROOF.md
SHA-256: 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0.
Git blob: 63b61419cf50294e8452f50db88319f1751b18ed.

Complete used statement: if C is a closed connected pure one-dimensional
analytic subset of C_mu x (C_z\[-1,1]), |z| is bounded over every bounded
mu disk, and |Im(q(mu-1)z)|<=L(1+|mu|) for q>0 and L>=q r0 with r0>=4,
then any point with real z>1 forces z constant on C. No proper projection,
finite global branching, radial graph, field trace on the cut or endpoint
removability is assumed. The companion comparison takes the compact closure
over a bounded disk; all added radial values lie in [-1,1] and retain their
nonzero coordinate costs. C141 PROOF Lemma 6.1 states and audits this entire
interface, including the tanh comparison and floored subharmonic envelope.

C141 pays these hypotheses anew from the complete all-m field and the
retained h(z) phase, separately on each complex ruling, with line-dependent
constants. The C140 m=0 angular/radial bounds and its final axial T_pro are
not being used as all-order or arbitrary-direction theorems.

C140's actual acceptance and response are distinct records at
fd8d23eb97c6070b1a60b23fe233238d9f388389 under the same activation's
publication/archives/final_001/files/math/ACCEPTANCE.json and
review_001/ACTUAL_RESPONSE.json. Their SHA-256 values are respectively
a909f5c8916e1668cf025064e931269a1322f4086118241d7480b8080e042e3b and
99322709707508302b5bc0b92d224028d0ddb11a25d5daacce50433c0f633d06.
The actual response is correct with empty critical_errors and gaps for the
axial scope only. The receipt commit c4833fd514b5d40435431caa0e02a44278c9c39e
is navigation, not a guessed replacement proof binding.

## D4. Local analytic sets and physical wall arguments

Source: C139_PROOF.md §§2.2–2.5 and §§3–6, only to the extent used here;
its complete DEPENDENCIES and actual response/acceptance were read.
Fixed commit: 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848.
Path:
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/final_001/files/math/PROOF.md
SHA-256: 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.

Complete used analytic-set statement: a proper common zero set of finitely
many holomorphic functions on a complex surface has a closed pure
one-dimensional part and isolated points. Its connected curve components
are closed analytic sets, locally represented by finitely many nonconstant
holomorphic parametrizations after finite power substitutions. This follows
from the local root polynomial, removal of repeated factors, finite local
monodromy and bounded root removability. It makes no global sheet or proper
projection claim. The one-variable harmonic comparison criterion and bounded-
above subharmonic Liouville fact are used on the mu plane only.

Complete used physical facts: zero Dirichlet and Neumann traces on an open
smooth one-sided wall patch allow distributional zero extension; interior
elliptic regularity and analytic continuation force the actual field to be
zero, contradicting its incident-plus-outgoing behavior. Thus actual nonzero
Neumann points are dense. A regular real analytic zero hypersurface containing
a smooth same-dimensional wall equals it locally by graph uniqueness.
Compact smooth full boundary inclusion in a connected reference surface is
open and closed by the inverse function theorem. C141 reconstructs the
segment-removal connectivity and the required TWO-parameter complexification
and two-ruling argument; C139's axial meridian reduction is not applied to
the nonaxial field.

The bound actual C139 response has SHA-256
0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f.
Its correct verdict covers B_all. No C139 sphere response estimate, C138
common-sphere law, missing C059 file, or sphere formula carries a new
spheroidal estimate in this proof.

## D5. Reconstructed arbitrary-d confocal exclusion

C048_S.md(A) is an AXIAL statement and is not imported with widened
quantifiers. C141 PROOF Lemma 8.1 reconstructs from C048_P.md §§3–4 the
complete angular energy identity with two entire confocal zero walls,
all-order exact elimination above Lambda>q^2 b_max^2, finite radial
continuation, integrable-potential O(1/z) bounds for every remaining radial
solution, and contradiction in the actual smaller-spheroid exterior with
the SAME exp(ikd.x). None of those reconstructed steps aligns d with b.

The supplied C048 request 1 statement/proof matches C048_S.md/C048_P.md
character-for-character. Its actual response 1 is correct with no critical
errors or gaps, only for its stated (A)–(C). Its SHA-256 is
6d843df31e8b7892c9d4dd23b85fa409cedbd5258318c8c9e113953a8ce763b8.
The recorded E9/E10 pointer correction and unused stale amplitude pointer
remain unchanged. C048 shield request 2 variants are not dependencies.
C136 was not read or used.

## New self-contained formulas and public consistency sources

PROOF §§2–5 derive the all-order estimates and outgoing series. The exact
associated-Legendre recurrence, spherical outgoing finite polynomial, and
their factorial weight ratios give (3.4)–(3.9) for every index. The polynomial
degree depending on fixed m is used only to prove each mode holomorphic on
a common exterior; uniform normalized bounds come from the fixed physical
inverse, compact-circle propagation and maximum principle. The odd-order
factor is fixed at infinity and outgoing-only monodromy is proved around
the generator of Omega. No formal radial asymptotic is a premise.

Public formula checks read during this run:
[NIST DLMF §30.11](https://dlmf.nist.gov/30.11), equation 30.11.3, has the
factor (1-z^-2)^(m/2) in its radial spherical-function expansion, with the
outgoing case stated for |z|>1. [NIST DLMF §30.13](https://dlmf.nist.gov/30.13)
checks the separation convention. These are consistency checks only;
their fixed-index asymptotics do not imply the joint estimate. Identifiers:
paper_id=DLMF30.11/DLMF30.13, theorem_id=not applicable (formula checks),
arXiv_id=not applicable. No external research-paper theorem is imported.

Other foundations are used with their usual exact hypotheses: compact
selfadjoint spectral theory and min-max for the specified forms; bounded
compressed resolvents; polynomial spherical harmonics; analytic ODE
continuation, uniqueness and homotopy invariance on nonsingular domains;
Gronwall; holomorphic identity/maximum principles and Cauchy estimates;
real/complex implicit function theorems; constant-coefficient elliptic
regularity, harmonic-lift analyticity and continuation on connected domains.
Every application domain is recorded in PROOF and DOMAIN_AND_ENDS.

## Unaccepted inputs and first open arrow

MATH_NOTE and all four coordinator research/diagnostic notes were actually
read and independently checked. Their contribution is recorded in
SOURCE_COUNTERCHECKS.md, and their measured identities in SOURCE_CHECK.json.
They are AUTHOR_RESEARCH, not accepted premises. The 144 finite squared-
recurrence checks are not used as an all-index proof or as an independent
review. The recurrence signs, endpoint constant and all-m estimates are
proved in the new manuscript.

Native memory initialization and theorem search were actually refused; no
successful initialization or search result is fabricated. They were not
retried. Ordinary workspace persistence was expressly authorized by the
human. No new verifier/Horizon request or role was dispatched by this author.

The author identifies no mathematical gap in the assembled full candidate.
The single open validation arrow is the exact frozen T_pro_all packet and
carrying sources -> coordinator-owned independent native review. Until its
actual return binds those bytes, the terminal handoff verdict is CHECKPOINT.
