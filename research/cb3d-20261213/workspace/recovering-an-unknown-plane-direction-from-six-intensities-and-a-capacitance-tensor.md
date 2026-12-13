# The odd part of a single-plane intensity at low frequency and incidence identification from six receivers

## Statement

Let \(A\) be a fixed nonempty bounded connected smooth three-dimensional sound-soft material with a compact connected whole embedded one-sided wall and connected exterior, of any topology. Use the coefficient-one plane \(e^{ikd\cdot x}\) and the far-field convention \(e^{ikr}F(\theta;d,k)/(4\pi r)\). Write \(I(\theta;d,k)=|F(\theta;d,k)|^2\), \(\mathcal M=\int_{S^2}I\,d\sigma\). At each experiment the position of a fixed oriented template can be arbitrary. Its translation affects none of these intensities.

With the Newtonian single layer \(S_0\) whose kernel is \(1/(4\pi |x-y|)\), put
\[
 \rho=S_0^{-1}1,\quad c=\int_{\partial A}\rho,\quad
 a=c^{-1}\int_{\partial A}x\rho,\quad
 P_{ij}=\langle x_i-a_i,S_0^{-1}(x_j-a_j)\rangle_{\partial A}.
\]
The matrix \(P\) is real symmetric positive definite. For each fixed derivative order \(m\), in \(C^m(S^2_\theta\times S^2_d)\),
\[
 I(\theta;d,k)-I(-\theta;d,k)=4c k^2\,\theta\cdot P d+O_{A,m}(k^4)
 \qquad(k\downarrow0).                                                        \tag{1}
\]
In particular the forward intensity strictly exceeds the backward intensity at all sufficiently small positive frequencies, uniformly over all directions.

Take any three fixed unit receivers \(v_i\) forming a real basis together with their three antipodes. Set \(V_{ij}=(v_i)_j\) and form a three-vector
\[
 B_i(d,k)=\frac{I(v_i;d,k)-I(-v_i;d,k)}
                  {\sum_{j=1}^3[I(v_j;d,k)+I(-v_j;d,k)]}.
\]
At small positive frequencies all denominators are positive and there are constants \(0<C_1<C_2\) for which
\[
 C_1 k^2|d-e|\le |B(d,k)-B(e,k)|\le C_2 k^2|d-e|,\qquad d,e\in S^2 .          \tag{2}
\]
Thus one fixed set of six intensity samples recovers the unknown incident direction of the known oriented physical template, even when position and the common positive intensity gain are unknown. The full normalized first moment \(b(d,k)=\mathcal M^{-1}\int\theta I(\theta;d,k)d\sigma\) obeys the same bounds with its own constants and satisfies \(b(d,k)=2k^2 P d/(3c)+O(k^4)\).

For every fixed \(K<\infty\) and *every pair of distinct* directions, the six samples of one positive frequency \(k\in(0,K]\) can be proportional at only finitely many such frequencies. Their number is bounded uniformly over the distinct direction pairs, even as they approach each other. The same finiteness and uniformity hold for coincidences of \(b\), and for equality of the forward and backward intensities for one direction, uniformly over that direction. In particular an incident beam at a fixed direction admits antipodally symmetric intensity, or complex point parity about any freely chosen center, at only finitely many frequencies of the band. The finite-frequency conclusions allow exceptional frequencies. No receiver gain that depends separately on the observation angle is allowed in the proportionality statement.

## Proof

For a compact smooth one-sided surface in dimension three the Laplace single layer is an isomorphism \(H^{-1/2}(\partial A)\to H^{1/2}(\partial A)\). Its positive energy pairing is the full-space Dirichlet integral of its potential. These facts also follow from the coercive homogeneous-energy solution of the two-sided harmonic Dirichlet trace problem and the normal-derivative jump formula. In particular \(c=\langle1,S_0^{-1}1\rangle>0\). The form defining \(P\) is real, symmetric and positive definite since no nonconstant affine function of nonzero linear part can vanish on the entire boundary of a bounded open solid. Indeed both extrema of a nonconstant linear function on its compact closure occur on its boundary, and its range on the solid contains a nondegenerate interval.

Translate the body to \(a=0\); the multiplicative change \(e^{ik(d-\theta)\cdot t}\) in the physical far field is unimodular. Denote by \(S_k\) the outgoing single-layer trace. It is analytic in \(k\) near zero as a map between the preceding trace spaces, by the convergent kernel expansion as a weakly singular layer. Its first variation is \(i\int_{\partial A}(\cdot)/(4\pi)\) times the constant function. Since \(S_0\) is invertible, there exists an analytic density \(q_k=S_k^{-1}e^{ikd\cdot x}\) near zero. The actual outgoing field is minus its layer, by trace and exterior uniqueness. In the chosen convention,
\[
 F(\theta;d,k)=-\int_{\partial A}e^{-ik\theta\cdot x}q_k(x),\qquad
 q_k=\rho+ik\left(\sum_j d_j S_0^{-1}x_j-\frac c{4\pi}\rho\right)+O(k^2).
\]
The capacitary centering gives \(\int x_j\rho=0\) and symmetry of \(S_0^{-1}\) gives \(\int S_0^{-1}x_j=0\). Subtracting the formula at \(-\theta\) gives
\[
 F(\theta;d,k)-F(-\theta;d,k)
     =2i\int_{\partial A}\sin(k\theta\cdot x)q_k(x)
     =-2k^2\,\theta\cdot P d+O(k^3).
\]
The sum at \(\theta,-\theta\) is \(-2c+O(k)\). The real part of the difference times the complex conjugate of the sum is exactly the desired intensity difference. The analytic extension through \(k=0\) obeys \(F(\theta;d,-k)=\overline{F(\theta;d,k)}\) for real \(k\) there, since conjugation changes both the kernel and the incident phase to their values at \(-k\). Thus all odd powers vanish in the intensity and in its angular derivatives. All expansions may be differentiated in the receiver and incidence variables to the stated orders by the analytic inverse and smooth compact surface integral. This proves (1). Its evaluation at \(\theta=d\), with the fixed positive smallest eigenvalue of \(P\), proves the strict forward inequality.

The six-sample denominator is \(6c^2+O(k^2)\). Consequently \(k^{-2}B=2VPd/(3c)+O(k^2)\) in \(C^1\). The error is Lipschitz with constant \(O(k^2)\) for the ambient chord distance: the shortest spherical arc length is at most \((\pi/2)|d-e|\). The linear map \(VP\) is invertible. Its least and largest singular values give (2). The integral \(\int\theta_i\theta_j\,d\sigma=(4\pi/3)\delta_{ij}\), the fact that \(\int\theta I=\tfrac12\int\theta[I(\theta)-I(-\theta)]\), and \(\mathcal M=4\pi c^2+O(k^2)\) give the expansion and bounds for \(b\). A single small nonzero frequency suffices for these recovery assertions.

At positive real \(k\) the far kernel depends real analytically on \(k,d,\theta\). For example, use a combined single and double layer invertible at each real positive frequency and its local analytic inverse; the preceding single layer supplies a neighborhood through zero. Compact angular integration retains analytic parameter dependence by uniform local complex extensions. Also \(\mathcal M>0\) since a field with zero scattering would be the nonvanishing incident plane on the entire Dirichlet boundary, by Rellich's lemma in the connected exterior.

For the six samples let \(X(d,k)\in\mathbb R^6\) collect their raw intensities. Every proportionality makes all minors of the matrix \([X(d,k),X(e,k)]\) vanish, even if at an exceptional frequency some samples vanish. The sum of the squares of these minors is real analytic on a neighborhood of the full compact parameter band, including \(k=0\). For distinct \(d,e\) it is nonzero for every sufficiently small \(k>0\) by (2). Hence its zeros at fixed \(d,e\) on \((0,K]\) are finite, including exclusion of any accumulation at \(0\) or \(K\). Use global subanalyticity on this compact parameter band (finitely many sphere charts and restricted real analytic functions). Its zero set intersected with \(d\ne e,\,0<k\le K\) has finite fibers, so uniform finiteness in the o-minimal structure of restricted analytic functions gives a common finite bound. The domain away from the diagonal need not be closed for uniform finiteness. Applying precisely this argument to \(|b(d,k)-b(e,k)|^2\) and \(I(d;d,k)-I(-d;d,k)\), using their small-frequency bounds, gives the other two statements. Complex parity after recentering multiplies \(F\) by a phase of modulus one before comparison, so it forces equality of the two intensities.

In the historical bounded-shell problem the two-mode alternating flux already recovers the incident *axis* and the normalized even intensity, conditional on an exact collision. This calculation applies even to a single body with no other realizer. It identifies the sector of the measured intensity that makes the odd wall-matrix recovery nondegenerate outside a finite set of frequencies per band. It does not assert a solution of the original conjecture.
