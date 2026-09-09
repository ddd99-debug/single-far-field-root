# New root proposal: an analytic gauge for the entire canonical shell jet

Root independently derived this proposal while the complete M55v2 audit
was running, after reading the actual M48 recursion, the new spectral
construction and the Cauchy interface. It is UNPROVED EXPLORATORY INPUT,
not a consequence asserted on the basis of a verifier label. Original
fixed-plane Goal and all its quantifiers remain unchanged.

The next test is whether a finite-dimensional analytic gauge realizes
ALL the fixed canonical formal shell/graph jets analytically on a bounded
annulus, rather than only the first jet of M56 or the smooth all-jet repair
of M55. The subsequent original-target attack remains the global incident
realization and the exact coefficient-one plane.

## Observable structure to check from the complete sources

For n>=4 the canonical M48 recursion chooses f_(b,n)=0 and f_(a,n)
in a fixed five-dimensional real quadratic span, and sets the regular
degree-one coefficients alpha_(n,1m)=0. These statements must be checked
in the exact full formulas, including any third-order interpolation
shift; do not assume that a symbol v3 is the actual total coefficient.
The fixed coefficients at orders 0,1,2,3 are retained without reselection.

Thus the full formal graph would lie in the finite-dimensional family

  r_b=b+t f_b+t^2 g_b+t^3 h_b,
  r_a=a+t f_a+t^2 g_a+t^3 h_a+sum_j beta_j(t) q_j,

where beta=O(t^4), and q_j are the five real quadratic controls. The
unknown canonical beta series might nevertheless diverge. Test it.

## Proposed analytic gauge, not yet verified

For a Helmholtz field on a shell containing a fixed intermediate sphere,
its regular l=1 radial coefficient is a continuous real linear Cauchy
functional. If Y_i are normalized real degree-one harmonics, use

  L_i(W)=int_S [ W partial_nu(y_1(r)Y_i)
                       -y_1(r)Y_i partial_nu W ] dS.

The radial Wronskian makes L_i equal to the j_1 Y_i coefficient, with
the displayed orientation; check all constants and signs. The surface
can be any nearby homologous closed surface inside the shell, because
both fields solve Helmholtz there. This avoids assuming analytic
composition of an arbitrary merely smooth physical field on a fixed
sphere: use the analytic reference pullback and the deformed intermediate
surface, on which the irregular test field is analytic and nonsingular.

Let E(t,beta) be a real analytic orthonormal frame for the isolated
rank-three Dirichlet cluster, and B its compressed operator minus one,
as in the complete local spectral construction. Define the real matrix
G_ij(t,beta)=L_i(E_j physical). At the base it should be an invertible
diagonal normalization matrix. Prove analyticity of G from the surface
integral and the actual parameter/spatial regularity; do not assume
unproved joint analytic regularity up to moving boundaries.

Let A_seed(t) be the complex three-vector of the regular l=1 coefficients
of the ACTUAL total seed polynomial U0+t U1+t^2 U2+t^3 U3. Put

  c(t,beta)=G(t,beta)^(-1) A_seed(t).

Its real and imaginary parts remain independent near zero. Analytic
Gram--Schmidt on those two coefficient vectors gives an orthogonal
matrix O(t,beta). Impose the five entries (11,22,12,13,23) of

  O(t,beta)^T B(t,beta) O(t,beta)

to be zero. At the base, derivatives of O multiply B(0)=0, leaving the
same invertible five-control Hadamard derivative. Finite-dimensional
analytic IFT is therefore a plausible source of analytic beta(t), with
an exact two-dimensional kernel and the prescribed regular l=1 gauge.

The critical new step is proving that this analytic solution has the
ENTIRE canonical formal prefix. A possible induction: at the first
different order, both realizations have identical lower fields/graphs,
so the same five real compatibility equations determine the inner
quadratic coefficients uniquely; their difference field is in the
base l=1 kernel, and its zero regular l=1 gauge forces it to vanish.
This must include the actual first three coefficients and show beta's
first three derivatives vanish, without importing a formal IFT theorem
with unchecked hypotheses. The real-five versus complex-three rank
constraint and flux compatibility need explicit verification.

## What even a positive result would leave open

An analytic family on a bounded shell does not automatically give an
analytic family of globally entire incidences. The regular coefficients
of an exterior continuation may grow factorially for a nonzero parameter,
despite every Taylor coefficient having an entire representative. The
moving-source countertest already shows why compact-dependent parameter
radii cannot be replaced by one global radius without proof.

If the proposed analytic gauge works, ACTUALLY attack the next step:
estimate the particular family's global regular coefficients or its
Cauchy range, seek a singularity showing failure of this concrete family,
or choose a different method for the original unrestricted fixed-plane
target. Do not stop at an analytic-shell lemma or mistake that lemma for
a physical pair. No prior blocked judgment controls the choice of method.

This file is a substantive new research input. It is not a proof,
not yet submitted to native generation or verification, and not included
in the accepted M50--M57 theorem scopes of continuation_009.
