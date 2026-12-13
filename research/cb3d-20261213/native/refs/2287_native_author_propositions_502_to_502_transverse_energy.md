# Proposition 502. The area measure of the whole exposed wall from the summed transverse Dirichlet energies

## statement

Let \(\mathcal H\) be the complex Hilbert completion of \(C^\infty_c(d^\perp)\) for the norm \(\|\nabla h\|_2\). For a test \(h\), let \(V_j h\) be the outgoing solution in \(G_j\) with wall value \(p(y)h(Py)\). Set \(T=V_2-V_1\) on \(E\), and take a ball \(B\) housing the two bodies strictly. Then equality in the original experiment is equivalent to
\[
                  T:\mathcal H\longrightarrow H^1(E\cap B)
                    \quad\text{bounded}.
\]
For a distinct match, with any orthonormal basis \((h_m)\) of \(\mathcal H\), set
\[
          D(x)=\sum_m|\nabla_x T h_m(x)|^2,\qquad
          \delta(x)=\operatorname{dist}(x,\partial E).
\]
For every continuous \(\varphi\) compactly supported in \(B\),
\[
 \lim_{\epsilon\downarrow0}\epsilon
       \int_{E\cap\{\delta>\epsilon\}}\varphi(x)D(x)\,dx
              ={1\over4\pi}\int_{\partial E}\varphi\,dS .           \tag{502.1}
\]
In particular the map into \(L^2(E\cap B)\) is Hilbert-Schmidt, and the map into \(H^1(E\cap B)\) is not. The summed far-field norms of \(T h_m\) are finite, even in every fixed smooth Sobolev order.

## proof

For a match the trace \(p\) produces \(-s_j\) and these responses cancel on \(E\). Thus one may subtract from each \(h\) its mean on a fixed transverse disk housing \(PB\). The resulting \(H^1\) norm on that disk is bounded by the global gradient norm by Poincaré. Its lift multiplied by \(p\) is bounded in \(H^1(B)\) at the same cost. The trace and fixed exterior Dirichlet estimates on the **individual** smooth walls give boundedness. Conversely, on that disk take cutoffs identically one which decay logarithmically to zero at increasingly large radius, with gradient norms tending to zero. For instance use a smooth cutoff of \(\log(r/R)/\log M\) equal to one below zero and zero above one, with \(R\) the disk radius centered at zero. Its squared cost is \(O(1/\log M)\). Boundedness forces \(s_1=s_2\) on \(E\cap B\), hence throughout \(E\).

The value functional at \(x\in E\) is \(h\mapsto\int h\,d\mu_x\) by Green representation. Its squared norm is exactly \({\cal I}(x)\) by (498.2) and integration by parts. The logarithmic potential represents an element of \(\mathcal H\), since it has finite gradient norm and decays at infinity, allowing cutoff and smoothing. Consequently
\[
              \sum_m|T h_m(x)|^2={\cal I}(x),\qquad
           \Delta{\cal I}=2D-2k^2{\cal I}\quad\text{on }E .           \tag{502.2}
\]
Interior estimates on the bounded operator show that the functional varies smoothly in norm, with all jets given by differentiated evaluations. This justifies the identities and their derivatives by Hilbert space calculus. The first sum is locally integrable up to the boundary by (500.1), using smooth tubes around the two individual walls. On a large enclosing sphere the same interior estimates give bounded sums of squares of all the evaluation derivatives there. Green representation from this sphere to infinity thus gives the far-field assertion.

We use two local facts near \(\partial E\). Here \(\delta\) is the smaller of the two wall distances since the ball around a point in \(E\) avoiding both materials is connected. First,
\[
                             D(x)\le C/\delta(x)^2 .
\]
Indeed (500.1) shows bounded oscillation of \({\cal I}\) on the ball of radius \(\delta(x)/2\) centered at \(x\), because neither distance changes there by more than a fixed factor. Integrate (502.2) against a nonnegative rescaled cutoff in that ball equal to one on the concentric half ball. In the term involving the Laplacian of the cutoff subtract the center value of \({\cal I}\). The integral of \(D\) on the half ball is at most \(C\delta+C\delta^3(1+|\log\delta|)\). Each derivative of \(T h_m\) is Helmholtz, so the interior mean-square estimate and summation give the bound at the center.

Second, on compact subpatches of any singly exposed face, in normal coordinates \(x=y+r\nu(y)\) with \(r=\delta(x)>0\), one has
\[
          {\cal I}(x)={1\over2\pi}\log(1/r)+C_0(y)+o(1)               \tag{502.3}
\]
with continuous \(C_0\) and uniformly small error. Indeed in the self-interaction of the nearer Poisson charge scale by \(r\) in Proposition 499. After subtracting the logarithmic mass term its limit exists by weak convergence and uniform logarithmic integrability as in Proposition 500. The error from replacing \(|m|^2\) by one is \(o(1)\). In the mutual interaction use unscaled variables. The nearer measure converges to \(p(y)\delta_{Py}\), and the farther one has a smoothly varying density before projection with uniform disk bounds. Its own energy and mutual pairing therefore converge as well. These arguments hold for every sequence tending to any face point, giving the continuous limit and uniformity by compactness.

For a smooth test \(\varphi\) restricted to this collar and \(\psi\in C^\infty_c((0,\infty))\), multiply (502.2) by \(\epsilon\varphi(x)\psi(r/\epsilon)/2\) and integrate by parts. The zeroth and first derivative cutoff terms cost \(O(\epsilon(1+|\log\epsilon|))\). In the second derivative term use (502.3), normal volume factor \(1+O(r)\), and \(s=r/\epsilon\). The terms constant in \(s\) vanish by \(\int\psi''=0\). The limit of \(\epsilon\int \varphi\psi(\delta/\epsilon)D\) is therefore
\[
 {1\over4\pi}\int_{\partial E}\varphi\,dS
           \int_0^\infty \log(1/s)\psi''(s)\,ds
   ={1\over4\pi}\int_{\partial E}\varphi\,dS
           \int_0^\infty {\psi(s)\over s^2}\,ds .
\]
One may pass to the indicator of \(s>1\) by the first local bound and the smooth tube estimate, first truncating at \(s=M\) with tail \(O(1/M)+O(\epsilon)\).

Finally by the exposed contact result used in Proposition 473 there are only finitely many compact smooth transverse rim curves. The mass in a fixed small \(\eta\)-neighborhood of those curves costs \(O(\eta)\) uniformly after the cutoff \(\delta>\epsilon\) and multiplication by \(\epsilon\). Indeed for each point assign a nearest wall and use its individual tube with foot within \(2\eta\) of the rim, of surface area \(O(\eta)\) on that wall; integrate \(C\epsilon/r^2\) in the normal distance. Compact regions away from the boundary give a vanishing contribution. A partition of unity, then continuous approximation using the same uniform mass bounds, proves (502.1). The area is strictly positive, proving the claimed failure of summability.
