from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json, shutil

base=Path(__file__).resolve().parents[1]
root=base.parents[2]
assert (root/'data/c018_topology/T038.md').is_file()
packet=base/'review_packet002'
packet.mkdir(exist_ok=False)
shutil.copytree(base/'review_packet001',packet/'packet001')
src=root/'data/c018_topology/T038.refs/supplemental_old_family_binding_001'
shutil.copytree(src,packet/'old_instance_source')
shutil.copyfile(base/'OLD_FAMILY_SCOPE_REPAIR_001.md',packet/'PROOF.md')
shutil.copyfile(base/'INPUT_BINDING_CORRECTION_001.md',packet/'INPUT_SCOPE_CORRECTION.md')
for rel in ['scripts/old_radius_scope_exact001.py','calculations/OLD_RADIUS_SCOPE_EXACT001.json','runtime/OLD_RADIUS_SCOPE_EXACT001_ARGS.json','runtime/OLD_RADIUS_SCOPE_EXACT001_RETURN.json']:
    p=packet/'exact_checks'/Path(rel).name;p.parent.mkdir(exist_ok=True)
    shutil.copyfile(base/rel,p)
statement='''# Exact exclusion at the ORIGINAL already specified T037 instance

This packet corrects input scope. No old packet, family selection or report is edited, and no prior review is a correctness premise.

Fix the original k>0,d and coefficient-one p=exp(ik d.x), FF4 as s=exp(ikr)F/(4pi*r)+O(r^-2). Use EXACTLY the integer already specified in old_instance_source/authors/A/PROOF.md Lemma4, SHA256 5eba216fcaf9843111b7c3706041216caf86eff0587300c1200a09972ea94a19:

    n_old=ceil(A0/pi)+1, a=pi*n_old, b=a+pi,
    A0=max(A_rank,100000,32,8M).

All constants and A_rank are the exact old definitions restated in this packet PROOF section1 and bound to complete P2/P3 bytes. This is not a new choice of radius and is NOT n_new in the unchanged packet001/FAMILY_FREEZE.json.

Set j0=0, j_i=floor(sqrt(1+4*i*n_old*pi^2)/2) for i=1,2,3, epsilon_i=(-1)^(j_i+1). For REAL z with |z|1<=4/a, let f_z=sum epsilon_i*z_i*P_(j_i)(d.omega). Inner material is r<(a+f_z)/k; outer is the fixed ball b/k. These are the SAME old instance, with the same true complete original-plane scattering problems and only the scattered parts outgoing. Let A_l=kF_l/(4pi), H_l=A_l(inner)-A_l(outer), Z1={|z|1<=4/a,H0=H1=0}, and Z2={z in Z1:H2=0}. Full physical axial symmetry yields all m!=0 outputs zero without truncating the PDE.

Conclusions: Z1 is nonempty; every fixed old geometry protection (gap, support, positive reach, all-order smoothness, whole material/wall/exterior connectivity, ball topology and exclusive-ball differentness witness) remains; and for EVERY z in Z1,

    Re H2(z)<=-50/a^3, so |H2(z)|>=50/a^3>0 and Z2 is empty.

No root uniqueness, selected-root test, equation-count argument, physical radius limit, source change, new control or improved whole-farfield norm is asserted. This repairs coverage of the original old fixed family; it is not general CB/SC uniqueness, a full matched state or a counterexample. CB/SC remain unresolved. The erroneous T038 replacement freeze and its separately valid theorem stay preserved as records, with no claim they were the requested family.
'''
(packet/'STATEMENT.md').write_text(statement,encoding='utf-8',newline='\n')
deps='''# Complete dependency boundary for packet002

Read this STATEMENT and PROOF fully, plus INPUT_SCOPE_CORRECTION and the complete three old author-instance files and their SOURCE_BINDING. Every underlying physical/algebraic dependency is included byte-exactly under packet001: complete P2/P3/P4, old PROOF/STATEMENT, one-determinant clarification, all four new modules A003/B002/C001/C002, MODULE_DICTIONARY and generic threshold calculation.

The earlier packet001 statement/instantiation is a DIFFERENT supplied family; its assertions of no previous instance and its stronger pi-dependent constants are not carried over. Only the explicit mathematical formulas and their proved uniform threshold conditions are applied, exactly as the present PROOF reconstructs. Old authors/A/PROOF supplies the recorded integer definition, not a prior acceptance premise; its source-derived constants are independently identified with packet001/old/P2 and P3 by matching hashes. No review verdict or ROOT opinion is contained or used as a premise.

The present exact_checks verify only finite rational comparisons, not the PDE. Actual full own-exterior correction, all tails, real source, surface normal/area/poles and geometry follow the included complete analytic chain, which must be reconstructed by each reviewer. The new scope, old-radius threshold payment, all-root linear bound and changed four nonlinear costs require independent review. Neither initial report on packet001 is inherited as acceptance of packet002.
'''
(packet/'DEPENDENCIES.md').write_text(deps,encoding='utf-8',newline='\n')
diff='''# Exact scope and proof delta

Unchanged: every byte of packet001, both initial reports, FAMILY_FREEZE, old sources, physical operator/source normalization and algebraic response formulas.
Corrected target: old author A explicit n_old=ceil(A0/pi)+1, instead of current n_new=ceil(T)+1. No radius or degree is now selected/optimized; the prior instance is recovered from preserved source.
Withdrawn provenance: prior assertion that no old symbolic instance existed. The final integrated old proof's broad quantifier does not revoke that old instance.
New proof payment at old a>8M: linear upper bound -423/8 instead of -58; quadratic<1/800 instead of1/(800pi); quartic<15/28 instead of15/(28pi); correction<3/8 instead of3/(8pi); cubic<1e-8 by e>8/3. Total nonlinear<1 still yields -50 separation. Every other explicit rank/row/source/complex-disk/geometry threshold is checked using old a>497664e108>1e50.
No new construction state or whole-CB coverage. The strategic gate still requires SWITCH_TO_UNIQUENESS whether this exclusion is supported or remains unverified.
'''
(packet/'SCOPE_DIFF.md').write_text(diff,encoding='utf-8',newline='\n')
ident={'kind':'identification_of_existing_old_instance_not_new_selection','old_proof_sha256':'5eba216fcaf9843111b7c3706041216caf86eff0587300c1200a09972ea94a19','old_statement_sha256':'b465927b329ffd23a6767a478ce653eaa5be2c89bdaec86f9bc9bd3bc6120f02','old_dependency_binding_sha256':'78ce74fca91531cfa961b8295fe16c07c72a4ba14bb93df9222f8f28d568ba7b','n':'ceil(A0/pi)+1','a':'pi*n','A0':'max(A_rank,100000,32,8M)','old_P2_sha256':'8863ad6ced0fb513f1cbac6212d0475f51f309a655c0355a45a40baf42b6aa99','old_P3_sha256':'45fecb968fc90254a32d447b1a85e460bd1e81e98545dbc200fd73668d24b75e','previous_current_freeze_preserved_sha256':'500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009','previous_current_freeze_matches_old_instance':False,'new_radius_selection':False}
(packet/'OLD_FAMILY_IDENTIFICATION.json').write_text(json.dumps(ident,indent=2)+'\n',encoding='utf-8')
records=[]
for p in sorted(packet.rglob('*')):
    if p.is_file():
        raw=p.read_bytes();records.append({'path':p.relative_to(packet).as_posix(),'bytes':len(raw),'sha256':sha256(raw).hexdigest()})
(packet/'SOURCE_BINDING.json').write_text(json.dumps({'frozen_at':datetime.now(timezone.utc).isoformat(),'files':records},indent=2)+'\n',encoding='utf-8')
lines=[]
for p in sorted(packet.rglob('*')):
    if p.is_file():lines.append(sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(packet).as_posix())
(packet/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
receipt={'at':datetime.now(timezone.utc).isoformat(),'packet':packet.relative_to(root).as_posix(),'file_count':len(lines)+1,'hashes':{f:sha256((packet/f).read_bytes()).hexdigest() for f in ['CHECKSUMS.sha256','STATEMENT.md','PROOF.md','OLD_FAMILY_IDENTIFICATION.json']},'old_bytes_unchanged':True,'new_construction':False,'new_T0':False}
(base/'PACKET002_FREEZE_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
print(json.dumps(receipt,indent=2))
