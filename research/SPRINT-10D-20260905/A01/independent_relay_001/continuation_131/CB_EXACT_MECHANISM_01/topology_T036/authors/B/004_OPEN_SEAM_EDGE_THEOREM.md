# B004 — actual open handoff edges: no tangent exit, normal zeros, rational angle

AUTHOR_RESEARCH carrying restriction for refined J036/v1, arbitrary bounded-cell rows. This is not an assumed matched state or a CB terminal theorem. The underlying finite-order/tangent-sheet technique is reused from the fully read C033 proof; targeted/world novelty UNKNOWN.

## Precise conditional statement

Let D and SD be the actual donor pair in J036. Suppose a proposed lawful smooth CB target T has an entire own-exterior field V with original coefficient-one p, outgoing remainder, homogeneous Helmholtz equation and complete zero wall. Suppose the exterior output row is (1,0). This statement tests necessary conditions for such a proposed transplant; it does not construct T or V.

Let P be a nonempty open patch of Gamma_D, contained strictly in G_SD and G_T. It is a genuine availability handoff: on its D-fluid side the cell field is alpha U+beta U_S with alpha nonzero, and on its D-material side the cell field is gamma U_S. Both full Cauchy traces match. Take an edge point z in closure(P) intersect Gamma_T, still strictly in G_SD. Assume the local cell geometry has this handoff up to z, and no third physical/image wall intrudes. P accumulates at z through relatively open subsets of Gamma_D inside G_T.

Then Gamma_D and Gamma_T cannot be tangent at z. At a regular connected transverse edge C of this type:

1. the actual full complex normals q_D and q_T both vanish at every point of C;
2. theta=arccos(nu_D dot nu_T) is a constant element of pi Q intersect (0,pi) on C;
3. the edge has no independent free line source when the complete field satisfies the stated matching and zero-wall conditions. This absence of a line source does not remove requirements1–2 or establish existence.

No eigenspace simplicity, analytic donor wall, chosen free density, finite-mode truncation or second incident wave is used. Simultaneous contact with Gamma_SD, rough/cuspidal seam endpoints and entire closed seams are not covered by this regular-edge statement.

## Proof: actual field at the handoff

The full source equations, with nu_D from D into its own fluid, are

    (beta−gamma) U_S=0,
    alpha q_D+(beta−gamma) partial_nu_D U_S=0 on P.

Actual-source non-silence (B002, whose proof is self-contained) and alpha nonzero give beta−gamma nonzero. Thus U_S=0 on P and U=b U_S on the adjoining overlap component, where b=(gamma−beta)/alpha is nonzero. Here proportionality follows by zero-Cauchy local continuation, not by a value-only test. Also gamma cannot be zero: otherwise V=0 on an open subset of the connected true G_T, so V would vanish in that entire exterior, contradicting p+O(1/r).

Consequently V=gamma U_S on both sides of P. Near z, U_S is analytic on a full ambient ball since z lies strictly in G_SD. The actual V is analytic on the connected target-fluid half-neighborhood. It equals gamma U_S on a nonempty open part there and hence throughout that half-neighborhood. In particular V vanishes on P, and U_S vanishes on the full local target wall by taking true-fluid limits. This supplies an actual analytic continuation through the target wall locally; no such continuation was presumed for U or for arbitrary material.

## Proof: a tangent endpoint is impossible

Suppose the two smooth walls are tangent at z. Use target-wall coordinates to write Gamma_T as z3=f(s), with G_T on z3>f(s), and Gamma_D as z3=g(s), both tangent at0. The relatively open part P inside G_T gives an open set A of base points accumulating at0 on which g(s)>f(s) and V(s,g(s))=0.

Choose a real component of V nonzero on every open subset of its connected own exterior. Re V itself suffices: at x=(2pi N/k)d, Re V=1+O(1/N). The C033 finite-boundary-order lemma applies to Re V on its actual smooth zero wall Gamma_T. Its complete tangent-secondary-sheet lemma then forbids this accumulating open A. Both orientations of the original donor normal are covered because the graph orientation was chosen from the TARGET fluid side. No cone or lower bound on the gap is imposed. Hence tangency is impossible.

For clarity, the exact carrying lemma is: a real nonzero Helmholtz solution smooth up to and zero on a one-sided C-infinity graph has finite vanishing order at every boundary point; it cannot also vanish on an open portion of a second smooth tangent graph lying in its true fluid side and accumulating at that point. C033 proves finite order by a signed Rellich/frequency identity after harmonic lifting to dimension4, then proves the tangent claim by a flat divided-difference jet and a harmonic-polynomial recursion. The complete statement and proof were read in results/c018_topology/T030/candidate002/dependencies/C033_COMPLETE.md, SHA256 to be recorded in READ_SCOPE. No historical verdict or external GL86 theorem is imported.

## Proof: transverse edges carry actual normal zeros

At z in a transverse edge, U_S is analytic through both surfaces. It vanishes on a relatively open Gamma_D sheet approaching z and on the full local Gamma_T sheet. The tangential derivative limits therefore annihilate both distinct tangent planes. The complex gradient at z must be normal to both, hence grad U_S(z)=0. From U=b U_S in the adjoining actual overlap and V=gamma U_S in the actual target fluid, taking own-fluid limits gives

    q_D(z)=0,   q_T(z)=0.

This is a vanishing condition along the entire actual edge, not a freely imposed interface trace. It is consistent with open-patch non-silence because an edge is one-dimensional.

## Proof: rational constant angle, with all jets retained

At an edge point choose a nonzero real component of the analytic U_S and let P_m be its first nonzero homogeneous Taylor polynomial. Such a finite order exists by analytic nontriviality; no wall analyticity is needed. It is harmonic because (Delta+k²)U_S=0, and it vanishes on both tangent planes by the two smooth zero-sheet traces. Its order is at least2 by the gradient calculation.

Let t be the coordinate along the planes' intersection and write P_m=sum_j t^j p_j(x,y). For the largest j with p_j nonzero, harmonicity gives Delta_(x,y)p_j=0; the higher coefficient p_(j+2) is absent. The two zero planes force p_j to vanish on their two lines in the transverse plane. A nonzero real homogeneous planar harmonic polynomial is rho^n(A cos(n phi)+B sin(n phi)), n>=1. Two distinct zero lines have an angle in pi Q. Thus theta/pi is rational (reversing a material normal replaces an angle by its supplement). Along a connected smooth edge theta is continuous; a connected subset of the rational multiples of pi is a singleton. Hence theta is constant. There is no assumed common vanishing order or truncation of the complete field.

## Complete weak source bookkeeping at an edge

For finitely many piecewise smooth cell faces meeting along such regular edges, assume the physical fields extend smoothly from their own cells with bounded first derivatives locally, value traces match, and normal traces match with a consistent normal. The glued field belongs to H1_loc in G_T. Integrate the weak equation cell by cell after removing an epsilon tube around the edge. Face terms cancel by the full trace conditions. The artificial cylindrical surface has area O(epsilon) on a compact edge segment; bounded fields/gradients and a fixed smooth test function make its contribution tend to zero. Thus no codimension-two delta or derivative of delta survives.

At the target wall the Dirichlet zero extension W_T is H1_loc and satisfies L W_T=q_T delta_GammaT; the same tube argument leaves no extra edge source. This is a proof for regular finite-cell geometry. It does not justify arbitrary multiplication of weak conormal densities by indicator functions or an unproved smooth rounding.

## Practical meaning and first open arrow

A regular handoff cannot be terminated by a smooth tangent graft of an old wall to the target wall. A transverse termination needs a real closed or otherwise fully accounted edge lying in the ACTUAL complex zero set of q_D, a constant rational angle, full proportional donor Cauchy data on the adjacent open handoff patch, and all remaining target walls zero. If the relevant actual q_D has no such curve, this type of endpoint is excluded; no assertion about its zero set is invented here.

First open arrow: construct or exclude, for the actual J036 original-plane response, a hidden proportionality component with a complete finite set of such admissible exits and a globally lawful distinct target. The edge restrictions do not solve this arrow, and they do not imply whole-CB uniqueness.
