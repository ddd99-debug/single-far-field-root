# Required diagnostics and other screened routes

AUTHOR_RESEARCH. These are not the round's physical exclusion output.
The all-frequency regional physical estimate is separately frozen.

## 1. Mandatory hostile test: analytic smoothing can retain an atom

For \(t>0\) let \(E_t=e^{t\Delta_{S^2}}\) and fix \(d\in S^2\).
On finite measures set \(P\mu=\mu-\mu(S^2)\delta_d\).
The operator \(E_tP\) has the real analytic kernel
\(K_t(x,\omega)-K_t(x,d)\). Its distributional kernel is exactly
\(\operatorname{span}\{\delta_d\}\): every spherical harmonic multiplier
of \(E_t\) is \(e^{-t\ell(\ell+1)}\ne0\), so \(E_t\) is injective on
distributions; \(P\mu=0\) says precisely that \(\mu\) is a scalar atom at
\(d\). Thus neither analytic smoothing nor a finite-dimensional kernel
implies atom-free kernel elements. This is an operator diagnostic,
not a scattering counterexample.

## 2. Mandatory hostile test: actual nested nodal walls with finite atomic incidence

At a fixed positive \(k\),
\[
 j_0(k|x|)={1\over4\pi}\int_{S^2}e^{ik\omega\cdot x}\,d\omega
          ={\sin(k|x|)\over k|x|}.
\]
Choose a ball containing the two simple zero spheres \(r=\pi/k,2\pi/k\)
and small disjoint radial collars about them. Uniform continuity on the
compact product of this ball and \(S^2\), for the integrand and every
derivative of order at most two, gives a finite positive quadrature
approximation in \(C^2\). Symmetrizing its nodes under
\(\omega\mapsto-\omega\) makes
\[
 h(x)=\sum_j a_j e^{ik\omega_j\cdot x}
\]
real valued without degrading the approximation. Normalize total weight
to one, so \(h(0)=1\).

The radial derivative of \(j_0(kr)\) is bounded away from zero on
sufficiently small collars of those simple zeros. Small enough \(C^2\)
error preserves its sign there and the opposite signs at each pair of
collar endpoints. The intermediate value theorem gives exactly one zero
on each radial line in each collar. The implicit function theorem gives
two closed real analytic radial graphs; derivative formulas make them
\(C^2\)-close to the original spheres. Positivity of the principal
curvatures and the strict gap between the two collars persist.

For the two obstacles enclosed by these graphs, \(h\) is an actual
incident field with scattered field zero: it is entire Helmholtz, zero
on each wall, and zero scattered field satisfies radiation. Exterior
uniqueness identifies those fields with the physical solutions.
Their relative collision kernel therefore contains the finite atomic
measure \(\sum a_j\delta_{\omega_j}\).

This construction does not maintain homothety or the fixed quartic,
and does not produce a coefficient-one SINGLE plane wave.
It refutes a proposed general nested-wall atom-free principle, not C154.

## 3. Genuine Cauchy extraction and its fixed-frequency cost

Outside a fixed sphere \(R>R_{\max}\), every actual finite-measure field
has the complete decomposition
\[
 u_{\ell m}(r)=4\pi i^\ell\mu_{\ell m}j_\ell(kr)
                         +b_{\ell m}h_\ell^{(1)}(kr).
\]
The Wronskian \(j_\ell h_\ell'-j_\ell'h_\ell=i/z^2\) gives
\[
 \mu_{\ell m}={kR^2\over4\pi i^{\ell+1}}
       [u_{\ell m}(R)k h_\ell'(kR)
               -u_{\ell m}'(R)h_\ell(kR)] .                      \tag{D1}
\]
Substitution cancels the full outgoing \(b_{\ell m}\) in every channel
and leaves \(4\pi i^{\ell+1}\mu_{\ell m}/(kR^2)\) in the bracket.
Deleting either Cauchy datum does not perform this cancellation.

At fixed \(kR>0\),
\[
 h_\ell^{(1)}(kR)\sim-i(2\ell-1)!!/(kR)^{\ell+1}.
\]
For every fixed \(a>0\),
\((2\ell-1)!!a^\ell\) grows faster than any fixed exponential:
the ratio of consecutive terms is \(a(2\ell+1)\to\infty\).
An angular analytic bound \(C e^{-c\ell}\), even multiplied by a fixed
homothetic factor \(\rho^\ell\), does not pay D1. The missing item is a
correlated Cauchy cancellation with factorial strength, not ordinary
analyticity of each datum separately. The regional proof bypasses D1
by its paid whole-source growth comparison.

The spherical atom test is also exact:
\(\sum_m|\mu_{\ell m}(\delta_d)|^2=(2\ell+1)/(4\pi)\), so \(Q_L=1\).
For general finite complex measures, the normalized spectral projection
kernel is bounded by one and tends to zero off the diagonal by
Christoffel--Darboux; dominated convergence gives
\(\lim Q_L(\mu)=\sum_\omega|\mu(\{\omega\})|^2\).
This detects atoms but does not establish A154.

## 4. Literal homothetic return operator, with the actual response

Let \({\cal C}_\kappa\mu=(\partial_\nu-\Lambda^{\rm ext}_{K,\kappa})
H_\kappa\mu|_{\partial K}\), where the exterior DtN is the actual
outgoing Dirichlet solution operator on the fixed real wall.
Exact scaling of the physical problem gives
\[
 \gamma_{\rho K,k}(\rho y)=\rho^{-1}{\cal C}_{\rho k}\mu(y),
\]
\[
 {\cal R}_{\rho,k}\mu(x)
  =\rho\int_{\partial K}\Phi_k(x-\rho y)
                         {\cal C}_{\rho k}\mu(y)\,dS_y .
\]
The complete collision return equation is
\[
 H_k\mu|_{\partial K}={\cal R}_{\rho,k}\mu|_{\partial K}.           \tag{D2}
\]
The factor is \(\rho\), from the surface factor \(\rho^2\) and normal
factor \(\rho^{-1}\); \({\cal C}\) is evaluated at \(\rho k\).
This is exact homothety of the same experiment, not an additional
frequency measurement.

The first failed shortcut would apply a scalar inverse Herglotz trace to
the right side of D2 and claim an angular contraction.
Neither membership in that trace range nor a bounded inverse in the
necessary factorial graph norm has been established. Analyticity of a
returned boundary value does not establish either.
The sphere model is diagonal and has high-order return
\(\rho^{2\ell+1}(1+O(1/\ell))\); a nonconstant quartic radial graph
couples all allowed high and low degrees. The exact coupled replacement,
including a legal full combined-field high block and its finite Schur
complement, is developed in `ACTUAL_MULTIPOLE_ATTACK.md`, M4--M12.
Its first weighted estimate W remains unpaid.

## 5. Boundary algebra and the failed entire-field repair

With \(S_j(z)=\sum z_i^j\),
\[
 P_1=S_4+S_2-1,\qquad P_\rho=S_4+\rho^2S_2-\rho^4,
\]
\[
 P_\rho-P_1=(\rho^2-1)[S_2-(1+\rho^2)].                          \tag{D3}
\]
Therefore their common complex zeros obey
\(S_2=1+\rho^2,\ S_4=-\rho^2\).
An initial planning record had the wrong sign in D3; it was corrected
append-only in native memory before any proof used it.

If an actual holomorphic field vanishes on a smooth piece of either
complex wall, local analytic division writes it as that defining
polynomial times a holomorphic function. This is local. The external
physical field is not thereby entire, nor do two local divisions supply
a global entire quotient across the unknown source domain.

An attempted repair was to extend the physical field by zero inside D
and apply an entire Helmholtz/Fourier rigidity theorem. Its precise
failure is the nonzero distributional source:
\[
 (\Delta+k^2)U^0=\gamma\,\delta_\Gamma .
\]
Thus the Fourier transform is not supported on the characteristic sphere
as an entire homogeneous solution would be. Removing that source would
remove the actual response. Keeping it instead leads to the useful exact
interior identity M1 and the new moment equations M2--M5.
That is a materially different repair attempt, not a repeated assertion
of entire continuation.

## Status and references

Both mandatory hostile tests were completed before trusting any generic
smoothing argument. They motivate the actual-source approach but do not
constitute the new physical result.
All of the results here are derivations or scoped diagnostics, not
independent verification returns.
The spherical identities use the standard inputs and domains recorded
in `fixed_input/EXTERNAL_DEPENDENCIES.md`, with DLMF 10.47, 10.50,
and 10.19 read as grounding. No high-frequency phase theorem is rerun.
