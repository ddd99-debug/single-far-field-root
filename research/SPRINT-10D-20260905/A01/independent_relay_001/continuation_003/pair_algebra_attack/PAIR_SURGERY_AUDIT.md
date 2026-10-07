# Exact audit of filled unions and intersections

RH_MODE: AUDIT_RH. This is a supporting mathematical audit, with an independent local reconstruction by the child geometry auditor. No native verifier was called in this directory.

## 1. Fixed physical hypotheses and dependencies

Fix k>0, d in S^2, and p(x)=exp(ik d dot x). D and E are bounded open C-infinity one-sided obstacles with connected individual exteriors G_D and G_E. Their physical sound-soft total fields U_D=p+u_D^s and U_E=p+u_E^s have outgoing scattered parts and equal full complex far fields. W_D,W_E are their continuous zero extensions.

The analytic dependencies are Rellich's exterior uniqueness theorem, unique continuation for the constant-coefficient Helmholtz equation on connected open sets, smooth boundary regularity of a smooth Dirichlet scattering solution, and its outgoing asymptotics. In particular U_D and U_E agree on the unbounded component of G_D intersect G_E. No equality on other components is presumed.

## 2. What the filled union actually gives

Define

    C=closure(D) union closure(E),
    O=R^3\C=G_D intersect G_E,
    G_infinity=the unbounded component of O,
    K=R^3\G_infinity,        F=int(K).

Then F is bounded and regular open, closure(F)=K, and G_F=G_infinity is connected. Further,

    boundary(F) subset boundary(D) union boundary(E).      (2.1)

Let U denote the common analytic field U_D=U_E on G_infinity. It solves the global exterior Helmholtz equation in G_F, has the required plane incident field and outgoing scattered part, and tends continuously to zero at every point of boundary(F).

Therefore F is a same-data sound-soft candidate with all of these properties. The condition not supplied by this construction is a C-infinity one-sided boundary.

### Proof of the geometric and trace assertions

Every point of K either belongs to C or to a bounded open component of O. Points of C lie in closure(D union E), which is contained in closure(int K). Points in those bounded components lie in int K. Thus K=closure(int K), proving the regularity and exterior assertions. It is bounded because all points outside a sufficiently large ball belong to G_infinity.

For (2.1), a point off the two original boundaries has a neighborhood either entirely in an original obstacle interior or entirely in O. In the latter case a connected small ball belongs to a single component of O. Neither case permits a point of boundary(G_infinity).

At q in boundary(F), at least one original boundary passes through q. As x tends to q within G_infinity, U equals that obstacle's Dirichlet total field. Hence U(x) tends to zero. This proves the boundary assertion.

The zero extension W_F of this candidate is locally Lipschitz, and hence belongs to H^1_loc. Indeed W_D is locally Lipschitz by smooth boundary regularity and its zero trace. It vanishes at every point of boundary(F), using the common-field limit just proved. Cutting W_D to zero on K preserves a local Lipschitz bound: if x is outside K and y is in K, take the first boundary point q on their joining segment. Then

    |W_F(x)-W_F(y)|=|W_D(x)-W_D(q)| <= L |x-q| <= L |x-y|.

The two same-side cases follow from the Lipschitz bound for W_D or are identically zero. This assertion does not upgrade boundary(F) to a smooth surface.

## 3. The local smoothness implication fails

The following exact local model invalidates an automatic smooth-surgery inference even when the two branches agree analytically across both original boundaries:

    u(x,y,z)=exp(ik z/sqrt(2)) sin(kx/2) sin(ky/2).

Direct differentiation gives

    Delta u=-(k^2/2+k^2/4+k^2/4)u=-k^2 u.

Take the local obstacles {x<0} and {y<0}. Each has a smooth one-sided boundary, and u vanishes on both boundaries. Their exposed union exterior is {x>0,y>0}; its boundary has a right-angle edge along x=y=0 and is not C^1. At that edge the gradient of u vanishes. Cauchy uniqueness cannot be applied to this codimension-two critical set.

There is also no replacement smooth nodal sheet rounding this particular corner near the origin. In a sufficiently small neighborhood, the nonzero exponential factor and the simple zeros of each sine show that the full zero set is exactly

    {x=0} union {y=0}.

A rounding that replaces both rays of the quadrant boundary by a curved smooth germ necessarily leaves this zero set.

This is an exact local Helmholtz/Dirichlet countertest. It is not a bounded-obstacle, plane-wave-plus-outgoing physical counterexample; it only disproves the proposed local implication from matching Dirichlet germs to smooth union surgery.

### A sufficient condition, with its scope explicit

If at each exposed point in boundary(D) intersect boundary(E) at least one of the two exterior normal derivatives is nonzero, then boundary(F) is C-infinity and one-sided.

For example suppose partial_nu U_D(q) is nonzero. Smooth boundary coordinates (s,t), with s>=0 on the exterior side, give

    U_D(s,t)=s a(s,t),       a(0,t_q) != 0.

After shrinking, U_D has no zero at any point of G_D in that neighborhood. Every nearby point of boundary(F) lies in closure(G_D), and at any such point in G_D the continuous U_D would have to vanish. Hence boundary(F) locally lies in boundary(D). A small ball divided by this smooth sheet has its obstacle side inside F and its exterior side in G_infinity: the latter has no intervening boundary(F) and meets G_infinity. Thus boundary(F) is precisely that smooth one-sided germ. Nonshared exposed points already have one original smooth germ.

The original hypotheses do not ensure the stated derivative condition at shared points.

## 4. An intersection needs a stronger branch-matching hypothesis

Let J=D intersect E. Explicitly add both hypotheses

    closure(J)=closure(D) intersect closure(E),             (4.1)
    U_D=U_E on every component of O.                       (4.2)

Then G_J=G_D union G_E is connected. The two fields glue there to an analytic Helmholtz solution U_J with the same incident wave, outgoing scattered part, far field, and zero Dirichlet trace. If J is nonempty and has a C-infinity one-sided boundary, it is an admissible same-data obstacle. If the empty obstacle is admitted, that case must also meet the actual zero-scattering condition.

The exterior identity follows from (4.1). The gluing is analytic by (4.2), and the union is connected because both connected exteriors contain the region outside a common large ball. Its trace is zero: a boundary point of J is in both original closures and in at least one original boundary. Any exterior approach is in at least one of G_D,G_E, and an approach in a given G_D requires the limiting point to be in boundary(D), with the analogous assertion for E.

Conversely, if (4.1) holds and J is an actual same-data sound-soft obstacle, Rellich and continuation in the connected G_D and G_E give U_J=U_D on G_D and U_J=U_E on G_E. Therefore (4.2) is necessary. Equality only on G_infinity cannot replace it.

Nor can (4.1) be silently omitted. Without it, common contact walls may become interior to G_J and a gluing based solely on zero traces may create a source. The exact local example

    D={x<0}, E={x>0},
    U_D=sin(kx) on x>0,
    U_E=-sin(kx) on x<0

glues to sin(k|x|), and in distributions

    (Delta+k^2)sin(k|x|)=2k delta_{x=0}.

The normal-derivative jump, not the zero trace, controls this failure. This second local test is also not a physical global counterexample.

## 5. The exact cavity correction to inclusion-exclusion

Assume (4.1) and (4.2), and use U for the common field on all of O. Define the regularized raw union

    A=int(C),     closure(A)=C,

and W_A to be U on all of O and zero on C. This raw union need not have a connected exterior. Define

    H=O\G_infinity,

the union of the bounded common-exterior components. Then the pointwise identities are

    W_D+W_E=W_A+W_J,                                       (5.1)
    W_A=W_F+1_H U,                                        (5.2)

and consequently

    W_D+W_E=W_F+W_J+1_H U.                                (5.3)

These identities follow by checking which of the two closed obstacles contains a point. On their common exterior the two fields agree. On the exclusive parts there is one nonzero exterior field. On their common closure all relevant Dirichlet extensions vanish. Formula (5.2) is exactly the difference between the raw and filled unions.

If H is nonempty, the correction 1_H U is not the zero function. Otherwise U_D would vanish on a nonempty open component of H, and analyticity on the connected G_D would force U_D identically zero, contradicting its plane incident field and outgoing asymptotics.

Thus, under these explicit hypotheses, the proposed filled-union/intersection four-term identity

    W_D+W_E=W_F+W_J

holds if and only if H is empty. Filling hidden cavities is not an algebraically neutral operation.

## 6. A successfully created third obstacle does not trigger M8_three

Suppose D and E are incomparable by inclusion. Regular openness implies that D\closure(E) and E\closure(D) are both nonempty open sets.

For the filled union candidate F, an identity

    W_F=alpha W_D+beta W_E

would give beta U_E=0 on D\closure(E), hence beta=0. The field U_E cannot vanish on that entire open set because G_E is connected and its total field is nonzero. Restricting to E\closure(D) similarly gives alpha=0, contradicting the nonzero common field near infinity.

For a genuine same-data intersection J as in section 4, an identity

    W_J=alpha W_D+beta W_E

instead gives beta=1 on D\closure(E) and alpha=1 on E\closure(D): continuation in connected G_E and G_D gives U_J=U_E and U_J=U_D there. Near infinity all three fields agree, so alpha+beta=1, a contradiction.

If D and E are nested, union and intersection return the existing larger and smaller obstacles; filling the larger one changes nothing because its individual exterior is connected.

Therefore neither operation yields a new member in the complex linear span of the original pair. In the smooth, cavity-free, all-branch-matching case, the operations can produce four distinct physical extensions satisfying the allowed four-term relation (5.1). The verified absence of three-term relations does not contradict this outcome.

## 7. First unresolved implication and actionable result

The first unresolved implication in the surgery attack is that an arbitrary nonunique physical pair admits an operation producing a new admissible physical member together with an algebraic relation excluded by a proved structural theorem.

The audits above show the specific missing conditions for the proposed operations. They neither prove that every filled union is nonsmooth nor assert that a physical pair with a hidden branch mismatch exists. They establish the filled-union candidate and exact cavity term, and give exact local countertests to the two unsupported smoothing/gluing shortcuts.

No full pair uniqueness or physical counterexample follows. These formulas can be applied immediately to a concrete candidate pair: check smoothness of F; check (4.1); check the full componentwise condition (4.2); then retain 1_H U in every extension identity unless H is empty.
