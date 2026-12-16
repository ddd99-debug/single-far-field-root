# NAB32-3. A double spectral moment encoded in the real quadrupole error

Keep the genuine surface measures and the original shell volume norm from NAB32-1. Use the signed orientation $B-A$ and let $q$ be the material-outward pressures of a shell mode $u$ on the two walls. On either meridional rim write $c=\nu_\rho$, $s=\nu_z$ and use $e^{i\varphi}$ for the azimuthal factor. In the actual matching application all fields in this calculation are those of the true experiment. We use a scalar spectral parameter to differentiate free kernels with the loads **held fixed**.

Define $L(g)=g_B\,dS_B-g_A\,dS_A$ and
\[
 G_\lambda^-(x)=\frac{\exp(-i\sqrt\lambda |x|)}{4\pi|x|},
                 \qquad W(g;\lambda)=G_\lambda^-*L(g).
\]
The incoming square root is taken locally with positive real value at $\lambda=k^2$. By the outgoing dual of Green's formula,
\[
      R(g)=0\quad\Longleftrightarrow\quad W(g;k^2)|_A=0.             \tag{1}
\]
Necessity follows by testing against every outgoing free monopole in $A$. For sufficiency $W$ has zero Cauchy data on the inner side of $\Gamma_A$, is continuous there, and its normal derivative on the shell side is $g_A$. Its jump across $\Gamma_B$ (exterior minus interior) is $-g_B$. Pairing against an outgoing test in the shell and outside $B$ gives the zero functional of NAB32-1 after conjugation. The same calculation works in every angular order. Neither interior Dirichlet invertibility nor boundary analyticity is needed.

## Reduction of the tensor

For the physical match the second-order correction in NAB32-1 is $Q_{ij}=R(\nu_i\nu_j q)$, with zero trace. Its entries of orders $0,1,2$ are combinations of the three sources
\[
            c^2 q,\qquad e^{i\varphi}cs q,\qquad e^{2i\varphi} c^2 q.
\]
Negative orders have exactly the same radial data, by reflection in a meridional plane, with no conjugation of $q$. For an arbitrary shell mode this decomposition still holds for the tensor of boundary representatives, without asserting that the outgoing adjoint commutator acts on its derivatives.

Let
\[
  g=e^{i\varphi}c^2 q/\rho,\qquad W=W(g;k^2),\quad
  Z=\partial_\lambda W(g;\lambda)|_{\lambda=k^2}.
\]
This is a regular order-one load, including at axis poles, since $c=O(\rho)$ with $c/\rho$ smooth even at a smooth pole. Use $x_\pm=x_1\pm i x_2$ and $\partial_\pm=\partial_1\pm i\partial_2$. In all regions away from the sheets,
\[
 \begin{split}
 W(c^2q;k^2)&=x_-W+2\partial_- Z,\\
 W(e^{2i\varphi}c^2 q;k^2)&=x_+W+2\partial_+ Z.                    \tag{2}
 \end{split}
\]
Indeed $2\partial_j\partial_\lambda G_\lambda^-(x)=-x_j G_\lambda^-(x)$ directly, so the right sides are the convolutions with the source multipliers $y_\pm$. For $Z=e^{i\varphi}Z_1$ one has $\partial_-Z=Z_{1,\rho}+Z_1/\rho$ and $\partial_+Z=e^{2i\varphi}(Z_{1,\rho}-Z_1/\rho)$. Thus the difference of the two left sides after removal of their respective azimuthal factors is $4Z_1/\rho$. On the inner material, $(\Delta+k^2)Z=-W$.

In particular vanishing of $Q$ is equivalent to the following full inner-volume tests:
\[
 \begin{array}{ll}
 W(g;k^2)=\partial_\lambda W(g;\lambda)|_{k^2}=0 &\text{in }A,\\
 W(e^{i\varphi}cs q;k^2)=0 &\text{in }A.                            \tag{3}
 \end{array}
\]
In the first line the derivative vanishing alone on all of $A$ suffices. The full expression (2) holds without setting $Q$ to zero. This identifies precisely which differentiated layer can survive a formal commutation.

For example if (3) holds, then the actual physical order-one field $Y=e^{i\varphi}u_\rho$ is outgoing and on either wall $g=(c/\rho)Y$. Testing (1) gives
\[
 \int_{B-A}\frac{c^3}{\rho}|q|^2=0,\qquad
 \int_{B-A} s c^2 |q|^2=0 .
\]
The first moment also vanishes with an extra factor $z$, since (2) for the vertical coordinate gives $W(zg;k^2)=zW+2\partial_z Z$. The products here use full area $2\pi\rho\,d\ell$ after azimuthal integration. Neither integral has an asserted one-sided sign for general walls.

## A genuine strict-shell countercheck on setting the tensor to zero

Take concentric balls of radii $a<b=a+\pi/k$. The shell mode $u(r)=\sin(k(r-a))/r$ has $q_A=k/a$, $q_B=-k/b$. If the order-two tensor term vanished, (1) would require cancellation of the layers with density $c^2e^{2i\varphi} q$. Equivalently test directly with the smooth outgoing order-two spherical wave $r_{\rm test}=h_2^{(1)}(kr)c^2e^{2i\varphi}$ on the inner exterior, where the angular $c$ here is the sine of the polar angle on a sphere. This is a degree-two harmonic because $r^2c^2e^{2i\varphi}=x_+^2$. The resulting pairing is a nonzero constant times $a h_2^{(1)}(ka)+b h_2^{(1)}(kb)$. By the explicit formula
\[
           h_2^{(1)}(x)=i e^{ix}(1+3i/x-3/x^2)/x
\]
these terms cannot cancel: the two phases are opposite but the parenthetical factors differ in imaginary part. Thus the shell Green trace condition $\sum_i Q_{ii}=0$ gives no full vanishing, even in a smooth exact strict shell. The radial mode in this test is not an outgoing derivative of a physical pure double wall. The check addresses a proposed cancellation by shell identities alone. No proof that (3) is forced by the actual first-order equations is available.