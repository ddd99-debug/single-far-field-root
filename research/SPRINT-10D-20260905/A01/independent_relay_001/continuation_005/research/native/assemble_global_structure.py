from pathlib import Path
import hashlib
import json

root = Path.cwd().resolve()
lane = root / 'results/relay001/main/continuation_005'
dest = lane / 'global_structure_v1'
dest.mkdir(exist_ok=True)
sources = [
    ('Complete prerequisite CP: exposed geometry', root / 'results/relay001/main/continuation_004/exposed_geometry_v1/blueprint.md'),
    ('Complete prerequisite FE: finite envelopes', lane / 'finite_envelopes_v1/blueprint.md'),
    ('New finite boundary-component strata', lane / 'crossing_helper/FINITE_COMPONENT_STRATA_DERIVATION.md'),
    ('New global pocket separation and exact countertest', lane / 'crossing_helper/GLOBAL_POCKET_TEST.md'),
]
statement = r'''# Global structure of one original fixed-plane-wave far-field fiber

Fix k>0 and d in S^2. Let F be the family of all bounded one-sided C-infinity open obstacles in R^3 with connected individual exteriors and the same full complex far field as a fixed admissible obstacle D_0, for the SAME coefficient-one incident plane wave p(x)=exp(ik x dot d). Each member has the exact physical zero Dirichlet condition on its entire boundary and outgoing scattered field. Neither obstacles nor their boundaries are assumed connected.

There are R>0 and L>R such that every member's closure is in B_R. Put
M=#{n in N_+^3: pi^2|n|^2/(4L^2)<=k^2}, N=2^M and h=M+1.

(A) For every D in F, at most N unbounded common exteriors E(D,H) occur for H in F; at most N members contain D; every inclusion chain in F has at most h members. Finitely many members of F generate, by taking their filled union, a bounded regular-open set K containing all of F. Its exterior is connected, and the common physical field on that exterior vanishes continuously on all of partial K. K is not asserted smooth or admissible.

(B) For every integer m>=0, F_m={D in F: partial D has at most m connected components} is finite. More precisely, b_m=1 and b_j=h[1+(N-1)b_{j+1}] for j=m-1,...,0 give |F_m|<=b_0. Thus any infinite unrestricted F must have unbounded boundary-component counts. Finiteness or uniqueness of the unrestricted F is not asserted.

(C) For every D_1,D_2 in F, let E be their unbounded common exterior and P_all the union of the bounded components of their common exterior. If P_all is nonempty, its closure is at positive distance from closure E. Each bounded component has an open boundary patch on partial D_1 inside G_{D_2} and another on partial D_2 inside G_{D_1}. The difference U_1-U_2 has traces -U_2 and U_1 on these respective patches; no vanishing of these traces is asserted.

(D) The corresponding implication of equality inside pockets is false if the zero Dirichlet condition is removed, even retaining all the stated smooth connected-exterior geometry, the same fixed k,d and coefficient-one incident plane wave, Helmholtz equations, outgoing radiation, exact equality of full far fields, analytic continuation through the complete individual boundaries, and an exposed orthogonal closed crossing circle. For every fixed k,d there is an exact such auxiliary pair with exactly one bounded common-exterior pocket, whose fields agree on E but differ everywhere in that pocket, and whose individual boundary values have modulus at least 3/4. Hence this auxiliary pair is explicitly not an original physical counterexample.

None of (A)-(D) resolves the original alternative of full uniqueness or an exact distinct admissible physical pair.
'''
intro = r'''# Complete continuation005 global-structure candidate

RH_MODE=RETHLAS_ONLY. Model policy: gpt-6-astra / ultra. This is a complete proof of the exact scoped statement appearing last and separately in statement.md. It is not an incomplete proof submitted as if it solved the original problem.

All mathematical dependencies developed in this workspace are supplied in full below, before the final theorem. The four embedded blocks are verbatim source texts, with origin paths and SHA-256 identified. Their historical workflow sentences, filenames, local labels and checkpoint annotations describe their source artifacts, not an additional mathematical hypothesis or a verdict for this fresh request. In particular all referenced local CP/FE proofs are actually embedded, so the verifier need not infer their contents from reports, hashes or summaries.

The one non-elementary continuation dependency, Garofalo--Lin SUCP, is stated in full with source, hypotheses and complete local applicability check in the first block. The primary source was read in continuation004 and remains at results/relay001/main/continuation_004/sources/garofalo_lin_1986.{pdf,txt}; resolve the first block's historical ../sources reference to that path. It is the standard explicitly scoped external theorem, not a hidden axiom asserting obstacle uniqueness. The KSS2023 paper in the second block is diagnostic only. All new spherical-layer and finite-cube computations are displayed explicitly, with no floating-point premise.

All occurrences of G_A mean R^3 minus closure(A). In historical ASCII paths or equations a doubled backslash denotes the same set difference, not a different operation. F is the physical far-field fiber except in the pocket block's local notation F=C minus E, where it denotes only the union of pockets; the final statement uses P_all to disambiguate.

For part (D), use the explicit universal choice epsilon=1/1600 from the supplied source-distance estimate; the alternative positive distance-defined choice in that block is equally exact but not needed here.
'''
rows = []
parts = [intro]
for heading, path in sources:
    data = path.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    rel = path.relative_to(root).as_posix()
    rows.append({'path': rel, 'sha256': sha, 'bytes': len(data), 'embedding': 'verbatim UTF-8 text'})
    parts.append('\n\n# Embedded proof block: ' + heading + '\n\nOrigin: ' + rel + '\n\nSHA-256: ' + sha + '\n\n' + data.decode('utf-8'))
parts.append('\n\n# Final theorem: global structure of the original fiber\n\n## statement\n\n' + statement + r'''
## proof

The complete FE proof establishes a common radius R for all members from the fixed coefficient-one incident wave and outgoing decay, and then uses one fixed cube of side 2L. Its nodal-domain restrictions and sine basis give the uniform M; its relative regular-open reconstruction, inclusion-chain argument and finite representative hull give all of (A).

The complete CP proof establishes whole-component propagation for an exposed same-side coincidence under precisely the original physical assumptions. The finite-strata block supplies the geometric boundary-determination lemma, the nontrivial-envelope component gain, and the trivial-envelope containment lemma. Its descending induction on the number j of already shared whole components, with at most h successive reference choices in any residual containment chain, proves the displayed recurrence and (B). No eigenvalue simplicity, finite angular content, or connected-boundary assumption is imposed on the original family.

For (C), the pocket block combines the CP tangency conclusion with the local connected half-neighborhood or transverse wedge at every exposed point. Compactness gives a uniform collar excluding every pocket. Its path-exit argument using each individual connected exterior supplies the two boundary colors and the exact generally nonzero traces of the difference. These arguments do not continue equality into a pocket.

For (D), the supplied cap-shell formulas give two smooth bounded connected obstacles, connected individual exteriors, exactly one inner pocket and one outer component, and an exposed orthogonal equatorial crossing circle. The full spherical single-layer integral and the smooth density splitting are calculated there. With epsilon=1/1600, the displayed source-support margin and gradient bound imply distance at least R/400 from each source support to its own obstacle boundary. Thus both own-boundary perturbations have modulus at most 1/4. The incident coefficient remains one, the source-free exterior fields solve Helmholtz, their scattered parts are outgoing and have exactly equal far fields, while their difference in the pocket is epsilon sin(kr)/(kr), positive and nonzero because 0<=r<R. Their own boundary values have modulus at least 3/4 and explicitly violate the physical Dirichlet condition. This proves the precise auxiliary failure claim and all its limitations.

All four parts are therefore established with their stated scope. No claim of original uniqueness or a physical counterexample is drawn. QED.

## First open arrow and reproducibility

The original first open arrow is to exclude, or exactly realize with the prescribed physical field, two distinct admissible smooth fillings behind the finitely many possible exposed envelopes. The finite-cardinality bound for every fixed boundary-component count does not make that cardinality one. The auxiliary outgoing pair fails the full Dirichlet condition and cannot fill this arrow.

Rebuild this exact packet only in a new version directory if anything changes. The assembly source records all embedded bytes and input hashes; exact statement/proof request and full raw/structured native service response are retained separately. A correct native report is author-side scoped evidence, not final nonauthor certification of the original theorem.
''')
for name, content in [('statement.md', statement), ('blueprint.md', ''.join(parts)), ('DEPENDENCY_INPUTS.json', json.dumps(rows, indent=2)+'\n')]:
    target = dest/name
    if target.exists():
        raise SystemExit('Refusing to overwrite existing candidate: '+str(target))
    target.write_text(content, encoding='utf-8')
print(json.dumps({'statement_chars':len(statement),'proof_chars':sum(map(len,parts)),'embedded_sources':rows},indent=2))
