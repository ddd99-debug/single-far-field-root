# Actual axial oblate fields have a nonzero focal-disk value jump

Worker stage11r2b, continuation round26. execution_backend: PHAROS.
Status: AUTHOR_UNVERIFIED. This is one complete author theorem, with no
fact_submit and no new accepted fact. The exact C142 continuation and its
fixed-obstacle estimates are reused at their original reviewed scope.

## Fixed physical field and coordinates

Fix the original \(k>0\), \(d\in\mathbb S^2\), and the coefficient-one
incident field \(p(x)=e^{ikd\cdot x}\) before choosing a reference.
For arbitrary \(c\in\mathbb R^3\), focal radius \(a>0\), and shape
parameter \(s>0\), put \(y=x-c\), \(y_\parallel=y\cdot d\), and

\[
 A=\left\{x:
 \frac{|y-y_\parallel d|^2}{a^2(1+s^2)}
 +\frac{y_\parallel^2}{a^2s^2}<1\right\},\qquad
 K=\{c+y:y\cdot d=0,\ |y|\le a\}.                     \tag{1}
\]

Thus \(A\) is any genuine oblate spheroid whose symmetry axis is
parallel to \(d\). Write \(K^\circ=\{c+y:y\cdot d=0,\ |y|<a\}\)
for the relative interior of its focal disk. Let \(U_A=p+s_A\) be its actual sound-soft total
field, with outgoing scattered field \(s_A\), and let \(H_A\) be its
C142 single-valued real analytic Helmholtz continuation to
\(\mathbb R^3\setminus K\). C142 identifies this continuation with
the actual original-plane field on the complete exterior of \(A\).

Choose any orthonormal \(e_1,e_2,d\), and write \(q=ka\), \(t=qs>0\).
The real oblate coordinates, with ordinary sphere charts at the axes,
are

\[
 X(\xi,\eta,\phi)=c+a\left[
 \sqrt{1+\xi^2}\sqrt{1-\eta^2}
 (e_1\cos\phi+e_2\sin\phi)+\xi\eta d\right],
 \quad \xi>0,\quad -1\le\eta\le1.                       \tag{2}
\]

The reference wall is \(\xi=s\). Define the complete real orthonormal
basis \(S_n\), \(n=0,1,\ldots\), in \(L^2((-1,1),d\eta)\) by the
smooth axisymmetric realization of

\[
 -((1-\eta^2)S_n')'+q^2(1-\eta^2)S_n=\Lambda_n S_n,
 \quad \int_{-1}^1 S_nS_m=\delta_{nm},                  \tag{3}
\]

with eigenvalues in increasing order. The sign of each \(S_n\) is
arbitrary; every expression below is invariant under that sign choice.
Let \(O_n\) be the outgoing solution of

\[
 ((1+\xi^2)O_n')'+[q^2(1+\xi^2)-\Lambda_n]O_n=0,
 \quad O_n(\xi)=\frac{e^{iq\xi}}{\xi}(1+O(\xi^{-1}))
 \quad(\xi\longrightarrow+\infty),                    \tag{4}
\]

where the asymptotic also includes
\(O_n'=e^{iq\xi}(iq/\xi+O(\xi^{-2}))\). These big-O constants
may depend on the fixed mode; no uniform mode estimate is asserted by
this asymptotic definition. Set

\[
 b_n=\int_{-1}^1 e^{it\eta}S_n(\eta)\,d\eta,
 \qquad r_n(\xi)=O_n(\xi)/O_n(s).                      \tag{5}
\]

## Complete face formula and quantitative certificate

The eigenfunctions have exact parity
\(S_n(-\eta)=(-1)^nS_n(\eta)\). Each \(O_n\) continues analytically
through \(\xi=0\) as a solution of the regular equation (4), and

\[
 (1+\xi^2)\operatorname{Im}(\overline{O_n}O_n')=q
 \quad(\xi\ge0).                                      \tag{6}
\]

In particular \(O_n(0)\), \(O_n'(0)\), and \(O_n(s)\) are all nonzero.
The complete actual field is

\[
 H_A(X(\xi,\eta,\phi))
 =e^{ikd\cdot c}\left[e^{iq\xi\eta}
              -\sum_{n=0}^{\infty} b_nr_n(\xi)S_n(\eta)\right].
                                                               \tag{7}
\]

The sum in (7) and every fixed derivative converge normally on a
complex neighborhood of \([0,s]\) in the \(\xi\)-plane times every
compact subset of the complex \(\eta\)-plane. This is convergence in
the separated coordinates; it does not assert an ambient continuation
through the physical focal rim.

For a disk point
\(y_\eta=c+a\sqrt{1-\eta^2}(e_1\cos\phi+e_2\sin\phi)\),
\(0<\eta<1\), the two one-sided physical traces from the \(+d\) and
\(-d\) sides exist and their difference is

\[
 J(\eta):=H_A^+(y_\eta)-H_A^-(y_\eta)
  =-2e^{ikd\cdot c}\sum_{n\ \mathrm{odd}}
                  b_n r_n(0)S_n(\eta).                \tag{8}
\]

This formula extends to an entire odd function of \(\eta\), and

\[
 \sum_{n\ \mathrm{odd}}|b_n|^2
 =B(t):=1-\frac{\sin(2t)}{2t}>0,
 \qquad
 \int_{-1}^1|J|^2
 =4\sum_{n\ \mathrm{odd}}|b_nr_n(0)|^2>0.              \tag{9}
\]

These identities retain all modes. Individual coefficients may vanish.
No prescribed first mode, generic-frequency assumption, or finite-mode
approximation is used.

Here is a fixed-data lower bound. The proof gives finite constants
\(C_I,B_I,C_R,H_R,C_S\ge1\), depending only on \(q,s\), such that

\[
 |b_n|\le C_I B_I^n/n!,\quad
 |r_n(0)|\le C_R(n+1)H_R^n,\quad
 \sup_{|\eta|\le2}|S_n(\eta)|\le C_S(n+1)6^n.          \tag{10}
\]

Choose an integer \(N\ge1\) satisfying

\[
 C_I^2e^{2B_I}\frac{B_I^{2N+2}}{((N+1)!)^2}
 \le B(t)/2.                                          \tag{11}
\]

Such an \(N\) exists. Define the strictly positive finite-mode flux
bound and the resulting whole-jump mass bound by

\[
 \beta_N=\min_{\substack{1\le n\le N\\n\ \mathrm{odd}}}
 \frac{q^2}{|O_n(s)|^2|O_n'(0)|^2},\qquad
 L_* =\beta_N B(t)>0.                                 \tag{12}
\]

Then \(\int_0^1|J|^2\ge L_*\). For an explicit analytic majorant put

\[
 T=6B_IH_R,\qquad
 M=\max\{1,,2C_IC_RC_S(T^2+3T+1)e^T\},
 \quad \epsilon=\min\{1/4,L_*/(8M^2)\},
 \quad \gamma=\sqrt{L_*/2},\qquad
 h=\min\{\epsilon/2,\gamma/(2M)\}.                    \tag{13}
\]

There is \(\eta_0\in[\epsilon,1-\epsilon]\) such that
\(|J(\eta)|\ge j_*:=\gamma/2>0\) on
\([\eta_0-h,\eta_0+h]\). Consequently the open annulus

\[
 P=\{y_\eta:\eta_0-h<\eta<\eta_0+h,\ 0\le\phi<2\pi\}
 \Subset K^\circ                                      \tag{14}
\]

satisfies

\[
 |P|=4\pi a^2\eta_0h>0,\qquad
 \int_P|H_A^+-H_A^-|^2dS\ge |P|j_*^2.                 \tag{15}
\]

Here \(P\Subset K^\circ\) uses the topology of the disk plane.
The annulus stays away from the focal rim and the center.

Two concrete quantitative consequences are included. First, any pair
of continuous traces \(h_+,h_-\) on \(\overline P\) satisfying
\(\|h_\pm-H_A^\pm\|_\infty\le j_*/4\) has jump at least
\(j_*/2\) everywhere on \(P\). This is a conditional trace stability
statement, not the production of traces for perturbed obstacles.
Second, for all sufficiently small \(\delta>0\), any
\(v\in H^1(P\times(-\delta,\delta))\) with top and bottom traces
\(H_A(y+\delta d)\) and \(H_A(y-\delta d)\) obeys

\[
 \int_{P\times(-\delta,\delta)}|\partial_d v|^2
 \ge \frac{|P|j_*^2}{8\delta}.                        \tag{16}
\]

The product in (16) is the physical normal cylinder. This is a bound
on an attempted filling across the disk, not an assertion of a
nonintegrable edge energy of \(H_A\) on its deleted-disk domain.

## Main nonextension conclusion and exact scope

For every parameter choice in (1), \(H_A\) has no ambient \(H^1\)
extension across \(K\): if \(V\subset\mathbb R^3\) is any bounded
open neighborhood of \(K\), there is no
\(v\in H^1(V;\mathbb C)\) that equals \(H_A\) almost everywhere
on \(V\setminus K\). In particular there is no ambient
\(H^1_{\rm loc}(\mathbb R^3)\) extension of this continuation.

There are no exceptional allowed \(k,a,s,c\). The excluded limits
\(k=0\), \(a=0\), or \(s=0\) are not covered by a uniform positive
constant. No conclusion about arbitrary incidence or a perturbed
oblate family is asserted. Exact oblate uniqueness remains C142's
historical theorem. The new author claim is the independently needed
actual-field jump and ambient nonextension certificate, with (15)–(16).
