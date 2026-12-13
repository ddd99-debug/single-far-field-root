# Two full phase turns for one returned plane between fixed nested sound-soft solids

## Statement

Let \(k>0\), \(d\in S^2\), and let \(A,B\) be original CB solids with \(\bar A\subset B\). Each has connected material, full smooth connected wall and connected own exterior. Put \(W=B\setminus\bar A\), \(H=L^2(S^2,d\sigma)\), \(V=L^2(W)\), and \(c=k/(8\pi^2)\). Use the plane \(e^{ikd\cdot x}\) and the outgoing coefficient \(F/(4\pi)\). Fill \(W\) by the real comparison potential \(t{\bf1}_W\) in the own exterior of \(A\), \(0\le t<\infty\). Let \(U_t(\cdot;\omega)\) be its physical total and \(S_t=I+ic\,\mathcal F_t\) its angular scattering operator. Define
\[
 b=c\int_0^\infty\int_{S^2}\int_W |U_t(x;\omega)|^2\,dx\,d\sigma(\omega)\,dt,
 \qquad \mathcal F_0=\mathcal F_A,\quad \mathcal F_\infty=\mathcal F_B .
\]
This \(b\) is the positive decrease of a continuous argument of \(\det S_t\).

If the original complete complex far fields at \(k,d\) agree, then
\[
                   b\ \ge\ 4\pi+c\|\mathcal F_B-\mathcal F_A\|_1\ >\ 4\pi.       \tag{1}
\]
The norm is the trace norm on ordinary angular \(L^2\). Both obstacles and the prescribed plane in the premise are fixed. More generally replace \(4\pi\) by \(2\pi r\) if the endpoints agree on \(r\) linearly independent angular distributions that are finite sums of point masses and smooth densities. All-angle operators in the right side are constructed from the two proposed obstacles. A single angle contributes two independent returns even when the antipodal plane is not known to have matching far field.

## Proof

We first record the physical input, then prove the count without applying \(L^2\) eigenvalue multiplicity to a point mass. Inner products are linear in their second argument. The estimates for the soft filling and its hard limit are also given in the attached full filling proof.

**Factorization in the fixed incoming coordinates.** Set
\[
 B_t h=\sqrt c\int_{S^2}U_t(\cdot;\omega)h(\omega)\,d\sigma(\omega),
 \qquad E_t=S_t B_t^*:V\longrightarrow H .
\]
At finite \(t\), \(S_t\) is unitary. Green's formula and time reversal yield
\[
 \partial_t F_t(\theta;\omega)=-\int_W U_t(x;\omega)U_t(x;-\theta)\,dx,\qquad
 B_tS_t^*\delta_\theta=\sqrt c\,\overline{U_t(\cdot;-\theta)}.
\]
For the second formula use \(F_t(\theta;\omega)=F_t(-\omega;-\theta)\) in the expansion of the conjugate total for incoming direction \(-\theta\). Combining the two identities first on smooth incidences gives
\[
 \dot S_t=-iE_t B_t,\qquad i S_t^*\dot S_t=B_t^*B_t,\qquad
 C(t)=E_tE_t^*=i\dot S_t S_t^* .                                              \tag{2}
\]
All formulas for a point mass follow by taking the indicated smooth angular kernels. Each \(B_t\) is injective on finite sums of point masses and \(L^2\) densities, considered as distributions. If its physical total vanishes on \(W\), unique continuation on the connected own exterior forces the incident field to be outgoing outside a ball. Its entire Helmholtz extension is then outgoing and zero. The Fourier representation of that entire field recovers its angular distribution. In particular \(C(t)\) is strictly positive on each nonzero \(v\in H\).

The hard limit estimates give \(S_\infty=S_B\) and \(\int_0^\infty\|E_t\|_{\mathrm{HS}}^2dt=b<\infty\). We also require the ordinary integrable bound \(\int_0^\infty\sup_\theta\|U_t(\cdot;\theta)\|_V^2dt<\infty\). For large \(t>k^2\) this follows from \(\|U_t(\cdot;\theta)\|_V^2\le C(t-k^2)^{-3/2}\|\partial_{\nu_B}U_B(\cdot;\theta)\|_{L^2(\partial B)}^2\) with uniform angular constants. On compact \(t\)-intervals it follows from continuous dependence. Thus
\[
        (Dz)(\theta)=\int_0^\infty(E_t z(t))(\theta)\,dt,\qquad
        D:L^2((0,\infty);V)\to H
\]
takes values in continuous functions for every \(z\). Indeed \(E_t^*\delta_\theta=\sqrt c\,\overline{U_t(\cdot;-\theta)}\) depends continuously on \(\theta\) in \(L^2(dt;V)\) by dominated convergence. Hence \(Dz=0\) in \(H\) implies zero at every individual angle. For any finite sum \(v\) of point masses and smooth functions, we may pair \(Dz\) with \(v\), with representing vector \(t\mapsto E_t^*v\) in \(L^2(dt;V)\).

**Returning data in a time-dependent Hilbert space.** Write \(X=L^2((0,\infty);V)\), \(N=\ker D\). Suppose \(S_\infty g=S_0g\) for a distribution \(g\) as in the statement. Then \(h(t)=B_t g\) lies in \(X\) by the same integrable bound. The function \(S_0g\) is the original distribution plus a smooth density. Integrating (2) gives
\[
 S_tg=S_0g-i\int_0^t E_s h(s)\,ds,\qquad Dh=0,\qquad
 h+iLh=(t\mapsto E_t^*S_0g),\qquad
 (Lz)(t)=E_t^*\int_0^t E_s z(s)\,ds .                                         \tag{3}
\]
The first integral converges in \(H\), and the identified angular soft-to-hard limit also holds for each mass by uniform convergence of the kernels. The last identity uses \(E_t^*S_tg=B_tg\), valid on distributions since the identity is between operators with smooth angle kernels. The right side of (3) is orthogonal to \(N\) by continuity of \(Dz\) just proved. Distinct linearly independent \(g\)'s give independent \(h\)'s by injectivity of \(B_t\).

The operator \(L\) is Hilbert–Schmidt on \(X\) by its kernel estimate \(\|E_t^*E_s\|_{\mathrm{HS}}\le\|E_t\|_{\mathrm{HS}}\|E_s\|_{\mathrm{HS}}\). Splitting the two time triangles gives \(L+L^*=D^*D\). In particular its compression to \(N\) is skew-adjoint. Thus for
\[
 J=(L-L^*)/(2i)
\]
the compression to \(N\) has eigenvalue \(1\) on every such \(h\), by (3). This is a compact selfadjoint eigenvalue problem in \(X\), with ordinary square-integrable eigenvectors even for singular incoming data.

**Finite-dimensional phase count.** Let \(P_n\) be increasing orthogonal spherical-harmonic cutoffs on \(H\), with ranges \(H_n\). Put \(E_{t,n}=P_nE_t\), \(C_n(t)=P_n C(t)P_n\), \(D_n=P_nD\), and form \(L_n,J_n,N_n=\ker D_n\) by the same time formulas. We have \(N\subset N_n\) and \(\|J_n-J\|\to0\), the latter by dominated convergence of the squared Hilbert–Schmidt norms of the kernels. Compress \(J_n\) to \(N_n\). Its Rayleigh quotient on the \(r\)-dimensional space of returned \(h\)'s is at least \(1-\epsilon_n\), where \(0<\epsilon_n\to0\). The compact selfadjoint min–max principle yields at least \(r\) positive eigenvalues \(\mu\ge1-\epsilon_n\), counted with multiplicity.

For each such \(\mu\), put \(\lambda=1/\mu\). For any eigenvector \(h\in N_n\) with that eigenvalue, \(h+i\lambda L_nh\) belongs to \(N_n^\perp=\operatorname{ran}D_n^*\). This uses \(L_n+L_n^*=D_n^*D_n\) and finite dimensionality of \(H_n\). There is a unique \(a\in H_n\) with \(h+i\lambda L_nh=D_n^*a\), since \(E_{t,n}^*a\) is nonzero for \(a\ne0\). Set
\[
 z(t)=a-i\lambda\int_0^t E_{s,n}h(s)\,ds .
\]
Then \(E_{t,n}^*z(t)=h(t)\), \(z'=-i\lambda C_n(t)z\), and \(z(\infty)=a\). Nonzero \(h\) gives nonzero \(a\) by uniqueness of this integrable-coefficient ordinary differential equation. Each positive \(\mu\) therefore contributes its multiplicity to the fixed space of
\[
 Y_n(\lambda)=Y_n(\infty,\lambda),\qquad
 \partial_t Y_n(t,\lambda)=-i\lambda C_n(t)Y_n(t,\lambda),\quad Y_n(0,\lambda)=I_{H_n}.
\]
Different \(\mu\)'s give different positive values of \(\lambda\). There are consequently at least \(r\) crossings of 1, with multiplicities, in \(0<\lambda\le\lambda_n=(1-\epsilon_n)^{-1}\) for large \(n\).

Here all the crossings advance the argument in the same direction. The endpoint matrix is analytic in \(\lambda\) by its absolutely convergent ordered integral series. For real \(\lambda\) it is unitary and
\[
 iY_n(\lambda)^*\partial_\lambda Y_n(\lambda)=
       \int_0^\infty Y_n(t,\lambda)^* C_n(t)Y_n(t,\lambda)\,dt>0 .
\]
Positive definiteness holds on \(H_n\) by (2). Lift each eigenvalue from 1 at \(\lambda=0\) as \(e^{-i\alpha_j(\lambda)}\) with \(\alpha_j(0)=0\). The lifts increase, also through multiple eigenvalues. Indeed on a small eigenvalue cluster use a local analytic selfadjoint logarithm. At a coincidence with common phase the derivatives of its branches are the eigenvalues of the displayed positive form restricted to the coincident eigenspace, by differentiating the matrix eigenvalue equation; each is positive. Piecewise continuation on a compact parameter interval gives the claimed increasing lifts. The sum of the lifts at \(\lambda_n\) is \(\lambda_n b_n\), \(b_n=\int\operatorname{tr}C_n(t)\,dt\), by the ordinary determinant ODE. Every completed \(2\pi\) contributes one crossing per branch. Each residual angle \(0\le\beta<2\pi\) satisfies \(\beta\ge|1-e^{-i\beta}|\). Hence
\[
             \lambda_n b_n\ \ge\ 2\pi r+\|Y_n(\lambda_n)-I_{H_n}\|_1 .           \tag{4}
\]
This argument counts terminal crossings with their full multiplicity.

Extend \(Y_n(\lambda_n)\) by the identity on \(H_n^\perp\). The operators \(C(t)\) are positive trace class, with integrable trace. Thus \(P_n C(t)P_n\to C(t)\) in \(L^1(dt;\mathcal S_1)\) by dominated convergence. Comparing the two unitary evolution equations by variation of constants gives
\[
 \|Y_n(\lambda_n)\oplus I-S_\infty S_0^*\|_1
 \le \int_0^\infty\|\lambda_nP_nC(t)P_n-C(t)\|_1\,dt\longrightarrow0 .
\]
Here the infinite-dimensional evolution at scale one is exactly \(S_tS_0^*\) by (2). Also \(b_n\to b\). Passing to the limit in (4) proves \(b\ge 2\pi r+\|S_\infty-S_0\|_1\).

**One prescribed plane supplies two distributions.** Equality of its column gives \(S_\infty\delta_d=S_0\delta_d\). Reciprocity gives equality of the adjoint columns at \(-d\), including the common point mass. Applying \(S_\infty\) to \(S_\infty^*\delta_{-d}=S_0^*\delta_{-d}\) shows that \(g_2=S_0^*\delta_{-d}\) also returns. Unitarity extends to these distributions by the smooth-kernel identity. The singular supports of \(g_1=\delta_d\) and \(g_2=\delta_{-d}+\) a smooth density are different, so \(r\ge2\). Finally \(\mathcal F_B\ne\mathcal F_A\). Otherwise the true \(A\)-totals for all plane incidences would vanish on \(\partial B\) by Rellich on the full own exterior of \(B\). Their restrictions to \(W\) would lie in the same finite-dimensional Dirichlet eigenspace at \(k^2\). Arbitrarily many distinct incidences have linearly independent restrictions by the injectivity argument for \(B_0\), a contradiction. Multiplication by \(ic\) gives (1).

## Historical scope and the remaining question

The repository already proves frequency crossing counts for the nontrivial relative phase of arbitrary unequal-volume pairs and already uses time reversal to obtain independent real waves in a comparison chamber. Here \(k\) stays fixed and the relative phase being tested is 1, which is the essential spectrum of the angular scattering operator. The time-space compression treats a physical delta input without replacing it by an \(L^2\) eigenvector. The estimate includes the trace-norm endpoint separation after two full turns. It excludes a fixed nested pair below this computable budget. Large shells can support a larger phase change, and the unrestricted CB conjecture remains open.

