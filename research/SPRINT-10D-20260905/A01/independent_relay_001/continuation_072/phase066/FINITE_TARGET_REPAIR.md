# Executed finite nonlinear target repair on the actual resonator fields

AUTHOR_RESEARCH, written while req1 is pending. This note is outside that submitted scope. It uses the exact physical estimates whose independent check is pending; it does not inherit a future verdict wholesale. No numerical trial or separate model helper is involved.

## Actual equation, not a frozen complex loading

Let u be the selected ACTUAL field, alpha its exact Schur coefficient, eta=epsilon^(1/3), and theta=arg(alpha). On a fixed annular collar of S_b the physical pullback is identity and both u and alpha phi solve the homogeneous Helmholtz equation. Interior elliptic estimates therefore upgrade the submitted H1 error to

    ||u-alpha phi||_C^(m+2)(collar) <= C_m eta

for each fixed m. The lower bound |alpha|>=c>0 follows from the prescribed positive actual mass. The real radial derivative of exp(-i theta)u at S_b equals |alpha|phi_r(b)+O(eta), with phi_r(b)=-Nk/b nonzero. Thus it has one uniform strict sign throughout a smaller collar. This uses a nonzero REAL normal derivative proved everywhere on this actual wall, not division by a possibly vanishing complex normal trace.

Along each radial ray the real equation

    Re(exp(-i theta)u((b+rho(omega))omega))=0

has a unique small root. The endpoint signs at fixed small positive/negative offsets follow from |alpha|phi and the O(eta) error. Monotonicity gives existence and uniqueness, and ordinary implicit differentiation gives a globally smooth real graph with ||rho||_C^m<=C_m eta. No incidence, common obstacle, or old wall changes in this step. B is only a target, so the same actual complete u is used at every point of the finite motion. The graph remains strictly between A and the actual C with uniform separation.

Writing T=u|S_b, a Taylor expansion using the ACTUAL u_r gives

    rho=-Re(exp(-i theta)T)/(|alpha|phi_r(b))+O_C^m(eta^2).

The unitary target trace is sqrt(J_rho)u((b+rho)omega), J_rho the surface-Jacobian ratio. Its complete expansion is

    T_new= i exp(i theta) Im(exp(-i theta)T)+O_C^m(eta^2).

Indeed the first real transport cancels the real trace; the imaginary radial derivative is O(eta), its product with rho is O(eta^2), and sqrt(J_rho)=1+(H_B/2)rho+O_C^m(eta^2). The curvature term times T is O(eta^2) and is RETAINED in the remainder. This is the actual finite target response, with a controlled magnitude O(eta) and nonlinear error O(eta^2). It does not assert a uniform contraction of the complete norm: the imaginary part can carry essentially all of T.

## Decisive whole-wall test

Every exact whole zero wall in this collar would have to be this SAME real nodal graph, because it must satisfy the unique real equation on every ray. The remaining imaginary trace is therefore not an optional coordinate. Submitted part C bounds its FULL norm below by c exp[-C exp(C'/epsilon)] for every positive epsilon. Consequently this finite nonlinear real-target correction cannot finish the wall, even though it solves one phase exactly and has small geometric cost. This is more precise than pretending an approximate complex normal division supplies an exact target.

The actual shell spectrum is recomputed conceptually from the new real graph: its second full eigenvalue remains above k^2, while its first eigenvalue varies by O(eta). Therefore its k^2 eigenspace is either zero or the one-dimensional first space, not a frozen old E. In either case an exact zero wall is excluded by the old complete simple-shell/constant-phase argument. No old projection Q is used to calculate T_new.

The fixed-field, fixed-theta real-nodal repair is exactly idempotent: after the first step that real equation is already zero on the unique graph, and its next small radial correction is identically zero by the same monotonicity. Thus iterating THIS actual nonlinear phase repair cannot reduce its nonzero imaginary residual further. This is an executed obstruction for the specified repair map, not a ban on coupled changes of C or arbitrary changing phases.

Changing B changes the mass region. On the moved band, |u|<=C eta and its thickness is O(eta), so |int_(Omega_rho)|u|^2-m|<=C eta^3. This is an estimate, not exact preservation of m after moving B. Nothing about this optional target repair is needed to maintain the exact fixed-B mass claim in req1.

## Consequence for this implementation

The finite common response crosses the weak image and the real target correction is genuinely nonlinear and inexpensive. The unresolved second complex phase is not removed. At fixed aperture the quantitative lower bound forbids iteration to zero inside the target neighborhood; decreasing aperture invokes the proven candidate's diverging preparation cost and closed-exterior limit. The construction cannot be rescued by holding a scalar mass, using a unitary trace convention, or repeatedly taking smaller target corrections. These are conclusions about this exact simple-subshell implementation only. A different full multi-phase physical geometry remains untested here.
