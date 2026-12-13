# Simple isolated fibers on any sublinear axial zero graph

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0\), a real unit \(d\) and the coefficient-one incidence. Let \(C\) be any such solid and suppose the outgoing correction has an exterior continuation smooth to it. This includes an arbitrary original reference, whether convex or not. Write the correction using a compact smooth volume density on \(\bar C\) or the ordinary physical single layer for a realizer. In the first case use a smooth extension of the correction into the solid and apply \(-\Delta-k^2\), so the free outgoing potential is the extension by uniqueness. In either case let the signed pair be the unit incident planes and these potential integrals with conjugate densities and opposite exponential signs, using a common continuous root on the source. In particular the positive sign uses \(e^{ik r_q}/(4\pi r_q)\) and its incident plane is \(e^{ikd\cdot Z}\), \(r_q^2=(Z-q)^2\) with bilinear squares.

Choose orthonormal real axes with third axis \(d\), and set
\[
 a=Z_1-i Z_2,\quad c=Z_1+i Z_2,\quad
             a=t^2,\quad c=b-u^2,\quad Z_3=t u .                       \tag{1}
\]
In particular \(Z^2=t^2 b\). Let \(b\) vary in an open disk missing the projection \(q_1+iq_2\) of \(\bar C\). Use either continuous leading square root on the source wherever it exists, with the determination
\[
  r_q=t\sqrt{b-q_1-iq_2-2u q_3/t+
                   (q^2-(b-u^2)(q_1-iq_2))/t^2}.                   \tag{2}
\]

Write \(z=tu\). Let \(x\) range over a complex disk with closure disjoint from zero, \(b\) over a relatively compact offset disk as above. Let \(R\) tend to positive infinity on any sequence. Use \(t=Rx\) and one determination (2). Suppose that for one fixed sign there are holomorphic graphs
\[
       z=Z_R(x,b),\qquad \sup |Z_R|=o(R)
\]
of zeros of its signed total over this product of disks. No expansion or relation between successive \(R\)'s is required.

In every relatively compact open subpolydisk, for each fixed \(D>0\) and all sufficiently large \(R\), there is a nonempty open set of base points on whose fibers the only zero of this signed total in \(|z-Z_R|\le D\) is the indicated simple one. In fact one can take some \(D_R\to\infty\) sufficiently slowly. The open set can shrink. In particular two such holomorphic zero graphs at bounded mutual distance on the same determination and for the same sign must be identical for all sufficiently large \(R\). The assertion includes zeros of either sign separately, so it also applies to common graphs.

For example, on a fixed determination a branch with \(u=G(t^{-1/h},b)\), holomorphic through zero in that parameter with \(G(0,b)=0\), cannot have genuine branching of \(z\) over \(1/t=0\) if \(z\) stays bounded. More generally distinct rotations of the covering parameter which give distinct graphs must already differ in some strictly positive power of \(t^{1/h}\) in their expansions for \(z\). This does not compare opposite determinations at the same target. No assertion of existence of such a graph or of unrestricted uniqueness is made.

## Proof

### Equation and range of the estimates

Write \(S\) for the negative potential term, so at the graph \(S=e^{\epsilon ikZ_R}\), with \(\epsilon=\pm1\). Use inner polydisks with a fixed margin throughout. In variables \(x,b,z\), writing also \(S\) for the pullback, its equation is
\[
 \partial_z^2 S+k^2 S+\frac{2}{R^2 x^2}
                  (x\partial_x+1+2z\partial_z)\partial_b S=0.        \tag{B1}
\]
Indeed in \(a,c,z\) the Laplacian is \(4\partial_a\partial_c+\partial_z^2\). Here \(c=b-z^2/t^2,\ a=t^2\). The old \(\partial_z\) becomes \(\partial_z+2z\,\partial_b/t^2\) and the old \(\partial_a\) is \(\partial_t/(2t)-z^2\partial_b/t^4\); substitution gives (B1).

Put \(\xi=z-Z_R(x,b)\) and \(s(x,b,\xi)=S(x,b,Z_R+\xi)\), suppressing \(R\) in the notation. The function is holomorphic and
\[
                   |s|\le e^{C R}\quad (|\xi|\le c_0 R^2) .           \tag{B2}
\]
In fact the squared distance divided by \(t^2\) in (2) differs from \(b-q_1-iq_2\) by \(O(|z|/|t|^2+|z|^2/|t|^4+|t|^{-2})\), uniformly on the compact source. Take \(c_0>0\) sufficiently small. The continuous leading root then continues by the near-one square root, and \(|r_q|\asymp R\), proving (B2) directly.

Set \(M=Z_R\) temporarily, and let \(J_n=\partial_\xi^n s(x,b,0)\). In the shifted equation replace \(\partial_x,\partial_b\) by \(\partial_x-M_x\partial_\xi,\partial_b-M_b\partial_\xi\) and \(z\) by \(M+\xi\). Differentiation gives
\[
\begin{split}
 0={}&\left(1+\frac{2(xM_x-2M)M_b}{R^2x^2}\right)J_{n+2}+k^2J_n\\
    &+\frac{2}{R^2x^2}\left[
        (x\partial_x+1+2n)\partial_b J_n
        +(2M-xM_x)\partial_b J_{n+1}
        -xM_b\partial_x J_{n+1}
        -(xM_{xb}+(1+2n)M_b)J_{n+1}\right].                        \tag{B3}
\end{split}
\]
All fixed derivatives of \(M\) on smaller disks are \(o(R)\) by Cauchy. Thus the leading coefficient in (B3) tends uniformly to one.

Here are two estimates that will be used below. On base polydisks of radii \(d_0/R\) around any interior point with \(d_0>0\) fixed, (B3) bounds the sup of \(J_{n+2}\) at the center by \(C(d_0)\) times the sum of the sup norms of \(J_n,J_{n+1}\) on the polydisk, for \(n\le R\). Indeed Cauchy's inequalities cost at most \(C R/d_0\) per base derivative. Hence for \(0\le n\le\lfloor R\rfloor\), whenever the enlarged polydisk remains in a fixed interior chart, we have
\[
   |J_n(X)|\le C(d_0)^{n+1}
       \sup_{\substack{|X'-X|_\infty\le n d_0/R\\ |\xi|\le1}}
                                      |s(X',\xi)|,\qquad X=(x,b).      \tag{B4}
\]
This follows by iteration to \(J_0,J_1\) and the unit-radius Cauchy estimate. For the remaining Taylor tail of \(s\), (B2) bounds
\[
           \sum_{n>\lfloor R\rfloor}\left|J_n(X)\xi^n/n!\right|
           \le e^{CR}\sum_{n>\lfloor R\rfloor}
                          (A/(c_0 R))^n
           \qquad (|\xi|\le A R) .                                  \tag{B5}
\]
This beats every fixed exponential in \(R\) for fixed \(A\).

### A weighted maximum and its differential

Take a closed base polydisk \(K\) with nonempty interior in the desired open patch, center \(X_0\). Choose \(\Phi(X)=L |X-X_0|^2\), with Euclidean norm and \(L\) so large that in a collar of the boundary of \(K\), \(\Phi>C+1\) for the constant in (B2). Let
\[
       m_R=\max_{X\in K,\ |\xi|\le1} e^{-R\Phi(X)} |s(X,\xi)|,
\]
attained at \(X_R,\xi_R\). We have \(m_R\ge e^{-o(R)}\) by the graph value at \(X_0\), and \(X_R\) stays in the interior with a fixed margin. Pass to any convergent subsequence \(X_R\to X_*\). We show that for
\[
            (\alpha,\beta)=2(\partial_x\Phi,\partial_b\Phi)(X_*),
            \qquad X_*=(x_*,b_*),
\]
using complex Wirtinger derivatives, one has
\[
                         k^2+\frac{2}{x_*}\alpha\beta=0.               \tag{B6}
\]

First, on any closed neighborhood of \(X_*\) in the interior of \(K\) and for every fixed \(A\) we have uniformly
\[
                    |s(X,\xi)|\le m_R e^{R\Phi(X)+o(R)}
                              \quad (|\xi|\le A R).                   \tag{B7}
\]
To verify this take any sufficiently small \(d_0>0\). By (B4) and the Lipschitz bound of \(\Phi\), the right side of (B4) is at most \(m_R e^{R\Phi(X)} B(d_0)^{n+1}\) for \(n\le\lfloor R\rfloor\), with the margin for all radii \(n d_0/R\) available. Sum with the Taylor factorials and use (B5). For each \(\eta>0\) this bounds \(s\) by \(m_R e^{R\Phi(X)+\eta R}\) on \(|\xi|\le c_\eta R\), by taking \(c_\eta\) small. Apply the three-circles theorem to the maximum over \(\xi\), using this radius and \(c_0R^2\) as outer radius with (B2). At the radius \(A R\) when it is intermediate, the outer log weight is \(O_{\eta,A}(1/\log R)\). Since \(\log m_R\ge-o(R)\), this proves (B7) by letting \(\eta\) decrease to zero.

Now set \(w=\xi/R\), and on the product of a small closed neighborhood of \(X_*\) and the closed unit \(w\)-disk maximize
\[
      |s(X,Rw)|\,e^{-R\Psi(X,w)},\qquad
      \Psi(X,w)=\Phi(X)+|X-X_*|^2+|w|^2 .
\]
By (B7) and the available point \((X_R,\xi_R/R)\), all maximizers \((\widehat X_R,\widehat w_R)\) converge to \((X_*,0)\) and are interior for large \(R\). Normalize the holomorphic function \(s(X,Rw)\) by its value at such a maximizer and use increments \((h,l,q)/R\) in \((x,b,w)\). For fixed bounded increments the normalized functions have modulus at most
\[
             \exp\big(\Re(\alpha h+\beta l)+o(1)\big)
\]
by Taylor expansion of the real weight. Thus by compactness on successively larger disks any subsequential limit is entire and equal to \(e^{\alpha h+\beta l}\): divide by that exponential and use Liouville and the value one at zero. Derivatives converge as well.

In (B1) on these increment variables the shifted operators \(\partial_z,\partial_x,\partial_b\) become
\[
      \partial_q,\qquad R\partial_h-M_x\partial_q,\qquad
                       R\partial_l-M_b\partial_q .
\]
The coefficients \(M,M_x,M_b,M_{xb}\) are \(o(R)\), and \(z=M+R\widehat w_R+q=o(R)\) on compact increment sets. Substitution of the limit gives (B6). In particular \(X_*\ne X_0\), and hence \(\Phi(X_*)>0\). It follows that the unweighted maximum value at \(X_R,\xi_R\) grows at least as \(e^{c R}\) along this subsequence for some \(c>0\).

### The limit at bounded vertical distance

Return to the original maximizing points \(X_R,\xi_R\), passing to a further subsequence \(\xi_R\to\xi_*\). Consider
\[
       f_R(h,l,\xi)=\frac{s(X_R+(h,l)/R,\xi)}
                                  {s(X_R,\xi_R)} .
\]
These functions are locally bounded on all of \(\mathbb C^3\) as \(R\) increases. Indeed on the unit \(\xi\)-disk their moduli are at most
\(\exp(\Re(\alpha h+\beta l)+o(1))\) locally uniformly in \(h,l\), by the first weight. For larger fixed \(\xi\)-disks use (B4): the extra radius for \(J_n\) costs at most \(e^{C n d_0}\) by the Lipschitz bound, and the Taylor series with these geometric bounds divided by \(n!\) converges normally. Use (B5) again for the tail. The limiting bound for each \(\xi\) is at most \(C_1 e^{C_1|\xi|}\exp(\Re(\alpha h+\beta l))\), with \(C_1\) independent of the fixed increments \(h,l\).

Thus after subselection the functions converge locally uniformly to
\(e^{\alpha h+\beta l}A(\xi)\), by Liouville in \(h,l\). We have \(A(\xi_*)=1\). The scaled equation now gives
\[
                     A''+(k^2+2\alpha\beta/x_*)A=0
\]
by precisely the same substitution as above. By (B6), \(A\) is affine. At \(\xi=0\) the numerator is just the incident value on the graph, of modulus at most \(e^{o(R)}\) on these compact increments. The denominator grows exponentially, so \(A(0)=0\). In particular the limiting affine function is nonzero and has a simple root at the origin.

At \(X=X_R\) the entire incident term on any fixed \(\xi\)-disk, with the same normalization, tends uniformly to zero. The normalized signed total there therefore tends to \(-A(\xi)\). On any fixed positive radius \(D\), Rouché's theorem gives just one zero with multiplicities and no boundary zero for large \(R\) on the subsequence. The zero is already prescribed at \(\xi=0\). By continuity and the argument principle the conclusion persists on an open base neighborhood. If the asserted property failed on any sequence for a fixed \(D\), the same extraction from that sequence would contradict failure. This proves the claim, with the slowly growing radius following by diagonal choice.

Two graphs at uniformly bounded distance consequently agree on a nonempty open subset and hence everywhere on the connected common polydisk. For the final application take any local choice of the covering parameter over an \(x\)-disk and its constant root-of-unity rotations. The leading choice of (2) does not change with these rotations at fixed \(t\). If two resulting \(z\)-expansions agree in all strictly positive powers of \(t^{1/h}\), their difference is bounded on smaller offset disks. Hence the graphs coincide for all large \(R\), so their convergent expansions coincide by identity. If \(z\) is bounded, all rotations agree, giving the stated absence of branching over \(1/t=0\).

