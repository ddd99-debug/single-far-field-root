from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
put('NEXT_ACTION.md',r'''# Proposed angular-source test

Contract A_INDEPENDENT_RELAY_V1_20260908; Device A; RH_MODE=RETHLAS_ONLY. Mathematical model/effort configured gpt-6-astra/ultra; unexposed backend UNVERIFIED. Same original problem, phase010 only.

Proposed claim to attack, NOT an accepted premise: for two distinct admissible nested zero walls, every globally entire incidence having a common outgoing scattered field has a square-integrable Herglotz angular density. A proof would exclude the prescribed plane, whose angular density is a point mass. Finite shell eigenspace dimension and compact far-field operators alone do not prove this regularity.

The executable test is an ACTUAL physical pair, not an abstract integral-kernel countermodel. In dimensionless variables r=k|x|, z=k d dot x, take

 V_t=j0(r)+t cos(z)+t cos(r)/r,
 q_t=(1-it)j0(r)+t cos(z),  s_t=t exp(ir)/r.

Then V_t=q_t+s_t is real on real space away from the origin. Construct its two complete radial zero walls near r=pi and r=2pi and prove admissibility and all-mode global incidence/radiation. Use the first shell eigenvalue to classify the COMPLETE entire-incidence ambiguity space for this actual pair. Determine whether that space contains any coefficient-one traveling plane, including extraction from the two standing-wave atoms.

This tests a new potential global obstruction: automatic angular L2 regularity under actual PDE, real whole walls, globally entire incidence, a finite-dimensional shell kernel, and nonzero outgoing field. Phase009 contact/finiteness and its energy test do not establish that implication. Earlier exterior-pole counterattacks fail global entire incidence; finite-harmonic auxiliary incidences have L2 angular densities and do not decide this test. No old verdict is a premise.

The original target remains the SINGLE coefficient-one plane and the entire stated obstacle class. A standing incidence counterpair is only a test of the proposed regularity bridge. If the bridge fails, pursue the actual single-plane extraction test rather than count the auxiliary pair as original progress.
''')
put('RESUME.md',r'''# Phase010 live resume

Original Goal UNRESOLVED. Phase009 full proof and actual scoped response inspected; no old sources edited. Native memory_init called for phase010 before new mathematics. One historical support already used; no new support role launched.

Current proposed claim and exact physical test: NEXT_ACTION.md. Need prove complete zero walls, classify actual shell eigenspace and global entire-incidence ambiguity space, test angular regularity and pure-plane extraction, then submit any complete consequential physical counterattack to fresh native verification. No phase010 acceptance yet.
''')
print(json.dumps({'written':['NEXT_ACTION.md','RESUME.md']}))
