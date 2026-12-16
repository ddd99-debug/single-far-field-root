# NFE32-04. The forced pure-end gap even after transverse optimization

Keep NFE32-03. For **every** actual axial body the endpoint inequality is strict:
\[
                     \mathcal Q_D<C(a).                               \tag{1}
\]
The obstruction is local on an ordinary remote annulus of the physical solution. Thus the gap in this proof can be taken common to two hypothetically matching walls.

On $E>0$ put $n=\mathcal R/E$, $\sigma=S/E$, $\delta=1/(2k\rho)$. Thus $|n|^2+\sigma^2=1$. On a relatively compact chart with $E>0,\delta<1$, the integrand of (2) in NFE32-03 is
\[
 E[m-(N,-2k\psi)\cdot(n,\sigma)],\qquad
 m=1-\psi/\rho=1+\delta(-2k\psi),\qquad |(N,-2k\psi)|\le m.
\]
In particular $1/(1+\delta)\le m\le 1/(1-\delta)$. If on such a chart the integral tends to zero along admissible fields, then
\[
 (N,-2k\psi)-m(n,\sigma)\to0\quad\text{in local }L^2
\]
by bounding its square by $2m[m-(N,-2k\psi)\cdot(n,\sigma)]$. Consequently $m\to(1-\delta\sigma)^{-1}$ and
\[
 \nabla\Phi = N+J_0\nabla\psi
       \longrightarrow \frac n{1-\delta\sigma}
                -\frac{J_0}{2k}\nabla\!\left(\frac{\sigma}{1-\delta\sigma}\right)
\]
in distributions. With $\operatorname{curl}(f,g)=\partial_\rho g-\partial_z f$, it is necessary that
\[
 \mathscr C=\operatorname{curl}\!\left(\frac n{1-\delta\sigma}\right)
             -\frac1{2k}\Delta\!\left(\frac{\sigma}{1-\delta\sigma}\right)
             =0.                                                       \tag{2}
\]

We compute this obstruction where $|\sigma|<1$. Let
$F=\sqrt\rho(Y+i v),\ G=\sqrt\rho(Y-i v)$,
$D_0=\partial_\rho-i\partial_z$. Then
$D_0 F=(k-1/(2\rho))G$ and $\bar D_0 G=-(k+1/(2\rho))F$.
Since $F\bar G=E(n_z-i n_\rho)$, one gets
\[
 D_0\log(F/\bar G)=\frac{2k-\sigma/\rho}{n_z-i n_\rho}.
\]
With $\varphi=\arg(FG)$ locally and
$\log|F/G|=-\operatorname{artanh}\sigma$, this says
\[
 \nabla\varphi/(2k)=
          \frac{1-\delta\sigma}{1-\sigma^2}\, n
          +\frac{J_0}{2k}\nabla\operatorname{artanh}\sigma .
\]
No global phase assumption is involved. Subtract its zero curl from (2), to find
\[
 \mathscr C=
 \operatorname{curl}\left[
 \frac{2\delta\sigma-(1+\delta^2)\sigma^2}
      {(1-\delta\sigma)(1-\sigma^2)} n\right]
 -\frac1{2k}\Delta\!\left(\frac{\sigma}{1-\delta\sigma}
                                  +\operatorname{artanh}\sigma\right).   \tag{3}
\]

Take $\rho=r\sin\theta,\ z=r\cos\theta$. At the pure end $a(0)\ne0$ where $0$ denotes the forward polar angle. Indeed the radial flux identity for $\Im(\bar s\nabla s)$ gives
$k\int|a|^2d\omega=-\Im\int\bar p q\,dS=4\pi\Im a(0)$.
This is positive by outgoing uniqueness and nonvanishing of the incident wave on the wall. On a small closed angular subinterval away from the forward point itself, with $a\ne0$, NFE32-01 gives
\[
 n=e_r+O(r^{-1}),\quad \sigma=\frac{L(\theta)}{kr}+O(r^{-2}),
 \qquad L(\theta)=\cot(\theta/2)+\partial_\theta\log |a(\theta)| .
\]
All errors differentiate in $\theta$ without loss and in $r$ with one additional inverse power per derivative. This follows by expanding the compact pressure layer after removal of $e^{ikr}$, as the common phase cancels in $n,\sigma$. In particular $\delta<1,\ |\sigma|<1,\ E>0$ for large radii. Use
$\operatorname{curl}(r^{-2}f(\theta)e_r)=r^{-3}f'(\theta)$ and the flat meridian Laplacian in (3). Then
\[
 \mathscr C=
 \frac{(\csc\theta\,L-L^2)'-L''-L}{k^2r^3}+O(r^{-4}).                 \tag{4}
\]
The coefficient cannot vanish identically near the forward point. Smooth axial regularity and nonvanishing of $a(0)$ imply
$L=2/\theta+c_1\theta+O(\theta^3)$ with differentiated expansions. Hence $\csc\theta\,L-L^2=-2/\theta^2+c_2+O(\theta^2)$, and the numerator in (4) equals $-2/\theta+O(\theta)$. Fix a small positive angle where it is nonzero before taking $r$ large. A relatively compact remote chart with $\mathscr C\ne0$ now contradicts (2) for any putative vanishing-loss sequence and proves (1).

At a matched pair, the same restriction argument as NFE32-02 shows
$\mathcal Q_B-\mathcal Q_A$ bounded below by the infimum of the right side of NFE32-03 (2) on the physical shell, without any condition at infinity there. This follows either by restricting the fields or by the shell Pohozaev identity, which also gives the comparison with arbitrary common remote measure of the correct mass. The strict increase in the optimized bound over NFE32-02 and the nonzero end gap in this note give no reverse inequality between two nested bodies. The condition (2) is necessary for saturation, never asserted necessary for a true physical match. With a nonzero smooth incoming correction the original absolute integral diverges as in NFE32-01, since all these additional transverse tests are compactly supported in their transverse part.
