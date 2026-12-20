# A finite smooth-wall jet test from one far field and a proposed source ball

## Statement

Use the original three-dimensional smooth sound-soft experiment with prescribed \(k>0,\ d\in S^2\), unit incident plane \(p=e^{ikd\cdot x}\), and full complex FF4 \(F\). Fix a proposed closed source ball \(K_0=\bar B(c,R_0)\). Fix a test curve at \(b\) with orthogonal unit directions \(u,v\),
\[
 \gamma(s)=b+\ell(s)v+g(s)u,\qquad g(0)=\ell(0)=g'(0)=0,\quad \ell'(0)\ne0.
\]
Its real analytic coefficients extend along the imaginary half axes with \(\ell(\pm it)=\pm iT(t)\), \(g(\pm it)=G(t)\), where \(T\ge0,\ G\to+\infty,\ \limsup T/G<1\). Let \(W\) be the union in \(b+v^\perp\) of the circles of radius \(T(t)\) about \(b+G(t)u\); a zero-radius circle is its center. Assume \(W\cap K_0=\varnothing\). This applies in particular to the parabolic and elliptic regions (3) and (4) of formal-meridians-of-a-smooth-wall-and-focal-regions-met-by-every-source.md.

Suppose \(F\) has any compact distributional representative in \(K_0\). The single measured column and the displayed geometry yield a finite integer \(N\), a radius \(r>0\), and a number \(\epsilon>0\) with the following property. Let \(D\) be any original realization of \(F\) with \(b\in\partial D\), \(\nu_D(b)=u\), and its open outward normal ray in its own fluid. Write its smooth normal section at \(b\) as \(b+xv+\beta(x)u\). Then
\[
 \sum_{j=0}^N \frac{r^j}{j!}
   \left|\frac{d^j}{ds^j}\{\beta(\ell(s))-g(s)\}_{s=0}\right|
 \ \ge\epsilon.                                                     \tag{1}
\]
No bounds on any derivative of \(\partial D\) are needed. In particular even finite-order contact with the test curve can exclude the proposed inner body. The unknown inner body can have any topology, and the two materials can intersect and have disconnected common fluid. For fixed geometry and \(k\) in a compact positive band, one choice of \(N,r,\epsilon\) works for every unit plane direction and every column having a representative in \(K_0\) whose reconstructed exterior Cauchy norm on the specified enclosing sphere below is at most a given \(L_0<\infty\).

## Proof

The set \(W\) is closed since \(G-T\to+\infty\); it contains the entire outward normal ray including \(b\) since \(G+T\) is continuous from zero to \(+\infty\). Choose \(R>R_0\) so that \(\bar B(c,R)\) still misses \(W\). Compute the outgoing trace \(a\) and its radial derivative \(q\) on \(S=\partial B(c,R)\) from \(F\). For orthonormal spherical harmonics, take the coefficients \(f_{lm}\) of \(e^{ikc\cdot\theta}F(\theta)\). At \(c+\rho\omega\) the outgoing field has expansion
\[
 \frac{k}{4\pi}\sum_{l,m}i^{l+1} f_{lm}h_l^{(1)}(k\rho)Y_{lm}(\omega).
\]
The factor follows from \(h_l^{(1)}(t)\sim(-i)^{l+1}e^{it}/t\) at fixed \(l\). The field and its derivatives converge on \(S\) since a representative is supported in the strictly smaller ball. Use this formula and its radial derivative at \(R\). Put \(L=\|a\|_{L^1(S)}+\|q\|_{L^1(S)}\); upper bounds from the corresponding computed \(L^2\) norms also suffice. Green's exterior representation is a double and a single layer on \(S\) with these traces. For upper bounds, only the absolute values of those two kernels enter. Near \(b\), write \(U=p+s_F\) for this analytic exterior germ. Rellich and continuation along the free normal ray imply that it agrees on the local exterior side of each proposed true wall with its actual field. Hence \(U(b+xv+\beta(x)u)=0\) for real \(x\) near zero. No continuation through the competing material away from this patch is used.

Use the branches of \(\sqrt{(\gamma(s)-y)^2}\) continued from \(b\) for \(y\in S\). On both imaginary rays and their compact portions these roots are uniformly regular locally, since \(S\cap W=\varnothing\). Uniformly for \(y\in S\), the real part of the squared distance is \(\ge c_1G^2\) and its imaginary part is \(O(G)\) on the two tails. Hence both single- and double-layer kernels there are bounded by \(C/G\), on either determinations. For the latter use \(\partial_y\sqrt{(\gamma-y)^2}=-(\gamma-y)/\sqrt{(\gamma-y)^2}\), uniformly bounded. These inequalities can be read off by expanding the square on the known sphere. Choose \(t_*>0\) far enough out that on both endpoints the maximum absolute value of the two kernels, times \(L\), is at most \(1/2\). Choose the sign for which \(|p(\gamma(\pm it_*))|\ge1\). Then \(|U(\gamma(\pm it_*))|\ge1/2\). For a uniform class use \(L_0\), and estimates at the largest wavenumber in the band. The choice of sign is the only dependence here on the direction \(d\), and later bounds may use the worse of the two paths.

Choose \(r>0\) small enough that the closed complex \(5r\)-neighborhood of each parameter segment \([0,\pm it_*]\) lies inside a holomorphic parametrization tube of that segment and all the squared distances to \(S\) stay nonzero there. Equivalently take one simply connected narrow tube on each path, on its continued parameter sheet. This is possible by nonvanishing on the compact real-parameter path and compactness of \(S\). Near zero also choose \(a_0>0\), reducing \(r\) if needed, so that for \(|s|\le 2r,\ |w|\le a_0\), the point \(\gamma(s)+wu\) has all squared distances to \(S\) nonzero. Choose \(M\ge1\) bounding \(h(s)=U(\gamma(s))\) on the closed \(4r\)-tubes and \(H(s,w)=U(\gamma(s)+wu)\) on this bidisk. Such a bound is the maximum bound of the incident plane, plus \(L\) times the maximum of the two kernel bounds on these compact sets over \(y\in S\). Absolute values can be bounded on both signs of each root. All choices thus require only the given geometry and the one column or the stated uniform Cauchy bound. The plane contribution uses \(\exp(k|\operatorname{Im}z|)\).

Divide the chosen segment into \(J=\lceil t_*/r\rceil\) steps, each of length at most \(r\). On each disk around a step center, Hadamard's three-circles theorem at \(r,2r,4r\) bounds the middle maximum by the geometric mean of the two end maxima. The next disk of radius \(r\) lies in the current disk of radius \(2r\). Since the last center has modulus at least \(1/2\), iteration backwards gives
\[
 \max_{|s|\le r}|h(s)|\ \ge\ \eta,\qquad
 \eta=M(2M)^{-2^J}>0 .
\]
Choose \(N\) so that \((4/3)M4^{-(N+1)}\le\eta/2\). This bounds the Taylor tail on the disk of radius \(r\) by Cauchy's inequality on the disk of radius \(4r\). For a Taylor polynomial write \(\|P\|_{r,N}=\sum_{j=0}^N |[s^j]P|r^j\), a submultiplicative norm in the truncated power-series algebra. We obtain \(\|h\|_{r,N}\ge\eta/2\).

Let \(\delta(s)=\beta(\ell(s))-g(s)\) for real \(s\); its constant term is zero. The exact wall identity gives the formal equality \(H(s,\delta(s))=0\bmod s^{N+1}\) by ordinary smooth differentiation, valid also for a nonanalytic wall. The coefficients \(A_j(s)=[w^j]H(s,w)\) obey \(\|A_j\|_{r,N}\le2M a_0^{-j}\) by the bidisk Cauchy estimates. If \(x=\|\delta\|_{r,N}\le a_0/2\), truncated substitution yields
\[
 \|h\|_{r,N}\le \sum_{j=1}^N2M (x/a_0)^j\le4Mx/a_0 .
\]
Thus \(x\ge a_0\eta/(8M)\); the same bound holds when \(x>a_0/2\). Taking \(\epsilon=a_0\eta/(8M)\) proves (1) including its uniform version.
