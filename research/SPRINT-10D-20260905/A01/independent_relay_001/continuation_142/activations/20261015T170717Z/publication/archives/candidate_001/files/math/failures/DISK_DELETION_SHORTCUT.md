# False shortcut: connectedness after disk deletion

This is an exact countercheck of a possible topological shortcut, not a
counterexample to T_ell or to the actual scattering problem.

Let O={(x,y,z):x^2+y^2<1, -1<z<1}, a connected open cylinder in R3, and
let Sigma={(x,y,0):x^2+y^2<=1}, a closed disk. Then

    O\Sigma=(O intersect {z>0}) union (O intersect {z<0}).

Both sets are nonempty and open, and a continuous path between them would
have a z=0 point by the intermediate value theorem. Thus O\Sigma is
disconnected. An invertible linear map gives the identical countercheck
for an elliptic disk. Consequently the prolate line-segment deletion
argument cannot be transferred to the triaxial/oblate focal disk.

Repair used in PROOF sections 7-8: compare only O_infinity, prove the
accessible wall nonempty and relatively clopen, then obtain its actual
containment in the reference wall before using positive distance and the
original connected-boundary hypothesis. No hidden-fluid equality is used.
