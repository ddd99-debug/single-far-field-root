# NFE32-07. The missing phase equation in the transverse optimization

We describe precisely the local Helmholtz condition absent in NFE32-06. This also distinguishes the curl equation for an actual solution from the different curl condition for a saturating test.

On an open simply connected chart $\rho>0$ prescribe smooth variables as in NFE32-03:
\[
 \mathcal R=J_0\nabla H,\quad
 |\mathcal R|^2+S^2=E^2,\quad
 \Delta H=2k S-E/\rho,\quad
 E>0,\quad M=|\mathcal R|>0.
\]
Define $n=\mathcal R/E,\ \sigma=S/E,\ \delta=(2k\rho)^{-1}$. Then the data come from an actual local axial Helmholtz field $u$ through $Y=u_\rho,\ v=u_z-iku$, if and only if
\[
 \operatorname{curl}\left[
  \frac{1-\delta\sigma}{1-\sigma^2}n
       +\frac{J_0}{2k}\nabla\operatorname{artanh}\sigma\right]=0.        \tag{1}
\]
The field is determined up to $u\mapsto e^{i\beta}u+C e^{ikz}$ with $\beta$ real and $C$ complex. No claim about continuation across singularities or about the physical incident coefficient follows from this statement.

## Proof

Necessity was used in NFE32-04. Conversely take $\nabla\varphi$ to be $2k$ times the bracket of (1) and choose $\theta=\arg(\mathcal R_z-i\mathcal R_\rho)$ on the chart. Set
\[
 F=\sqrt{E-S}\,e^{i(\varphi+\theta)/2},\qquad
 G=\sqrt{E+S}\,e^{i(\varphi-\theta)/2}.
\]
For $D_0=\partial_\rho-i\partial_z$ one has $F\bar G=H_\rho+iH_z$, so the prescribed Laplacian gives
\[
 D_0\log(F\bar G)=\frac{2k S-E/\rho}{F\bar G}.
\]
As $\log(F/\bar G)=-\operatorname{artanh}\sigma+i\varphi$ locally, the gradient relation gives
$D_0\log(F/\bar G)=(2kE-S/\rho)/(F\bar G)$.
Adding and subtracting yields
$D_0 F=(k-1/(2\rho))G$ and $\bar D_0 G=-(k+1/(2\rho))F$.
Hence $Y=(F+G)/(2\sqrt\rho)$ and $v=(F-G)/(2i\sqrt\rho)$ satisfy
\[
 v_\rho=Y_z-ikY,\qquad v_z=-Y_\rho-Y/\rho-ikv .
\]
The first equation gives the primitive $d(e^{-ikz}u)=e^{-ikz}(Y\,d\rho+v\,dz)$. The second gives the full three-dimensional axial equation. All data are then recovered, and changing the primitive or the phase constants gives exactly the stated ambiguity. In particular the prescribed $E,\mathcal R,S$ on such a chart are real analytic.

## The precise failure on the interpolating collar

For the model in NFE32-06 choose the inner seam $t_1$ so near the outer wall that $M>0$ on the whole seam. This is possible since the real shell has nonzero normal pressure everywhere by the Hopf lemma. The true forms $dH_1,dH_0$ on the collar cannot coincide on any open patch. If they did, analyticity would give identical forms throughout that collar. Since $\delta<1$, the reconstruction of $E,S$ from $\mathcal R,\Delta H$ there is unique. The local converse just proved forces the true continued field to be a constant phase multiple of the exterior total plus a constant multiple of $p$ near a regular wall arc. The latter constant must vanish by the two zero traces, so a constant rotation of the exterior total would be real there and hence throughout the exterior. This contradicts the genuine plane incident field with a decaying remainder.

If (1) held on a full neighborhood of even one point of the inner seam, the interpolated $dH$ there would be analytic and equal to $dH_1$ by continuation from the inner side. Thus $(\chi-1)h$ would be constant, necessarily zero, throughout that neighborhood. Its vanishing on the transition side would force $h=0$ on an open patch. This contradicts the preceding paragraph. This locates a specific missing physical equation despite the strict forward tests and equality of all the absolute costs.

## Local scalar variation

The phase equation has a useful variational form. Write $\lambda=-\operatorname{artanh}\sigma$,
$g=\cosh\lambda+\delta\sinh\lambda$ and consider compactly supported variations of
\[
       \mathcal A(H,\lambda)=\int
          \left[M g+\lambda\,\Delta H/(2k)\right]d\rho dz .
\]
Variation in $\lambda$ gives the required Laplacian relation, while variation in $H$ gives
$\operatorname{div}(g\nabla H/M)-\Delta\lambda/(2k)=0$, exactly (1). In the region $\delta<1,\ M>0$ this eliminates $\lambda$ uniquely by minimization at each point because $g>0$ and $g_\lambda$ ranges through the real line. With $m=\nabla H/M$, the second variation of the eliminated integrand in an $H$ variation $h$ is
\[
 \frac gM\left|(I-m\otimes m)\nabla h\right|^2
 -\frac{\big[g_\lambda\,m\cdot\nabla h+\Delta h/(2k)\big]^2}{M g}.
\]
This follows by taking the Schur complement of the $\lambda$ second derivative $M g$. It gives a fourth-order elliptic local equation with a sign opposite in the highest derivative and the transverse first-derivative term. No sign theorem for the integrated form, comparison across $M=0$, or extension to the full axis and periods is inferred here. In particular (1) is not the condition for vanishing absolute cost in NFE32-04.
