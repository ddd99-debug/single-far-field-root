Run_id: 20260908T134633Z_94460227c53b. Statement: # Pair-level phase-circulation obstruction

AUTHOR_CANDIDATE_UNVERIFIED. This submission has not been sent to a native verifier. It is a necessary-condition theorem and an exact auxiliary attack, not a solution of the original uniqueness problem.

Fix the original k>0, d in S^2 and coefficient-one incident plane p(x)=exp(ik x dot d). Let D_1,D_2 be bounded open subsets of R^3 with C-infinity one-sided boundary and connected individual exteriors G_i=R^3\closure(D_i). Neither obstacle nor boundary connectivity is imposed. Let U_i=p+u_i^s be their physical sound-soft total fields, with outgoing scattered parts, and suppose their full complex far fields agree. Let G_infinity be the unbounded component of G_1 intersection G_2.

1. If D_1 differs from D_2, there is an index i and a nonempty bounded connected component Omega of G_i\closure(G_infinity). The restriction U=U_i to Omega is a nonzero Helmholtz solution, is continuous on closure(Omega), vanishes at every point of boundary(Omega), and has finite integral of |grad U|^2. Smoothness of boundary(Omega) is not asserted or needed.

2. For every connected component Y of {x in Omega: U(x) is nonzero}, there is a piecewise smooth closed curve gamma in Y and a nonzero integer n such that

   integral_gamma Im(conjugate(U) grad U)/|U|^2 dot dx = 2 pi n.

   In particular, U/|U| has no single-valued continuous real phase lift on any such Y. A simply connected, zero-free discrepancy domain is impossible. The conclusion is not merely that the real and imaginary parts are independent: it identifies a nonzero integral period that every proposed nonunique pair must support.

3. There is an exact auxiliary outgoing Helmholtz field with this nonzero phase-circulation behavior and the same coefficient-one plane wave. Set a=1/k, r=|x|, z=x dot d, and

   V(x)=exp(ikz) - a exp(ik(r-a))/r,     x != 0.

   Its entire zero set is the circle {r=a, z=0}. For any unit e perpendicular to d and 0<epsilon<=a/4, define

   r(t)=a+epsilon cos(t), z(t)=epsilon sin(t),
   gamma_epsilon(t)=sqrt(r(t)^2-z(t)^2) e + z(t)d, 0<=t<=2 pi.

   The phase circulation of V around this oriented loop is exactly +2 pi. V-p is outgoing, with constant far field -a exp(-ika) in the convention exp(ikr)F(theta)/r. Nevertheless V cannot be the physical total field of any nonempty admissible sound-soft obstacle, because it has no two-dimensional zero boundary. Thus this construction attacks only an inference from the incident normalization, outgoing condition and local PDE to vanishing phase circulation. It is not an original-target counterexample.

The physical implication still missing for this route is that an actual competing admissible obstacle cannot trap the nonzero phase circulation required in part 2. No such exclusion is proved here. No sign of the current, zero-free hypothesis, topological restriction, or extra boundary assumption has been added to the original goal.
. Proof:
Execution constraints: existing installed runtimes only; GPT-6 Astra / ultra; no install/upgrade, paid fallback, B activity, publication or edits to submitted inputs. This is a full standalone scoped necessary-condition theorem and exact auxiliary vortex example. The original unrestricted sound-soft uniqueness/counterexample goal remains unresolved. Author status labels below are immutable pre-submission snapshots, not instructions to skip verification.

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


# Complete auxiliary proof referenced in Section 5

# Exact same-incidence outgoing field with one circular vortex

This is an auxiliary Helmholtz field. It is explicitly not the total field of an admissible sound-soft obstacle.

Keep the original arbitrary k>0 and d in S^2. Put a=1/k, z=x dot d, r=|x|, and

   V(x)=exp(ikz)-a exp(ik(r-a))/r,     r>0.

Both summands solve (Delta+k^2)V=0 away from the origin. The incident part is exactly the coefficient-one prescribed plane wave. The scattered part is C exp(ikr)/r with C=-a exp(-ika), so it is outgoing and has the constant far field C under the stated normalization. There is no scaling or change of incidence hidden in this construction.

## Exact zero set

Multiplication by the nonvanishing plane gives

   exp(-ikz)V = 1-(a/r) exp(ik(r-a-z)).

At a zero, taking absolute values gives r=a. The remaining phase equation gives exp(-ikz)=1, hence kz is in 2 pi Z. But |kz|<=kr=1. Therefore z=0. Conversely every point with r=a and z=0 is a zero. The entire zero set is exactly one circle.

There is consequently no nonempty embedded C1 two-dimensional zero surface patch. If a hypothetical sound-soft obstacle contained the origin, its whole two-dimensional boundary would need to lie in this circle, which is impossible. If it did not remove the origin from its exterior, the singularity would violate the exterior problem; placing the origin on its boundary also violates the required boundary regularity of the field. Thus this V is not a physical obstacle realization, and certainly not a distinct equal-data obstacle pair.

## Exact period +2 pi

Choose a unit vector e perpendicular to d and let 0<epsilon<=a/4. Set

   r(t)=a+epsilon cos t,    z(t)=epsilon sin t,
   gamma_epsilon(t)=sqrt(r(t)^2-z(t)^2)e+z(t)d.

The square root is positive, since r>=3a/4 and |z|<=a/4. The loop avoids the zero circle: a zero on it would require both cos t=0 and sin t=0. It lies in the half-plane with positive e coordinate and winds once around the point ae of the circular zero set.

For an exact phase calculation use the dimensionless variables R=kr, Z=kz and eta=k epsilon. After multiplication by exp(-iZ), the field is

   f(R,Z)=1-R^(-1) exp(i(R-1-Z)).

The only zero in the half-plane R>|Z|, R>0 is (R,Z)=(1,0). Its real Jacobian there, in the ordered coordinates (R,Z), is

                   [ 1   0 ]
   D(Re f, Im f) = [       ],    determinant = 1.
                   [-1   1 ]

On the positively oriented circle R=1+eta cos t, Z=eta sin t,

   f = eta[cos t+i(sin t-cos t)]+O(eta^2)

uniformly in t as eta tends to zero. The displayed linear ellipse has winding +1 because its determinant is positive. For sufficiently small eta the same is true of f by a straight-line homotopy avoiding zero. For all 0<eta<=1/4, the above zero-set computation shows that the image of the loop remains nonzero. Varying eta therefore gives a nonvanishing homotopy, so the winding is +1 throughout this entire interval. Multiplying back by exp(iZ) adds zero winding, because Z(t) is a single-valued periodic real function.

It follows exactly that

   integral_{gamma_epsilon} Im(conjugate(V) grad V)/|V|^2 dot dx = 2 pi.

This proof is a degree calculation, independent of floating-point sampling. The accompanying Python file only rechecks the normalization, exact rational Jacobian determinant, and a sampled diagnostic winding for eta=1/4; that diagnostic is not the certificate.

## What this attacks and what it leaves open

The auxiliary field satisfies the local PDE, the outgoing condition, and exactly the original incident normalization, and has a nontrivial integer phase period. Those three ingredients alone cannot provide a global real phase or force every period to vanish.

The missing ingredient is the complete physical Dirichlet realization and the second competing obstacle which creates a bounded discrepancy domain. Nothing in this auxiliary construction supplies either one. The original uniqueness problem remains unresolved.


# Exact external-dependency scope and primary source audit

# Narrow audit of external standard dependencies

This audit was prepared after STATEMENT.md, PROOF.md and AUXILIARY_VORTEX.md were frozen for the parent's fresh-verifier submission. It does not alter those inputs. Public sources were opened and their specified passages read on 2026-09-08. No broad novelty search was performed.

## Rellich and the bounded discrepancy construction

The used Rellich statement is: an outgoing Helmholtz solution outside a ball with zero full complex far field vanishes outside that ball. With the common plane cancelled, it applies to u_1^s-u_2^s.

[Stefanov–Uhlmann, author manuscript, proof of Proposition 1, p.3](https://www.math.purdue.edu/~stefanov/publications/obst.pdf) explicitly invokes this implication and then constructs a bounded Dirichlet discrepancy domain despite trapped components of the common exterior. The same passage flags its potentially nonsmooth boundary and the required H1_0 justification. Thus neither the discrepancy-domain construction nor that regularity concern is claimed new here. Our amplitude-cutoff proof supplies the H1_0 step directly. The paper's local-volume uniqueness theorem is not used as a premise.

## Interior analyticity and regularity at the original boundaries

[Hunter, Notes on Partial Differential Equations](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorem 2.10, printed p.24, states that C2 harmonic functions are real analytic. Corollary 2.11, printed p.25, gives continuation on connected domains. For Helmholtz, the direct lift H(x,t)=exp(kt)U(x) satisfies Delta_(x,t)H=0. Apply the harmonic result to its real and imaginary parts and restrict to t=0; the identity theorem gives the used continuation.

The same notes, Theorems 4.30–4.31 and Corollary 4.32, printed pp.115–116, give higher Sobolev and smooth Dirichlet regularity on smooth bounded domains. To localize our exterior field, multiply it by a smooth radial cutoff equal to one near the original obstacle and zero near a large outer sphere. Its commutator forcing is smooth in the intervening annulus; the remaining forcing is k2 times the cutoff field. Repeated elliptic regularity and Sobolev embedding give bounded first derivatives on compact subsets of the original closed exterior. These theorems are not applied to the rough discrepancy boundary.

## Zero-set and cutoff details proved here

The ancillary analytic zero-set fact needs no additional unexamined theorem. For a nonzero real-analytic scalar function f on a connected domain, every zero has a first nonzero derivative of some finite order m. A derivative g of order m-1 then satisfies g=0 and grad g!=0 at that point. Thus the zero set of f is covered by the regular zero sets of countably many derivatives of f. Each is locally a smooth hypersurface by the implicit function theorem and has measure zero. For complex U, choose a nonzero real or imaginary component. This justifies the negligible zero-set step in the explicit H1_0 approximation.

No external lifting theorem is hidden in the phase argument: local smooth arguments give integral periods in 2 pi Z, and zero periods give a global phase by path integration, as proved in PROOF.md. The amplitude cutoff has compact support on each selected nonzero component separately. The test with T_M(phi) then removes a bounded-phase assumption.

## Scope of the audit

The cited primary paper establishes the standard scattering/discrepancy setup, not our phase-period conclusion. Hunter's author-hosted notes substantiate only the classical regularity and continuation dependencies. The phase-energy and auxiliary-vortex arguments remain the frozen candidate's own proofs and require the parent's fresh check. None of these sources establishes original full uniqueness or the existence of a physical equal-data pair.

## Separate sphere-source search, no imported theorem

A narrow search for physical sound-soft-sphere phase vortices returned mainly changed-incidence, Neumann, electromagnetic, or coherence-singularity models. For example [Schouten–Fischer–Visser (2019)](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-36-12-2005) concerns partially coherent light and scattered-field coherence, so its phase singularities are not imported as pressure-release-sphere total-field zeros. No existence or absence theorem for the physical vortices was extracted from this search.


Use AGENTS.md to verify the above proof for the statement.