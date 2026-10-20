# R013 coordinator probe 002 — the missing distinction between a static angular operator and a geometric path

Date: 2026-10-20. Status: **AUTHOR_RESEARCH / partially derived probe**, not an accepted new exclusion. This note records a second analytical input to be tested after first-draft exchange. It does not assert that the proposed endpoint regularity theorem is true. No physical simulation, matching search, auxiliary measured incident wave or modified original problem has been performed.

## 1. A concrete original-source calculation

Temporarily suppose a smooth mathematical deformation of a sound-soft boundary has normal speed \(h\), in the material-to-fluid normal convention. The fixed incident field remains \(p=e^{ikd\cdot x}\). The Eulerian derivative \(w\) of its total field satisfies
\[
(\Delta+k^2)w=0,\qquad w|_\Gamma=-h q_d,
\]
and \(w\) is outgoing because the original incident wave has not been differentiated or changed.

In the project's normalization, an outgoing solution with boundary trace \(f\) has far field
\[
F_w(\theta)=\int_\Gamma f(y)q_{-\theta}(y)\,ds_y.
\tag{1}
\]
Here \(q_{-\theta}\) denotes the normal trace of a *mathematically defined adjoint test solution*, not an additional observed or physically executed illumination. Equation (1) follows by exterior Green reciprocity, or by substituting the zero-boundary test \(U_{-\theta}\) into the outgoing representation. Consequently the formal shape derivative, under the usual differentiability hypotheses that must be checked before use, is
\[
\dot F(\theta;d)=-\int_\Gamma h q_d q_{-\theta}\,ds.
\tag{2}
\]
The pairing is bilinear. It is not \(-\int h|q_d|^2\) at an arbitrary observation direction.

A sign check uses a circular boundary and constant boundary trace \(f\): the outgoing field is \(fH_0^{(1)}(kr)/H_0^{(1)}(ka)\), whose normalized far field is \(-4if/H_0^{(1)}(ka)\). The zeroth angular component of \(q_{-\theta}\) is \(-2i/(\pi aH_0^{(1)}(ka))\), so the full integral in (1) gives that same constant. This is an exact normalization check, not a second physical matching computation.

## 2. Why this input is stronger than the static toy model, but not yet a contradiction

For angular densities integrated against ordinary \(d\omega\), stationary phase gives the scattering matrix normalization
\[
S=I+\frac{i}{4\pi}F.
\tag{3}
\]
For normalized measure \(d\omega/(2\pi)\), the corresponding operator is \(S=I+(i/2)F\). These two conventions must not be mixed.

The usual shape-variation argument pairs (2) with the adjoint scattering solution and produces a one-sign quadratic form for the logarithmic derivative of \(S\) when \(h>0\). The exact time-reversal factors and sign in that statement have **not** been reconstructed in this note; they are a required calculation for any author who elects to pursue the probe.

What is potentially different from a static finite-dimensional-kernel argument is that the boundary normal map at each intermediate domain is injective on incident angular distributions: zero total Dirichlet and Neumann traces imply zero total field in the connected exterior; its entire incident Herglotz wave would then be outgoing, hence zero. This reasoning still needs a legitimate distributional forward-map construction and the exact path hypotheses. It is not enough to assert positivity on \(L^2\).

The coordinator's static model in `COORDINATOR_RECIPROCAL_ANGULAR_MODEL_001.md` has a generator \(N\) with singular null inputs. It therefore does **not** automatically refute a theorem using strictly nondegenerate source forms along an actual monotone geometric path. Conversely, this observation does not establish such a theorem.

## 3. Exact caution about returning columns

Even a positive generator does not justify replacing a closed path by a zero integrated cost. If a sufficiently regular unitary path is written, with a fixed sign convention, as
\[
\dot g_t=iK_tg_t,\qquad g_0=g_T=\delta_d,\qquad
g_t=\delta_d+z_t,\quad z_t\in C^\infty,
\]
then the endpoint condition only gives \(\int_0^T\dot z_t\,dt=0\). Pairing the equation with \(g_t\) leaves the full smooth-loop term
\[
\int_0^T\langle K_tg_t,g_t\rangle\,dt
=-i\int_0^T\langle\dot z_t,z_t\rangle\,dt
\tag{4}
\]
when the Hilbert inner product is linear in its first argument and the distributional pairings are legitimate. The constant-\(\delta_d\) contribution vanishes only after integration; the \(z_t\) contribution remains. The right side can encode a nonzero oriented area of a loop. Formula (4) is not an upper bound, and positivity of its left side is not a contradiction.

For an autonomous positive smoothing \(K\), injective on distributions, one can at least prove a narrower abstract fact. If \(e^{iTK}g=g\), then \(Kg\) is smooth and lies in the finite-dimensional sum of the eigenspaces with \(T\lambda\in2\pi\mathbb Z\setminus\{0\}\). Subtracting the corresponding smooth eigenfunction combination from \(g\) leaves an element of \(\ker_{\mathcal D'}K\), hence zero. Thus this autonomous return kernel is smooth. This proof uses compactness of \(K\), its distributional injectivity, and the spectral theorem on the smooth vector \(Kg\); it does not cover noncommuting, time-dependent geometric generators.

## 4. A genuinely testable next question and its limits

The analytical question is whether the actual geometric path supplies a further coercivity, range or controlled noncommutation property that preserves this return-kernel regularity, or excludes only the original atomic input. An arbitrary unknown estimate is not a result. A useful next derivation must either obtain such a property from complete wall Cauchy data or explicitly evaluate the retained term that blocks it.

For nested Jordan materials, a smooth nested foliation is a plausible mathematical device; it must be constructed with its precise regularity before use. It does not introduce new measured data, but its intermediate solutions cannot be silently identified with either original source. For a nonnested pair, neither a monotone deformation nor the absence of hidden fluid is automatic.

This is optional for the main's mechanism choice. A better actual-source mechanism takes precedence. It is not permission to spend the round on generic operator examples, to claim a source inequality without proof, or to revive the frozen point-pole compensation chain.

**Current actual configuration exclusions from this note: 0.** The unresolved step is the time-dependent geometric passage, not the shape-derivative formula and not a repeated assertion that \(\delta_d\) must be absent.
