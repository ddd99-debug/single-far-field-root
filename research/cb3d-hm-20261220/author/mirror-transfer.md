# The projected test, its true hidden stress, and what the frozen edge transfer misses

Author calculations for HM §5. Throughout $\nu$ points from $A$ into its own fluid, $q=\partial_\nu U_A$, the incident wave is $e^{iz}$, and $M$ reverses $x$. Pair these calculations with [the analytic body and all-tail test](mirror-bands.md) and [the direct shape-pressure calculation](mirror-sparse.md).

## 1. One real projection, with the correct unbounded component

Let $P$ be any relatively open plane piece in $E$. The reflected difference $U_A-U_A\circ M$ has zero trace there and normal derivative $2\partial_x U_A$. Constant-phase real projection commutes with the real Helmholtz equation. Thus if (8) vanishes, the projected difference has zero Cauchy data and vanishes throughout connected $E$ by interior analytic continuation. The difference is purely outgoing because $p\circ M=p$. Taking $r=2\pi n$ and $r=2\pi n+\pi/2$ at each angle in FF4 annihilates both quadratures of the complex far-field difference. Rellich gives equality on $E$. Conversely equality of the far fields gives this equality on $E$ and all the projected tests there. This reproduces 60-MB1 for the fixed phase. The same reasoning holds for $U_A+V_h$, because $V_h$ is genuinely outgoing. On the actual exposed positive face $\Gamma_e=M\Sigma$, $MX$ is an interior point of $G_A$, so taking the two traces yields (10). It is not legitimate to take such a trace on all of $\partial A$. On a hidden plane patch only the real Cauchy step holds, and only in its own connected common-fluid component.

## 2. Stress at a hypothetical exact match

For the HM geometry put $g=U_A|_I$, $h_I=\partial_x U_A|_I$, $\Gamma_h$ the positive hidden graph and $\Gamma_-$ the remaining negative real face. In this section $h_I$ is not the wall velocity. At a match the signed relation of R1401, Proposition 176, at the actual mirror becomes
\[
 4\int_I |h_I|^2
 -\int_{\Gamma_e\cup\Gamma_-}\nu_x|q|^2
 +\int_{\Gamma_h}\{\nu_x|q|^2+
                 2\Re(\bar q\,(\partial_x U_A)(MX))\}=0.          \tag{D1}
\]
Here the last derivative means derivative before composing with $M$. On $\Gamma_e$ this derivative is $-\nu_x q$ by exterior evenness. On $\Gamma_-$ the reflected location is in the material, so its zero-extension derivative vanishes. On $\Gamma_h$ the reflected location is genuinely in $G_A$. There is no contribution from the exterior plane derivative, but the hidden normal trace remains.

An independent bounded-domain verification uses
\[
 S(A_1,A_2)=\overline{\partial_x A_1}\nabla A_2+
 \partial_x A_2\nabla\bar A_1
 -e_x(\nabla\bar A_1\cdot\nabla A_2-\bar A_1 A_2).
\]
It is divergence free for two Helmholtz solutions. On $Q$ at matching the actual field restriction is zero on the two physical faces $\Gamma_-,\Gamma_h$ and on $\Sigma$, and the outward normal on $\Sigma$ is the mirror of $\nu$ on $\Gamma_e$. By equality of Cauchy data the modulus of the derivative there is the modulus of $q$ on $\Gamma_e$. Integrating $S(U_A,U_A)$ gives $\int_{\partial A}\nu_x|q|^2=0$. On $Q_+$ the outward normal on $\Gamma_h$ is $-\nu$. Apply first $S(U_A,U_A)$, then $S(U_A,U_A\circ M)$ there, using the true reflected branch on $H$ and the opposite plane derivatives on $I$. This gives
\[
 \int_{\Gamma_h}\nu_x|q|^2
    =\int_I (-|h_I|^2+|\nabla_u g|^2-|g|^2),\qquad
 \int_{\Gamma_h}\bar q\,(\partial_x U_A)(MX)
    =-\int_I (|h_I|^2+|\nabla_u g|^2-|g|^2).
\]
All traces here come from smooth true own fields, and piecewise smooth seams have zero surface measure. These identities give (D1) including its sign and factor four. They illustrate why the hidden integral cannot be discarded and why this stress identity alone supplies no mismatch. The two $Q_+$ identities in fact hold before any matching assumption.

## 3. The frozen plane at the edge

Set $s=(b_0+x)/\sqrt2$, $n=(b_0-x)/\sqrt2$ in the transverse section. The fluid tangent half-plane is $n>0$. Write $(s,n)=\rho(\cos\theta,\sin\theta)$, $\theta\in(0,\pi)$. On the exterior mirror ray $\theta=\pi/4$, $\partial_x=-\rho^{-1}\partial_\theta$. For the harmonic principal part at zero frequency in the arclength coordinate, the homogeneous Dirichlet extension of $d_\pm\rho^\lambda$ is
\[
 \rho^\lambda\frac{d_+\sin\lambda(\pi-\theta)+d_-\sin\lambda\theta}
                        {\sin\pi\lambda}.
\]
For nonintegers its normal output is exactly (9). At $\lambda=0$ the limit of the coefficient of $\rho^{\lambda-1}$ is $(d_+-d_-)/\pi$. On a fixed line $\Re\lambda=c$ as $|\Im\lambda|\to\infty$, the moduli of the separate coefficients are asymptotic to $|\lambda|e^{-\pi|\Im\lambda|/4}$ and $|\lambda|e^{-3\pi|\Im\lambda|/4}$. On the full homogeneous solution a nonzero integer $m$ has a pole unless $d_-=(-1)^m d_+$. At an incompatible pole subtraction of its harmonic residue produces a logarithmic term. Its derivative on the selected ray loses the residue when $\cos(m\pi/4)=0$. In that case looking only at (9) misses the angular pole. At compatible $m$ the homogeneous angular family is $d_+\cos m\theta+C\sin m\theta$, with normal output coefficient $m(d_+\sin(m\pi/4)-C\cos(m\pi/4))$. Thus even at a removable point an angular homogeneous ambiguity can remain. The smooth two-sided Taylor input has precisely the indicated parity, not two independent coefficients. Compatibility at a higher inhomogeneous order must include all previously generated terms.

For the separate mixed wedge of angle $3\pi/4$ a Neumann condition at zero and Dirichlet at the other side give $\cos(\lambda\theta)$ and $\cos(3\pi\lambda/4)=0$. Thus the positive exponents are $(2j+1)2/3$. The result concerns the frozen wedge alone and does not replace the hidden plate by an artificial Neumann condition.

## 4. All tangential frequencies

For tangential Fourier frequency $\xi$ put $\gamma^2=\xi^2$ for the principal part and $\gamma^2=\xi^2-1$ for the full frozen Helmholtz equation. The reduced equation is $(\partial_s^2+\partial_n^2-\gamma^2)V=0$. For compactly supported smooth data $d(s)$ on the entire line its Fourier transform in $s$ gives the exact half-space output
\[
  \frac1{\sqrt2}\int_{\mathbb R}
       e^{i\alpha\rho/\sqrt2-\rho\lambda_\alpha/\sqrt2}
      (i\alpha+\lambda_\alpha)\widehat d(\alpha)\frac{d\alpha}{2\pi},
 \qquad \lambda_\alpha=\sqrt{\alpha^2+\gamma^2-i0}.               \tag{D2}
\]
Indeed the extension is $e^{-n\lambda_\alpha}\widehat d$, with positive real root or negative imaginary root for propagating frequencies. The grazing limit is included. In the propagating regime the real output must be taken **after** the complex radiating solution. The nonlocal contribution of that solution cannot be obtained by a real Poisson rule on just one projected input.

For real $\gamma\ge0$ there is a second formula displaying the coupled radial and angular cost. On $L^2(\mathbb R,dt)$ with $t=\log\rho$ use the nonnegative operator
\[
       H_\gamma=-\partial_t^2+\gamma^2e^{2t}
\]
defined by closing its quadratic form on $C_c^\infty$. Denote $K=\sqrt{H_\gamma}$. With $d_\pm(t)=d(\pm e^t)$ compactly supported in $t$, the **entire** output in this model is
\[
 \rho\,\partial_x V=a_+(K)d_+-a_-(K)d_-,\qquad
 a_+(\tau)=\frac{\tau\cosh(3\pi\tau/4)}{\sinh(\pi\tau)},\quad
 a_-(\tau)=\frac{\tau\cosh(\pi\tau/4)}{\sinh(\pi\tau)}.           \tag{D3}
\]
For the proof, the angular equation in the strip is $\partial_\theta^2 V=H_\gamma V$. Apply the spectral theorem with multipliers $\sinh((\pi-\theta)\tau)/\sinh(\pi\tau)$ and $\sinh(\theta\tau)/\sinh(\pi\tau)$, continuous at zero. These solve the equation, take both traces and have finite strip energy for the stated data. Uniqueness follows by the zero-boundary energy identity using compact cutoffs in $t$, or by the angular Poincaré inequality and density in the zero-trace form space. Differentiating at $\pi/4$ yields (D3). The logarithmic radial form is the physical half-plane gradient and mass form under the change of coordinates. Off the vertex the corresponding decaying solution of (D2) has this same finite energy for data supported away from the vertex, by Plancherel. Near zero its smooth zero boundary condition gives $V=O(\rho)$, and away from the two supports the angular Poincaré inequality gives square integrability in the strip. Thus the two expressions agree. Common jets at the vertex can be subtracted using a compactly cut-off Taylor polynomial and treating that part directly by (D2).

Both $a_\pm$ are comparable to $(1+\tau)\exp(-c_\pm\tau)$ on the entire nonnegative spectrum with $c_+=\pi/4$, $c_-=3\pi/4$. For an arbitrary independent prescribed $d_-$, the necessary and sufficient $L^2(dt)$ inverse cost for $d_+$ is the spectral norm of $(y+a_-(K)d_-)/a_+(K)$ for target $y=\rho\,\partial_x V$. More precisely it is the norm after applying the inverse multiplier to $y+a_-(K)d_-$. These estimates are uniform in $\gamma$ because the constants refer to spectral values of the **joint** operator, not to Fourier frequency in $t$ alone. When $\gamma=0$, $K=|D_t|$ and these are the imaginary-axis coefficients in (9). For $\gamma>0$ a fixed Fourier power in $t$ is not an eigenfunction.

There is also an elementary physical-space distinction when $\gamma\rho\gg1$. For real $\gamma>0$ the Fourier multiplier $e^{-n\lambda_\alpha}$ has kernel
\[
     P_\gamma(s-s',n)=\frac{n}{4\pi}
         \int_0^\infty u^{-2}e^{-R^2/(4u)-\gamma^2u}\,du,\qquad
           R^2=(s-s')^2+n^2.
\]
This follows by Fourier transform in the Gaussian and
$\frac{n}{2\sqrt\pi}\int_0^\infty u^{-3/2}e^{-n^2/(4u)-uL^2}\,du=e^{-nL}$,
which follows by a Gaussian substitution or solving the scalar second-order ODE in $n$. On the mirror ray
\[
 \partial_xP_\gamma=\frac1{4\sqrt2\pi}\int_0^\infty
      u^{-2}\left(-1+\frac{ns'}{2u}\right)e^{-R^2/(4u)-\gamma^2u}\,du.
\]
Indeed $\partial_x R^2=-\sqrt2 s'$ on that ray. For any $0<\epsilon<1$ extract $e^{-(1-\epsilon)\gamma R}$ by the arithmetic-geometric mean inequality and integrate the remaining $e^{-\epsilon R^2/(4u)}$ explicitly. Since $n|s'|\le C R^2$ there, this bounds the kernel by $C_\epsilon R^{-2}e^{-(1-\epsilon)\gamma R}$. The least $R$ on the positive and negative rays is $\rho/\sqrt2$ and $\rho$, respectively. This estimate handles simultaneous change of distance and tangential frequency but is not asserted to be an inverse estimate.

For a true shape derivative the input is $-h q_A$ with one smooth real velocity. At an exact match $\partial_x U_A=0$ on the exterior mirror ray, hence on the outer circle by smoothness. Transversality gives $q_A=0$ there. Higher transverse order forces corresponding further vanishing of the product's jets, and its two sides always have the common signed Taylor coefficients of the same function. Projection by a fixed phase may raise the vanishing order further. No division by such a projected pressure at a zero is justified by (D3). The actual smooth-body fields are smooth to the edge from their own domains. A polar expansion in the smooth local variables of any fixed finite order has no logarithmic singularity. Curvature and coefficient derivatives enter its inhomogeneous recurrences. They are not all captured by (D3).

## 5. What the actual residual pays on a finite curved collar

Use the analytic family (C3)–(C5), still with no change of physical frequency. One can choose $100<b<101$ and a genuine open arc of the rim where $\Re q_A$ stays away from zero, taking $\eta=1$. This auxiliary choice concerns the **starting** body for the affine test. First fix the dimensionless baseline (C3). On scaling the body to unit reference size the wave number becomes $b$ and the incident field $e^{ibz}$. The scaled pressure at a chosen rim point is real analytic in $b\ge0$ and its real part at zero is positive. Here is a proof to ensure no resonance has been skipped.

On a fixed enclosing sphere of radius $R$ the outgoing DtN on harmonic degree $l$ has eigenvalue $R^{-1} z(h_l^{(1)})'(z)/h_l^{(1)}(z)$, $z=bR$. This follows by solving the separated radial ODE with the outgoing branch. For clarity the elementary formula
\[
 h_l^{(1)}(z)=(-i)^{l+1}\frac{e^{iz}}z
     \sum_{m=0}^l\frac{i^m(l+m)!}{m!(l-m)!(2z)^m}
\]
is verified from that ODE by equating descending powers, with the prescribed outgoing leading term. After factoring the top pole in the sum, the coefficient at $z^q$ is $(-i)^q/q!$ times $\prod_{p=0}^{q-1}2(l-p)/(2l-p)$. Thus the remaining polynomial converges on compact complex sets to $e^{-iz}$ with all fixed derivatives. The logarithmic derivative after multiplying by $z$ is therefore $-(l+1)+O(1)$ uniformly in a complex neighborhood of each fixed finite positive $z$, and near zero as well. The finitely many smaller orders have no positive real zero by the incoming/outgoing Wronskian. The scaled DtN is analytic as $H^{1/2}\to H^{-1/2}$, including at zero with eigenvalues $-(l+1)/R$. The truncated problem is invertible for $b>0$ by exterior uniqueness and Fredholm theory and at zero by the positive Dirichlet energy with this negative DtN. The inverse and local smooth wall pressure depend analytically, by the same cut-off argument as in (C5)'s pressure proof. At zero the harmonic total tends to one, is positive in the exterior, and has positive outward-from-material normal derivative by the boundary point lemma. The real part at the chosen point thus cannot vanish on a frequency interval. Choose such a $b$ with nonzero real part there and keep it fixed. The small tail in (C5) preserves this nonvanishing on a compact arc, so a collar of real graph coordinates about this arc has $\Re q_A\ne0$.

On this actual analytic body the pressure is locally real analytic in both wall variables. To see that no tangential direction is lost, apply the argument of §5 of [mirror-bands.md](mirror-bands.md) at the final graph using two successive local parameter rotations with independent tangents. Global analyticity of (C5) gives a positive common complex radius by compactness. The argument then gives analyticity of the pulled back trace in both parameters. The analytic Cauchy theorem at the noncharacteristic analytic wall extends $U_A$ locally across it from its zero Dirichlet data and this analytic normal derivative. The extension agrees on the fluid side by Cauchy uniqueness. Restrict to a compact subarc and a sufficiently small genuine collar.

Consequently the real function
$G(b_0,\ell)=\Re\partial_x U_A(0,u)$
of signed radial displacement and arclength is jointly analytic through the edge. For this circular analytic geometry the same argument applies to the entire edge, even where $\Re q$ vanishes, since it does not divide by $q$. Writing $\theta=\ell/r_o$ and using a fixed strip in $\theta$ and disk in $b_0$ gives for its Fourier–Taylor coefficients
\[
    |G_{m,j}|\le C e^{-c|m|}\rho_*^{-j},\qquad
    G(b_0,\ell)=\sum_{m\in\mathbb Z,\ j\ge0}G_{m,j} e^{im\ell/r_o}b_0^j.
\]
In particular after subtracting the first $L$ Taylor terms the error of the $m$th frequency is bounded by $2Ce^{-c|m|}(|b_0|/\rho_*)^L$ on the half disk. This bound is simultaneous in all three indices. It uses the one physical exterior solution, not a guessed decay law for boundary sources. It gives no globally prescribed incoming data for (D2).

A direct analytic local construction separates the cost of the real condition from the cost of radiation. On the mirror near the chosen subarc prescribe analytic Cauchy data $b_0^m$, $0$ for an even real Helmholtz solution $Z_*$, with $m$ a positive multiple of four. The analytic Cauchy theorem gives this solution on a smaller neighborhood, with evenness by uniqueness. The leading transverse Taylor term is $\Re(b_0+ix)^m$: the principal transverse operator is the flat Laplacian, and Taylor recurrence in $x$ puts curvature, tangential terms and the mass term only at higher total degree. In detail $\partial_x^{2j} Z_*|_{x=0}=(-\Delta_u-1)^j b_0^m$ and the odd terms vanish. Its restriction to $x=f=b_0+O(b_0^2)$ therefore has a nonzero term of degree $m$. Set
\[
 h=-Z_*|_{\partial A}/\Re q_A,\qquad
 V^{(1)}=Z_*-\Re U_A .
\]
Choose the real analytic Helmholtz solution $V^{(2)}$ with wall data $-h\Im q_A$ and zero normal derivative by the same Cauchy theorem. Then $V_{\rm loc}=V^{(1)}+iV^{(2)}$ satisfies the complex shape trace $-h q_A$ on both local sides of the actual wall, and $\Re\partial_x(U_A+V_{\rm loc})=0$ on an entire visible open collar segment. The velocity is real, nonzero, analytic locally, and preserves the crossing jets below order $m$. This construction pays the local analytic continuation cost on a smaller fixed collar simultaneously in both coordinates. It includes the curved lower orders, not just a separated leading symbol. At a true match the pressure zeros can prevent this particular division. No claim is made that the same prescription works then.

Extend $h$ smoothly in any manner from a smaller neighborhood to the whole wall. Its **actual outgoing** shape derivative cannot have the same projected cancellation on even that smaller visible open collar. Otherwise (10) and the pressure calculation (C10) would contradict §6 of [mirror-bands.md](mirror-bands.md). In particular all local calculations may work, including a convergent real local correction, while the additional homogeneous field with zero Dirichlet data locally, fixed by the other faces and infinity, still contributes to the measured derivative. The contradiction used the exact order-zero pressure response on the remote regular face. It did not arise from the frozen angular poles or from discarding one of the two radiating solutions.

No nonlinear exclusion for arbitrary changes of that remote face follows from this calculation.

