# W6 interface attack record

Author-side analytic checking only. No independent verification or new accepted fact.

## Same-field checks and retained failed candidates

| Candidate or shortcut | Finding | Correction / evidence |
|---|---|---|
| Proposed formula with Lambda^- and minus Im(bar g h) | Survives the analytic check | INTERFACE_PROOF (6)-(9), derived from the original plane's load and complete radiation Gram |
| Replace Lambda^- by Lambda^+ | False sign | The physical-area mean is +1, whereas the exact same-field scaling derivative is -1; (10) |
| Use g rather than bar g in c0*b(D) | Wrong conjugation | c0* f=Re g-i Im g, while f^T c0=g; keep both contractions distinct |
| Lambda^- g=conjugate(Lambda^+ g) | False operator identity for complex g | The correct incoming map is C Lambda^+ C; omitting the input conjugation changes the boundary data |
| Im(Lambda^+g)=B g | False for complex g | B is the coefficientwise imaginary-kernel operator; the real kernel also acts on Im g |
| Drop the factor 2 in the Gram derivative | Wrong quotient derivative | D||Fc0||^2=2 Re<Fc0,D^infinity c0>; this factor converts outgoing to incoming |
| Substitute FF4 energy without changing (9) | Wrong by 16pi^2 | Ordinary energy is ||FF4||^2/(16pi^2); the 4pi in the load already cancels in reciprocity |
| Add J_t/J0 to the point-column normal formula | Double density count | Physical-area column and scalar normal have no area determinant; J_t enters once in D |
| Integrate only the off-diagonal real hypersingular kernel | Undefined / incomplete | Use the full DtN distribution. Only its smooth imaginary kernel is integrated classically. Green identity (4) excludes an omitted imaginary diagonal term |
| Apply AC6's zero-trace moving-conormal estimate directly to g | Incomplete proof step | Use fixed collar lift (12), then the parallel-map normal identity (14), valid for nonzero trace |
| Infer pointwise DtN convergence merely from H1 resolvent convergence | Unjustified | The zero-trace difference equation and H4 collars in (13)-(15) pay pointwise C1 control |
| The curvature term creates an order-t^2 imaginary current | False | a=-Hq with real H; the coefficients through t^2 in bar g h are real; explicit remainder (19) |
| AC6's 'no uniform bound asserted' means r_t diverges | Unsupported | The complete same-field cancellation instead gives (24), on an auxiliary small interval |
| The coefficient is pointwise negative because its mean is negative | Not established | Exact mean -1 is (10); no sign at the selected y follows |
| Large passive term implies large even part | False inference | The signed cross term in (27) can cancel; no actual cancellation magnitude is certified |
| Nonzero even part implies eta<=1/2 | False inference | It gives eta<1 only, with no quantitative distance from one |
| Original delta was 'small', so the new relative tolerance holds | Unpaid implication | Original §4 controls phase/geometry/odd error. New t_rad and (29) are absent from its predicates |
| A finite C_r or C_L is a paid frozen-instance comparison | Not established | Ingredient derivation is explicit, but values/radius/sign margins are unprovided; it is not enough to rename these constants |

The failed-sign tests above are algebraic or use the same actual physical fields. No independently chosen load or proxy physical problem is used as a counterexample. No counterexample to the actual frozen Helmholtz second-half claim is produced.

## Where the auxiliary analysis adds information

It removes a potential singular passive coefficient from the auxiliary limit: numerator and denominator are both order t^2, and (19) makes the continuation-current term one order smaller. It identifies the entire even limiting vector, rather than only its atomic summand. It supplies a constructive weak-inverse/collar recipe for the nonzero-data moving DtN and an explicit conditional full-Gram error test.

At the same frozen delta, (9) is an exact new representation and the even-field argument gives strict A_+>0, hence eta<1. These facts provide no paid second-half threshold. Neither the sign of the limiting Gram test nor its transfer error is bounded favorably by the old predicates. The mean identity does not select a new theta_* and cannot be used to replace the frozen point.

## Constants and radii that must not be silently consumed

The analytic interval t_bar uses the original complete inverse/collar neighborhood. The lift constants R1,R4 are explicit fixed-collar construction costs. a_*,a1,ell_*,ell1 come from finite determinant/inverse and spatial product bounds; C_reg,C_tr,C_obs are the inherited full regularity/trace/observation inputs. M_2,4 and M_3,0 are actual analytic-continuation derivative bounds, not free parameters. The sources give finiteness but no evaluated numerical values here.

E_q>0 is exact but no numerical lower bound is provided. t_rad=min(t_bar,E_q/(2C_E)) is a **new relative-error radius**, not an original selection condition. The full-limit tolerance and the signed even Gram (27) are additional unpaid quantities. No statement that delta_f<=t_rad is made. Even granting that inequality would leave the sign/margin of mathfrak T0-mathcal B(delta_f) unpaid.

## Frozen selection and limits of this bounded role

AC6 fixes the original macro data before n,h. Subsequent source-transfer predicates bound errors relative to the already chosen L and eta; they do not force a new macro angle. W4's accepted same-instance family safety does not add an even-Gram condition. W5's historical wrong review neither proves nor refutes the new identity and is not a source of a partial accepted half theorem.

First open arrow: original frozen selectors => (A_++A_-)v0^2-4G^2>=0 at delta_f. This is one sufficient-angle route, not a necessary condition for halving. The independent broad author retains the actual source-path comparison. No +Q-flow work, alternate instance, parameter selection, recursive role, verification, external retrieval, platform change, or publication was performed.
