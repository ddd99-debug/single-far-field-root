# Finite direction-jet and common-rotation separation

Fix k>0. Let D1,D2 be two distinct admissible obstacles in R³: bounded one-sided C-infinity open sets, each with connected exterior, with no connectedness assumption on the obstacles or their boundaries. Choose L>0 so that both closures lie strictly inside C=(-L,L)³. At every real unit incidence e use exactly the coefficient-one wave exp(ikx·e), the full sound-soft boundary condition and outgoing radiation. Write F_j(ω;e) for the full complex far field and ΔF=F_1−F_2. Define

    M=#{n∈N_+³: π²(n1²+n2²+n3²)/(4L²)≤k²},
    J=floor(M/2).

For a real-analytic curve γ:(−τ,τ)→S² with γ'(0)≠0, let f_γ(t)=ΔF(·;γ(t)), as a function with values in C(S²).

1. If f_γ^(n)(0)=0 for every 0≤n<m, where m is a positive integer, then 2m≤M. In particular, whenever ΔF(·;γ(0))=0, its first nonzero derivative exists at an order j satisfying 1≤j≤J. For that j there are c0,δ>0 such that ||f_γ(t)||∞≥c0|t|^j for 0<|t|<δ. If J=0 there is no matching incident direction for the distinct pair.

2. More generally, let e1,...,es be pairwise distinct unit directions and choose real-analytic immersed curves γ_i through e_i. If the matching conditions ∂t^n ΔF(·;γ_i(t))|_{t=0}=0 hold for 0≤n<m_i with positive integers m_i, then Σ_i m_i≤M. Consequently the set {e∈S²:ΔF(·;e)=0} has at most M elements. No real doubling is claimed simultaneously for arbitrary sets containing antipodal directions.

3. Fix a matching original direction d and a unit rotation axis a with a×d≠0. Let R_t be rotation by angle t about a, and let c be any center. Set D_{j,t,c}=c+R_t(D_j−c). Use the same originally fixed k,d and coefficient-one plane wave for every rotated obstacle. The resulting far-field difference has a first nonzero t-derivative at some order 1≤j≤J. Its order and first nonzero derivative are independent of c. Its supremum norm is independent of c for every real t. There exist c0,δ>0, independent of c, such that the two rotated full complex far fields differ by at least c0|t|^j in supremum norm for 0<|t|<δ.

This is a conditional finite-order separation theorem for arbitrary original-class pairs, including nonnested pairs and pairs whose signed relative intensity is zero. It does not prove that a coincidence at the original direction or rotation parameter is impossible, does not assume derivative data in the original measurement, and does not claim a pair-independent positive lower coefficient c0. The bound concerns immersed perturbation curves and transverse rotation axes, not a restriction on the original obstacles.
