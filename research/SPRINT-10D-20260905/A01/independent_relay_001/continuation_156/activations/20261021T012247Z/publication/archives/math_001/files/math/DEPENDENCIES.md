# C156 frozen dependency boundary

No historical acceptance label is a mathematical premise. New claims
have not undergone independent verification. All paths below are inside
the current generation workspace.

## D1. Original experiment and complete physical foundation

Source body: data/c156.refs/c152_proof.md, complete proof read, including
FIXED_PHYSICAL_FOUNDATION and all embedded carrying material. The
corresponding complete foundation is also inside the fully read repaired
data/c156.refs/c155_proof.md.

Exact statements used: for a bounded smooth obstacle with connected
exterior, at every real k>0, the Dirichlet scattering problem with a
smooth incident Helmholtz solution has a unique radiating solution.
Zero outgoing far field implies zero exterior solution. The outgoing
single layer for (Delta+k^2)Phi=-delta has continuous value and
same-obstacle-normal jump

    partial_nu^+ S q - partial_nu^- S q = -q.

Smooth densities have smooth one-sided traces. A homogeneous Helmholtz
solution with both zero Cauchy traces on a smooth boundary patch is zero
on its connected domain, by weak zero extension, interior elliptic
regularity/analyticity, and unique continuation. An entire outgoing
homogeneous field is zero.

The carrying body reconstructs the combined-field existence argument,
interior impedance injectivity, full-mode outgoing uniqueness and trace
mapping. PHYSICAL_EQUIVALENCE.md checks the original quartic's smoothness,
strict convexity, connectedness, signs, distributional source identities
and converse. The followthrough uses only these real physical facts,
not a newly assumed complex continuation theorem.

## D2. Full eigenspace and full-mode harmonic formulas

Source bodies: the same complete C152/C155 proofs. The bounded smooth
shell Dirichlet Laplacian is real self-adjoint with compact resolvent;
its exact eigenspace at k^2 is finite-dimensional and has a complete
real orthonormal basis. No selected symmetry subspace substitutes for it.

Complete used spherical formulas:

    Phi_k(x-y)=ik sum_(n,m) j_n(k|x|) h_n^(1)(k|y|)
                    Y_nm(xhat) conjugate(Y_nm(yhat)), |x|<|y|;
    j_n (h_n^(1))' - j_n' h_n^(1) = i/t^2;
    sum_m |Y_nm(theta)|^2=(2n+1)/(4pi);
    exp(ik d.x)=4pi sum_(n,m) i^n j_n(k|x|)
                    Y_nm(xhat) conjugate(Y_nm(d)).

They are used only on strictly separated radii where convergence is
paid. The exact j_n power series and normalized Hankel polynomial are
written and bounded in FT.7. The latter bound retains the outgoing
phase. The spherical integral proving Im C is derived directly in
FT.2. No boundary Taylor integration on a nonspherical wall is inferred
from real analyticity.

Primary formula source: NIST Digital Library of Mathematical Functions,
sections 10.47, 10.49, 10.50, 10.53, 10.60 and 14.30;
paper_id=NIST_DLMF; theorem_ids=the displayed standard formulas;
arXiv_id=NONE. The relevant primary pages were consulted. These
formulas are also carried in the supplied complete proofs.

## D3. C152 screens, retained with their original quantifiers

For an original physical collision, the complete complexified shell
eigenspace must contain the doubled full physical orbit representation
2 C[Gd], with G the signed-coordinate-permutation group. Every
stabilizer, irreducible sector and multiplicity remains in this
necessary condition. It is not a new C156 theorem or a list of events.

The carried collision energy inequality is

    k^2 Rmax^2 > pi^2/(1-rho)^2 + 6.

This is a constraint on collision-forced data; it is not asserted for
arbitrary shell eigenfields. The full C152 proof, not only the orbit
statement or an acceptance label, was read for these uses.

## D4. Repaired C155 exact statement and limited scope

Source body: data/c156.refs/c155_proof.md, all 2311 lines, including
the embedded older proofs and the corrected normalization/conjugation.
The display affected by initial output truncation was separately read.
The exact statement and dependencies are copied without paraphrase into
CARRYING_PROOFS.md before the complete source bodies.

The original definitions are:

    r_*^2=(sqrt(5)-1)/2, Rmax^2=(sqrt(21)-3)/2,
    q^2=(sqrt(3)-1)/2, G(s)=2s^3-15s^2+24s+1,
    s_* the unique root >3 with 5<s_*<129/25,
    c_*=[sqrt(s_*)(s_*-3)]^(-1/2), rc=sqrt(2)c_*,
    sigma=1/20,
    D0=[7/3-(8/5)(cosh(1/5)-1)]^(1/2),
    Rb=[2/(1+D0)]^(1/2), b0=Rb exp(-1/20),
    rho_new=(147/125)rc,
    k_new=Rmax^-1 sqrt(pi^2/(1-rho_new)^2+6).

For the original actual density gamma=partial_nu U_D, the complete
regular moment vector satisfies

    ||M_l|| <= C(rho,k,d) sqrt(2l+1) (rho b0)^l

for every l, with all m. The physical exclusion is valid when
rho b0<rc, in particular on the conservative closed interval
0<rho<=rho_new, and the stated all-ratio frequency corollary is
0<k<=k_new. The stronger ratio endpoint remains OPEN.
No constant is optimized in C156.

The explicit complete dual construction and strict full-space physical
pairing in C155 are confined to the stated exclusion ranges; they are
not inherited on the remaining region. The full exact statement
preserves their assumptions and quantitative dependence.

The original wrong verdict, repair, patch, actual subsequent return,
report and acceptance mapping were read as provenance. The repaired
bilinear identity is integral gamma e = <gamma,conjugate(e)> for an
inner product linear in its first argument. The old followthrough and
resonance notes were read with their conjugation error identified;
their diagnostic claims inherit no later acceptance.

C155's historical record labels its repaired scoped proof
RETHLAS_VERIFIED_NONFORMAL. This describes that fixed historical
version only. It does not verify any C156 calculation or statement.

## D5. New self-contained author derivations

PHYSICAL_EQUIVALENCE.md proves the exact interface and injectivity.
BLOCK_AND_FORCING.md fixes every negative-Hankel row, both phases,
the full coefficient candidate and the off-eigenvalue volume term.
DEFECT_CONSTRUCTION.md preserves Rellich and polynomial-wall failures.
FOLLOWTHROUGH_RADIATION_DUAL.md derives the new finite-matrix
kernel/range limitation, correlated-wall identities, same-candidate
radiation quantity, exact sphere calibration and restricted tail.
Their substantive conclusions and limits are enumerated in STATEMENT.md.

The range proof uses finite-dimensional linear algebra after the
physical Rellich argument. It does not use a free density, a hidden
positivity assumption, an event list or a complex-J entry.

## D6. Not carrying and not claimed

C153 qualitative finite collision sets are not enumerated, are not an
event list, and are not used as a carrying theorem in this packet.
Its complete proof was not reread. No effective first event is asserted.

Targeted theorem searches returned no new applicable paper theorem
used in the proof. No external paper from those searches is imported,
and no new theorem is inferred from a title or abstract.
Existing C155 paper dependencies are carried through its complete
provided proof and exact dependency text, not silently strengthened.

No native verifier, Horizon or Lean ran. No floating scattering,
optimization or numerical certificate is used. The exact finite algebra
log verifies only the polynomial and calibration constants it names.

## D7. Byte provenance and complete bodies

The fixed task commit supplied by the coordinator is
ec2f68bec5f6a77d96a4e3149f8b3e8c0b0476bd.
FIXED_SOURCE_MAP.json binds all 53 supplied source objects.
INPUT_HASH_AUDIT.json records their local byte-length and SHA-256
comparisons, all matching. A byte match is not a proof acceptance.
Original source commit/path identities are retained in that map.

CARRYING_PROOFS.md embeds the exact C155 statement, dependencies,
repaired complete proof, and complete C152 proof. Frozen source bytes
are not edited. The assembly script records hashes for each embedded
body and checks that the original problem body is embedded verbatim
in the final target section of blueprint.md.
