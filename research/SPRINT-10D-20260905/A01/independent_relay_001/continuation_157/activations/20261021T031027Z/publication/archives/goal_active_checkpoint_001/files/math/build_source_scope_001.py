"""Bind actual author reading scope separately from restoration of source bytes."""
from pathlib import Path
import json, hashlib
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
def add(path,scope,use):
    p=ROOT/path
    rows.append(dict(path=path,sha256=sha(p),bytes=p.stat().st_size,
                     actual_mathematical_read_scope=scope,application=use))
for name in ['TASK.md','MATHEMATICAL_PROGRAM.md','EXTERNAL_DEPENDENCIES.md','HOSTILE_REVIEW.md','EXECUTION_CONTRACT.md','READ_SCOPE.md','SOURCES.md','ASSESSMENT_AND_DECISION.md','COORDINATOR_HANDOFF.md']:
    add('data/c157.refs/fixed_input/'+name,'FULL; first five consumed in prescribed order, then last four','Task and authorization; not an accepted mathematical certificate')
add('data/c157.md','FULL','Original complete target statement')
add('data/c157.refs/retained_charter.md','FULL','Frozen original experiment and project scope')
add('data/c157.refs/c156_001.md','Lines1-1517 FULL new body, read in untruncated ranges1-500,501-1000,1001-1517 by03:52:10Z. Later unchanged historical inline bodies not reread wholesale.','History: S1-S5, PE/BF/DC/CA/FT.1-9 and limits. No physical exclusion imported.')
add('data/c157.refs/c156_007.md','FULL','Exact historical statement')
add('data/c157.refs/c156_008.md','FULL','Exact historical dependency scope and C155 endpoints')
add('data/c157.refs/c156_002.json','FULL','Acceptance only S1-S5; provenance, never a proof premise')
add('data/c157.refs/c152_proof.md','Lines1-235 FULL: FIXED_PHYSICAL_FOUNDATION and PHYSICAL_TRACE_MATCH complete bodies','Existence, smoothness, jumps, all-mode uniqueness, scaling and complete Cauchy gluing')
add('data/c157.refs/c155_proof.md','Exact final statement lines2143-2265; definitions in fully read c156_008. No claim of full C155 rereading.','Comparison with exact stated explicit ranges only; no C155 theorem used as a carrying premise of new certificate')
add('data/c157.refs/external/scom.txt','FULL extracted23-page author paper, including equations1.4-1.18, Lemmas2.1/2.2/2.4/2.5, Assumption4.3, full Theorem4.4/Lemma4.5 proof and Section4.3','Coercivity preparation and full Morawetz-Ludwig exterior bound with both Green terms')
add('data/c157.refs/external/SOURCE_IDENTITY.json','FULL','Raw PDF/text identity only; no reading inferred from a hash')
for n in ['export_exact_inputs_001.py','certify_point_fraction_002.py','OUTGOING_DIRICHLET_BOUND_DRAFT_001.md','CHEBYSHEV_CONTOUR_SHARPENING_001.md','FREQUENCY_POLYNOMIAL_CERTIFICATE_PLAN_001.md','FULL_BOX_POINT_CERTIFICATE_PLAN_002.md','compare_old_explicit_ranges_001.py','OLD_RANGE_COMPARISON_001.json','POINT_FAILURE_001.json']:
    add('data/c157.coordinator/'+n,'FULL','Coordinator author input; independently context-checked; no independent acceptance inherited')
source=(ROOT/'data/c157.refs/c152_proof.md').read_text(encoding='utf8')
begin=source.index('# BEGIN COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md')
ending='# END COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md'
end=source.index(ending,begin)+len(ending)
body=source[begin:end]
dest=OUT/'C152_PHYSICAL_FOUNDATION_CARRYING.md'
dest.write_text('# Prior C152 carrying proof, reproduced with attribution\n\nSource: data/c157.refs/c152_proof.md. This unchanged mathematical body is prior work, not a new C157 result.\n\n'+body+'\n',encoding='utf8')
rec=dict(status='ACTUAL_READING_SCOPE_NOT_ACCEPTANCE',workspace=str(ROOT),problem_id='c157',
         source_map_path='data/c157.refs/FIXED_SOURCE_MAP.json',source_map_sha256=sha(ROOT/'data/c157.refs/FIXED_SOURCE_MAP.json'),
         note='Restoration of53 immutable originals is separate from this actual reading list. No claim of rereading unused old proof bodies.',
         fixed_task_commit='757193979e253f1d2b9b8802868ed09005d1e91a',fixed_receipt='a73b6807b7c560c780c26dc7d0633a8a49cacec0',
         external_paper=dict(paper_id='DOI:10.1002/cpa.20378',title='A New Frequency-uniform Coercive Boundary Integral Equation for Acoustic Scattering',
                             authors='Spence, Chandler-Wilde, Graham, Smyshlyaev',arxiv_id=None,url='https://people.bath.ac.uk/eas25/scom.pdf',
                             theorem_ids=['Theorem1.1','Assumption4.3','Theorem4.4','Lemma4.5','Lemma2.2','Lemma2.4','Lemma2.5']),
         sources=rows,carrying_excerpt_sha256=sha(dest),independent_review='NONE')
(OUT/'SOURCE_USE_LEDGER.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
print(json.dumps(dict(status=rec['status'],read_objects=len(rows),carrying_excerpt_bytes=dest.stat().st_size)))
