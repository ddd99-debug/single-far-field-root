from pathlib import Path
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
s=r'''# Nonlinear atom-imbalance repair test (post-request author derivation)

This argument was NOT in req1 and is not covered by its verdict. It is a complete author calculation used to decide the next route, not a claimed independently accepted theorem. It concerns the actual finite-parameter repair of the constructed physical field, with the same fixed k,d. It does not classify general outgoing fields or the old canonical six-control families.

Allow independent complex atom coefficients A,B and independent complex regular/outgoing radial coefficients C,S:

 U(x)=A exp(iz)+B exp(-iz)+(C sin r+S exp(ir))/r,
 r=k|x|, z=k d dot x.

The regular incidence and outgoing part are exactly

 q=A exp(iz)+B exp(-iz)+C j0(r),  s=S exp(ir)/r.

All sources remain inside a wall enclosing 0. This is a real nonlinear change of the actual incidence/field, not a projected finite residual. The question is whether varying these coefficients AND the whole real walls can isolate A=1,B=C=0 while retaining a compact zero wall.

Suppose A and B are not both zero and that a nonempty compact smooth connected two-dimensional boundary component Sigma, avoiding 0, has U=0 everywhere. Put a=A+B, b=i(A-B) and R(r)=(C sin r+S exp(ir))/r. Regard complex numbers as vectors in R^2, and let L be the real 2 by 2 matrix with columns a,b. The plane part is L(cos z,sin z).

First r cannot be constant on all of Sigma. If it were, Sigma would be both open and closed in the connected sphere r=r0: the inclusion is a local diffeomorphism between two-dimensional embedded manifolds with the same tangent spaces, and compactness gives closedness. Thus Sigma would be that whole sphere. Its z values cover [-r0,r0], so A exp(iz)+B exp(-iz) would be constant on an interval. Twice differentiating shows that constant is zero, and independence of exp(iz),exp(-iz) then gives A=B=0, a contradiction. Since Sigma is connected and r is a nonconstant continuous function, its image contains a nonempty open interval I. No regularity or convergence of a boundary Taylor series is needed here.

If |A|!=|B|, L is invertible. Indeed its determinant is Im(conj(a)b)=|A|^2-|B|^2. For every r in I, some point of Sigma with that radius yields

       |L^{-1}(-R(r))|^2=cos^2 z+sin^2 z=1.

The left side minus one is real analytic in r on all (0,infinity). Vanishing on I makes it zero for every positive r. But R(r)=O(1/r) as r tends to positive infinity, so the left side tends to zero, contradiction. Thus any such whole compact wall forces |A|=|B|.

For nonzero balanced A,B there is a unit complex number eta such that eta^{-1}[A exp(iz)+B exp(-iz)] is real for every real z (write A=rho exp(i alpha), B=rho exp(i beta) and eta=exp(i(alpha+beta)/2)). On the zero wall, Im(eta^{-1}R(r))=0 for all r in I. Real analyticity in r extends this to every r>0. Since

 r R(r)=S cos r+(C+iS) sin r,

independence of cos and sin implies eta^{-1}S and eta^{-1}(C+iS) are real. Consequently the ENTIRE exterior total field eta^{-1}U is real. The actual q_t from req1 is the balanced instance A=B=t/2, S=t, C=1-it.

The proposed amplitude-imbalance repair therefore fails at an exact first physical condition: when |A|!=|B| and at least one plane atom is nonzero, there is NO whole compact smooth zero wall at all in this field class. Changing both real walls cannot repair it. At a possible point where A=B=0 this argument imposes no atom condition, but the pure-plane endpoint A=1,B=C=0 still cannot occur with a wall. Thus passing through the purely radial locus cannot rescue a path to the endpoint while staying in this class.

This is stronger than merely observing two atoms in the selected q_t: it executes the natural nonlinear coefficient repair, permits arbitrary complex radial coefficients and arbitrary actual wall geometry, and identifies whole-trace failure before any same-far-field pair issue. Its limitation is equally concrete: a nonradial outgoing field gives an angularly varying replacement for R, so the one-variable ellipse identity no longer applies. The old full canonical W has those nonradial modes; this calculation supplies no obstruction to it.

What the tested mechanism leaves open is an actual coupled, nonradial, at least two-real-dimensional common-field construction that reaches the one-atom coefficient-one incident field (or an argument excluding every such pair). No universal atom-balance law has been proved. The exact scalar example refutes angular L2 smoothing; the explicit imbalance calculation blocks its own repair. It does not justify assuming a third obstacle, dropping surface sources, or restricting the original obstacle class.
'''
(p/'ATTACK.md').write_bytes(s.encode('utf-8'))
print('ATTACK.md written')
