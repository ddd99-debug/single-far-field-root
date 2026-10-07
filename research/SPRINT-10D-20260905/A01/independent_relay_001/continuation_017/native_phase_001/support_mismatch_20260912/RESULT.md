# General physical mismatch extraction and its exact spectral obstruction

Verdict: CHECKPOINT  
Original target: UNRESOLVED  
RH_MODE: RETHLAS_ONLY  
Exposure: FRESH_CONTEXT_POST_REVEAL_REASSESSMENT  
Role: bounded support mismatch_geometry; not a final nonauthor audit.  
No native verifier was called. This file contains a proved conditional reduction and an exact hostile auxiliary example; neither is alternative A or B. The mismatch/eigenfunction mechanism is a reconstruction of established ideas, not a novelty claim. The root separately read Ikehata arXiv:1912.05139 and reports that its Section 1.1 already supplies the conjugate-eigenfunction/multiplicity mechanism and the non-Lipschitz H_0^1 point; this support role does not use that unread paper as a proof dependency.

## Hypotheses and notation

Fix the original k>0 and d in S^2. Let D_1,D_2 be bounded open sets with C-infinity boundary and connected exteriors G_j=R^3 minus closure(D_j). The obstacles and their boundaries may be disconnected. Let U_j=exp(ik x dot d)+u_j^s be their physical sound-soft fields with the original coefficient-one plane wave and outgoing scattered fields. Assume the full complex far fields agree. Let E be the unbounded connected component of G_1 intersect G_2.

Define

    Omega_j = G_j minus closure(E).

These are bounded open sets. They need not have Lipschitz boundaries. In particular, do not silently replace them by D_other minus closure(D_j), or assume G_1 intersect G_2 is connected.

## Dependencies

1. Exterior Rellich uniqueness: a radiating Helmholtz solution outside a ball with zero far field vanishes there.
2. Interior unique continuation for constant-coefficient Helmholtz solutions: such solutions are real analytic; a real or complex solution vanishing on a nonempty open subset of a connected open domain vanishes throughout the domain.
3. Smooth-boundary regularity for the physical exterior Dirichlet solution: U_j and its first derivatives extend continuously to the boundary on bounded exterior subsets; in fact the solution is smooth up to that boundary.
4. The scalar Sobolev chain rule and approximation of compactly supported H^1 functions by smooth compactly supported functions.
5. Only for the optional component-finiteness consequence: compactness of H_0^1(B) into L^2(B) for a containing ball B.

The geometric argument and scalar threshold proof below are given explicitly. They do not require a regularity theorem for Omega_j.

Primary contextual reference, read after the initial derivation: David Colton and Rainer Kress, “Looking Back on Inverse Scattering Theory,” OWP 2017-24, DOI 10.14760/OWP-2017-24; paper_id=OWP-2017-24, theorem_id=Theorem 2.2, arXiv_id=not supplied by this source. Their theorem states, under the paper's bounded-domain and connected C^2-boundary convention: if two sound-soft scatterers have coinciding far fields for every observation direction and every incident direction at one fixed positive wavenumber, then the scatterers coincide. This theorem does not apply to the original one-incidence target. Its proof uses a bounded filled mismatch region and explicitly warns that bounded components of the common complement cannot be ignored. The proof creates infinitely many independent eigenfunctions by varying incidence; our data supply only the two real components below. No all-incidence conclusion is imported here.

## Conditional reduction theorem

If D_1 differs from D_2, at least one Omega_j is nonempty. For every nonempty connected component C of either Omega_j, the functions Re(U_j)|_C and Im(U_j)|_C belong to H_0^1(C), solve

    integral_C grad(v) dot grad(phi) = k^2 integral_C v phi

for every real phi in H_0^1(C), and are linearly independent over R.

Consequently, k^2 is a Dirichlet eigenvalue of multiplicity at least two on every such C. Each Omega_j has finitely many connected components. This is a necessary condition for a physical counterpair, not a contradiction.

## Proof

### Equality is used only in E

Outside a large ball containing both obstacles, u_1^s-u_2^s is outgoing and has zero far field. Rellich uniqueness makes it zero there. Unique continuation inside E then gives U_1=U_2 throughout E. No equality is asserted in any bounded component of G_1 intersect G_2.

### Boundedness and nonemptiness

For a sufficiently large ball B, its exterior lies in E; therefore Omega_j is bounded.

A smooth-domain obstacle is regular open: D_j=int(closure(D_j)). If both D_2 subset closure(D_1) and D_1 subset closure(D_2), their closures, hence their interiors, agree. Thus distinct obstacles imply, after exchanging indices if needed, that D_2 minus closure(D_1) is a nonempty open set. It lies in G_1 and every one of its points has a small ball inside D_2, disjoint from E. Therefore it is contained in Omega_1.

### Every induced boundary point is a genuine zero

Take q in boundary(Omega_j). It belongs either to boundary(G_j), or to G_j intersect boundary(E).

In the first case U_j(q)=0 by its own physical sound-soft condition.

In the second case let ell be the other index. Since q is approached from E, q belongs to closure(G_ell). If it belonged to G_ell, a small ball about q inside G_j intersect G_ell would meet E and connect q to E, contradicting q in boundary(E). Hence q belongs to boundary(D_ell). Approach q through E. There U_j=U_ell, and U_ell tends to zero by its whole-boundary condition. As q lies inside G_j, U_j is continuous there, so U_j(q)=0.

This proves continuous zero boundary values for U_j on Omega_j without any continuation through D_j. Bounded common-exterior holes are included in Omega_j rather than crossed by an unjustified equality argument.

Each connected component C of Omega_j is open, and boundary(C) subset boundary(Omega_j): a point inside Omega_j has a small connected ball in Omega_j, so cannot be a boundary point of a different component. Thus the same zero-boundary statement holds on C.

### The H_0^1 step tolerates tangencies and irregular intersections

Let v be Re(U_j)|_C or Im(U_j)|_C. By smooth up-to-boundary regularity on a bounded part of the original smooth exterior, v belongs to H^1(C), is continuous on closure(C), and vanishes on boundary(C).

For epsilon>0 define

    v_epsilon = sign(v) max(|v|-epsilon, 0).

The set {|v|>=epsilon} in closure(C) is compact and disjoint from boundary(C), so v_epsilon has compact support inside C. The Sobolev chain rule gives

    grad(v_epsilon) = 1_{|v|>epsilon} grad(v) almost everywhere.

The functions converge to v in L^2. Their gradients converge to grad(v) in L^2 as epsilon decreases to zero: the only possible limiting difference is on {v=0}, where grad(v)=0 almost everywhere. Here the latter statement can be seen directly because v is smooth in C: points of {v=0} with nonzero gradient lie locally in smooth surfaces of three-dimensional measure zero; the remaining points have gradient zero.

A compactly supported H^1 function in C can be extended by zero and mollified at sufficiently small radii, giving C_c^infinity(C) approximations. Thus each v_epsilon belongs to H_0^1(C), and closedness gives v in H_0^1(C). No trace theorem for the possibly non-Lipschitz set C was used.

### Eigenfunction equation

The Helmholtz equation holds classically inside C. Testing it against C_c^infinity(C) gives the displayed weak equation. Both sides are continuous in the H_0^1(C) norm, so density extends it to every phi in H_0^1(C).

### Physical asymptotics force real linear independence

Suppose a Re(U_j)+b Im(U_j)=0 on C, for real constants a,b. This combination solves the real Helmholtz equation throughout the connected original exterior G_j. Unique continuation gives the same relation on all G_j.

Choose a unit vector e perpendicular to d. For t tending to positive infinity,

    U_j(t e)=1+O(t^(-1)),

so a=0. On the parallel ray shifted by pi d/(2k),

    U_j(t e + pi d/(2k))=i+O(t^(-1)),

so b=0. These shifts do not change the coefficient-one prescribed incident field. The two real functions are therefore independent on every C.

### Optional geometric finiteness

If Omega_j had infinitely many components, choose on each one a nonzero real eigenfunction above and normalize it in L^2. Zero-extend each into Omega_j and then into a containing ball B. The H_0^1 membership established above makes these zero extensions legitimate. Their pairwise supports are disjoint; hence they form an L^2-orthonormal sequence. Each has squared gradient norm k^2 by testing its eigenfunction equation against itself. The sequence is bounded in H_0^1(B), contrary to compactness into L^2(B). Therefore there are only finitely many components.

## Exact hostile test: multiplicity does not imply constant phase

Fix the same k>0. Let rho be the unique root in (pi,3pi/2) of

    sin(rho)-rho cos(rho)=0,

and set R=rho/k. Existence follows from the opposite endpoint signs; uniqueness on this interval follows because the derivative is rho sin(rho)<0. Write

    j_0(t)=sin(t)/t,
    j_1(t)=(sin(t)-t cos(t))/t^2,

with their removable values at zero. Define on R^3

    F(x)=-(1/k)(partial_1+i partial_2) j_0(k|x|)
        =j_1(k|x|)(x_1+i x_2)/|x|.

The power series for j_0(k|x|) shows it is entire real analytic in x. Direct radial differentiation gives (Delta+k^2)j_0(k|x|)=0; differentiation commutes with this constant-coefficient operator, so (Delta+k^2)F=0 everywhere. The sphere |x|=R is a compact smooth complete zero wall because j_1(kR)=0. The real and imaginary parts are independent, for example by evaluating on the x_1 and x_2 axes where the common radial factor is nonzero. Both are Dirichlet eigenfunctions in the ball.

Write F=A(r)(x_1+i x_2), with A(r)=j_1(kr)/r real. Its conserved current is exactly

    Im(conjugate(F) grad(F))=A(r)^2(-x_2,x_1,0).

This current is divergence free, has zero normal flux on the spherical wall, and is generally nonzero. On circles about the x_3 axis away from zeros, the phase winds once. Thus neither the Dirichlet equation nor zero normal current excludes circulating phase.

This is an auxiliary hostile example, NOT an admissible physical counterpair. In fact F=O(1/r) at infinity, whereas the original physical total field is exp(ik x dot d)+O(1/r). Therefore F-exp(ik x dot d) cannot be a physical outgoing scattered field. The example exactly identifies the physical condition that the spectral-only argument has discarded.

## Failed paths and first unsupported implication

An additional exact local crossing example and a proved conditional rational-angle lemma are in CROSSING.md. Crossing is not ruled out by the local Helmholtz equation, and the full-neighborhood analytic assumption in an angle theorem must not be silently imported at every physical intersection.

False spectral shortcut: “A real self-adjoint Dirichlet problem forces every complex eigenfunction to be a complex scalar times a real one.” The displayed ball example disproves this unless eigenvalue simplicity is added, which is forbidden in the original class.

False phase shortcut: “div(J)=0 and J dot nu=0 on the zero wall force J=0.” The same exact example disproves it.

Unsupported continuation shortcut: equality in E need not be asserted in bounded common-exterior holes. The Omega_j construction avoids this claim entirely.

Exactly one first open arrow for the original target:

    a nontrivial bounded Dirichlet component inside a connected physical
    exterior, carrying the restriction of coefficient-one plane-plus-outgoing U
    -> contradiction.

The proof above gets all the way to that physical object for every admissible counterpair, including crossing, tangent, nonnested and disconnected obstacles. It does not prove this arrow, and it does not turn a convenient common-domain zero wall into a universal mismatch theorem.

## Concrete next mathematical action

Attack the open arrow using the full exterior radiation/incident structure on the physically accessible continuation of U, while allowing repeated bounded-domain eigenvalues and vortex currents. A prospective phase or boundary-source identity must produce information stronger than finite-dimensionality, zero net current, or existence of a Dirichlet eigenfunction. Test it immediately against the explicit F above to determine which part genuinely uses the plane-plus-outgoing condition.

## Reproducibility

The assertions are exact analytic arguments, with no floating-point numerical certificate. Reproduce the Bessel identity by differentiating sin(kr)/(kr) as displayed. The contextual PDF and extracted text are in downloads/ under this support directory. Extraction used the already installed pdftotext executable; the attempted pypdf extraction failed because pypdf was absent and no package was installed. Raw search output is in search_outputs.json. The first native theorem-search response is also preserved in the parent conversation tool log; its unrelated results were not used as premises.
