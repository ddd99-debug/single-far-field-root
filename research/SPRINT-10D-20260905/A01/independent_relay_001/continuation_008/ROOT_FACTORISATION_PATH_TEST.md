# Root test of a separate single-pattern factorisation route

Status: independent research calculation and primary-source scope check, not a new native-verified theorem or an original uniqueness result. Written during the M47 fresh run on 2026-09-08 UTC. This route was considered independently of the auxiliary incident-path constructions.

## Question tested

Could a physical factorisation/range identity rule out the distributional plane column admitted by the abstract M42 operator countermodel? In particular, could one infer obstacle containment from membership of one measured far field in the range of a test-obstacle Dirichlet-to-far-field map, without a boundary noncontinuation hypothesis?

## Primary source actually checked

Ma and Hu, *Factorization method with one plane wave: from model-driven and data-driven perspectives*, arXiv:2101.09664v1, https://arxiv.org/pdf/2101.09664 . Root read the introduction, the full displayed standard factorisation/range formulation in Section2.1, and the hypothesis and complete proof of Theorem3.7 on printed page15. The one-wave containment implication there uses convex polygonal geometry and noncontinuation at corners. It does not assert that implication for all smooth boundaries. The test-domain spectral nonresonance condition is explicit. The earlier discussion of a disk also permits continuation toward its centre. No corner hypothesis is imported into the original smooth class here.

The separate official 2025 seminar announcement https://ymsc.tsinghua.edu.cn/info/1057/4306.htm was opened. It announces a result for nonreal wavenumbers; it supplies no proof for the present positive real k. This announcement is not a carrying theorem. Search results on phaseless data, reference objects, elastic scattering and multiple illuminations were not used as premises. The searches were not an exhaustive literature review.

## Direct three-dimensional physical test

Take k=1, the original incident p(x)=exp(ix_z), and a sound-soft ball of any fixed radius R>0. Its outgoing field has the exact expansion

    s_R(r,t)=-sum_(l>=0) i^l(2l+1) [j_l(R)/h_l(R)] h_l(r) P_l(t).

There is no real positive zero of h_l, by the j/y Wronskian. At the fixed radius R the complete normalized series give, for all sufficiently large l,

    |j_l(R)| <= C R^l/(2l+1)!!,
    |y_l(R)| >= c (2l-1)!! R^(-l-1).

Consequently the coefficients of h_l(r)P_l(t) obey an A2 bound C A^l/(l!)^2 after absorbing polynomial factors and the finite initial indices. On every real annulus rho<=r<=M with rho>0, the positive Hankel polynomial bound and derivative recurrences cost at most C_M (2l-1)!! rho^(-l-1) times a fixed polynomial in l for each fixed derivative. Since (2l-1)!!<=2^l l!, the full sum and every spatial derivative converge there. It therefore supplies a Helmholtz continuation of the actual scattered field to every r>0. This is a statement about this physical ball field, not a proposed general smooth-field continuation theorem.

For every rho>0, let phi_rho be this smooth full trace on r=rho. The unique outgoing Dirichlet solution outside that test sphere has exactly the same spherical coefficients. Hence its far field is the original measured s_R^infinity. If G_rho denotes the test-ball Dirichlet-to-far-field map, then

    s_R^infinity belongs to Range(G_rho) for every rho>0,

including rho<R. Any additional spectral nonresonance required to replace Range(G_rho) by a spectral Picard test can be met by choosing sufficiently small rho. Thus the unqualified implication “one-pattern range membership implies physical obstacle containment” fails already for the original plane scattering by a smooth ball. This calculation agrees with the primary paper's stated need for a noncontinuation mechanism; it does not challenge its polygonal theorem.

This test does not construct two Dirichlet obstacles with the same plane-wave data: the continued field on r=rho has trace phi_rho, while an admissible second sound-soft ball would require phi_rho=-p on its whole boundary. Range membership does not impose that additional equation. The missing Dirichlet trace equation is precisely why the calculation cannot be promoted to a physical counterexample.

## Consequence for further research

A usable physical restriction on a difference-operator kernel would have to retain the exact prescribed Dirichlet trace for both obstacles. Smooth continuation or range membership alone cannot provide it. No such hypoelliptic/kernel theorem is proved here. This rejects a concrete proposed inference, rather than using the literature's open-problem language as a stopping rule. Original Goal remains UNRESOLVED / ACTIVE.
