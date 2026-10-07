from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
if not (p/'RESUME1.md').exists():(p/'RESUME1.md').write_bytes((p/'RESUME.md').read_bytes())
s="""# Live resume during actual req2 verification

Same phase011/session/problem; original Goal UNRESOLVED. Actual req1 has TERMINATED with wrong, zero critical errors and one gap concerning arbitrary projection's failure to preserve the Dirichlet domain. Original S/P/req1 and full resp1 are saved unchanged. Nr/Pr repair this by compactly supported moment corrections with an invertible finite moment matrix. The full statement's quantifier is unchanged.

Actual req2 is now RUNNING in the native independent verifier (configured Astra/ultra, backend UNVERIFIED, timeout3600). functions.wait cell31 is the active call in this conversation. Do not launch an unchanged duplicate or interrupt it. Exact req2/S2/P2 are saved and bind2 pins their bytes. req2d is an unsubmitted earlier draft, not the actual call. P2 contains the repaired full characteristic theorem and complete old canonical F/core closure, PLUS the new positive ACTUAL-density/all-moment azimuthal estimate Z.md. All computational assertions have run with full tails.

Research continued while it ran: ATTACK/h tests actual-source survival and the nonuniform first-jet error at Psi=w/t. CONE/cone tests radial/azimuthal domain tradeoff; its needed threshold still exceeds the actual inverse barrier. Those tests are outside req2 and author-only. Primary Lundberg Theorem4.3 proof and definitions were read; it supplies no applicable global contour for the unknown actual normal source. No actual field singularity, exclusion of the canonical families, or original solution is claimed.

First open original physical arrow: globally entire incident continuation at a nonzero parameter for the ACTUAL canonical affine/exponential-gap family with complete prescribed first field, or a justified coupled repair. The same exact coefficient-one plane is downstream. No executable global inverse has emerged from the tested uniform Sobolev mechanism.

When req2 completes, preserve its exact full native tool result in resp2 via write_bytes, inspect BOTH representations, and repair any actual new gaps before acceptance. f.py is PREPARED but not executed: it asserts a correct zero-gap response before finalizing RESULT/NET/ACCEPT/RESUME, maps/dependencies, STATE_DELTA and checksums. Do not execute it if req2 is wrong or missing. i.py currently confirms req1 bindings, req2 strings and 427 earlier frozen entries unchanged. All new work stays in phase011/native memory. Do not modify old packets, Goal/control/Git/B/settings/services or spawn another role.
"""
(p/'RESUME.md').write_bytes(s.encode())
print('updated live req2 resume')
