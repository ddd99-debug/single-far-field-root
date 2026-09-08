# Finite contact, first-order dilation, and rotation-jet separation

Let D1,D2 be two distinct admissible obstacles in R³: bounded one-sided C-infinity open sets, each with connected exterior, with no connectedness assumption on the obstacles or their boundaries. Choose L>0 so that both closures lie strictly inside C=(-L,L)³. For every positive frequency q and real unit incidence e, use exactly the coefficient-one wave exp(iqx·e), the full sound-soft boundary condition and outgoing radiation. Write F_j(ω;e,q) for the full complex far field, normalized by exp(iq|x|)/|x|, and ΔF=F_1−F_2. Define

    M_L(q)=#{n∈N_+³: π²(n1²+n2²+n3²)/(4L²)≤q²},
    J_L(q)=floor(M_L(q)/2).

Fix an original matching event (k,d), meaning k>0, d∈S² and ΔF(·;d,k)=0.

1. The fixed-shape, fixed-incidence frequency derivative A=∂qΔF(·;d,q)|_{q=k} is nonzero in C(S²). For any center c, common dilation D_{j,t,c}=c+t(D_j−c) at the ORIGINAL fixed k,d has far-field difference with first derivative B_c=kA≠0 at t=1. Its derivative is independent of c, and its supremum norm for each real t>0 is independent of c. There exist positive c0,δ, independent of c, such that this difference has norm at least c0|t−1| when 0<|t−1|<δ. There is also a positive linear lower bound for ||ΔF(·;d,k+h)||∞ for all sufficiently small nonzero h. These assertions apply to every distinct pair, with no nesting or relative-intensity sign assumption.

2. For a real-analytic curve γ:(−τ,τ)→S² with γ'(0)≠0, put f_γ(t)=ΔF(·;γ(t),k). If f_γ^(n)(0)=0 for every 0≤n<m, then 2m≤M_L(k). Thus at a matching base direction its first nonzero derivative exists at an order 1≤j≤J_L(k), and ||f_γ(t)||∞≥c1|t|^j for all sufficiently small nonzero t, for some c1>0. If J_L(k)=0 no matching direction is possible at k.

3. Let (q_i,e_i), 1≤i≤s, be pairwise distinct matching events with 0<q_i≤K, where K>0. Choose immersed real-analytic direction curves γ_i through e_i. If ∂t^nΔF(·;γ_i(t),q_i)|0=0 for 0≤n<m_i, where each m_i is positive, then Σ_i m_i≤M_L(K). In particular the entire matching-event set

    Z_K={(q,e):0<q≤K, e∈S², ΔF(·;e,q)=0}

has at most M_L(K) elements. No real doubling is asserted across arbitrary antipodal direction groups.

4. Let R_t be rotation by angle t about a unit axis a satisfying a×d≠0. For any center c, the commonly rotated obstacles c+R_t(D_j−c), still at the ORIGINAL k,d and coefficient-one plane wave, have far-field difference whose first nonzero derivative has order 1≤j≤J_L(k). Its order and first nonzero derivative are independent of c; its supremum norm is independent of c for every real t. The lower bound c2|t|^j holds near zero with positive c2 and a neighborhood independent of c.

5. There is a neighborhood N of (1,I) in (0,∞)×SO(3) such that, for every (t,R)∈N and every translation b∈R³, the two common similarities tRD_j+b have exactly equal full complex far fields at the ORIGINAL k,d if and only if t=1 and Rd=d. Thus the local matching similarities are precisely common translations together with rotations stabilizing the original incidence, with scale fixed at one.

This is a conditional theorem about a hypothetical original-class pair and its exact parameter or geometric perturbations. It does not exclude a single original matching event or construct such a pair, does not assume derivative or multiple-incidence data in the original measurement, and does not assert pair-independent positive lower coefficients. The immersion and transverse-axis conditions concern the perturbation path, not the original obstacle class.
