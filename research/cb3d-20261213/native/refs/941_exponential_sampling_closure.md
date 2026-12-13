# A growth threshold that turns finite sampling into complete physical Dirichlet walls

## Statement

Fix \(k>0\), a unit direction \(d\), the incident plane \(p=e^{ikd\cdot x}\), and a finite \(\lambda\in\mathbb R\). The pure experiment has \(\lambda=0\). Let \(C_n\Subset D_n\) be smooth sound-soft solids with connected material, wall and exterior. Assume that their boundaries converge in fixed \(C^{2,\alpha}\) charts to two such solids \(C\Subset D\), with a positive nesting distance. Suppose a compact set \(K\) stays strictly inside \(C_n\) and at a fixed positive distance from both walls. Let \(\mu_n\) be arbitrary complex distributions supported in \(K\), of a fixed maximal order \(j\). On a fixed compact neighborhood of \(K\) write \(M_n=1+\|\mu_n\|_{(C^j)^*}\). Define
\[
 s_n=\Phi^+*\mu_n,\qquad F_n(\theta)=\langle\mu_n,e^{-ik\theta\cdot y}\rangle,
 \qquad V_n=p+\lambda HF_n+s_n,\qquad
 Hh(x)=\int_{S^2}e^{ik\theta\cdot x}h(\theta)\,d\theta .
\]
Thus \(F_n\) is precisely the FF4 of the outgoing \(s_n\). No bound on the angular \(F_n\) is assumed.

Parameterize each wall by a real analytic torus map \(Y_n^C,Y_n^D\), periodic of period \(2\pi\) in each of two real variables. Assume the real area Jacobians are uniformly bounded above and the maps extend to a uniform product strip \(|\Im z_\ell|\le\sigma\), \(\sigma>0\). Assume the complex images are uniformly bounded there and
\[
 \Re\big((Y_n^X(z)-y)\cdot(Y_n^X(z)-y)\big)\ge a_0>0
    \quad(X=C,D)
                                                                    \tag{1}
\]
on a compact neighborhood of \(K\). It suffices to start from holomorphy and boundedness in a common open strip and positive real clearance; taking a smaller closed strip yields (1) by Cauchy estimates. In the axial case it is enough to use one \(2\pi\)-periodic meridian parameter when both walls and the field \(V_n\) are invariant under the same rotations. The real area element after azimuthal integration must again be uniformly bounded above, as it is for bounded regular meridian graphs away from the axis.

Let \(N_n\to\infty\) and sample each parameter at \(2\pi l/N_n\), using their Cartesian product in the two-parameter case. Let \(\delta_n\) be the larger of the two root-mean-square complex sample residuals of \(V_n\). Let \(F_X(\lambda,d)=(I-\lambda T_X)^{-1}T_X\delta_d\) denote the unique physical self-consistent far field of the obstacle \(X\). Then for all sufficiently large \(n\),
\[
 \max_{X=C_n,D_n}\|F_n-F_X(\lambda,d)\|_{L^2(S^2)}
 \ \le\ C\,[\delta_n+M_n e^{-\sigma N_n/2}].                     \tag{2}
\]
The constant may depend on the fixed geometry bounds, \(j,\sigma,k,\lambda\), and the compact neighborhood. It is independent of the sources and \(N_n\).

In particular, if \(\delta_n\to0\) and \(\limsup N_n^{-1}\log M_n<\sigma/2\), then the two limiting original obstacles have exactly the same physical column under feedback \(\lambda\). At zero gain this would be a genuine counterexample for the original single plane. Subexponential growth of the physical source distributions always suffices in these hypotheses. If the limiting physical columns actually differ, every such sequence with \(\delta_n\to0\) satisfies \(M_n\ge c_0 e^{\sigma N_n/2}\) for all large \(n\). Equation (2) also tests a prescribed limiting angular pattern against either single obstacle separately.


## Proof

## Complex continuation and Fourier aliasing

The principal square root in the outgoing kernel is holomorphic at the squared distances in (1). Its source derivatives up to order \(j\) are uniformly bounded on this compact range away from zero. The regular term also has the explicit kernel
\[
       HF_n(x)=4\pi\langle\mu_n(y),j_0(k\sqrt{(x-y)\cdot(x-y)})\rangle ,
       \qquad j_0(t)=\sin(t)/t .
\]
It is entire in the squared distance, with uniformly bounded source derivatives on these compact parameter images. These formulas, including complex continuation of the plane, give \(\|V_n\circ Y_n^X\|_{L^\infty(\text{strip})}\le C M_n\). A cutoff equal to one near \(K\) can be used in the distribution pairings.

For a \(p\)-variable periodic trace \(r\), \(p=1\) or \(2\), bounded by \(B\) on this strip, shift each Fourier contour separately. Then \(|\widehat r(m)|\le B e^{-\sigma\sum_\ell|m_\ell|}\) for \(m\in\mathbb Z^p\). Take \(I_N=\{-\lfloor N/2\rfloor,\ldots,-\lfloor N/2\rfloor+N-1\}\). The total \(\ell^1\) norm of all coefficients outside \(I_N^p\) is at most \(C_{\sigma,p}B e^{-\sigma N/2}\); sum the geometric series and use a union over the axes. The normalized discrete Fourier coefficient in each class \(m\in I_N^p\) is the sum of all coefficients congruent to \(m\) modulo \(N\) coordinatewise. Therefore the \(\ell^2\) norm of the low coefficients differs from at most the discrete root-mean-square norm by the total high \(\ell^1\) norm. Ordinary and discrete Parseval give
\[
    \|r\|_{L^2(\mathbb T^p,dz/(2\pi)^p)}
       \le (N^{-p}\!\sum_{\rm grid}|r|^2)^{1/2}
                +2C_{\sigma,p}B e^{-\sigma N/2}.                   \tag{3}
\]
At exactly zero samples, the sum of the absolute values of the low coefficients is also bounded by the high \(\ell^1\) norm, giving the same exponential estimate in \(L^\infty\). Applying (3) and the upper bound on the real area Jacobian controls \(\|V_n\|_{L^2(\partial X)}\) for each actual sampling wall.

## From the whole trace to the true scattering experiment

Let \(P_X(r)\) be the far field of the outgoing exterior Dirichlet solution with smooth boundary value \(r\). Green's identity, or mixed reciprocity, pairs \(r\) with the physical conormal on \(\partial X\) for incidence in direction \(-\theta\) to give \(P_X(r)(\theta)\), up to the fixed choice of normal sign. Hence
\[
               \|P_X(r)\|_{L^2(S^2)}\le C\|r\|_{L^2(\partial X)}.   \tag{4}
\]
The conormals in this formula use all auxiliary directions only to bound the true direct map. They are uniformly bounded in \(L^2(\partial X)\) over \(\theta\) and the two converging shape sequences. For example pull back the fixed-frequency exterior Dirichlet problem to a fixed annular housing with the exact outer radiation operator. Invertibility persists in the converging smooth charts, and boundary estimates for smooth plane traces give uniform \(H^2\) bounds up to the inner wall, hence uniform \(L^2\) conormal bounds. This also gives continuity of \(T_X\) in operator norm and of \(T_X\delta_d\) under this convergence. Testing (4) only on the present smooth traces suffices.

Outside \(X\) subtract from \(V_n\) the actual total of \(X\) illuminated by \(p+\lambda HF_n\). The difference is outgoing and has boundary data \(V_n|_{\partial X}\). Its exact far field is
\[
       P_X(V_n|_{\partial X})=(I-\lambda T_X)F_n-T_X\delta_d.      \tag{5}
\]
The inverse in (2) has a universal real-gain bound. In the FF4 convention, \(S_X=I+icT_X\) is unitary, \(c=k/(8\pi^2)\), and
\[
 I-\lambda T_X=(1-i\lambda/c)I+(i\lambda/c)S_X .
\]
The scalar multiple of \(S_X\) on factoring out \(1-i\lambda/c\) has norm strictly less than one. The Neumann series gives
\[
 \|(I-\lambda T_X)^{-1}\|
       \le\big(\sqrt{1+(\lambda/c)^2}-|\lambda|/c\big)^{-1}.
\]
The convention and direct resolvent formula are recorded in [the fixed-pair feedback proof](./audit-20261202-real-selfconsistent-feedback-fixed-pair-and-fixed-pattern.md). Equations (3)–(5) prove (2). Shape continuity of the direct solutions gives \(F_{C_n}(\lambda,d)\to F_C(\lambda,d)\) and \(F_{D_n}(\lambda,d)\to F_D(\lambda,d)\). Taking the difference proves the exact-limit and the exponential lower-bound assertions. The limiting common field is a genuine physical scattering solution by the two forward problems and Rellich, irrespective of convergence of the source distributions inside \(K\).

## Application to signed real-source latitude controls

In [the finite real-source construction](./audit-20261203-axial-real-sources-two-quadrature-walls-and-finite-latitudes.md), real sources have support in one fixed inner torus, the gains and amplitudes are fixed, and \(h_n\to h_0\) in \(C^\infty(S^2)\). The two real-quadrature walls have uniformly analytic meridian charts. To see this last assertion, write the meridian as \(x=(R+r\cos\chi,0,r\sin\chi)\). The entire functions \(Hh_n\) and their derivatives converge locally uniformly on compact complex \((r,\chi)\)-sets by \(L^2\) angular convergence and the entire plane kernel. The limiting quadrature has nonzero radial derivative along its compact analytic graph. The complex implicit function theorem and a finite cover give a common smaller strip on which the perturbed simple graphs exist, are uniformly bounded, and agree on overlaps by uniqueness. Reducing the strip preserves the fixed positive clearance from the sources in the sense of (1). At each prescribed base latitude both the new and the old real graph have the same simple radial root. An equispaced mesh in the base variable is therefore an equispaced mesh in the new graph parameter.

At the selected latitude of the base construction the actual candidate field \(p+\lambda HF_0+s_0\) has a unit imaginary mismatch on one fixed wall \(X_0\), with \(F_0=iM h_0\). Thus \(F_0\ne F_{X_0}(\lambda,d)\): otherwise the unique outgoing field from the true direct problem under the same incidence would be \(s_0\) in the connected exterior of \(X_0\), contradicting the continuous boundary value. For meshes tending to the continuum with the signed-source patterns converging to this \(F_0\), (2) gives a definite exponential lower bound \(M_n\ge c_0 e^{\sigma N_n/2}\) even when it is only this single wall that is sampled. This is a lower bound for the actual physical source dual norm for every fixed order \(j\). It identifies the quantitative condition that the previous finite fits fail. A source sequence meeting the sufficient growth condition for a distinct limiting pair has not been constructed.
