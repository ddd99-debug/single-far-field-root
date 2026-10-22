Let \(S^2\) be the unit sphere with area measure, and let \(\Pi_l\) be the
orthogonal projector onto spherical harmonics of degree \(l\). Let \(T\) be
the real spherical multiplier
\[
 T=\sum_{l\geq0}a_l\Pi_l,\qquad a_l\in\mathbb R,
 \tag{1.1}
\]
where, for some \(0<\rho<1\), the multipliers are nonzero for all sufficiently
large \(l\) and
\[
 \frac{a_{l-1}}{a_l}\longrightarrow\rho^{-1},
 \qquad
 \frac{a_{l+1}}{a_l}\longrightarrow\rho.
 \tag{1.2}
\]
The finitely many initial multipliers may vanish. These assumptions imply
exponential decay of \(|a_l|\), so \(T\) has a real smooth zonal kernel
\[
 K(\theta\cdot q)
 =\sum_{l\geq0}a_l\,\frac{2l+1}{4\pi}P_l(\theta\cdot q).
 \tag{1.3}
\]
The series and every fixed number of derivatives converge uniformly.

Fix linearly independent vectors \(a,b\in\mathbb R^3\), and put
\[
 u(\theta)=a\cdot\theta,\quad v(\theta)=b\cdot\theta,\quad
 Y=u+iv,\quad
 q_\pm=\pm\frac{a\times b}{|a\times b|}.
 \tag{1.4}
\]
Thus the zero set of \(Y\) on the sphere is exactly \(\{q_+,q_-\}\).
For a complex distribution \(\mu=\mu_R+i\mu_I\), with real distributions
\(\mu_R,\mu_I\), define
\[
 \mathcal R_T\mu
 =\operatorname{Im}(\overline Y\,T\mu)
 =u\,T\mu_I-v\,T\mu_R.
 \tag{1.5}
\]
All point-supported distributions below are finite sums of finite jets.
This includes every distribution supported on a finite set.

For a tangent vector \(w\in T_qS^2\), use the source-position derivative
convention
\[
 \langle D_w\delta_q,\phi\rangle=w\cdot\nabla_{S^2}\phi(q).
 \tag{1.6}
\]
In ordinary distribution-derivative notation this has the opposite sign
from a coordinate derivative of \(\delta_q\). Set
\[
 \eta_q=D_a\delta_q+iD_b\delta_q
 \quad(q=q_+\text{ or }q_-).
 \tag{1.7}
\]
The vectors \(a,b\) are tangent at these two points. The spherical Laplacian
has eigenvalues \(-l(l+1)\), and its action on distributions is defined by
duality with the same differential operator on test functions.

**Theorem 1 (complete finite-jet classification).**
For a complex distribution \(\mu\) supported on a finite subset of \(S^2\),
the following statements are equivalent:

1. There is a complex \(z\in C^\infty(S^2)\) such that
   \(\mathcal R_T(\mu-z)=0\).
2. \(\mathcal R_T\mu=0\).
3. There are real polynomials \(p_+,p_-\) such that
   \[
   \mu=p_+(\Delta_{S^2})\eta_{q_+}
       +p_-(\Delta_{S^2})\eta_{q_-}.
   \tag{1.8}
   \]

In particular, if the support of \(\mu\) avoids \(\{q_+,q_-\}\), the existence
of such a smooth \(z\) forces \(\mu=0\). No separation from antipodal points
is assumed, and the orders of the finite jets are arbitrary.

This is a stronger off-zero result than the atomic obstruction, but an
extension excluding all nonzero finite jets is false. Formula (1.7) is an
explicit nonzero dipole exception.

Also check the application to the specified reduced spherical transfer and matched-load centers in section 7. No actual aperture-moment limit is asserted by this statement.