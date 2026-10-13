# B2 one-page frontier — actual wall source and physical propagation

Candidate only, no native submission. Scope: original unit-plane exterior
field U on its complete connected actual G, C-infinity one-sided zero wall.
No field continuation through material and no wall analyticity assumed.

With q=partial_nu U, nu into fluid, H=div nu and t>0 fluid distance,

    U=tq-Ht^2 q/2+t^3[(H^2+|A|^2-k^2)q-Delta_Gamma q]/6+O(t^4),
    K=Im(conj(q) grad_Gamma q),
    J_parallel=t^2 K+O(t^3),   J_nu=-t^3 div_Gamma K/3+O(t^4).

Physical consumer: K cannot vanish identically on ANY nonempty relatively
open wall patch. Otherwise choose a smaller patch with q nonzero (zero q on
an open patch is already forbidden by Cauchy uniqueness). K=0 makes q have
constant complex phase there. The corresponding real component of U has
zero Dirichlet and Neumann data, hence is zero in connected actual G.
Along rays/sequences at infinity its unit plane term is order one, whereas
the scattered field is O(1/r), a contradiction.

An additional finite-jet consequence is being made precise: at every boundary
point the complex tangential jets of q must have real rank two. If all lie
in one real line, one fixed real component has zero full boundary jet;
the real Fermi Helmholtz recurrence gives zero full field jet, contradicting
C044's finite boundary order lemma. This works on a smooth wall without
convergence of its jets and has a finite-order uniformization on compact walls.

At an exposed transverse curve, equality on the actual common exterior gives
matching jets; the common gradient is parallel to both distinct normals,
hence q1=q2=0 on the curve. In wall coordinates (s,r), r=0 the curve, write
q=sum_{j>=1} a_j(s) r^j formally. A two-phase determinant must survive among
the tangential derivatives of these a_j. Even zero K on the whole curve is
automatic and is NOT the needed open-patch zero.

FIRST UNPAID ARROW: obtain a real closed transport/compatibility relation
from the complete two-wall geometry that forces all these surviving
determinants to vanish, or forces K=0 on a two-dimensional open wall patch.
C055 explicitly prevents replacing smooth common edge jets by an analytic
full-neighborhood field. C076's successful safe-fluid propagation needs a
specific closed restriction space; no such space follows here yet.

Sources actually used: C044 P finite-order lemma and exposed-curve proof;
C055 P §§1–11; C076 P §§1–7. Full read scope is in SOURCE_LEDGER.md.
