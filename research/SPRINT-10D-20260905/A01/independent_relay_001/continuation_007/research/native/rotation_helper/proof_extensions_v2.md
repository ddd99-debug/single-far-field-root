# lemma lem:all-pair-frequency-separation

## statement

For any distinct original-class pair with ΔF(·;d,k)=0, the function A∞=∂qΔF(·;d,q)|k is nonzero. No sign or nonvanishing condition on the signed relative intensity is required.

## proof

Use the geometry A=G_D\closure(E) constructed above, with H not contained in D. It depends only on the two obstacles, not on frequency or direction. Let v=U_D(·;d,k), which is nonzero on the nonempty open A by analyticity, connectedness of G_D, and the physical plane-wave asymptotics. The matched fields coincide on E, so v has zero trace on ∂A and belongs to H_0¹(A).

Suppose for contradiction that A∞=0. Write dots for fixed-shape frequency derivatives at k. The complete analytic-frequency lemma embedded immediately above gives smooth one-sided traces, dot U_j=0 on ∂D_j and

    (Δ+k²)dot U_j=−2kU_j.

We must justify that W=dot U_D−dot U_H is outgoing on E; an individual frequency derivative need not be. Outside a sphere S_R containing both obstacles, let V(q)=u_D^s(q)−u_H^s(q). Its exterior representation is

    V(q,x)=∫S_R[V(q,y)∂ν_yΦ_q(x,y)−Φ_q(x,y)∂νV(q,y)]dS_y.

At q=k, V and its normal derivative vanish on S_R by the original equality and Rellich continuation. Differentiating the representation therefore kills every term differentiating Φ_q. The remaining formula represents W as an outgoing potential at the unchanged k. Its far field is exactly A∞ by differentiation of the compact-surface far-field formula. In E it solves (Δ+k²)W=−2k(U_D−U_H)=0. If A∞=0, the spherical-mode argument and continuation show W=0 throughout E.

Put w=dot U_D. Its equality to dot U_H on E gives its zero trace at ∂E∩G_D, while its own boundary derivative trace is zero on ∂D. Exactly the geometry and distance-cutoff argument already proved for u_n applies to w: that argument used only smoothness, bounded gradient on a bounded region, and continuous zero boundary values, not a homogeneous equation. Thus w∈H_0¹(A), as well as v∈H_0¹(A).

Define the Hermitian form

    B_k(f,g)=∫A[∇f·∇conjugate(g)−k² f conjugate(g)].

The two distributional equations, first tested on C_c-infinity(A) and then extended to H_0¹(A) by density, give

    B_k(v,w)=0,
    B_k(w,v)=2k∫A|v|².

But conjugate symmetry gives B_k(w,v)=conjugate(B_k(v,w))=0. Since k>0 and v is nonzero, this is a contradiction. Hence A∞≠0. This is a weak Dirichlet compatibility argument on the arbitrary open A; it invokes no smoothness of ∂A and no hidden equality on bounded common-exterior pockets. QED.

# lemma lem:all-pair-common-dilation

## statement

Assertion1 of statement_v2.md holds.

## proof

For D_{t,c}=c+t(D−c), write x=ty+(1−t)c. The exact total field is

    U_{D_{t,c}}(x;d,k)=exp(ik(1−t)c·d)U_D(y;d,tk).

The incident coefficient is restored to one since the incident factor on the right is exp(ikx·d). The Helmholtz equation follows by the scaling chain rule; the whole boundary maps exactly; outgoing radiation, smoothness and connected exterior are preserved. Expansion at infinity gives

    F_{D_{t,c}}(ω;d,k)
       =t exp(ik(1−t)c·(d−ω))F_D(ω;d,tk).

At a matching base event, differentiating the difference at t=1 annihilates all differentiated-prefactor terms. Thus B_c=kA∞, independent of c and nonzero by the preceding lemma. Also, for every real t>0,

    ||ΔF_{t,c}||∞=t||ΔF(·;d,tk)||∞,

which is center-independent. Analyticity gives
ΔF(·;d,k+h)=hA∞+O(h²) in C(S²), so its norm is at least ||A∞||∞|h|/2 for small nonzero h. Equivalently ΔF_{t,c} has the nonzero first coefficient kA∞, and the exact norm identity gives a linear lower bound with constants independent of c. These constants may depend on the given pair and on k,d. QED.

# lemma lem:finite-frequency-direction-contact-budget

## statement

Assertion3 of statement_v2.md holds.

## proof

Fix K>0 and any finite list of distinct matching events (q_i,e_i) with q_i≤K and matching direction jets of orders 0,...,m_i−1. Every one of the corresponding total-field derivatives from the same oriented obstacle D lies in the same H_0¹(A), by the geometry/cutoff lemma applied at its frequency. It satisfies the weak Dirichlet equation with eigenvalue q_i².

Group the events by frequency. Within a group the base directions are distinct, so the complex exponential-polynomial independence lemma gives a space of dimension equal to the sum of its m_i. If u and v belong to groups of frequencies q and p, weak testing in both orders gives

    ∫A∇u·∇conjugate(v)=q²∫A u conjugate(v)
                       =p²∫A u conjugate(v).

When q≠p, both their L² inner product and gradient inner product are zero. Hence the sum of the group spaces is direct and has dimension Σm_i. For an element z=Σ_q z_q of that sum,

    ∫A(|∇z|²−K²|z|²)
       =Σ_q(q²−K²)||z_q||²≤0.

The explicit cube-capacity lemma at frequency K bounds its dimension by M_L(K), proving the multiplicity assertion. If Z_K had more than M_L(K) elements, one could choose M_L(K)+1 distinct events, choose any immersed analytic direction curve through each, and set all m_i=1. The resulting contradiction proves the full cardinality bound, even though the interval (0,K] was not assumed compact at its lower endpoint. QED.

# lemma lem:local-common-similarity-classification

## statement

Assertion5 of statement_v2.md holds.

## proof

For a common similarity x=tRy+b, t>0, R∈SO(3), its exact total field is

    exp(ikb·d)U_D(y;R^{-1}d,tk).

The incident field is exactly exp(ikx·d), the transformed Helmholtz equation has the unchanged physical k, the entire boundary is zero, and the scattered field is outgoing. Smoothness and exterior connectedness are preserved. The same far-field expansion used for scaling and rotations yields

    ΔF_{t,R,b}(ω;d,k)
       =t exp(ikb·(d−ω))ΔF(R^{-1}ω;R^{-1}d,tk).         (S)

In particular this difference vanishes identically if and only if (tk,R^{-1}d) is a matching event. Translation b never changes that equivalence.

Choose K>k. The matching set Z_K is finite and contains (k,d). Therefore there is an open product neighborhood V of (k,d) in (0,K)×S² containing no other matching event. By continuity, a neighborhood N of (1,I) can be chosen so that (tk,R^{-1}d) lies in V for (t,R)∈N. In that neighborhood (S) vanishes exactly when (tk,R^{-1}d)=(k,d), equivalently t=1 and Rd=d. This is valid for every b∈R³, not only small translations. Conversely t=1 and Rd=d make (S) zero because the original event matches. This proves the exact local classification without an analytic-zero-set theorem or an assumption on the topology of the obstacle difference. QED.
