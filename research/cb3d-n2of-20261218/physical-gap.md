# Where the ordered test stops

Author's diagnostic record. The independent verdicts on the other files do not certify this page. Exploration stopped at 10:21:55 UTC on 18 December 2026. The final two attempts use the same real pair of walls, the same complex field and the same outgoing two-column Gram matrix.

## Before the last comparison

Take the frozen reduction at the first possible double resonance. The ordered tests do not supply a proof that each possible shell violates one of them. The first low-order attempt used the two real projections with zeros of their normal derivatives at two selected wall points. In the notation of P4 the first coefficient is $3b-4b^3$, with opposite limiting signs at the poles. Neither the strictly ordered wall phases nor the prescribed values of the two projections at those points give the sign of the integrated determinant with the other terms retained. The two mixed functionals use angular phase derivatives, which are absent from intensity moments. The exact crossing examples have additional structure that fixes the determinant or breaks the kernel inclusion. No reduction of a fixed arbitrary candidate to those examples has been proved.

At rank one, write the entire real projection as $v=a\cos kz+b\sin kz+\mathcal J h$ with the notation of the optical manuscript. The two ordered mixed entries force h to be proportional to the far transform of the other shell mode. This step compares **the same shell**, even if the trial amplitude already has the right endpoint atoms and exact optical equality. A general reason why this proportionality must fail is missing. If it holds, the remaining diagonal and companion-field equations still have to be used. The index count cannot simply debit every material eigenfunction of B at this level: the extra ones need not vanish on the interior interface. A zero of a pressure projection at a pole is not a failure of regularity of the full complex pressure.

For either rank, arbitrary finite codimension at a hypothetical match addresses nearby deformations. It gives no nonzero value of an obstruction at the base point. The actual shape of B cannot be kept while freely changing A and assuming a family of matches.

## Exact zero traces and the sign comparison

Use full three-dimensional volume $dV=2\pi\rho\,d\rho\,dz$ on axial integrands. For order zero, start with $Tu,ETu$ as outgoing scalar waves with amplitudes $wf,i\mu wf$. The same calculation below uses no centrifugal term for this pair. To exploit the additional negative term take the order-one waves from the real operators $Y=\partial_1/k$, $Z=z\partial_1-x_1\partial_z$ in the question. Remove their common $\cos\varphi$ and put
\[
 V=(u_\rho/k,\ (z\partial_\rho-\rho\partial_z)Tu).
\]
The two waves $e^{i\varphi}V_j$ are obtained by also using the corresponding second transverse direction. They are genuinely outgoing because $Yp=Tp=0$. For a complex column x, $v=Vx$ satisfies
\[
 v_{\rho\rho}+\rho^{-1}v_\rho+v_{zz}+(k^2-\rho^{-2})v=0,\qquad v=O(\rho)
\]
with regular order-one parity. Write $j_v=\Im(\bar v\nabla v)$ for the meridian current extended axially. Its full three-dimensional divergence vanishes. With material normals the total current on either wall is $x^*Gx$, where
\[
 G=2\pi k\int_{-1}^{1}w\,r^*r\,d\mu,\qquad
 r=(if,-(wf)').
\]
Here no $1/(4\pi)$ is included in G. The formula follows by transfer to a remote sphere. This G is positive definite: proportionality would require $(wf)'=\gamma f$ and hence $wf$ a constant times $((1+\mu)/(1-\mu))^{\gamma/2}$ in the open interval by the first-order equation. That nonzero expression cannot vanish at both endpoints. The scattered f is nonzero as a function. The order-zero pair also gives a positive definite current matrix using $r=(wf,i\mu wf)$ with no extra w.

Take any real axial Lipschitz s with boundary values zero on A and one on B. Set $\chi=e^{-2\pi i s}-1$. The axial functions $\chi v$ belong to $H^1_0(\Omega)$: the traces vanish, and removing the azimuthal factor is permitted in this energy space since $v=O(\rho)$ with bounded first derivatives near the axis. This does not make v an order-zero Helmholtz solution. Put
\[
 E_s=\int_\Omega |\nabla s|^2V^*V\,dV,\qquad
 D_s=\int_\Omega \rho^{-2}\sin^2(\pi s)V^*V\,dV .
\]
Testing the meridian equation against $|\chi|^2\bar v$, taking real parts and expanding the gradient of $\chi v$ gives
\[
 \begin{split}
 Q(\chi v)&=\int_\Omega\big(|\nabla\chi|^2|v|^2
 +2\Im(\bar\chi\nabla\chi)\cdot j_v-\rho^{-2}|\chi v|^2\big)\,dV\\
 &=4\pi\,x^*(\pi E_s-G-D_s/\pi)x .
 \end{split}
\]
The omitted axial tube has vanishing boundary term by the stated parity. In the middle term $\Im(\bar\chi\nabla\chi)=-2\pi\nabla(s-\sin(2\pi s)/(2\pi))$, whose primitive before the factor has the two indicated wall values. The sign is that of the outgoing current at B. For order zero set $D_s=0$.

If for some s one could prove
\[
                     G+D_s/\pi-\pi E_s\succ0,                         \tag{Q}
\]
the image of the columns would be an injective negative complex plane of axial Dirichlet test functions. Complexification of a real self-adjoint form with exactly one lower axial eigenvalue has negative index one over the complex numbers as well. Equivalently a nonzero combination could be chosen perpendicular to its simple ground state. Thus (Q) would be a contradiction. The current calculation itself with G replaced by the actual wall bracket holds for any two shell solutions of that order. Once the complete Gram identity has been imposed, the negative-index estimate alone cannot force (Q).

## The two returns

1. Write $\delta=\mathrm{dist}(\partial A,\partial B)>0$ and choose $s_0=\min(1,\mathrm{dist}(\cdot,\bar A)/\delta)$. Then $E_{s_0}\preceq\delta^{-2}\int_\Omega V^*V$. The angular matrix is strictly positive but there is no comparison of the size needed for (Q) with this full shell cost. The pressure ordering has not supplied such a bound. This use of the distance is valid also at folds.
2. Keep the same two fields and replace V by $VG^{-1/2}$, so the flux matrix becomes the identity. Denote the corresponding cost matrices by hats. Reparametrize $s=\sigma(s_0)$ with $\sigma(0)=0,\sigma(1)=1$. By coarea
\[
 \mathrm{tr}\,\widehat E_s=\int_0^1 a(t)\sigma'(t)^2\,dt,\qquad
 a(t)=\int_{\{s_0=t\}}|\nabla s_0|\,\|VG^{-1/2}\|^2\,dS .
\]
For $\epsilon>0$ take $\sigma'(t)=(a(t)+\epsilon)^{-1}/\int_0^1(a+\epsilon)^{-1}$. This Lipschitz choice gives $\mathrm{tr}\,\widehat E_s\le1/\int_0^1(a+\epsilon)^{-1}$. Even retaining the centrifugal term, the sufficient bound
\[
 \frac{\pi}{\int_0^1(a+\epsilon)^{-1}}
  <1+\frac1\pi\lambda_{\min}(\widehat D_s)
\]
has no proof for the hypothesized physical fields. Optimization on the same data returned to (Q) with no independent estimate. The stopping rule was applied here. No sufficiency theorem of the optional reverse section is invoked.

The first unproved assertion for this last route is the existence of a separator s with (Q) for every as-yet surviving physical doublet. It is only one possible contradiction. Neither its failure as an estimate nor the absence of a candidate passing every ordered test establishes either answer to N₂.
