# Selective complete-source comparison and actual research delta

This is a bounded comparison of the sources listed below, not a full-repository novelty audit. No existing result is inferred from a verdict. The independent initial hypotheses and stress derivations were saved before the selective c007 comparison. Their original bytes remain in INITIAL_HYPOTHESES.md, STRESS_IDENTITIES_WORKING.md, PROOF.md, and the byte-identical PROOF_INDEPENDENT_REDISCOVERY_V1.md.

## 1. Complete old texts compared

The following c007 files were read in full; exact byte hashes are in SOURCE_BINDING.json:

1. verification/N_scale_identity_v1/statement.md and proof.md.
2. verification/N_physical_variations_v1/statement.md and proof.md, including all complete embedded frequency, stress, rough-region, incident-jet, all-pair dilation, and finite-matching-event arguments.
3. research/native/stress_helper/CURVED_CIRCULATING_FORCE_COUNTERTEST_v1.md.

The earlier narrower comparison had also read complete c002 M6_optical_green_v1 and M7_green_realization_v1 proofs, and only the complete physical-cup block, lines 213–345, in c006 N_bridge_tests_v2/proof.md. That earlier set missed the decisive c007 texts. The c006 packet is not described as read in full here. No claim is made that every earlier repository result or published source has been searched.

The old c007 curved diagnostic cites Martin (2019) as motivation but derives all used tensor identities internally. No external Martin theorem is used here. A separate attempted primary Martin PDF retrieval during the earlier exploration timed out and is not counted as a full source read.

## 2. Results that must be labeled rediscovery

The following content of the independent initial draft is already carried by the compared c007 proofs, or is an immediate integrated form of their displayed stress:

- The exact coefficient-one plane force, including its sign convention and incident/scattered interference:
  integral |q|^2 nu=2k^2 integral(omega-d)|F|^2.
- The nonconjugated vector identity:
  integral q^2 nu=-8pi i k d F(-d).
- Compactly supported zero-extended stress difference for a hypothetical same-data pair, its force equality, relative virial identity, and the compatibility of positive nested shell mass with a positive outer-minus-inner dilation moment.
- Fixed-shape analytic frequency dependence, the conjugated relative-intensity pairing, and common scaling. The later complete N_physical_variations proof actually proves nonzero first frequency derivative for EVERY distinct matching pair, without nesting or nonzero signed mass.
- The small-real-amplitude auxiliary field y_1 Psi+E j_2 t Psi, its exact entire finite-degree Herglotz incident part and common outgoing part, whole curved zero graphs near two y_1 zeros, its nonzero pressure force 8pi E a/15, and the original-plane force mismatch E a=-5d in the small-amplitude range.

The two normalizations j_1-only zero spheres and the positive nested gradient matrix in the independent draft are not used to justify resubmitting the already-covered physical stress package. The original-class uniqueness problem is not closed by any of these identities.

The independent draft also contains the elementary constant-positive-semidefinite multiplier observation: for every nonzero real symmetric A>=0, the physical T:A is negative on some open exterior patch; if d^T A d>0 it is positive near infinity. Its proof chooses a boundary support normal in a least-eigenvalue direction and uses nonzero Cauchy data on a subpatch. This observation attacks a proposed pointwise stress sign, but supplies no pair-exclusion mechanism. It is retained only in the author-side draft, without a novelty claim or a new verification request.

## 3. The actual new parameter-range test

The old curved diagnostic explicitly restricts |E| to a sufficiently small interval, and may take that interval inside (-1,1). Its conclusion that E a=-5d cannot hold is correct on that range.

After the complete old comparison, the parent proposed testing E=5 on higher radial branches. PROOF_v2.md supplies the full result:

    y_1'j_2-y_1j_2'
       =2/r^3+sin(2r)/r^4+3cos(2r)/r^5
                        -3sin(2r)/(2r^6)
       >=9/(16r^3)>0                    (r>=2).

Every high consecutive j_2-zero interval therefore gives a real-analytic inverse of y_1/j_2 onto the whole real line. This is an exact global real-amplitude argument, not an unverified extrapolation of the old local implicit-function theorem. It realizes E=5 on infinitely many strictly ordered whole zero graphs.

With a=-d, the model then satisfies the FULL vector and constants in BOTH displayed plane-wave translation moments. The old small-amplitude rejection no longer rejects these two identities. This is the new candidate's precise delta; the old field, Herglotz decomposition and force are proved again in full as load-bearing calculations, not advertised as new discoveries.

The example still violates the scalar optical theorem because F(d)=0 while its squared far-field norm is 8pi/(3k^2)>0. Thus the model only refutes sufficiency of the two translation moments. It does not refute sufficiency of the original plane illumination or of the moments plus the scalar optical theorem.

## 4. The bounded phase-sensitive follow-up

DUAL_MOMENT_FREQUENCY_TEST.md retains a separate exact derivation:

    4pi A(-d)=2k integral[(W_1)^2-(W_2)^2].

For a proper nested hypothetical original pair, combining this with the retained conjugated pairing gives

    |4pi A(-d)| < 2k integral|W_1-W_2|^2=L_F(A).

Its strictness uses the physical coefficient-one plane wave to exclude a globally fixed phase. This is a necessary constraint on the unmeasured frequency derivative A, not a contradiction at the one measured frequency. The precise unsupported step would be to infer equality of frequency derivatives from equality at that frequency. The note is author-side supporting research and is excluded from the new M68 statement.

## 5. Submission and evidence boundary

Only STATEMENT.md and PROOF_v2.md are the proposed new complete mathematical statement and proof. They are self-contained; the older force calculation is included as an explicit proof, not as a previous verification outcome. The old source hashes establish provenance and the limited comparison, not new verification.

All original draft bytes are retained. The pre-freeze wording change from “numerical plane-wave” to “exact plane-wave” is preserved in the two PREWORDING files. No mathematical assertion changed in that edit.

No native verifier, numerical root finder, numerical force check, Git, publication action, installation, or B activity was performed by this author. A nonmutating PowerShell hash-list command initially had a parser error at a foreach pipeline; a corrected command succeeded. That was an integrity-command syntax issue, not a mathematical failure or failed certificate.
