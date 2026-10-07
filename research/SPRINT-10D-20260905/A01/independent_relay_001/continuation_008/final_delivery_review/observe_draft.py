"""Static draft observation only. Never import or execute the report generator."""
from pathlib import Path
from datetime import datetime, timezone
import ast, hashlib, json

HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
src=RELAY/'.runtime/build_c008_reports.py'
b=src.read_bytes()
s=b.decode('utf-8-sig')
tree=ast.parse(s,filename=str(src))
scopes={}
for node in tree.body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='scopes' for t in node.targets):
        scopes=ast.literal_eval(node.value)
tokens=['不同 N 的端点多项式','发布经过实际','指定线性入射路径',
        '实际规范半径切向','此前集中报告原样保留','CURRENT_COMMIT_SHA',
        'CI 最终状态','continuation008/VERIFICATION_INDEX.md']
excerpts=[{'line':i,'text':line} for i,line in enumerate(s.splitlines(),1)
          if any(t in line for t in tokens)]
asserts=[{'line':n.lineno,'text':ast.get_source_segment(s,n)}
         for n in tree.body if isinstance(n,ast.Assert)]
record={
 'observed_utc':datetime.now(timezone.utc).isoformat(),
 'status':'PREPUBLICATION_DRAFT_ONLY_NOT_FINAL_BINDING',
 'source':'.runtime/build_c008_reports.py',
 'source_sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),
 'generator_executed':False,'actual_reports_generated_by_reviewer':False,
 'actual_native_outcomes_observed_in_this_subtask':False,
 'git_or_publication_performed':False,
 'note':'The first full tool read was not byte-snapshotted. This is the later actual draft observation; M49 was added concurrently before this observation.',
 'declared_scope_count':len(scopes),'declared_candidate_names':list(scopes),
 'top_level_assertions':asserts,'selected_scope_and_gate_excerpts':excerpts,
}
dst=HERE/'DRAFT_OBSERVATION.json'
assert not dst.exists(),'Preserve the existing draft observation; use a new version.'
dst.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:record[k] for k in ['status','source_sha256','bytes','declared_scope_count']},ensure_ascii=False))
