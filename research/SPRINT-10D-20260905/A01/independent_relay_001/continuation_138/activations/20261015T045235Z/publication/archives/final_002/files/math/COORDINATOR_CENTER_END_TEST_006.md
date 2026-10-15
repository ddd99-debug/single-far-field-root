# Proposed reduction of a nonalgebraic common curve to a complex center end

AUTHOR_RESEARCH, not independently accepted. This is a proposed genuine follow-through using the same two actual fields and explicit bound. It is not an exclusion of the center end or a proof of T_sph.

Write W(t,mu)=V(t,t mu), and define Wsharp by conjugating its analytic coefficients. Let Gamma be an irreducible one-dimensional analytic component of {W=Wsharp=0} in C* x C containing a real meridian zero germ. The component is closed in this ambient space. The following argument needs careful audit of the analytic component/projection facts; it does not assume arbitrary smooth walls have algebraic continuations.

## Uniform bounds from the actual correlated phases

For T=|t| and M=2|mu|+1 the exact common-zero estimate is

    T exp(|Im((mu-1)t)|) <= A exp(A^2/6)
       [exp(2 sqrt(2) A sqrt(M))+exp(2 e A^2 M/T)].

For |mu|<=R and T>=1, the right side is at most

    C(A,R)=A exp(A^2/6)
       [exp(2 sqrt(2) A sqrt(2R+1))+exp(2 e A^2(2R+1))].

Thus every common zero over that disk has T<=max(1,C(A,R)). No unknown propagation constant occurs. Also, splitting T>=1 and T<1 exactly as in COORDINATOR_ENTIRE_RADIAL_TEST_005 gives a single constant C_A for

    |Im g|<=C_A(1+|mu|),   g=(mu-1)t,

on every sheet of Gamma, not just a chosen graph.

## Conditional properness, then an algebraic consequence

Assume temporarily that Gamma has no sequence (t_n,mu_n) with t_n->0 and mu_n bounded. This is the unproved center-end exclusion, isolated as a hypothesis for this reduction. The preceding upper bound and this temporary lower-bound property make the projection Gamma -> C_mu proper.

A fiber cannot contain a curve: if mu=mu0 were constant on Gamma, the identity W(t,mu0)=0 on a nontrivial t germ would continue to all t!=0. The meromorphic escape t=w^-1, z=mu0 w^-1 is excluded by the full-series growth lemma. Hence the proper projection has discrete compact fibers, thus finite fibers. On the normalization, or equivalently by local Weierstrass root descriptions, it is a finite branched covering of C, with a fixed finite degree n counted with multiplicity. Its image is both open and closed and is therefore all of C. The critical values may initially be an infinite discrete set; no finite exceptional set is assumed.

Let g_1,...,g_n denote its values over a regular mu. The symmetric trace

    F(mu)=sum_j g_j(mu)^2

is a single-valued entire function: local branch permutations leave it invariant, and the finite local root descriptions remove the apparent branch singularities. Since every |Im g_j| is bounded by C_A(1+|mu|),

    Re F=sum_j[(Re g_j)^2-(Im g_j)^2]
       >= -n C_A^2(1+|mu|)^2.

An entire function with this one-sided polynomial bound on its real part is a polynomial of degree at most two. Indeed apply the Borel-Caratheodory inequality to -F on disks of radius 2R to bound |F-F(0)| on radius R by O(R^2), then let R tend to infinity in Cauchy's coefficient estimates. Consequently

    sum_j (Re g_j)^2 = Re F + sum_j (Im g_j)^2
       <= C(1+|mu|)^2,

so all g_j satisfy |g_j|<=C'(1+|mu|). Every elementary symmetric function s_j of these values is entire and O((1+|mu|)^j), hence a polynomial of degree at most j. The relation

    g^n-s_1(mu)g^(n-1)+...+(-1)^n s_n(mu)=0

makes g, and therefore t=g/(mu-1), algebraic over C(mu). Substituting mu=z/t and clearing powers of t produces a nonzero polynomial relation in (t,z) carrying the original zero germ. Packet 001's algebraic-germ argument would force t=A on the real germ.

## Precise proposed conclusion and remaining arrow

If the analytic component and proper-projection details above are supplied, every non-original common-zero wall germ would force a sequence of complex common zeros on its continued component with t_n->0 and bounded mu_n. The entire/nonalgebraic radial-graph case is therefore not the only potentially covered case: finite proper multivalued projections also become algebraic by the two-phase bound.

This does NOT show such center accumulation is impossible for the specified infinite sphere series. The center is an essential singular point of the continuation, and no finite-multipole replacement or uniform lower bound near it is justified. The potentially decisive next task is an actual all-A analysis of W=Wsharp near t=0 with bounded complex mu, not an assumption that properness holds. Algebraicity and global meromorphicity of arbitrary walls are not premises of T_sph.
