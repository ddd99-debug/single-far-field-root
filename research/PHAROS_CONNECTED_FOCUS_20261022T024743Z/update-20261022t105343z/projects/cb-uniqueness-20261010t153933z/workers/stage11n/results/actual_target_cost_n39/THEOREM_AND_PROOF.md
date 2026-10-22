# Actual outgoing target budget and the same-collar propagation comparison

stage11n, round39. execution_backend: PHAROS.
**AUTHOR_UNVERIFIED. No gate is assigned or used.**

This is one integrated actual-target budget candidate and a precise failure
of one proposed combination of estimates. The positive assertions below
are author work, not fact-graph results. The comparison uses R2B31's stated
cost formula as an unverified candidate input; it does not promote that
formula to an accepted theorem. No physical pair or iteration is asserted.

## 1. Actual objects, the forward neighborhood, and the conclusion

Fix the prescribed \(k>0\), \(d\in S^2\), and

\[
p(x)=e^{ikd\cdot x}
\]

with coefficient exactly one. A legal CB body has nonempty bounded
path-connected material, compact connected smooth embedded one-sided
complete boundary, and connected complete own exterior. Fix independently
a finite legal body \(D_0\) and a legal body \(B\) with real analytic complete
boundary \(\Sigma\), \(\overline {D_0}\Subset B\), and connected shell.
One may freeze a strictly positive parameter body from accepted fact
**710f3a7e2925744b** as \(D_0\). The conclusion is not restricted to that
construction. \(B\) may have genus one; it is not assumed spherical,
nonresonant, star shaped, or an approximate zero wall.

Choose an enclosing sphere \(S_R\), a fixed compact set inside \(B\)
containing a neighborhood of \(\overline {D_0}\), and smooth ambient
diffeomorphisms \(F\) supported in that set. Thus \(F\) is the identity on
a whole neighborhood of \(\Sigma\) and of \(S_R\). Require

\[
\|F-\mathrm{id}\|_{C^4(\mathbb R^3)}\le t_0,\qquad
t_0\le\tfrac12,\qquad
M_0(26+5k^2)t_0<1.                                      \tag{1}
\]

The chosen \(C^4\) norm dominates the operator norm of \(DF-I\).
Here \(M_0\) is the norm of the complete outgoing weak inverse on

\[
V_0=\{v\in H^1(B_R\setminus\overline {D_0}):
                 v|_{\partial D_0}=0\}.
\]

Take \(t_0\) smaller if necessary so that all \(D=F(D_0)\) have

\[
\operatorname{dist}(\partial D,\Sigma)\ge g_*>0.          \tag{2}
\]

These conditions preserve all three CB connectedness conditions and the
whole shell: \(F(B)=B\) and \(F(B\setminus\overline {D_0})
=B\setminus\overline D\). No comparison of the two scattering fields is
used to define this neighborhood.

Let \(\Lambda_R^+\) be the full outgoing sphere DtN. On \(V_0\) define the
original incident load

\[
\mathfrak l_p(v)=\langle(\partial_R-\Lambda_R^+)p,
                                  \overline{v|_{S_R}}\rangle,\qquad
L_0=\|\mathfrak l_p\|_{V_0'}.
\]

Let \(M_B,L_B\) be the corresponding inverse norm and original-load norm
on \(B_R\setminus\overline B\), with zero trace on all of \(\Sigma\).
These are separate constants for the separate physical problems. Put

\[
A_D=\frac{4M_0L_0}{1-M_0(26+5k^2)t_0},\qquad A_B=M_BL_B. \tag{3}
\]

The harmless factor 4 pays the change from pulled-back to physical \(H^1\)
norms. All norms are complete norms, with no removed modes or sources.

For the actual coefficient-one fields \(U_D=p+s_D\), \(U_B=p+s_B\), set

\[
T=U_D|_\Sigma,\qquad Q=\partial_NU_D|_\Sigma,\qquad
R_-=\Lambda_B^-T,\qquad
\delta=\operatorname{Im}(\overline Q R_-),\qquad
\Delta_\delta=\|\delta\|_{L^2(\Sigma)}.
\]

\(N\) is the material-outward normal of \(B\). For complete boundary
data \(f\), \(E_B^\pm f\) denotes the unique outgoing/incoming homogeneous
Helmholtz solution on \(G_B=\mathbb R^3\setminus\overline B\) with trace
\(f\); \(\Lambda_B^\pm f=\partial_NE_B^\pm f|_\Sigma\).
For any outgoing field \(v\), its complete far field \(F_v\) is normalized
by \(v(r\omega)=e^{ikr}F_v(\omega)/(4\pi r)+O(r^{-2})\).
Define

\[
P=\frac{k}{16\pi^2}\|F_{E_B^+T}\|_{L^2(S^2)}^2.
\]

If \(T=0\), take \(\sigma_0=z=0\); no correction or control is needed
for this linear target. Below assume \(T\ne0\). Accepted
**3079f11ab880c409** then gives the following exact alternatives:
\(P>0\); if \(\Delta_\delta=0\), no real outer velocity
can pay the scalar requirement, and the present corrected target is not
available. If \(\Delta_\delta>0\), use the actual canonical real velocity

\[
\sigma_0=P\delta/\Delta_\delta^2,\qquad
z=-T-Q\sigma_0,\qquad Z=E_B^+z.                         \tag{4}
\]

It obeys \(\int_\Sigma\sigma_0\delta=P\) and

\[
\ell_*(z)=0,\qquad
\ell_*(f)=\operatorname{Re}\langle f,
                       \overline{i(Q-\Lambda_B^-T)}\rangle.
                                                               \tag{5}
\]

The functional in R2B31 is \(-\ell_*\), so its required kernel is exactly
the same one. Define the named small norm to be

\[
e_z=\|z\|_{H^{1/2}(\Sigma)}.                            \tag{6}
\]

This is the full corrected wall trace norm. It is not a far-field norm,
a finite projection, a norm of \(-U_D\) on an open collar, or a control
preimage norm. An error proportional to any explicitly named larger full
residual norm can be treated by replacing \(e_z\) by that norm below.
In particular one may use

\[
e_{\mathrm{full},m}=\|T\|_{H^m}+\|z\|_{H^m}
 +\|\Lambda_B^+T\|_{H^{m-1}}+\|\Lambda_B^+z\|_{H^{m-1}},\quad m\ge2.
                                                               \tag{7}
\]

The candidate conclusions are as follows.

**Actual collar and budget.** There are a fixed positive real continuation
width, a fixed positive complex width, and finite constants \(C_0,C_1\),
depending on \(k,B,S_R\), a finite analytic atlas of \(\Sigma\), its
analytic coefficient bounds, \(g_*\), and the fixed exterior inverse/trace
constants, such that every target (4) continues as one homogeneous field
across a complete inward collar. The widths are independent of \(F\),
\(P\), \(\Delta_\delta>0\), and their amplitudes. A sufficient independent
amplitude budget is

\[
A=C_0\left[A_B+A_D+
           \frac{P A_D^3}{\Delta_\delta^2}\right].       \tag{8}
\]

Increasing \(C_0\) once ensures \(e_z\le A\). This budget is obtained from
the actual forward problems and the exact scalar correction. It does not
assume \(M/e_z\) bounded. Its displayed scalar denominator is not hidden
in a uniform constant. All assertions are also valid with the coarser
budget \(C_1[A_B+A_D+A_D^5/\Delta_\delta^2]\).

**Interpolation on a specified collar.** Choose once a positive \(b\)
smaller than \(g_*/8\), one sixteenth of the reach of \(\Sigma\), one sixteenth of the
available real continuation width, and the fixed exterior truncation
margin. For

\[
0<a\le b/6,\qquad
\Psi(y,t)=y-tN(y),\qquad
\mathcal A_a=\Psi(\Sigma\times(-a,5a/2)),
\]

let \(M_a=\|Z\|_{H^1(\mathcal A_a)}\). Then

\[
\boxed{
 M_a\le C_I(a) A^{1-\theta(a)}e_z^{\theta(a)},\qquad
 \theta(a)=\frac{\log[2b/(b+3a)]}{\log2}.
}                                                        \tag{9}
\]

The constant may be taken of the form

\[
C_I(a)\le C_{\mathrm{fixed}}(1+a^{-3}),                  \tag{10}
\]

after fixing the geometric length units. The constant includes \(b,k\),
the exterior Dirichlet norm of \(B\), and a bound for the collar volume.
No bound in (10) is claimed as \(b\downarrow0\).

**Failure of the supplied balance on the same geometry.** Use exactly
the equal-radius \(r,2r,4r\) construction of R2B31 on this \(a\)-collar.
Write \(q_D=\partial_{n_D}U_D|_{\partial D}\), with the material-outward
normal \(n_D\). Choose a compact control patch on which \(q_D\ne0\),
and a smaller open patch on which its cutoff is one. Such a patch
exists: otherwise the zero Dirichlet and Neumann data, by local zero
extension and analytic uniqueness, would force \(U_D=0\) in its
connected exterior, contrary to the original plane at infinity.
Choose its initial source-correction ball centered on the controlled
inner wall with radius at most \(g_*/8\), as its proof permits. Its second
chain starts in that ball and ends in a cover of the complete
\(\Sigma_{2a}\), stays in \(B_a\setminus\overline D\), and has a common
radius \(r\). Let \(n(a)\) count all enlargements as in R2B31, and set

\[
\beta(a)=2^{-n(a)-1},\qquad \mu(a)=\beta(a)^{-1}-1.
\]

Every such construction satisfies \(n(a)\ge g_*/a\). Consequently the
interpolation exponent in (9), used with that same chain, satisfies

\[
\boxed{
1-\theta(a)>\beta(a),\qquad
\theta(a)(1+\mu(a))-\mu(a)
=1-\frac{1-\theta(a)}{\beta(a)}<0.
}                                                        \tag{11}
\]

Thus these two particular paid upper estimates do not establish a small
control cost from \(e_z\downarrow0\), even if \(A\) and the scalar cost
were separately kept bounded. Reducing \(a\) does not repair (11).
This is a failure of the proposed certificate, not a lower-bound
impossibility theorem for actual target controls. A sharper actual-target
estimate or a different propagation estimate remains a separate option.

## 2. Full original-source budget at its correct scope

The fixed exterior inverse is available at the linear scope of accepted
710f3a7e2925744b, proof §1. It is obtained with the whole outgoing sphere
DtN, Fredholm index zero, the outgoing imaginary flux, and continuation
in the connected own exterior. It does not require absence of interior
Dirichlet eigenvalues.

Here is the forward perturbation calculation used in original C137,
P306–341, at precisely that scope. If \(J=\det DF\) and

\[
G_F=JDF^{-1}DF^{-T},
\]

the pulled-back weak form is

\[
\mathfrak a_F(w,v)=\int_{B_R\setminus\overline {D_0}}
 (G_F\nabla w\cdot\nabla\overline v-k^2Jw\overline v)
 -\langle\Lambda_R^+(w|_{S_R}),\overline{v|_{S_R}}\rangle.
\]

Only \(U_D-p\) is outgoing. The total field therefore has the unchanged
load \(\mathfrak l_p\), because \(F\) is the identity on an entire sphere
collar. The elementary three-dimensional matrix bounds in the C137
calculation are

\[
\|G_F-I\|_\infty\le26t_0,\qquad
\|J-1\|_\infty\le5t_0,\qquad
\|\mathfrak A_F-\mathfrak A_0\|_{V_0\to V_0'}
 \le(26+5k^2)t_0.
\]

Neumann inversion gives the denominator in (3). The physical \(H^1\)
norm is at most 4 times the pulled-back one when \(\|DF-I\|\le1/2\):
the singular values of \(DF\) lie in \([1/2,3/2]\), hence \(J\le27/8\)
and \(\|DF^{-1}\|\le2\). Thus

\[
\|U_D\|_{H^1(B_R\setminus\overline D)}\le A_D,\qquad
\|U_B\|_{H^1(B_R\setminus\overline B)}\le A_B.           \tag{12}
\]

The load constants can be evaluated without unknown field norms, using
the fixed sphere trace constant and

\[
\|\mathfrak l_p\|
\le C_{\rm tr}\sqrt{4\pi R^2}
 \{k+\|\Lambda_R^+\|\sqrt{1+k^2}\}.
\]

In particular (12) uses the original unit amplitude, every harmonic, all
original walls, and all actual fluid. The estimate for \(U_B\) uses
\(B\)'s own inverse; it is not inherited from \(D_0\)'s inverse.

C137's inverse does **not** continue \(U_B\) into its material. We supply
that new local analytic-boundary step next. Also, the \(C^4\) neighborhood
in (1) suffices for this forward and separated-target budget only. It
does not by itself bound the arbitrarily high wall/patch derivatives
needed for a uniform R2B31 control theorem over moving \(D\)'s. The cost
comparison below is at each frozen geometry.

## 3. The exact analytic-boundary input and its applicability

The external input is the finite analytic estimate of Martin Costabel,
Monique Dauge and Serge Nicaise, *Analytic Regularity for Linear Elliptic
Systems in Polygons and Polyhedra*, arXiv:1002.1772v3 (2011), Proposition
2.1, with its proof in the authors' *Corner Singularities and Analytic
Regularity for Linear Elliptic Systems, Part I: Smooth domains* (2010),
Theorem 2.7.1, equation \(2.68\). Primary source:

<https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf>.

The full relevant local statement is: let a second-order elliptic system
have analytic coefficients on a domain and an analytic boundary portion;
let analytic order-one/order-zero boundary operators satisfy the
Shapiro–Lopatinskii covering condition. On two nested bounded local
domains \(W\Subset_{\rm local}W'\), whose physical boundary is contained
in that portion, there is \(C_{\mathrm{an}}\), independent of the solution
and integer \(j\ge2\), such that for \(u\in H^2(W')\), whenever the
right-hand side is finite, the local regularity estimate is

\[
\frac{|u|_{H^j(W)}}{j!}\le C_{\mathrm{an}}^{j+1}
 \left[\sum_{l=0}^{j-2}\frac{
 |Lu|_{H^l(W')}+\|\mathcal Tu\|_{H^{l+1/2}(\Gamma')}
 +\|\mathcal Du\|_{H^{l+3/2}(\Gamma')}}{l!}
 +\|u\|_{H^1(W')}\right].                              \tag{13}
\]

For pure Dirichlet data the order-one operator is absent and
\(\mathcal D u=u|_{\Gamma'}\). In our application \(L=-\Delta-k^2\)
acts separately on the real and imaginary parts. Its principal symbol
is \(|\xi|^2\), and the decaying half-space principal solution at a
nonzero tangential frequency is a multiple of
\(e^{-|\xi'|x_3}\); its Dirichlet value is that multiple. The covering
condition holds. Flattening the fixed analytic boundary preserves
ellipticity and analytic coefficients. \(k\) is fixed; no high-frequency
resolvent assumption is imported.

The source proof was read, including its nested tangential estimates,
analytic commutator bounds, recovery of second normal derivatives from
the PDE, and finite analytic coordinate changes. Its Remark 2.6.8
records dependence on the local \(H^2\) estimate, inverse normal
coefficient, chart radii and analytic coefficient moduli. Those quantities
are all fixed for \(B\). The theorem is local, so an exterior collar can
be used inside a bounded truncation without imposing extra artificial
boundary conditions on its outer edge. Smooth exterior regularity first
provides the required local \(H^2\) solution.

To spell out the quantitative consequence, fix nested analytic charts of
\(\Sigma\) with complex neighborhoods of radius \(\rho\). If the analytic
Dirichlet datum has holomorphic sup norm at most \(H\) there, Cauchy
estimates on smaller charts bound its \(H^{l+3/2}\) norm by
\(C H K^{l+2}(l+2)!\). In (13) the finite sum is bounded by
\(C H K_1^j\), after increasing \(K_1\); its polynomial factors in \(j\)
are absorbed into \(K_1^j\). Local Sobolev embedding after two additional
derivatives and a fixed shrink gives

\[
\sup_{\overline W}|\partial^\alpha u|
 \le C(H+\|u\|_{H^1(W')})K_2^{|\alpha|}|\alpha|!.
                                                               \tag{14}
\]

The constants \(K_1,K_2\) depend on the data radius and the fixed atlas,
not on \(H\) or \(u\). The boundary Taylor series therefore converge in
ambient complex balls of a common radius smaller than \(1/(6K_2)\),
with sup norm bounded by the same amplitude in (14).

Here is why this gives one complete germ rather than unrelated local
extensions. Refine to a finite cover by normal-coordinate chart boxes.
Their overlaps have the form of overlaps of boundary chart patches times
a two-sided normal interval, each component meeting the original exterior
side. The analytic extensions agree on those exterior open subsets, hence
on each connected overlap by analytic identity. They glue throughout a
uniform complete real collar. The PDE also extends by analytic identity.
Interior factorial estimates for this now-defined real homogeneous field
give a single holomorphic extension on a fixed smaller complex tube.
This last gluing uses balls inside the real domain of the glued field;
it does not presume that an arbitrary overlap of two boundary-centered
balls already meets the physical exterior.

## 4. Applying the boundary estimate to the actual scalar target

All widths in this paragraph are chosen from the fixed atlas, \(g_*\),
and the exterior operator constants, before any amplitudes are estimated.
The gap in (2) and interior Helmholtz factorial estimates give analytic
norm bounds

\[
\|T\|_{\mathcal A_{\rho_1}}+
\|Q\|_{\mathcal A_{\rho_1}}\le C A_D.                   \tag{15}
\]

\(\mathcal A_{\rho}\) here means the maximum of the holomorphic sup
norms in the fixed real-symmetric boundary charts at radius \(\rho\).
It is not a reachable-image norm. The normal has the fixed analytic
extension supplied by the same charts.

The complete incoming Dirichlet inverse gives

\[
\|E_B^-T\|_{H^1(B_R\setminus\overline B)}
 \le K_B\|T\|_{H^{1/2}}\le C A_D.
\]

Applying (13)–(14) to that actual incoming solution and then taking its
normal derivative proves, on a fixed smaller radius,

\[
\|R_-\|_{\mathcal A_{\rho_2}}\le C A_D,\qquad
\|\delta\|_{\mathcal A_{\rho_2}}\le C A_D^2.           \tag{16}
\]

For the second assertion, the complexification of conjugation in real
charts is \(f^\#(\zeta)=\overline{f(\overline\zeta)}\).
Thus the holomorphic extension of the real function \(\delta\) is
\((Q^\#R_--Q R_-^\#)/(2i)\). Its bound is the product bound in (16).
No nonvanishing of \(Q\) is needed.

The scalar cost is exact:

\[
\|\sigma_0\|_{L^2}=P/\Delta_\delta,\qquad
\|\sigma_0\|_{C^j}=\frac{P\|\delta\|_{C^j}}{\Delta_\delta^2},\qquad
\|\sigma_0\|_{\mathcal A_{\rho_2}}
 \le\frac{C P A_D^2}{\Delta_\delta^2}.                  \tag{17}
\]

Cauchy–Schwarz shows that the \(L^2\) value in (17) is the minimum over
all real scalar-paying velocities: \(P=\int\sigma\delta\le
\|\sigma\|_2\Delta_\delta\), with equality for (4).
There is no geometric smallness conclusion in (17).

Apply the zero-data version of (13) to the physical \(U_B\), using its
own bound \(A_B\). This constructs its homogeneous analytic continuation
through \(\Sigma\). In the exterior the exact identity is

\[
E_B^+[-T]=U_B-U_D=s_B-s_D.                              \tag{18}
\]

Its normal data are \(q_B-Q=-\Lambda_B^+T\), where
\(q_B=\partial_N U_B=\partial_Np-\Lambda_B^+(p|_\Sigma)\).
They are not \(-Q\).

The datum \(Q\sigma_0\) is analytic at the fixed radius in (16) and has
norm at most \(C P A_D^3/\Delta_\delta^2\). The full outgoing Dirichlet
bound controls \(E_B^+(Q\sigma_0)\) in the exterior \(H^1\) norm by
that same quantity. Applying (13) again gives its genuine homogeneous
continuation with a radius independent of the amplitude. Therefore

\[
\widetilde Z=\widetilde U_B-U_D-
                         \widetilde{E_B^+(Q\sigma_0)}   \tag{19}
\]

is the required continuation of \(E_B^+z\), with bound (8) on a fixed
real collar and smaller complex tube. In particular it is homogeneous
on the entire \(G_{B_{3a}}\) for every \(a\) allowed above. Agreement
with the outgoing solution on \(G_B\) glues this collar to the whole
exterior. Unique continuation gives uniqueness of this extension.

Formula (19) uses actual \(U_B\) and actual \(U_D\). Extending \(U_B\)
by zero into \(B\) would instead leave the wall distribution
\(q_B\delta_\Sigma\); it would give \(-U_D\) as the inner expression
in (18), with the wrong normal data. That construction is nowhere used.

The coarser budget following (8) uses
\(P=\operatorname{Im}\langle\Lambda_B^+T,\overline T\rangle
\le\|\Lambda_B^+\|\|T\|_{H^{1/2}}^2\le C A_D^2\).
This is an upper bound only. Positivity of \(P\) does not make radiation
coercive in the full trace norm.

## 5. Explicit interpolation from the outgoing small norm

For \(y\in\Sigma\), put \(c_y=y+bN(y)\). Since \(b\) is below the reach,
the open ball \(B_b(c_y)\) is contained in \(G_B\). The larger ball
\(B_{2b}(c_y)\) lies at inward signed distance less than \(b\) from \(B\),
so it is contained in the real continuation region together with the
physical exterior. The outer truncated sphere was chosen to contain all
these balls with positive margin.

On that region lift \(\widetilde Z\) to

\[
H(x,t)=e^{kt}\widetilde Z(x).
\]

It is harmonic in four real dimensions. The full outgoing inverse for
\(B\), applied to \(z\), gives

\[
\|H\|_{L^2(B_b^4(c_y,0))}\le C_E e_z,\qquad
\|H\|_{L^2(B_{2b}^4(c_y,0))}\le C_A A.                 \tag{20}
\]

The first bound only integrates real exterior values. The second is the
independent continuation budget; the factors from \(e^{kt}\) and the
four-dimensional section lengths depend only on \(k,b\).

For a complex harmonic function, orthogonality of its homogeneous
harmonic terms gives

\[
\|H\|_{L^2(B_s^4)}^2=\sum_{j\ge0}c_j s^{2j+4},\qquad c_j\ge0.
\]

Hölder's inequality therefore proves logarithmic convexity in \(\log s\).
At the three radii \(b,b+3a,2b\) it gives

\[
\|H\|_{L^2(B_{b+3a}^4(c_y,0))}
 \le(C_Ee_z)^{\theta(a)}(C_AA)^{1-\theta(a)}.           \tag{21}
\]

Every \(x=\Psi(y,t)\in\mathcal A_a\) has
\(|x-c_y|=|b+t|\le b+5a/2\). Its distance from the boundary of the
middle four-ball, at \(t_{\rm lift}=0\), is at least \(a/2\).
The harmonic mean-value and derivative estimates on a four-ball of
radius \(a/4\) give

\[
|\widetilde Z(x)|+|\nabla\widetilde Z(x)|
 \le C(a^{-2}+a^{-3})
              (C_Ee_z)^{\theta(a)}(C_AA)^{1-\theta(a)}.
\]

For completeness the derivative bound follows by differentiating the
harmonic Poisson formula on a concentric intermediate sphere; an
intermediate surface \(L^2\) bound follows by integration in radius.
It scales as the inverse cube of the radius in dimension four. The constants are
uniform in \(y\). Integrating over the complete collar proves (9)–(10).
If \(e_z=0\), outgoing uniqueness gives \(Z=0\), so the same conclusion
holds without division by \(e_z\).

This proof exhibits the actual exponent. In particular

\[
1-\theta(a)=\frac{\log(1+3a/b)}{\log2};                \tag{22}
\]

it cannot be varied independently of the collar depth.

## 6. The same R2B31 chain forces the incompatible inequality

This is a geometric count of the specific chain in the supplied
candidate, not a new audit of R2B31's functional-analytic proof.

Its shell chains stay inside
\(\Omega_a=B_a\setminus\overline D\). Let \(x\in\Sigma_{2a}\)
belong to a final radius-\(r\) ball centered at \(c_J\). This covers
also the radius-\(r/2\) real ball obtained by four-dimensional reduction.
The radius-\(4r\) ball centered at \(c_J\) must remain inside
\(\Omega_a\). Since \(\operatorname{dist}(x,\Sigma_a)=a\),

\[
4r\le\operatorname{dist}(c_J,\Sigma_a)
 \le a+|c_J-x|\le a+r,\qquad r\le a/3.                 \tag{23}
\]

The initial center \(c_0\) is in the chosen source-correction ball, so
\(\operatorname{dist}(c_0,\partial D)\le g_*/8\).
At the other end,

\[
\operatorname{dist}(c_J,\partial D)\ge g_*-2a-r.
\]

Because consecutive centers have distance at most \(r\), the number
\(J\) of shell-chain enlargements obeys

\[
Jr\ge |c_J-c_0|\ge7g_*/8-2a-r,\qquad
J\ge\frac{21g_*}{8a}-7.                               \tag{24}
\]

For \(a\le b/6\le g_*/48\), this is greater than \(g_*/a\).
Including the initial crossing chain and final cover can only increase
the total \(n(a)\). Any deliberately larger exponent count also only
weakens the cost bound. Thus

\[
\beta(a)=2^{-n(a)-1}\le2^{-g_*/a-1}<a/g_* .            \tag{25}
\]

For \(0<a/b\le1/6\), the elementary inequality
\(\log(1+s)\ge s/(1+s)\) gives

\[
1-\theta(a)\ge\frac{2a}{b\log2}
 \ge\frac{16a}{g_*\log2}>a/g_*.                       \tag{26}
\]

Equations (25)–(26) prove (11) throughout the whole allowed range of
collar depths, not just in a limit.

R2B31's formula is an error \(\varepsilon M_a\) and control cost
\(C_m\varepsilon^{-\mu(a)}M_a\) in \(H^{m+2}(\partial D)\).
If that candidate is available, a requested absolute error
\(\kappa e_z\), \(0<\kappa<1\), therefore leads to the upper certificate

\[
\|g\|_{H^{m+2}}\le C_m\left[M_a+
                        \kappa^{-\mu(a)}M_a^{1+\mu(a)}e_z^{-\mu(a)}
                   \right].                           \tag{27}
\]

Indeed use \(\varepsilon=\min\{1/2,\kappa e_z/(2M_a)\}\);
this also treats the case where \(M_a/e_z\) is already small.
Substituting (9) into the second term gives the factor

\[
C_m\kappa^{-\mu(a)}C_I(a)^{1+\mu(a)}
 A^{(1-\theta(a))(1+\mu(a))}
 e_z^{\,1-(1-\theta(a))/\beta(a)}.                     \tag{28}
\]

The power of \(e_z\) is strictly negative by (11). The first term in
(27) does not remove this failure of the second bound. The exact unpaid
inequality for this architecture is

\[
1-\theta(a)<\frac1{1+\mu(a)}.
\]

With the tangent-ball exponent, a different cost estimate would have
to improve \(\mu(a)\) below \(\theta(a)/(1-\theta(a))\), of order
\(b/a\) as \(a\downarrow0\). The supplied common-radius chain instead
has \(1+\mu(a)\ge2^{g_*/a+1}\). We have not proved that this latter
growth is necessary for the best control; it is the growth of the
particular proved construction. Nor have we proved that (9) is optimal
on the actual residual family. These are exactly the two places where
a different estimate could change the conclusion.

The common-radius hypothesis concerns the shell chains; the initial
crossing chain may use its own smaller radius, as R2B31 permits.
Adaptive radii, another
quantitative continuation theorem, or a direct source-specific control
must be proved before replacing \(n(a)\). Neither changing \(a\) while
freezing \(\mu\) nor naming \(\theta\) arbitrarily close to one is allowed.
The strong observation tube in R2B31 also sits at distance of order \(a\)
from its auxiliary source wall; this construction supplies no common
positive output width as \(a\downarrow0\).

## 7. Scalar, near-root, and finite-design limits

The source-independent collar has been paid locally. This is more than
smoothness of a wall trace, but less than continuation to an inner control
surface near \(D\). No source has been moved into \(D\), and no such deep
continuation is needed by R2B31's stated inward-collar hypothesis.

The scalar still has to fit the actual geometric margin. For a specified
\(C^j\) safety allowance \(\eta_j\), its exact required inequality is

\[
\frac{P\|\delta\|_{C^j}}{\Delta_\delta^2}\le\eta_j,    \tag{29}
\]

with the necessary \(L^2\) bound \(P/\Delta_\delta\) retained. Neither
accepted fact 3079f11ab880c409 nor a qualitative assertion \(\Delta_\delta>0\) proves
(29). If a smooth unlocking family has fixed \(P_0>0\),
\(\delta_t=t\dot\delta_0+O(t^2)\) and
\(\dot\delta_0\not\equiv0\), then the same exact formula gives

\[
\|\sigma_0(t)\|_2
 =\frac{P_0}{|t|\|\dot\delta_0\|_2}+O(1).
\]

This checks the cost warning in A37 without using its unverified
existence proof for such a family. It supplies no uniform near-root
estimate: as \(T\to0\), both \(P\) and \(\delta\) change, and their
relative behavior has not been specified. There is no uniform lower
bound \(P\ge c\|T\|^2\) in the complete trace space available here.

A finite nonexcluded observer can be specified geometrically, but
that does not supply the missing smallness. For example, enclose \(D_0\)
in a ball about 0, and choose an orthonormal frame \(e_1,e_2,d\).
Take a circle of radius \(2b_0\) whose center is
\(2b_0e_1\), in the plane perpendicular to \(d\); it passes through 0.
Its solid tube of radius \(b_0\) is an analytic genus-one CB body \(B\)
containing the ball of radius \(b_0\) about 0. Choose a sufficiently large
finite \(b_0\) from the actual decay bound of \(s_{D_0}\), so that

\[
|T|\ge1/2\quad\hbox{on all }\Sigma.
\]

The tube and its complement are connected. Its whole shell around \(D_0\)
is connected: a path in \(G_{D_0}\) to infinity first meets \(\Sigma\),
and the connected complete inner collar of \(\Sigma\) connects every
such shell component. This is the geometric reference in A37. Its genus
lies outside the named sphere/prolate/oblate known-body classes; it is
not claimed to evade every possible uniqueness theorem. Its actual
scalar \(\delta\) must still be evaluated or unlocked. Our two-case
statement handles either result and does not use A37 as an accepted
predecessor.

For this design the uncorrected residual is large. More generally, if
a fixed actual base has \(T_0\ne0\), continuity of the full forward
inverse and separated traces gives a smaller \(C^4\) neighborhood in
which

\[
\|T_F\|_{H^{1/2}}\ge\tfrac12\|T_0\|_{H^{1/2}}.
\]

Thus the phrase “as \(e\to0\)” is not a supplied actual family in this
local neighborhood. It needs an independently constructed sequence of
actual near-roots in a controlled geometry class, or an exact base root.
The unit plane cannot be scaled to create that sequence. If only
\(e_z\to0\) while \(T\) is not small, (17) and (29) still have to pay the
outer-wall motion; a small corrected target alone is not a near-root.

R019 retains its positive historical credit: it selected the source,
central double-wall section, analytic norm, width margins, finite remote
materials and feedback jointly, and paid a full analytic inverse and
degree argument in that specified class. The present calculation does
not undo it. An independently fixed \(B\), actual \(U_B\) continuation and
same-design smallness cannot be imported from that jointly selected
construction. The finite common remote components also cannot be
deleted when checking its original coefficient-one source.

## 8. Exact bounded outcome

The local target membership and a direct source/analytic budget are
supplied at author level by (8), (14)–(19). The precise same-collar
comparison is (11), with all exponents derived on the specified actual
geometry. This particular interpolation-plus-R2B31 certificate fails to
pay small controls. It is not a theorem that actual controls must be
large, or that another estimate, nonlinear correction, or CB counterpair
is impossible.

Even a favorable replacement of (11) would still need the independent
scalar margin (29), a real near-root input, and the separately assigned
physical realization/geometry budgets. No \(C^\infty\) limit, whole zero
wall, original pair, or new accepted fact follows here.
