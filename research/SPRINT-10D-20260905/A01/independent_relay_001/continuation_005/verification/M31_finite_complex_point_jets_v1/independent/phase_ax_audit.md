# Independent Sections 9–11 audit

Run_id: 20260908T175938Z_014e66aaa827
RH_MODE: AUDIT_RH
Allowed history: supplied statement and proof only. No earlier verification verdict was used.
Scope: Sections 9–11, assuming the chart hypotheses established in Section 8. Ax source retrieval is assigned to the root reviewer.

No mathematical error or gap was detected in the assigned sections. This is a scoped review, not a verdict on the complete theorem. Application of Ax is conditional on the exact formal statement quoted in Section 2; this reviewer did not independently retrieve its source.

## Section 9: conjugation and slice fields

For real points, k and z are real and r_{tau(j)} = conjugate(r_j). Hence conjugate(E_j) = exp(-ik(r_{tau(j)}-z)) = E_{tau(j)}^{-1}. Together with A_j^# = conjugate(A_j), this gives precisely both equations (9.2). Their identities are first established on real parameters and then complexified; the complex slice parameter is never conjugated.

The common intervals are valid uniformly: |s| < a/4 and |lambda*s+b| < a/2 < a. Every slice stays in O. Its graph is regular because its projection onto the e_1 direction has derivative one.

On every fixed slice,

X(s,lambda*s+b) = x_0 + s*e_1 + (lambda*s+b)*e_2 + f(s,lambda*s+b)*e_3.

Every spatial coordinate, and therefore z and every Q_j(X), belongs to K_0. Each specified root is algebraic over K_0 because its square is Q_j(X). Adjoining finitely many roots gives a finite algebraic extension K/K_0. Since K_0 has two generators over C, trdeg_C K <= 2.

Every own-center Laurent amplitude and every conjugated expression belongs directly to K. Their nonvanishing on the entire real chart ensures that their slice germs are nonzero field elements. No specialization assertion for unspecified algebraic amplitudes is needed.

## Section 10: conjugation-closed active set

Reindexing G by j = tau(p) gives

A_p^# / E_{tau(p)} = A_j*A_{tau(j)}^# / v_j = b_j/v_j.

Thus (10.2) is exact. All v_j are nonzero. Eliminating v_M and multiplying G by the product of all v_j produces exactly (10.3).

Over the fixed coefficient field K, the only term of total degree M in the formal variables T_1,...,T_{M-1} is

-(sum_{j<M} T_j) * product_{j<M} T_j.

Every term involving a b_j has degree at most M-1. The coefficient of T_1^2*T_2*...*T_{M-1} is therefore exactly -1 after every spatial-slice specialization. For M=2 the polynomial is explicitly

-T_1^2 + (-1+b_2-b_1)*T_1 - b_1.

Consequently the M-1 remaining generators satisfy a nonzero polynomial over K, so their transcendence degree is at most M-2. Since A_j are nonzero elements of K, multiplying E_j by A_j does not change the generated field. No algebraic independence of spatial coefficients or phase values is assumed.

## Section 10: missing-conjugate case

If ell is not in I, conjugation completion guarantees tau(ell) is in I. Because j_0 is in I, ell differs from j_0.

The elimination numerator

H = 1 + sum_{j in I excluding j_0} A_j*T_j

is independent of T_ell. Its evaluation is -A_{j_0}*E_{j_0}, which is nonzero.

Exactly one term of G contains E_ell^{-1}: the term indexed by tau(ell). All remaining terms, including any inverse of the eliminated E_{j_0}, are independent of T_ell after substitution. Thus the resulting rational expression has the asserted form C/T_ell + R with C = A_{tau(ell)}^# nonzero.

A common denominator D for R can be chosen from remaining variables and H, with nonzero coefficient factors. Every factor evaluates to a nonzero germ. If R=N/D, clearing denominators gives

C*D + T_ell*N.

This is a nonzero formal polynomial because its T_ell-constant coefficient is C*D, which is nonzero. Its evaluation vanishes by F=G=0. The M-1 remaining phase values therefore have transcendence degree at most M-2 over K. The eliminated phase is rational in them, so (9.6) follows.

The case of a single active nonreal center is included: M=2 and H=1, with the two equations separately determining the two completed phases algebraically over K. No genericity or phase-fiber regularity is needed.

## Section 11: conditional Ax application

The tower calculation is valid:

trdeg_C K(E) = trdeg_C K + trdeg_K K(E) <= 2+(M-2) = M.

Each h_j is a holomorphic slice germ in K. Subtracting its value at zero gives a series in s*C[[s]]. The exponential of this shifted series is exp(-h_j(0))*E_j. Both the subtracted value and the nonzero exponential scaling factor are constants in C. Thus the field appearing in the quoted Ax conclusion is a subfield of K(E).

Conditional on the exact (SF) statement, rational linear independence of the M shifted series would imply transcendence degree at least M+1, contradicting the upper bound. Hence every fixed slice admits a nonzero rational vector q whose linear combination of the shifted series is zero. Differentiation yields a zero analytic germ. The identity theorem extends this derivative identity throughout the common connected interval I_s, proving (11.2).

## Section 11: synchronization over intercepts

For a fixed slope lambda, the sets B_q indexed by the countably many nonzero rational vectors cover I_b. At least one B_q is uncountable. Exhausting I_b by countably many compact subintervals shows that B_q has an accumulation point strictly inside I_b.

By the definition of B_q, the same set is a zero set of (11.4) for every fixed s. The one-variable real analytic identity theorem therefore applies separately for every s and gives zero on all I_b. No further common exceptional-set argument is required.

The shear map (s,b) -> (s,lambda*s+b) has determinant one and open image in O. The relevant directional derivative thus vanishes on an open subset of O, then on all connected O by real analytic continuation.

## Section 11: synchronization over slopes

Every slope has at least one nonzero rational vector whose directional identity holds throughout O. If each vector worked for at most one slope, only countably many slopes could be covered. Therefore one fixed nonzero vector works for two distinct slopes.

Subtracting their directional identities gives partial_v H_q = 0. Substitution into either identity gives partial_u H_q = 0. Connectedness of O makes H_q constant. Division by ik, which is nonzero, gives exactly (11.5), with a generally complex constant B_0.

## Findings and boundaries

Critical errors detected: none.
Gaps detected in Sections 9–11 under the stated dependencies: none.
First unsupported implication in the assigned sections: none found.

This review does not independently certify the external Ax source or the proofs of the surrounding sections. It makes no claim about the unrestricted inverse-obstacle uniqueness problem. No numerical computation, executable mathematical check, prior verdict, or consensus was used as a premise.