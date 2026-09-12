from pathlib import Path
import json, math
from fractions import Fraction as F
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
src=r'''# Primary grounding and exact dependency boundary

Primary paper LZ: Hongyu Liu and Jun Zou, "Uniqueness in an inverse acoustic obstacle scattering problem for both sound-hard and sound-soft polyhedral scatterers," Inverse Problems 22 (2006), 515--524, DOI 10.1088/0266-5611/22/2/008. Author PDF https://www.math.cuhk.edu.hk/~zou/publication/inverseliu06.pdf is saved as LZ.pdf with pdftotext extraction LZ.txt. The definitions, Section 2 carrying reflection construction, and complete Section 3 proof were read.

Its Theorem 2 states: a compact polyhedral scatterer in R^N, N>=2, with connected complement and boundary composed of finitely many cells (closures of open subsets of affine hyperplanes, permitting solid polyhedra and screens), is uniquely determined by a single full complex far-field pattern for one plane exp(ik x dot d), with k>0,d fixed. In its terminology the Dirichlet set consists of points admitting a local ZERO HYPERPLANE, not the whole complex zero set. Lemma 4 continues each flat patch in its hyperplane. The proof reflects by Euclidean isometries, transports zero planes along a path in the exterior, and uses a uniform positive path clearance to force a contradiction. Curved reflection does not preserve Delta+k^2, so this uniqueness theorem is NOT applied to our arbitrary smooth obstacles. The present proof uses neither a reflected field nor a nodal-plane ordering. Its components are those of {U!=0} for the full complex field. Source statements about several sound-hard waves likewise do not apply.

Primary spectral provenance LY: Peter Li and Shing-Tung Yau, "On the Schrodinger equation and the eigenvalue problem," Communications in Mathematical Physics 88 (1983), 309--318, DOI 10.1007/BF01213210, no arXiv id. Its classical Dirichlet sum bound is sum_(j<=q) lambda_j >=[n/(n+2)](2pi)^2 |B_1|^(-2/n) q^(1+2/n) |Omega|^(-2/n) for a bounded domain in R^n. The Euclid PDF retrieval actually failed with SSL EOF; its web endpoint returned a challenge and the publisher endpoint supplied only a preview. These failures are recorded in src0.json. We have NOT claimed to read its inaccessible original proof, and do NOT invoke that theorem from an abstract. Section 1 below proves the exact, slightly more directly phrased phase-space estimate needed here from Fourier Plancherel and Bessel; it works for q arbitrary orthonormal H_0^1 eigenfunctions, without relying on the first-q hypothesis. The classical origin of that Fourier argument is acknowledged; it is not counted as a new spectral inequality.

Native theorem searches were actually run for the fiber and Fourier subgoals. The returned torus, elastic-medium and multi-incidence results were not applicable and were not imported. Relevant exact outputs are in search.json and tool records. C015's supplied f018 statement is used only for a statement-level scope comparison; no absent carrying proof is a premise.

All local PDE/Fourier ingredients required by the new proof are stated and justified below. No canonical dipole coefficient, source-tail bound, old verifier result, or source hash is a mathematical assumption. The full original uniqueness target is not submitted as proved.
'''
put('SRC.md',src)
s=(p/'S.md').read_text(encoding='utf-8')
add=r'''(4) The finite exterior-menu bound can be made UNIFORM over all anchors in H: the same R just chosen works for every anchor, so each has at most K=2^floor(|B_R|/v_2(k)) distinct common-exterior regions with other members of H. If H is infinite, it contains a countably infinite subfamily of DISTINCT obstacles D_1,D_2,... and ONE fixed unbounded open set E such that, for every i!=j, E is the unbounded component of G_(D_i) intersect G_(D_j). Thus every pair in this subfamily has exactly the same filled-union exterior, and all its actual fields equal the same field on E. This is a necessary structure for an infinite physical fiber, not proof that such a subfamily exists or is impossible. No equality of fields in its bounded common-exterior cavities is asserted.

'''
s=s.replace('These are standalone physical statements',add+'These are standalone physical statements')
put('S1.md',s)
pr=(p/'P0.md').read_text(encoding='utf-8')
sec=r'''## 7. Uniform menu and the actual infinite-fiber reduction

Section 4 showed that EVERY obstacle of H is contained in B_R. Each of its fields equals U_* outside B_R, so the very same R has |s_D|<1 there. The bounded-component estimate applied with D as anchor has at most floor(|B_R|/v_2(k)) components, regardless of D. Hence each anchor has at most K=2^floor(|B_R|/v_2(k)) distinct unbounded common-exterior regions with other members of H.

Suppose H is infinite, and take a countably infinite set of distinct members. Color the unordered pair {D,D'} by its actual unbounded common-exterior open set E_(D,D'). This is a symmetric color; there need not be finitely many colors globally. At each vertex at most K colors occur by the uniform menu estimate.

Here is the elementary selection argument, including the part for a merely locally finite set of colors. Choose a vertex v_1, and among its finitely many colors choose one, L_1, attained on an infinite remaining set T_1. Choose v_2 in T_1, and an infinite T_2 subset T_1 minus {v_2} on which edges from v_2 have one color L_2. Continue, using the finite pigeonhole principle at every step. Then for m>n, the edge from v_n to v_m has color L_n. There can be no more than K distinct colors among the L_n: if K+1 distinct ones occurred by some finite stage, any later v_m would have K+1 distinct colors incident to it. One of the finitely many colors L_n therefore occurs infinitely often. Restrict to those v_n. Every edge in this infinite subfamily has that one color, a single ACTUAL open set E.

All obstacles of this subfamily avoid E and all fields equal the initial field there by the physical equality already proved. The compact regular closed set R^3 minus E is the filled union of every pair, with its bounded common-exterior cavities included. Nothing in the color argument identifies the fields in these cavities, removes them, or gives a common admissible inner anchor. This proves exactly part (4), which is a full-fiber necessary condition useful for the downstream attack.

## 8. Final scoped theorem and first unproved implication

Sections 1--7 prove precisely parts (1)--(4) of S1.md under its physical assumptions. The exact scope retains every component of the obstacles and the same fixed coefficient-one plane. The elementary phase-space bound, phase independence, radius existence, and pairwise filled-difference ideas are background. The consequence proved here is a finite menu of actual unbounded common exteriors for the complete fiber, finite actual upper fibers (not only chains), and the uniform-menu reduction of any hypothetical infinite fiber to one fixed pairwise filled hull.

No statement of full-class uniqueness follows. Distinct obstacles can have the same code unless inclusion is known. No actual counterexample to uniqueness or to full-fiber finiteness has been produced. The first missing implication of this new route is control of all actual same-data competitors within one fixed filled-hull class, sufficient to exclude an infinite such class; finite physical inner anchors would suffice but are not constructed. Even full-fiber finiteness would still require excluding a distinct pair.

The older affine/exponential-gap entire-incidence arrow remains unresolved and unexcluded. This proof makes no application of their canonical F/core construction and needs no replay of it. It is a separate structural attack with the original plane throughout.
'''
pr=pr[:pr.index('## 7. Final scoped theorem')]+sec
put('P.md',src+'\n\n'+pr)
req={'statement':s,'proof':src+'\n\n'+pr}
put('req1.json',json.dumps(req,ensure_ascii=False,indent=2)+'\n')
assert (p/'S1.md').read_bytes()==req['statement'].encode()
assert (p/'P.md').read_bytes()==req['proof'].encode()
assert F(12)**2*F(3,5)**3==F(3888,125)
checks={'exact_v2_square_after_removing_pi4_kminus6':str(F(3888,125)),
 'v2_k1_display_only':12*math.pi**2*(3/5)**1.5,
 's_bytes':len(s.encode()),'p_bytes':len(req['proof'].encode()),
 'request_strings_match':True,'finite_mode_or_numerical_pde_claim':False}
put('check.json',json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks))
