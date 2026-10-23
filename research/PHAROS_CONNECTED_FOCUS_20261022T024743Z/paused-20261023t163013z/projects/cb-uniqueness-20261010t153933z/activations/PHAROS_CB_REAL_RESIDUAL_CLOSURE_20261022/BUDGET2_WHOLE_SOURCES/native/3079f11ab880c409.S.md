# Complete-wall range closure for the prescribed balanced phase controls

Worker stage11a, round36 / A36. execution_backend: PHAROS.
Status: **AUTHOR_UNVERIFIED**. This is one complete candidate proposition.
No native verification gate is assigned or invoked. All assertions below
are conclusions of the accompanying author proof, not newly accepted facts.

## Fixed actual objects and pairing

Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing geometry, and retain
the coefficient-one plane \(p(x)=\exp(ikd\cdot x)\). A legal CB material
is a nonempty bounded path-connected open subset of \(\mathbb R^3\) with
compact, connected, smooth, embedded, one-sided complete boundary and
connected complete own exterior. Let \(D\) be such an actual material,
\(\Gamma=\partial D\), and \(G_D=\mathbb R^3\setminus\overline D\).
Its actual sound-soft field is \(U=p+s_D\), where
\((\Delta+k^2)U=0\) on all \(G_D\), \(U|_\Gamma=0\), and \(s_D\)
is outgoing. The normal \(\nu\) points from \(D\) into \(G_D\), and
\(q=\partial_\nu U\).

Let \(B\) be any legal CB material with \(\overline D\Subset B\), put
\(\Sigma=\partial B\), and assume the entire shell
\(\Omega=B\setminus\overline D\) is connected. Its boundary normals are
\(-\nu\) on \(\Gamma\) and \(N\) on \(\Sigma\), with \(N\) pointing
out of \(B\). Set
\[
T=U|_\Sigma,\qquad Q=\partial_NU|_\Sigma.
\]
The wall \(\Sigma\) is an observation surface; it is not inserted into
the scattering problem defining \(U\). All surfaces and surface measures
are complete physical surfaces. No second matched body is hypothesized.

Choose any nonempty relatively compact open subset \(O\) of \(\Gamma\)
on which \(q\) never vanishes. It need not be connected. Define
\[
\mathcal R_O=\{r\in C_c^\infty(O;\mathbb R):\int_\Gamma r\,dS=0\}.
\]
Extend \(r/\bar q\) by zero off \(O\); its support is compact inside
\(O\), so this is smooth on the whole \(\Gamma\). Every zero of \(q\)
outside \(O\) remains in the problem.

Write \(E_D^+g\) for the unique outgoing exterior Dirichlet solution
with trace \(g\) on \(\Gamma\), and
\(E_D^-g=\overline{E_D^+\bar g}\) for its incoming counterpart.
Use \(E_B^\pm\) analogously on \(G_B=\mathbb R^3\setminus\overline B\),
and define the complete DtN maps
\[
\Lambda^\pm f=\partial_NE_B^\pm f|_\Sigma,
\qquad \Lambda^-f=\overline{\Lambda^+\bar f}.
\]
They map \(H^{1/2}(\Sigma)\) to \(H^{-1/2}(\Sigma)\). Incoming means
the conjugate of an outgoing field. The FF4 convention for any outgoing
field \(w\) is
\[
w(R\theta)=\frac{e^{ikR}}{4\pi R}F_w(\theta)+O(R^{-2}).
\]

The target is the complete real Hilbert space
\(Y=H^{1/2}(\Sigma;\mathbb C)_{\mathbb R}\). Surface Sobolev norms use
the weights \((1+\lambda_j)^s\) of the area-orthonormal eigenbasis of
\(-\Delta_\Sigma\). Identify its real dual with
\(H^{-1/2}(\Sigma;\mathbb C)\) by
\[
[f,\lambda]_{\mathbb R}
 =\operatorname{Re}\langle f,\bar\lambda\rangle_\Sigma,
\]
where the bracket on the right extends the **bilinear** area integral.
For smooth data this is \(\operatorname{Re}\int_\Sigma f\bar\lambda\).

For real smooth \(h\) on the complete \(\Gamma\), \(r\in\mathcal R_O\),
and real smooth \(\sigma\) on the complete \(\Sigma\), define
\[
K(h,r)=\gamma_\Sigma E_D^+[-qh+i r/\bar q],\qquad
L(h,r,\sigma)=K(h,r)+Q\sigma.                         \tag{1}
\]
The \(r\) variable is the specified enlarged mathematical control
space. Its physical nonlinear realization is not a premise or a conclusion.

## Exact adjoint and the single candidate annihilator

For \(\lambda\in H^{-1/2}(\Sigma)\), let \(v_\lambda\) be the incoming
surface-source solution on \(G_D\) satisfying
\[
(\Delta+k^2)v_\lambda=-\lambda\delta_\Sigma,\qquad
v_\lambda|_\Gamma=0.
\]
It is locally \(H^1\), is homogeneous on each side of \(\Sigma\), and
has same-normal jumps
\[
[v_\lambda]_{\rm out-in}=0,\qquad
[\partial_Nv_\lambda]_{\rm out-in}=-\lambda.           \tag{2}
\]
Set \(a_\lambda=\partial_\nu v_\lambda|_\Gamma\), a smooth function
because the source and \(\Gamma\) are separated. The exact real transpose is
\[
\begin{split}
[L(h,r,\sigma),\lambda]_{\mathbb R}
={}&-\int_\Gamma h\operatorname{Re}(q\bar a_\lambda)
 +\int_O r\operatorname{Im}(a_\lambda/q)\\
 &+\operatorname{Re}\langle Q\sigma,\bar\lambda\rangle_\Sigma.
\end{split}                                                       \tag{3}
\]

Define the actual smooth functions and real functional
\[
\lambda_* = i(Q-\Lambda^-T),\qquad
\ell_*(f)=[f,\lambda_*]_{\mathbb R},\qquad
\delta_* =\operatorname{Im}(\bar Q\Lambda^-T)
          =-\operatorname{Im}(Q\Lambda^+\bar T).         \tag{4}
\]
Then \(\lambda_*\ne0\). The complete annihilators are exactly
\[
\operatorname{Ann}_{\mathbb R}\operatorname{Ran}K
       =\mathbb R\lambda_*,                             \tag{5}
\]
\[
\operatorname{Ann}_{\mathbb R}\operatorname{Ran}L
 =\begin{cases}
   \mathbb R\lambda_*,&\delta_*\equiv0\text{ on all }\Sigma,\\
   \{0\},&\delta_*\not\equiv0.
  \end{cases}                                          \tag{6}
\]
In particular, no additional continuous annihilator comes from any
conormal zero, wall handle, shell resonance, or unused part of either wall.
This refers to the stated complete topology and control space.

More explicitly, every annihilator of \(K\) has a single real constant
\(c\) such that
\[
a_\lambda=i c q\quad\hbox{on }O,\qquad
v_\lambda=i c U\quad\hbox{throughout }\Omega,\qquad
\lambda=c\lambda_* .                                  \tag{7}
\]
The outgoing bilinear-dual convention is \(z_\lambda=\bar v_\lambda\):
its source is \(-\bar\lambda\delta_\Sigma\), its shell value is
\(-ic\bar U\), and its jump is \(-\bar\lambda\). Continuation of the
locked field stops at \(\Sigma\); (2) determines its exterior extension.

## Complete range closures and the actual correction residual

In \(Y\),
\[
\overline{\operatorname{Ran}K}=\ker\ell_*,\qquad
\overline{\operatorname{Ran}L}
 =\begin{cases}
   \ker\ell_*,&\delta_*\equiv0,\\
   Y,&\delta_*\not\equiv0.
  \end{cases}                                          \tag{8}
\]
The same formulas hold for the closure of these smooth-control ranges in
\(H^t(\Sigma;\mathbb C)_{\mathbb R}\) for every real \(t\le1/2\),
including \(L^2\). No stronger spatial topology is asserted here.

Let
\[
\mathcal P(T)=\operatorname{Im}\int_\Sigma\bar T\Lambda^+T
 =\frac{k}{16\pi^2}\|F_{E_B^+T}\|_{L^2(\mathbb S^2)}^2. \tag{9}
\]
It is strictly positive when \(T\ne0\). The exact off-root identities are
\[
\ell_*(T)=-\mathcal P(T),\qquad
\ell_*(L(h,r,\sigma))=\int_\Sigma\sigma\delta_* .       \tag{10}
\]
Consequently, if \(T\ne0\) and \(\delta_*\equiv0\), the actual Newton
target \(-T\) is outside even the closure of the full range, and
\[
\operatorname{dist}_{Y}(-T,\overline{\operatorname{Ran}L})
 =\frac{\mathcal P(T)}{\|\lambda_*\|_{H^{-1/2}(\Sigma)}}>0. \tag{11}
\]
Every exact solution of \(L(h,r,\sigma)=-T\) would have to obey
\[
\int_\Sigma\sigma\delta_*=\mathcal P(T).                \tag{12}
\]
The same scalar equality holds in the limit for any sequence approximating
\(-T\). If \(\delta_*\not\equiv0\), choose the fixed smooth real
\[
\sigma_0=\mathcal P(T)\delta_*/\int_\Sigma\delta_*^2.
\]
Then \(-T-Q\sigma_0\in\overline{\operatorname{Ran}K}\). This gives
qualitative approximation, with no bound on the inner controls.

The incident-plane work and the whole exterior DtN are explicit. With
\(p_\Sigma=p|_\Sigma\) and
\[
j_p=\partial_Np-\Lambda^+p_\Sigma,
\]
one has
\[
Q=j_p+\Lambda^+T,\quad
\lambda_*=i\{j_p+(\Lambda^+-\Lambda^-)T\},\quad
\operatorname{Im}\int_\Sigma\bar T j_p=-\mathcal P(T).  \tag{13}
\]
Thus the original coefficient-one incident work has not been replaced by
a free density or suppressed by an outgoing assumption on \(U\).

For a fixed-wall output \(W=K(h,r)\), the tempting root density \(iQ\)
has the precise off-root error
\[
[W,iQ]_{\mathbb R}
 =\operatorname{Im}\int_\Sigma\bar T\Lambda^+W
 =\operatorname{Im}\int_\Sigma W\Lambda^+\bar T.         \tag{14}
\]
The correction \(-i\Lambda^-T\) in (4) cancels exactly this term.

At \(T=0\), \(\lambda_*=iQ\ne0\), \(\delta_*=0\), and
\[
\overline{\operatorname{Ran}L}
 =\{f\in Y:\operatorname{Im}\int_\Sigma f\bar Q=0\}.  \tag{15}
\]
This is the one real flux compatibility at an exact root, stated only
conditionally on such a root. No existence of an enclosing zero wall is
asserted.

## Actual-body instantiation and scope

One may freeze any sufficiently small but strictly positive member of the
actual original-plane family of accepted fact **710f3a7e2925744b**, part B.
Around either of its transverse conormal zeros there is a small deleted
chart disk with no other zero; a relatively compact annulus there supplies
\(O\). The argument works for every \(D\) and \(O\) above and does not
require the transverse-zero construction beyond this instantiation.

This determines the continuous compatibility of the specified enlarged
space. It proves no closed range, bounded inverse, analytic-width estimate,
physical realization of all \(r\), summable geometric cost, nonlinear
correction, or original counterpair. The survival condition in (6) is an
exact criterion, not a claim that it always holds or always fails off root.
