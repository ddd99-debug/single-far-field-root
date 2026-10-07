from pathlib import Path
import hashlib, json, sys

BASE=Path(__file__).resolve().parent
RUN=BASE.name
ordered=json.loads((BASE/'STATEMENT_CHECKS_ORDERED.json').read_text(encoding='utf-8'))['checks']
comparison=json.loads((BASE/'linear_audit/comparison.json').read_text(encoding='utf-8'))

def write(name,text):
    (BASE/name).write_text(text.rstrip()+'\n',encoding='utf-8')

if '--manifest' not in sys.argv:
    report='''# Verification of complete scoped candidate M94

Terminal verdict: **PROVED**, restricted to the submitted exact scoped claims.
Verification JSON verdict: **correct**.

Run: `20260910T114756Z_14f6466eda6f`.
RH_MODE=AUDIT_RH. Allowed visibility: the complete current user packet, the two explicitly supplied accompanying certificate artifact paths, public primary literature, and fresh verifier work. Requested mathematical configuration: gpt-6-astra / ultra; effective backend identity UNVERIFIED. No new Lean or formalization claim is made.

## Statement and hypotheses

This audit covers every supplied exact statement and proof section: the first physical mismatch and auxiliary-shell package; the sharper T1/T2 volume theorem; the full all-degree linear existence and uniqueness theorem; all nonlinear reductions and the explicitly changed-illumination scalar repair; and the independent second-order conditional probe.

The original physical hypotheses retain fixed k>0, unit direction d, coefficient-one plane incidence, the same full complex far-field normalization, bounded smooth one-sided obstacles, and connected individual exteriors. Obstacle and boundary connectedness are not assumed. The filled mismatch is the specified component of G_j minus closure(E), including any filled common-exterior cavity. T1 allows any nonempty bounded open Q and assumes two independent real weak H1_0(Q) eigenfunctions at k^2. Deformation implications retain their differentiability, smooth trace, real height, auxiliary incident path, and outgoing-field hypotheses. No auxiliary incident field is identified with the original plane wave.

## Evidence and dependency checks

Thirty-eight ordered statement/subproof records and four source-scope records contain no critical error or gap. The order below follows the supplied proof; parallel helper logs preserve their actual append chronology. The root independently reconstructed the dependencies and assessed the exact assertions rather than accepting a helper verdict as evidence.

The unchanged `certify_linear.py` was copied to `linear_audit/results/relay001/continuation_016_all_mode/`, with the matching `linear_audit/logs/relay001/continuation_016_all_mode/` output hierarchy. It ran using only the permitted installed interpreter and returned exit code 0. The new 125,293-byte JSON is byte-identical to the supplied author artifact, including interpreter metadata. Certificate SHA-256: `e96c7d1184a31b4c7c5fe6018558dd276548a58e64f015a4a74860be6205ea37`. Source SHA-256: `cf7b7c7916e1dafd6f2ce98f1df48f251573b750fd49a5b84f49c23362bfbcd5`.

The certificate audit checked fixed-point outward rounding, complex division, Taylor remainder indices, exact root substitutions, all finite divisors and LU pivots, inverse norm bounds, and rational tail comparisons. The analytic audit separately checked the complete infinite operator, both couplings between finite and infinite blocks, the two infinity conditions recovering degrees zero and one, rapidity, smooth outgoing reconstruction, and pole division. No finite residual replaces an infinite estimate.

External theorem searches were performed through arXiv theorem search first. Their returned statements did not exactly match the cited dependencies, so primary text was then retrieved. [Colton, Theorem 3.1, printed pp.79–80](https://library.slmath.org/books/Book47/files/colton.pdf) supports the exterior-of-ball Rellich step; continuation is restricted to the connected component E. [Levitin–Mangoubi–Polterovich, Theorem 5.1.2 and Remark 5.1.14](https://michaellevitin.net/Book/TSG230529.pdf) support Faber–Krahn and its equality implication modulo measure zero for the variational Dirichlet problem. The same primary text's Theorem 5.1.20 and Remark 5.1.21 corroborate the two-ball constant and connected nonattainment. Complete relevant printed pp.151–162 were read; p.159 was also rendered and inspected. Downloaded book SHA-256 matches the supplied `b96684a73839c4a25f03f360213f64f88208ce95220cce243c51720e0993bf00`.

## Scope limitations

The abstract volume equality example is not a physical scattering pair and establishes no physical optimality. The earlier all-mode checkpoint is superseded only for the linear arrow by the later complete theorem. The actual quadratic QTAIL condition, the remaining coupled second-order block, nonlinear integration and continuation to epsilon=1 are not established. The analytic auxiliary counterexample does not decide the actual quadratic source. The entire J repair solves only the scalar block on the explicitly altered auxiliary interpolation. The two second-order conventions agree under Z=2V and R_l=-P_l^1.

Exploratory Decimal tables were not independently rerun in this verifier run. They remain DIAGNOSTIC_ONLY and are excluded from exact proof dependencies, interval certification, infinite-growth conclusions and physical equality. No original uniqueness theorem or physical counterpair is accepted. No branch, canonical control state, frozen author output, Device B, environment or package was changed.

## First unproved original-target implication

The necessary constraints on all filled mismatches rule out every distinct original-class equal-far-field pair.

That implication remains unproved. There is no detected false or unsupported line within the accepted scoped proof. The original endpoint is not a declared completed claim of this packet.

## Reproducibility

From this verification workspace, run the unchanged copied source with the permitted interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260910T114756Z_14f6466eda6f/linear_audit/results/relay001/continuation_016_all_mode/certify_linear.py'
```

The output stays under this run's verifier-owned `linear_audit/logs/` hierarchy. Original execution output is preserved in `linear_audit/logs/certificate_stdout.txt`; comparison fields are in `linear_audit/comparison.json`. `STATEMENT_CHECKS_ORDERED.json`, `REFERENCE_CHECKS.json`, the two sub-audit files, and the run memory channels contain the detailed reasoning. `CHECKSUMS.sha256` binds all produced run files except itself. The final JSON is written through the native `write_verification_output` tool.

## Sequential checks
'''
    for item in ordered:
        report+='\n### '+str(item['order'])+'. '+item['location']+'\n\n'
        for step in item.get('steps',[]):
            report+='- '+step+'\n'
        if item.get('dependencies'):
            report+='\nDependencies: '+ '; '.join(item['dependencies'])+'.\n'
        report+='\nFinding: no critical error or gap.\n'
    write('RESULT.md',report)
    state={'run_id':RUN,'RH_MODE':'AUDIT_RH','terminal_verdict':'PROVED',
           'verification_verdict':'correct','scope':'All submitted exact scoped claims only',
           'critical_error_count':0,'gap_count':0,'ordered_statement_checks':len(ordered),
           'original_target_status':'OPEN','original_target_promoted':False,
           'first_open_arrow':'The necessary constraints on all filled mismatches rule out every distinct original-class equal-far-field pair.',
           'canonical_control_changes':[],'author_sources_modified':False,
           'requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra',
           'effective_backend_identity':'UNVERIFIED','formalization_claim':False,
           'certificate_reproduction':comparison,
           'diagnostics':'Decimal exploratory tables not independently rerun and excluded from exact proof dependencies.',
           'done_when':{'every_exact_scoped_section_audited':True,'primary_dependencies_checked':True,
                        'unchanged_integer_certificate_reproduced':True,'all_exact_fields_compared':True,
                        'final_json_requires_native_successful_write':True}}
    write('STATE_DELTA.json',json.dumps(state,indent=2,ensure_ascii=False))
    write('DEPENDENCY_GRAPH.mmd','''flowchart TD
  Original[Original fixed k,d and admissible obstacles] --> Rellich[Exterior Rellich and continuation on E]
  Original --> Phase[Plane asymptotic excludes constant local phase]
  Rellich --> Trace[Continuous zero extension and compact-superlevel H1_0 restriction]
  Trace --> Eigen[Two independent real mismatch eigenfunctions]
  Phase --> Eigen
  Eigen --> Fourier[Fourier cap volume bound]
  Eigen --> Signs[Nonzero mean-zero eigenfunction and both signs]
  FK[Primary Faber-Krahn inequality] --> Signs
  Signs --> T1[Abstract sharp two-sign volume bound]
  T1 --> T2[Strict physical connected-Q volume bound]
  FKEquality[Primary equality modulo null set] --> T2
  Topology[Connectedness and two-ball topology] --> T2
  Radial[Auxiliary j0 radial seed] --> Gap[Simple shell eigenvalue gap]
  Gap --> NoBif[Local nonzero-epsilon exclusion]
  Phase --> NoBif
  Gap --> Factorial[Formal factorial height obstruction]
  Hankel[Explicit special-function identities] --> Balls[Concentric plane-wave balls are injective]
  Hankel --> Seed[Auxiliary degree-one multiplicity-three seed]
  Seed --> M[Exact full linear equations M]
  M --> A[Tridiagonal reduction plus infinity conditions]
  Hankel --> Tail[All-degree analytic tail bounds]
  Integer[Unchanged exact integer certificate reproduced] --> Head[Finite block invertible]
  A --> Linear[Unique rapid all-mode solution]
  Head --> Linear
  Tail --> Linear
  Linear --> Smooth[Smooth outgoing fields and real pole-regular heights]
  Smooth --> N[Exact nonlinear N, N1, N13]
  N --> Flux[Automatic degree-one flux compatibility]
  N --> RS[Nonresonant RS and QTAIL equivalence]
  RS --> Aux[Analytic auxiliary-data counterexample]
  N --> Kernel[Radial kernel changes only degree one]
  Linear --> Entire[Factorial source bounds and entire J]
  RS --> Entire
  Entire --> Repair[Scalar repair on explicitly changed auxiliary path]
  N --> Coupled[Exact remaining coupled M13 equation]
  Seed --> Probe[Conditional probe Taylor and modal equations]
  Probe --> Defect[Exact flux-defect identity]
  Probe --> Error[Conditional amplification and uniform-error bounds]
  T2 -. unproved original-target implication .-> Endpoint[Original uniqueness or exact physical counterpair unresolved]
''')
    # Bind the actual relevant-page extraction without claiming the entire book was read.
    text=(BASE/'sources/TSG230529.txt').read_text(encoding='utf-8')
    pages=text.split('\f')
    receipt={'pdf_sha256':'b96684a73839c4a25f03f360213f64f88208ce95220cce243c51720e0993bf00',
             'pdftotext':'D:/texlive/2023/bin/windows/pdftotext.exe -layout',
             'printed_pages_read':'151-162','page_text_hashes':[{'zero_based_pdf_index':i,'sha256':hashlib.sha256(pages[i].encode()).hexdigest()} for i in range(158,170)],
             'rendered_page':'printed 159 / one-based PDF 167',
             'rellich_primary_url':'https://library.slmath.org/books/Book47/files/colton.pdf',
             'rellich_read':'printed 79-80, built-in web primary text and screenshot of PDF index 13',
             'old_msri_host_failure':'web timeout; allowed-interpreter urllib TLS EOF. Primary SLMath mirror succeeded.',
             'full_book_read_claim':False}
    write('sources/READ_RECEIPT.json',json.dumps(receipt,indent=2))
else:
    payload=json.loads((BASE/'verification.json').read_text(encoding='utf-8'))
    assert payload['verdict']=='correct'
    assert not payload['verification_report']['critical_errors']
    assert not payload['verification_report']['gaps']
    assert payload['repair_hints']==''
    write('CHECKSUMS.sha256','\n'.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(BASE).as_posix() for p in sorted(BASE.rglob('*')) if p.is_file() and p != BASE/'CHECKSUMS.sha256'))
    print(json.dumps({'verification_json_present':True,'verdict':payload['verdict'],'manifest_written':True,'ordered_check_count':len(ordered)}))
