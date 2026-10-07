# Actual normalized monopole estimate — lead draft007

AUTHOR_RESEARCH / UNREVIEWED. This is a new proposed carrying source-specific estimate prompted by ROOT_MONOPOLE_TEST_002, after the earlier researched boundary. It does not construct a new state or an endpoint. The earlier closeout drafts were preserved before this work. No service request is issued on this draft.

## Definitions and proposed exact scope

Work at k=1,d=e3, restoring x=Oy/k for the original data. Let a,b be the exact task seed, h0=-i H0(a)j0(r), h3=-i H3(a)j3(r)P3(mu), and h_j,z=e^(-iz)h_j(y+ze3). Put zeta=u+i v, q_z=e^(i chi)(h0,z+zeta h3,z), g=(1-t)q_z+t p, p=e^(i y3). For the actually available old selected states v=1/10, u in [2/25,9/100], chi in S1. A conditional state class may instead use any prescribed compact positive-v interval, without asserting a new inverse or existence there.

Fix K and a fixed C3 sphere norm. The actual materials are radial graphs r=a+rho_A and r=b+rho_B, with real smooth axial rho, true inner barycenter zero,

    ||rho_A||_C3+||rho_B||_C3+|z| <= K t,
    0<t<t_K,
    M_(A,B)g=0 on the ENTIRE outer wall.

M is the actual outgoing inner response; its inner whole zero wall is built into P_A. Both graph materials are ball-like, strictly separated and have connected full exteriors for small t. No angular support restriction or reflection symmetry is imposed. No smooth parameter selection is assumed.

Proposed (T1): on this actual state class there are c_K,t_K>0 such that

    || M_(A,B)(h0,z/zeta) ||_L2(B) >= c_K t.

The actual available C095 selected states satisfy such a fixed K: the complete iteration gives sum ||Delta Phi||_(12,H_infty)+sum |Delta Q| <= C ||g-q0||_L=O(t) on one fixed annulus. On a smaller annulus Cauchy estimates give every fixed C^m bound O(t). Small meridian maps become radial graphs by the polar-angle inverse near each circle; its derivative is uniformly nonzero and the composition bounds are uniform. The true barycenter of the inner O(t) graph is O(t), so its synchronous translation gives z=O(t) and keeps all smaller fixed C^m radial bounds. This is an old local estimate proved by the actual iteration, not extra analyticity of the selected finite-parameter map. Author A is independently reconstructing this conversion and its constants.

## Uniform physical Taylor and compactness

The full forward map, pulled to the reference B sphere, is C2 in C^(2,alpha) normal graphs and source center on a fixed separated chart. Pull the exterior equation to a fixed truncated domain with its full outgoing spherical DtN. The coefficients and source data are C2 in the graphs; the fixed exterior operator is invertible and nearby inverses follow from its resolvent identity. Separated observation regularity gives the complete trace Taylor into L2. No shell inverse is used. At the seed M0 h0=M0 h3=0, so an area-unitary pullback has no first-order extra density term for these traces. Source/shape mixed terms are O(t^2) uniformly for the compact source cylinder and fixed K.

Any sequence rho/t bounded in C3 has a subsequence converging in C^(2,alpha), alpha<1, on S2, by Arzela-Ascoli and interpolation. z/t is bounded. The old positive analytic width is more than sufficient for this compactness; no inference from merely real pointwise bounds to a complex supremum is used. Parameters converge on their compact set after taking a phase subsequence. There is no derivative of u(t),chi(t) involved: the round source has exact zero trace for EACH parameter, so subtract that parameter's own seed before dividing by t.

## Complete transfer and spectral input

Let E0 P_l=E_l P_l, E_l=H_l(b)/H_l(a), and phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a). The exact complete seed spectrum has phi_l(b)=0 only for l=0,3. Its elementary proof is the full recurrence and Rayleigh argument in C103 Lemma1, independent of its later mirror theorem. Im E_l=-phi_l(b)/|H_l(a)|^2; it is nonzero for every other degree. The full spatial eigenspace dimension is eight; the complete axial dimension is two.

The actual shell cluster stays isolated near the seed. At any positive full zero Re U,Im U are independent by actual fluid continuation and their t cos(y3),t sin(y3) limits. Hence the entire axial cluster remains at 1. Pulling its energy and mass to the fixed shell and projecting a real frame gives a differentiable rank-two matrix; at the scalar seed eigenvalue its derivative is the full Hadamard form

    D_ij(H)=integral_A H_A alpha_i alpha_j-integral_B H_B beta_i beta_j.

For a normalized state sequence rho/t -> H, H_actual=I at each state implies D(H)=0, with no need for an actual differentiable zero path. The true normal/area signs are those of the material; shell inner normal is opposite.

## T1 contradiction, all physical terms retained

Suppose the left norm in T1 divided by t tends to zero. Compactness gives normalized limiting wall speeds H_A,H_B and Z=lim z/t. Since zeta stays bounded and nonzero, full physical Taylor gives

    M0'[H]h0+Z M0 D h0=0, D=partial_3-i.

For the monopole response phi0 the exact translation identity is

    M0'[(mu,mu)]h0=M0 D h0.

Thus M0'[H+Z(mu,mu)]h0=0. Its whole shape derivative is

    -alpha0 E0 k_A+beta0 k_B=0,
    alpha0=-a^(-2), beta0=-(ab)^(-1), k=H+Z(mu,mu).

The k_i are real. In EVERY Legendre degree except 0,3 the imaginary part forces k_A,l=0; the real equation then forces k_B,l=0. Inner barycenter expansion gives the degree-one coefficient of H_A zero, so Z=0. At the two resonant degrees,

    H_A=x0+x3 P3,
    H_B=x0+(b E3/a)x3 P3.

The full Hadamard matrix has D00=D03=0 for these paired directions. Its D33 row is

    (4pi/7)[a^(-2)-(b^2 E3^2)^(-1)] x0=0.

The factor is nonzero by the exact seed bound |E3|/(a/b)<775/11232<1. Therefore x0=0. No spectral row is omitted or turned into a free normal coefficient.

Now divide the ACTUAL complete affine zero by t, subtracting its own exact seed. Parameter convergence suffices, not parameter rates. The monopole limit is zero and Z=0, leaving

    zeta M0'[H]h3+e^(-i chi)M0 p=0.

The first term has angular support at most 6: both normal traces of phi3 P3 have degree 3, the paired wall speed is P3, and complete round E preserves degrees. But

    (M0 p)_7=15 i^8 phi7(b)/H7(a) !=0.

The radial Wronskian makes H7(a) nonzero. If phi7(b)=0, its nonzero Dirichlet radial function would have positive energy integral because 56-r^2>0 on a<r<b<7, a contradiction. Thus the whole equation cannot hold. Compact sequential contradiction gives uniform existential c_K,t_K. This is not a finite-mode solve: the finite support was FORCED in the limiting geometry by the assumed vanishing full trace.

## Full response transfer: distinguish two norms

Write f=e^(i chi)h0,z/zeta, which has the same physical trace norm. At an actual state let h be the complete high solution with real outer recovery, C its two real compatibility rows, and

    Lh+Mf=V_C,
    V_C=-(e^(i chi)zeta/c0)sum C_j(P_j-omega_j P0).

All weights, the constant, source-tail and actual measures remain. Let a_c=ell(h_A), tau_i=e3.nu_i, and v=h-a_c tau. Then

    Mf=V_C-Lv-a_c(1-t)M Dq_z.

If the response norm includes |a_c| as well as both centered walls and |C|, T1 transfers directly by uniform forward bounds. If Z means A004's vector consisting ONLY of the centered wall pair and C, one cannot simply infer a_c/t ->0 from Z/t ->0: centering deletes a translation component. This is a norm distinction, not a rejection of T1.

Proposed stronger repair (T2): even the centered wall/core norm alone is bounded below by c t. Suppose v/t ->0 and C/t ->0. Mf=O(t) by the same actual Taylor bound. The seed degree-four coefficient of M0 Dq0 comes from the nonzero octupole and is nonzero (phi4(b)!=0, zeta!=0); forward continuity gives a uniform lower bound for ||(1-t)M Dq_z||. Hence a_c=O(t); along a subsequence a_c/t ->A, but do NOT assume A=0.

The normalized reconstruction implies

    e^(i chi)/zeta [M0'[H]h0+Z M0D h0]+A M0Dq0=0.

Its right-hand source terms have support at most degree 4. For each l>=5, Im E_l is nonzero, so the real monopole wall derivative forces H_A,l=H_B,l=0. Thus the limiting ACTUAL STATE wall speeds have support at most 4. The full affine zero derivative then has all geometry/source terms of support at most 7, whereas

    (M0 p)_8=17 i^9 phi8(b)/H8(a)!=0

by the same full radial energy argument. Contradiction. This handles the recovered center rate without dropping it or charging a fictitious free control. No core-only lower bound follows; the lower norm is the sum of the two actual centered wall norms and |C|. B/C are checking this stronger transfer as new lead author material.

## Contribution and first remaining arrow

If completed, T1/T2 would be a NEW normalized actual-load estimate for the specific monopole remainder left by the legal-source cancellation. C101 assumes an actual finite-harmonic INNER wall; this test does not. C103 assumes reflection symmetry; this test does not. The estimates use only a hypothetical normalized vanishing limit to force a finite tangent. They give no numerical constant, inverse upper bound, core-only obstruction, new t interval, new state or endpoint. The scaled remaining load is not negligible, but whether its full compatibility can be corrected with useful nonlinear cost beyond the old chart remains open.
