# B003 — actual residual DtN input does not yet escape the paired polar

AUTHOR_RESEARCH. FULL read of M006_RESIDUAL_ADJOINT_ACTUAL_SOURCE_TEST.md.
This note checks that new shared input against B002, rather than substituting
an arbitrary beta or an independently chosen source into the polar.

## 1. Exact signs and normalization

Write c=k/(16 pi^2), Lambda_B=L_B+i K_B, and let f=U_A|Gamma_B.
In G_B only, w=U_A-U_B=P_B f has full far field F=F_A-F_B.
The residual-generated incident is the SAME H_F used in B002. Its exact
actual B response is

    V_B=(8 pi^2 i/k)(conjugate(w)-P_B(conjugate(f))).

This difference has the incoming part of H_F and zero whole B trace. The
remaining scattered part is outgoing. Taking the material-outward normal,

    a_B=(8 pi^2 i/k)(conjugate(Lambda_B f)
                           -Lambda_B conjugate(f))
       =c^(-1) K_B conjugate(f).                        (3.1)

Thus the b_B in B002's polar is ACTUALLY

    beta=Im(K_B conjugate(f)/(c conjugate(q_B)))        (3.2)

on each nonzero-q_B patch. Both q_B and f depend on the original same-p
two-obstacle problems. This is not a free multiplier function.

At full real B-stationarity, the real part of the ratio in (3.2) is zero.
Equivalently, wherever the ratio is lawful,

    K_B f=-i c beta q_B.                               (3.3)

The radiation operator has the full identity K_B=c T_B* T_B and is positive;
it is smoothing, not coercive in a strong trace norm. It is not replaced by
its principal symbol or a finite matrix.

## 2. Retained actual-source moments

Put b=Im(conjugate(q_B) f). Direct shell Green and outgoing radiation give

    integral b=c ||F||^2.                              (3.4)

If (3.3) is meaningful globally with integrable products, pairing with
conjugate(f) yields

    integral beta b=-||F||^2,
    integral (1+c beta)b=0.                            (3.5)

Indeed Re[-i c beta conjugate(f)q_B]=-c beta b. This verifies the minus
sign in M006. If q_B has zeros, (3.1) and stationarity Re(q_B a_B)=0 are the
global equations. One cannot divide there or silently treat (3.5) as a global
identity for a smooth beta. In that case the patch polar in B002 and the
un-divided complete equation are retained separately.

The B-wall polar is grad beta=mu grad arg(q_B), mu<=0. It constrains a
DERIVATIVE. Equations (3.4)–(3.5) constrain signed weighted values and give
no sign for b at individual wall points. They consequently do not imply a
violation of that derivative condition. This is a specific failure of the
proposed sign closure on the actual source equations, not a counterexample
using a freely chosen b,beta or an arbitrary positive operator.

The missing implication would need a new inequality for this exact
source-dependent f,q_B,K_B, controlling (3.5) under variable phase lock.
Neither positivity of K_B nor the integrated positive sign in (3.4) supplies
such an inequality. Replacing b by a positive density or imposing a lower
bound on beta would add hypotheses not present in the original object.

## 3. Constant lock is not variable lock

M006 confirms the same constant-patch Cauchy argument stated in B002 section5.
It is explicitly OLD. It excludes a constant beta on an open nonzero-q patch
at a nonzero stationary residual, using H_F=O(1/r) versus the original plane.
It gives no equation identifying V_B with i beta(x) conjugate(U_B) in a fluid
region when beta varies: multiplication by beta changes the Helmholtz PDE.
That attempted extension is false as a proof step and is not used.

## 4. The paired condition remains physical and open

The A-wall still has its own actual a_A from the same H_F and q_A from p.
No physical U_B is evaluated in its material to infer its value on Gamma_A.
The two polar conditions are

    grad b_A=mu_A grad arg(q_A), mu_A>=0,
    grad beta=mu_B grad arg(q_B), mu_B<=0,

on their respective nonzero-phase-gradient patches. Formula (3.1) now makes
the second condition a concrete nonlocal equation in the actual residual.
No deduction made so far makes the two conditions incompatible. Conversely,
no actual nonzero stationary pair satisfying them has been constructed.

First unpaid arrow, unchanged: obtain a useful complete residual correction
from the actual two-wall corrugation cone, or rule out its variable
residual-generated polar with BOTH actual sources retained. The direct M006
input is correctly signed but does not pay that arrow.

## 5. Actual-graph normalization update

A005's N Z_N limit has factor i/2, used in B002(2.2). A006's SINGLE actual
graph increment includes the Taylor factor1/2 and therefore has factor i/4.
For those actual increments the coefficient1/2 on the right of B002(2.4)
becomes1/4. All cone, sign and polar conclusions are unchanged because this
is a common positive factor. No normalized second derivative is mistaken
for an actual finite increment.

Correctness: author sign and scope check. Novelty: no new polar exclusion.
Physical state/range and CB/SC terminal increments: NONE. NOT_SUBMITTED;
NOT_FORMALIZED. No numerical, model or service request was made.
