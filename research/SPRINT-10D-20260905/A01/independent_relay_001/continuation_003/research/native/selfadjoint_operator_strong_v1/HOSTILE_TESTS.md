# Independent reconstruction and hostile tests

RH_MODE=RETHLAS_ONLY. Parent supplied the initial Cayley ansatz; the
helper independently reconstructed every construction step and then
authored the complete proof. This is not the required independent
native verification. The complete candidate is frozen for the parent.

1. **Real versus complex constraint count.** The restriction
   lambda(p)=(f,p)=0 on J-real p imposes two real conditions. Its
   complexification is exactly the simultaneous test-function
   annihilator of f and Jf, not merely the complex kernel of one
   arbitrarily extended functional. The proof checks this by writing
   h=p+i*q, noting that the test argument is conjugate-linear.

2. **Correct sign for negative A_1.** With eigenvalue -epsilon_l,
   R_1 has eigenvalue 1/(1+i*epsilon_l).
   For the odd J-real zonal i*z_o, the coefficient is
   -i*c_o/(1+i*epsilon_o), not its conjugate. Equations (4)--(6)
   then give the nonzero real determinant exactly. No genericity
   assumption on d or epsilon is needed.

3. **L^2 density is established rather than assumed.** The two
   correcting zonals have norm one but point evaluations of order
   sqrt(l). Solving the two real conditions costs O(l^(-1/2)) in
   norm. Thus every J-real polynomial is approximated by constraint
   polynomials. Merely observing that evaluation is unbounded would
   not have proved simultaneous two-constraint density.

4. **Smooth density uses different corrections.** The high-degree
   corrections need not tend to zero in C-infinity. They are not used
   for that claim. Fixed degree0/1 corrections are continuous in the
   smooth topology, and are applied to smooth polynomial
   approximations of an already constrained function. This yields
   density exactly in the codimension-two smooth subspace.

5. **No false closed-subspace contradiction.** The fixed correction
   projection is not bounded on L^2, because point evaluation is not.
   Its kernel can be dense in L^2 while having codimension two in
   smooth topology. The proof never assumes otherwise. This is why
   an L^2-injective smoothing operator can have a nontrivial
   distributional kernel.

6. **Gram--Schmidt spans, not just completeness.** Starting from
   arbitrary dense vectors in the constrained L^2 space would not
   guarantee the exact smooth annihilator. The proof projects the
   entire spherical harmonic list. Its real algebraic span equals
   every constraint polynomial; real Gram--Schmidt preserves that
   span, including after zero residuals are discarded. This supplies
   both L^2 completeness and smooth annihilator density.

7. **Explicit kernel decay.** C_n bounds the polynomial and its
   coefficient-conjugate on coordinate polydiscs of radius n.
   For every fixed complex compact set the nth kernel summand is
   bounded by 2^(-n-2) for all sufficiently large n. The finitely
   many preceding terms are polynomials. Complex local uniform
   convergence and Cauchy estimates control every derivative, not
   just pointwise convergence on the real sphere.

8. **Positivity/negativity versus distributions.** Strict negativity
   means (Bh,h)<0 for every nonzero h in L^2; it is not a bounded
   coercivity estimate. f and Jf are not L^2 vectors. Therefore
   Bf=BJf=0 does not violate strict negativity or injectivity.
   Equation (9) and smooth density independently identify the entire
   distributional kernel.

9. **Resolvent analyticity is proved.** A general bounded L^2
   operator need not preserve analytic functions. The proof instead
   writes AR=A+i*ARA and explicitly realizes the latter kernel by
   a continuous complex bilinear pairing of two entire H-valued
   functions. Conjugation is not inserted into this bilinear
   formula; doing so would spoil holomorphy in one variable.

10. **Distributional inverses.** I-i*A is not assumed invertible on
    all distributions merely because it is invertible on H.
    R-I=i*A-ARA is first shown smoothing; the inverse identities
    have smooth residual kernels, which vanish on H and therefore
    vanish identically. This establishes both distributional inverse
    identities before the kernel is pulled back in equation (11).

11. **Injective difference does not contradict same column.**
    DeltaF=(2/alpha)R_2*B*R_1 has all three factors injective on H.
    It kills delta_d, but delta_d is not in H. Its only distributional
    kernel elements are the two required singular generators.
    No nonzero combination can be L^2 because its distinct Dirac
    coefficients must both vanish.

12. **Nonzero data and the opposite direction.** The l=0 coefficient
    proves the common column is nonzero exactly. It prevents
    delta_-d from equaling the second kernel generator. Independently,
    f_- - Jf is a nonzero smooth vector, so B-injectivity forces
    the opposite-column difference. These arguments agree.

13. **All stated operator axioms, not just optical scalar data.**
    Cayley unitarity yields the two full operator optical identities;
    J-reality yields the pointwise reciprocal kernel; injectivity of
    F and F* yields dense range. No scalar single-incidence
    normalization is substituted for any of these properties.

14. **Sign scope.** Re F=(2/alpha)R* A R is strictly negative for the
    constructed operators. This is an additional imposed auxiliary
    property. The proof does not assert that every physical sound-soft
    obstacle has a negative Hermitian real part for all modes at an
    arbitrary fixed frequency. In particular no original hypothesis
    has been modified.

15. **Entire angular kernel is not obstacle realization.** The
    construction specifies no spatial boundary, Dirichlet trace or
    simultaneous scattering realization. Entire kernels, negative
    operator real parts and all listed identities remain insufficient
    to certify those missing conditions. The exact countertest does
    not refute original physical uniqueness.

No unsupported internal implication was found in this independent
reconstruction; the parent-controlled fresh native check is separate.
The first unproved physical arrow remains same-column equality plus
complete sound-soft obstacle realization implies exclusion of a
distinct original admissible obstacle.

Terminal verdict: CHECKPOINT
