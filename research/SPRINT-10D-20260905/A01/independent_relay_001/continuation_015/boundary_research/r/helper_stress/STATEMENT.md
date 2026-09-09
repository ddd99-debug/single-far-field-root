# Physical momentum balance and the failure of a mismatch positivity shortcut

RH_MODE=RETHLAS_ONLY. Helper tag: helper_stress. Required role: gpt-6-astra / ultra. Effective backend identity: UNVERIFIED. History visibility: current full input, its three staged references, fresh lane work, and public primary literature. This is a bounded helper result, not a proof of original alternative A or B. No verifier has been invoked by this helper.

Fix the original k>0 and d in S². Let D be any bounded smooth sound-soft obstacle with connected exterior, allowing disconnected D and disconnected boundary. Let

\[
U(x)=e^{ikd\cdot x}+s(x),\qquad
s(r\theta)=\frac{e^{ikr}}rF(\theta)+O(r^{-2}),
\]

where s is outgoing, and let ν point from D into its exterior. Surface measure on S² is ordinary area measure, not normalized area measure.

The following identities hold:

\[
\int_{S^2}|F|^2\,dS=\frac{4\pi}{k}\operatorname{Im}F(d),
\tag{1}
\]

\[
Q_D:=\int_{\partial D}\nu|\partial_\nu U|^2\,dS
=2k^2\int_{S^2}(\theta-d)|F(\theta)|^2\,dS(\theta).
\tag{2}
\]

Consequently, for nonempty D,

\[
d\cdot Q_D=-2k^2\int_{S^2}(1-d\cdot\theta)|F(\theta)|^2\,dS(\theta)<0.
\tag{3}
\]

These statements use only the smooth original boundary; they do not assert regularity of a mismatch boundary.

The following exact tests delimit their uniqueness content.

1. Every smooth complex Dirichlet Helmholtz eigenfunction v on a bounded smooth domain Ω satisfies
\[
\int_{\partial\Omega}\nu|\partial_\nu v|^2\,dS=0,
\qquad
\int_{\partial\Omega}(x\cdot\nu)|\partial_\nu v|^2\,dS
=2k^2\int_\Omega|v|^2\,dx.
\tag{4}
\]
There are explicit nonzero ball examples, including one with nonconstant complex phase.
2. For every translation a,
\[
U_{D+a}(x)=e^{ikd\cdot a}U_D(x-a),\quad
F_{D+a}(\theta)=e^{ik(d-\theta)\cdot a}F_D(\theta),\quad
Q_{D+a}=Q_D.
\tag{5}
\]
Thus different physical obstacles have the same complete global stress vector, even at exactly the original fixed k,d and incident amplitude. Their full complex far fields need not agree.

3. A substantive exponential-multiplier repair gives, for every unit ω and τ>0 and every nonzero smooth bounded Dirichlet Helmholtz field v,
\[
\int_{\partial\Omega}e^{\tau\omega\cdot x}(\omega\cdot\nu)|\partial_\nu v|^2
=2\tau\int_\Omega|\partial_\omega(e^{\tau\omega\cdot x/2}v)|^2>0.
\tag{6}
\]
The exact ball example satisfies this positive identity for arbitrarily large τ; neither side is forced to vanish. For an equal-data physical pair, subtraction leaves a signed difference of bulk energies, as derived in PROOF.md.

Equal full complex far fields imply equal Q. Equations (1)–(5) do not imply that a nonempty mismatch is impossible. The first unresolved implication is:

> Equality of the full physical far fields and both exact sound-soft boundary conditions force the bounded nonempty mismatch region to be absent.

In particular, neither an auxiliary Dirichlet eigenfunction nor the translated physical examples are an original-target equal-data pair.
