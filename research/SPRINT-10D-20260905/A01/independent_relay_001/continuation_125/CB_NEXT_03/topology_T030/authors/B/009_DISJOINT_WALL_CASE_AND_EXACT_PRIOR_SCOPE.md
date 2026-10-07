# B009 — the disjoint-wall case already reduces to a connected nested shell

AUTHOR_RESEARCH. This is a further independent applicability test of M004, using the SAME original hypothetical pair, not a radius variant or an auxiliary geometry. It supplies a complete alternative proof for the case not covered by A004's intersecting-wall support corollary. No independent acceptance is claimed.

## Precise conclusion

Under the original CB hypotheses and actual same-p same-data premise, if Gamma1 and Gamma2 are disjoint, then the two materials are strictly nested. In that case the actual compact defect has support equal to the closure of a CONNECTED true-fluid shell. Handles and knotting do not change this conclusion.

Consequently M004's all-cases connected-support conclusion also follows by combining:

1. A004's support connectedness when the two original walls intersect;
2. the old exclusion of separated complete materials, with exact applicability checked below;
3. the elementary complete-shell argument below.

M004 remains a useful unified whole-source separation proof. This comparison finds no new disjoint-wall construction class excluded beyond these already available ingredients.

## 1. Exact geometry classification, without a sphere or handlebody assumption

Each one-sided smooth original material has

    R3\Gamma_j = D_j disjoint-union G_j,

and BOTH sets are connected by the CB hypotheses, with G_j unbounded. Because Gamma1 is connected and avoids Gamma2, it lies entirely in D2 or entirely in G2.

Suppose first Gamma1 subset D2. The connected unbounded G2 avoids Gamma1, so it lies wholly in the unbounded side G1. Thus D1 subset closure D2. Since D1 is open and the original smooth material is regular open, D1 subset D2. Its closure cannot meet Gamma2: a point of Gamma2 in closure D1 is not in Gamma1, hence would be an interior point of D1; nearby G2 points would then lie in D1, contradicting G2 subset G1. Therefore closure D1 subset D2, with a positive boundary gap by compactness.

If instead Gamma1 subset G2, apply the same connectedness argument to Gamma2. If Gamma2 subset D1, the reverse strict nesting follows. If Gamma2 subset G1, then D1, being connected and avoiding Gamma2, lies either in D2 or in G2. The first alternative would put Gamma1 in closure D2, contradicting Gamma1 subset G2. Hence D1 subset G2, and symmetrically D2 subset G1. The two compact closures are disjoint and positively separated.

These are the only cases. No general-position perturbation, Jordan theorem for a ball, connected interior of a support, or simply connectedness of a torus complement is assumed. Only the original two-side decomposition and the explicitly given connectedness are used.

## 2. The separated case has connected COMMON exterior

This applicability point must be checked before using the separated C088 theorem.

Suppose closure D1 and closure D2 are disjoint. Choose a sufficiently narrow smooth OUTER collar of Gamma2, together with a slightly offset outer surface, entirely disjoint from closure D1. Such a collar exists by compact smooth embeddedness and the positive gap. The offset surface is connected because the WHOLE Gamma2 is connected.

Every point of G1 intersect G2 can be joined to a far point by a path in connected G1. If the path enters the enlarged D2 bounded by that offset surface, replace its portion between first entry and last exit by a path on the connected offset surface. Before the first entry and after the last exit it avoids D2. The replacement also avoids D2 and D1. A starting point inside the outer collar but outside D2 can first move normally outward within the same true collar. This is a path modification in fixed geometry, not a perturbation of a physical obstacle or its data; no finiteness of transverse path crossings is needed.

Thus the common exterior G1 intersect G2 is connected. There are no hidden common-fluid components in this separated case, and K=closure D1 union closure D2 has two positively separated components.

Now C084's COMPLETE old nonempty-hybrid proof applies: choosing the opposite empty local configuration in each of these two K components would make an empty obstacle with the same original far field. It would force the actual original scattered fields to vanish, contradicting |p|=1 on each nonempty whole wall. Hence a same-data pair cannot occupy this separated case.

Alternatively the FULL-read C088 R2 section3 applies with all of its assumptions now actually checked: separated closures and connected common exterior. Its actual normal/trace localization plus the complete original optical theorem gives the same exclusion while retaining all interior resonances. No verdict or unverified generic-connectivity claim is being used.

## 3. The remaining strict shell is connected, even with handles

Without loss of generality, closure D1 subset D2. Define the true-fluid shell

    Omega=D2\closure D1.

A narrow INNER collar of the ENTIRE Gamma2 lies in Omega, by the positive gap. It is connected because Gamma2 is connected.

For any x in Omega, choose a path in the connected OWN exterior G1 to a point outside closure D2. Until its first exit from D2 the path lies in Omega. Immediately before that exit it enters the inner collar of Gamma2. Thus every component of Omega meets this same connected collar. Therefore Omega is connected.

This first-exit proof does not claim that the shell is a product, that the materials are unknotted handlebodies, or that either has genus zero. It uses only actual paths in G1, so it does not cross the inner material or invent a tube.

## 4. The actual support is exactly the shell closure

Strict nesting makes G2 the entire common fluid and its unbounded component. Actual same-data equality gives U1=U2 on G2. The mathematical zero-extension difference is exactly

    V=U1 on Omega,
    V=0 on D1 and on G2,

with the physical zero traces on Gamma1 and Gamma2 and the original source jumps retained. Since U1 is the actual coefficient-one-p response on connected G1, it cannot vanish identically on ANY open subset of Omega. Hence every point of Omega belongs to support(V), while no point outside closure Omega does. Therefore

    support(V)=closure Omega,

which is connected by section3. With reversed nesting, the same proof uses -U2. This proof neither requires a simple shell eigenvalue nor eliminates any direction of its entire resonant kernel.

## 5. Exact usefulness comparison

C084 alone states connected K for connected original materials, not connected support. That distinction in M004 is correct. Nevertheless, for the DISJOINT-WALL CB case, the old separated-material exclusion plus the preceding topology forces strict nesting, where support connectedness is immediate from the actual shell field and source nontriviality. For the INTERSECTING-WALL case, A004 already supplies the conclusion.

Thus M004's whole-source cutoff argument reorganizes and unifies the two cases; it does not uncover an additional independent-device construction option that C084 had left available in this class. Its construction warning remains accurate only at its literal qualitative strength: disjoint compact support pieces of the EXACT actual defect are impossible. Seam joins, connected supports with disconnected interiors, and arbitrarily small nonzero connecting response are not excluded.

No new original-p pair or useful nonlinear construction step follows. B006–B007 still identify the first unsupported physical step: a source-specific restriction on, or realization of, the complete resonant two-wall matching system. General support topology has not supplied that step.

## Dependencies and reproduction

Dependencies used here are the complete C084 v2 statement/proof (especially Lemmas2–4 and the nonempty-hybrid argument), the FULL C088 R2 separated theorem only as an alternative cross-check, and ordinary smooth collar/connected-open-path facts with their uses explicitly given. A004 is used only for the intersecting-wall case when comparing the final all-cases conclusion; the disjoint-wall proof above is independent of A004's whole-wall inclusion.

Reproduce the three geometry cases, the fixed-geometry collar detour, the actual-p empty-hybrid contradiction, and the nested-shell first-exit argument. No external source, source partition across a handle, common-material deletion, new mode cutoff, physical extension through solid, actual monodromy, or geometry scan is used.
