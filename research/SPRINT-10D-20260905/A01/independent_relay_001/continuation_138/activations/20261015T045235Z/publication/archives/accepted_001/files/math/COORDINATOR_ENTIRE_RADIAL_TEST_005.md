# A proposed two-phase consequence beyond algebraic curves

AUTHOR_RESEARCH; not submitted or accepted. This does not assume a general wall is a radial graph or has an entire continuation.

Suppose a real meridian zero germ of the specified actual V can be written t=f(mu), z=mu f(mu), where f extends to a meromorphic function on the whole complex mu plane and is nonzero on the initial real interval. Any pole at a finite mu0 is forbidden by the meromorphic escape lemma: t=f(mu), z=mu f(mu) are meromorphic near that point and t has a pole, while V=0 continues to the punctured neighborhood. Thus f would be entire.

The zero set of a nonidentically-zero entire f is discrete. The complement is connected. Both actual identities V(f(mu),mu f(mu))=0 and Vsharp(f(mu),mu f(mu))=0 propagate from the real zero germ to that complement. For Vsharp this follows by the identity theorem directly from real values of the original germ; no independently adjustable conjugate field is introduced.

Set g(mu)=(mu-1)f(mu), T=|f(mu)| and M=2|mu|+1. COORDINATOR_COMMON_CURVE_TEST_004 gives

    T exp(|Im g(mu)|) <= A exp(A^2/6)
        [exp(2 sqrt(2) A sqrt(M))+exp(2 e A^2 M/T)].

If T>=1, taking logarithms and using log(x+y)<=log 2+max(log x,log y) shows

    |Im g(mu)| <= log(2A)+A^2/6
                   +max(2 sqrt(2) A sqrt(M),2 e A^2 M).

Replacing the fixed logarithmic constant by its absolute value gives a positive bound C_A(1+|mu|). If T<1, including zeros of f where the field expression itself is not evaluated, then |Im g|<=|g|<=1+|mu|. Consequently the entire function g has

    |Im g(mu)|<=C'_A(1+|mu|)

on the whole plane, with an explicit finite C'_A obtainable from the preceding lines. This forces g to be affine: its imaginary part is an entire harmonic function of at most linear growth, whose derivatives of order at least two vanish by the disk Poisson derivative estimates as the disk radius tends to infinity. The Cauchy-Riemann equations then give g(mu)=alpha mu+beta.

Since g(1)=0, beta=-alpha and f is constant. A positive real radius germ then forces this constant to be A by the exact C059 all-degree concentric trace exclusion. Thus, if checked, no nonconstant entire or globally meromorphic radial graph can be a real common-zero germ of the actual sphere field. This includes transcendental entire radius functions; algebraicity is not used in this argument after the pole step.

The required audit points are propagation on C minus the discrete zero/pole set, the correlated conjugate identity, the undivided bound at zeros, and the linear-growth harmonic conclusion. None permits claiming that every smooth closed wall has this continuation property. For arbitrary walls, branching, natural boundaries and ends approaching t=0 at finite complex mu remain untreated. A possible genuinely central next obligation is to control those ends for the actual two-phase equations, rather than impose a global meromorphic graph as a new target assumption.
