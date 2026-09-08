# Original-class physical variation constraints

This complete scoped theorem comprises the following two statements. The original fixed-plane uniqueness or exact-pair problem remains unresolved. All derivative orders and jet multiplicities are integers; m and m_i are positive when counting a nonempty family.

# Full plane-wave boundary moments and their relative dilation identity

For every bounded one-sided smooth sound-soft obstacle D in R^3 with connected exterior, at the prescribed k>0 and real unit d with exactly the incident exp(ik x dot d), let U be its physical total field, q=partial_nu U on the whole boundary (outward obstacle normal), and F the coefficient of exp(ikr)/r in its outgoing scattered field. Then

    integral_boundaryD |q|^2 nu = 2k^2 integral_S2 (omega-d)|F(omega)|^2,
    integral_boundaryD q^2 nu = -8pi i k d F(-d).

The first vector has strictly negative dot product with d for every nonempty D. No connectedness of D or its boundary is assumed.

For ANY two admissible obstacles D_1,D_2 with equal full complex far field F at this k,d, let U_j^0 be their zero-extended total fields and Q=integral_R3(|U_1^0|^2-|U_2^0|^2). Let

    P_j(c)=integral_boundaryD_j ((x-c) dot nu_j)|partial_nu_j U_j|^2.

Then, for every c in R^3,

    P_2(c)-P_1(c)=2k^2 Q.

Both vector moments in the first display agree for the pair. With B_c the derivative at t=1 of their far-field difference when BOTH obstacles are dilated by x -> c+t(x-c) at the ORIGINAL fixed k,d, one also has

    P_2(c)-P_1(c)=4pi B_c(d)-2ik integral_S2 B_c conjugate(F).

These statements allow arbitrary boundary contacts, crossings and bounded common-exterior pockets. They are proved by identities on the individually smooth exteriors; no regularity of the symmetric difference is imposed. For proper nesting D_1 subset D_2, Q is the strictly positive integral of |U_1|^2 on D_2\closure(D_1). Thus identical zeroth-order translation moments coexist, conditionally, with a strictly positive dilation-moment difference and a nonzero common-dilation derivative.

This is a complete original-class necessary-condition theorem, not an unrestricted uniqueness theorem or an exact physical pair. It does not assert that the zeroth-order far field fails to determine the obstacle, nor that a same-data pair exists. The auxiliary finite-degree diagnostic is not a premise of this statement or its proof.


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
