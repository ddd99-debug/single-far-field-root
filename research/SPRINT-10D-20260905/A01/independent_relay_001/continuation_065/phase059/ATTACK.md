# Hostile physical test and executed repair

AUTHOR_RESEARCH, outside req1 S(A-B). No inherited verifier verdict. This note tests the first unsupported export of the exact chamber argument; it neither constructs a pair nor refutes the scoped theorem.

## 1. What exact symmetry contributes

For any smooth zero wall Gamma of an actual field U and any smooth real vector field b, differentiating the zero trace tangentially gives the exact boundary formula

  (b dot grad U)|Gamma = (b dot nu) alpha, alpha=partial_nu U.

The proof of S uses b=a cross(x-o) tangent to EVERY chamber boundary. Replacing that condition by approximate symmetry introduces the displayed nonzero load. It is not a lower-order error that can be discarded before controlling an eigenspace. In particular L need not map H_0^1 eigenfields to H_0^1 eigenfields on a perturbed chamber.

## 2. An actual unit-plane translated-ball test, all modes retained

Keep arbitrary original k,d. Set a=d and o=0. Choose unit e perpendicular to d, f=d cross e, a positive physical radius R, and c=epsilon e with any epsilon>0. Let D_c=B_R(c). This is one original-admissible obstacle, with its complete physical response

  U_c(x)=exp(ik c dot d) U_0(x-c)=U_0(x-c),

where U_0 is the ACTUAL whole-boundary response for the centered ball B_R(0). The equality follows from direct translation of the Helmholtz equation and uniqueness; c dot d=0 means the incident term is STILL exactly exp(ik x dot d), not rescaled. The scattered field is s_0(x-c), outgoing, and the complete far field is exp(-ik hat_x dot c) f_0(hat_x). All modes are included; no series is truncated or numerically fitted.

At x=c+R nu on the old boundary, U_c=0 and

  [d cross x] dot nu = epsilon f dot nu,
  L U_c = epsilon (f dot nu) alpha_c(nu).                       (T1)

Here alpha_c is the full actual normal response. It cannot vanish on any open boundary patch. If both its zero Dirichlet data and normal data vanished on such a patch, extend U_c by zero just across that patch into the ball. Green's identity has no local boundary distribution there; the extension is a weak constant-coefficient Helmholtz solution. Interior elliptic regularity and analyticity then make it zero in a full neighborhood, and continuation in the connected actual exterior makes U_c zero there. That contradicts its unit plane plus outgoing asymptotics. This is a local zero-extension test with BOTH zero Cauchy data, not permission to extend a general physical field through a solid.

On either nonempty open hemisphere f dot nu>0 or f dot nu<0, (T1) is therefore nonzero somewhere. Thus L U_c does NOT have zero whole old-wall trace for any epsilon>0, however small. The obstruction is present in a genuine complete physical response, with no change in incidence or missing interaction. This proves failure of the proposed domain-preservation inference, not nonexistence of near-symmetric two-wall pairs.

## 3. Exact outgoing old-wall repair and its downstream value

Try the natural repair: subtract the actual outgoing response E_{D_c}[g] with WHOLE boundary load

  g=(L U_c)|partial D_c=epsilon(f dot nu) alpha_c.

Because a=d, Lp=0. Hence L U_c=L s_c is outgoing (differentiate the smooth angular outgoing expansion) and solves Helmholtz on G_{D_c}. It has exactly the load g. Uniqueness of the full outgoing Dirichlet problem gives

  E_{D_c}[g]=L U_c  on ALL G_{D_c}.

The corrected expression L U_c-E_{D_c}[g] is identically zero, including on every proposed target surface in that exterior. This is an executed exact repair, not a guessed small correction: preserving the old wall this way removes the entire differentiated field. It supplies no independently controllable target trace and no new rotation-invariant chamber. It does not imply that other coupled real-wall corrections are impossible.

For an oblique a the same subtraction retains the differentiated incident field Lp, a polynomial times the original plane. Treating it as the original unit plane would be a prohibited auxiliary-incidence substitution. No such substitution is used.

For either raw derivative or its correcting response, extension by zero through the old ball retains

  <(Delta+k^2)w_ext,phi>=integral_partialD[partial_nu w phi-g partial_nu phi].

In particular the double layer with g in (T1) remains until the two ACTUAL responses are subtracted. No far-field moment erases it. The current note uses the exact whole-boundary response, not samples.

## 4. Aligned and nonsymmetric endpoints

For exact aligned chambers, S forces two independent REAL rotation-invariant Dirichlet eigenfields, not just a degeneracy in m and -m. This does not specify their complex amplitudes or make their entire outer normal trace equal the actual exterior plane response. Even a realized closed-domain degeneracy leaves that physical matching obligation.

For nonsymmetric chambers the missing implication is different: no finite-dimensional invariant action of L is supplied. The translated-ball calculation pinpoints its actual boundary defect. There is no quantitative small-defect absorption estimate uniform over chamber geometry or eigenvalue multiplicity in this phase. The finite-stage theorem excludes the stated rotational family but does not close general nested or contact ambiguity.

## 5. Decision after the tests

The selected exact mechanism survives all tests within its hypotheses and has a concrete nonconfocal application. Its export through approximate symmetry fails at (T1), and the natural outgoing repair was executed and shown to contribute no new target degree of freedom in the aligned test. Stop this finite stage after the fresh review and preservation. Do not launch another phase. One recommended later task, if separately authorized, is to test full outer-normal matching in an ACTUAL aligned rotational chamber with two invariant eigenfields; eigenvalue tuning alone must not be treated as that match.
