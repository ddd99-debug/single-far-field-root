# Exact global incidence-extraction test, with whole-wall conditions retained

This is a scoped standalone statement, not the original uniqueness theorem. Fix k>0 and d in S^2. Put H_mu(x)=integral exp(ik theta.x) dmu(theta), with unnormalized area measure dS on S^2. Outgoing far fields use s(r omega)=exp(ikr) f(omega)/r+O(r^-2). All obstacles below are bounded open one-sided C-infinity sets with connected exteriors; components are allowed.

(A) Suppose the SAME entire incidence q has actual total fields U_j=q+s_j on one or more such obstacles, with zero WHOLE boundary traces and a common outgoing far field f. On EACH actual exterior separately, conjugation gives the actual total field conjugate(U_j) with common entire incidence

Jq=conjugate(q)+H_h,    h(theta)=-ik/(2pi) conjugate(f(-theta)),

and common outgoing far field Jf(theta)=conjugate(f(-theta)). This operation is antilinear and its square is the identity. No equality through solids or inaccessible components is used. If q=c exp(ik d.x)+H_g with c nonzero and g a nonzero smooth density, no field obtainable from this one collection {U_j} by finitely many scalar linear combinations and these exact conjugations has pure incidence exp(ik d.x). Indeed the resulting incidence space is span_C{q,Jq}, and the plane has positive L2 distance from that span on every nonempty bounded open set. The positive constant depends on that set and the given fields; no uniform bound is claimed.

(B) For the same q=c exp(ik d.x)+H_g, there is no constant-coefficient finite-order differential operator P(partial) such that P(partial)q=exp(ik d.x). More generally the conclusion holds for any nonzero continuous density g. This is an incidence obstruction before imposing walls; it does NOT exclude variable-coefficient operators, coupled combinations of separately filtered fields, or nonlinear changes of geometry.

(C) For any one actual field U=q+s as in (B), define, wherever all evaluations are in its actual exterior,

A_L U(x)=L^-1 integral_L^(2L) exp(-iks) U(x+s d) ds.

As L tends to infinity, A_L U tends to c exp(ik d.x) in C^m on every fixed compact set, for every finite m. Consequently on each fixed old whole boundary the normalized trace c^-1 A_L U tends uniformly to the nonzero plane trace and has modulus at least 1/2 for all sufficiently large L. This conclusion applies separately to both members of an actual auxiliary same-data pair. The averaged fields have translated sources; they do not retain the original walls. If a zero extension of U is used, its full distributional source is alpha delta_boundary with alpha=partial_nu U, and averaging translates this entire source. No normal source is discarded.

(D) A concrete actual two-wall test, reconstructed here rather than assumed, is the following at k=1,d=e3,tau=1/1000:

q_tau=(1-i tau) sin(r)/r+tau cos(z), s_tau=tau exp(ir)/r,
V=q_tau+s_tau=sin(r)/r+tau cos(z)+tau cos(r)/r.

There are unique real analytic positive radial roots rho_n(theta) in |rho_n-n pi|<1/10, n=1,2, and the two radial interiors D_n have zero total field on BOTH entire boundaries, connected exteriors and the same nonzero outgoing far field tau. Their complete common-entire-incidence space is span_C(q_tau). This explicit pair and classification are antecedents of the present test, included with full proof, not new original-plane results. Here V is real and Jq_tau=q_tau, so time reversal produces no new incidence. For every L>=10000 and every |x|<=7,

|(2/tau) A_L V(x)-exp(iz)| <= 2(1+tau)/(tau(L-7))+1/L < 1/2.

Thus the extraction fails on BOTH whole old walls, quantitatively. Moreover for every L>1 the entire incidence A_L q_tau is NOT in span_C(q_tau). No outgoing common correction can make this SAME averaged incidence a same-data solution on both fixed obstacles. The same is true for the pure plane. Separate old-wall corrections therefore do not preserve a common far field. This does not prohibit changing the walls in a coupled construction.

(E) Suppose U=q+s on an actual connected exterior, q=c exp(ik d.x)+H_g with c nonzero and smooth g, and s is outgoing and NOT identically zero. For all sufficiently large |x|, q is nonzero and the normalized trial V=(exp(ik d.x)/q)U has the form exp(ik d.x)+w, with w satisfying the Sommerfeld condition and far field f/c. If V solves the homogeneous Helmholtz equation outside any sufficiently large ball, then g=0. Thus for nonzero g this exact pointwise normalization, even where it preserves old zero traces, fails the global homogeneous-field condition already in the remote exterior. It leaves an actual volume residual; it does not give a physical same-plane pair. No assertion is made about a different multiplicative factor or an additional coupled field/wall correction.

The elementary arithmetic certificate concerns only the stated uniform margins, not numerical PDE approximation. No new original-admissible same-plane pair, full-class uniqueness, physical continuation or formalization is asserted. Original Goal ACTIVE_UNRESOLVED.
