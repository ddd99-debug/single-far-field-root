# C146 input013: test the same source-period control on an actual post-contact target strip

AUTHOR_RESEARCH extension of input011/012, not a new arrival theorem. This remains the same fixed-t target family (s_target=0), not a new physical geometry or independent loading.

For target Y=(A_t,B_t,0) in the source null frame, assume Re A_t>0 and Re B_t<=0. The selected Q curve just after the known endpoint has these inequalities (check the exact branch); this is not only Y_*.

Set B=b-B_t and q=(a-A_t)B+s^2. On the actual source T_A, Re b=x>0 and Re B=x-Re B_t>0, so B never vanishes. The q-preserving homotopy is
 (a,b,s)->(a+(1-lambda^2)s^2/B,b,lambda s).
The relevant quadratic is
 Q(s)=Re(s^2/B)+(Im s)^2/x.
Writing B=X+iY0, s=u+i v, its real matrix has entries
  X/|B|^2, Y0/|B|^2, 1/x-X/|B|^2,
and determinant
  (X/x-1)/|B|^2 = -Re B_t/(x|B|^2)>=0.
Its first diagonal entry is positive, so Q>=0. Hence the homotopy stays in T_A; on the root cover it fixes w. At s=0, choose sqrt(B) from Re B>0, put z=w/sqrt(B), then a=A_t+z^2. The z-domain Re(z^2)>-Re A_t is the same contractible strip form, and the b-domain is the right half-plane. This would pay contractibility on this entire target strip.

The complete primitive formula in input012 should extend by replacing the denominators b by B=b-B_t, taking E(q,b,s)=e(A_t+(q-s^2)/B,b,s), and keeping B_t constant in SOURCE derivatives. The source metric and volume remain unchanged. Verify this replacement explicitly, including the actual source-field domain. It would give EXACT zero for compact CLOSED root-lifted complete Green periods supported wholly in the paid tube for each such target, with no invented norm bound.

This is potentially a nonlocal control of a specified class of actual source terms, but only after proving an actual arrival or correction chain belongs to that class. Use it on the current full arc/surgery construction. Unpaired root edges, D caps outside T_A, a target-family Cauchy class escaping through the tube boundary, and old G faces remain outside this automatic conclusion. Do not call the vanishing of an abstract possible cycle a proved small arriving R. If the chain membership is precisely the unresolved arrow, state it and do not count the strip as a new zero-Q domain.

