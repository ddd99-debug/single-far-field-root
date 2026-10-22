---
fact_id: f240adcc527d81d1
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
# Unmatched second-wall jets at planar third angles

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

## proof
# Full proof: unmatched jets at the same planar third angles

The statement and definitions are in unmatched_third_angle_statement_v2.md.
The proof is self-contained relative to the three standard PDE inputs
recorded below. The accepted fact 9f9202935386ed39 is a scope and technique
comparison; its matched-jet hypotheses are not assumed in the new argument.
No stronger statement is imported from an unprinted part of that fact.

## 1. Standard inputs and finite boundary order

The three external results actually used have the following exact
specializations. Full bibliographic identifiers, original locations and
reading evidence are in unmatched_third_angle_source_register_v1.md.

1. CWGLS2012, Lemmas 2.5 and 2.7: an outgoing Helmholtz solution outside
   a ball has uniform far-field asymptotics; if its squared absolute
   value has integral tending to zero on expanding spheres, it vanishes
   in that exterior. We use this only outside a ball containing both
   obstacles. Equal FF4 fields make their outgoing difference \(O(r^{-2})\).
2. HunterPDE2, Theorem 2.10 and Corollary 2.11: harmonic functions are
   real analytic in their open domain, and equality of all derivatives
   at one point of a connected domain forces equality throughout.
   For a real Helmholtz solution \(u\), \(e^{kt}u(z)\) is harmonic in
   one more variable; this yields interior continuation.
3. HunterPDE4, Theorems 4.28 and 4.31: for every integer \(r\geq0\),
   a weak zero-Dirichlet \(H^1_0\) solution of \(-\Delta u=f\) on a
   bounded \(C^{r+2}\) domain, with \(f\in H^r\), belongs to \(H^{r+2}\);
   the estimate includes \(\|u\|_{L^2}\). The interior version holds
   on compact subdomains. Truncate an actual exterior field beyond
   a containing ball, subtract a smooth lift of the artificial
   outer trace, and bootstrap \(f=k^2u\) plus the smooth lift terms.
   This gives smoothness at each original smooth wall for an already
   existing field. No invertibility at an interior eigenvalue is used.

We now prove, inside this draft, the required boundary finite-order
claim. Let \(v\) be a real harmonic function in a smooth one-sided graph
domain \(\Omega=\{z_n>f(z')\}\) near zero, smooth to and zero on the graph,
and nonzero on every interior open set. Normalize \(f(0)=Df(0)=0\) and
choose a bound \(|D^2f|\leq M\). For an interior center \(y\), radius \(t\),
and \(Z=z-y\), put \(w=t^2-|Z|^2\), and integrate on
\(\Omega\cap B_t(y)\):
\[
H_y(t)=\int v^2w,\qquad I_y(t)=\int|\nabla v|^2w^2,\qquad
J_y(t)=\int(Z\cdot\nabla v)^2w.
\]
The divergence theorem, using the zero graph trace and zero spherical
weight, gives
\[
 I_y=4\int v(Z\cdot\nabla v)w,\qquad
 H_y'=\frac{n+2}{t}H_y+\frac{I_y}{2t}.
\]
For the first identity integrate \(\operatorname{div}(v\nabla v\,w^2)\).
For the second integrate \(\operatorname{div}(Zv^2w)\) and differentiate
the weight defining \(H_y\). The weighted Rellich identity is
\[
 tI_y'=(n+2)I_y+8J_y+B_y,\qquad
 B_y=\int_{\partial\Omega\cap B_t(y)}
                   (Z\cdot\nu)|\nabla v|^2w^2.
\]
Indeed
\(\operatorname{div}(|\nabla v|^2Z-2(Z\cdot\nabla v)\nabla v)
=(n-2)|\nabla v|^2\). Its vector field has outward graph trace
\(-(Z\cdot\nu)|\nabla v|^2\), because the boundary gradient is normal.
Integrating against \(w^2\) yields the stated sign and coefficient.
Cauchy--Schwarz gives \(I_y^2\leq16H_yJ_y\). Thus, where
\(Z\cdot\nu\geq0\), the quotient \(I_y/H_y\) is nondecreasing,
and \(\log H_y(t)\) is convex as a function of \(\log t\).
These identities hold for regular radii and then in integrated form
by absolute continuity.

Choose \(A>M+1\). For small \(r>0\), set \(a_0=Ar^2\) and
\(y=a_0e_n\). At graph points in \(B_r(0)\),
\[
(z-y)\cdot\nu
=\frac{z'\cdot Df(z')-f(z')+a_0}{\sqrt{1+|Df(z')|^2}}\geq0,
\]
since \(|z'\cdot Df-f|\leq M|z'|^2/2\). Define
\[
G(r)=\int_{\Omega\cap B_r(0)}v^2(r^2-|z|^2).
\]
Comparing the positive parts of the two spherical weights gives, at
\(t_1=r/4-a_0,\ t_2=r/2+a_0,\ t_3=r-a_0\),
\[
H_y(t_1)\leq G(r/4),\quad H_y(t_2)\geq G(r/2),\quad
H_y(t_3)\leq G(r).
\]
For example
\((t^2-|z-y|^2)_+\leq((t+a_0)^2-|z|^2)_+\);
interchanging centers gives the other comparison. Convexity implies
\[
\log\frac{G(r/2)}{G(r/4)}
\leq\frac{\log[(1/2+Ar)/(1/4-Ar)]}
          {\log[(1-Ar)/(1/2+Ar)]}
       \log\frac{G(r)}{G(r/2)}.
\]
The displayed factor is at most \(1+CAr\) for all sufficiently small
\(r\), since its value at zero is one and it is smooth there. On
\(r_j=2^{-j}r_0\) its multiplicative accumulation is bounded:
\(\prod_j(1+CAr_j)\leq\exp(CA\sum_jr_j)<\infty\).
The successive logarithmic ratios of \(G\) are therefore bounded,
so \(G(r)\geq c r^N\) for some finite \(N\) and \(c>0\);
monotonicity of \(G\) extends this from dyadic radii to all small radii.
An infinite Taylor-order zero would instead imply
\(G(r)=O(r^{2q+n+2})\) for every integer \(q\), a contradiction.
The harmonic lift \(e^{kt}u(z)\) proves the corresponding assertion for
real Helmholtz solutions at a smooth zero-Dirichlet wall in dimension
three. A zero full jet of \(u\) gives a zero full jet of its lift.

## 2. The physical common jets

Assume \(F_1=F_2\). The first standard input gives \(U_1=U_2\) outside
a containing ball, and the second gives equality on the connected set
\(E\). Near a transverse point of \(C\), the two local defining
functions straighten the walls, and the intersection of their two
exterior sides is a connected quadrant. Since the point is exposed,
that sufficiently small quadrant lies in \(E\). Own-wall regularity
then gives equality of the complete one-sided derivative limits on
\(C\). Both original zero-wall identities apply to that common jet.
We never continue equality into a hidden common-fluid component.

For every real constant \(\theta\),
\[
\operatorname{Im}(e^{-i\theta}U_j(rd))
             =\sin(kr-\theta)+O(r^{-1}).
\]
Choosing a sequence on which the sine is one proves that this real
solution is nonzero. Interior continuation makes it nonzero on every
interior open subset of the connected \(G_j\). Every nontrivial real
linear combination of the two physical phase components is a nonzero
multiple of such a solution. The finite-order claim consequently
applies to all of them.

For the complex jet, or any of these real jets, there is a least normal
Taylor section not identically zero on \(C\). Otherwise all its normal
derivatives, and hence all their \(s\)-derivatives, vanish on the loop,
contradicting finite boundary order. This argument permits pointwise
normal order to vary. Smooth extensions merely name the Taylor
coefficients; no extension is asserted to solve the PDE in material.

## 3. Tube operator and the two nonresonant sections

Put \(t=\gamma'\). The planar frame satisfies
\(t'=-Ke,\ e'=Kt,\ b'=0\), so \(X_s=(1+Kx)t\).
For a sufficiently small tube \(h=1+Kx>0\), the metric is
\(\operatorname{diag}(h^2,1,1)\), and
\[
\Delta u=u_{xx}+u_{yy}+(K/h)u_x+h^{-1}\partial_s(h^{-1}u_s).
\]
The substitution \(w=h^{1/2}u\) gives exactly
\[
\Delta_{xy}w+h^{-2}w_{ss}-2h_sh^{-3}w_s
+\left[k^2+\frac{K^2}{4h^2}
       +\frac{5h_s^2}{4h^4}-\frac{h_{ss}}{2h^3}\right]w=0.       \tag{1}
\]
For verification, the normal derivatives contribute
\(h^{-1/2}(w_{xx}+K^2w/(4h^2))\); the two longitudinal differentiations
give the other displayed terms. Equation (1) holds for the actual
one-sided jets by derivative limits. Multiplication by \(h^{1/2}\)
preserves zero-wall identities and whether the full jet is zero.

Define \(H_r=\operatorname{Im}(x+iy)^r\) and
\(C_r=\operatorname{Re}(x+iy)^r\). Let \(m\) be the least nonzero
normal degree. The lowest equation is \(\Delta_{xy}W_m=0\);
the tangent-ray traces vanish. Degree zero vanishes, the first ray
kills the \(C_m\) coefficient, and the other ray requires
\(\sin(m\alpha)=0\). Thus \(m\in3\mathbb N\) and \(W_m=aH_m\).
Set
\[
\ell_1=(1,0),\ \ell_2=(\cos\alpha,\sin\alpha),\quad
n_1=(0,1),\ n_2=(-\sin\alpha,\cos\alpha),\quad
\sigma=\cos(m\alpha),\quad \sigma_1=1,\ \sigma_2=\sigma .
\]
The algebra below uses
\(\cos\alpha=-\eta/2,\ \cos(2\alpha)=-1/2,\
\sin(2\alpha)=-\eta\zeta\).
Write
\[
f_j=\tfrac12c_j\rho^2+\tfrac16\beta_j\rho^3
                         +\tfrac1{24}\lambda_j\rho^4+O(\rho^5).
\]

There is no degree-raising-one term in (1). Consequently
\(\Delta_{xy}W_{m+1}=0\). The required ray values are
\(-mc_ja\sigma_j/2\); the two-ray trace map is nonsingular at
degree \(m+1\). Therefore
\[
W_{m+1}=aS,\qquad
S=-\frac m2(c_1C_{m+1}+R_1H_{m+1}).                           \tag{2}
\]
In particular
\[
S(\ell_j)=-\frac m2c_j\sigma_j,\quad
\partial_{n_j}S(\ell_j)=-\frac{m(m+1)}2R_j\sigma_j,\quad
S(\ell_2)-\eta\sigma S(\ell_1)=-\frac{m\sigma\zeta}2\delta.    \tag{3}
\]
The last term is not set to zero.

Put \(V=K^2/4+k^2\) and \(J=a''+Va\). At the next degree,
\(\Delta_{xy}W_{m+2}=-JH_m\). Since
\(\Delta_{xy}(r^2H_m)=4(m+1)H_m\), with \(r^2=x^2+y^2\),
\[
W_{m+2}=-\frac{Jr^2H_m}{4(m+1)}+aT.                          \tag{4}
\]
Here \(T\) is the harmonic polynomial of degree \(m+2\) with ray values
\(t_1,\sigma t_2\), where
\[
t_j=-\frac m6\beta_j+\frac{m(m+1)}4c_jR_j.
\]
The second normal derivative of \(H_m\) is zero at either ray;
the radial particular solution in (4) also has zero ray values.
These facts and the first shift of (2) give the displayed \(t_j\).
Since \(\sin((m+2)\alpha)\ne0\), no homogeneous freedom is omitted.
More explicitly,
\[
\begin{gathered}
T=t_1C_{m+2}+T_1H_{m+2},\\
T_1=-\eta(t_2+t_1/2)/\zeta,\qquad
T_2=\eta(t_1+t_2/2)/\zeta,\\
\partial_{n_1}T(\ell_1)=(m+2)T_1,\qquad
\partial_{n_2}T(\ell_2)=(m+2)\sigma T_2.                      \tag{5}
\end{gathered}
\]
The \(s\)-dependence of all wall coefficients is retained in (2)--(5).

## 4. Full first resonant residual

Define
\[
B=Ka''+K'a'+(K^3+K'')a/4.
\]
The degree-\((m+1)\) part of (1) gives
\[
\Delta_{xy}W_{m+3}=2BxH_m-(aS)''-VaS.                       \tag{6}
\]
Specifically, the normal-degree-one corrections of \(h^{-2}\),
\(-2h_sh^{-3}\), and the potential in (1) are respectively
\(-2Kx\), \(-2K'x\), and \(-(K^3+K'')x/2\).
The \(h_s^2\) term has degree two; the equation at this degree cannot
involve \(W_{m+2}\), since the other terms preserve or raise degree.
Thus there are no omitted longitudinal derivatives of \(T\).

A particular solution is
\[
\mathcal P=B\left[\frac{r^2H_{m+1}}{4(m+2)}
                  +\frac{r^4H_{m-1}}{8(m+1)}\right]
            -\frac{r^2((aS)''+VaS)}{4(m+2)}.                \tag{7}
\]
Its Laplacian is (6), using
\(2xH_m=H_{m+1}+r^2H_{m-1}\),
\(\Delta(r^2H_{m+1})=4(m+2)H_{m+1}\), and
\(\Delta(r^4H_{m-1})=8(m+1)r^2H_{m-1}\).
Taking the resonant difference of its ray values, (3) gives
\[
\frac{\mathcal P(\ell_2)-\eta\sigma\mathcal P(\ell_1)}{\sigma}
=\frac{m\zeta B}{8(m+1)(m+2)}
 +\frac{m\zeta}{8(m+2)}
                         [(\delta a)''+V\delta a].          \tag{8}
\]
The second summand contains all derivatives of the unmatched second
jets from the longitudinal term. In particular it includes
\(\delta a'',2\delta'a',\delta''a\), and \(V\delta a\).

Let \(b_j\) be the value required of \(W_{m+3}(\ell_j)\) by the original
wall. The entire degree-\((m+3)\) graph substitution is
\[
\begin{aligned}
b_j={}&-\frac{\lambda_j}{24}am\sigma_j
       -\frac{\beta_j}{6}a\partial_{n_j}S(\ell_j)
       -\frac{c_j}{2}\partial_{n_j}W_{m+2}(\ell_j)\\
     &-\frac{c_j^2}{8}a\partial_{n_j}^2S(\ell_j)
       -\frac{c_j^3}{48}a\partial_{n_j}^3H_m(\ell_j).         \tag{9}
\end{aligned}
\]
The possible \(c_j\beta_j\) term from the second shift of \(W_m\)
vanishes because \(\partial_{n_j}^2H_m(\ell_j)=0\).
The other possibilities are: a fourth-jet first shift of \(W_m\);
a cubic first shift and quadratic second shift of \(W_{m+1}\);
a quadratic first shift of \(W_{m+2}\); and a quadratic-cubed third
shift of \(W_m\). Further shifts have higher degree. Thus (9) exhausts
the graph terms.

Harmonicity and homogeneity give
\[
\partial_{n_j}^2S(\ell_j)
       =\frac{m^2(m+1)}2c_j\sigma_j,\qquad
\partial_{n_j}^3H_m(\ell_j)
       =-m(m-1)(m-2)\sigma_j.
\]
Using (4)--(5) in (9) yields the explicit individual values
\[
\frac{b_j}{\sigma_j}
=-\frac{m\lambda_j}{24}a
 +\frac{m(m+1)}{12}\beta_jR_j a
 +\frac{mc_j}{8(m+1)}J
 -\frac{m+2}{2}c_jT_j a
 -\frac{m(m^2+3m-1)}{24}c_j^3a.                             \tag{10}
\]
The third summand, which comes from the radial particular solution,
does not cancel under unmatched jets.

For a transparent simplification define, in this calculation only,
\[
E_\beta=\beta_2R_2-\eta\beta_1R_1,\quad
E_3=c_2^3-\eta c_1^3,\quad
F=\eta c_1R_1^2-c_2R_2^2,\quad
\Delta\lambda=\lambda_2-\eta\lambda_1.
\]
Equation (5) and the definitions of \(R_j\) give
\[
c_2T_2-\eta c_1T_1
=\eta R_1t_1-R_2t_2
=\frac m6E_\beta+\frac{m(m+1)}4F,\qquad 3F=-E_3.            \tag{11}
\]
For the last equality, multiply \(F\) by \(\zeta^2=3/4\) and expand:
\[
\eta c_1(c_2+\eta c_1/2)^2
 -c_2(\eta c_2/2+c_1)^2=(\eta c_1^3-c_2^3)/4.
\]
Subtracting \(\eta\) times the first value in (10) from the second,
and then inserting (11), gives
\[
\frac{b_2-\eta\sigma b_1}{\sigma}
 =\frac{m\zeta\delta}{8(m+1)}J-\frac m{24}\Lambda a.         \tag{12}
\]
For completeness, the \(E_\beta\) coefficient is
\(m(m+1)/12-m(m+2)/12=-m/12\).
The \(E_3\) coefficient is
\[
\frac{m(m+1)(m+2)}{24}
 -\frac{m(m^2+3m-1)}{24}=\frac m8 .
\]
Thus the apparent higher powers of \(m\) in the geometric substitution
cancel for arbitrary \(c_1,c_2\), not only for matched jets.

A harmonic correction to (7) has the form
\(b_C(s)C_{m+3}+b_H(s)H_{m+3}\). Since
\(\cos((m+3)\alpha)=\eta\sigma\) and its sine is zero,
both required ray values can be attained if and only if (8) equals
(12). The cosine coefficient is then fixed by the first ray; \(b_H\)
is arbitrary at this degree. Multiplication by
\(8(m+1)(m+2)/(m\zeta)\) gives
\[
B+(m+1)[(\delta a)''+V\delta a]
       -(m+2)\delta(a''+Va)+g_m\Lambda a=0.
\]
Expansion is exactly (S2). This proves the arbitrary-jet residual,
including the restored \(-k^2\delta\) term, both derivatives of
\(\delta\), all cubic and fourth-jet graph terms, and the remaining
resonant freedom.

## 5. Degeneracy and the precise common-weight issue

The residual (S2) is scalar and of order at most two for every
\(m\in3\mathbb N\). It is a regular second-order equation on each open
set where \(P\ne0\); no coupled amplitude is missing at this first
resonance. The free coefficient of \(H_{m+3}\) does not enter (S2).
Subsequent resonances may couple it to \(a\); this proof makes no claim
that the full space of germs is finite dimensional.

At a zero of \(P\), the undivided identity remains valid, but a
regular scalar Sturm equation cannot be inferred. Its pointwise
constraint is
\[
[K'+2(m+1)\delta']a'
 +\left[K''/4-k^2\delta+(m+1)\delta''+g_m\Lambda\right]a=0 .
\]
If the first displayed coefficient also vanishes, this becomes
algebraic; if the zeroth coefficient vanishes as well, it imposes no
pointwise condition at that point. In particular, on an open arc
where \(P\equiv0\), one has \(\delta=K\) and the complete residual is
\[
(2m+3)K'a'
 +[(m+5/4)K''-k^2K+g_m\Lambda]a=0.                         \tag{13}
\]
On a constant-curvature part of such an arc it is algebraic. For a
fixed degree its scalar coefficient can also vanish, for example
at the algebraic values \(\Lambda=k^2K/g_m\). This last observation
is a minimal operator test; it does not assert realizability of an
equal-data obstacle or an arbitrary amplitude by a physical field.
It shows exactly why retaining only the old positive curvature \(K\)
does not guarantee an order-two amplitude equation after matching is
removed.

Even if \(P>0\), a common scalar multiplier on the original amplitudes
is not automatic. To turn (S2) into divergence form by multiplying it
by a positive smooth function \(\mu\), one needs
\[
(\mu P)'=\mu[K'+2(m+1)\delta'],
\quad\text{or}\quad \frac{\mu'}{\mu}=(2m+3)\frac{\delta'}P.    \tag{14}
\]
The same \(\mu\) can satisfy this for two distinct degrees only if
\(\delta'\equiv0\); conversely constant \(\delta\) makes (S2) directly
self-adjoint, with \(\mu=1\). Thus the first failed implication in a
literal reuse of the old common multiplier is structural, and its
precise repair permits any constant mismatch, not only zero mismatch.

There is also a broader periodic conjugation. Suppose \(P>0\) and
\(I=0\). Put
\[
\phi'=\delta'/P,\qquad \phi(0)=0,\qquad \nu_m=m+3/2,\qquad
b_m=e^{\nu_m\phi}a .
\]
The zero-period condition makes the positive change of amplitude
periodic for every \(m\). Since
\(K'+2(m+1)\delta'=P'+2\nu_m\delta'\), substitution into (S2) gives
\[
(P b_m')'
 +\left[\frac{PK^2+P''-\delta''}{4}-k^2\delta
          -\frac{(\delta')^2}{4P}
          +g_m\left(\Lambda-\frac{3\zeta(\delta')^2}{P}\right)
   \right]b_m=0.                                         \tag{15}
\]
To check every degree-dependent term: the conjugation subtracts
\(\nu_m\delta''+\nu_m^2(\delta')^2/P\) from the zeroth coefficient.
Use \(K''=P''+\delta''\) and
\(\nu_m^2=(m+1)(m+2)+1/4=3\zeta g_m+1/4\).
These identities give (15) with no degree-dependent remainder.
The further, degree-independent substitution \(A_m=\sqrt P\,b_m\)
gives exactly (S5). Expanding \((P b_m')'\) introduces
\(-(\log P)''/2-(\log P)'^2/4\); its combination with \(P''/(4P)\)
is \(-(\log P)''/4\), giving the stated \(Q_*\).

There is consequently a common positive leading coefficient \(P\)
and a common periodic domain for all \(b_m\), and a common unit
Sturm weight for all \(A_m\). The preliminary change from \(a\) to
\(b_m\) is degree dependent in general. We do not call it a common
multiplier on the original amplitudes. In the constant-mismatch
subclass it is the identity and \(\sqrt P\) is common in the literal
sense as well.

The drift-period condition is explicit and not equivalent to matching:
constant \(\delta\ne0\) satisfies it. Another geometric family is
\(\delta=\varepsilon K\) for a real constant \(\varepsilon<1\);
then \(\phi=\varepsilon(1-\varepsilon)^{-1}\log(K/K(0))\).
The sign and upper bounds in (S4) must still be checked.
If \(I\ne0\), the same local algebra produces
\[
(A_m(L),A_m'(L))=e^{\nu_m I}(A_m(0),A_m'(0)),
\]
not periodic boundary values. A Wronskian between degrees \(m,n\)
then has multiplier \(e^{(m+n+3)I}\), so its full-period integral
cannot be set to zero in the argument below. This is a specific
failure of that comparison, not a proof that no other method can
handle nonzero drift period. For \(P<0\) of constant sign, the
local conjugation uses \(\sqrt{|P|}\) and \(\log|P|\); our positive
class is not asserted for this sign without new potential bounds.

## 6. Comparison for all leading degrees and the actual-source contradiction

Assume (S4), and put \(\mu_0=(2\pi/L)^2\). Each potential
\[
V_m=Q_*+g_m\Lambda_*/P
\]
is strictly below \(\mu_0\), with an upper gap independent of \(m\).
Let \(A\) be a nonzero real periodic solution at one degree.
If \(A=A'=0\) at a point, the first-order integral formulation
implies that the solution is zero; hence all zeros are simple.
To prove this uniqueness assertion, write
\((A,A')(s)=\int_{s_0}^s(A',-V_mA)\,dt\) with zero initial value,
taking the supremum on an interval with length times the coefficient
bound less than one, and then covering the period by such intervals.
Zeros cannot accumulate, since an accumulation would give a double
zero. A periodic function with simple zeros has at least two, so
one consecutive nodal interval has length \(\ell\leq L/2\).
On that interval,
\[
\int |A'|^2=\int V_m A^2<\mu_0\int A^2.
\]
The opposite inequality follows from
\[
\int_0^\ell\left[A'^2-(\pi/\ell)^2A^2\right]
=\int_0^\ell\sin^2(\pi t/\ell)
       \left[\left(\frac{A}{\sin(\pi t/\ell)}\right)'\right]^2
\geq0.
\]
The quotient extends smoothly at each endpoint because \(A\)
vanishes there; the boundary term in this identity is zero.
Since \((\pi/\ell)^2\geq\mu_0\), there is a contradiction.
Every nonzero real periodic solution is therefore of one sign.

Two independent real periodic solutions would admit a nonzero
linear combination vanishing at a fixed point. Thus every real
periodic kernel has dimension at most one. A nonzero complex
periodic solution is a complex constant times a positive real
generator, since its real and imaginary parts lie in that kernel.
All amplitude changes used here are real, positive and periodic;
the same constant-phase conclusion holds for the original \(a\).

If \(\Lambda_*\equiv0\), any hypothetical nonzero kernel has a positive
real generator \(A\). Divide \(A''+Q_*A=0\) by \(A\) and integrate:
\[
\int_0^LQ_*\,ds=-\int_0^L[(\log A)']^2\,ds\leq0,
\]
contrary to (S4). Hence no degree is allowed in this case.
If \(\Lambda_*\leq0\) is not identically zero, and two distinct
degrees \(m<n\) have positive generators \(A_m,A_n\), then
\[
(A_m'A_n-A_mA_n')'
=(g_n-g_m)(\Lambda_*/P)A_mA_n.
\]
The integral on the left over the circle is zero. The right integral
is strictly negative: \(g_n>g_m\), both generators and \(P\) are
positive, and a continuous nonzero nonpositive \(\Lambda_*\) is
negative on a nonempty open interval. This contradiction proves
that at most one degree has a nonzero periodic kernel.

Under hypothetical equality of the physical far fields, the least
section has \(a\ne0\) and thus constant phase. Choose a real constant
\(\theta\) making \(e^{-i\theta}a\) real. The actual solution
\(v_j=\operatorname{Im}(e^{-i\theta}U_j)\) has all normal sections
through degree \(m\) zero. It is nevertheless nonzero by the plane
asymptotics in Section 2. Finite boundary order gives it a least
nonzero section at some \(n>m\) on the loop. Applying Sections 3--5
to this actual common real jet yields a nonzero periodic kernel at
\(n\). This contradicts the all-degree comparison just proved.
Consequently the complete complex far fields cannot agree.

This is the actual-source use, rather than a hypothesis about an
arbitrary local real solution. If \(\nu_j\) is the normal from \(D_j\)
to \(G_j\), write \(\nu_j|_C=\epsilon_jn_j\), with
\(\epsilon_j\in\{1,-1\}\), and regard \(n_j\) here as the corresponding
Euclidean normal-frame vector. The actual source
\(q_j=\partial_{\nu_j}U_j\) has, on the wall fiber, leading coefficient
\[
q_j(s,\rho)=\epsilon_jm\sigma_j a(s)\rho^{m-1}+O(\rho^m).
\]
Indeed \(h^{-1/2}=1+O(\rho)\), the normal differs from
\(\epsilon_jn_j\) by \(O(\rho)\), and the remaining derivatives
produce only higher orders. These sources are never freely assigned,
truncated, or replaced by independent illuminations.

## 7. Constant mismatch, actual geometric perturbations, and uniformity

For constant \(\delta=\varepsilon\), the transformation is
\(A_m=\sqrt{K-\varepsilon}\,a\), independent of degree, and
\[
Q_\varepsilon=\frac14[K^2-(\log(K-\varepsilon))'']
                         -\frac{k^2\varepsilon}{K-\varepsilon}.
\]
If \(\varepsilon\leq0\), its integral is strictly positive, because
the logarithmic second derivative integrates to zero and
\(K^2/4-k^2\varepsilon/(K-\varepsilon)>0\).
The other conditions are precisely \(Q_\varepsilon<\mu_0\) and
\(\Lambda\leq0\). At \(\varepsilon=0\), \(R_1=\eta\sqrt3c_1\),
\(R_2=-\sqrt3c_1\), and \(c_2^3-\eta c_1^3=0\), so both the
statement and the full equation reduce to the matched-jet fact.

Now fix any original pair satisfying that matched geometry and
the strict bound \(\Lambda_0<0\) everywhere. We construct an actual
family of original domains with constant nonzero mismatch. In the
tube put
\[
\rho_2=\ell_2\cdot(x,y),\qquad d_1(s,x,y)=y-f_1(s,x).
\]
Choose a smooth cutoff \(\chi\) supported inside the tube and equal
to one near the compact loop. Extend by zero outside the tube the
Euclidean vector field
\[
\mathcal V(X(s,x,y))
=\tfrac12\chi(s,x,y)\rho_2d_1(s,x,y)
                    [-\sin\alpha\,e(s)+\cos\alpha\,b].
\]
Set \(\Phi_\varepsilon(z)=z+\varepsilon\mathcal V(z)\).
The vector field is smooth and compactly supported, with bounded
derivative. For sufficiently small \(|\varepsilon|\),
\(\|\varepsilon D\mathcal V\|_\infty<1\); hence
\[
|\Phi_\varepsilon(z)-\Phi_\varepsilon(w)|
\geq(1-\|\varepsilon D\mathcal V\|_\infty)|z-w|.
\]
For any target \(y\), the iteration
\(z_{r+1}=y-\varepsilon\mathcal V(z_r)\) converges geometrically
to the unique preimage. The derivative is invertible everywhere,
and local differentiation of its inverse gives a smooth inverse.
Thus \(\Phi_\varepsilon\) is a global smooth diffeomorphism, equal
to the identity outside a compact set. The same holds for the
entire path \(\Phi_{t\varepsilon}\), \(0\leq t\leq1\).

The field vanishes pointwise on \(\Gamma_1\), and is of normal order
two on \(C\); hence it fixes \(\Gamma_1\), \(C\), and the full first
derivative at \(C\). It also maps \(D_1\) to itself: an interior
point cannot cross the fixed boundary during the path of injective
maps, since a fixed boundary point already has itself as its unique
preimage. The new pair is consequently
\((D_1,\Phi_\varepsilon(D_2))=\Phi_\varepsilon(D_1,D_2)\).
All material and exterior connectivity, complete-boundary
connectivity, common-fluid components, and exposure are carried by
this homeomorphism; it fixes infinity and the loop.

In tube coordinates the map keeps \(s\) and \(\rho_2\) fixed and
adds a multiple of \(n_2\). On \(\Gamma_2\), near the loop,
\[
\begin{split}
f_{2,\varepsilon}(s,\rho)=f_2(s,\rho)
 +\frac{\varepsilon}{2}\rho\{
 \zeta\rho+\cos\alpha\,f_2(s,\rho)
 -f_1(s,\cos\alpha\,\rho-\zeta f_2(s,\rho))\}.
\end{split}                                                   \tag{16}
\]
The braces equal \(\zeta\rho+O(\rho^2)\). Thus
\[
c_{2,\varepsilon}=c_2+\zeta\varepsilon,\qquad
c_{1,\varepsilon}=c_1,\qquad \delta_\varepsilon=\varepsilon
\]
exactly. The third and fourth jets vary smoothly with
\(\varepsilon\). The curve and \(K\) do not change. Therefore
\(\Lambda_\varepsilon\to\Lambda_0\) and
\(Q_\varepsilon\to Q_0\) uniformly as \(\varepsilon\to0\).

Let \(\kappa_0=\min K>0\),
\(q_0=\mu_0-\max Q_0>0\), and
\(\lambda_0=-\max\Lambda_0>0\).
Choose one sufficiently small \(\varepsilon_0>0\) such that, for
every \(|\varepsilon|<\varepsilon_0\),
\[
K-\varepsilon\geq\kappa_0/2,\quad
Q_\varepsilon\leq\mu_0-q_0/2,\quad
\Lambda_\varepsilon\leq-\lambda_0/2,\quad
\int Q_\varepsilon>0,
\]
and the diffeomorphism condition holds. The positive integral at
zero is \(\frac14\int K^2\), so continuity supplies its margin.
This single choice is independent of the resonant degree. In fact
for every \(m\in3\mathbb N\),
\[
Q_\varepsilon+g_m\Lambda_\varepsilon/(K-\varepsilon)
                         \leq\mu_0-q_0/2,
\]
and the difference of potentials at \(n>m\) is strictly negative
everywhere. These exact signs, rather than a finite-degree
perturbation estimate, prove the uniform all-order comparison.
For every nonzero \(\varepsilon\) in this interval the new pair
violates second-jet matching and is excluded by the new theorem.

This is a geometric stability proof for actual original obstacles.
No Helmholtz solution is transported through the nonisometric
diffeomorphism; the theorem is applied to the actual scattering
fields of each resulting pair, with the same fixed \(k,d,p\).

### Circular loops: arbitrary variable mismatch and an open function class

If \(K=K_0\) is constant and \(P=K_0-\delta>0\), then
\(\delta'/P=-(\log P)'\), so \(I=0\) for every smooth periodic
\(\delta\). Moreover
\[
(\log P)''=-\delta''/P-(\delta'/P)^2.
\]
Consequently the derivative terms in \(Q_*\) cancel exactly, and
\[
Q_*=\frac{K_0^2}{4}-\frac{k^2\delta}{P},\qquad
\phi=-\log(P/P(0)),\qquad
A_m=P^{-(m+1)}a
\]
up to a positive degree-dependent constant. The sign coefficient is
still \(\Lambda_*=\Lambda-3\zeta(\delta')^2/P\). Thus the sufficient
circle conditions printed in the statement follow from (S4), because
\((2\pi/L)^2=K_0^2\) and a positive \(Q_*\) has positive integral.
As a direct algebra check, substitute \(a=P^{m+1}A_m\) into (S2)
with constant \(K_0\). Its \(A_m'\) and \(P''\) terms cancel;
the remaining derivative potential is
\(-(m+1)(m+2)(P'/P)^2\), which is precisely
\(-3\zeta g_m(\delta'/P)^2\).

The geometric map (16) also works with any smooth periodic function
\(\varepsilon(s)\) in place of the constant \(\varepsilon\):
define the displacement itself with the factor \(\varepsilon(s)/2\).
Its derivative is bounded by a fixed constant times
\(\|\varepsilon\|_{C^1}\), so the same injectivity, surjectivity,
fixed-wall, and topological arguments hold throughout a sufficiently
small \(C^1\)-ball. The exact mismatch is
\(\delta_\varepsilon(s)=\varepsilon(s)\); the changes in the third
and fourth fiber derivatives depend on the values of \(\varepsilon\),
not its longitudinal derivatives, as follows directly from (16).
Thus \(\Lambda_\varepsilon\to\Lambda_0\) uniformly when
\(\|\varepsilon\|_\infty\to0\).

For a matched circular seed with
\(\Lambda_0\leq-\lambda_0<0\), choose the \(C^1\)-ball small enough
that the diffeomorphism conditions hold,
\(|\varepsilon|<K_0/2\),
\(|k^2\varepsilon/(K_0-\varepsilon)|<K_0^2/8\), and
\(\Lambda_\varepsilon\leq-\lambda_0/2\).
Then, simultaneously for every smooth function in that ball,
\[
K_0^2/8<Q_{*,\varepsilon}<3K_0^2/8<K_0^2,\qquad
\Lambda_{*,\varepsilon}
=\Lambda_\varepsilon-\frac{3\zeta(\varepsilon')^2}
                               {K_0-\varepsilon}
\leq-\lambda_0/2 .
\]
This controls the entire family \(Q_{*,\varepsilon}
+g_m\Lambda_{*,\varepsilon}/P\) by the same upper gap for every
\(m\), and its potentials are strictly ordered for any two degrees.
No derivative estimate with a constant growing in \(m\) is used.
Arbitrarily large higher longitudinal derivatives of a fixed smooth
\(\varepsilon\) cause no additional condition in these exact formulas.
This gives an open function class of unmatched original geometries
inside the fixed-circle, fixed-angle setting, rather than replacing
matching by another equality constraint.

## 8. Nonempty original CB coverage

Here is an explicit smooth geometric seed construction, to avoid
asserting that arbitrary formal jets are physically realizable.
It constructs legal obstacle shapes, not a same-data pair.

Choose any \(R>0\) and \(a_4>0\). In cylindrical coordinates
\((r,\vartheta,z)\), let \(h_B(r)=\sqrt{4R^2-r^2}\) for \(r<2R\).
Choose a smooth radial function \(\chi_1\) equal to one for
\(r\leq3R/2\) and zero for \(r\geq7R/4\), with values in \([0,1]\).
Put \(t_1=(1-\chi_1)h_B\) and
\[
D_1=\{r<2R,\ -h_B(r)<z<t_1(r)\}.
\]
Its upper wall is the flat disk \(z=0\) for \(r<3R/2\).

Start the second domain from the ball of radius \(2R/\sqrt3\)
centered at height \(-R/\sqrt3\). Its upper and lower graphs are
\[
h_{2,\pm}(r)=-R/\sqrt3\ \pm\sqrt{4R^2/3-r^2}.
\]
This entire ball lies in the ball of radius \(\sqrt3R<2R\),
and \(h_{2,+}\) has its unique zero at \(r=R\), with derivative
\(-\sqrt3\) there. Take \(\alpha=2\pi/3\). Near \(\rho=0\)
put \(f_2(\rho)=-a_4\rho^4/24\). The parametric curve
\[
x(\rho)=\cos\alpha\,\rho-\zeta f_2(\rho),\qquad
y(\rho)=\zeta\rho+\cos\alpha\,f_2(\rho)
\]
has \(x'(0)=\cos\alpha=-1/2\ne0\). By reducing its interval,
\(x'\) has constant sign and is bounded away from zero; integration
therefore gives a smooth inverse \(\rho(x)\).
It defines a smooth graph \(g(r)=y(\rho(r-R))\) on a small annulus
about \(r=R\), with \(g(R)=0\) and \(g'(R)=-\sqrt3\).
Both \(g\) and \(h_{2,+}\) are positive to the left of \(R\)
and negative to the right, after reducing the annulus. Choose a
smooth cutoff \(\chi_2\) supported there, equal to one near \(R\),
and with values in \([0,1]\). Define
\[
t_2=(1-\chi_2)h_{2,+}+\chi_2g,\qquad
D_2=\{r<2R/\sqrt3,\ h_{2,-}(r)<z<t_2(r)\}.
\]
Take the annulus sufficiently narrow that \(t_2>h_{2,-}\)
and the altered upper graph remains strictly inside the ball of
radius \(2R\). These conditions follow from the positive initial
gap, the initial margin \(2R-\sqrt3R\), and
\(g-h_{2,+}=O((r-R)^2)\).
The upper graph retains its unique zero at \(R\), since the two
functions interpolated have the same strict signs on either side.

The complete boundaries are smooth embedded one-sided surfaces.
The second agrees with its original sphere off the small annulus;
the first agrees with its original sphere near its equator, and
has a smooth flat disk at its top axis. The map from the ball of
radius \(2R\) which fixes \(r,\vartheta\) and sends
\[
z\longmapsto-h_B(r)
   +(z+h_B(r))\frac{t_1(r)+h_B(r)}{2h_B(r)}
\]
is a smooth diffeomorphism onto \(D_1\). It has positive vertical
derivative, is smooth in \(r^2\) at the axis, and is the identity
near the equator. For \(D_2\), the corresponding affine map on each
vertical interval keeps \(h_{2,-}\) fixed and sends \(h_{2,+}\)
to \(t_2\); it has positive derivative and is the identity away
from its annulus. Thus both materials are path connected and their
complete boundaries are connected; each is ball-like.

Both own exteriors are connected: points above their upper graphs
escape vertically upward, points below the lower graphs escape
downward, and those regions connect beyond the outer radius.
The entire second boundary has \(r<3R/2\), and lies strictly inside
the ball of radius \(2R\). Its lower wall is below zero; all its
nonpositive-height parts are inside \(D_1\) except for the circle
at height zero. Hence the two boundaries intersect only in
\(r=R,z=0\), with no coincident patch or additional contact.
The vertical columns of their union overlap and have lower end
\(-h_B\) and upper end \(\max(t_1,t_2)\) where both domains are
present. Vertical escape and connection outside \(r>2R\) prove
that their common exterior is connected.

The circle \(r=R,z=0\) is an exposed intersection curve of length
\(2\pi R\) and curvature \(1/R\). Its tube coordinates are exactly
the radial displacement \(x\) and height \(y=z\). Near it the
walls have the chosen graphs, with
\[
c_1=c_2=\beta_1=\beta_2=\lambda_1=0,\qquad \lambda_2=-a_4.
\]
Thus \(Q_0=1/(4R^2)<1/R^2=(2\pi/L)^2\) and
\(\Lambda_0=-a_4<0\). These are actual original CB seeds to
which Section 7 applies. They are not symmetric source surrogates;
the exclusion theorem uses their complete physical plane response.
Reflection across \(z=0\), followed by reversal of the second
fiber parameter, gives the angle \(\pi/3\) seed with the same
fourth fiber coefficient. The first wall remains a zero graph.
These are geometric choices made independently of any scattering
matching condition; \(k,d\) stay fixed. Away from the specified
collar the completion can be varied while preserving the strict
separations, smoothness and connectivity.
Section 7 supplies an interval of genuinely unmatched original
pairs and the all-degree estimate for that entire interval.

## 9. Exact scope and the remaining universal arrow

The proof allows arbitrary smooth second and third fiber jets in
the necessary residual, and arbitrary fifth and higher jets
throughout. The positive theorem permits unmatched second jets
under explicit conditions (S4). Its constant-mismatch subclass has
one common weight in the original amplitudes and contains stable
families of legal original CB pairs beyond the matched class.
The more general zero-period case uses a stated degree-dependent
positive change of amplitude before comparison.
For circular loops the drift condition is automatic for arbitrary
smooth mismatch with \(P>0\); the \(C^1\) perturbation class just proved
therefore has no residual equality constraint on its mismatch function.

CB topology is used in the geometric stability and coverage
statements to preserve membership of original pairs. It does not
force planarity, a third angle, \(P>0\), zero drift period, or the
potential bounds. The source contradiction uses the original
coefficient-one plane, its outgoing response, and both original
zero-wall traces. It does not assume equality in hidden fluid,
discard any original boundary, assume simple spectrum or
nonresonance, or bound the space of full germs a priori.

The first failures for arbitrary unmatched jets are now explicit:
\(P\) may vanish; even when \(P>0\), the drift period may be nonzero;
and even with zero period, the signed ordered-potential conditions
need not hold. These are operator and comparison obstructions,
not unexpanded residual terms. No conclusion is claimed that
CB forces any of them to fail or to hold. The universal arrow
from arbitrary original same-data X pairs to an incompatible
full-source restriction remains open. This candidate removes one
equality-constrained subclass assumption; it does not close X,
N, CB, or SC. World novelty is not assessed.


# Exact source register for the unmatched-jet candidate

Worker: max2. Reading date: 2026-10-10 UTC. Execution backend: PHAROS.
This register is evidence of source use, not verification of the candidate.
The three external_refs entries are copied without alteration from
X_STANDARD_EXTERNAL_REFS.json, already attached to accepted fact
9f9202935386ed39. The new candidate re-proves its boundary finite-order
and all-order jet arguments and does not cite a stronger unprinted
statement from that fact.

## CWGLS2012

S. N. Chandler-Wilde, I. G. Graham, S. Langdon and E. A. Spence,
*Numerical-asymptotic boundary integral methods in high-frequency acoustic
scattering*, Acta Numerica 21 (2012), 89--305.
DOI: 10.1017/S0962492912000037. No arXiv identifier is used.
Primary PDF:
https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf .
The project holds the PDF and
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt.
This round re-read text lines 700--845, especially Lemma 2.5 on
printed p.105 and Lemma 2.7 on printed p.106 (PDF pp.17--19).

The complete specialization used is stated at the start of the proof.
The paper's exterior is the complement of a bounded Lipschitz set;
application is to the complement of a ball, not a potentially nonsmooth
union of obstacles. Its field satisfies the same real-wavenumber
Helmholtz equation and Sommerfeld condition. FF4 differs by a nonzero
normalizing factor, so zero far field is unchanged. Equal fields have
difference \(O(r^{-2})\), whose squared sphere integral tends to zero.
The source refers elsewhere for the proof of Rellich's lemma; no
independent reading of that cited textbook is claimed.

## HunterPDE2

John K. Hunter, *Notes on Partial Differential Equations*, Chapter 2,
Theorem 2.10 and Corollary 2.11, printed pp.24--25, PDF pp.7--8.
Primary author-hosted chapter:
https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf .
No arXiv identifier or unverified publication year is assigned.
This round re-read the theorem and corollary and their proofs, including
the derivative-estimate Taylor remainder and the open-and-closed
equal-jet argument. The derivative estimate immediately preceding the
theorem was also inspected. No new local PDF download is claimed.

The exact used statements appear in the proof's input list. The
domain is an open connected subset of Euclidean space; the harmonic
lift \(e^{kt}u(z)\) is harmonic because
\(\Delta_{z,t}(e^{kt}u)=e^{kt}(\Delta_z+k^2)u=0\).
Apply it to each real component on the product of \(E\), or \(G_j\),
with an interval. This yields only interior continuation, with no
analytic-wall or through-material assertion.

## HunterPDE4

John K. Hunter, same notes, Chapter 4, Theorems 4.28 and 4.31,
printed pp.114 and 116, PDF pp.26 and 28, with the boundary argument
of Theorem 4.30 on printed pp.115--116.
Primary chapter:
https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf .
No arXiv identifier or unverified year is assigned. This round read
the exact statements and the boundary flattening and difference-quotient
argument. The higher-order statements cite a textbook for a detailed
general proof; that textbook was not newly inspected.

The proof states the complete Laplacian specialization used. The
paper's divergence-form principal matrix is the identity here, which
satisfies uniform ellipticity and every coefficient smoothness
requirement. Artificial outer traces are smooth by interior regularity;
a smooth lift makes the truncated solution zero-Dirichlet. Bootstrapping
an existing solution with \(f=k^2u\) plus smooth terms gives every
boundary derivative. The estimate retains an \(L^2\) term, so no
nonresonance or inverse estimate is inferred.

## Internal arguments and comparison facts

The finite boundary-order proof, tube conjugation, harmonic polynomial
recurrences, unmatched graph substitutions, gauge, nodal-interval
inequality, Wronskian argument, and original-domain deformations are
proved inside this candidate. Their proofs are not imported from
global memory, historical R007/R033, the rational-resonance draft,
or an unprinted accepted statement.

Fact 9f9202935386ed39 was retrieved with proof and supplies the exact
matched-jet comparison scope. Its statement is recovered when
\(\delta=0\). Fact e134fee5ad2d6fa8 was recalled only as an orthogonal
scope comparison and is unused. Neither N fact is a predecessor.
The proposed payload therefore has an empty internal predecessor list.
No new literature theorem or numerical assertion was needed.

## intuition
The unmatched first resonance has a variable leading coefficient and drift. Its exact all-degree conjugation yields an ordered periodic family under explicit geometric conditions; for circles the drift period is automatic. The actual plane supplies a second independent real phase at a higher finite order, which that family excludes.
