# N71. Meridional spinor stress

Use N17's $Y=u_\rho,\ v=u_z-iku,\ a=\sqrt\rho(Y+i v),\ b=\sqrt\rho(Y-i v)$, $A=k-1/(2\rho),\ B=k+1/(2\rho)$ (scalar coefficients here) and $D=\partial_\rho-i\partial_z$. The equations are $D a=A b$, $\bar D b=-B a$. Put $L=\Im(\bar Y v)$, $E=\rho(|Y|^2+|v|^2)$.

Define a real symmetric two-dimensional tensor by
\[
 {\cal T}=T_{11}+T_{22}=A|b|^2+B|a|^2=2kE-2L,\qquad
 {\cal Q}=T_{11}-T_{22}+2i T_{12}=\bar b\bar D a-a\bar D\bar b .
\]
On the positive-radius meridian $\operatorname{div} T=(2 L/\rho,0)$
since $D{\cal Q}+\bar D{\cal T}=2A'|b|^2+2B'|a|^2=4L/\rho$. Differentiated square roots cancel in $\cal Q$, and $L=O(\rho)$ by oddness on the free axis. Thus $T=O(\rho)$ there, with no axial contribution to compact meridian integration. This extends to a pole on a true smooth wall by one-sided smoothness.

On either actual zero wall with $\nu=(c,s)$, $\tau=(s,-c)$, $H_q=\Im(\bar q\partial_\tau q)$ the traction is
\[
 T\nu=2\rho\left[k |q|^2\nu+H_q(c^2-s^2,2cs)\right].
\]
Wherever $ab\ne0$, set $\lambda=\log|a/b|$, $M=|a\bar b|$, $n=(\Re(a\bar b),\Im(a\bar b))/M$, $C=2k\cosh\lambda+\sinh\lambda/\rho$. Then
\[
 T=M\{n\otimes\nabla\lambda+\nabla\lambda\otimes n-(n\cdot\nabla\lambda)I+C(I-n\otimes n)\}.
\]
This follows from $2a\bar b\bar D\lambda={\cal Q}+CM(n_1+i n_2)^2$. On the wall $n=(c^2-s^2,2cs)$, $M=\rho |q|^2$, $\lambda=0$ and $\partial_\nu\lambda=2(H_q/|q|^2+kc)$ by $\partial_\nu Y=-(\kappa+c/\rho)cq+s\partial_\tau q$, $\partial_\nu v=-(\kappa+c/\rho)s q-c\partial_\tau q-ikq$. Since $n\cdot\nu=c$, this gives the formula. At zero pressure use the polynomial expressions directly.

Locally $\nabla h=M n$ by N17. Then $\Delta h=-C_\lambda M$ and $\Delta\lambda=\operatorname{div}(C n)$ on these charts. Indeed $D\log(a/\bar b)=C(n_1-i n_2)$ and the local imaginary part contributes only a divergence-free rotated gradient. These are precisely the compact-variation equations of $\int(\nabla h\cdot\nabla\lambda-C|\nabla h|)$. The second equation need not hold without singular terms at zeros. No extremal property is assumed.

For a conformal field $X=(f,g)$, $f_\rho=g_z,\ f_z=-g_\rho$, globally
\[
 \operatorname{div}(TX)=2kE f_\rho-2L(f_\rho-f/\rho).
\]
Dilation about an axial point has divergence $2kE$. In the strict shell $\int E=2k^2\int \rho |u|^2$ by energy and the vanishing integral of the longitudinal current. The $|q|^2$ part of the traction already gives the entire integral by the Rellich identity. Multiply the physical equation by $(x-x_0)\cdot\nabla\bar u$ and take real parts. The remaining $H_q$ term sums to zero, consistent with NGA-3.

With $R$ the spherical radius, $\theta$ from $+z$, $f_+=F/(4\pi)$, the pure field has
\[
 T=2kE\,\widehat R\otimes\widehat R+O(R^{-2}),\qquad
 E=\frac{2k^2\sin\theta(1-\cos\theta)}R |f_+|^2+O(R^{-2}).
\]
On interior angular intervals with nonzero $f_+$, NCH-07 gives $n\to(\cos\theta,-\sin\theta)$, $\lambda=O(R^{-1})$, $\nabla\lambda=O(R^{-2})$ by differentiating the single-phase expansion. Equivalently insert this expansion in $\cal Q,\cal T$. The leading coefficients continue even to angular zeros and the polynomial formulas after square-root cancellation have uniform remainders up to the axis. This outgoing law is not assumed in a mixed experiment. The finite-radius formula has a term involving $\nabla\lambda$ with no controlled sign.
