# Two simultaneous escaping sheets cannot use different growth sectors of the same incident plane

## Statement

Use only a fixed physical plane \(p=\exp(ikd\cdot X)\), \(k>0,\ |d|=1\), with coefficient one. On the real side the two totals are \(U_+=p+s_{\rm out}\) and \(U_-=\overline{U_+}\). Here \(s_{\rm out}\) is outgoing with \(s_{\rm out}(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). All products at complex arguments below are bilinear. The corrections are \(A_\epsilon=\exp(\epsilon ikd\cdot X)-U_\epsilon\), \(\epsilon=+1,-1\), with holomorphic continuations taken from the real experiments. The obstacle is any bounded nonempty connected open material in three dimensions with whole connected compact embedded one-sided smooth boundary and connected own exterior, with zero Dirichlet trace of the total. Smooth means \(C^\infty\). The result is local to a complex continuation and allows arbitrary material topology. It does not presuppose that two competing exteriors agree in any hidden component of their common fluid.

Consider sequences with \(T\to\infty,\ 0<h\le1\), using the following notation with sequence index \(j\) often suppressed. With bounded centers \(Y\) and real orthonormal frames \(n,v,e\), put \(w=n+iv,\ B=(n-iv)/2,\ w(u)=w+u e-u^2 B/2\). Write
\[
 X=Y+s w(u)+aB,\qquad
 s=T\rho,\quad \rho=\exp\lambda,\quad a=a_0+h x,\quad u=u_0+\sqrt h\,z.
 \tag{1}
\]
The offsets \(a_0,u_0\) are bounded. Use a connected open base \(D\subset\mathbb C^2\) with \(Q=(x,z)\). Assume the following.

1. The marked corrections \(V_{\epsilon,j}=\exp(\lambda/2) A_\epsilon(X)\) are holomorphic on every relatively compact part of \(D\times\mathbb C_\lambda\) for all sufficiently large \(j\), consistently on overlaps, with period \(4\pi i\) in \(\lambda\) wherever considered. For each compact base neighborhood \(K\Subset D\) they have finite upper exponential rate independent of fixed radial magnification,
\[
 \limsup_{j\to\infty} \frac{1}{T}\log
       \sup_{K\times\{|\lambda|\le L\}} |V_{\epsilon,j}|
       \ \le\ M_K<\infty\qquad (0<L<\infty).
 \tag{2}
\]
   One may also use just the scaled Helmholtz equation (5) below and this analyticity and growth, without any other physical input on the corrections.
2. Two holomorphic graphs \(\lambda=\ell_i(Q)\), \(i=1,2\), on \(D\) are simultaneous zeros of both totals on their indicated markings. This means
\[
 V_{\epsilon,j}(\ell_i,Q)
   =\exp(\ell_i/2)\exp(\epsilon ikd\cdot X(T f_i,Q)),\qquad
 f_i=\exp\ell_i .
 \tag{3}
\]
   In \(X(T f_i,Q)\) the first argument specifies \(s\). The two signs use the same marking at each graph. The markings of the two graphs can differ. The graphs are distinct for each \(j\), meaning that \(f_1,f_2\) are not identically equal or that \(\ell_2-\ell_1\) is not identically a multiple of \(4\pi i\). The \(\ell_i\) are locally uniformly bounded and converge locally uniformly, after any subsequence used in setting up the test. We can take \(h\), frames and offsets convergent, and use
\[
 P_j(Q)=ikd\cdot X(T f_1,Q)/T,\qquad
 P_j\longrightarrow P,\qquad \alpha_j(z)=d\cdot w(u).
\]
3. For each sign separately there is a fixed \(z\) and two points \(b,c\) of the same connected component of the section \(D\cap\{z=\mathrm{const}\}\), with
\[
 m_\epsilon(b)<\Re(\epsilon P(c)),\qquad \Re(\epsilon P(c))>0,
 \qquad
 m_\epsilon(Q)=\lim_{r\downarrow0}\limsup_{j\to\infty}
 \frac1T\log\sup_{|Q'-Q|\le r,\ |\lambda|\le1}|V_{\epsilon,j}(\lambda,Q')|.
 \tag{4}
\]
   The two choices of section and of points need not coincide. For example (4) is automatic under (2) when, on a connected \(x\)-section, \(\Re P\) is unbounded above and below. In particular this applies on a sector with \(P(x,0)=C/x^\beta\), \(C\ne0,\ \beta>0\) on a branch, if the sector goes to zero and has both signs of \(\Re(C/x^\beta)\). Only the limiting first graph is used in this example. No expansion of the second graph is needed.

Then **these hypotheses are incompatible**. There is no requirement on relative separation of the graphs, no meromorphic expansion at the edge, no assumption that either incident exponential is large throughout the base and no assumption identifying the two graph lifts. The same conclusion holds if one uses directly the existence of a nonempty open disk of rate equality \(m_\epsilon=\Re(\epsilon P)\), \(P_x\ne0\), for each sign in place of (4), retaining the other hypotheses. Here and below a base disk may be taken to be a complex bidisk.

This is an exclusion of one mechanism for two exact physical zero sheets. In particular, general real nesting has not been shown to produce the two graphs or the growth sectors in this statement. The local argument uses the radial scaling of the Rethlas 75-RI notes. We give a proof including the exponential accuracy and continuation between different sectors.

## Proof

### Radial equation and local exponential rates

The coordinate vectors in \((s,a,u)\) have metric \(2\,ds\,da+s^2 du^2\), since \(w(u)^2=B^2=w(u)\cdot w'(u)=B\cdot w'(u)=0,\ w(u)\cdot B=w'(u)^2=1\). Thus the Laplacian is \(2\partial_{sa}+s^{-1}\partial_a+s^{-2}\partial_{uu}\). Multiplying the correction by \(\sqrt{s/T}\) cancels the first derivative. In the scaled coordinates the result is
\[
  2 V_{\rho x}+ k^2 h T V+\frac{1}{T\rho^2}V_{zz}=0,
       \qquad \partial_\rho=e^{-\lambda}\partial_\lambda .
 \tag{5}
\]
We write \(m=m_\epsilon\) for one sign. In (4) the same rate is obtained on any fixed positive-radius closed disk of the \(\lambda\)-plane. For each fixed compact base ball the three-circles inequality for each member, then the supremum over the base, makes the log maximum divided by \(T\) convex in log radius about a fixed center. The limsup satisfies the same convex inequality and is bounded above independently of the radius by (2). It is constant, including the possible identically \(-\infty\) case. Disks of different centers compare by inclusion. This works also for any subsequence for which we compute its own rate. By (3), using a large fixed disk, \(m\ge\Re(\epsilon P)\), so \(m\) is finite. It is upper semicontinuous by the shrinking-neighborhood definition. On any fixed compact base and fixed compact radial set the upper rate of the supremum is at most the maximum of \(m\) on that base, by a finite covering with arbitrarily small tolerance. The corresponding fact after multiplication by \(e^{-T L_j}\), where holomorphic \(L_j\) converge locally uniformly to \(L\), holds with \(m-\Re L\).

### Inversion with holomorphic base loss

We record an estimate used twice. Take \(G=e^{-T L_j}V\) with \((L_j)_x\) bounded away from zero on a slightly enlarged base disk, the \(L_j\) and their first two derivatives uniformly bounded there. Below \(L=L_j\) in all finite-index differential equations. Then
\[
 \begin{split}
 \mathcal A G&=2 L_x G_\rho+(k^2h+\rho^{-2}L_z^2)G,\\
 \mathcal A G&=-\frac{2}{T}G_{\rho x}
    -\frac{1}{\rho^2}\left(\frac{2L_z G_z+L_{zz}G}{T}
                               +\frac{G_{zz}}{T^2}\right)=:\mathcal R G .
 \end{split}                                                        \tag{6}
\]
Use a fixed closed convex log disk containing the required values of both graphs in its interior. We can enlarge the disk by any fixed amount in advance. The solution with value one at \(\ell_1\) of the homogeneous radial equation is
\[
 H(\rho,Q)=\exp\left\{-\frac{k^2 h}{2 L_x}(\rho-f_1)
             +\frac{L_z^2}{2 L_x}(\rho^{-1}-f_1^{-1})\right\}.
 \tag{7}
\]
Both \(H\) and its inverse are bounded on the disk. Use the norm \(\|G\|=\sup(|G|+|G_\rho|)\) over the base and this log disk. Inverting \(\mathcal A\) with zero graph value maps a bounded holomorphic right hand side to a function of bounded norm with a uniform constant. Indeed divide by \(2L_x H\), integrate in \(d\rho=e^\lambda d\lambda\) along a straight log segment from \(\ell_1\), and multiply by \(H\). The equation controls its first radial derivative. Write \(\mathcal K=\mathcal A^{-1}_0\mathcal R\). By Cauchy in the base, losing a width \(\delta\le1\) of each base radius and none in the radial disk gives
\[
 \|\mathcal K G\|_{\rm smaller}
 \le C\left((T\delta)^{-1}+(T\delta)^{-2}\right)\|G\|_{\rm larger}.
 \tag{8}
\]
In particular, putting \(H_0=H\,G(\ell_1,Q)\), we have
\[
 G=\sum_{q=0}^{N-1}\mathcal K^q H_0+\mathcal K^N G.                 \tag{9}
\]
For a total base margin \(r\le1\), choose \(N=\lfloor c_0 T r\rfloor\) with \(c_0>0\) sufficiently small. Splitting the margin evenly makes (8) cost at most \(1/2\) at each step. The last term costs \(O(e^{-c_1 T r})\|G\|_{\rm larger}\) for a fixed \(c_1>0\), while the sum costs at most twice the larger norm of \(H_0\). Constants can be made uniform for all small \(r\) when the coefficient and log-disk bounds hold on one fixed neighborhood. For any fixed positive total margin the sum minus \(H_0\) has norm \(O(1/T)\|H_0\|_{\rm larger}\) if \(c_0\) is further decreased. Use half the margin for the first application of (8) and the rest for the remaining geometric estimate. Upper rates for the starting norm including the radial derivative are bounded by those for values on a slightly enlarged log disk by Cauchy.

### Obtaining an open rate equality from two points

This step is unnecessary if open disks of rate equality are given directly. Write \(\phi=\Re(\epsilon P)\). At a point \(Q_0\) with \(m(Q_0)>\phi(Q_0)\), every smooth real upper test \(\Psi\) for \(m\) there must satisfy \(\Psi_x(Q_0)=0\) in the Wirtinger convention. Indeed if it did not, let \(L\) be the complex affine function with real part the first-order Taylor polynomial of \(\Psi\) at \(Q_0\), and apply (9) with \(L_j=L\). On a closed bidisk of small radius \(r\) there,
\[
 m-\Re L\le C r^2,\qquad \phi-\Re L\le-\gamma<0
\]
with \(\gamma\) independent of small \(r\). The first bound controls the upper rate of the starting norm. The second controls that of \(H_0\) by (3). Apply (9) with margin \(r/2\). For \(r\) small enough the upper rate on the smaller bidisk is strictly negative, contradicting \(m(Q_0)-\Re L(Q_0)=0\). The log disk is fixed and can contain \(|\lambda|\le1\).

For a constant \(l\), on a product region where \(\phi<l\) the function \(v=\max(m,l)\) consequently is locally independent of \(x\). Indeed every upper test for \(v\) has zero \(x\) derivative, using the constant lower bound at points with \(v=l\). To verify the implication, in a closed subproduct maximize \(v(Q)-A|Q-P'|^2\) over \(Q\), with \(P'\) in a strictly smaller product. For large \(A\) all maximizing \(Q\) are interior and the upper test forces \(Q_x=P'_x\) where subscripts here denote coordinate projections. Changing only the \(x\) coordinate of \(P'\) by \(b'\) changes the maximum by at most \(A|b'|^2\) in either direction, by using the previous maximizer. Subdivision gives constancy along segments, and passage to \(A\to\infty\) gives the assertion by upper semicontinuity. In particular \(m\le l\) propagates along every connected \(x\)-path in \(\{\phi<l\}\) from any starting point with \(m\le l\).

Choose the section and points \(b,c\) of (4). Join them by a compact path in the section. The function \(P\) is nonconstant along that section since \(\phi(b)\le m(b)<\phi(c)\). Choose a level \(l\) strictly between \(\max(0,m(b))\) and \(\phi(c)\) avoiding values at critical points of the section, a countable set. Let \(q\) be the first contact along the path with \(\phi=l\). Near \(q\) the coordinates \((\epsilon P,z)\) are holomorphic coordinates. Stop the path just before contact, at a point \(q'\) inside a small such coordinate product, with \(\phi(q')<l\). The stopped compact path has maximum strictly below \(l\). Choose \(l'<l\) strictly larger than this maximum and \(m(b)\). The path, shifted slightly in \(z\) holding its \(x\) coordinates fixed, is still in \(\{\phi<l'\}\), with \(m<l'\) at its start by upper semicontinuity. Thus \(m\le l'\) at its endpoint. For any nearby target \(Q\) around \(q\) with \(\phi(Q)>l'\), in the section at its \(z\) join that endpoint to \(Q\) by a straight segment in the \(\epsilon P\) coordinate. For each \(l''>\phi(Q)\) the whole segment lies in \(\{\phi<l''\}\), so \(m(Q)\le l''\). Letting \(l''\downarrow\phi(Q)\) proves \(m=\phi\) there. This supplies an open disk for each sign, with \(P_x\ne0\).

### Propagating each relation to the other sector

Join smaller open disks of equality for the two signs by a compact path avoiding \(P_x=0\) in \(D\). This is possible since the zero set of a nonzero holomorphic function does not disconnect a connected complex domain. For example one may take a finite chain of balls and connect points off that set in each by complex lines, detouring around discrete zeros. Work on a connected relatively compact open neighborhood of that path and the small disks, with a fixed extra base margin on which \(P_x\ne0\). On these compact sets \(P_{j,x}\) stays separated from zero. Also \(|\alpha_j|\) stays separated from zero since \(P_{j,x}=ik\alpha_j f_{1,x}+O(1/T)\) and \(f_{1,x}\) is bounded. Fix a log disk containing both graphs with a generous interior margin, in particular including their translates by the finitely many \(2\pi i\) multiples needed to bring one close to the other when \(f_1,f_2\) become close. The same choice will be used on both sectors. We may always shrink neighborhoods and disks while keeping a joining path.

Apply (6)–(9) using \(L_j=\epsilon P_j\). In this case
\[
 H_{0,\epsilon}=e^{\ell_1/2} H_\epsilon,\qquad H_+ H_-=1.
\]
The last identity is exact since changing sign negates both exponents in (7). Take one \(N=\lfloor cT\rfloor\) with \(c>0\) sufficiently small, and form
\[
 B_\epsilon=\sum_{q=0}^{N-1}\mathcal K_\epsilon^q H_{0,\epsilon}.
\]
These are holomorphic on the full neighborhood under consideration and satisfy \(B_\epsilon=H_{0,\epsilon}+O(1/T)\) there in the stated norm. Indeed use (8) on finitely many base disks with fixed margins. The construction of each coefficient by radial integration is the same on overlaps. On an open disk strictly within the equality sector of that sign, (9) gives
\[
 G_\epsilon=B_\epsilon+O(e^{-\eta T}),\qquad
 G_\epsilon=e^{-T\epsilon P_j}V_{\epsilon,j},\quad\eta>0                \tag{10}
\]
in norm, using a slightly larger equality disk on which the upper rate is zero. No estimate of this quality for the actual normalized correction on the other sector is asserted.

Put \(\Delta=f_2-f_1\). Define a holomorphic logarithm on the joining neighborhood by
\[
 D_\epsilon=
   (\ell_1-\ell_2)/2
   +\log H_\epsilon(f_2,Q)
   +\log\left(B_\epsilon(\ell_2,Q)/H_{0,\epsilon}(\ell_2,Q)\right).
 \tag{11}
\]
Here the first logarithm is the explicit exponent of (7) and the second is the branch near zero of the log of a number near one. Thus \(D_\epsilon=O(1)\) and \(\exp D_\epsilon=e^{-\ell_2/2}B_\epsilon(\ell_2,Q)\). On the small equality disk, by (3) and (10),
\[
 \epsilon ik\alpha_j T\Delta-D_\epsilon-2\pi i N_\epsilon
                   =O(e^{-\eta T}),                                  \tag{12}
\]
for an integer \(N_\epsilon\) constant on that disk, of size \(O(T)\). Indeed the ratio of exponentials is exponentially close to one and the disk is connected. On the joining neighborhood the left side is holomorphic and bounded by \(C T\). By the three-circles inequality along a fixed finite chain of overlapping base balls, (12) holds on a common smaller open disk, with some possibly smaller positive \(\eta\), for **both** signs. One can take this disk in the original equality region of the plus sign. For detail, from a small concentric ball of exponential smallness, use a larger ball of the polynomial bound to pass to an intermediate radius. The inequality follows on complex lines through the center and the exponent remains strictly positive at each fixed step. Balls with suitably close successive centers inside a compact connecting path give the claimed finite propagation. The loss in the exponent is harmless.

### Periods and the separation of the roots

Adding (12) and exponentiating on this disk gives
\[
  1+O(e^{-\eta T})
     =\frac{f_1}{f_2}
          \prod_{\epsilon=\pm1}
          \frac{B_\epsilon(\ell_2,Q)}{H_{0,\epsilon}(\ell_2,Q)} .        \tag{13}
\]
The leading factors \(H_\epsilon\) have canceled but the ratio of the two radial coordinates remains. It follows first that \(\Delta=O(1/T)\). We need a sharper estimate because a change of sheet at just this scale could compensate a half period.

Uniformly on a smaller fixed neighborhood, by the same norm estimate (8),
\[
 B_\epsilon=H_{0,\epsilon}+\mathcal K_\epsilon H_{0,\epsilon}
                         +O(T^{-2}).
\]
Allocate two fixed margins to the first two applications of \(\mathcal K\), then use the geometric estimate for the remaining terms, choosing \(c\) small enough from the outset. In the single correction we may discard the term involving \(G_{zz}/T^2\) at cost \(O(T^{-2})\). We show the retained correction divided by \(H_0\) is single-valued in \(\rho\). Below write \(L=\epsilon P_j\) and
\[
 H_0=C(Q)e^{a'\rho+b'/\rho},\qquad
 a'=-\frac{k^2 h}{2L_x},\qquad b'=\frac{L_z^2}{2L_x}.
\]
After factoring out \(-1/(2T L_x)\) the integral for that quotient uses the differential
\[
 \left(2\frac{(H_0)_{\rho x}}{H_0}
        +\rho^{-2}\left(2L_z\frac{(H_0)_z}{H_0}+L_{zz}\right)\right)d\rho .
\]
The coefficient is a Laurent polynomial. Its residue equals
\[
 2(a' b'_x-b'a'_x+L_z a'_z)=0 .
\]
Indeed \(a' b'_x-b'a'_x=a' L_z L_{zx}/L_x\), whereas \(L_z a'_z=-a' L_z L_{xz}/L_x\). This cancellation holds also when \(L_z=0\). Hence the primitive is single-valued and normalized to vanish at \(f_1\), with uniformly bounded derivative near that value before the \(1/T\) prefactor. Evaluating along either log path to the second graph now gives
\[
 \frac{B_\epsilon(\ell_2,Q)}{H_{0,\epsilon}(\ell_2,Q)}
       =1+O(|\Delta|/T+T^{-2}) .
\]
By (13), \(\Delta=O(T^{-2})\). In (12) the incident displacement thus tends to zero, and \(H_\epsilon(f_2,Q)=1+O(|\Delta|)\). We obtain \(e^{(\ell_2-\ell_1)/2}\to1\) uniformly on a small connected disk. For all large indices the markings therefore agree along the short segment in \(\rho\) between \(f_1\) and \(f_2\).

Finally use (10) on that disk in the plus sector. The actual \(G_+\) has bounded radial derivative there. Using the period \(4\pi i\) when necessary, comparison along the short segment and (3) give
\[
 \left|e^{ik\alpha_j T\Delta}-1\right|\le C|\Delta| .
\]
Indeed the two square roots on this short determination differ by \(O(|\Delta|)\) and are bounded away from zero. Since \(|\alpha_j|\) stays separated from zero and \(T\Delta=O(1/T)\), the left side is at least \(c' T|\Delta|\) for a fixed \(c'>0\). Hence \(f_1=f_2\) throughout that disk and the lifts agree modulo \(4\pi i\). By the identity theorem this holds on \(D\), a contradiction. \(\square\)
