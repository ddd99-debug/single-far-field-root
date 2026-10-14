# MAIN14 — the trace minimum does not require F(E)=0

2026-10-14. Main AUTHOR_UNVERIFIED refinement after reading the whole
current sub47 audit. That audit checked MAIN08--11's narrower statement,
not this extension. No fact, review allocation or source replacement.
The physical amplitude rho and ENTIRE E are exactly the original ones.

MAIN11 was stated for an inner-zero actual response with F(E)=0, so
Q(v+z)=Q(v) for z in E. The SAME proof in fact works for every fixed
v in H1(Omega), retaining BOTH wall traces. This is useful for testing
the actual adjoint fields in N03 without assuming they annihilate E.
It must not be misread as freedom to prescribe an original physical source.

Keep all definitions and the complete weak trace, fixed-vector limit,
and uniform E-coercivity from MAIN08--11. Claim:

 lim_(eps->0) eps min_(z in E) E_eps(v+z)
   =pi/4 min_(z in E) ||Tr_sigma(v+z)||^2
   =pi/4 [int_Gamma- |q||Tr_-v|^2
          +int_Gamma+ |r||Tr_+v|^2
          +min_E int_R2|a_R||Tr_R(v+z)|^2].           (1)

There is no PDE or source-orthogonality assumption on v in this statement.
The field defining rho is still the ACTUAL matching unit-plane field,
which supplies the essential full-E coercivity; it is not replaced.

For each eps the affine minimizer z_eps exists uniquely as before.
The fixed competitor and energy triangle still imply

 ||z_eps||_H1 <= C eps^(-1/2).                       (2)

The only changed step is the full quadratic form. Every z in E obeys
Q(z)=0, but now

 Q(v+z)=Q(v)+2 Re Q(v,z),
 |eps Q(v+z_eps)|
 <=eps |Q(v)|+C eps||v||_H1||z_eps||_H1=O(sqrt(eps)). (3)

Thus it still tends to zero, and eps P_eps(v+z_eps) is bounded because
eps E_eps(v+z_eps) is bounded and E_eps-P_eps=Q. This is precisely the
bound used to control trace-visible coefficients. All subsequent steps
in MAIN11 are unchanged: K=ker Tr_sigma|E; invisible coefficients may
grow as eps^-1/2 but have O(eps) local squared m_eps norm; finite regular
patches bound the coefficients in K-perp; positivity and exhaustion
give the liminf; one fixed trace minimizer gives the limsup. Equation(3)
replaces the original exact constancy everywhere it was used.

Both walls stay because all z have zero wall traces. The real-valued
basis whose complex span is E yields the same pseudoinverse nodal
distance c_R-b*G^dagger b. Every kernel and mode is retained. In the
original response case Tr_-v=0 this reduces to MAIN11. If F(E)=0 is
known, its stronger exact constant-Q identity is true but unnecessary
for this leading cost theorem.

This separates intrinsic trace/resonance optimization from source
construction. The actual source question remains to evaluate or bound
its particular outer trace; merely invoking(1) on an adjoint field does
not do that. Source equations, both conormals and outgoing terms must
still be supplied when using the result for a physical comparison.
No general N/X/CB/SC conclusion follows.
