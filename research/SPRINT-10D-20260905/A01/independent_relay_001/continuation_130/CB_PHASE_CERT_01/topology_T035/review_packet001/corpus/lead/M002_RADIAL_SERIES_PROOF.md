# M002: complete outgoing spherical-Hankel representation, with computable radial tail
AUTHOR_RESEARCH; same c=2, actual angular eigenfunction, no finite scatter solve.

Use the notation of M001. Let lambda be the actual angular eigenvalue and u_l its unnormalized Legendre coefficients; these are rapidly polynomially decaying by regular angular elliptic smoothness. In normalized coefficients, for a parity index l with l(l+1)>lambda, the tail compression of L+c²mu² is bounded below by l(l+1). The tail equation and bounded inverse give
 alpha_l=-off_(l-2) alpha_(l-2) <e_l,(T_l-lambda)^(-1)e_l>.
The diagonal entry is positive and at most 1/(l(l+1)-lambda). Returning to u_l gives
 |u_l| <= c² A_(l-2)/(l(l+1)-lambda) |u_(l-2)|. (2.1)
This bound is for the entire actual infinite tail, not the truncation of a Jacobi matrix. It also proves alternating signs wherever the preceding coefficient is nonzero.

The elementary finite Hankel identity is
 h_l^(1)(x)=(-i)^(l+1) e^(ix)/x sum_(m=0)^l (l+m)!/[m!(l-m)!] (i/(2x))^m.
It follows by the l=0,1 formulas and the three-term recurrence, and can itself be checked rationally. Comparing each term to the m=l term, with r=l-m, gives
 2^r (l)_r/(2l)_r <=1,
 hence for real x>0,
 |h_l^(1)(x)| <= exp(x) (2l-1)!! x^(-l-1). (2.2)
On any compact real interval x in [x0,x1] with x0>c, the product majorant
 t_l=|u_l| exp(x1)(2l-1)!! x0^(-l-1)
obeys
 t_(l+2)/t_l <= [c²/x0²] (l+1)(l+2)/[(l+2)(l+3)-lambda]. (2.3)
The right side tends c²/x0²<1. Choose any explicit L and r<1 for which (2.3)<=r for every l>=L in that parity (a quadratic polynomial inequality suffices). Then sum_(l>=L) t_l <=t_L/(1-r). Differentiating the finite Hankel polynomial a fixed number of times only introduces a fixed polynomial factor in l on this compact interval, so all derivatives needed in the radial ODE converge normally. The angular recurrence and M001 radial algebra prove that sum u_l i^l h_l(c xi) solves the radial equation on every real xi>1.

Outgoing normalization is NOT obtained from the exp(x1) bound as x1 tends to infinity. Instead fix one x0>c and note that for all real x>=x0,
 |x exp(-ix) h_l(x)| <= sum_(m=0)^l (l+m)!/[m!(l-m)!(2x0)^m] =: Q_l(x0).
The same comparison gives Q_l(x0)<=exp(x0)(2l-1)!!x0^(-l). By (2.1), sum |u_l| Q_l(x0) converges. Dominated convergence at infinity then yields
 lim_(xi->infinity) xi exp(-icxi) sum_l u_l i^l h_l(cxi)=-i s_u/c,
where s_u=sum u_l=S(1) is nonzero by the complete regular endpoint argument reconstructed in T025 PROOF_A Section2. The differentiated finite polynomial has the same summable domination (with fixed polynomial l factor), so the outgoing derivative normalization also holds. Therefore
 H_n(xi)=(ic/s_u) sum_l u_l i^l h_l^(1)(cxi)
is exactly the unique T025 outgoing solution on xi>1. This establishes branch and full-series convergence, independent of a finite eigensystem.

Similarly I_u(xi)=2 sum u_l i^l j_l(cxi) follows from the elementary Legendre plane projection with absolutely summable u. The actual project farfield is
 F_a(mu)=-4pi c sum_n I_(u_n)(a)/(N_(u_n) H_n(a)) u_n(mu),
 N_u=sum_l 2u_l²/(2l+1).
No coefficient values, denominator lower bound, or Theta sign is asserted by this representation alone. The finite angular eigenpair uncertainties must enter (2.1)-(2.3) using certified lambda intervals and boundary coefficient enclosures. Radial series errors are computable once those quantities are supplied.

Dependencies FULL read this turn: T025 packet005 STATEMENT_A/PROOF_A/ENDPOINT_DETAIL_A/DEPENDENCIES_AND_DELTA_A and SOURCE_BINDINGS; three required T034 sources, current original task. Fixed Bessel identity/recurrence is derived above, not an imported numerical spheroidal package. No fresh/Lean/nonauthor validation.

