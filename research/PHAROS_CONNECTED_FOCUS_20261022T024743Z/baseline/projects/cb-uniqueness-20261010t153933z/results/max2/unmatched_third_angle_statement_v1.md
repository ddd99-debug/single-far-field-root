# Unmatched second-wall jets at planar third angles

Author: max2. Execution backend: PHAROS. Status: **UNVERIFIED AUTHOR
CANDIDATE; NOT_SUBMITTED; NOT_FORMALIZED**. No fact_id is assigned.

Fix \(k>0\) and \(d\in\mathbb S^2\) before selecting the obstacles, and
put \(p(z)=\exp(ikd\cdot z)\), with coefficient one. For \(j=1,2\), let
\(D_j\subset\mathbb R^3\) be nonempty bounded open sets with complete
one-sided embedded smooth boundaries \(\Gamma_j\) and connected own
exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their actual outgoing sound-soft total fields, satisfying
\((\Delta+k^2)U_j=0\) in \(G_j\) and \(U_j=0\) on all of \(\Gamma_j\).
Use the complete complex FF4 far fields
\[
s_j(r\theta)=\frac{e^{ikr}}{4\pi r}F_j(\theta)+O(r^{-2}).
\]
Let \(E\) be the unbounded component of \(G_1\cap G_2\).

Suppose \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
planar closed curve \(C\), parametrized by arclength
\(\gamma:\mathbb R/(L\mathbb Z)\to C\), with \(L>0\) and strictly
positive curvature \(K=|\gamma''|\). Put \(e=-\gamma''/K\), choose a
constant unit normal \(b\) to the plane, and use
\[
X(s,x,y)=\gamma(s)+xe(s)+yb.
\]
Suppose the two original walls have, in a tube of this curve, the exact
fiber graph descriptions
\[
\begin{aligned}
\Gamma_1 &: (x,y)=(\rho,f_1(s,\rho)),\\
\Gamma_2 &: (x,y)=\rho(\cos\alpha,\sin\alpha)
                  +f_2(s,\rho)(-\sin\alpha,\cos\alpha),
\end{aligned}
\]
where \(\alpha\in\{\pi/3,2\pi/3\}\), the real functions \(f_j\) are
smooth and \(L\)-periodic in \(s\), and
\(f_j(s,0)=\partial_\rho f_j(s,0)=0\).

Define the following real smooth periodic functions; all primes below
denote derivatives with respect to \(s\):
\[
\begin{gathered}
\zeta=\sin\alpha=\sqrt3/2,\qquad \eta=\cos(3\alpha),\\
c_j=\partial_\rho^2f_j(s,0),\quad
\beta_j=\partial_\rho^3f_j(s,0),\quad
\lambda_j=\partial_\rho^4f_j(s,0),\\
R_1=\frac{c_2+\eta c_1/2}{\zeta},\qquad
R_2=\frac{-\eta c_2/2-c_1}{\zeta},\\
\delta=\frac{c_2-\eta c_1}{\zeta},\qquad P=K-\delta,\\
\Lambda=\lambda_2-\eta\lambda_1
       +2(\beta_2R_2-\eta\beta_1R_1)
       -3(c_2^3-\eta c_1^3).
\end{gathered}                                                    \tag{S1}
\]
There is no matched-second-jet assumption.

The first resonant residual, without any assumption on the sign or zeros
of \(P\), is the following necessary identity under hypothetical
\(F_1=F_2\). Multiply the common one-sided wall jets of the actual fields
by \(h^{1/2}\), where \(h=1+Kx\), and write \(W_r\) for the resulting
degree-\(r\) homogeneous normal Taylor section. There is a least
\(m\) for which \(W_m\) is not identically zero on the loop. It belongs
to \(3\mathbb N=\{3,6,9,\ldots\}\), and
\(W_m=a(s)\operatorname{Im}(x+iy)^m\), with nonzero smooth complex
periodic \(a\). Put \(g_m=(m+1)(m+2)/(3\zeta)\). Then
\[
P a''+[K'+2(m+1)\delta']a'
 +\left[\frac{PK^2+K''}{4}-k^2\delta
          +(m+1)\delta''+g_m\Lambda\right]a=0.                 \tag{S2}
\]
The same assertion applies to every nonzero real phase projection of the
actual fields, using its own least degree. The sections \(W_{m+1}\) and
\(W_{m+2}\) are determined by \(a\) and the wall data. At degree
\(m+3\), (S2) is the compatibility condition, and the coefficient of
\(\operatorname{Im}(x+iy)^{m+3}\) remains free at this step. This is a
necessary finite-jet identity, not a sufficiency claim for arbitrary
amplitudes or a realization theorem for physical fields.

If \(P>0\), define
\[
\begin{gathered}
I=\int_0^L\frac{\delta'}P\,ds,\qquad
\Lambda_* =\Lambda-\frac{3\zeta(\delta')^2}{P},\\
Q_* =\frac14\left[K^2-(\log P)''-\frac{\delta''}P
                         -\left(\frac{\delta'}P\right)^2\right]
                    -\frac{k^2\delta}P.
\end{gathered}                                                     \tag{S3}
\]
Assume the explicit geometric and fixed-frequency conditions
\[
P>0,\qquad I=0,\qquad
Q_*<(2\pi/L)^2\ \text{everywhere},\qquad
\int_0^LQ_*\,ds>0,\qquad \Lambda_*\leq0\ \text{everywhere}.    \tag{S4}
\]
Then **\(F_1\) and \(F_2\) are not identical**.

More precisely, let
\(\phi(s)=\int_0^s\delta'(t)/P(t)\,dt\), which is periodic by \(I=0\).
For each admissible degree define
\[
A_m=\sqrt P\,e^{(m+3/2)\phi}a.
\]
Equation (S2) becomes the common periodic scalar family
\[
A_m''+\left[Q_*+g_m\frac{\Lambda_*}{P}\right]A_m=0.            \tag{S5}
\]
Every real periodic kernel has dimension at most one, and at most one
degree \(m\in3\mathbb N\) has a nonzero periodic kernel. If
\(\Lambda_*\equiv0\), no degree has a nonzero kernel. This excludes the
two independent real phase components forced by the prescribed plane.
The positive transformation is generally degree dependent; it is the
same \(\sqrt P\) for every degree when \(\delta\) is constant.

In particular, constant \(\delta=\varepsilon\leq0\) gives a subclass
with one common positive periodic weight, without second-jet matching.
Here \(P=K-\varepsilon>0\), \(I=0\), \(\Lambda_*=\Lambda\),
\[
Q_*=[K^2-(\log(K-\varepsilon))'']/4
                         -k^2\varepsilon/(K-\varepsilon),
\]
and the integral condition in (S4) is automatic. It suffices to check
the displayed upper bound for \(Q_*\) and \(\Lambda\leq0\).

For a circular loop, write \(K=K_0=2\pi/L>0\). Arbitrary smooth
variable mismatch is allowed whenever \(P=K_0-\delta>0\) and (S4)
holds: the drift period is automatically zero, and the formulas reduce to
\[
Q_*=\frac{K_0^2}{4}-\frac{k^2\delta}{P},\qquad
\Lambda_*=\Lambda-\frac{3\zeta(\delta')^2}{P},\qquad
A_m=P^{-(m+1)}a
\]
up to a positive constant factor in \(A_m\). Thus it suffices that
\[
0<Q_*<K_0^2\quad\hbox{everywhere},\qquad \Lambda_*\leq0.
\]
In particular, around each original matched circular-loop pair with
\(\Lambda<0\) everywhere there is a \(C^1\)-neighborhood of arbitrary
smooth periodic mismatch functions \(\delta=\varepsilon(s)\) realized by
original-wall diffeomorphisms. Every member of a sufficiently small such
neighborhood is excluded by the theorem, with one neighborhood working
for all \(m\). No equality on the mismatch function or its period has
to be imposed in this circular case.

This extension contains the entire matched-jet class of verified fact
**9f9202935386ed39**: at \(\delta=0\), (S1) reduces to its \(\Lambda\),
and \(Q_*=[K^2-(\log K)'']/4\) has positive integral. It also covers
original geometries outside that class. For each original pair in the
matched class satisfying the strict inequality \(\Lambda<0\) everywhere,
there is a family of compactly supported smooth ambient diffeomorphisms
\(\Phi_\varepsilon\), for all sufficiently small real \(\varepsilon\),
fixing \(\Gamma_1\) pointwise and fixing \(C\) and its tangent wall
planes, such that \((D_1,\Phi_\varepsilon(D_2))\) has exactly
\(\delta=\varepsilon\). Every sufficiently small member satisfies (S4).
For every nonzero \(\varepsilon\) it violates the old matched identity.
The allowed size of \(\varepsilon\) is independent of \(m\); the proof
uses the signed family (S5) for all degrees. Such original seed pairs
exist as smooth ball-like domains with prescribed annular graph patches,
as explicitly constructed in the proof, with no same-data assumption.

If the original pair is CB (both materials path connected and both
complete boundaries connected), these diffeomorphisms preserve CB, each
own connected exterior, exposure, and every common-fluid component.
The exclusion itself does not use CB topology to infer (S4). All original
walls, physical sources, hidden fluid, and resonant multiplicities are
retained. No arbitrary jet is asserted to be a physical scattering field.
General planar unmatched geometry, general X, CB and SC uniqueness remain
unresolved.
