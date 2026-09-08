# Complete scoped physical current bridge tests

Use the original physical class: fixed k>0 and real unit d; bounded one-sided C-infinity open D in R^3 with connected exterior; actual U=exp(ik x dot d)+u^s with outgoing u^s, Helmholtz equation and zero Dirichlet data on the entire boundary. The following three assertions hold.

(A) Exact phase trial form. Let Omega be any bounded connected component of {x in G_D:U(x)!=0}. Set rho=|U|, q=U/rho, beta=Im(dU/U), A=rho^2|beta|^2 and E=integral_Omega A. Then 0<E<infinity. The set of integers (2pi)^-1 integral_gamma beta over piecewise smooth closed loops in Omega is a nonzero subgroup m Z, m>=1. There is a smooth q0:Omega->S1 with q0^m=q and Im(dq0/q0)=beta/m. Put A0=rho^2|beta/m|^2 and E0=E/m^2. For every smooth real 2pi-periodic function g,

    integral_Omega A0 g(q0)=E0/(2pi) integral_0^(2pi) g(t) dt.

Here g(q0) means g(t) where q0=exp(it), which is well-defined by periodicity. For every smooth real 2pi-periodic f, rho f(q0) belongs to H_0^1(Omega), and

    Q[rho f(q0)] := integral_Omega (|grad[rho f(q0)]|^2-k^2 rho^2 f(q0)^2)
                 = E0/(2pi) integral_0^(2pi) (f'(t)^2-m^2 f(t)^2) dt.

The map f->rho f(q0) is injective. On its real trial space the polarized form Q has negative index exactly 2m-1, radical dimension exactly two, and maximal dimension of a subspace on which Q is nonpositive equal to 2m+1. Thus infinitely many smooth phase powers do not yield infinitely many nonpositive trial directions. For the unrooted phase q, the corresponding form is E/(2pi) integral(f'^2-f^2), with indices 1,2,3.

(B) Exact physical counterexample to universal incident-current positivity. Define b(t)=0 for t<=0 and b(t)=exp(-1/t) for t>0, eta(s)=b(4-s)/(b(4-s)+b(s-1)), r=sqrt(x1^2+x2^2), B(r)=sqrt(16-r^2), and

    D_cup={r<4, -B(r)<z<B(r)-6 eta(r^2)}.

This is a bounded one-sided C-infinity open obstacle with connected exterior. For every k>0 the actual coefficient-one incident plane exp(ikz) and outgoing sound-soft solution has both strictly positive and strictly negative j dot e3, j=Im(conjugate(U)grad U), in the fluid part of every slab {r<2, alpha<z<beta}, 0<alpha<beta<1. For prescribed d, rotating this cup by any R in SO(3) with R e3=d gives the same exact two-sign assertion in the rotated slabs for exp(ik x dot d). The cup is independent of k. Consequently the original physical hypotheses do not imply j dot d>=0 throughout the exterior.

These are complete scoped assertions concerning the actual original physical field. Part (A) is a conditional structural theorem on any bounded nonzero component, not an assertion that such a component exists. Part (B) is an actual physical single obstacle, not two obstacles with equal far fields; its mouth subdomains are not asserted to be bounded components of {U!=0}. Neither part resolves original full uniqueness or supplies an exact distinct same-data physical pair.


(C) Backflow can occur with no total-field zeros or phase periods. For every fixed nonempty bounded one-sided smooth obstacle D with connected exterior, there is kappa_*(D)>0 such that for every 0<kappa<kappa_*(D) and every real unit d the actual total field exp(i kappa x dot d)+u^s is nowhere zero in the entire exterior and has a smooth globally single-valued real phase. This auxiliary small-frequency assertion has constants depending on the fixed geometry, uniformly in direction. In particular for every originally prescribed k>0 and d, some sufficiently small rotated scaled copy D_(a,d)=a R_d D_cup, R_d e3=d, has an actual coefficient-one field at exactly this prescribed k,d with all three properties: no exterior zeros; a smooth global phase and hence zero phase period on every closed exterior loop; and both strictly positive and strictly negative j dot d in every corresponding scaled rotated mouth slab. Its nonzero set is its connected unbounded exterior, so it has no bounded nonzero component. Backflow therefore implies neither a field zero nor a trapped component nor a nonzero phase period.

Part (C) returns to the originally fixed k,d by exact spatial scaling with a=kappa/k. It is an exact physical countertest of an intermediate converse, not an equal-data obstacle pair or an unrestricted inverse-uniqueness assertion. No finite-mode or numerical approximation is a premise.
