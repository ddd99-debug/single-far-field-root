# Independent reconstruction: frequency transversality

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. This reconstruction was written before reading A3's current proof. It is an independent nonauthor analysis of the claim relayed by the lead, not a service verdict or an original fixed-frequency solution.

## Exact candidate statement

Let D1,D2 be fixed admissible obstacles from the exact original class, k0>0, and fix the coefficient-one incident family p(k,x)=exp(ik x.d) with fixed d. Write Fj(k) for their full complex far fields in the same normalization. If D1 differs from D2 and F1(k0)=F2(k0), then F1'(k0) differs from F2'(k0). Derivatives are with respect to k with both obstacle geometries and d held fixed.

## Dependencies to check in the author object

1. The physical solution family is C1 in k in C1 on each compact exterior set up to its fixed smooth wall, and C2 on interior compact sets; the far field is C1 as a function on the observation sphere.
2. Rellich uniqueness and analytic continuation for a homogeneous Helmholtz field on the connected unbounded common exterior.
3. Smooth own-wall zero extension is locally Lipschitz; distance cutoffs require no regularity of a derived defect.
4. The ordinary outgoing Green representation on one enclosing sphere. No differentiated Sommerfeld estimate is assumed.

## 1. The derivative radiation issue is repaired by exact cancellation

Put W(k)=U1(k)-U2(k)=s1(k)-s2(k) on the fixed common exterior. Equality of Fj(k0) implies W(k0)=0 on the unbounded common component E. Choose a sphere S enclosing both obstacles. Both Cauchy traces of W(k0) vanish on S.

For x outside S, the outgoing Green representation writes W(k,x) as fixed linear combinations of the single and double layers with kernel Phi_k and the two traces of W(k) on S. Differentiate with respect to k. Every term containing a derivative of Phi_k is multiplied by a zero trace at k0. Therefore Z=partial_k W(k0) is an ordinary outgoing layer combination for the fixed frequency k0. In particular it satisfies the outgoing condition. Differentiating the far-field integrals gives its far field exactly F1'(k0)-F2'(k0), again with the derivative-kernel terms zero.

Thus if the two far-field derivatives were equal, Rellich gives Z=0 outside S. Differentiating (Delta+k^2)W(k)=0 gives (Delta+k0^2)Z=-2k0 W(k0)=0 throughout E, so continuation gives Z=0 throughout E.

This cancellation is essential. The derivative of an individual scattered wave need not be an outgoing homogeneous Helmholtz solution: differentiating exp(ikr)F(k)/r produces i exp(ikr)F(k). That term is canceled here by W(k0)=0, not discarded.

## 2. Both actual fields have zero values on the whole fixed rough defect

After switching indices if needed, Omega=G2 minus closure(E) is bounded and contains a ball in D1 minus closure(D2). Let u=U2(k0), z=partial_k U2(k0).

On boundary(G2), u=0 and z=0 because D2 is fixed. On boundary(E) inside G2, points lie on boundary(D1), and limits from E give u=U1(k0)=0. Under the hypothesized equality of derivatives, the same limit gives z=partial_k U1(k0)=0. This uses C1 dependence up to the fixed original walls. It never identifies the two original fields inside a solid or inside an inaccessible common-fluid pocket.

The zero extensions of u,z through D2 are Lipschitz on an enclosing ball. Consequently on Omega each satisfies |f(x)| <= C dist(x,boundary(Omega)), with bounded gradient. The standard cutoffs chi_epsilon supported where this distance exceeds epsilon satisfy chi_epsilon f -> f in H1(Omega), since the boundary layers have volume tending to zero and |f grad chi_epsilon| is uniformly bounded. Hence u,z lie in H01(Omega). No finite perimeter, surface-normal trace or Lipschitz condition on boundary(Omega) is used.

## 3. A forced eigenfunction cannot lie in H01 at the same eigenvalue

On Omega,

    (Delta+k0^2)u=0,
    (Delta+k0^2)z=-2k0 u.

Both are in H01(Omega). The weak second equation tested with u reads

    integral grad z . grad conjugate(u) - k0^2 z conjugate(u)
       = 2k0 integral |u|^2.

The conjugate of the weak first equation tested with z says the left side is zero. Thus u=0 in Omega. But Omega contains a nonempty exterior ball of G2, and unique continuation would make U2 zero throughout connected G2, contradicting its coefficient-one plane asymptotic. This is the contradiction.

## 4. Stronger exact quotient-trace diagnostic

Without assuming equality of the derivative far fields, u remains in H01(Omega), whereas z need not. Define its complete abstract conormal functional

    Q_u([phi])=integral_Omega grad u . grad conjugate(phi)
                      -k0^2 u conjugate(phi),

on H1(Omega)/H01(Omega). The weak forced equation for z, tested with u, gives

    Q_u([z])=2k0 integral_Omega |u|^2 > 0.

Thus the frequency derivative has a necessarily nonzero boundary class on the defect. This formula uses the complete quotient trace, with no deleted old wall or rough surface integral. For the two independent real phases u_a, a=1,2 and their derivatives z_b, the corresponding real pairing matrix is 2k0 times the positive-definite L2 Gram matrix (integral u_a u_b). In particular [z_1] and [z_2] are linearly independent boundary classes. This is a diagnostic strengthening; it does not force the original far-field equality itself to fail.

## 5. C1 frequency dependence: a sufficient proof boundary

One standard sufficient construction uses the combined potential D_k psi - i eta S_k psi, with a fixed nonzero real eta, on the fixed smooth compact obstacle boundary. Its exterior Dirichlet operator is A(k)=1/2 I+K_k-i eta S_k. In a fixed Hölder space on the smooth wall, A(k) is an analytic Fredholm family of index zero. At real k0 its kernel vanishes: a homogeneous exterior field is zero by outgoing uniqueness; the jump relations give an interior impedance field, whose imaginary Green identity makes its boundary value zero, and then its Cauchy data vanish. This applies component by component. Hence A(k0) is invertible. The elementary local Neumann-series inversion proves analytic dependence near k0 without a global nonresonance assumption. Smooth density bootstrapping and the layer potential mapping properties give the required up-to-wall differentiability; the far-field integral is analytic too.

The author must supply these mapping/invertibility facts or exact primary dependencies. An interior Dirichlet resonance does not invalidate combined-field invertibility. No inverse of the interior Dirichlet-to-Neumann operator is used.

## Scope and first open arrow

This proves the relayed transversality claim once its direct-problem C1 dependency is established. It does not resolve the original target, which supplies F(k0) only. The first unsupported inference would be to infer F1'(k0)=F2'(k0) from F1(k0)=F2(k0), or to differentiate an equality known at one isolated frequency.

Reproduction is analytic: reconstruct the outgoing Green representation at k0, apply the distance-cutoff estimate to the fixed Omega, and test the two weak equations. No numerical computation or independent verifier was used here.
