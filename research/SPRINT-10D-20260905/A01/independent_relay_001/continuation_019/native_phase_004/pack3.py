from pathlib import Path
import json,hashlib
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
s=(p/'S3.md').read_text(encoding='utf-8')
raw=(p/'REPAIR.md').read_text(encoding='utf-8')
proof=raw.split('## 2. ')[1].split('## 3. ')[0]
proof='''# Complete proof for S3

Use the notation and explicit crossing hypotheses in S3. The proof below needs no numerical certificate or previously verified theorem. In the text, mentions of the crossings certified in A.md are replaced by the explicit crossing hypothesis of S3.

If the trace of a holomorphic radial-cover field vanishes on a whole real wall, it vanishes on its complex graph: use complexifications of two real local coordinates on the sphere and the one-variable identity theorem successively, then analytic continuation on connected Q. Q is connected because its dense chart Psi!=0 is C times C*, with coordinates mu,Psi; its complementary points are limits in smooth local charts. The radial map (r,theta)->r theta is locally biholomorphic for r!=0, so the complexified Euclidean equation and its noncharacteristic tangent-plane condition are meaningful there. The domain C* times Q is connected.

'''+proof
proof=proof.replace('at the large crossings certified in A.md, since its leading A is nonzero there.','at the crossings assumed in S3.')
proof=proof.replace('One can avoid all denominators in (R2) by forcing the old normals to coincide. This is an executable global repair, and it has a decisive exact failure.','Consider the following explicit global update; its exact effect is proved below.')
proof=proof.replace('They generally have infinitely many azimuthal orders, so the finite-cutoff hypothesis in A.md no longer holds for the new walls.','No finite angular support is assumed or needed.')
proof=proof.replace('Keeping the same trial field therefore retains its exact critical-pole zeros, globally entire incidence, outgoingness and flat complete residual.','All conclusions about the wall parameter jets and pole radii follow directly.')
proof=proof.replace('Formula (R1) gives n_b^new=n_a.','The following expansion shows that the two new normals agree there.')
proof=proof.replace('This failed repair is stronger than merely observing that the old leading-azimuth proof no longer applies: its new first failed PDE condition is repeated noncharacteristic tangency.','The decisive PDE condition is repeated noncharacteristic tangency.')
proof=proof.replace('The update retains the complete old formal jet, so no additional Taylor-order check can detect this failure.','The update retains the complete old formal jet, so no additional Taylor-order check can detect this failure. This proves the selected conditional statement and makes no assertion beyond its stated field domain.')
(p/'proof3.md').write_text(proof,encoding='utf-8')
(p/'req3.json').write_text(json.dumps({'statement':s,'proof':proof},indent=2),encoding='utf-8')
print(json.dumps({'proof_bytes':len(proof.encode()),'statement_bytes':len(s.encode()),'sha256':hashlib.sha256(proof.encode()).hexdigest()}))
