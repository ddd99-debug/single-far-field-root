# Result of the signed C137 reference-defect probe

2026-10-21 UTC · stage11a round12 · execution_backend: PHAROS.
**AUTHOR_UNVERIFIED. No native submission or new fact.**

The whole candidate is [PROOF.md](PROOF.md). It gives a narrowly scoped outcome
(a), together with the obstruction to a general positivity argument. The new
candidate consumer is a quadratic local budget on displacement directions
satisfying an independent reference first-variation condition. It is not a
general N consumer.

For the actual inner-obstacle response to the original coefficient-one p,
before any matching assumption, the complete defect transfers to

    D_F = delta b_F(U_-^F[p] composed with F,Z0)
        = f_p(Z0-Z_F)
        = 1-integral_Gamma+ j (U_-^F[p] composed with F)
        = 1-F_ZF(-d).

Z0 is the fixed reference outgoing lift with its ENTIRE kernel projection
removed; j is its full outer interface conormal jump. Z_F is the complete
outgoing transpose-adjoint with that fixed interface source. Its Hermitian
adjoint is incoming. The residual for Z0-Z_F contains both piecewise volume
sources and the interface source (a_F-1)j. The complete actual-field C137 sum
also contains the tangential conormal term and the explicit outer-trace
contact term in PROOF (4.4), (5.2). Under hypothetical source matching the
same shell vector is the actual p response, the outer trace is zero, and
D_F=ell(g_e^F)=1.

For a static family F_t=id+tV, with V real smooth, compactly supported inside
the fixed sphere and zero near the test ball, define the reference functional

    M_p(V)=integral_Gamma- (V.nu_-)q0 partial_nu- z
                           -integral_Gamma+ j V.grad U_-^0[p].

Both complete walls occur; this is the complex-valued real-linear first variation, with
no conjugation and no discarded tangential term. It uses only fixed
reference fields. If M1=||DV||infty, C1=26+5k^2, C2=41+4k^2 and

    K_V=M1^2 M_ext L_p Z_* (C2+2 M_ext C1^2),

where Z_* is the explicit reference upper bound in PROOF (2.4), then

    |D_t-t M_p(V)| <= K_V t^2

whenever |t|M1<=1/2 and M_ext C1 M1|t|<=1/2. This follows from the full
coefficient expansion and exterior resolvent identity, without estimating
the two historical source errors separately.

The real space M_p(V)=0 has codimension at most two. Three disjoint outer-wall
normal bump directions furnish a nonzero member that actually moves the
outer boundary. For every such V and

    0<|t|<=min{1/(2M1),1/(2 M_ext C1 M1),1/sqrt(2K_V)},

the bound is <=1/2 and excludes matching for the original p. When the
symmetric gradient is nonzero on the shell, the exact old separately
estimated epsilon_src(F_t)A_*(F_t) is bounded BELOW by c_V|t| with c_V>0,
whereas this new bound is K_V t^2. Thus it is strictly smaller for all
sufficiently small nonzero t in that nonempty class. This is an asymptotic
improvement of the independently controlled bound; no claim is made that
its threshold is uniformly larger than C137's old threshold.
No deformed resonant family or geometry outside the old neighborhood has
been separately exhibited. The strict estimate remains valid for the whole
actual kernel whenever resonance occurs, but that possible additional
coverage has not been demonstrated. This limits the mathematical gain to
the proved author-level directional budget.

The uncontrolled general term is M_p(V), or D_F without a smallness regime.
Optical identities control an integrated radiation norm and retain the mixed
plane/adjoint scattering term; they give no sign or pointwise lower bound for
F_ZF(-d). The candidate has not proved automatic cancellation for arbitrary
geometry. No differing handle type, arbitrary finite deformation, new
physical counterexample, extra measured data, or C043 capacity extension is
claimed. General N, X, CB and SC remain open.

Recommended disposition: main may review this ONE complete candidate for a
single whole gate if the limited quadratic consumer is useful. Do not gate
the routine adjoint identities separately. Do not resume the generic
positivity route without an independent input controlling the full mixed
functional. Source scope and historical receipt limits are in
[SOURCE_SCOPE.md](SOURCE_SCOPE.md).
