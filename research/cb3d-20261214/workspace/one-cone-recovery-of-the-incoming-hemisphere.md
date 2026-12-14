# Recovering the incoming hemisphere from one complex characteristic cone

## Statement

Fix \(k>0\). Write \(H_\alpha(x)=\langle\alpha(\omega),e^{ik\omega\cdot x}\rangle\) with an arbitrary complex distribution on \(S^2\). Take
\[
  Z=H_\alpha+s,\qquad
  s(x)=\left\langle\mu(b),\frac{e^{ik|x-b|}}{4\pi |x-b|}\right\rangle ,
\]
where \(\mu\) is any compactly supported distribution in real three-space. This includes outgoing fields of smooth sound-soft obstacles by their outgoing layer formula. Use one real unit normal \(n\), one real point \(y\) with
\[
                    n\cdot(y-b)>0\quad(b\in\operatorname{supp}\mu),
\]
and an orthonormal frame \(e_1,e_2\) of \(n^\perp\). For \(z\in\mathbb R^2\) put
\[
 t=|z|^2,\quad Q(z)=(z_1^2-z_2^2)e_1+2z_1z_2e_2,\quad
 g(z)=Z(y+Q(z)+itn).
\]
Use continuation from the vertex along real scalings of \(z\). Let \(J(w_1,w_2)=(-w_2,w_1)\) and define, by Fourier transformation on tempered distributions,
\[
              L f(w)=\frac{k}{\pi}\int_{\mathbb R^2}
                              e^{-2ik(Jw)\cdot z} f(z)\,dz .
\]

1. The outgoing contribution to \(g\) is Schwartz and fixed by \(L\). For the whole field, \(g\) is tempered and \(Lg=g\) **if and only if** \(\operatorname{supp}\alpha\subset\{\omega\cdot n\ge0\}\). The test uses only one vertex. In the necessity direction it suffices to test the Fourier identity on the Gaussian polynomials in the proof.
2. Given a prescribed unit plane \(p=e^{ikd\cdot x}\), perform the test on \(Z-p\) at two vertices strictly beyond the source on opposite sides, with respective normals \(n,-n\). Require the two traces to be Schwartz and fixed by \(L\). This holds **if and only if** \(\alpha=\delta_d\). The vertices need not be on a common normal line.
3. In a strict nesting \(\bar A\subset B\) of original connected smooth obstacles, with the material of \(B\) open, both vertices can be taken inside \(B\setminus\bar A\) for the total field of \(A\). Consequently the test applies directly to germs of the common shell mode for any matched distributional incidence. In particular it detects every nonzero added smooth return, including the addition of a multiple of the far-field density. It does not assert that arbitrary shell modes have such exterior continuations.

## Proof

### Outgoing traces

For each source point the continued squared distance is
\[
       (y-b)^2+2(y-b)\cdot Q(z)+2it\,n\cdot(y-b).
\]
Here the square is bilinear. The real part of the root is positive and the root starts positive. On a compact neighborhood of the support with a strict normal gap the imaginary part of the root is at least \(c|z|\) for large \(|z|\), since the imaginary part of its square is at least \(c_1 |z|^2\) and the root is \(O(1+|z|)\). Differentiation in \(b,z\) costs at most polynomial factors there. This proves the Schwartz assertion, even for distributional sources.

For a real point with height \(X=n\cdot(x-b)>0\) and transverse displacement \(Y\), the outgoing kernel is
\[
 \frac{i}{2(2\pi)^2}\int_{\mathbb R^2}
     e^{i\xi\cdot Y+i\gamma X}\frac{d\xi}{\gamma},\quad
 \gamma=\sqrt{k^2-|\xi|^2}\ (|\xi|\le k),\qquad
 \gamma=i\sqrt{|\xi|^2-k^2}\ (|\xi|>k).
\]
Indeed for \(k+i\epsilon\) the transverse Fourier transform reduces the fundamental solution equation with right side minus the point mass to the one-dimensional decaying solution \(i e^{i\gamma|X|}/(2\gamma)\). The limit follows by local integrability of the inverse square-root edge, bounded for domination by a constant times \(\big||\xi|^2-k^2\big|^{-1/2}\) near that edge, and uniform exponential decay at infinity. This also continues the formula to \(\Re X>0\) at real \(Y\), by holomorphy in \(X\). On replacing \(X\) by \(X+it\) the multiplier \(e^{-\gamma t}\) has modulus at most one. Thus in the formula for the trace the weights after integrating the source are absolutely integrable in \(\xi\), even with any fixed polynomial factor at infinity. Testing in Schwartz functions or their Fourier transforms permits interchange.

Each new factor depending on \(z\) has the form
\[
     \exp(-z^t Mz),\quad M=\gamma I-iT(\xi),\quad
     T(\xi)=\begin{pmatrix}\xi_1&\xi_2\\ \xi_2&-\xi_1\end{pmatrix}.
\]
One has \(\det M=k^2\) and \(J^t M^{-1}J=M/k^2\). The Gaussian integral therefore gives \(L\exp(-z^tMz)=\exp(-w^t M w)\). For zero real part regularize by \(M+\epsilon I\) and pass to the tempered limit. The imaginary eigenvalues of \(M\) in that case have opposite signs, so the product of the two principal square roots tends to \(+k\). This treats the entire evanescent spectrum as well as grazing.

### Plane components and the direct implication

For a unit plane write \(h=\omega\cdot n,\ \omega_j=\omega\cdot e_j,\ \xi=k(\omega_1,\omega_2)\). Apart from the vertex phase the cone trace has exactly the same Gaussian with \(\gamma=kh\). Hence all components with \(h\ge0\) satisfy the identity. For a distribution of order \(N\) supported there, the trace has polynomial growth. In evaluating it one can insert a smooth cutoff equal to one for \(h\ge-1/(1+t)\) and zero for \(h\le-2/(1+t)\), with derivatives costing powers of \(1+t\). The exponential then stays bounded. Schwartz tests can thus be interchanged with the angular pairing, using first a compact truncation in \(z\) and the uniform polynomial estimate for the tails. More explicitly, the integrals against the truncated test and its untruncated limit on \(h\ge0\) converge with all angular derivatives up to the edge, by polynomial bounds there. A distribution supported in the closed hemisphere acts continuously on these smooth restrictions. For this last fact a finite order extension across \(h=0\) in local charts suffices. To extend to order \(N\), take on \(h<0\) a cutoff times a combination of values at \(-j h\), \(1\le j\le N+1\), using coefficients whose moments at nodes \(-j\) are one for powers \(0,\ldots,N\). The Vandermonde system is invertible. A compactly supported \(C^N\) difference vanishing on \(h\ge0\) is killed by the distribution, by cutting away a shrinking strip and using the vanishing of its first \(N\) jets there at the edge and Taylor's theorem. The Gaussian identity thus carries over to the distribution, including transverse derivatives at grazing.

### A single fixed trace recovers the missing half of the sphere

Subtract the outgoing contribution. For this part \(g\) denotes just the restriction of \(H_\alpha\), and absorb \(e^{ik\omega\cdot y}\) into \(\alpha\), writing \(\beta\) for the result. For \(m\ge0\) use either sign and set
\[
 P_m(z)=(z_1\pm i z_2)^{2m},\quad
 I_m(u)=\langle g,P_m e^{-u|z|^2}\rangle,\qquad \Re u>0.
\]
This is holomorphic for a tempered trace, whether or not a pointwise growth estimate is known. Direct Gaussian transformation gives
\[
 L^t(P_m e^{-u|\cdot|^2})
   =(k/u)^{2m+1}P_m e^{-(k^2/u)|\cdot|^2}.
\]
Indeed the isotropic linear form \(z_1\pm i z_2\) has zero Gaussian self-contraction, so only its translated mean enters the power. The quarter turn contributes a factor \((\pm i)^{2m}\) cancelling the Fourier phase. The sign reversal of the kernel for the transpose has no effect in even degree. Invariance gives
\[
                 I_m(u)=(k/u)^{2m+1} I_m(k^2/u).                    \tag{1}
\]

Push \((\omega_1\pm i\omega_2)^m\beta\) forward by \(h\) to a compact distribution \(\nu_m\) on \([-1,1]\). For real \(u>k\) the defining Gaussian integral converges absolutely with all needed angular derivatives. It gives
\[
 I_m(u)=C_m(2ku)^{-m-1/2} B_m(a),\quad
 a=\frac{u^2+k^2}{2ku},\qquad
 B_m(a)=\langle\nu_m(h),(a+h)^{-m-1/2}\rangle,                      \tag{2}
\]
with \(C_m=\pi(2m)!(2ik)^m/(4^m m!)\ne0\). To see this, the determinant of \(uI+M\) is \(u^2+2kuh+k^2\), and its inverse evaluated twice on the isotropic vector \((1,\pm i)\) is \(2ik(\omega_1\pm i\omega_2)\) over this determinant. The Gaussian moment of degree \(2m\) has the indicated factorial. For a trace known only as a tempered distribution, test first with compact cutoffs and pass to the limit both in Schwartz topology and in the absolutely converging integrals for \(u>k\).

By (1), the holomorphic function \(u^{m+1/2} I_m(u)\), with the positive real branch, descends to a holomorphic function of \(a\) on \(\Re a>0\). Indeed the two preimages have product \(k^2\) and their real parts have the sign of \(\Re a\). At \(a=1\) use the even Taylor series in \(\log(u/k)\), since \(a=\cosh(\log(u/k))\). Thus \(B_m\) extends through the entire positive real axis, with the continuation matching (2) on both sides of the cut by the identity theorem.

Here are details of why that continuation excludes all negative heights. The transform
\[
                B(a)=\langle\nu_m(h),(a+h)^{-1/2}\rangle
\]
has \(m\)-th derivative a nonzero constant times \(B_m\). Integrating on the simply connected right half-plane and fixing the initial polynomial on \(a>1\) gives its own holomorphic extension there. Write \(\rho\) for the reflection of \(\nu_m\) by \(h\mapsto-h\). The jump of \(B\) at \(x>0\) as a distribution, upper value minus lower, is
\[
             -2i\,\big\langle\rho(s),(s-x)_+^{-1/2}\big\rangle .
\]
This notation means convolution with the locally integrable kernel \(K(x)=(-x)_+^{-1/2}\). Indeed the scalar boundary values of the inverse square root follow by dominated convergence locally in \(L^1\), and convolution with a compact distribution preserves distributional convergence. Hence \(K*\rho\) is supported in \(x\le0\). Convolve once more with \(K\). All supports are bounded above so the convolutions associate, and \(K*K=\pi\,1_{x<0}\) by the elementary beta integral. Differentiation shows \(\rho\) vanishes on \(x>0\). This includes mass at \(x=1\).

It follows that \(\beta\) vanishes on \(h<0\). In detail every polynomial in \(\omega_1,\omega_2,h\) is on the sphere a sum of the angular factors used above times polynomials in \(h\), since \(\omega_1^2+\omega_2^2=1-h^2\). After multiplying \(\beta\) by any smooth cutoff in \(h\) supported in \(h<0\), the resulting compact distribution in \(\mathbb R^3\) has zero polynomial moments. Its entire Fourier transform is zero by Taylor expansion. This handles the pole as well. The vertex phase is invertible, completing the first assertion.

### Two vertices and a bounded shell

Apply the first assertion to the residual incidence \(\alpha-\delta_d\). Opposite normals leave only equatorial support. At the first vertex the entire residual trace is Schwartz after subtraction of the outgoing part. For each \(m\) the distribution \(\nu_m\) for this residual is now supported at zero, hence is a finite sum of delta derivatives by the finite order and Taylor expansion at zero. Accordingly \(B_m(a)\) is a finite sum of powers \(a^{-m-1/2-j}\) with nonzero constant multipliers on the corresponding coefficients. On the other hand \(I_m(u)\) stays bounded as \(u\to ik\) from \(\Re u>0\) by absolute integrability with the polynomial factor. Equation (2) continued as above and \(a(ik)=0\) force all coefficients to vanish, starting with the most singular. The polynomial moment argument without a cutoff gives \(\alpha-\delta_d=0\). Sufficiency follows from the outgoing calculation.

For strict nesting take a support point of \(\bar A\) for each normal and move it a sufficiently short positive distance outward along that normal. Both points are in the open shell by compact containment. For an actual Dirichlet solution the extension of the total by zero through \(A\) has Helmholtz source equal to its exterior normal derivative in the material-outward convention times surface measure. Subtracting the incident wave and using outgoing uniqueness represents \(s\) with \(\mu\) the negative of that source. The vertex germs determine the specified traces by continuation, which exists from this representation. If two far fields match, the total on the shell has zero trace also on the outer wall by exterior equality and continuity. The test then uses that very mode. No assumption about a continuation of unrelated Dirichlet modes is made.

## Scope

This distinguishes the prescribed incident distribution from every other distributional incidence with a compact outgoing source, using only two characteristic traces. It leaves open the existence or impossibility of a nonzero physical mode satisfying both whole-wall conditions at the prescribed plane. A compact source elsewhere in space can invalidate the strict vertex separation from the total source even if the vertex lies beyond a selected component.
