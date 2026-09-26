# Complete author proof for C085 R4 STATEMENT.md

## 0. Dependencies and exact scope

The exact original input, current USER_ATTACHMENT, COMMON_INPUT, complete C084 Part II and complete B4_CARRYING_FOUNDATIONS were read. C084 Part II supplies the optional one-active-component reduction and the actual handling of hidden fluid; it is not needed to prove the local kernel statements. B4 F1-F3 supply smooth original-wall regularity, interior analyticity, outgoing Rellich uniqueness and direct uniqueness on connected exteriors. No historical verdict is a premise. The proof works on smooth ORIGINAL walls and full true exteriors. It never integrates over the potentially rough boundary of the filled union.

The standard fixed-obstacle parameter dependence carried in C084's complete fixed-obstacle foundation supplies differentiability in real k>0 of U_C and of the Dirichlet Green kernel away from its source. One can also obtain the needed differentiated equations directly by differentiating the fixed-boundary exterior solution operator: its outgoing truncated-boundary Fredholm problem is invertible at every positive real k by direct uniqueness, so a local inverse and the incident exp(ik d dot x) are analytic in k. For Phi_C subtract the free kernel and solve with its smooth Dirichlet trace; source points in the compact neighborhood of A stay a positive distance from C.

The bounded smooth Dirichlet Laplacian on A has compact resolvent (Rellich compactness for H_0^1(A) into L2(A), followed by the self-adjoint compact inverse). Thus its k^2 eigenspace is finite dimensional and has a real orthonormal basis. No bound on multiplicity or simplicity is assumed.

## 1. Potential sign and correction

By definition L S_C g=-g delta_Gamma in G_C, for L=Delta+k^2. A single-layer potential is continuous across Gamma; this follows locally from its weak 1/|x-y| singularity plus a smooth background correction. Hence F=U_C-S_Cg is continuous and its trace is zero when V_Cg=gamma U_C. It solves LF=0 on each side of Gamma, is zero on the whole boundary of C, and F-p is outgoing. Restriction to the connected actual exterior G_D therefore has every property of the actual U_D. Direct uniqueness identifies it as such. No inversion of V_C is used.

Its interior restriction h belongs to the Dirichlet eigenspace on A. The distributional source for a continuous piecewise smooth function with trace zero is its same-oriented derivative jump: LF=(q-partial_nu h)delta_Gamma. Comparing with LF=g delta_Gamma yields q=g+partial_nu h.

For completeness, extend an interior Dirichlet eigenfunction h by zero to G_C outside A; write this extension h_0. Integration by parts gives Lh_0=-(partial_nu h)delta_Gamma. Both S_C(partial_nu h) and h_0 solve that source equation, vanish on boundary(C), and are outgoing (h_0 is compactly supported). Their difference is a homogeneous outgoing Dirichlet solution in G_C. No jump remains, so local elliptic regularity applies through Gamma. Direct uniqueness gives S_C(partial_nu h)=h_0.

Thus correcting g to q subtracts exactly h_0 from F and changes nothing in G_D. For two shapes, if each complete boundary equation holds and their two layer fields agree in the common exterior (or merely have equal full far fields), their actual physical total fields have equal full far fields. Every wall of C remains in each PDE. No density identification beyond the stated correction is required to conclude realization.

## 2. Derivative residual is the exact interior defect

Hold g fixed while differentiating the kernel and background response at k. Put

    H = partial_k U_C - (partial_k S_C)g.

Differentiating L_k U_C=0 and L_k S_Cg=0 inside A gives

    L_k H = -2k (U_C-S_Cg) = -2k h in A.

For each real psi_a with L_k psi_a=0 and zero boundary trace, the ordinary Green identity on ALL of A gives

    integral_A (psi_a L_k H - H L_k psi_a)
       = integral_Gamma (psi_a partial_nu H - H partial_nu psi_a)
       = - integral_Gamma H rho_a.

The left side equals -2k integral_A psi_a h. Therefore integral_Gamma H rho_a=2k integral_A psi_a h. On Gamma, H=gamma partial_k U_C-(partial_k V_C)g. This proves r_a(g)=-2k integral_A psi_a h.

Since h is in the complete eigenspace, h=sum_a c_a psi_a with c_a=integral_A psi_a h=-r_a(g)/(2k). Section 1 now gives

    q=g+partial_nu h=g-(1/(2k))sum_a r_a(g)rho_a.

In particular vanishing of all residuals is equivalent to h=0, and then exactly to g=q. This also covers m=0: h=0 immediately.

To compute the gauge matrix, take any interior basis vector psi_b. The already proved identity S_C rho_b=(psi_b)_0 yields L_k (partial_k S_C)rho_b=-2k psi_b inside A. Green's identity with psi_a now gives

    integral_Gamma rho_a (partial_k V_C)rho_b
       =2k integral_A psi_a psi_b=2k delta_ab.

This derivation retains the full background-dependent derivative in the integrand. The matrix is independent of C because a COMPLETE interior Dirichlet mode extended by zero has no exterior response. It does not say the physical field, the physical residual for arbitrary g, or the shape problem is independent of C.

## 3. Exact spherical hostile calculation

Let a=pi/k in the original coordinates and t=d dot theta. No scaling of the target or change of direction is needed. The complete actual sphere solution exists and is smooth. Rotational invariance about d makes its normal trace a smooth function q(t). Only its l=0 and l=1 orthogonal projections are needed; all other components remain in the exact physical field.

The incident plane has projections j_0(kr) and 3i j_1(kr)t. These follow directly by integrating exp(ikr t) against 1 and t on [-1,1]. The outgoing radial equation for the l=1 scattered coefficient has solution proportional to h_1^(1)(kr), with its proportionality fixed by the zero value at r=a. Thus

    q_1=3ik[j_1'(pi)-j_1(pi)(h_1^(1))'(pi)/h_1^(1)(pi)].

Using j_1(z)=sin(z)/z^2-cos(z)/z and h_1^(1)(z)=-exp(iz)(z+i)/z^2, direct differentiation gives

    j_1' h_1^(1)-j_1 (h_1^(1))'=-i/z^2,
    h_1^(1)(pi)=(pi+i)/pi^2,
    q_1=3k/(pi+i).

The l=0 incident trace j_0(pi)=0 already vanishes, so its l=0 outgoing coefficient is zero (h_0^(1)(pi) is nonzero), and q_0=k j_0'(pi)=-k/pi=rho.

Since integral_Gamma t^2 dS=4pi a^2/3, orthogonality gives

    M := integral_Gamma q(t)t dS = 4pi a^2 k/(pi+i).

For g_lambda=q+lambda rho, the constant-square term has zero t moment. The cross term gives

    integral_Gamma (|g_lambda|^2-|q|^2)t dS
      =2 Re(conjugate(lambda)rho M)
      =-8pi^2 Re(conjugate(lambda)/(pi+i)).

For real lambda this is -8pi^3 lambda/(pi^2+1), a nonzero real slope. Every g_lambda satisfies the same first-kind equation because V rho=0, and every exterior field is the same because S rho=0 there. Thus naive density pressure can take every real value with all those constraints unchanged. The actual q and its actual pressure never change.

Also q has mean rho. Orthogonal projection onto the constant kernel therefore shows that q-rho has the minimum L2 norm in q+span_C{rho}; it is not q. For this g_lambda, F_lambda restricted to A equals -lambda h and the exact derivative correction in section 2 is q. This executes the repair rather than merely proposing it.

## 4. An accessible strict-difference wall exists despite rough intersections

Let D1 and D2 be distinct admissible obstacles. One-sided regular-open geometry implies that, after swapping indices if needed, D2 intersect G1 is nonempty. Indeed a material difference point lying on the other wall has a small material ball meeting that wall's exterior half-chart, hence a strict open material difference.

Let E be the unbounded common exterior. It is a nonempty proper open subset of the connected G1 because D2 intersect G1 is nonempty and excluded from E. Thus its relative boundary in G1 is nonempty: otherwise it would be both open and closed in connected G1. Pick x_* there. The ordinary boundary of a component of G1 intersect G2 lies in closure(D1) union closure(D2). Since x_* is in G1 and cannot be an interior point of D2, it lies in Gamma2 intersect G1.

Choose an ORIGINAL smooth Gamma2 boundary half-chart about x_* whose closed smaller chart lies in G1. Its connected G2 half intersects E, since x_* is a boundary point of E. That entire half-chart is therefore in E. This produces an exposed strict-difference wall patch with positive clearance from D1. It assumes no regularity, finite perimeter, transversality, or finite wall-intersection decomposition of the filled union. Hidden fluid may have arbitrarily many components; none was assigned an equality or discarded.

## 5. Green detection from every open common patch

Let Phi_j be the outgoing Green function in G_j, vanishing on the COMPLETE Gamma_j, with L Phi_j=-delta. It has local form exp(ik|x-z|)/(4pi|x-z|)+a smooth function near any source z in G_j. Its symmetry Phi_j(x,z)=Phi_j(z,x) follows from Green's second identity on the exterior with small balls around x and z removed: whole obstacle values vanish, the two outgoing outer-sphere terms cancel in the limit, and the small-sphere fundamental singularities leave the two kernel values. There are no hidden-region cuts in this identity.

Suppose, for contradiction, that Phi_1^infinity(.,z)=Phi_2^infinity(.,z) for every z in nonempty open O subset E. For fixed z in O their difference has no source singularity because the identical free fundamental terms cancel. It solves homogeneous Helmholtz on E and is outgoing. Rellich and analytic continuation give Phi_1(x,z)=Phi_2(x,z) for all x in E. For each fixed x in E, reciprocity and interior analyticity in z continue this equality from O to all of E; the kernel difference is smooth even at z=x because again the singularities cancel. Thus the kernels agree for all x,z in E.

Take the exposed strict-difference x_* from section 4. For each fixed z in E, z unequal to x_*, let x approach x_* through its E half-chart. The Phi_2 trace is zero, while Phi_1 is smooth across x_* because x_* belongs to G1. Therefore Phi_1(x_*,z)=0 for every z in E. Now let z approach x_* through that same half-chart. The Green kernel Phi_1(x_*,z) has the nonzero free 1/(4pi|z-x_*|) singularity plus a bounded smooth remainder, because x_* has positive distance from D1. It cannot be zero along this approach. Contradiction.

Finally assume the original physical pair is same-data, so its actual U is common on E. It is analytic and cannot vanish on an open subset: continuation in a connected original exterior would contradict the unit plane at infinity. From the established Green detection, choose a source z0 in O and observation direction with nonzero difference. That scalar Green far-field difference is continuous (indeed analytic) in z, so remains nonzero on a smaller open neighborhood. U cannot vanish on that entire neighborhood. Choosing z there proves simultaneous nonvanishing.

## 6. What this closes and what it does not

The exact false implication is: a density solving a whole first-kind equation must already be the physical normal derivative. Section 3 refutes it within an ACTUAL unit-plane solution. Sections 1-2 repair it without replacing geometry, changing incidence or deleting background. The stronger correct implication is that COMPLETE equations plus full exterior equality already realize the two shapes, regardless of representation gauge.

The exact Green lemma gives a valid bridge for R2's small common obstacle insertion. It does not assert that the originally fixed C can be changed while preserving an original ambiguity. A theorem that every hypothetical same-data pair is broken by some added common ball has quantifiers 'for every pair there exists a perturbation'; it is not 'there are no pairs at the original background.' This remains the first unclosed original physical arrow.

## Reproduction

Read STATEMENT.md and this full proof, then execute HOSTILE_TEST_STDLIB.py with the already installed interpreter. The program only verifies exact Laurent-polynomial low-mode algebra over Q[i] used above; it neither discretizes a wall nor approximates the full physical field. HOSTILE_TEST.py preserves the first attempted SymPy version, which failed because SymPy is absent; HOSTILE_TEST_sympy_unavailable.log is the actual failed run. SEARCH_RECORDS.json, raw search JSON and downloaded primary text record contextual searches. No executable test is promoted to a proof of the full original inverse problem. No verifier was invoked by this role.
