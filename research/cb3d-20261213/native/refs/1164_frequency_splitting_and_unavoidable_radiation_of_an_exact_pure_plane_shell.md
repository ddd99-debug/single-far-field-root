# The resonance seen by a prescribed incident plane when a matched shell is almost closed

## Statement

Use the nested original smooth bodies \(C\Subset D\), smooth closed \(\Gamma=\partial D\), connected shell \(\Omega\), fixed positive \(k_0\), geodesic openings and FF4 normalization in several-shrinking-windows-at-the-exact-shell-eigenfrequency-detect-the-original-plane.md. Set \(\lambda_0=k_0^2\) and assume \(m=\dim\ker(-\Delta_{\Omega,D}-\lambda_0)>0\). Write \(Q_{il}=q_l(x_i)\) for the samples of an orthonormal real shell basis's material-outward conormals at the distinct aperture centers, \(W_{ii}=r_i^3\), and assume full column rank. Define
\[
 M=c_*Q^TWQ,\qquad b_d=c_*Q^TWG_d,\qquad
 (\mathcal R v)(\theta)=c_*G_{-\theta}^TWQv,\qquad
 \gamma_0=\frac{k_0}{16\pi^2}.
\]
All \(G_e\) in these limiting expressions are the measured-geometry outer body's physical conormals at \(\lambda_0\). Suppose the positive eigenvalues \(\mu_j\) of \(M\) are simple, with real unit eigenvectors \(v_j\). Once full rank holds, the radii can always be chosen to have this property.

The partially open hard set \(K_\epsilon=\bar C\cup(\Gamma\setminus O_\epsilon)\) has precisely \(m\) outgoing resonances, with algebraic multiplicities, converging to \(\lambda_0\) in the spectral parameter \(\lambda=k^2\) on the branch issuing from \(k_0>0\). They are simple. There are real centers \(\tau_{\epsilon j}=\lambda_0-\epsilon^3\mu_j+o(\epsilon^3)\), specified by a real matrix equation below, for which
\[
 \lambda_{\epsilon j}^{\rm res}
 =\tau_{\epsilon j}-i\epsilon^6\beta_j+o(\epsilon^6),
 \qquad\beta_j=\gamma_0\|\mathcal Rv_j\|_{L^2(S^2)}^2>0.            \tag{1}
\]
Use the exact \(\tau_{\epsilon j}\) in the following profile, since the error in its cubic approximation need not be smaller than a linewidth. For every fixed real \(x\), locally uniformly in \(x\), the full complex single-plane discrepancy at the real frequency \(\sqrt{\tau_{\epsilon j}+\epsilon^6x}\) tends in \(C^a(S^2)\), for each fixed observation order, to
\[
       -\,(\mathcal Rv_j)(\theta)\,
           \frac{v_j^Tb_d}{x+i\beta_j}.                              \tag{2}
\]
Here discrepancy means \(F_{K_\epsilon}-F_D\) at the same frequency and the same fixed incident direction \(d\) with unit coefficient. A mode with \(v_j^Tb_d=0\) is absent at this observation scale for that plane.

If the *original* \(C,D\) have identical far fields at the specified \((k_0,d)\), their common shell field has nonzero coefficient vector \(a_*\), \(G_d=Qa_*\). The partially open set then gives exactly the same physical column at \(k_0\) for every \(\epsilon\). At least one of the \(m\) real-frequency profiles (2) is nonzero for this very same incidence. Positive-volume connected smooth original bodies with connected complete walls and own exteriors can be chosen with discrepancy \(O(\epsilon^4)\) at \(k_0\) in the matching case and with the identical order-one limits (2). The pole statement (1) concerns the specified auxiliary hard screens. These frequency variations are a predicted consequence of a hypothetical equality at one prescribed experiment.

## Proof

For \(\lambda\) in a fixed complex disk about \(\lambda_0\), use the holomorphic square root positive at \(\lambda_0\). Take the disk sufficiently small that the exterior outgoing Dirichlet solution for \(D\) has no pole there and that the shell Dirichlet problem has no other eigenvalue. Smooth-boundary layer formulations, or continuation of the exterior Poisson problem, give the exterior Dirichlet-to-Neumann operator \(N^+(\lambda)\) holomorphic there. The shell Dirichlet-to-Neumann map has pole
\[
 \frac{\mathcal Q\mathcal Q^*}{\lambda-\lambda_0},
 \qquad \mathcal Qv=\textstyle\sum_l v_lq_l,\qquad
 (\mathcal Q^*w)_l=\int_\Gamma q_lw ,
\]
since Green's formula against \(\phi_l\) gives exactly \((\lambda-\lambda_0)(u,\phi_l)=\int q_lw\). Let \(L(\lambda)\) be the holomorphic regular part of the shell map minus \(N^+(\lambda)\). Restricted to \(X_\epsilon\), the trace space of the windows, it has inverse \(S_\epsilon(\lambda)\) in the weak form convention of the companion proof. Indeed its positive principal symbol \(2|\xi|_\Gamma\) is independent of \(\lambda\); differences in a compact subdisk are operators of order at most zero with uniform bounds. The \(H^{1/2}\) coercivity on small supports in that proof is therefore uniform also for complex \(\lambda\). Analytic inversion on this fixed trace space for each \(\epsilon\) gives holomorphy. Write \(\mathcal P(\lambda)\) for the map sending a Dirichlet trace to its outgoing exterior FF4. Its kernel on the boundary is the physical conormal \(g_{-\theta}(\lambda)\). Put
\[
 M_\epsilon(\lambda)=\mathcal Q^* S_\epsilon(\lambda)\mathcal Q,\quad
 R_\epsilon(\lambda)=\mathcal P(\lambda)S_\epsilon(\lambda)\mathcal Q,\quad
 b_\epsilon(\lambda,d)=\mathcal Q^*S_\epsilon(\lambda)g_d(\lambda).
\]
Pairing against functions of \(X_\epsilon\) in these expressions is implicit.

The supported estimates for the inverse give \(O(\epsilon^3)\) bounds for all three operators or vectors on a smaller complex disk, including any fixed finite observation norm for \(R_\epsilon\). Their first derivatives are \(O(\epsilon^3)\) on a still smaller disk by Cauchy estimates. At \(\lambda_0\) the local disk limit in the companion proof gives
\[
 \epsilon^{-3}M_\epsilon\to M,\quad
 \epsilon^{-3}R_\epsilon\to\mathcal R,\quad
 \epsilon^{-3}b_\epsilon\to b_d .
\]
The same limits hold along \(\lambda\to\lambda_0\) by the derivative bounds. The bounds also hold for \(\mathcal P S_\epsilon g_d\). All constants for real incidences \(d\) are uniform by smooth dependence on sphere directions.

A physical or continued forced solution has interface trace \(w\) and shell coefficient vector \(a\). Across the openings the exact equations are
\[
 w=S_\epsilon(\lambda)(g_d-\mathcal Qa),\qquad
 T_\epsilon(\lambda)a=b_\epsilon(\lambda,d),\qquad
 T_\epsilon(\lambda)=(\lambda-\lambda_0)I+M_\epsilon(\lambda).       \tag{3}
\]
For \(\lambda\ne\lambda_0\), \(a=(\mathcal Q^*w)/(\lambda-\lambda_0)\) is precisely the projection coefficient of the shell solution. Removing that pole leaves a holomorphic shell solution operator, and (3) at \(\lambda_0\) gives the compatibility and filled eigenspace coefficients used in the companion proof. The output discrepancy is exactly \(\mathcal P S_\epsilon g_d - R_\epsilon a\).

This elimination identifies resonances. For zero exterior forcing, any nonzero element of the kernel of \(T_\epsilon(\lambda)\) gives a nontrivial homogeneous outgoing solution through \(w=-S_\epsilon\mathcal Qa\) and the regular shell lift plus its mode part. If \(w=0\), \(\mathcal Qa\) vanishes on the openings, which is impossible for nonzero \(a\) by full sampled rank. Conversely every homogeneous solution near \(\lambda_0\) satisfies these equations, and a zero coefficient and zero trace leave zero fields by the regular lifts. The same block elimination of the boundary system with general forcing uses only invertible holomorphic blocks after adjoining the finite eigenspace variables. Equivalently, away from \(\lambda_0\) the physical continuation is a holomorphic expression in \(T_\epsilon^{-1}\); at a simple determinant zero the resulting homogeneous solution couples to an exterior datum, because the \(m\) angular outputs \(R_\epsilon a\) are linearly independent for small \(\epsilon\) near \(\lambda_0\), and the vectors \(b_\epsilon(\lambda,d)\) span \(\mathbb C^m\) as \(d\) varies there. The latter assertions follow from the scaled limits and the independent wall point Poisson patterns of the companion proof, or from reciprocity \(b_\epsilon(\lambda,d)^Tv=(R_\epsilon(\lambda)v)(-d)\). Indeed all the boundary maps are symmetric for the complex bilinear pairing, by Green's identity and outgoing-outgoing flux cancellation. The derivative hypotheses do not require equality of the two original bodies' data. On a small fixed circle about \(\lambda_0\), \(\det T_\epsilon(\lambda)\) tends uniformly to \((\lambda-\lambda_0)^m\). It consequently has \(m\) zeros counted with multiplicity in that disk.

On a real interval, the regular shell map is selfadjoint. The exact outgoing flux in FF4 units for an exterior trace \(w\) is
\(\Im\int_\Gamma\bar w N^+ w=(\sqrt\lambda/(16\pi^2))\|\mathcal P(\lambda)w\|_2^2\).
Testing \(Lw=\mathcal Qa\) on the openings with \(w=S_\epsilon\mathcal Qa\) and taking conjugates gives the positive matrix identity
\[
 \frac{M_\epsilon-M_\epsilon^*}{2i}
      =\frac{\sqrt\lambda}{16\pi^2}\,R_\epsilon^*R_\epsilon .          \tag{4}
\]
The pairing in (3) is symmetric, so \(M_\epsilon\) is complex symmetric and both its Hermitian real and imaginary parts are real symmetric matrices on the real axis. The imaginary matrix in (4) is \(O(\epsilon^6)\). Its scaled limit on real \(\lambda\to\lambda_0\) is \(\gamma_0\mathcal R^*\mathcal R\). The map \(\mathcal R\) is injective since \(Q\) has full column rank and the point patterns are independent. In particular every \(\beta_j\) in (1) is strictly positive.

Let \(\alpha_{\epsilon j}(\lambda)\) be the ordered eigenvalues of the Hermitian real part of \(M_\epsilon(\lambda)\) on real \(|\lambda-\lambda_0|\le C\epsilon^3\), labeled by their distinct limits after division by \(\epsilon^3\). On this interval they are simple, separated by \(c\epsilon^3\), equal to \(\epsilon^3\mu_j+o(\epsilon^3)\) uniformly, and their Lipschitz constants are \(O(\epsilon^3)\) by the derivative bound and the Hermitian min-max principle. For sufficiently large fixed \(C\), the equation \(\lambda-\lambda_0+\alpha_{\epsilon j}(\lambda)=0\) has one real root \(\tau_{\epsilon j}\) in the interval by contraction. The normalized real eigenvector \(v_{\epsilon j}\) there converges, after signing, to \(v_j\). Distinct eigenvalues of \(M\) can be achieved by positive choices of the widths for every full-rank \(Q\): select \(m\) independent rows and weight their rank-one quadratic forms successively, each new weight sufficiently small to give one positive eigenvalue on the previous kernel while preserving simplicity and separation of earlier nonzero eigenvalues. Add any remaining rows with sufficiently small positive weights. The cube roots give the radii.

Fix \(j\). In the orthogonal splitting by \(v_{\epsilon j}\) and its perpendicular space the Hermitian matrix \((\tau_{\epsilon j}-\lambda_0)I+\Re_{\rm Herm}M_\epsilon(\tau_{\epsilon j})\) is zero in the first block and has inverse norm \(O(\epsilon^{-3})\) on the complement (omit a zero-dimensional complement). At \(\lambda=\tau_{\epsilon j}+\epsilon^6 z\), \(z\) in a compact complex set, the added terms in \(T_\epsilon\) are
\[
 i\Im_{\rm Herm}M_\epsilon(\tau_{\epsilon j})+\epsilon^6 z I+
 O(\epsilon^9|z|).
\]
The perpendicular block stays invertible and both off-diagonal blocks are \(O(\epsilon^6)\); their product through that inverse is \(O(\epsilon^9)\). The scalar Schur complement divided by \(\epsilon^6\) thus converges locally uniformly to \(z+i\beta_j\) by (4). Rouché's theorem on a small circle about \(-i\beta_j\) gives one simple zero satisfying (1). These \(m\) zeros are separated by order \(\epsilon^3\), and exhaust the fixed disk count. The coupling in (3) excludes removable zeros of the physical scattering operator. In particular the poles described here are outgoing resonances of the actual partially open screen problem, not complex eigenvalues assigned to a model matrix alone.

For real \(z=x\), the scalar complement stays away from zero after normalization on any compact set. In solving (3), the right side on \(v_{\epsilon j}\), after removing the other block, is \(\epsilon^3(v_j^Tb_d+o(1))\): the elimination correction is \(O(\epsilon^6)\). The perpendicular part of \(a\) is \(O(1)\), since its directly forced part is bounded and its coupling to an \(O(\epsilon^{-3})\) scalar through \(O(\epsilon^6)\) is bounded as well. Hence \(\epsilon^3a\to v_j(v_j^Tb_d)/(x+i\beta_j)\). The discrepancy formula above gives (2). The factor \(v_j^Tb_d\) is the value \((\mathcal Rv_j)(-d)\) at the reversed incident direction. In the exact original matching case \(a_*\ne0\) by continuation and the incident wave at infinity. Since \(b_d=Ma_*\) and \(M\) is invertible, at least one factor is nonzero. For fixed \(\epsilon\), the connected-fluid, hard-space approximation by smooth original solids established in the companion proof is uniform over any real compact positive frequency interval by the same sequential variational argument with varying frequency and incidence, using uniqueness at every limiting real frequency. Choose a fixed real interval about \(k_0\); approximants with sup error at most \(\epsilon^4\) there transfer both measured assertions to genuine solids. No pole convergence for these smoothings is needed.

Small-hole resonances and the splitting of a multiple eigenvalue are classical topics; for the Dirichlet resonator see R. R. Gadyl'shin, https://www.mathnet.ru/eng/rm806. Here the interior is the specified original comparison shell at its prescribed eigenfrequency. The sampled conormal matrix, the exactly transparent original column on every incomplete outer wall in the matching case, and the forced response of that same incident plane enter equations (1)–(4).

