# A1: exact location of the missing two-wall regularity theorem

AUTHOR_UNVERIFIED; FRESH_NOT_SUBMITTED; NOT_FORMALIZED. Nested branch, complete original geometry and both actual normal data retained. This record sharpens the gap in DERIVATION_002_REGULARITY_BOUNDARY.md, SHA256 96a6609fa51e722eb8ef756806ed4e0ac43f0e724e111d1dbc8a311d05711c5b. It does not claim a new uniqueness bridge or use finite-dimensionality as regularity.

## Definitions

Fix the two original nested CB obstacles, not a changed geometry. Let Omega=D2\cl(D1), and let E denote the full complex Dirichlet eigenspace at k^2 on Omega. For e in E put

    q_e=partial_nu1 e on Gamma1,
    r_e=partial_nu2 e on Gamma2,
    g_e=(S2 r_e)|D2.                                             (14)

Both q_e and r_e are determined by the same e. The material-outward convention makes the inner shell outward derivative -q_e. Smoothness of the complete compact shell boundary gives smooth traces, with every eigenspace multiplicity and every interior zero retained. No componentwise arbitrary source assignment is allowed.

Define E_ent to consist of those e for which the analytic germ g_e has an entire Helmholtz continuation f_e that is a tempered distribution on real R^3. Such a continuation, if it exists, is unique because D2 is a nonempty open set. Tempered entire Helmholtz solutions are exactly H alpha for angular distributions alpha on S^2. To see the relevant direction explicitly, take the spatial Fourier transform: (|xi|^2-k^2) fhat=0 forces support on |xi|=k. In normal coordinates to that smooth sphere, multiplication by its defining function kills only the zeroth normal delta, not its derivatives. Hence fhat is a distribution on the sphere, giving the claimed H representation with the usual fixed Fourier normalization. Conversely H alpha is smooth entire, solves Helmholtz, and grows polynomially on real space.

The definition contains a REAL restriction: arbitrary shell eigenfunctions are not asserted to have such an entire continuation. Even smoothness of g_e throughout D2 does not imply it. This is the exact selection condition that the physical source imposes in addition to shell resonance.

## Proposition: exact normal-germ characterization

The compatible incoming distributions K of record 002 correspond bijectively to E_ent. The correspondence is

    alpha -> U_{1,alpha}|Omega,
    e -> the unique alpha_e with H alpha_e=f_e.                    (15)

For the original prescribed plane, the matching condition is specifically

    g_e(x)=exp(ik d.x) for every x in D2.                          (16)

It is not merely existence of an entire continuation or freedom to select one. Equality on any nonempty open subset of D2 suffices in (16), by analyticity, but verifying a finite list of jets does not.

## Proof using the two actual normals

Green's formula over the FULL shell, with its two normal orientations, gives

    e=S2 r_e-S1 q_e        in Omega,
    S2 r_e=S1 q_e          in D1 and in G2.                        (17)

For clarity, the first formula follows from e=0 on the entire shell boundary and

    e(x)=integral_boundaryOmega Phi(x,y) partial_nOmega e(y)dS_y.

For x outside the closed shell the same integral is zero, giving the second formula. This is an ordinary bounded-domain Green identity, not a new distributional relative-source construction. If Omega has more than one component, sum over all of them; none is discarded.

Suppose e in E_ent and f=f_e. Define physical candidates only in their own fluid domains:

    W1=f-S1 q_e in G1,       W2=f-S2 r_e in G2.                    (18)

Each solves Helmholtz there and differs from the prescribed entire incident f by an outgoing layer. In Omega, f=g_e=S2 r_e, so W1=e. Therefore W1 has zero trace on the whole Gamma1. On Gamma2, continuity of the single layer and f=S2r_e on its interior give W2=0. Exterior Dirichlet uniqueness makes (18) the actual scattering solutions for incident f, not adjustable waves. Formula (17) gives W1=W2 in G2, so their full far fields agree. Their normals equal q_e and r_e: for q_e use the shell equality W1=e; for r_e use the equality from G2 and the smooth continuation of W1 through Gamma2 within G1. Thus every mode selection admitted by E_ent retains its actual two Cauchy datasets.

Conversely, let alpha in K and set e=U_{1,alpha}|Omega. Its actual normals are q_e,r_e, and the own-obstacle source formula for D2 gives H alpha=S2 r_e throughout D2. The function H alpha is entire and tempered, so e belongs to E_ent and alpha=alpha_e. These constructions are inverse. Injectivity also follows directly: a zero shell restriction forces a zero total field by unique continuation in G1, hence a zero entire incident by outgoing uniqueness and a zero incoming distribution. No completeness assertion about a finite angular subset is involved.

Applying the source identity to the fixed original p gives (16). Conversely (16), together with e in the full E, supplies the two actual original-p solutions via (18). Thus (16) is an exact fixed-source compatibility test. We do not search for such an e or manufacture one.

## Real/imaginary structure of the entire-continuable subspace

Although g_e is complex even for real e, its imaginary part is always the already-entire smooth Herglotz wave

    Im g_e=I2 r_e                when e and r_e are real.          (19)

If e in E_ent, then Re e and Im e also belong to E_ent. Indeed the outer normal for overline e is overline r_e, and

    g_overline_e = overline{g_e} + 2i I2 overline r_e.              (20)

The right side has an entire tempered continuation whenever g_e does, since the correction is a smooth Herglotz field. Taking complex linear combinations gives the assertion. Under (15), (20) is exactly T alpha from record 002. Thus the real structure is completely compatible with the same two atomic incoming classes and does not suppress them.

For the actual p, (19)-(20) produce the explicit alpha_R,alpha_I of record 001. They are selected by the same physical e and not by arbitrary choices in E. A putative regularity proof must control the REAL part of the continuation of g_e in (19), or equivalently its singular incoming class. Existing imaginary-kernel positivity controls only the smooth term.

## The exact first open arrow

There is presently no proof of

    e in E_ent with the two real correlated normal pairs
       => alpha_e has no nonzero point masses.                    (OPEN)

Any proof of this implication, valid for the original geometry class, would eliminate (16), because its profile is delta_d. It cannot be justified by the analyticity of g_e inside D2: analytic continuation can retain a distributional angular spectrum, as record 002's exact actual-source ball test shows. Nor can it be justified by positivity or finite-dimensionality, as that record's analytic positive operator test shows. Those tests do not disprove (OPEN), since neither supplies its complete two-wall hypotheses.

This is the concrete mechanism boundary reached by A1. The next useful input would have to constrain the entire continuation in (14) using the actual coupled q_e/r_e traces, with bounds that distinguish angular point masses from L2 profiles. Another finite-dimensionality calculation, another radiation identity, or an estimate stated only on already-L2 input does not cross this boundary.

## Scope and reproducibility

These are exact author derivations and diagnostic countertests. They neither construct a nonunique obstacle pair nor exclude a legal nested pair. There are no computed residuals, roots, approximations, changed parameters, spectral truncations, or external accepted facts. Reproduce (17) by Green's identity, (18) by exterior Dirichlet uniqueness, and (20) by S-overline S=2i I. The only full-source constants are those fixed in record 001.

Terminal verdict: CHECKPOINT.
