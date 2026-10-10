started_at_utc: 2026-10-10T17:51:22.365112+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a126f0-e34e-7f52-9bcc-e4dc097e8a9b
--------
user
Run_id: 20261010T175122Z_a42f7ed13658. Statement: # Unmatched second-wall jets at planar third angles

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T175122Z_a42f7ed13658/verification.json.
codex
I’ll use the three required verification skills in order, check the cited sources and fact, and write the verdict JSON to the specified path.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc "rg --files -g AGENTS.md -g GUIDANCE.md -g '9f9202935386ed39.md' -g 'e134fee5ad2d6fa8.md' -g glossary.json .." in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md
../materials/pharos_reference/AGENTS.md
../fact_graph/facts/e134fee5ad2d6fa8.md
../fact_graph/facts/9f9202935386ed39.md
../materials/research_archive/AGENTS.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/9f9202935386ed39.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

 succeeded in 0ms:
---
fact_id: 9f9202935386ed39
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix k>0 and d in S^2, and put p(z)=exp(ik d dot z). For j=1,2 let
D_j be a nonempty bounded open subset of R^3 with a complete one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j be its sound-soft total field,
where (Delta+k^2)U_j=0 in G_j, U_j=0 on Gamma_j, and s_j is outgoing.
Write F_j for the complete complex far field with the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2).
Let E be the unbounded component of G_1 intersect G_2.

Assume Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed curve C lying in a plane. Let gamma:R/(L Z)->C be an
arclength parametrization, where L>0 is its length. Assume its curvature
K(s)=|gamma''(s)| is strictly positive everywhere. Put
e(s)=-gamma''(s)/K(s), choose a constant unit normal b to its plane, and
use the tube coordinates

    X(s,x,y)=gamma(s)+x e(s)+y b.

Define the real smooth periodic function

    Q(s)=[K(s)^2-(log K(s))'']/4,

where primes denote arclength derivatives. Assume the explicit bound

    Q(s)<(2 pi/L)^2 for every s.

Assume that in this tube the two original walls have exact normal-fiber
graph descriptions, with smooth L-periodic real functions f_1,f_2:

    Gamma_1: (x,y)=(rho,f_1(s,rho)),
    Gamma_2: (x,y)=rho(cos alpha,sin alpha)
                      +f_2(s,rho)(-sin alpha,cos alpha),

where alpha is either pi/3 or 2 pi/3, and

    f_j(s,0)=partial_rho f_j(s,0)=0, j=1,2, and every s.

Put eta=cos(3 alpha), c(s)=partial_rho^2 f_1(s,0), and assume the
matched second-jet condition partial_rho^2 f_2(s,0)=eta c(s).
Define beta_j(s)=partial_rho^3 f_j(s,0),
lambda_j(s)=partial_rho^4 f_j(s,0), and

    Lambda(s)=lambda_2(s)-eta lambda_1(s)
                        -2 sqrt(3)c(s)[beta_1(s)+beta_2(s)].

The functions c, beta_1, and beta_2 need not vanish or be constant.

If Lambda(s)<=0 for every s, then F_1 and F_2 are not identical.

The exact necessary leading-jet equation under hypothetical far-field
equality is as follows; this equation requires neither the displayed
curvature bound nor the sign assumption on Lambda. Multiply the common
one-sided boundary jets of U_1,U_2 by h^(1/2), where h=1+K(s)x. Let
W_r(s,x,y) be the resulting degree-r homogeneous normal Taylor section,
and let m be the least r for which W_r is not identically zero on C.
Then m is a positive multiple of 3 and W_m=a(s) Im(x+iy)^m for a
nonzero smooth complex L-periodic function a satisfying

    (K a')'+(K^3+K'')a/4+c_m Lambda a=0,
    c_m=(m+1)(m+2)/(3 sin alpha).

Equivalently A=K^(1/2)a satisfies

    A''+[Q+c_m Lambda/K]A=0.

Every nonzero real phase projection of the physical field obeys the same
rule with its own least degree. Under the curvature and sign bounds,
the real periodic kernel at each m has dimension at most one, and there
is at most one m with a nonzero periodic kernel. This is incompatible
with the two independent real phase components of the prescribed plane
response.

For a circle of radius R>0, K=1/R and L=2 pi R, so the curvature bound
holds automatically. Its leading equation reduces to

    a''+[1/(4R^2)+R(m+1)(m+2)Lambda/(3 sin alpha)]a=0.

All walls and hidden fluid components remain those of the original pair.
No equality in a hidden common-fluid component, extension of the physical
PDE through material, analytic boundary, material nonresonance, simple
spectrum, global symmetry, or finite hidden-interface geometry is assumed.
Planarity, positive curvature, the curvature bound, and the wall-jet
conditions are additional local hypotheses. The result is a subclass
exclusion; general X, CB, and SC uniqueness are not asserted.

## proof
# Planar third-angle phase obstruction: candidate v3

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. There is no accepted fact_id for this result.
The current TASK reserves submissions to a main-assigned turn; this file
does not itself request or confer a turn.

The complete statement is in planar_third_angle_statement_v3.md. All
notations below are those of that statement. This proof does not use the
unverified orthogonal-loop candidate or rational-recurrence draft as a
predecessor. Its local polynomial calculation and its phase-rank argument
are written independently here.

## 1. The actual common jets and their finite order

The external source keys CWGLS2012, HunterPDE2 and HunterPDE4 refer to
the complete standard statements and checked hypotheses in the appended
PDE source addendum. They supply outgoing uniqueness, harmonic
analyticity/continuation, and own-wall elliptic regularity, respectively.
All new compatibility and finite-order calculations are written here.

Suppose, toward contradiction, that F_1=F_2. The outgoing difference of
the two scattered fields has zero far field. In the exterior of a ball,
expand it in spherical harmonics. Its radial coefficients are multiples
of the outgoing spherical Hankel functions. Their leading outgoing
coefficients are precisely the spherical-harmonic coefficients of the far
field, so they all vanish. Thus U_1=U_2 outside that ball. Interior unique
continuation propagates equality through the connected open set E. One
way to see the latter property here is to lift a Helmholtz solution u to
the harmonic function exp(kt)u in one higher dimension; harmonic functions
are real analytic and an analytic solution vanishing on an open set
vanishes throughout a connected domain.

Local smooth Dirichlet regularity gives C-infinity regularity of U_j up
to its own smooth boundary. In its exact local form used here, a weak
H^1 solution of a uniformly elliptic smooth-coefficient equation with
smooth forcing and smooth Dirichlet trace is smooth up to the interior
of a smooth boundary patch. Flattening the patch preserves ellipticity;
tangential difference quotients with localized zero-trace tests give
successive tangential Sobolev derivatives, and the equation, whose pure
normal coefficient is nonzero, solves for successive second normal
derivatives. Applying these estimates on successively smaller charts
and using Sobolev embedding gives every continuous derivative. For the
Helmholtz equation the forcing can be written as -k^2 U_j, so the same
estimates bootstrap its Sobolev order. Only own-wall regularity is used.
At a transverse point of C, two local
defining functions straighten the two walls simultaneously. The local
common-fluid quadrant is connected. Exposure means it meets E, hence the
entire sufficiently small common-fluid quadrant is in E. All derivatives
of U_1 and U_2 agree in that quadrant and have continuous one-sided limits
on C. The resulting full jets therefore agree along C. Both original
zero-wall identities hold for these jets. Smooth extensions through a
wall may be used to name Taylor coefficients, but no such extension is
being required to solve a PDE through material.

We will use the following boundary finite-order statement, proved in
Section 5: a nonzero real solution of the Helmholtz equation in a smooth
one-sided domain, smooth to and zero on its boundary, cannot have its
whole Taylor jet zero at a boundary point. The statement is used for real
projections of U_j. Every nontrivial real phase projection of U_j is
nonzero on its connected own exterior. Indeed, for every constant real
theta,

    Im(exp(-i theta)U_j(rd))=sin(kr-theta)+O(r^-1),

which cannot vanish identically for large r. Interior continuation then
prevents its vanishing on any nonempty interior open subset. A general
nontrivial real linear combination of Re U_j and Im U_j is a nonzero
constant multiple of such a projection. This is the one place where the
actual incident plane and its coefficient-one normalization are used to
obtain phase independence; no extra illumination is introduced.

Consequently, for the common jet or for any such nonzero real projection,
there is a least normal Taylor degree that is not identically zero as a
section on C. Otherwise every normal Taylor section and all its
s-derivatives would vanish, making the full jet zero at every point of C,
contrary to the finite-order statement. This conclusion does not assume
that the initial pointwise normal order is constant.

## 2. An exact conjugated tube equation

Put t=gamma'. Since the curve is planar and K>0, the orthonormal frame
satisfies t'=-K e, e'=K t, b'=0. Hence

    X_s=h t, X_x=e, X_y=b, h=1+K(s)x.

The compact curve has an embedded tube of sufficiently small radius,
and we restrict it so h>0. Its metric is diag(h^2,1,1). The metric
divergence formula gives

    Delta u=u_xx+u_yy+(K/h)u_x+h^-1 partial_s(h^-1 u_s).

Set w=h^(1/2)u, so u=h^(-1/2)w. Differentiating the normal terms and
then the longitudinal term gives the exact conjugated equation

    Delta_xy w+h^-2 w_ss-2 h_s h^-3 w_s
       +[k^2+K^2/(4h^2)+(5/4)h_s^2 h^-4
                             -(1/2)h_ss h^-3]w=0.     (1)

For example, the normal terms give
u_xx+(K/h)u_x=h^(-1/2)[w_xx+K^2w/(4h^2)].
For the longitudinal term, differentiating
h^-1 partial_s(h^-1/2 w)=h^-3/2 w_s-(1/2)h^-5/2 h_s w
gives the coefficients in (1) after multiplication by h^-1/2.

This equation is used on the actual one-sided domains and, by taking
boundary derivative limits, on their common formal jets. Multiplication
by h^(1/2) preserves zero-wall traces and preserves whether the entire
jet is zero. No Taylor series convergence is needed.

Let W_n(s,x,y) be the degree-n homogeneous normal Taylor section of w.
If m is the least n for which W_n is not identically zero, the lowest
equation is Delta_xy W_m=0. Its traces on the tangent rays with angles
0 and alpha vanish. Write

    H_n(x,y)=Im(x+iy)^n, C_n(x,y)=Re(x+iy)^n.

A homogeneous harmonic polynomial of positive degree m is a linear
combination of C_m,H_m. The first trace kills C_m, while the second gives
sin(m alpha)=0 for every s where the remaining coefficient is nonzero.
Because alpha is pi/3 or 2pi/3, m is a positive multiple of 3. Degree
zero also vanishes. Hence

    W_m=a(s)H_m,

where a is smooth, periodic, and not identically zero. Write
zeta=sin alpha=sqrt(3)/2 and eta=cos(3 alpha), so cos alpha=-eta/2.
Put

    l_1=(1,0), l_2=(cos alpha,sin alpha),
    n_1=(0,1), n_2=(-sin alpha,cos alpha),
    sigma=cos(m alpha) in {1,-1}.

The wall expansions are

    f_1=c rho^2/2+beta_1 rho^3/6+lambda_1 rho^4/24+O(rho^5),
    f_2=eta c rho^2/2+beta_2 rho^3/6+lambda_2 rho^4/24+O(rho^5).

All coefficients may depend smoothly and periodically on s.

The next equation is Delta_xy W_(m+1)=0. The degree m+1 boundary
values are -mc a/2 and -m sigma eta c a/2. Since
sin((m+1)alpha) is nonzero, they determine the harmonic polynomial

    W_(m+1)=a S,
    S=(mc/2)[-C_(m+1)-eta sqrt(3) H_(m+1)].           (2)

In particular S(l_2)=eta sigma S(l_1). This exact identity, also
valid after every s-derivative, is the relevant consequence of the
matched second-wall-jet condition.

At degree m, (1) gives

    Delta_xy W_(m+2)=-J H_m,
    J=a''+(K^2/4+k^2)a.

The general solution compatible with the walls at degree m+2 is

    W_(m+2)=-J r^2 H_m/[4(m+1)]+a T,                 (3)

where r^2=x^2+y^2 and T is the unique harmonic homogeneous polynomial
of degree m+2 with

    T(l_1)=t_1, T(l_2)=sigma t_2,
    t_1=-m beta_1/6+eta sqrt(3)m(m+1)c^2/4,
    t_2=-m beta_2/6-eta sqrt(3)m(m+1)c^2/4.           (4)

Here is the boundary calculation for (4). The normal derivatives
of S at the two rays are

    partial_(n_1) S(l_1)=-eta sqrt(3)m(m+1)c/2,
    partial_(n_2) S(l_2)=sigma sqrt(3)m(m+1)c/2.

The degree m+2 wall equation subtracts m beta_j a/6, with the
factor sigma at the second ray, and also subtracts half the second
wall coefficient times a partial_(n_j)S(l_j).
The second normal derivative of H_m is zero on either zero ray,
so no quadratic substitution of W_m contributes. The particular
term r^2 H_m vanishes at both rays. Since sin((m+2)alpha) is nonzero,
these data uniquely determine T. Explicitly,

    T=t_1 C_(m+2)+J_1 H_(m+2),
    J_1=(t_2-t_1 cos(2alpha))/sin(2alpha).
    
We will also use

    J_2=(t_2 cos(2alpha)-t_1)/sin(2alpha),
    partial_(n_1) T(l_1)=(m+2)J_1,
    partial_(n_2) T(l_2)=(m+2)sigma J_2,
    J_2-J_1=eta sqrt(3)(t_1+t_2),
    t_1+t_2=-m(beta_1+beta_2)/6.                     (5)

These identities follow by substituting cos(2alpha)=-1/2 and
sin(2alpha)=-eta sqrt(3)/2 in the two displayed definitions.

## 3. The first resonant equation at degree m+3

Put

    B=K a''+K'a'+(K^3+K'')a/4, V=K^2/4+k^2.

Expanding h^-2=1-2Kx+O(r^2), h_s=K'x, h_ss=K''x in (1), the
degree m+1 equation is exactly

    Delta_xy W_(m+3)=2B xH_m-(a S)''-V a S.          (6)

The degree-one correction to the longitudinal second derivative
is -2Kx a''H_m, to the first derivative is -2K'x a'H_m, and to
the multiplication coefficient is -(K^3+K'')x aH_m/2.
Their negatives give 2B xH_m. The h_s^2 term has normal degree
two and cannot contribute. No term involving W_(m+2) contributes
to the right side at degree m+1, since all terms other than
Delta_xy preserve or raise normal degree.

A particular solution of (6) is

    P=B[r^2 H_(m+1)/(4(m+2))+r^4 H_(m-1)/(8(m+1))]
           -r^2[(a S)''+V a S]/[4(m+2)].            (7)

To check it, use
2xH_m=H_(m+1)+r^2H_(m-1),
Delta_xy(r^2H_(m+1))=4(m+2)H_(m+1), and
Delta_xy(r^4H_(m-1))=8(m+1)r^2H_(m-1).
The polynomial (aS)''+VaS is harmonic and homogeneous of degree
m+1, so the last term also has the required Laplacian.

The last term in (7) has zero ray-value difference
P(l_2)-eta sigma P(l_1), because S(l_2)=eta sigma S(l_1)
and this identity survives the s-derivatives. The remaining terms
therefore give

    P(l_2)-eta sigma P(l_1)
        =B sigma zeta m/[8(m+1)(m+2)].               (8)

Indeed H_(m+1)(l_2)=sigma zeta, H_(m-1)(l_2)=-sigma zeta,
and both are zero at l_1.

We now compute the same ray-value difference forced by the walls.
Write c_1=c and c_2=eta c, and put sigma_1=1, sigma_2=sigma.
The full degree m+3 zero-wall substitution gives the required
values b_j=W_(m+3)(l_j):

    b_j= -lambda_j a m sigma_j/24
         -(beta_j/6)a partial_(n_j)S(l_j)
         -(c_j/2)partial_(n_j)W_(m+2)(l_j)
         -(c_j^2/8)a partial_(n_j)^2 S(l_j)
         -(c_j^3/48)a partial_(n_j)^3 H_m(l_j).       (9)

This list includes every possible term at this degree. A first
shift of W_m uses the fourth wall coefficient. Its second shift
could use c_j beta_j, but partial_(n_j)^2 H_m(l_j)=0.
Its third shift uses c_j^3. A first shift of W_(m+1) uses beta_j
and its second uses c_j^2; a first shift of W_(m+2) uses c_j.
All further shifts have larger normal degree. Taylor coefficients
1/2!, 1/3! give precisely the denominators in (9).

Divide b_2-eta sigma b_1 by sigma. The radial term in (3) contributes
zero to this difference, since its normal derivative at l_j equals
-J m sigma_j/[4(m+1)] and c_2=eta c_1. The sum of the two last
terms of (9) contributes zero as well: harmonicity gives

    partial_(n_j)^2 S(l_j)=m^2(m+1)sigma_j c_j/2,
    partial_(n_j)^3 H_m(l_j)=-m(m-1)(m-2)sigma_j,

so their normalized coefficients are a common factor times c_j^3,
and c_2^3-eta c_1^3=0.

The first term of (9) contributes
-m(lambda_2-eta lambda_1)a/24. The term with beta_j contributes

    -sqrt(3)m(m+1)c(beta_1+beta_2)a/12.

By (5), the harmonic T part of the c_j term contributes

    -(m+2)eta c(J_2-J_1)a/2
       =sqrt(3)m(m+2)c(beta_1+beta_2)a/12.

Combining all contributions proves

    b_2-eta sigma b_1=-m sigma Lambda a/24,
    Lambda=lambda_2-eta lambda_1
                         -2sqrt(3)c(beta_1+beta_2). (10)

At degree m+3, harmonic corrections have the form
B_1(s)C_(m+3)+B_2(s)H_(m+3). Since
sin((m+3)alpha)=0 and cos((m+3)alpha)=eta sigma,
they can attain both required values only if
b_2-eta sigma b_1=P(l_2)-eta sigma P(l_1).
Equating (8) and (10), and using m>0 and zeta>0, yields

    (K a')'+(K^3+K'')a/4+c_m Lambda a=0,
    c_m=(m+1)(m+2)/(3 sin alpha).                    (11)

Thus the k^2 terms and the variable second-jet derivatives cancel
from this necessary resonance through a specific ray-value identity;
they were not omitted from the PDE or from the wall expansions.

Finally put A=K^(1/2)a. Expanding (K a')' for a=K^-1/2 A and
dividing by K^1/2 changes (11) into

    A''+[Q+c_m Lambda/K]A=0,
    Q=[K^2-(log K)'']/4.                            (12)

The term from (K a')' is
A''-[K''/(2K)-K'^2/(4K^2)]A; adding (K^3+K'')a/4 gives
exactly Q. The transformation is real, smooth and periodic because
K>0.

This calculation holds for every possible m=3,6,9,... and for
every nonzero real phase projection with its own least degree.
It is only a necessary condition for actual one-sided jets, not
a sufficiency or reconstruction theorem for arbitrary amplitudes.

## 4. Periodicity, ordering, and the physical phase contradiction

Assume Lambda<=0 and Q<(2 pi/L)^2. Put mu=(2 pi/L)^2. For a fixed m,
consider any nonzero real L-periodic solution A of (12). Its potential
V_m=Q+c_m Lambda/K obeys V_m<=Q<mu. We first show that A has no zero.

If A and A' vanished together, uniqueness for the scalar ODE would give
A=0. Thus every zero is simple. The zeros cannot accumulate on the
compact parameter circle, since an accumulation would force both A
and A' to vanish. Because each simple zero changes sign, a nonzero
periodic solution having any zeros has at least two. Among its
consecutive nodal intervals choose one of length ell<=L/2. Integration
of (12) on this interval, whose endpoint values are zero, gives

    integral |A'|^2=integral V_m A^2<mu integral A^2.  (13)

The strict inequality follows also from compactness: max Q<mu. The
interval Dirichlet inequality instead gives

    integral |A'|^2 >= (pi^2/ell^2) integral A^2
                     >=mu integral A^2,

a contradiction. To prove the interval inequality here, write
A(t)=sin(pi t/ell)v(t) on (0,ell) and integrate the identity

    integral [A'^2-(pi/ell)^2 A^2]
       =integral sin^2(pi t/ell)v'^2 >=0.

For a smooth A with zero endpoint values the quotient v has finite
smooth endpoint extensions, and the boundary term vanishes. The
solution under discussion is smooth, so no limiting issue arises.
It follows that A is everywhere of one sign.

The real periodic kernel at any fixed m has dimension at most one.
Otherwise, a nonzero real linear combination of two independent
periodic solutions could be chosen to vanish at one specified point,
contradicting nonvanishing. A nonzero complex periodic solution is
therefore a complex constant times a positive real generator.

There is at most one m with a nonzero periodic kernel. If Lambda is
identically zero, a hypothetical nonzero periodic solution would have
a positive real generator A. Dividing A''+QA=0 by A and integrating
over the period gives

    integral Q=-integral ((log A)')^2<=0.

But periodicity of K gives integral Q=(1/4)integral K^2>0, a
contradiction. Thus in this case there is no permitted m.

If Lambda is not identically zero, suppose two different positive
multiples m<n of three admit nonzero periodic solutions, and normalize
their real generators A_m,A_n to be positive. Their Wronskian satisfies

    (A_m' A_n-A_m A_n')'
        =(c_n-c_m)(Lambda/K)A_m A_n.

Integrating over the full period yields

    0=(c_n-c_m) integral_0^L (Lambda/K)A_m A_n ds.

The right side is strictly negative: c_n>c_m, K>0, both generators
are positive, and the continuous nonpositive Lambda is negative on a
nonempty open interval. This contradiction proves the claim.

Return to the common jet of the physical field. If Lambda is
identically zero, its nonzero leading coefficient is already
impossible. Otherwise its only possible leading order is the unique
permitted m. Its coefficient a=K^-1/2 A is a complex constant times
a positive real function. Choose a constant real theta so
exp(-i theta)a is real and nonzero. Then
v_j=Im(exp(-i theta)U_j) has all normal Taylor sections through degree
m equal to zero. Multiplication by the real positive h^1/2 does not
change that assertion. Section 1 proves that v_j is a nonzero real
Helmholtz solution in its connected own exterior. By the boundary
finite-order statement it has a least nonzero normal degree n>m as a
section on C. Repeating (1)--(12) for its common jet gives a nonzero
periodic solution at n, contrary to the uniqueness of the permitted
degree. This proves F_1 and F_2 cannot be identical.

No material or hidden-fluid eigenspace was assumed simple. The real
dimension bound was proved for the necessary periodic jet equation
and its leading-order filtration. Every possible leading degree was
included. A single real local field is not asserted to be impossible
whenever Lambda is strictly negative; the contradiction uses the
actual two independent phase components.

For a circle of radius R, K=1/R, Q=1/(4R^2), and L=2 pi R. The bound
Q<(2 pi/L)^2 becomes 1/(4R^2)<1/R^2 and is automatic. Dividing (11) by
K gives the circular equation printed in the statement.

## 5. Self-contained finite boundary-order module

This section proves the boundary fact needed in Section 1. It reproduces
the substance of the historical R007/R033 mechanism as an internal proof
obligation; those source identifiers are not cited as accepted facts.

Start with a real harmonic function v in the smooth graph domain
Omega={z_n>f(z')} near zero, smooth up to and zero on its graph, with
f(0)=Df(0)=0 and |D^2 f|<=M. Assume v is nonzero on every interior open
set. For an interior center y and radius t put Z=z-y and w=t^2-|Z|^2,
and integrate over Omega intersect B_t(y). Set

    H_y(t)=integral v^2 w,
    I_y(t)=integral |grad v|^2 w^2,
    J_y(t)=integral (Z dot grad v)^2 w.

Integration of div(v grad(v)w^2), with the zero trace on the graph and
zero weight on the sphere, gives I_y=4 integral v(Z dot grad v)w.
Integration of div(Z v^2 w), followed by differentiating H_y, gives

    H_y'=(n+2)H_y/t+I_y/(2t).

The identity
div(|grad v|^2 Z-2(Z dot grad v)grad v)=(n-2)|grad v|^2,
integrated against w^2, gives

    t I_y'=(n+2)I_y+8J_y+B_y,
    B_y=integral_(boundary Omega intersect B_t(y))
                         (Z dot nu)|grad v|^2w^2,

where nu is the outward normal of Omega. To check the boundary sign,
the unweighted vector on the left has normal value
-(Z dot nu)|grad v|^2 at the graph. Cauchy--Schwarz gives
I_y^2<=16H_y J_y. Therefore N_y=I_y/H_y has nonnegative derivative
whenever Z dot nu>=0, and log H_y is convex as a function of log t.
The calculations hold first for regular radii and then in integrated
form by absolute continuity of the weighted integrals.

Choose A>M+1. Given small r>0, put a=Ar^2 and y=a e_n. For graph points
z in B_r(0),

    (z-y) dot nu
      =[z' dot Df(z')-f(z')+a]/sqrt(1+|Df(z')|^2)>=0,

using |z' dot Df-f|<=M|z'|^2/2. Thus the stated log convexity holds for
all radii t<=r-a. Define

    G(r)=integral_(Omega intersect B_r(0)) v^2(r^2-|z|^2).

The pointwise comparison of positive weights
(t^2-|z-y|^2)_+ <= ((t+a)^2-|z|^2)_+
and its reverse-center version give, at
t_1=r/4-a, t_2=r/2+a, t_3=r-a,

    H_y(t_1)<=G(r/4), H_y(t_2)>=G(r/2), H_y(t_3)<=G(r).

Consequently log convexity implies

    log[G(r/2)/G(r/4)]
      <= L(Ar) log[G(r)/G(r/2)],
    L(e)=log[(1/2+e)/(1/4-e)] / log[(1-e)/(1/2+e)]
      <=1+C e

for all sufficiently small e>=0 and a fixed finite C. On the dyadic
sequence r_j=2^-j r_0, the successive log ratios are bounded by their
initial value times product_j(1+C A r_j), which is finite. It follows
that G(r)>=c r^M_0 for some c>0 and finite M_0 at all small r.
The extension from dyadic radii uses monotonicity of G. An infinite
Taylor-order zero would instead give G(r)<=C_N r^(2N+n+2) for every
positive integer N, a contradiction.

For a real Helmholtz solution u in dimension three, v(z,t)=exp(kt)u(z)
is harmonic on the product graph domain in dimension four. The boundary
graph is independent of the extra coordinate and retains its Hessian
bound. The argument just proved applies in a small product neighborhood.
A zero full jet of u would give a zero full jet of v. Interior
nonvanishing follows from analytic continuation, so a nonzero u cannot
have an infinite-order boundary zero. This completes the needed module.

## 6. Coverage and first open arrow

The conclusion concerns original obstacles possessing the exact local
planar-curve and wall-jet geometry in the statement. The explicit
curvature bound is automatic for a circle and persists under sufficiently
small smooth perturbations of a circle. No global rotational
symmetry is required. The matched second coefficients and the third and
fourth coefficients may vary with s, and all
fifth and higher wall coefficients are unrestricted. The walls need not
be planar or analytic; nonzero fourth jets already permit curved wall
patches. Their full actual continuation away from this tube, all other
intersection loops, all hidden fluid components, and all resonant
multiplicities are retained.

The connected-material and whole-boundary-connected parts of CB are
not used to infer the local hypotheses. The statement applies to the
larger class explicitly printed, and hence to the qualifying original
CB subclass. The angle assumption is rational, in precisely a case
not excluded by leading harmonic-angle compatibility. The additional
planar-curvature and matched-wall-jet hypotheses are not a simple-spectrum or
nonresonance condition.

The result is source-sensitive in a specific limited sense: a single
real local Helmholtz field might survive the necessary equation for
one m; the prescribed plane requires two real independent phase
components and is thereby excluded. No general Cauchy transport
operator or finite-dimensional space of all germs has been assumed.
The finite phase restriction was proved from the scalar equation and
finite-order uniqueness, not posited.

The first open arrow is removal of these special local geometric and
sign hypotheses, or an alternative source-sensitive restriction that
handles arbitrary rational-angle exposed loops while preserving the
whole original pair. Neither general X nor the CB/SC target follows
from this candidate. World novelty is UNKNOWN.

# Standard PDE inputs consulted for the X candidates

Author reading: max2, 2026-10-10 UTC. This is dependency evidence, not
verifier acceptance. The actual theorems below were read, rather than
adopted from the sibling source-audit report. Mathematical calculations
of tube operators, harmonic polynomials, the boundary-frequency argument,
the interval inequality, and the Wronskian comparison are written in the
candidate proofs and are not imported results.

**CWGLS2012, outgoing uniqueness.** S. N. Chandler-Wilde, I. G. Graham,
S. Langdon, E. A. Spence, *Numerical-asymptotic boundary integral methods
in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. Lemma 2.5, printed p.105, gives the
uniform outgoing far-field expansion. Lemma 2.7, printed p.106, says:
for a connected Lipschitz exterior, a C^2 Helmholtz solution satisfying
Sommerfeld radiation and lim_(r->infinity) integral_(|x|=r)|u|^2=0
vanishes identically. Consulted local primary text:
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt, lines
700–845; corresponding PDF pp.17–19 (one-based).
Original: https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf.
In the X proof apply this only outside a large ball containing both
original obstacles. Equal FF4 far fields make the difference O(r^-2),
so the sphere integral tends to zero. The source far-field normalization
differs by 4pi, which does not affect vanishing. Continuation into E is
separate; no regularity or connectivity of hidden components is assumed.

**HunterPDE2, interior continuation.** John K. Hunter, *Notes on Partial
Differential Equations*, Chapter 2, Theorem 2.10 and Corollary 2.11,
printed pp.24–25, chapter PDF pp.7–8 (one-based), author-hosted version
read at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf.
The theorem says a C^2 harmonic function on an open subset of R^n is
real analytic. The corollary says two harmonic functions on a connected
open set with equal derivatives of every order at one point are equal
throughout that set. The proofs, based on interior derivative estimates
and the open-and-closed set of equal jets, were read. The lift
v(x,t)=exp(kt)u(x) is harmonic when (Delta+k^2)u=0, so the statements
apply separately to real and imaginary parts on the connected product
of E, or an original G_j, with an open interval. No boundary analyticity
or physical extension through material follows or is used.

**HunterPDE4, boundary regularity.** Same author and notes, Chapter 4,
Theorems 4.28 and 4.31, printed pp.114 and 116, chapter PDF pp.26 and 28
(one-based), read at https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
The needed specialization is: on a bounded C^(r+2) domain, a weak
u in H_0^1 solving -Delta u=f with f in H^r belongs to H^(r+2),
for every integer r>=0; its estimate includes ||u||_L2. The interior
version holds on compactly contained subdomains for H^1 weak solutions.
For the original exterior field, truncate outside a large sphere and
subtract a smooth lift of its artificial outer trace. Bootstrap with
f=k^2u plus the smooth lift terms; Sobolev embedding yields all boundary
derivatives. These are regularity estimates for an existing solution,
not an invertibility assumption at k^2. The chapter's preceding
boundary argument and definitions were read; its higher-order statement
refers to a textbook for a complete general proof, which is not claimed
as separately inspected.

The source definitions use a uniformly elliptic divergence-form operator;
the candidate uses the identity matrix, hence satisfies ellipticity and
every coefficient regularity requirement. The original boundaries are
C-infinity. Real-valued statements are applied to each component.

The full CWGLS PDF/text is already archived in the shared project. The
Hunter chapter statements were personally inspected using the web PDF
reader; no successful local PDF download is asserted. Two targeted
search_arxiv_theorems regularity queries were attempted; neither supplied
these exact primary standard sources. The source locations above, not an
unrelated arXiv hit, are the grounding used in the structured metadata.
No additional paper is being inferred from a search snippet.

## intuition
At the first rational resonance, matched transverse wall curvatures cancel the additional transport terms. The remaining periodic Sturm equation has at most one real phase and at most one allowable leading order under the printed geometric signs; the actual plane response forces a second independent phase with a higher order.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 本阶段持久指导

用户明确执行 materials/task_packet/TASK.md。必须先完整读取该文件及 RESEARCH_REVIEW.md、SOURCE_MAP.json；这些具体指令优先于默认无期限探索/反例搜索/自动补满 helper 的建议。

2026-10-10T15:43:52Z 主会话再次明确收到 “Read AGENTS.md and begin.”，现已开始本项目既定阶段，不重置 T0。

- UNIQUENESS_ONLY：固定单位平面波、原完整 CB 对、全部相位/源/壁/隐藏流体/共振重数。一般 CB 与 SC 未解决，不能用特殊几何替换。
- 只用本项目材料；材料不足时写 ops 的补充请求到 OPS_REQUEST.md，含基线原路径。不要扫描其他项目/归档/host 私有目录。完整已载入清单在 materials/INDEX.md。
- 两位作者 max、max2 分别推进 N/X，正式任务由 main 依据执行包第 6 节派发；ops 不代替 main 分配数学。至多 main + 两位作者 + 一次 verifier，合计 4 个 Pharos 模型任务。main 活跃期间开 helper/reviewer 前先核验空槽。
- 同一时刻至多一个 fact_submit。main 明确分配提交时段；其他作者保存候选排队。提交者等待 verifier 时仍占作者槽。没有 Pharos permit API。把此约定写入每份 TASK。
- 模型按已配置 gpt-6-astra 运行：main ultra，两位作者 max，verifier/helper 继承 max。只报告配置名，不声称知道未验证的后台身份。
- T0=2026-10-10T15:39:33+00:00；作者探索截止=2026-10-11T00:39:33+00:00；硬截止=2026-10-11T03:39:33+00:00；停止开新长轮时间=2026-10-10T23:39:33+00:00。使用真实 clock，恢复不重置。约 30 分钟控制节拍、4 小时宏观审查。无最低耗时；有证据表明无有价值下一箭头可提前进入收尾。
- 在真实 create_goal 中建立本项目唯一 Goal；不建立第二项目 Goal。阶段终点是用户预先暂停指令：用真实 update_goal paused，读回状态；主目标未解决时不标 complete。不得自动续开 epoch。
- 旧引理按真正承重需要作实际 fact_submit；accepted=true、非空真实 fact_id、无 write_error，再 fact_get(with_proof=true) 回读；保存 submit 响应 verify_log、trace 和递归前件。来源/报告/意见不自动成为 fact。
- 冻结实际承重候选后，两位新会话非作者分别重建，互不先读另一份 verdict 或作者有利评语。必须保留新命题准确范围与第一未证箭头。内部 text acceptance、独立审查、形式化、专家终审分开登记。
- 最终在项目 delivery/ 保存 TASK 第 9 节的完整产物（RESULT、STATEMENT、PROOF、STATE_DELTA、DEPENDENCY_GRAPH、INPUT_SNAPSHOT、ENVIRONMENT、ROUTES、报告、审查与 checkpoint）。一般 CB/SC 未闭合用 CHECKPOINT / UNRESOLVED，未形式化写 NOT_FORMALIZED；不得伪造 fact_id 或专家审核。
- 当成果与审查收尾完成，保存 FINAL_READY.json（实际结果与文件路径），暂停本轮 Goal。ops 会执行完整停止、Git 归档、推送新分支和远端逐文件回读。main 不自行操作 Git 远端，不自行访问归档 worktree，不覆盖 protected control/canonical/C064/原分叉/PR91。

## human-closed

2026-10-10T16:32Z ops enforcement: native /root/standard_source_audit must be cancelled with the actual cancellation tool and the exception recorded. Its notes, if any, are advice only. All replacement helpers use pharos sub with project actor/log ownership and a real four-model-cap check; native built-in helpers are outside the required OS actor accounting. This changes operations, not the mathematics.

2026-10-10T16:35Z ops follow-up: save actual targeted agent-list/status readback including descendants and the start/interrupt exception. The interrupted helper cannot be either required fresh final reviewer. Do not inspect or stop unrelated external conversations; all continuing helper work uses project-owned pharos sub.

2026-10-10T16:39Z ops full audit: record BOTH built-in exceptions, /root/material_audit (spawn 15:44:23Z, completed in the real 16:33:05Z list readback) and /root/standard_source_audit (interrupted). Both are advice/source work only and neither counts toward either fresh final review. Do not recreate either with built-ins. Ops will archive sanitized control-event evidence.

2026-10-10T16:22Z ops evidence instruction: fact 4438cebb4584682f has an acceptance/binding check but empty external_refs. Its frozen review/dependency packet must add exact standard statements, primary-source locations and hypothesis checks for the joint spectral theorem, Radon–Nikodym theorem and polynomial density (TASK §8.2). Do not alter the accepted fact silently. Ops inspection is not an independent mathematical verdict, novelty judgment or CB coverage result.

原固定族、二阶匹配、新半径/模态/供体、环面/材料管改造、近根与目标反例构造全部 human-closed（TASK 第 0 节）。候选引理的最小逻辑反检验只能服务证明审查。

## Papers the expert named

用户未在聊天中指定新论文。执行包提到的文献仅为线索；实际承重引用要读取指定版本全文并核对量词。已有历史材料不阻碍开始新数学工作，不要重验全部 133 轮作为先决条件。

## Do not cite / superseded

T038 review_packet001 的半径绑定已被 packet002 修正；不能用旧版本支持原固定族结论。历史 workflow/CHATBOX_HANDOFF 只作为旧状态，不能恢复旧任务或改变本轮 UNIQUENESS_ONLY。

文献版本核对（main，2026-10-10）：Genqian Liu arXiv:1610.03237 当前 v8 已撤回，作者注明主定理证明有缺口。旧 v7 不能作为一般唯一性的前件，仅供审查错误机制。当前页面保存在 literature/papers/1610.03237v8-withdrawal.html。

exec
/bin/bash -lc 'ls -l ../fact_graph/glossary.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
ls: cannot access '../fact_graph/glossary.json': No such file or directory

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The cited matched-jet fact states its hypotheses explicitly and has no inherited conditional-premise defect. The arXiv searches returned related results, but not the cited sources, so I’m checking the primary publications while reviewing the boundary finite-order argument.
web search: 
web search: 
exec
/bin/bash -lc "sed -n '1,160p' ../fact_graph/facts/e134fee5ad2d6fa8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e134fee5ad2d6fa8
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.

## proof
# Orthogonal exposed-loop transport: candidate v2

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. This is not a fact and cannot yet be cited as a
predecessor. Current TASK assigns the only initial submission turn to max.

## Exact scope and proposed result

Fix \(k>0\) and \(d\in\mathbb S^2\), and put \(p(x)=e^{ikd\cdot x}\).
For \(j=1,2\), let \(D_j\subset\mathbb R^3\) be nonempty bounded open obstacles
with one-sided embedded \(C^\infty\) boundaries \(\Gamma_j\), and connected
complete exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their sound-soft total fields, with \(s_j\) outgoing, and
suppose their complete complex far fields agree. All original walls and all
true-fluid components are retained. Write \(E\) for the unbounded component of
\(G_1\cap G_2\), and let \(\nu_j\) point from material into its own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(C\) along which \(\nu_1\cdot\nu_2=0\). Parametrize it by
arclength \(s\in\mathbb R/L\mathbb Z\), choosing
\(t=\gamma'=\nu_1\times\nu_2\). Set
\[
 \kappa_j=t'\cdot\nu_j,\qquad \tau=\nu_1'\cdot\nu_2,
 \qquad X(s,x,y)=\gamma(s)+x\nu_1(s)+y\nu_2(s).
\]
The compact tubular chart exists for sufficiently small \(x,y\). In this
particular chart the two original walls have unique graph descriptions
\[
 x=f(s,y)=\tfrac12\alpha_1(s)y^2+\tfrac16\beta_1(s)y^3+O(y^4),
 \qquad
 y=g(s,x)=\tfrac12\alpha_2(s)x^2+\tfrac16\beta_2(s)x^3+O(x^4).
\tag{1}
\]
Thus \(\beta_1=\partial_y^3 f(s,0)\) and
\(\beta_2=\partial_x^3 g(s,0)\), not unspecified curvature conventions.

**Proposed proposition.** If \(\tau\) is nowhere zero on \(C\), then
\[
 \boxed{\int_0^L\frac{\beta_1(s)-\beta_2(s)}{\tau(s)}\,ds=0.}
\tag{2}
\]
More precisely, the common one-sided normal Taylor jet has a least nonzero
degree \(m\), which is even and at least two. Its term of that degree is
\[
 P_m(s,x,y)=a(s)\operatorname{Im}(x+iy)^m,
\]
where \(a\) is nowhere zero and satisfies the exact real-coefficient transport
equation
\[
 \boxed{2\tau a'+\tau'a=\frac{m+1}{3}(\beta_1-\beta_2)a.}
\tag{3}
\]
In particular its complex phase is constant along the loop. There is a single
constant phase rotation of \(U_j\) for which the real and imaginary parts
have two different constant even transverse orders \(m<n\) along \(C\).
Each leading coefficient satisfies (3), with its own order in place of \(m\).

Two further necessary conditions do not require nowhere-zero twist:

1. At any simple zero \(s_0\) of \(\tau\),
   \[
    \boxed{\frac{\beta_1(s_0)-\beta_2(s_0)}{3\tau'(s_0)}
        \in\mathbb Q_{\mathrm{odd},+},}
    \qquad
    \mathbb Q_{\mathrm{odd},+}
       =\{a/b:a,b\text{ are positive odd integers}\}.
    \tag{13}
   \]

web search: Hunter Theorem 4.28 weak solution elliptic f H^k interior H^{k+2} L^2 estimate ...
web search: Chandler-Wilde Graham Langdon Spence Lemma 2.5 outgoing Helmholtz solution outside a ball uniform far-field asymptotics ...
web search: 
web search: 'Lemma 2.5' in https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf
web search: 
web search: 
codex
The primary sources support all three PDE inputs, and the boundary finite-order argument checks out. I’m now checking the normal Taylor expansion through the first resonance, especially the derivatives introduced by the unmatched second jets.
codex
The resonance calculation reproduces (S2), including the mismatch derivatives and the \(-k^2\delta\) term. The conjugation to (S5) and the comparison across all leading degrees also check out. I’m now reviewing the geometric perturbations and explicit seed domains.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

web search: 
web search: '(4.34)' in https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf
codex
The perturbations give the claimed exact mismatch and preserve the stated topology. The explicit seed domains also satisfy the geometric conditions. I found no critical errors or gaps and am writing the verification report.
exec
/bin/bash -lc 'mkdir -p /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T175122Z_a42f7ed13658' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
exec
/bin/bash -lc "cat > /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T175122Z_a42f7ed13658/verification.json <<'JSON'
{
  \"verification_report\": {
    \"summary\": \"The proof establishes the stated necessary residual and subclass exclusion. All nine sections were checked sequentially using text-only reasoning. In Section 1, the weighted harmonic identities, boundary sign, shifted-center comparisons, and dyadic iteration establish finite boundary order. Section 2 correctly obtains common jets from equality on the exposed common exterior and proves nonvanishing of every real phase projection from the prescribed plane wave. Sections 3–4 correctly derive the tube operator, both nonresonant sections, and every graph-substitution term through degree m+3. The unmatched contributions combine into (S2), including the mismatch derivatives and the frequency term; precisely one harmonic coefficient remains free at that step. Section 5 correctly treats degeneracy without dividing by P and derives the periodic conjugation (S5) under P>0 and I=0. Section 6 proves positivity and one-dimensionality of each real periodic kernel, exclusion of kernels when Lambda_* vanishes identically, and uniqueness of the admissible degree otherwise. Phase cancellation then forces a second degree and gives the physical contradiction. Sections 7–8 justify the constant and circular variable-mismatch formulas, exact mismatch under the ambient diffeomorphisms, bounds uniform over all degrees, preservation of the stated topology, and the explicit smooth seed domains at both angles. Section 9 retains the stated restricted scope. The matched specialization agrees with the statement of fact 9f9202935386ed39; the cited internal statements contain no prohibited conditional premise. No P1, P3, P5, or P6 violation was found. External references were searched through arXiv theorem search first and then verified in the specified primary sources: [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), [Hunter Chapter 2, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), and [Hunter Chapter 4, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). Their hypotheses fit the exterior-of-a-ball, harmonic-lift, and existing-solution regularity applications, respectively. No critical error or unresolved gap remains.\",
    \"critical_errors\": [],
    \"gaps\": []
  },
  \"verdict\": \"correct\",
  \"repair_hints\": \"\"
}
JSON" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261010T175122Z_a42f7ed13658/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof establishes the stated necessary residual and subclass exclusion. All nine sections were checked sequentially using text-only reasoning. In Section 1, the weighted harmonic identities, boundary sign, shifted-center comparisons, and dyadic iteration establish finite boundary order. Section 2 correctly obtains common jets from equality on the exposed common exterior and proves nonvanishing of every real phase projection from the prescribed plane wave. Sections 3–4 correctly derive the tube operator, both nonresonant sections, and every graph-substitution term through degree m+3. The unmatched contributions combine into (S2), including the mismatch derivatives and the frequency term; precisely one harmonic coefficient remains free at that step. Section 5 correctly treats degeneracy without dividing by P and derives the periodic conjugation (S5) under P>0 and I=0. Section 6 proves positivity and one-dimensionality of each real periodic kernel, exclusion of kernels when Lambda_* vanishes identically, and uniqueness of the admissible degree otherwise. Phase cancellation then forces a second degree and gives the physical contradiction. Sections 7–8 justify the constant and circular variable-mismatch formulas, exact mismatch under the ambient diffeomorphisms, bounds uniform over all degrees, preservation of the stated topology, and the explicit smooth seed domains at both angles. Section 9 retains the stated restricted scope. The matched specialization agrees with the statement of fact 9f9202935386ed39; the cited internal statements contain no prohibited conditional premise. No P1, P3, P5, or P6 violation was found. External references were searched through arXiv theorem search first and then verified in the specified primary sources: [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), [Hunter Chapter 2, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), and [Hunter Chapter 4, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). Their hypotheses fit the exterior-of-a-ball, harmonic-lift, and existing-solution regularity applications, respectively. No critical error or unresolved gap remains.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

codex
{
  "verification_report": {
    "summary": "The proof establishes the stated necessary residual and subclass exclusion. All nine sections were checked sequentially using text-only reasoning. In Section 1, the weighted harmonic identities, boundary sign, shifted-center comparisons, and dyadic iteration establish finite boundary order. Section 2 correctly obtains common jets from equality on the exposed common exterior and proves nonvanishing of every real phase projection from the prescribed plane wave. Sections 3–4 correctly derive the tube operator, both nonresonant sections, and every graph-substitution term through degree m+3. The unmatched contributions combine into (S2), including the mismatch derivatives and the frequency term; precisely one harmonic coefficient remains free at that step. Section 5 correctly treats degeneracy without dividing by P and derives the periodic conjugation (S5) under P>0 and I=0. Section 6 proves positivity and one-dimensionality of each real periodic kernel, exclusion of kernels when Lambda_* vanishes identically, and uniqueness of the admissible degree otherwise. Phase cancellation then forces a second degree and gives the physical contradiction. Sections 7–8 justify the constant and circular variable-mismatch formulas, exact mismatch under the ambient diffeomorphisms, bounds uniform over all degrees, preservation of the stated topology, and the explicit smooth seed domains at both angles. Section 9 retains the stated restricted scope. The matched specialization agrees with the statement of fact 9f9202935386ed39; the cited internal statements contain no prohibited conditional premise. No P1, P3, P5, or P6 violation was found. External references were searched through arXiv theorem search first and then verified in the specified primary sources: [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), [Hunter Chapter 2, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), and [Hunter Chapter 4, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). Their hypotheses fit the exterior-of-a-ball, harmonic-lift, and existing-solution regularity applications, respectively. No critical error or unresolved gap remains.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
tokens used
112,768
{
  "verification_report": {
    "summary": "The proof establishes the stated necessary residual and subclass exclusion. All nine sections were checked sequentially using text-only reasoning. In Section 1, the weighted harmonic identities, boundary sign, shifted-center comparisons, and dyadic iteration establish finite boundary order. Section 2 correctly obtains common jets from equality on the exposed common exterior and proves nonvanishing of every real phase projection from the prescribed plane wave. Sections 3–4 correctly derive the tube operator, both nonresonant sections, and every graph-substitution term through degree m+3. The unmatched contributions combine into (S2), including the mismatch derivatives and the frequency term; precisely one harmonic coefficient remains free at that step. Section 5 correctly treats degeneracy without dividing by P and derives the periodic conjugation (S5) under P>0 and I=0. Section 6 proves positivity and one-dimensionality of each real periodic kernel, exclusion of kernels when Lambda_* vanishes identically, and uniqueness of the admissible degree otherwise. Phase cancellation then forces a second degree and gives the physical contradiction. Sections 7–8 justify the constant and circular variable-mismatch formulas, exact mismatch under the ambient diffeomorphisms, bounds uniform over all degrees, preservation of the stated topology, and the explicit smooth seed domains at both angles. Section 9 retains the stated restricted scope. The matched specialization agrees with the statement of fact 9f9202935386ed39; the cited internal statements contain no prohibited conditional premise. No P1, P3, P5, or P6 violation was found. External references were searched through arXiv theorem search first and then verified in the specified primary sources: [CWGLS2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf), [Hunter Chapter 2, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf), and [Hunter Chapter 4, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf). Their hypotheses fit the exterior-of-a-ball, harmonic-lift, and existing-solution regularity applications, respectively. No critical error or unresolved gap remains.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
