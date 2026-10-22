# N39: actual target collar budget; the same-chain balance fails

execution_backend: PHAROS. stage11n, round39.
Status: AUTHOR_UNVERIFIED. The task assigns no verification gate.

The integrated candidate and complete argument are in
THEOREM_AND_PROOF.md. No arbitrary target norm, freely chosen source,
incident amplitude change, material zero extension, or near-root is
assumed.

Fix the original \(k,d,p=e^{ikd\cdot x}\), one finite legal \(D_0\),
and an independently fixed analytic legal \(B\) with positive gap and
connected shell. The result covers a smooth \(C^4\)-small ambient
deformation neighborhood of \(D_0\), with maps supported away from
\(\partial B\). The whole forward inverse and original plane load pay
the actual \(U_D\) norm. \(U_B\) uses its own full exterior inverse.
Analytic boundary estimates then pay its local material-side
continuation; C137 alone is not used to do that.

Write \(T=U_D|_{\partial B}\), \(Q=\partial_NU_D\),
\(\delta=\operatorname{Im}(\overline Q\Lambda_B^-T)\),
\(\Delta_\delta=\|\delta\|_2\), and
\(P=k\|F_{E_B^+T}\|_2^2/(16\pi^2)\).
Accepted fact 3079f11ab880c409 supplies the exact scalar alternatives.
For \(T\ne0\) and \(\Delta_\delta>0\), retain the actual velocity
\(\sigma_0=P\delta/\Delta_\delta^2\) and corrected target
\(z=-T-Q\sigma_0\). If \(\Delta_\delta=0\), the scalar is not payable.
If \(T=0\), the zero linear target needs no correction.

The actual outgoing lift \(Z=E_B^+z\) has a fixed positive complete
inward real collar and a smaller fixed complex tube, independent of
the deformation and target amplitudes. A sufficient separate budget is

\[
A=C_0\left(A_B+A_D+\frac{P A_D^3}{\Delta_\delta^2}\right),
\]

where \(A_D\) is explicitly paid by the forward inverse/incident load,
and \(A_B\) by \(B\)'s own forward problem. The scalar denominator is
retained, not hidden in a constant. The continued field is
\(\widetilde U_B-U_D-\widetilde{E_B^+(Q\sigma_0)}\).
In particular \(E_B^+[-T]=U_B-U_D\), with normal data
\(-\Lambda_B^+T\), not \(-Q\).

For \(e_z=\|z\|_{H^{1/2}(\partial B)}\), a fixed tangent-ball scale
\(b\le g_*/8\) paid by that continuation, and \(0<a\le b/6\), the
R2B31 collar norm obeys the derived interpolation estimate

\[
M_a\le C_I(a)A^{1-\theta(a)}e_z^{\theta(a)},\qquad
\theta(a)=\frac{\log(2b/(b+3a))}{\log2},\qquad
C_I(a)\le C_{\rm fixed}(1+a^{-3}).
\]

Use the SAME collar and R2B31's SAME common-radius shell chains.
Their final radius \(r\) satisfies \(r\le a/3\). A chain from the
inner-wall seed to the complete \(2a\)-offset has at least
\(g_*/a\) enlargements. Consequently, for the supplied exponent
\(\mu(a)=2^{n(a)+1}-1\),

\[
\frac1{1+\mu(a)}
\le2^{-g_*/a-1}<\frac a{g_*}
<1-\theta(a).
\]

The power of \(e_z\) in the resulting absolute-error cost certificate is
therefore

\[
\theta(a)(1+\mu(a))-\mu(a)
=1-(1-\theta(a))(1+\mu(a))<0.
\]

This is the precise failure of this interpolation/propagation
combination. It is NOT a lower bound for actual or optimal control
costs, nor a proof that the interpolation exponent is optimal on the
actual residual family. It uses R2B31 as an unverified candidate input,
not as an accepted predecessor.

Two additional unpaid inputs remain explicit even for a future
improvement of the exponent comparison:

- The actual outer velocity must fit its safety allowance:
  \(P\|\delta\|_{C^j}/\Delta_\delta^2\le\eta_j\).
  Qualitative scalar unlocking does not supply this inequality.
- An actual near-root family must supply \(e\to0\) while the declared
  budgets remain controlled. A fixed nonzero-residual design has a
  smaller neighborhood with its uncorrected residual bounded away
  from zero. A large legal torus is a finite geometric reference,
  not a near-root.

R019's jointly selected source, walls, analytic width, full inverse,
finite remote materials and feedback retain their positive historical
credit. They do not supply the independent-\(B\) estimate for free.
No original CB pair, iteration, \(C^\infty\) limit, new accepted fact,
or autonomous successor is claimed.

Route assessment: **no** for the displayed tangent-ball interpolation
combined with the supplied common-radius R2B31 cost. A useful successor
would need a different source-specific norm estimate or an improved
propagation cost, as well as the scalar and actual near-root inputs.
