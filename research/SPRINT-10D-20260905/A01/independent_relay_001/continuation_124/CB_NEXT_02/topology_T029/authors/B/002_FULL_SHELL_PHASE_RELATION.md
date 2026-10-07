# 002. Full shell phase relation for the actual original-plane source

Evidence grade AUTHOR_RESEARCH; a preparation interface, not a new CB exclusion. It will be specialized to A's shared object. No second wall, shell eigenvalue or inverse is assumed to exist by this calculation.

## 1. Hypotheses, physical object and spaces

Fix the original k>0, d in S2, p(x)=exp(ik d.x), coefficient one. Let A and B be bounded C-infinity materials with their complete boundaries and own exteriors connected, with closure(A) strictly inside B. Let Omega=B minus closure(A) be connected. If connectedness of this comparison fluid has not been proved for a proposed pair, apply the full relation separately to its components and retain all components; the following presentation concerns the connected nested case only. This is a selected class, not a reduction of general CB. Both boundaries are actual complete walls; no shared exposed boundary is introduced.

U_A=p+P_A[-p|boundary A] is defined only on its own complete exterior. Put Sigma=boundary B, g=U_A|Sigma, and nu=the normal pointing out of B. On Sigma let Lambda_B be the outgoing exterior Dirichlet-to-Neumann operator, with derivative along nu. Let

q_B[p] = partial_nu p - Lambda_B(p|Sigma).

This is exactly the normal trace of the actual unit-plane total field for B. It is not an independently choosable load. Exterior uniqueness gives on Sigma

(2.1) partial_nu U_A = Lambda_B g + q_B[p].

Only U_A-p is outgoing. Every exterior angular mode and resonance relation is included in Lambda_B. No enclosing-sphere diagonalization is assumed.

For a fixed smooth geometry use H^(s+1/2)(Sigma) Dirichlet traces and H^(s-1/2)(Sigma) normal traces, with s sufficiently large for the displayed smooth formulas; distributional duality yields the standard lower regularity forms. No uniform geometry constant is asserted.

## 2. Whole kernel, not a simple eigenvalue assumption

Let E=ker(-Delta_Omega,D-k^2) in H^1_0(Omega), including its ENTIRE finite-dimensional real eigenspace. Choose any real L2(Omega)-orthonormal basis phi_1,...,phi_N; N may be zero or any allowed multiplicity. Write

t_j=partial_nu phi_j|Sigma; T c=sum_j c_j t_j; S=range T.

The outward shell normal on boundary A is -nu_A and on Sigma is nu. The Green compatibility for shell Dirichlet data (0,g) is

(2.2) integral_Sigma g t_j dS=0 for EVERY j.

This is complex bilinear when g is complex; since t_j is real it is also the vanishing of the corresponding complex Hilbert pairing. It follows from applying Green's identity to the shell solution and phi_j, with both boundary pieces retained. At the inner piece g=0 exactly, not approximately.

For compatible g let W_g be the unique solution orthogonal to E of

(Delta+k^2)W_g=0 in Omega, W_g|boundary A=0, W_g|Sigma=g.

Existence follows from the Dirichlet Fredholm alternative: extend the boundary data, solve in E-perp, and use (2.2) as the full solvability condition. Define Dg=partial_nu W_g|Sigma. D is a REAL operator on compatible data. Its compressed boundary pairing is symmetric by Green's identity. This does not assert a Dirichlet inverse at resonance or discard the kernel.

Every shell solution with these traces is W_g+sum c_j phi_j. Thus the complete outer matching relation is

(2.3) (D-Lambda_B)g + T c = q_B[p], together with (2.2).

The inner normal trace is not a free extra datum: it is

(2.4) q_A = partial_nu_A W_g|boundary A + sum c_j partial_nu_A phi_j|boundary A,

where nu_A points from A into Omega. It must be that of the actual U_A. Conversely if (2.2)-(2.3) hold, glue W_g+sum c_j phi_j to the exterior field p+P_B[g-p|Sigma]. Both value and normal trace match on Sigma. The glued field solves the Helmholtz equation throughout the actual A exterior, is zero on its whole boundary, and has outgoing scattered part; exterior uniqueness identifies it with U_A and enforces (2.4). No field has been continued through either solid.

The maps and sums are infinite-dimensional on Sigma even though E is finite-dimensional. The dimension N is paid by the actual shell, never preset. If T c=0, the corresponding shell eigenfunction has zero Cauchy data on the entire outer boundary; local zero extension and unique continuation imply it vanishes. Thus T is injective, not necessarily quantitatively well conditioned.

## 3. Full remaining phase on a proposed real-zero wall

Suppose A actually constructs a complete Sigma in true fluid on which Re(eta U_A)=0 with its stated smooth, nowhere-zero boundary multiplier eta. Put P=Im(eta U_A), a REAL function on the whole Sigma. Then

(2.5) g=i eta^(-1) P.

The whole remaining phase relation is

(2.6) integral_Sigma i eta^(-1)P t_j dS=0 for all j,

(2.7) (D-Lambda_B)(i eta^(-1)P)+T c=q_B[p].

Neither eta nor P is new illumination freedom. Multiplication by eta does not commute with D or Lambda_B. If eta is spatially variable, Re(eta U_A) is not an interior Helmholtz field, so it cannot be called a shell eigenfunction. Formula (2.6)-(2.7) avoids that invalid inference and retains all commutators implicitly in their correct order.

For the special case of a CONSTANT phase eta=exp(-i alpha), define Q=exp(-i alpha)q_B[p]. Write Lambda_B=R+iI as real operators on real boundary functions, K=S-perp, and let Pi_K denote the L2-real orthogonal projection. D maps compatible real traces to real normal traces. From g=i exp(i alpha)P and c=exp(i alpha)(a+ib), (2.3) is exactly

(2.8) Re Q=I P+T a,
(2.9) Im Q=(D-R)P+T b,
(2.10) P in K.

Consequently the remaining REAL phase is subject to TWO full nonlocal equations

(2.11) J P=Pi_K Re Q, where J=Pi_K I|K,
(2.12) L P=Pi_K Im Q, where L=Pi_K(D-R)|K.

All surface measure factors belong to the actual Sigma. These equations use both outer value and flux, the full shell kernel, and the exact original-p normal q_B[p]. They are not a collection of finite moments.

## 4. A usable structural restriction: phase cannot be a freely chosen shell load

For real smooth v, the exterior Green identity and outgoing farfield expansion in convention s=exp(ikr)f/r give

(2.13) integral_Sigma v I v dS = k ||G_B v||^2_L2(S2).

If the right side is zero, the outgoing field P_B[v] vanishes by its complete expansion/Rellich uniqueness, and v=0. Thus J is strictly positive as a quadratic form on K. In particular (2.11) has AT MOST ONE real solution P in K. Combining a shell resonance with an arbitrary real phase trace cannot create additional source freedom.

This injectivity is not a bounded inverse or a quantitative repair. On a smooth compact boundary I is smoothing (its singular principal part cancels between outgoing and incoming DtN), and high angular frequency radiation can be arbitrarily weak. Accordingly no lower bound ||Jv||>=c||v|| in a fixed equal-order Sobolev norm follows from (2.13). In particular source-specific range membership and (2.12) still have to be established, and a finite truncation would erase precisely this cost.

For an exact complex second wall, P=0. Then the necessary and sufficient full nested matching condition is q_B[p] in S complexified. Equivalently Pi_K Re Q=Pi_K Im Q=0 for a constant phase. This is the full Cauchy source inclusion, not a new theorem asserting it does or does not occur.

## 5. Dependencies, cost and first gap

Dependencies: classical exterior Dirichlet uniqueness with complete outgoing radiation (argument also printed in mandatory source04 section2); Green identities; real self-adjoint Dirichlet Fredholm decomposition on the actual bounded smooth shell; actual outgoing Poisson/DtN operators from the shared task. These analytic statements are stated above with the assumptions used. No spectral simplicity, source retuning, normal-zero division, finite-mode closure or hidden continuation is used.

No numerical or symbolic computation was needed. Reproduction: derive (2.2) by pairing the actual shell field against each real phi_j; split its solution into E-perp and E; equate the outer normal to (2.1); substitute (2.5), and for constant phase take real and imaginary parts. The sign in (2.8) follows from i(R+iI)P=-IP+iRP before bringing it to the other side.

Scope: preparatory exact relation on the selected nested class; no physical state/range increment and no CB/SC conclusion. Relative/world novelty UNKNOWN; the general shell compatibility interface is treated as OLD/PREPARATION. The strict-injectivity observation is not presented as a new carrying theorem.

FIRST UNPROVED ARROW: evaluate these full source projections or their complete correction on A's concrete shared nontranslation geometry with a proved complete real-zero wall. At this write no A object file was available. This is a missing actual-object input, not a proof that the mechanism is impossible.
