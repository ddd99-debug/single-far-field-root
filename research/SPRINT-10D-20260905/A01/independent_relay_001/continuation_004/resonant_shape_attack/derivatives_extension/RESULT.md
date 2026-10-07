# Finite-jet extension: complete scoped result

Terminal status: CHECKPOINT — complete author candidate; no fresh native
verification was called by this subtask. Original A remains open; B was
not touched.

The unrestricted extension from atoms to finite jets is false. If
\(Y(\theta)=a\cdot\theta+i b\cdot\theta\), with \(a,b\) independent, and
\(q=\pm(a\times b)/|a\times b|\), the nonzero source-position dipole
\[
 \eta_q=D_a\delta_q+iD_b\delta_q
\]
satisfies \(T\eta_q=Y(\theta)K'(\theta\cdot q)\) for every real zonal
transfer kernel. Its phase residual is exactly zero.

The exact off-zero extension is nevertheless valid for the exponentially
decaying spherical multipliers used in the resonant construction.
More precisely, assume the eventually nonzero real multipliers satisfy
\(a_{l+1}/a_l\to\rho\), \(a_{l-1}/a_l\to\rho^{-1}\), with \(0<\rho<1\).
A finite-point distribution \(\mu\) admits any smooth complex correction
\(z\) with
\[
 \operatorname{Im}\big(\overline Y T(\mu-z)\big)=0
\]
if and only if
\[
 \mu=p_+(\Delta_{S^2})\eta_{q_+}
       +p_-(\Delta_{S^2})\eta_{q_-}
\]
for real polynomials \(p_\pm\). Such sources already have zero residual
with \(z=0\). In particular every nonzero finite jet supported where
\(Y\ne0\) is excluded, and no genuine quadrupole exception exists.
Antipodal source points are allowed in this statement.

The proof resolves the possible derivative-symbol cancellation directly:
set \(F=u\mu_I-v\mu_R\) and
\(W=-\operatorname{div}(\nabla u\,\mu_I-\nabla v\,\mu_R)\).
The degree-\(l\) residual is exactly \(A_l\Pi_lF+B_l\Pi_lW\), with
\(A_l/a_l\to c>0\) and \(lB_l/a_l\to d>0\). Its two potentially competing
top jet orders differ by one and have zero leading mixed pairing in the
spherical spectral kernel. Positive diagonal terms and lower-order
off-diagonal terms therefore force \(F=W=0\). These exact equations then
give the stated kernel by local polynomial algebra.

The complete proof is FINITE_JET_KERNEL_CLASSIFICATION.md, SHA256
bb9e789dd2cb8074b6da912b114437cff6a9a06a90a2f9a7cb9cbfd64051a19f.
The proof contains all abstract hypotheses and the sign convention for
the polar dipole.

For the controller's actual matched-load centers
\(Y(q_i)=g_i\ne0\), the polar exception is absent. The theorem therefore
supplies the exact phase obstruction once a nonzero finite-jet aperture
limit has been established. This packet does not establish that limit,
its normalization, uniform moving-wall remainders, or exclusion of all
critical families. The controller is developing that analytic bridge
separately.

No old file was changed, no environment was installed or upgraded, and
no native verifier or recursive team was started.
