# Result of the signed C137 reference-defect probe

2026-10-21 UTC · stage11a round14 correction · execution_backend: PHAROS.
**AUTHOR_UNVERIFIED. No native submission or new fact.**

The complete statement is [STATEMENT.md](STATEMENT.md), with the whole argument
in [PROOF.md](PROOF.md). The frozen round12 files and report are preserved;
[CORRECTIONS.md](CORRECTIONS.md) and [EXACT_DIFF.patch](EXACT_DIFF.patch) record
the bounded changes. This correction is not new mathematical progress.
The candidate gives a narrowly scoped outcome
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

For L0=-Delta-k^2 the corrected kernel projection is
Pi L0 w=+sum_j phi_j integral_Gamma+ h partial_nu+ phi_j. The minus signs
in PROOF (2.2) and (4.3) remain correct; the two different trace assignments
in Green's identity explain the distinction. In the source-identification
argument p-S_-^F q_e is the total field; only -S_-^F q_e is outgoing.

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
been separately exhibited. The independent quadratic amplitude budget is
for the same actual original-p response U_-^{F_t}[p]. The whole-E_{F_t}
exclusion means that every hypothetical e reproducing p is identified by
complete exterior uniqueness with the restriction of that response, so
each would force D_t=1 and contradict its independently obtained bound.
There is no amplitude-independent quadratic bound for arbitrary e in E_{F_t}.

For the same reference and protected neighborhoods, the old C137 theorem
already covers the sufficiently small tail of every fixed legal direction:
||F_t-id||C4=|t| ||V||C4, so its positive old radius delta_* applies whenever
|t|<=delta_*/||V||C4. The strict budget comparison is made within that old
validity neighborhood; it proves no enlargement of the geometric exclusion
set. Historical Lemma 7 already supplies a nonconfocal multiple-resonant
family through exact spectral scaling. The newly read scope card does not
identify that curve with a fixed linear cancellation path id+tV, nor prove
the classes disjoint. Its history is retained at card scope, without new
personal full-original-proof credit. The corrected candidate remains an
author-level directional budget, pending any authorized complete gate.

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
