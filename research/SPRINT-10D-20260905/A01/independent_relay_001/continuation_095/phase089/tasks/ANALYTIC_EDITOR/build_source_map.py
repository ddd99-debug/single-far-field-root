from pathlib import Path
import re,csv,json,hashlib

task=Path(__file__).resolve().parent
phase=task.parents[1]
root=phase.parent
source=root/'input/frozen_candidate/SUBMITTED_PROOF_REQ1.md'
raw=source.read_bytes(); old=raw.decode().splitlines()
assert len(old)==2034 and hashlib.sha256(raw).hexdigest()=='77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f'
commit='b4967d7ef36138eab49376563c45348ac0b0be41'
oldpath='research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_093/phase087/SUBMITTED_PROOF_REQ1.md'
B='C094 reviews/B_SECTION/FIRST_REPORT.md'
E='C094 reviews/E_TERMINAL/FIRST_REPORT.md'
A='C094 reviews/A_MATRIX/FIRST_REPORT.md'
P='C094 reviews/E_TERMINAL/POST_FIRST_COMPARISON.md P1-P8; reviews/B_SECTION/POST_FIRST_CROSSCHECK.md'
# Each range is checked against the actual frozen source and its exact endpoint
# excerpts and span hash are emitted below. These are not summary line numbers.
groups={
'an:central':('1584-1648;1464-1581',B+' §§7-8','E0','Section organization and central interfaces.'),
'an:infinite-appendix':('41-626;738-755;1267-1281',A+' complete assigned scope','E0','Complete seed matrix and infinite completion organization.'),
'an:foundations':('627-1008;1011-1648',B+' §§2-8; '+E+' §§2-3','E0','Physical analytic foundations and complete local section organization.'),
'an:spaces':('1015-1037;1598-1604;1925-1946',B+' §§2,8','E0','Explicit orthonormal and local coefficient domains.'),
'an:local-section':('1590-1648;1357-1357;1420-1436;1491-1524',B+' §§7-8; '+E+' §3','E1','Complete theorem interface; H0>Hinfinity states the supplied positive width loss. R1 scope clarification restores a sufficiently small modulus interval with qbar in its interior, fixed independently of lambda, as in P1357/P1493 and required by P1422-P1430; actual construction in appendix.'),
'an:control-loops':('1526-1552;1636-1638',B+' §8; '+E+' §3','E0','Same selected section, same two boundary loops; no zero-selection claim.'),
'an:interface-scope':('1640-1648;1965-1972',B+' §8; '+E+' §§3-5','E0','Local g is never a remote load.'),
'an:seed-data':('45-51;1468-1483',A+' reconstructed operator; '+E+' §1','E0','Exact normalized seed constants and fields.'),
'an:seed':('74-90',A+' reconstruction; '+E+' §1','E0','Exact radial determinant, Wronskian, nonzero real normal factors.'),
'an:plane-mismatch':('92-118',A+' reconstructed operator; '+B+' §1','E0','Two full real phase columns, no finite-mode replacement.'),
'an:matrix-zero-row':('109-117',A+' reconstructed operator; '+E+' §1','E0','All P3 coefficients, exact zero row.'),
'an:radial-tail':('119-142',A+' infinite completion; '+B+' §1','E0','All radial indices beyond 32 retained.'),
'an:denominator':('144-150',A+' infinite completion','E0','Exact normalization, tail parity and nonvanishing.'),
'an:complete-tail':('149-171;193-197',A+' infinite completion; '+E+' §1','E0','Both backward columns and full forcing tails retained.'),
'an:linfty-inverse':('157-171;220-626',A+' directed computation and infinite completion','E0','Finite certificate interface plus actual infinite Neumann inverse.'),
'an:C-definition':('173-179',A+' reconstructed loads and signs','E0','Precise residual sign convention.'),
'an:C-signs':('173-189;426-622',A+' directed computation; '+E+' §1','E0','True residual through row203 and exact remote tail, then determinant intervals.'),
'an:entire-velocities':('191-212',A+' smooth physical interpretation; '+E+' §1','E0','Entire velocity, complex-zero cancellation, actual full radiation.'),
'an:hilbert-inverse':('1267-1281',A+' Hilbert completion; '+B+' §5','E0','Independent weighted Schur tail completion; correct half-power.'),
'an:controls':('738-755;1475-1483;893-923',A+' real controls; '+B+' §1','E0','Exact degree1/2 controls and all-mode nonresonance.'),
'an:finite-span-check':('744-751',E+' actual source/control reconstruction','E0','Formal finite dual pairing argument retained separately.'),
'an:radial-asymptotics':('1015-1031;1398-1404',B+' §§2,7; '+E+' §§2-3','E1','Combines existing real radial estimate and explicit complex-Q extension; no new complex denominator claim for low modes.'),
'an:cfie':('631-659',E+' actual-source reconstruction','E0','Complete branches, weak kernels, jump sign, spherical inverse, physical identification.'),
'an:source':('661-689',E+' actual-source reconstruction','E0','Actual densities and finite-vector covariance; regular three-dimensional continuation.'),
'an:trial':('691-701;711-730',E+' actual-source reconstruction','E0','Full radial chart, poles, variable modulus and prescribed first field.'),
'an:source-cauchy-scope':('703-709',E+' §3','E0','Finite-dimensional input recovery retained with explicit scope, not extended to SECTION.'),
'an:variational':('1033-1068',B+' §2; '+E+' §2','E0','Complete Sobolev facts, exact outgoing form and conormal sign.'),
'an:rotation':('1070-1090',B+' §2; '+E+' §2','E0','Same-width quarter powers via actual covariance.'),
'an:meridian-factors':('1092-1110',B+' §3','E0','Geometry, fixed annular margins and both axes.'),
'an:gauge':('1112-1128',B+' §3; '+E+' §2','E0','Exact area, normal, Schwarzian pole and true outgoing Robin.'),
'an:outer-small':('1118-1128',B+' §3','E0','Complete analytic multiplication and outer order-one estimate.'),
'an:propagation':('1130-1177',B+' §4; '+E+' §2','E0','Exact Green Wronskian, critical weights, all modes, physical gluing and onto inverse.'),
'an:residual-domain':('1179-1187;1606-1615',B+' §§4,8','E1','States existing local-input extension of residual domain; local trace hypothesis displayed.'),
'an:real-projections':('1245-1265',B+' §5','E0','Actual phase normals, coefficient reflection and real projections.'),
'an:leibniz':('1070-1090;1099-1110;1353-1376;1493-1499',P,'E1','P1364 explicit correction: operator derivatives vs full Leibniz product, P1-P8, only r=0,4. R1 scope clarification identifies the actual outer embedding X=X1 and terminal rotation width tau=H=sigma+log(1/Q), supplied by P1099-P1110/P1357-P1376; no arbitrary embedding or excess-width assertion.'),
'an:scaling-test':('1029-1031;1353-1369',P+'; '+B+' §6','E1','Preserves existing C094 admissible scaling countertest in formal explanatory remark.'),
'an:normal-bounds':('1265-1265;1372-1376;1619-1623',B+' §§5,7-8; '+P,'E1','Correct higher input domain carried explicitly to physical normal multipliers.'),
'an:real-inverse':('1283-1301',B+' §5; '+E+' §2','E0','Variable-Q row normalization and complete transported multiplier argument.'),
'an:projected-correction':('1303-1338',B+' §5; '+E+' §2','E0','Actual Eulerian derivative, full real correction and nonlinear flux.'),
'an:conformal-correction':('1378-1394;1493-1493',B+' §7','E1','Consolidates already corrected H-3delta derivative domain and fixed pole disks; complete transport retained.'),
'an:complex-Q':('1396-1418',B+' §7; '+E+' §3','E0','Fixed-space complex-Q holomorphy and actual remainder, without new width assumptions.'),
'an:local-input-bounds':('1598-1604;1925-1946',B+' §8; '+E+' §3','E1','Unifies two supplied regular-mode estimates; uses existing solid-harmonic bound and imaginary-sphere coefficient argument.'),
'an:iteration':('1420-1436;1491-1524;1606-1638',B+' §§7-8; '+E+' §3','E1','Reorganizes the complete existing iteration directly for all local inputs; all four incidence uses explicit.'),
'an:loop-proof':('1526-1552;1636-1638',B+' §8; '+E+' §3','E0','Exact sign, first step and sum of all subsequent increments; no continuous zero selection.'),
'an:finite-correction':('732-736;962-986',E+' actual-source and finite correction reconstruction','E0','Standalone exact finite correction retained without promoting its base equation to zero walls.'),
'an:normal-zero-cancellation':('767-775;955-958',E+' actual-source reconstruction','E0','Actual analytic normals, nonzero conjugate combination, no individual zero division.'),
'an:fixed-first-field':('1422-1436;1554-1559',E+' §3','E0','Prescribed full W and scope of moving parameter selection retained.'),
'an:source-flux':('757-765',E+' actual-source reconstruction','E0','Original flux variant and actual Jacobian retained.'),
}
paths=[phase/'manuscript/sections/central.tex',phase/'manuscript/appendices/infinite_inverse.tex',phase/'manuscript/appendices/analytic_foundations.tex']
rows=[]
for path in paths:
    s=path.read_text(encoding='utf-8'); ls=s.splitlines()
    matches=list(re.finditer(r'\\label\{([^}]+)\}',s))
    current=None
    for idx,m in enumerate(matches):
        label=m.group(1)
        if label in groups:current=label
        if current is None:continue
        ranges,review,cl,note=groups[current]
        start=s[:m.start()].count('\n')+1
        end=s[:matches[idx+1].start()].count('\n') if idx+1<len(matches) else len(ls)
        end=max(start,end)
        spans=[]
        for item in ranges.split(';'):
            a,b=map(int,item.split('-')); assert 1<=a<=b<=len(old)
            data='\n'.join(old[a-1:b]).encode()
            spans.append({'start':a,'end':b,'first_line':old[a-1],'last_line':old[b-1],'span_sha256':hashlib.sha256(data).hexdigest()})
        rows.append({'new_file':str(path.relative_to(phase)).replace('\\','/'),'new_label':label,'new_lines':f'{start}-{end}','frozen_commit':commit,'frozen_path':oldpath,'frozen_lines':ranges,'C094_reference':review,'classification':cl,'status':'AUTHOR_EDIT_COMPLETE_PENDING_NONAUTHOR_REVISION_REVIEW','reviewer_note':note,'frozen_span_evidence':json.dumps(spans,ensure_ascii=False)})
with (task/'SOURCE_MAP_ANALYTIC.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
classes=[{'change_id':'AN-'+str(i+1).zfill(3),'location':r['new_file']+'#'+r['new_label'],'classification':r['classification'],'old_proof_lines':r['frozen_lines'],'existing_proof':r['reviewer_note'],'new_hypothesis':'NONE','new_bearing_estimate':'NONE_IDENTIFIED','status':r['status']} for i,r in enumerate(rows)]
classes.insert(0,{'change_id':'AN-MINIMAL-1364','location':'revision/CORRECTED_PROOF_MINIMAL.md','classification':'E1','old_proof_lines':'1361-1376','existing_proof':'Full frozen Leibniz sum and rotation moments; explicit P1-P8 domain accounting. Countertest preserved in ERRATUM_1364.md.','new_hypothesis':'NONE','new_bearing_estimate':'NONE_IDENTIFIED','status':'AUTHOR_EDIT_COMPLETE_PENDING_NONAUTHOR_REVISION_REVIEW'})
with (task/'CHANGE_CLASSIFICATION_ANALYTIC.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(classes[0]));w.writeheader();w.writerows(classes)
print(json.dumps({'source_map_rows':len(rows),'classifications':len(classes),'unmapped_labels':[m.group(1) for p in paths for m in re.finditer(r'\\label\{([^}]+)\}',p.read_text()) if m.group(1) not in {r['new_label'] for r in rows}]},indent=2))
