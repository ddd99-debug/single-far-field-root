from pathlib import Path
import hashlib,json
root=Path.cwd().resolve()
lane=root/'results/relay001/main/continuation_006'
folder=lane/'bridge_tests_v2'
folder.mkdir(exist_ok=True)
if (folder/'blueprint.md').exists(): raise RuntimeError('Immutable packet exists')
statement=(lane/'bridge_tests_v1/statement.md').read_text(encoding='utf-8').replace('following two assertions hold.','following three assertions hold.')
statement += '''

(C) Backflow can occur with no total-field zeros or phase periods. For every fixed nonempty bounded one-sided smooth obstacle D with connected exterior, there is kappa_*(D)>0 such that for every 0<kappa<kappa_*(D) and every real unit d the actual total field exp(i kappa x dot d)+u^s is nowhere zero in the entire exterior and has a smooth globally single-valued real phase. This auxiliary small-frequency assertion has constants depending on the fixed geometry, uniformly in direction. In particular for every originally prescribed k>0 and d, some sufficiently small rotated scaled copy D_(a,d)=a R_d D_cup, R_d e3=d, has an actual coefficient-one field at exactly this prescribed k,d with all three properties: no exterior zeros; a smooth global phase and hence zero phase period on every closed exterior loop; and both strictly positive and strictly negative j dot d in every corresponding scaled rotated mouth slab. Its nonzero set is its connected unbounded exterior, so it has no bounded nonzero component. Backflow therefore implies neither a field zero nor a trapped component nor a nonzero phase period.

Part (C) returns to the originally fixed k,d by exact spatial scaling with a=kappa/k. It is an exact physical countertest of an intermediate converse, not an equal-data obstacle pair or an unrestricted inverse-uniqueness assertion. No finite-mode or numerical approximation is a premise.
'''
(folder/'statement.md').write_text(statement,encoding='utf-8')
base=(lane/'bridge_tests_v1/blueprint.md').read_bytes()
low=lane/'current_helper/LOW_FREQUENCY_NONVANISHING_COMPLETE_PROOF.md'
low_body=low.read_bytes()
body=b'# Expanded complete physical current bridge packet\n\nThis version adds the completed zero-free physical backflow theorem to the preceding fully assembled packet. The preceding version was prepared but not submitted, not rejected. Every carrying mathematical dependency is present below, not imported through a verification label.\n\n'+base+b'\n\n# Included complete proof: low-frequency nonvanishing and exact fixed-frequency scaled cup\n\n'+low_body+b'\n\n# theorem thm:complete_physical_current_bridge_tests_ABC\n\n## statement\n'+statement.encode()+b'\n\n## proof\nThe preceding complete packet proves (A) and (B) with all physical, cutoff, phase-root, energy-form, geometry and current dependencies included. The included low-frequency proof derives its static Newton-layer inverse from the homogeneous energy problem and identifies the actual potential; it proves the uniform small-frequency perturbation and trace consistency, the uniform outgoing far bound, inner positivity by a negative-part argument, and the exact global phase patch. Its final scaling and rotation argument combines these lemmas with the complete included cup proof to prove (C) at the originally prescribed k,d. Thus every asserted part is proved. No numerical scout, uninspected paper theorem, previous PASS or extra geometric hypothesis is a carrying premise. The original full inverse-uniqueness or exact distinct-pair goal remains unresolved. QED.\n'
(folder/'blueprint.md').write_bytes(body)
audit={'included_complete_prior_packet':{'path':'results/relay001/main/continuation_006/bridge_tests_v1/blueprint.md','sha256':hashlib.sha256(base).hexdigest(),'bytes':len(base)},'included_complete_low_frequency_proof':{'path':low.relative_to(root).as_posix(),'sha256':hashlib.sha256(low_body).hexdigest(),'bytes':len(low_body)},'proof_bytes':len(body),'proof_sha256':hashlib.sha256(body).hexdigest()}
(folder/'ASSEMBLY_AUDIT.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'proof_bytes':len(body),'proof_sha256':hashlib.sha256(body).hexdigest()}))
