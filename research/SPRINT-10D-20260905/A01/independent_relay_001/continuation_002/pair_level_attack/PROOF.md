# Complete author proof of the scoped phase-circulation statement

Status: AUTHOR_CANDIDATE_UNVERIFIED. No native verifier or formal theorem prover was run by this helper. All arguments below are part of this candidate, not accepted external premises for the original problem.

## 1. A bounded discrepancy domain without connected common exterior

Rellich uniqueness applied outside a ball to the outgoing difference u_1^s-u_2^s gives U_1=U_2 there. Unique continuation extends this identity to the unbounded connected component G_infinity of G_1 intersection G_2. This uses equality of the full complex far fields and the fact that the incident plane wave is exactly the same.

Set O_i=G_i\closure(G_infinity). Each O_i is open and bounded: a sufficiently large ball contains both obstacles, and its entire exterior belongs to G_infinity.

At least one O_i is nonempty if D_1 differs from D_2. A smooth one-sided domain is regular open, D=int(closure(D)). Distinct such domains therefore have a point in D_2\closure(D_1) or in D_1\closure(D_2). Indeed, if both differences were empty, closure(D_1)=closure(D_2) and regular openness would imply equality. A point in D_2\closure(D_1) belongs to G_1 and cannot lie in closure(G_infinity), because G_infinity is disjoint from D_2 and D_2 is open. It belongs to O_1; the reversed case belongs to O_2.

Choose a nonempty connected component Omega of such O_i. Its boundary is contained in boundary(G_i) union boundary(G_infinity). To see the only possible subtlety, a boundary point of a connected component of an open set cannot belong to that open set: a small connected ball contained in the open set would either belong to that component or miss its closure.

The field U_i has a continuous zero extension through closure(D_i). At a boundary point of Omega lying on boundary(G_i), this extension is zero. At any other boundary point x, x lies in G_i and in boundary(G_infinity). Write j for the other index. Then x lies on boundary(D_j): x cannot lie inside D_j because it is a limit of G_infinity; and if x were in G_j, a small ball in G_i intersection G_j meeting G_infinity would be part of that component, contradicting x in its boundary. Approaching x through G_infinity gives

   U_i(x)=lim U_i(x_l)=lim U_j(x_l)=0.

Consequently U=U_i|_Omega is continuous on closure(Omega), vanishes everywhere on boundary(Omega), and solves (Delta+k^2)U=0 inside Omega. No regularity of the newly formed boundary was used. On the intersection of closure(G_i) with a fixed ball, U_i and its first derivatives are bounded by ordinary smooth-boundary regularity for the original obstacle. Thus integral_Omega |grad U|^2 is finite. U cannot vanish on an open set: unique continuation in connected G_i would make U_i identically zero, contradicting the incident field at infinity.

For completeness, U belongs to H1_0(Omega), despite the possibly rough boundary. Choose a smooth cutoff chi as in section 3 and put U_epsilon=chi(|U|/epsilon)U. These functions are smooth and compactly supported in Omega: the cutoff removes both the boundary and all interior zeros, and |U| is smooth where it is positive. They converge to U in L2. Their gradient difference is bounded by (1+2C)|grad U| on {0<|U|<2epsilon}, except possibly on the zero set of U. The nonzero analytic Helmholtz solution has a measure-zero zero set (apply the elementary zero-set fact to a nonzero real or imaginary component), so that exception does not affect the H1 integral. Dominated convergence gives H1 convergence. The same proof places U|_Y in H1_0(Y) for every connected component Y of {U!=0}; here there are no interior zeros at all. No trace theorem for the new boundary is being assumed.

## 2. The physical field cannot have constant phase on any open subset

For every real alpha, Im(exp(-i alpha) U_i) is a real solution of the Helmholtz equation on G_i. If it vanished on a nonempty open subset, unique continuation would make it zero throughout connected G_i.

The outgoing expansion gives u_i^s(x)=O(1/|x|) outside a large ball. For

   t_l=(alpha+pi/2+2 pi l)/k

and sufficiently large positive l, t_l d belongs to G_i and

   Im(exp(-i alpha) U_i(t_l d)) = 1+O(1/t_l),

which is not zero. This contradiction proves the assertion. In particular, the physical field has nonconstant phase on every nonempty open subset of every discrepancy domain.

## 3. A weighted phase-lift lemma with no bounded-phase assumption

We prove a separate elementary lemma in a form which covers an irregular discrepancy domain.

Let Omega be bounded and connected, and let U be smooth in Omega, continuous on closure(Omega), zero on its entire boundary, with finite integral of |grad U|^2. Assume

   div J=0,    J=Im(conjugate(U) grad U).

For a Helmholtz solution with real k this follows directly from

   div J = Im(grad conjugate(U) dot grad U + conjugate(U) Delta U)=0.

Let Y be a connected component of the open set {U!=0}. Suppose there is a smooth real phase phi on Y with U=A exp(i phi), A=|U|>0. A continuous lift, if given initially, is automatically smooth because local smooth arguments differ from it by constants in 2 pi Z. On Y,

   J=A^2 grad phi,
   |grad U|^2=|grad A|^2+A^2|grad phi|^2.

Let chi be a smooth nondecreasing cutoff, zero on [0,1], one on [2,infinity), with |chi'|<=C. Put chi_epsilon=chi(A/epsilon). Its support within Y is compactly contained in Y. In detail, every boundary point of Y is either on boundary(Omega), where U=0, or is an interior zero of U. Continuity and boundedness of Omega therefore prevent {A>=epsilon} intersect Y from accumulating on boundary(Y). If a limit point has A>=epsilon, a sufficiently small connected ball in {U!=0} meets Y and hence lies in Y. This verifies compact support separately for every component; it does not assume finitely many components or a phase branch extending between them. The same cutoff function chi, constants, and sequence epsilon down to zero work on any selected component.

For M>0 put T_M(t)=max(-M,min(t,M)). The compactly supported Lipschitz function chi_epsilon T_M(phi) is an admissible weak test function for div J=0 in Y. Hence

   integral_Y chi_epsilon 1_{|phi|<M} A^2 |grad phi|^2
     = -integral_Y T_M(phi) A^2 grad phi dot grad chi_epsilon.       (1)

At the level sets phi=+/-M, the usual Lipschitz chain rule suffices; their contribution does not affect the argument. The absolute value of the right side is bounded by

   M (integral_{epsilon<A<2epsilon} A^2|grad phi|^2)^(1/2)
     (integral_{epsilon<A<2epsilon} A^2|grad chi_epsilon|^2)^(1/2)
   <= 2 C M integral_{0<A<2epsilon} |grad U|^2.                    (2)

This tends to zero by dominated convergence as epsilon tends to zero: within Y, A>0, and the gradient energy is integrable. No boundary smoothness, uniform lower bound on A, or boundedness of phi is used. Fatou's lemma applied to the nonnegative left side of (1) yields

   integral_{Y intersect {|phi|<M}} A^2 |grad phi|^2=0.

Letting M run through the positive integers shows grad phi=0 on Y. Thus a single-valued phase lift forces constant phase on Y.

This cutoff argument is essential: directly integrating against a possibly unbounded phase, or asserting that a branch of arg exists globally, would leave a gap.

## 4. Integral periods forced by a nonunique physical pair

On Y define the smooth one-form

   beta=Im(conjugate(U) dU)/|U|^2.

Locally beta=d arg(U), so beta is closed and its integral around any piecewise smooth closed curve is 2 pi times an integer. This integer statement can be checked without assuming a global phase: cover the compact curve by finitely many neighborhoods with smooth arguments; at the overlap endpoints, the arguments differ by multiples of 2 pi, and their telescoping total is the integral.

If all such periods on connected Y were zero, choose a base point and define phi(x) by integrating beta along a path from the base point, plus a fixed argument at the base point. Open connected subsets of R^3 are path connected by piecewise smooth curves. Zero periods make the integral path independent; local arguments show that phi is smooth and U/|U|=exp(i phi).

Section 3 would then make the phase constant on Y. Section 2 excludes that for a physical field. Therefore some closed curve in every such Y has a nonzero period, necessarily 2 pi n for a nonzero integer n. This proves part 2 of the statement.

In particular, if a proposed discrepancy domain were simply connected and U were zero-free there, every phase period would vanish, contradicting the theorem. This is a conditional exclusion, not a restriction imposed on the original obstacle class.

## 5. Exact attack on the attempted outgoing-phase exclusion

The field and loop in AUXILIARY_VORTEX.md preserve the exact fixed k,d and coefficient-one plane wave. That file proves directly that the outgoing scattered monopole creates a phase-circulation loop with period +2 pi. It also proves that the resulting field has only a one-dimensional zero set and cannot realize a complete admissible sound-soft boundary.

Thus the false broad shortcut is:

   coefficient-one plane at infinity + outgoing scattered part
   + the local Helmholtz equation => every phase period is zero.

The exact auxiliary field refutes that shortcut. It does not refute the more demanding physical statement needed to finish this route. That first unproved arrow is:

   a physical sound-soft total field and a second admissible equal-data obstacle
   => no nonzero phase period can be trapped in the resulting bounded Dirichlet discrepancy domain.

The present theorem proves that a nonunique pair would require precisely such a period. No argument excluding that physical possibility has been obtained.

## Dependency and scope audit

The proof uses the standard outgoing far-field expansion, Rellich uniqueness, unique continuation for constant-coefficient Helmholtz, and smooth regularity at each original C-infinity obstacle boundary. The new cutoff and period arguments are proved in full above. No previous relay theorem, historic route instruction, exterior intersection connectivity, analytic obstacle assumption, finite-dimensional family hypothesis, source-screen construction, or continuation-branch compactness argument is imported. The result does not establish that the necessary integer periods occur or fail for an actual nonunique pair.
