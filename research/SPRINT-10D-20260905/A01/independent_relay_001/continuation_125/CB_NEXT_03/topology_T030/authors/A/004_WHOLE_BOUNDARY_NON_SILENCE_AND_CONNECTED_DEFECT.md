# A004 — whole original walls cannot lie locally in a silent defect region

Evidence: AUTHOR_RESEARCH, NOT_SUBMITTED. A complete conditional mathematical proposition is given here, with an explicitly reconstructed local dependency. This does not solve the original CB problem or assert that a different matched pair exists. No independent acceptance is claimed.

## Statement

Let (D1,D2,U1,U2) be the hypothetical ACTUAL lawful original coefficient-one-plane CB same-data pair. Each Dj, its entire smooth boundary Gammaj, and its complete exterior Gj is connected. Suppose D1 is different from D2. Let Wj be its own-material zero extension and V=W1-W2. Then

    Gamma1 union Gamma2 is contained in support(V).            (A4.1)

Equivalently, no point of either entire original wall has a full ambient neighborhood on which V vanishes. This includes original wall portions hidden from the unbounded common fluid. It is a local NON-SILENCE statement, not a claim that V has nonzero value or nonzero normal derivative at every point.

If additionally Gamma1 intersects Gamma2, then

    support(V) is connected.                                  (A4.2)

No finite comparison-cell decomposition, transverse intersection, Lipschitz artificial cell, simple eigenvalue, symmetry, smallness, unshared-wall condition or pointwise q bound is assumed. The second assertion is explicitly scoped to intersecting original boundaries. Strict nesting, whose boundaries are disjoint, is not silently included in A4.2.

## Dependencies and exact scopes

1. Actual Uj is smooth up to its own smooth Dirichlet wall, analytic in connected Gj, has entire incident p=exp(ik d.x) and outgoing scattered part O(1/r). In particular Re Uj cannot vanish on an open subset of Gj: continuation would contradict Re Uj((2*pi*N/k)d)=1+O(1/N).
2. The own-material zero extension satisfies (Delta+k^2)Wj=qj delta_Gammaj, qj=partial_nuj Uj, nuj directed material to own fluid. This follows from integration by parts with inner domain normal -nuj; zero value trace removes a double layer. Wj belongs to H1_loc and is continuous. No physical Helmholtz continuation through material is asserted.
3. The finite-boundary-order lemma for a nonzero REAL Helmholtz solution, smooth and zero on a one-sided smooth graph, is the complete lemma read in `inputs/continuation_076/phase070/dependencies/C033.md`. Its full harmonic-lift/signed-frequency proof is included there and no historical verdict is used. The further tangent-sheet and propagation steps needed here are proved below, with a possibly bounded common-fluid component in place of E.

There is no imported public theorem, no arbitrary source choice and no numerical assertion. The usual Sobolev reading is H1_loc for Wj,V, H^(1/2) values and H^(-1/2) normal traces on smooth patches. The local proof uses the stronger actual smooth regularity already supplied by the lawful forward problem.

## Lemma 1 — no tangent second zero sheet on accumulating open fluid fibers

Let u be a real nontrivial own-side Helmholtz solution, smooth to z=f(s), zero there, defined on z>f(s). Suppose g is another smooth graph tangent to f at0: f(0)=g(0)=0, Df(0)=Dg(0)=0. There cannot be an open set A accumulating at0 on which g>f and u(s,g(s))=0.

Proof. Choose a smooth extension u_tilde of u through the original wall solely to discuss jets; it need not solve the PDE below f. Define

    F(s)=integral_0^1 partial_z u_tilde(s,f(s)+t(g(s)-f(s))) dt.

For s in A the entire segment lies in the true solution side, and the fundamental theorem of calculus gives F=0. Since A is open, every derivative of F is zero on A. Continuity and accumulation imply that every derivative is zero at0.

By the stated finite-order lemma let P_m be the first nonzero homogeneous Taylor polynomial of u at0. The true-side equation and zero graph trace give Delta P_m=0 and P_m(s,0)=0. Because f,g=O(|s|^2), the degree m-1 term of F is partial_z P_m(s,0); it is zero by flatness. A harmonic polynomial whose value and normal derivative vanish on a plane is zero: in P=sum z^a p_a(s), p0=p1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a force all coefficients zero. Contradiction. No normal derivative was divided by, and A need not contain a cone.

## Lemma 2 — common-patch propagation in ANY actual common-fluid component

Let J be any connected component of G1 intersect G2, bounded or unbounded, on which the actual fields agree. Let C_J comprise points where Gamma1 and Gamma2 coincide on a neighborhood, have the same material side, and their common exterior half-neighborhood belongs to J. Then C_J is open and closed in EACH whole original Gammaj.

Proof. Openness is definitional. If x_n in C_J tends to x in Gamma1, then x lies in Gamma2 and boundary(J), and continuity gives nu1(x)=nu2(x). Write the two local surfaces as z=f1(s), z=f2(s), with material below and common normal e3 at x=0. In a sufficiently small cylinder their common exterior above max(f1,f2) is connected: join points by vertical segments to a fixed height above both graphs, then horizontally. It meets J because x is a boundary point of J. Hence this ENTIRE local common exterior belongs to J, on which U1=U2.

If {f2>f1} accumulates at0, equality in that true common fluid and the zero trace on Gamma2 give Re U1(s,f2(s))=0 on its accumulating open positive-gap set. Lemma1 contradicts this. Interchanging1,2 excludes accumulation of {f1>f2}. Thus the graphs agree near0, with the same material side and common fluid in J; x belongs to C_J. This proves closedness in Gamma1; exchange indices for Gamma2.

Consequently, when the original entire boundaries are connected, C_J nonempty implies Gamma1=Gamma2. The materials then agree: the complement of this common surface is the disjoint union Dj union Gj, whose two members are connected by the stated hypotheses. Their unbounded component is Gj for both j, so their bounded component is the same Dj. This last argument imports no hidden change of topology.

This reconstructs exactly WHY replacing E by a bounded J is legal: local common fluid remains in the SAME equality component, all field evaluations are true-side evaluations, and nontriviality comes from each actual connected exterior and original plane. It does NOT assert equality on a hidden J merely from equality on E.

## Lemma 3 — every nonempty own-wall patch has a nonzero actual source somewhere

If qj vanished identically on an open original wall patch, the local zero extension would solve homogeneous Helmholtz across that patch, since its value trace and source term both vanish there. Interior regularity/analyticity and its zero value on an open material-side half-ball would force it to vanish on the fluid side. Continuation in connected Gj contradicts the original plane asymptotics. Thus qj cannot vanish identically on any such patch. This provides support of the individual source on all Gammaj, without pointwise lower bounds.

## Proof of A4.1

Suppose x in Gamma1 had an ambient ball B with V=0. Then (Delta+k^2)V=0 there. If any y in Gamma1 intersect B were not in Gamma2, a smaller ball around y avoiding Gamma2 would give q1 delta_Gamma1=0 on a nonempty wall patch, contradicting Lemma3. Therefore Gamma1 intersect B is contained in Gamma2. Shrinking about x, the two embedded smooth surfaces coincide on a patch, and their material sides are either the same or opposite.

Opposite sides are impossible: the fluid1 side there lies in D2, where V=U1. The assumed zero V gives U1=0 on a nonempty open part of its own true exterior, a contradiction.

For the same side, the common exterior half-ball has U1=U2 because V=0. It lies in some connected common-fluid component J; interior continuation gives equality on J. Thus C_J is nonempty. Lemma2 and entire-boundary connectedness force D1=D2, contrary to the distinct-pair hypothesis. Hence no such x exists. Exchange indices to obtain the assertion on Gamma2.

The genuinely global step is the clopen continuation of an ACTUAL common patch in the SAME equality component J. The source nonvanishing and same-side distinction are essential for reducing a silent defect neighborhood to that legal continuation problem. Arbitrary freely chosen nonradiating sources do not have these properties.

## Proof of A4.2

Write Gamma=Gamma1 union Gamma2. Under the stated intersection hypothesis it is connected; by A4.1 it is contained in S=support(V).

For x in S outside Gamma, let C be its connected component of R3\Gamma. On C, V is an analytic Helmholtz solution. It is not identically zero there, otherwise x would have a zero neighborhood. By interior unique continuation its support contains ALL of C, and hence closure(C). C must be bounded: an unbounded C meets the open region beyond the compact support of V, which would force V=0 throughout C. Its nonempty boundary lies in Gamma, so the connected set closure(C) meets Gamma.

Every point of S is in Gamma or in one of these closures of active open components. Therefore S is a union of a connected Gamma and connected sets each meeting Gamma; it is connected. The family can be infinite. No finite-cell or Lipschitz assumption enters this support argument.

## Why this does not prove the contested vanishing propagation

A4.1–A4.2 constrain where the ACTUAL compact discrepancy can live. They do not say that V solves homogeneous Helmholtz across its original source walls. On those walls its actual normal-source jumps remain. Connected support consequently does not extend zero from E across a source-bearing seam, and A002 proves that the collar-zero set is not closed when an exposed transverse seam occurs.

On hidden H, V=U1-U2 can still be zero or nonzero. On D2 intersect G1 it remains U1, on D1 intersect G2 it remains -U2, and in common material it remains zero. No hidden component or whole wall is removed. The original all-mode exterior condition is unchanged; compactness of V is used only in the bounded-component step for A4.2.

## First unproved arrow, prior scope and reproduction

First unproved arrow toward the target: turn this connected, actual-source-supported discrepancy into a contradiction or a fully realized different original-p pair. The relation itself supplies neither a sign/coercivity estimate nor a whole-boundary Cauchy propagation across the source interfaces. It is not an accepted new uniqueness range.

The tangent-sheet and clopen contact machinery is OLD C033 material, reconstructed above for an arbitrary equality component J. The stated whole-wall support consequence and its intersecting-boundary connected-support corollary are AUTHOR deductions; documented-corpus/world novelty remains UNKNOWN pending targeted comparison. Correctness, novelty, terminal usefulness and acceptance are separate.

Reproduce Lemmas1–3 and the two proofs, checking especially that equality in J is derived from an assumed silent neighborhood and never inferred from E. No computation, finite-mode truncation, spectral kernel deletion, uniform normal lower bound, verifier call or formalization is involved.
