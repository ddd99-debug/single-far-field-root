# Endpoint augmented uniqueness: exact conditional argument and countertests

This note independently tests the lead's proposed endpoint argument. It is not an actual theorem excluding CB/SC, and is not submitted for acceptance. The required uniqueness has not been established for the physical endpoint operator.

## Correct hypothesis

Let Lambda be the connected closed parameter annulus. In a common centered geometric chart suppose a continuous selected pair `(Phi(lambda),c(lambda))` solves the *complete* equation

`F_lambda(Phi,c)=Z(Phi,p+sum_j c_j Q_j(lambda))=0`.

Include the full outgoing forward problem, all physical wall equations, and a fixed lambda-independent centering condition. All endpoint controls are required to be zero for the physical target. Charts may depend on lambda only if their exact transition maps preserve a common physical centered representative.

For every selected zero lambda0 assume the following **robust local uniqueness**, stronger than pointwise isolation: there exist a neighborhood V of lambda0 and a fixed neighborhood W of `(Phi(lambda0),0)` in the complete centered geometry/control space such that, for every lambda in V, F_lambda has at most one admissible zero in W. This can follow from an actual valid parameter-dependent implicit-function theorem. It is not supplied merely by selected continuity or by an inverse at a formal projected level.

## Proof of the conditional conflict

At lambda0, c=0 and the physical pair Phi0 solves Z(Phi0,p)=0. Hence `(Phi0,0)` solves F_lambda=0 for every lambda, because lambda has disappeared when all controls are zero. Continuity puts the selected solution in W for lambda close to lambda0. Robust uniqueness then identifies it with `(Phi0,0)`. Therefore S={lambda:c(lambda)=0} is open in Lambda. It is closed by continuity. On a connected Lambda, S is empty or all of Lambda.

Nonzero boundary degree supplies a zero, so S is nonempty; boundary avoidance says S cannot meet the boundary. These conditions contradict robust local uniqueness at every selected zero. Equivalently, a boundary-avoiding endpoint section with nonzero degree must have at least one zero where that robust augmented uniqueness fails (or one of the stated common-chart, continuity, or exact-equation hypotheses fails).

The conclusion is about this section strategy. It does not contradict existence of a physical pair: the same pair is already used in the proof. More controls do not remove the logic if they all vanish at the endpoint and the full augmented system still has robust uniqueness. Conversely introducing an extra unconstrained control can itself destroy augmented uniqueness, so no unique solver is inherited for free.

## Countertest 1: physical-root uniqueness is not augmented uniqueness

Take geometry x in R2, control c in R2, and the balanced-size but degenerate equation `F(x,c;lambda)=(x-c,0)` in R4. The physical zero-control root is uniquely x=0. Parameterize an annulus by u in[-1,1], chi mod2pi and choose

`x(u,chi)=c(u,chi)=(cos chi,-u sin chi)`.

This is a continuous exact selected augmented solution, with boundary windings +1 at u=-1 and -1 at u=1. Its two zeros are u=0, chi=pi/2 or3pi/2; they are not an open set. Every neighborhood of a zero contains augmented solutions with x=c!=0, so the required robust uniqueness fails. Parameter dependence is absent even from the control basis, which is a special case of the hypothesis that lambda enters only multiplied controls. This is an exact logical counterexample, not a physical field or geometry model.

## Countertest 2: pointwise augmented uniqueness is still insufficient

For scalar x,c,lambda set

`F_lambda(x,c)=(x-c,x²-lambda*c)=(x,x²)+c*(-1,-lambda)`.

At lambda=0, the only augmented solution is x=c=0. For every nearby nonzero lambda, both `(0,0)` and `(lambda,lambda)` are solutions. Selecting the latter continuously gives c(lambda)=lambda, whose zero set is not open. Thus even pointwise local uniqueness at the zero parameter is insufficient. The loss is exactly failure of robust uniqueness in a fixed neighborhood for nearby parameters; the derivative is singular at zero. This matches the required structural restriction that lambda appears only in the linear control basis.

## What C095 and the affine/filtered paths actually provide

The complete read C095 central theorem says *continuous selected map*. Its iteration constructs one selected limit in a seed neighborhood. It neither asserts endpoint uniqueness nor a centered global inverse. Its inverse acts in analytic spaces with different angular widths and comes with a specific projected/flux recovery argument. Neither continuity nor the phrase 'real inverse' may be substituted for the robust hypothesis above at an unproved new basepoint.

Both the affine incident and C's Poisson-filtered alternative equal p at t=1, independently of lambda. Consequently any complete centered continuation of either path faces the conditional argument. Bounded incident forcing, preserved first derivative at t=0 and the same number of finite controls do not settle its required full-range or uniqueness hypotheses.

The first unsupported implication for applying this argument as an actual global restriction is the establishment of robust local uniqueness of the *complete centered augmented endpoint equation* in the actual geometry/function spaces. No such establishment is made here. The two countertests show precisely why weaker substitutes fail.

Reproduction requires only substituting the displayed exact solutions and applying connectedness to an open-and-closed set. No numerical computation is involved. This conditional topology argument is not counted as a new terminal bridge.
