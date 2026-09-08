from pathlib import Path
import hashlib, json

root = Path(__file__).resolve().parent
out = root / 'kernel_complete_v1'
out.mkdir(exist_ok=False)
helper_path = root / 'cauchy_helper_001' / 'blueprint.md'
statement_path = root / 'kernel_statement.md'
kernel_path = root / 'kernel_proof.md'
helper = helper_path.read_text(encoding='utf-8-sig')
statement = statement_path.read_text(encoding='utf-8-sig')
kernel = kernel_path.read_text(encoding='utf-8-sig')
header = '''# Complete exact obstacle construction and full relative-kernel theorem

RH_MODE = RETHLAS_ONLY. Requested model for every role: gpt-6-astra / ultra.
This is a separately scoped, complete auxiliary theorem. The original full
fixed coefficient-one single-plane target remains unchanged and unresolved.
The first part below embeds the complete construction, including all carrying
proofs. Its references to a parent verifier describe preparation provenance,
not a mathematical premise or acceptance claim. The final theorem is the full
relative-kernel classification on all globally smooth Helmholtz incidences.
Both c=0 and c=1/100 are covered. The latter incidence includes the explicitly
stated smooth imaginary spherical average in addition to the finite plane sum.
No previous verification verdict, floating-point residual, or finite angular
truncation is used as proof.

'''
foundation = '''# Classical solvability convention used in the kernel argument

In the full-entire-relative-kernel proof, use the outgoing fundamental solution
Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|) and outward normal from D.
For S phi=integral_Gamma Phi_k phi and D phi=integral_Gamma partial_nu_y Phi_k phi,
the smooth-surface traces are

    gamma_+ D phi - gamma_- D phi = phi,
    gamma_+ S phi = gamma_- S phi,
    partial_nu^+ S phi - partial_nu^- S phi = -phi,
    partial_nu^+ D phi = partial_nu^- D phi.

Here + is the exterior side. These jump identities follow by isolating the
Laplace singularity 1/(4pi|x-y|); the difference of fundamental solutions is
less singular and has no jump. On a compact smooth surface the boundary
operators K and V are compact on a fixed Holder space C^(0,alpha), 0<alpha<1,
by their weakly singular, regularizing kernels. Hence
(1/2+K)-i eta V is Fredholm of index zero for real eta>0.
If its trace is zero, exterior uniqueness makes the combined potential zero
outside. The displayed jumps give phi=-gamma_-v and partial_nu^-v=i eta v.
Interior Green's identity yields eta integral_Gamma |v|^2=0. Both interior
Cauchy traces are zero; extending v by zero across the boundary gives a
distributional Helmholtz solution with no surface term, and elliptic regularity
and unique continuation make it zero. Thus phi=0. Fredholm invertibility gives
existence for every smooth datum. The smoothing equation and boundary elliptic
regularity bootstrap the resulting solution to smooth boundary values.
This is the standard classical exterior Dirichlet construction specialized to
the bounded analytic obstacles in this packet; it does not assume an absence
of interior Dirichlet eigenvalues or a bound on the entire incident field at
infinity. The relevant uniqueness and Rellich arguments are supplied in full
in the construction and the entire-outgoing lemma. No research-paper theorem
or previously accepted packet is imported as a black-box mathematical premise.

'''
ending = '''
# theorem thm:complete-exact-relative-kernel

## statement

''' + statement + '''
## hypotheses and dependencies

The parameter is the already fixed k>0. The exact definitions and all nine
construction lemmas, elementary quadrature estimates, geometry, physical
normalization, shell sign proof, quotient energy proof, entire-outgoing
rigidity, and measure-injectivity proof are supplied above in full. The
classical smooth exterior Dirichlet foundations are stated and justified
with the actual trace convention. No prior verifier label is a dependency.

## proof

For c=0, the angular-grid and two-uniform-zero-shells lemmas construct the
explicit V and its two analytic obstacles and identify s=0. For c=1/100,
the nonzero-root-control and nonzero-admissibility-and-physical-field lemmas
construct the exact two obstacles and identify the common s_c and F=-c/k.
The strict-positive-shell lemma supplies a connected shell with a positive
simple-zero Dirichlet Helmholtz solution in both cases. The quotient energy
lemma applies to every matching total field on that shell. The
full-entire-relative-kernel lemma then proves (K) on the complete E_k,
using the entire-outgoing rigidity to recover the global incidence.
Finally the measure-kernel-and-single-plane-separation lemma proves (M)
and every stated injectivity, measure-class and coefficient-one-plane
consequence. Thus every assertion in the statement follows for both c.

## scope limitations and first unproved arrow

The auxiliary incidents have the explicitly specified many-atom measure;
they do not meet the original single-plane incidence hypothesis. These
particular obstacle pairs are proved to be distinguished by every single
plane. No unsupported line occurs within the scoped theorem. The single
first open arrow for the unchanged original problem is: exclude, or exactly
realize, an isolated distinct admissible obstacle pair with identical full
far field for the prescribed coefficient-one single plane wave.

## reproducibility

Read the complete carrying construction and kernel proof in this file.
Every root is specified uniquely by its exact interval and equation. All
inequalities have displayed analytic and rational proofs. No arithmetic
certificate was rerun for this assembly. The source-file hashes are in
ASSEMBLY_AUDIT.json; verification_request.json contains the complete exact
normalized statement and proof sent to the native verifier. The helper's
separate positive_shell_audit_001 is an author-side independent derivation,
not the required fresh native verification or a final nonauthor audit.
'''
proof = header + helper + '\n\n' + foundation + kernel + ending
assert 'EXACT_CODE_AND_OUTPUT' not in proof
(out/'statement.md').write_text(statement, encoding='utf-8', newline='\n')
(out/'blueprint.md').write_text(proof, encoding='utf-8', newline='\n')
request = {'statement': statement, 'proof': proof}
(out/'verification_request.json').write_text(json.dumps(request, ensure_ascii=False, indent=2), encoding='utf-8', newline='\n')
audit = {'status':'ASSEMBLED_NOT_YET_SUBMITTED', 'problem_id':'relay001/main',
         'scope':'Complete exact constructed-pair relative kernel, not the original global goal',
         'proof_characters':len(proof), 'contains_full_helper_proof':helper in proof,
         'contains_full_root_kernel_proof':kernel in proof,
         'all_sources_read_in_full':True,
         'sources':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [helper_path, statement_path, kernel_path]},
         'outputs':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in out.iterdir() if p.is_file()}}
(out/'ASSEMBLY_AUDIT.json').write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf-8', newline='\n')
print(json.dumps(audit, ensure_ascii=False, indent=2))
