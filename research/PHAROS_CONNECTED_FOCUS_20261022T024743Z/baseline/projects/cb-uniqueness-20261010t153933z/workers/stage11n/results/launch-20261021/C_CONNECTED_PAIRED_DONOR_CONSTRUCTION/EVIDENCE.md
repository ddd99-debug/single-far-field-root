# All-active paired donors: exact construction probe and first failed arrows

execution_backend: PHAROS. Worker stage11n, continuation round23.
AUTHOR_UNVERIFIED. Complete unsuccessful construction report.
No fact_submit is authorized or performed in this round.

Fix the original \(k>0\) and \(d\in S^2\) before choosing geometry, and
retain exactly \(p(x)=e^{ikd\cdot x}\), with coefficient one. The intended
object is two distinct nonempty bounded open materials
\(\overline{D_-}\Subset D_+\) in \(\mathbb R^3\), each with path-connected
material, connected complete smooth embedded one-sided boundary, and
connected complete exterior, whose actual sound-soft scattered fields
have the same complete complex FF4:
\[
 s_\pm(r\theta)=\frac{e^{ikr}}{4\pi r}F(\theta)+O(r^{-2}),\qquad\theta\in S^2.
\]

**No such object has been constructed here.** The reviewed C093–C095
objects \(A\cup C,B\cup C\) remain exact original-plane examples in their
disconnected-material class. They are neither reclassified as CB examples
nor treated as failures.

The architecture replaces every donor by a distinct nested double-wall
unit and solves one joint original-load problem. This report supplies
its complete coupled response equations, tests two finite geometric
implementations, and specifies a legal connected analytic family and its
actual all-wall residual. The following are author calculations within
this one attempt, not accepted new facts.

1. For \(J\ge2\) translated copies of the historical augmented section on
   the original incidence axis, the exact equations are
   \((v-T(v,\lambda),c(v,\lambda))=0\), retaining every outgoing field and
   two real controls per unit. A zero would give strictly nested
   disconnected unions under the original plane with equal full far
   fields. Under an additional compact self-map bound and the historical
   control-boundary margins, the product degree would be \((-2)^J\ne0\).

2. That self-map condition fails for a dilute family of bounded units.
   In normalized \(k=1,d=e_3\) coordinates, use
   \(\psi_\ell=(2\ell+1)!!j_\ell(r)P_\ell(z/r)\) and
   \(\|\sum a_\ell\psi_\ell\|_{X_L}=\sum|a_\ell|L^\ell\).
   The auxiliary base \(q_0\) has only degrees 0 and 3, whereas
   \(a_4(e^{iz})=1/105\). For a fixed finite number of units, fixed small
   \(t\in(0,1)\), and section radius
   \(\rho/L^4<(1-t)/420\), sufficiently large finite separations make the
   consistency equations impossible on that whole ball. Every unit
   needs an order-one degree-4 incoming return, while the complete
   outgoing and auxiliary-control returns are \(O(R^{-1})\).

3. Retaining large tori does not provide near-circular paired donors.
   For fixed finitely many coaxial tori with centers
   \(R_j(\sin\beta_j,-\cos\beta_j)\), \(R_j=c_jR+O(1)\), distinct scaled
   centers, and fixed inner/outer tube radii \(0<a_j<b_j\), the actual
   field near each donor approaches its phase times the disk-plane
   scattering field. Every integer \(n>b_j\) gives a nonzero Fourier
   coefficient on the prospective outer circle. A radial energy
   identity proves this. The full torus operator estimates then leave a
   positive outer-wall trace defect for all sufficiently large finite
   \(R\), also in a sufficiently small fixed finite-dimensional meridian
   deformation family. All mutual scattering is retained.

4. A finite connected analytic trial family is
   \[
   D_\pm=\{(x_1,x_2,z):x_1^2+x_2^2<(Z_\pm^2-z^2)e^{P_\pm(z)}\},
   \]
   with \(0<Z_-<Z_+\), real polynomials of fixed finite degree, and strict
   nesting of their profiles. Every topology condition is met and
   interior neck widths are positive. The actual complete residual is
   \(\mathcal R=U_{D_-}|_{\partial D_+}\), pulled back to the whole
   reference sphere. Its zero would solve the original problem for
   this family. No zero, global augmented real-wall inverse, or nonzero
   degree for this connected residual has been obtained.

The first new failed arrow is **simultaneous original-plane input
realization at all active units within the local sections' neighborhoods**.
The connected analytic all-wall inverse is a further unresolved arrow.
Strong finite coupling, growing component count, noncircular toroidal
seeds, or order-one responses from connected neck material are not
excluded. Exact derivations and limits are in PROOF.md; source scopes
and hashes are in SOURCE_SCOPE.md and SOURCE_SHA256SUMS.txt.
# Complete construction attempt

Worker stage11n, round23; execution_backend: PHAROS.
AUTHOR_UNVERIFIED. No native submission. All new calculations belong to
this one unsuccessful construction attempt and are not used elsewhere
as verified predecessors.

## 1. Original data and exact historical section

The original goal and every geometric condition are in STATEMENT.md.
Choose a real orthogonal matrix \(O\) with \(Oe_3=d\) and set
\[
 y=kO^Tx,\qquad x=Oy/k.                                      \tag{1}
\]
Work in normalized coordinates, where the equation is
\((\Delta+1)U=0\) and the final incidence is \(p(y)=e^{iy_3}\).
A normalized example, if obtained, would transform by (1), with every
finite distance and positive neck width divided by \(k\). Its incidence
would be exactly the prescribed coefficient-one plane, and its FF4 would
transform by \(F(\theta)=k^{-1}F_0(O^T\theta)\). No freedom in the physical
frequency, direction, or amplitude is introduced.

The precise historical input is R019 Module II, with its Module I
foundations and the C095 correction. This probe does not re-prove it.
Let
\[
 T_0=\frac{-15+\sqrt{160\pi^2-375}}4,\quad
 a=-\pi+\sqrt{\pi^2+T_0},\quad b=a+2\pi,\quad \zeta=u+i/10,
\]
where \(u\in[.08,.09]\) and \(\chi\in\mathbb R/(2\pi\mathbb Z)\). For
spherical Bessel functions \(H_\ell=j_\ell+iy_\ell\), its entire base is
\[
 q_0(u,\chi;y)=e^{i\chi}
 \{-iH_0(a)j_0(r)-i\zeta H_3(a)j_3(r)P_3(y_3/r)\}.           \tag{2}
\]
The two base spheres support a nonconstant-phase common field for (2).
For every sufficiently small local axisymmetric analytic perturbation
\(g\) of (2), the historical section selects distinct nested analytic
sphere deformations \(A,B\), two real coefficients \(c=(c_1,c_2)\),
and an actual outgoing field \(w\) on the full exterior of \(A\), with
\[
 g+c\cdot Q+w=0\quad\hbox{on }\partial A\cup\partial B.       \tag{3}
\]
The regular fields \(Q_1,Q_2\) lie in a fixed finite spherical-mode span.
The outgoing \(w\) solves the whole inner Dirichlet problem with trace
\(-(g+c\cdot Q)\); it is not a freely assigned source. The local \(g\)
need not be entire and is never evaluated remotely. On a fixed enclosing
sphere the Cauchy data of \(w\) are uniformly bounded and continuous.

Fix a sufficiently small positive \(t\), and put
\(q_\lambda=(1-t)q_0(\lambda)+tp\). The section works on a common small
ball in the real Banach space of complex local fields
\[
 X_L=\{\sum_{\ell\ge0}a_\ell\psi_\ell:
                 \sum|a_\ell|L^\ell<\infty\},\qquad
 \psi_\ell=(2\ell+1)!!j_\ell(r)P_\ell(y_3/r).                 \tag{4}
\]
The two boundary loops of its continuous real control map have winding
\(+1\) at \(u=.08\), and \(-1\) at \(u=.09\); the annular degree is \(-2\).
The shapes stay in one fixed analytic neighborhood with positive
limiting width. The corrected same-width estimate retains all input
derivatives: \(A_\tau^{r+1/4}\to A_\tau^{r-3/4}\), using \(r=0,4\).
No bound for a differentiated product on undifferentiated \(H^{1/2}\)
data is imported.

R019 Module III instead supplies order-one local illumination at the
central unit from finite large passive tori under the actual unit
plane, with small returns of bounded central outgoing fields. The
entire torus walls are common to both historical bodies. Module IV
jointly solves that feedback and removes the two central controls.
These are solved historical inputs. They do not already provide (3)
for toroidal units or simultaneous realizations at every active unit.

## 2. Finite all-active network and full response equations

Fix \(J\ge2\), before any projection. Place unit centers at
\[
 z_i e_3,\qquad z_i=R\xi_i+\eta_i,\quad 1\le i\le J,          \tag{5}
\]
where the real \(\xi_i\) are distinct and fixed, and \(\eta_i\) range in a
fixed bounded set. Take finite \(R\) large enough that every fixed local
complex neighborhood and enclosing sphere is separated from the others.
The common axis is necessary to retain the historical axisymmetric
section. Off-axis placement would need a new nonaxisymmetric section.

In local coordinates \(y=x-z_ie_3\),
\[
 p_i(y)=\alpha_i e^{iy_3},\quad \alpha_i=e^{iz_i},\quad
 q_i=\alpha_i\{(1-t)q_0(\lambda_i)+te^{iy_3}\},\quad
 g_i=q_i+v_i.                                               \tag{6}
\]
Multiply the historical control fields by the same \(\alpha_i\).
Applying the section to \(\alpha_i^{-1}g_i\) supplies translated
\(A_i\Subset B_i\), real \(c_i\in\mathbb R^2\), and outgoing \(w_i\) with
\[
 q_i+v_i+c_i\cdot Q_i+w_i=0
       \quad\hbox{on both complete unit walls}.             \tag{7}
\]
In these formulas \(w_i,Q_i\) are local expressions; their translated
expressions are used globally. Define
\[
 K_{ij}(w_j+c_j\cdot Q_j)(y)
  =(w_j+c_j\cdot Q_j)(y+(z_i-z_j)e_3),\quad j\ne i.          \tag{8}
\]
The outgoing part is evaluated on its true exterior, and the controls
are entire. No incoming germ is continued to another module.

The complete consistency map is
\[
 T_i(v,\lambda)=p_i-q_i+
       \sum_{j\ne i}K_{ij}(w_j(v_j,\lambda_j)
                              +c_j(v_j,\lambda_j)\cdot Q_j),             \tag{9}
\]
and the required system is
\[
 v_i=T_i(v,\lambda),\qquad c_i(v_i,\lambda_i)=0
       \quad(1\le i\le J).                                 \tag{10}
\]
All repeated interactions are retained: (10) is a coupled equation
for actual responses, not a first-scattering truncation. For fixed
shapes the equivalent complete CFIE block system has the whole own-wall
inverses on its diagonal and these propagated fields off the diagonal.

At any solution of just the first equations, the global entire incidence
is \(p+\sum_jc_j\cdot Q_j^{\rm global}\), with outgoing field
\(\sum_jw_j^{\rm global}\). Near every unit their sum is (7).
At a joint zero every auxiliary control vanishes and
\[
 U=p+\sum_jw_j^{\rm global}                                \tag{11}
\]
has zero trace on all \(A_i\) and all \(B_i\). It solves Helmholtz on the
entire exterior of \(\bigcup_iA_i\); restriction to the exterior of
\(\bigcup_iB_i\) is the same field. Exterior uniqueness then identifies
the actual two unit-plane solutions and their equal full FF4.
Each union has connected exterior: the unit materials lie in pairwise
disjoint enclosing balls; within its own ball an exterior point can
reach the enclosing sphere through that unit's connected exterior,
and outside the enclosing balls paths can be detoured around finitely
many balls. All unit boundaries are complete and smooth. Material
and whole-boundary connectedness still fail for \(J\ge2\).
The unions are still disconnected. This implication is not the CB
completion, and no root is claimed.

## 3. Conditional product degree and its substantive hypothesis

Let \(\mathcal A=[.08,.09]\times S^1\) be the historical oriented
annulus, and
\(\mathcal B_\rho=\{v\in X_L^J:\max_i\|v_i\|_{X_L}\le\rho\}\).
Choose \(\rho\) so each historical control homotopy to
\(c_i(0,\lambda_i)\) stays nonzero on the corresponding parameter faces.
Suppose additionally that
\[
 \max_i\|T_i(v,\lambda)\|_{X_L}\le\rho/2
 \quad\hbox{on }\mathcal B_\rho\times\mathcal A^J,            \tag{12}
\]
and \(T\) is continuous with a uniformly bounded \(X_{2L}^J\) image.
The complete coefficient projections \(P_N\) yield
\[
 F_N=(v-P_NT,c_1(v_1,\lambda_1),\ldots,c_J(v_J,\lambda_J)).  \tag{13}
\]
On a \(v\)-boundary face the corresponding first component is nonzero
throughout the homotopy removing \(T\), by (12). On a parameter face
the corresponding two-real-component control remains nonzero.
One can therefore first remove \(T\), then homotope the controls, to get
\((v,c_1(0,\lambda_1),\ldots,c_J(0,\lambda_J))\), without boundary zeros.
Its degree is \((-2)^J\): after smooth approximation and regular-value
displacement retaining the boundary margins, each Jacobian is block
diagonal and the signed counts multiply. Homotopy recovers the
continuous case. This is the elementary product version of R019 V.

The exact tail
\[
 \|(I-P_N)f\|_{X_L}\le2^{-(N+1)}\|f\|_{X_{2L}}              \tag{14}
\]
would make the roots precompact and yield (10) with all modes, with
one finite geometry fixed before all \(N\). No selection of individual
feedback roots is needed. Thus the count of \(2J\) real controls is
not by itself the immediate obstruction. The original-load self-map
bound (12), on the domain where those margins hold, remains to be paid.

## 4. Exact incoming-field defect for dilute copied sections

The full plane expansion is
\[
 e^{iy_3}=\sum_{\ell\ge0}(2\ell+1)i^\ell j_\ell(r)P_\ell(y_3/r).
                                                               \tag{15}
\]
It follows by Legendre orthogonality and Rodrigues' formula, or by
comparison of regular radial equations and lowest homogeneous terms.
Hence in (4)
\[
 a_4(e^{iy_3})=9/(9!!)=1/105,\qquad a_4(q_0)=0.              \tag{16}
\]
For every parameter value and center,
\[
 a_4(p_i-q_i)=(1-t)\alpha_i/105,\qquad |\alpha_i|=1.          \tag{17}
\]
Coefficient extraction has norm at most \(L^{-4}\) on \(X_L\).
Shrink the section radius, preserving all control margins, so
\[
 \rho/L^4<(1-t)/420.                                       \tag{18}
\]

The historical section gives a constant \(M<\infty\), independent of
\(R\), bounding the two outgoing Cauchy data on each fixed local
enclosing sphere and the finite controls. Green representation expresses
each outgoing field remotely using
\(\Phi(x-y)=e^{i|x-y|}/(4\pi|x-y|)\) and its source-normal derivative.
On a fixed complex ball about another center these kernels are
\(O(R^{-1})\): the square-root branch is unambiguous, its imaginary
part remains bounded, and the real separation is comparable to \(R\).
The source sphere has fixed area. Thus the whole field there is
\(O(M/R)\), including fixed smaller compact derivative bounds.
The finite regular control span also has this bound: every fixed
\(j_\ell\) is a finite combination of sine and cosine with inverse
powers of radius, and the directional factors are bounded at these
separated arguments. Therefore
\[
 \left|a_4\sum_{j\ne i}K_{ij}(w_j+c_j\cdot Q_j)\right|
       \le C/R.                                           \tag{19}
\]
Here \(J,L,\xi_i\), the offset bounds, and the section were fixed first.

If a full norm estimate is desired, evaluate the regular expansion on
a fixed imaginary sphere of radius \(r_0>2L\) in the larger complex
ball. Its basis is
\(\psi_\ell(ir_0\theta)=i^\ell r_0^\ell b_\ell(r_0)P_\ell(\theta_3)\),
where the modified-Bessel series has \(b_\ell\ge1\).
Orthogonality gives
\(|a_\ell|r_0^\ell\le(2\ell+1)\sup|f|\).
The resulting geometric series proves the \(X_{2L}\) bound without
division by a real Bessel zero. Estimate (19) already follows from
the fourth jet alone and uses no truncation.

At any fixed point in \(\mathcal B_\rho\), (9), (17), and (19) force
\[
 \rho/L^4\ge|a_4v_i|\ge(1-t)/105-C/R.                       \tag{20}
\]
Choose one finite \(R\) with \(C/R<(1-t)/420\). The last expression is
greater than \(3(1-t)/420\), contradicting (18).
The consistency block has no zero even before requiring \(c=0\).
For every \(N\ge4\), the same proof applies to (13), since \(P_N\)
preserves this coefficient. Any purported nonzero product-degree
homotopy has therefore lost boundary avoidance; (12) is the unpaid step.
Increasing separation cannot remove the order-one term \(p_i-q_i\).

More generally every non-dilute root in this section domain must obey
\[
 \left|a_4\sum_{j\ne i}K_{ij}(w_j+c_j\cdot Q_j)\right|
       \ge(1-t)/105-\rho/L^4>0.                            \tag{21}
\]
Its phase is constrained by (17) as well. At an original-plane root
all \(c_j=0\). This is a concrete necessary incoming balance at
every active unit.

This calculation assumes fixed finite count, bounded-size units and
uniform outgoing bounds before separation grows. It does not exclude
growing count, growing unit size, unbounded response, or strong finite
coupling. Historical passive tori have growing major radius and an
order-one coherent central contribution; they do not meet the bounded
unit hypothesis of (19). Thus this obstruction does not challenge the
reviewed disconnected counterexamples.

## 5. Second attempt: paired remote toroidal donors

To retain the historical torus-size gain, fix finitely many positive
\(c_j\), angles \(0<\beta_j<\pi\), and tube radii \(0<a_j<b_j\).
Let
\[
 R_j=c_jR+O(1),\quad A_j=R_j\sin\beta_j,\quad
 Z_j=-R_j\cos\beta_j.                                      \tag{22}
\]
The scaled meridian centers are pairwise distinct and the offsets
are uniformly bounded, as for the historical real-radius phase controls.
The inner solid torus \(C_j^-\) is
\[
 (\varrho-A_j)^2+(z-Z_j)^2<a_j^2,                           \tag{23}
\]
and the prospective outer \(C_j^+\) replaces \(a_j\) by \(b_j\).
The radii are fixed and positive before \(R\). For sufficiently large
finite \(R\), all tori are embedded, separated, and disjoint from a
fixed central configuration.

Write \(C^-=\bigcup_jC_j^-\). Allow a central axisymmetric outgoing
\(w\) with uniformly bounded Cauchy data on a fixed sphere. It may
depend on all the parameters. The exact field zero on every inner
torus is
\[
 U=p+w+S_{C^-}[p+w],                                      \tag{24}
\]
where \(S_{C^-}\) is the complete Dirichlet response, with all torus
interactions. A joint root must also solve the central wall conditions,
but no such condition is assumed for the following obstruction.
The additional active-donor equations are
\[
 U|_{\partial C_j^+}=0\quad\hbox{for all }j.                 \tag{25}
\]
These equations were absent for the shared passive donors.

### 5.1 Full local field at each torus

In local meridian coordinates \(s=(u,v)=(\varrho-A_j,z-Z_j)\),
the actual plane is \(\alpha_je^{iv}\), \(\alpha_j=e^{iZ_j}\).
R019 III §§2–4 supplies the exact product \(C\)-space operator estimate
\[
 A_R=A_0+O(R^{-1/2}),\qquad
 A_0=\operatorname{diag}(\tfrac12I+K_{2,j}-i\eta S_{2,j}),   \tag{26}
\]
with every diagonal logarithm, area derivative, opposite arc, and
cross block retained. The disk blocks are boundedly invertible.
The actual densities in (24) consequently satisfy
\[
 \sigma_{R,j}=\alpha_j\sigma_{a_j}^{\rm disk}+O(R^{-1/2}).   \tag{27}
\]
The central \(w\) contributes \(O(R^{-1})\) to the load by its exact
enclosing-sphere representation and is included in the error.

We need evaluation near the torus at its outer circle, not the
historical near-axis target estimate. It follows from the same exact
kernel. For \(s'\in\partial B_a\), \(s\in\partial B_b\), put
\(\delta=|s-s'|\), \(B=\sqrt{(A+u)(A+u')}\), and
\[
 J_B(\delta)=\int_0^{2B}
  \frac{e^{i\sqrt{\delta^2+q^2}}}{\sqrt{\delta^2+q^2}}
                   (1-q^2/(4B^2))^{-1/2}\,dq.
\]
The averaged single-layer kernel is
\((A+u')J_B(\delta)/(2\pi B)\).
R019 bounds \(J_B-J_\infty\), its \(\delta\)-derivative and
\(\partial_BJ_B\) by \(O(B^{-1/2})\) for bounded \(\delta\).
Here \(\delta\ge b-a>0\), so there is no target singularity.
The exact double-layer kernel is the source-normal derivative of
the preceding kernel minus \(n_{u'}/(A+u')\) times the kernel.
On these separated curves \(\partial_{n'}\delta\) is bounded.
Thus both potential kernels converge uniformly to the two-dimensional
kernels at rate \(O(R^{-1/2})\). Cross-torus evaluation at these targets
has the same separated distances and two azimuthal stationary points
as the cross blocks in (26), giving the same estimate.
Combining with (27) yields
\[
 \sup_\phi\left|
 U(A_j+b_j\cos\phi,Z_j+b_j\sin\phi)
       -\alpha_ju_{a_j}^{\rm disk}(b_j,\phi)\right|
       \le CR^{-1/2}.                                     \tag{28}
\]
The left notation is meridian evaluation at any azimuth; axisymmetry
supplies the whole torus. The reference is the actual disk exterior
field under \(e^{iv}\), including its complete Fourier series.
No artificial incoming field or density enters this limit.

### 5.2 Nonzero outer-circle coefficient by a written energy identity

Use cylindrical Bessel functions \(J_n,Y_n,H_n^{(1)}=J_n+iY_n\).
With polar incidence angle \(\theta_d=\pi/2\), the exact \(n\)-th
Fourier coefficient of the disk-plane field is
\[
 i^ne^{-in\theta_d}f_n(r),\qquad
 f_n(r)=J_n(r)-\frac{J_n(a)}{H_n^{(1)}(a)}H_n^{(1)}(r).     \tag{29}
\]
Their Wronskian
\(J_n(H_n^{(1)})'-J_n'H_n^{(1)}=2i/(\pi r)\)
follows from the radial ODE and the regular/singular leading terms.
It implies the denominator is nonzero for \(a>0\), and
\[
 f_n(a)=0,\qquad f_n'(a)=-2i/(\pi aH_n^{(1)}(a))\ne0.       \tag{30}
\]
Fix any integer \(n>b\). Were \(f_n(b)=0\), integration of
\((rf_n')'+(r-n^2/r)f_n=0\) against \(\overline{f_n}\), using both
zero endpoints and taking real parts, would give
\[
 \int_a^b\left[r|f_n'|^2+(n^2/r-r)|f_n|^2\right]dr=0.      \tag{31}
\]
Every term is nonnegative and the second coefficient is strictly
positive. Thus \(f_n=0\), contradicting (30). Therefore
\[
 \mu(a,b,n):=|f_n(b)|>0\qquad(n>b).                         \tag{32}
\]
This is a necessary condition for the complete field: a zero complete
trace would have every exact Fourier coefficient zero. It does not
truncate the physical field.

For each donor choose one integer \(n_j>b_j\) and let
\(\mu_j=\mu(a_j,b_j,n_j)>0\). The Fourier-coefficient functional has
norm one on \(C(S^1)\). Applying it to (28) gives
\[
 \left|\frac1{2\pi}\int_0^{2\pi}
 U(A_j+b_j\cos\phi,Z_j+b_j\sin\phi)e^{-in_j\phi}\,d\phi\right|
       \ge\mu_j-CR^{-1/2}.                                \tag{33}
\]
Choose finite \(R\) with \(CR^{-1/2}<\min_j\mu_j/2\). Each outer trace
in (25) is then nonzero, regardless of bounded historical phase
offsets and the bounded central response.

### 5.3 Fixed finite real shape controls

Fix a finite trigonometric degree \(m\). Allow meridian graphs
\[
 r=a_j+\sum_{|\ell|\le m}a_{j,\ell}e^{i\ell\phi},\qquad
 r=b_j+\sum_{|\ell|\le m}b_{j,\ell}e^{i\ell\phi},             \tag{34}
\]
with conjugate-symmetric coefficients in a sufficiently small real
parameter box. The box and \(m\) are fixed before \(R\).
Smallness preserves embedding, positive thickness, and a uniform
positive gap.

Pulling operators to the reference circles, split the logarithmic
kernel into a small diagonal strip and its complement. On this finite
smooth family the strip has uniformly small absolute integral; on
the complement kernels, normals, and Jacobians vary uniformly.
The bounded double-layer diagonal terms vary continuously as well.
Thus the combined-field blocks vary in \(C\to C\) norm. Their inverses
vary continuously by the inverse identity, and the potentials on
the separated outer curves vary uniformly. In particular the
pulled-back Fourier coefficient in (32) stays at least \(3\mu_j/4\)
in magnitude on a sufficiently small fixed parameter box.

The estimates behind (26) and (28) are uniform on this compact box:
curvatures, the logarithmic constants, fixed gaps, and scaled center
separations have uniform bounds. Increasing finite \(R\) then leaves
(33) bounded below by \(\mu_j/2\). Therefore this small finite meridian
control family also cannot be the required paired donor.

This does not cover noncircular seeds outside these neighborhoods,
gaps tending to zero with \(R\), growing count or size, strongly
interacting clusters, or unbounded central Cauchy data. It asserts
no general two-dimensional uniqueness result; the disk problem here
is the local limit of this specific three-dimensional torus family.

## 6. Connected analytic completion included in the design

Disconnected equations (10) are only proposed local components of the
final construction. The final object must solve one connected problem.
Here is a concrete finite parameter family keeping the topology and
entire outer analyticity exact, without an assertion that added tubes
are zero walls.

Fix a finite polynomial degree \(m\), numbers \(0<Z_-<Z_+\), and real
polynomials \(P_\pm\) of degree at most \(m\). Put
\[
 h_\pm(z)=(Z_\pm^2-z^2)e^{P_\pm(z)},\qquad
 D_\pm=\{(x_1,x_2,z):x_1^2+x_2^2<h_\pm(z)\}.                \tag{35}
\]
Restrict the parameters by
\[
 \min_{|z|\le Z_-}(h_+(z)-h_-(z))>0.                        \tag{36}
\]
This is a nonempty open parameter condition: \(P_+=P_-=P\) gives
difference \((Z_+^2-Z_-^2)e^{P(z)}>0\) on the compact interval, and
small independent changes preserve it.

Each \(D(P,Z)\) in (35) is exactly the image of the ball \(B_Z\) by the
global real-analytic diffeomorphism
\[
 \Phi_P(x_1,x_2,z)=(e^{P(z)/2}x_1,e^{P(z)/2}x_2,z).          \tag{37}
\]
The inverse replaces \(P\) by \(-P\). This proves path-connected
material, connected complete sphere boundary, and connected complete
exterior. It does not need a classification of general CB bodies.
Boundedness follows from \(|z|<Z\) and bounded profile on this compact
interval. For the defining function \(x_1^2+x_2^2-h(z)\), the gradient
is nonzero off the axis. At \(z=\pm Z\) its \(z\)-derivative is
\(\pm2Ze^{P(\pm Z)}\ne0\). Thus the entire boundary is analytic,
embedded, regular, and one-sided, including the end caps. Condition
(36) and \(Z_-<Z_+\) give strict compact containment and distinctness.

Positive finite necks require no nonanalytic cutoff. Prescribe finite
values of \(P\) at finitely many interior lobe and neck locations and
use real polynomial interpolation of a sufficiently large fixed
degree. Finite negative values at neck locations yield small positive
radii there. On every chosen closed interior neck interval the
positive profile has a positive minimum. This designs geometry only:
it neither assigns a local incident field nor preserves an exact
spherical patch. A compact subfamily, its positive neck radii, and a
positive complex chart width must be fixed before any projection.

Let \(s_-\) be the actual outgoing solution for \(D_-\) under the
original plane. One full representation, with the standard exterior
double-layer trace convention and fixed \(\eta>0\), is
\[
 (\tfrac12I+K_{\partial D_-}-i\eta S_{\partial D_-})\sigma_-=-p,\qquad
 s_-=(D_{\partial D_-}-i\eta S_{\partial D_-})\sigma_- .     \tag{38}
\]
Here \(S\) and \(D\) are the Helmholtz single- and double-layer
potentials on the whole wall. The density is solved, not controlled.
The fixed-obstacle combined-field inverse is resonance-safe; its
historical full-wall version is recorded in the C087 REQ3 interface.
Equivalently define \(s_-\) directly by the complete exterior boundary
problem. A forward inverse is not an inverse for moving both walls.

Use the complete boundary parametrization
\[
 X_{P,Z}(\omega)=
 (Ze^{P(Z\omega_3)/2}\omega_1,
  Ze^{P(Z\omega_3)/2}\omega_2,Z\omega_3),\quad\omega\in S^2.
\]
The exact connected all-wall residual is
\[
 \mathcal R(P_-,P_+,Z_-,Z_+)(\omega)
   =[p+s_-](X_{P_+,Z_+}(\omega)),\quad\omega\in S^2.         \tag{39}
\]
If \(\mathcal R=0\), the actual inner field, which is defined on all of
\(G_-\), restricts to a zero-Dirichlet unit-plane solution on
\(G_+\subset G_-\). Uniqueness of that exterior problem identifies the
actual outer field, with the same outgoing part and hence identical
complete FF4. Conversely, equal far fields for a nested pair in this
family imply \(\mathcal R=0\) by Rellich, continuation on connected
\(G_+\), and the outer trace. Thus (39) is an exact formulation of the
construction task for this family, not a finite moment surrogate.

No zero of (39) has been obtained. Finite polynomial coefficients are
not asserted to span its infinite-dimensional target. An extension
could allow globally analytic real profile corrections determined by
an augmented section, with finitely many geometric obstruction
controls. Establishing that section is a new obligation; applying
the old spherical section separately on patches does not establish it.

At an actual zero, for real inner and outer normal velocities
\(h_-,h_+\), the full physical matching derivative is
\[
 D\mathcal R(h_-,h_+)=v_{h_-}|_{\Gamma_+}+rh_+,\quad
 (\Delta+1)v_{h_-}=0\text{ in }G_-,\quad
 v_{h_-}|_{\Gamma_-}=-h_-q,                                \tag{40}
\]
where \(v_{h_-}\) is outgoing,
\(q=\partial_{\nu_-}U_-\), and \(r=\partial_{\nu_+}U_-\).
This is the operator of native fact **9777c4cd61c4e2fd**, including
its real-lifting restrictions. Formula (40) is used only to state the
full necessary inverse problem at a hypothetical zero. It does not
claim an inverse at an unconstructed approximate candidate.

A global solve must keep both real phases, all critical zeros of
\(r\), every global neck trace, and the full shell eigenspace. At a
root \(U_-|_{D_+\setminus\overline D_-}\) lies in that entire
Dirichlet eigenspace. It is not replaced by the two base modes from
(2). C087's full spectral correction is not discarded. The corrected
C095 same-width bounds apply to their specified near-sphere analytic
section, and do not supply uniform estimates during topology change
or degeneration of a connected neck.

## 7. Direct proof screens and the exact remaining problem

**Attempt A:** Copy the available local section at every bounded
active unit and make mutual feedback small by separation. The
complete equations (9)–(10) are well-defined. Under (12) their degree
would be nonzero. The actual coefficient inequality (20) shows no
consistency root exists on the selected product ball for sufficiently
large separation. The first failed arrow is simultaneous original-load
input realization, before connected completion.

**Attempt B:** Preserve the historical large-torus gain, give each
torus a second controlled meridian wall, and retain the weak
cross-coupling regime. The exact coefficient in (33) remains positive
in the fixed small shape family (34). The donor's own outer-wall
condition fails. A spherical Module II section is not a toroidal
section, and real geometric controls alone do not remove this
demonstrated defect.

**Attempt C:** Use the globally analytic connected family (35) and
seek a section for (39), with local units as an inverse model. Its
topology and physical residual are explicit. No approximate
original-plane all-wall root in a common analytic space, no bounded
global augmented real-wall inverse, and no joint degree margin have
been obtained. This is unresolved, not a nonexistence theorem. In
particular, order-one response from connected neck material would
invalidate the small-interaction premise of attempt A; this report
does not assume the neck response is small.

The counterexample checks tested the proposed transfer arrows,
not general CB uniqueness. Equations (17)–(20) retain the original
plane and every output of the local section. Equations (29)–(33)
retain the actual disk-plane field and test one exact coefficient
of its whole trace. They refute, at the displayed scopes, the
claims that small mutual return closes all copied sections and that
a historical near-circular passive torus can acquire an active
paired wall within the same dilute regime. Neither is a
counterexample to CB.

Even a disconnected root of (10) would leave a connected completion
obligation. Adding identical tubes while retaining open common donor
patches is forbidden by native **e069ec44db95bf21**. Changing all
walls analytically and correcting the entire actual field is required.
Independently chosen tube surfaces are not declared zero, and no
small-offset argument manufactures a second zero sheet at nonzero
normal derivative.

## 8. Scope checks and recommendation

Native **e069ec44db95bf21** gives the original N/X alternatives and
propagation of an exposed common patch to equality in CB. Our
intended connected family has disjoint nested walls and no common
patch. Native **9777c4cd61c4e2fd** forces the entire outer wall of a
matched N pair to be analytic, including critical points; (35)
meets that geometric requirement.

Native **c9b870abbc056ca4** excludes a preselected strong analytic
neighborhood of every fixed sphere. A one-ball small-deformation
fallback cannot yield a counterexample. This is not a theorem
excluding all analytic profiles (35), and no specific profile is
claimed here to have escaped every applicable quantitative class.
Native **f0504a2b98a31670**, and historical C029/C139/C140/C142,
retain their reference, continuation, and neighborhood hypotheses.
They do not pay a universal exclusion or a construction.

C084's exact recombination changes entire filled blocks; it neither
connects material nor licenses internal surgery. C096/C097 retain
their complete physical port maps, all resonances, and the actual
affine plane load, but do not prove existence of a root of (39).
C087's excluded two-complex-monopole profile is not proposed.
Native **80586ba8c9e84cbe** assumes its complete affine-source
realization and does not supply an instance of (10) or (39).

The next useful step must exhibit one finite, strongly interacting
seed with order-one actual analytic inputs at every active unit,
and a full augmented section and nonzero joint degree for that same
source/geometry. A noncircular paired meridian seed is another
possibility, but its actual incoming field and both entire wall
traces need to be solved. Connected completion must be part of
the global analytic solve at finite positive neck widths.
Repeating single-target passive illumination, letting \(R\to\infty\),
or multiplying the old degree without (12) cannot pay this arrow.

Route assessment: **uncertain for a strongly coupled connected
architecture; no for the two dilute implementations screened here.**
The bounded author assignment is complete as an unsuccessful
construction report. General CB/SC, N, and X remain unresolved here.
# RESULT — no original-CB object obtained

execution_backend: PHAROS. stage11n, round23. AUTHOR_UNVERIFIED.
No fact_submit; no new fact or counterexample to CB is claimed.

The all-active proposal has been made concrete as a full coupled
response system and an exact connected all-wall residual. Two direct
ways of importing the historical degree fail before a connected root:

- **Copied bounded modules at large separation:** the degree-4 incoming
  coefficient must change by \((1-t)/105\) in each local coordinate
  system, while all actual returns are \(O(R^{-1})\). The explicit
  small section ball has no consistency root. The unpaid degree
  hypothesis is the product-ball self-map bound, not the number of
  two-real-component controls.
- **Paired near-circular remote tori:** the complete actual field
  approaches a disk-plane field at each torus. On every distinct
  fixed outer circle, an integer angular order \(n>b\) gives a
  nonzero coefficient by the positive annular energy identity.
  Full torus operator estimates preserve a positive trace defect,
  including all interactions and small fixed finite shape controls.

The historical positive mechanism survives at its exact scope:
passive tori deliver an order-one central input while their response
to bounded central outgoing fields is small; the historical joint
root then removes the two central controls. Requiring every donor
also to have a second zero wall adds equations not paid by that
construction.

The connected analytic trial family (35) has legal material,
complete boundary, exterior, and strict nesting at positive finite
neck widths. Its residual (39) uses the actual original unit-plane
response. No all-wall root or global real-wall inverse is supplied.
No tubes are assumed zero, no common exposed patch is retained,
and no resonance is omitted.

**First genuine missing step:** an actual finite all-active
realization with order-one inputs at every unit, in the domain
of a complete augmented section whose joint degree is nonzero.
After that, a connected analytic global section remains necessary.

**Route worth continuing:** uncertain. Stop the two dilute
implementations. Continue only with an explicitly strongly coupled
seed or another mechanism supplying the missing order-one inputs
and global analytic boundary solve. This conclusion does not
exclude strong coupling, noncircular seeds, growing count, or
order-one neck responses, and does not predetermine CB uniqueness.

Deliverables: STATEMENT.md, PROOF.md, SOURCE_SCOPE.md, SELF_AUDIT.md,
SOURCE_SHA256SUMS.txt, one complete global-memory proof_attempt,
and the required native timestamped worker report.
# Exact source scope and personal reading

execution_backend: PHAROS. Worker stage11n, round23.
This is an author construction audit, not a new review of the historical
library and not a native acceptance. The historical C093–C095 positive
result remains a high-confidence reviewed baseline at its stated scope.

All paths below are relative to this project root unless stated
otherwise. The actual SHA-256 of every named mathematical/steering
source is recorded in SOURCE_SHA256SUMS.txt, with worker-relative
paths so it can be checked directly. That checksum file is provenance,
not a proof verdict. No other project or sibling private memory was read.

## Steering and recalled work

- Own TASK.md: full current author-only all-active paired-donor
  assignment. Its instruction prohibits fact_submit and asks for one
  complete construction attempt, or a complete unsuccessful report.
- PROBLEM.md: current override and complete original target, in the
  requested first 130 lines. The old uniqueness-only direction is
  explicitly superseded; no original geometry/data condition changes.
- expert_guidance/GUIDANCE.md: requested current top and first 100
  lines, including historical-use policy and current direction.
- materials/half-original-counterexamples-20261022/
  USER_REQUEST.txt, POLICY.json, HANDOFF.txt: complete contents.
- materials/history-preservation-20261021/README.zh-CN.md and
  USER_CONTEXT.md: complete contents.
- Own local_memory: last 10 notes and 8 events, recovering the completed
  prior conormal-rank task. That old task is not restarted.
- Global-memory plan 4ee75bad94d85beb: full retrieval. It gives the
  current network plan and three subgoals, not a correctness premise.
  Targeted indexed searches were used; no global-memory file scan.
- Skills: query-memory, direct-proving, construct-counterexamples.
  The task's author-only instruction controls over generic skill
  submission guidance. No sub-agent or new verification was launched.

## C093–C095: exact positive mechanisms actually read

Let H denote materials/history-preservation-20261021/.

1. control/launch-20261021/C093_C095_POSITIVE_REUSE.md: full 90-line
   mechanism card, including its original-review distinctions, spaces,
   parameter order, correction scope, and author's reading ledger.
   That ledger is the prior reader's, not this worker's.
2. H/by-id/R019.md: personal continuous ranges **1–108,
   1349–1385, 1530–1906, 1914–2044**. Combined output truncation was
   repaired with separate reads of 1376–1385, 1661–1690,
   1691–1764, 1765–1906, 1914–1983, and 1984–2044.
   These include the exact 0/3 base, corrected Leibniz/weight interface,
   complete local-input Module II, complete physical torus Module III,
   and compact return/degree/endpoint Modules IV–V.
   Lines 109–1348, 1386–1529, and 1907–1913 were not personally read
   in full this round. A targeted heading/formula search gave selected
   snippets only and is not counted as continuous reading.
3. H/counterexample-evidence/C093_SUBMITTED_STATEMENT_REQ1.md:
   complete. Its old embedded author-status text does not supersede
   the actual later return. Its original problem allowed disconnected
   material and boundary; the current CB problem does not.
4. H/counterexample-evidence/C093_SUBMITTED_PROOF_REQ1.md:
   hash checked as the original bound proof, not mechanically reread
   in full. The necessary common material was read in corrected R019.
5. H/counterexample-evidence/C093_REQ1_PREPARATION_BINDING.json,
   C093_RETURN_BINDING_REQ1.json, C093_resp1_structured.json:
   complete actual bindings and returned statement/report/verdict.
   The original complete submission returned correct, with no critical
   errors or gaps, at 2026-10-01 14:08:23.734 UTC. There is no proof echo;
   the proof is input-hash bound. This is historical evidence, not a
   new native return on this packet.
6. H/counterexample-evidence/C095_revision__MINIMAL_CORRECTION.diff:
   complete. Full input derivatives and corrected polynomial Sobolev
   orders are retained; only r=0,4 are used in the carrying application.
7. H/counterexample-evidence/C095_reviews__REVISION_EQUIVALENCE.md:
   personal lines **91–176**, including module reconstructions,
   E1 ledger, replay boundaries, and remaining limitations.
8. H/counterexample-evidence/C095_reviews__COMPLETENESS_AND_PACKAGE.md:
   personal lines **80–116**, including preserved first-report boundary
   and bounded v003 supplement. The supplement restores the interior
   modulus margin and identifies the actual outer embedding/terminal
   width without an extra carrying estimate. It is not a fresh theorem
   verification. Earlier ranges of these two review files were not
   reread in full.
9. H/COUNTEREXAMPLE_EVIDENCE_MANIFEST.json: complete. All 12 entries
   distinguish source hashes and review binding from mathematical
   proof. No original numerical certificate was rerun.

The original historical fixed commit is
5afeef3da02a27edf671e3b35f90083fd504ec03. The central exact versions are:

| Object | SHA-256 |
|---|---|
| Original C093 submitted statement | 1f75d9a389b32b2184de16ba1e7c84cca938ca51f04b5e5db164cf5f6e589a7d |
| Original C093 submitted proof | 77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f |
| Corrected R019 complete proof | cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff |
| Minimal correction diff | 540655de60ca8441bc47dee23e5954e926cfea033efb26bb627db9b27617f760 |
| Actual C093 structured return | cd5c2409735d42f24642aa6dacd8e7200950520395a1428793278bfe95636d29 |
| C095 equivalence review | 8b747df74ab40800e8955093bcb8a99abfb92e027410c2649dbeafd3c32d5420 |
| C095 completeness/package review | e7f0daef85b1881cb104d1870d0b14bd6396e1cad5a407daca22c27df2e88550 |

## Other reviewed history: exact interface-card use

- control/launch-20261021/C096_C097_TOPOLOGY_PORTS_INTERFACE.md:
  full card. Positive tree-handle topology and complete physical port
  gluing retained. No shared-wall nested completion is proposed.
  Its underlying original S/P and review files were not reread.
- control/launch-20261021/RESTORED_C084_RECOMBINATION_INTERFACE.md:
  full card. Recombination acts on whole filled blocks and retains
  the actual background; it cannot connect the present materials.
  No underlying original C084 proof was reread.
- control/launch-20261021/C087_REQ3_REQ4_SCOPE_INTERFACE.md:
  personal lines 1–138 without truncation, containing the full source,
  resonance correction, fixed forward inverse, and excluded
  two-monopole profile used for scope checks. The initial combined
  display also exposed portions of its later reading ledger; these
  are not claimed as a full continuous read of the whole card.
  No original C087 proof or review was reread.
- C029/C139/C140/C142 are used only through the explicit inherited
  scopes in native c9b870abbc056ca4 and f0504a2b98a31670 and the
  current task. No new theorem for arbitrary analytic bodies is
  attributed to them; no underlying library re-audit was made.

## Native facts: correctness source at their declared scopes

The following actual facts were retrieved by ID. Frozen author-status
prose inside an accepted statement does not alter its fact-graph status.

| fact_id | Personal coverage and use |
|---|---|
| e069ec44db95bf21 | Complete statement, separately re-output without truncation. Proof was requested but the initial combined output truncated; no full-proof reading claim. Used for original N/X exhaustion and exposed-common-patch rigidity only. |
| 9777c4cd61c4e2fd | Statement setup, complete conclusion 1, matching operator and lifting limitations. No proof reread. Used for whole outer-wall analyticity and exact hypothetical-root derivative, not a matching inverse. |
| c9b870abbc056ca4 | Statement definitions, exact inherited references, and complete final theorem; tail re-output separately to avoid truncation. No proof reread. Fixed strong-analytic sphere neighborhoods only. |
| f0504a2b98a31670 | Statement scope, reference hypotheses, and conclusions 0–6 as exposed by retrieval; no proof reread. Used only as a scope check, not an existence premise. |
| 80586ba8c9e84cbe | Complete statement. Its realization hypothesis (H) is explicitly assumed; it does not provide a construction. |

Direct named fact files are included in the checksum ledger; there was
no fact-graph scan or write. Search hits outside this list were not used
as proof premises.

## New content, old content, and review boundary

Old: the local augmented analytic section, actual passive-torus
illumination, uniform return, compact tails, single-target control
degree, and finite original-plane disconnected endpoint. They are
preserved, not reported as new discoveries.

New author content: the full all-active equations with every local
control and outgoing response; the exact product-degree condition;
the degree-4 incoming-balance obstruction; the outer-collar torus
evaluation and high-angular-order positive trace defect, including
the finite shape-control neighborhood; and the connected analytic
trial family with its exact full residual and unresolved inverse.

The existing history is used as a high-confidence research baseline
for this author attempt. If any new result is later to be cited as a
fact, its exact historical carrying interfaces and the new derivation
need the authorized necessary native review. None has been promoted
here. No new external published theorem was imported. No internet
search, arithmetic replay, numerical scattering, or mathematical
computation was needed.
# Self-audit — author checks, not verification

execution_backend: PHAROS. Worker stage11n, round23.
No fact_submit is permitted by the current TASK. All new reasoning
is kept in one AUTHOR_UNVERIFIED proof_attempt.

1. Original k/d precede geometry. The only normalization is the
   exact similarity (1); physical length scales by 1/k and FF4
   by k^{-1}. The final hypothetical field has coefficient-one p.
   Auxiliary controls remain explicit until the joint root.
2. Each local w is an actual full exterior Dirichlet response.
   Remote evaluation never reads a local incoming germ outside
   its domain. The coupled fixed-point system retains all
   repeated interactions, both real controls at every unit, and
   all modes.
3. Translation phases have modulus one and are retained in
   (6), (17), and (28). The degree-4 coefficient is exactly
   9/9!!=1/105 in the declared regular basis.
4. The far-separation estimate assumes fixed finite count,
   bounded-size modules, and a uniform Cauchy bound. Its
   constants may depend on all of them. This is not a uniform
   exclusion when those quantities grow.
5. The product degree is conditional. Its required self-map
   inequality is stated separately and is shown to fail in
   the copied-module regime. Every projection retaining
   degree 4 sees the same obstruction.
6. The torus calculation retains the complete same-torus
   logarithmic diagonal, source-area derivative, opposite
   arc, full CFIE inverse, and every cross block. The new
   outer-collar evaluation is derived from the kernel
   formula, not inferred from a near-axis estimate.
7. Disk formulas use cylindrical Bessel functions, distinct
   from the spherical functions in the historical central
   section. The sign in (30) follows from the stated
   Wronskian. The annular integral (31) is real and positive
   for n>b, so its contradiction requires no asymptotic
   Bessel sign assertion or numerical calculation.
8. A single exact Fourier coefficient certifies a nonzero
   whole trace. It is not a finite-mode scattering model.
   The positive coefficient may be very small but is fixed
   before R; no uniform gap as b approaches a is asserted.
9. The small meridian-family claim fixes finite degree and
   a compact parameter box before R. Continuity of the
   full operator, its inverse, and separated evaluation is
   included. Arbitrary toroidal shapes are not covered.
10. The connected family is a genuine analytic diffeomorphic
    image of a ball, with explicit nonzero defining
    gradient at its caps. Nesting has a strict compact
    margin, and all selected interior neck widths are
    positive. These are only geometric candidates.
11. The full residual (39), not finitely many observations,
    is the target. No finite parameter zero, global
    augmented inverse, analytic-width bound during neck
    degeneration, or nonzero global degree is asserted.
12. Existing common-wall rigidity, entire outer analyticity,
    fixed-sphere exclusions, full resonance corrections,
    and conditional source-realization scope are respected.
    The old disconnected examples remain a positive
    reviewed baseline.
13. There was no mathematical computation, numerical root,
    certificate replay, sub-agent, Goal change, model or
    account change, external message, or fact-graph edit.
    Shell operations only read named files, write this
    packet/local logs/report, and record source hashes.
14. The packet is an unsuccessful construction report, not
    a counterexample to CB or a proof of general uniqueness.
    The strong-coupling connected route remains open.
faa4ee02eb1e8178d92ed0146fd28b7337ad3b7eb93a788c72b0fa67d887772b  TASK.md
5fac2881775d14a685f2610335a2b20acda567da2d1acf752d25a2306f8094fb  ../../PROBLEM.md
c3df71d29f86de1609a8cbe099cebbfa19af430215229c3a3af97541bb0e39de  ../../expert_guidance/GUIDANCE.md
33e4586588a3746032da867c2ec3dcf47e0c016c668da3065ed269e567bc8840  ../../materials/half-original-counterexamples-20261022/USER_REQUEST.txt
91b2a46116943e633e3cf4ce7ff71a212a118790060e2776e1c46305f8f226db  ../../materials/half-original-counterexamples-20261022/POLICY.json
64ff2503b4a604179fd48cff9e74a58531a45819f7580db093e45579c6777bc9  ../../materials/half-original-counterexamples-20261022/HANDOFF.txt
cb3072a2c9346d252b411694a7a3ecff2e5451f433f6091f50ddc230cba234a4  ../../materials/history-preservation-20261021/README.zh-CN.md
663b296e95924978dcfbc0733d8b69ac6a95187495fa69acf86b798e92067618  ../../materials/history-preservation-20261021/USER_CONTEXT.md
a99942743e54313a3f9230b3610d1df0ba751c06c533d0e6d5986aebac47fac8  ../../control/launch-20261021/C093_C095_POSITIVE_REUSE.md
e34ab31ddfee5b6fd1a2b2a0056642e967c51a7fbcb95a9c03a13415430937c9  ../../control/launch-20261021/C096_C097_TOPOLOGY_PORTS_INTERFACE.md
f23285d685a048bb580f64d22931b564435c30ceb6a4bf7126835cddb40319fe  ../../control/launch-20261021/RESTORED_C084_RECOMBINATION_INTERFACE.md
10ffeb2c34016bd8bc4e410be47efaa8f0181429bba2c5eb41aec4a6e5bc2b3b  ../../control/launch-20261021/C087_REQ3_REQ4_SCOPE_INTERFACE.md
cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff  ../../materials/history-preservation-20261021/by-id/R019.md
93c34706026f71055b25e5b4c796259385438fca1a1daeb3b075d870d6150491  ../../materials/history-preservation-20261021/COUNTEREXAMPLE_EVIDENCE_MANIFEST.json
1f75d9a389b32b2184de16ba1e7c84cca938ca51f04b5e5db164cf5f6e589a7d  ../../materials/history-preservation-20261021/counterexample-evidence/C093_SUBMITTED_STATEMENT_REQ1.md
77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f  ../../materials/history-preservation-20261021/counterexample-evidence/C093_SUBMITTED_PROOF_REQ1.md
20b48f480bc55abd16b2c5ec973cece70aa20b792612b92890557a5138962b22  ../../materials/history-preservation-20261021/counterexample-evidence/C093_REQ1_PREPARATION_BINDING.json
1f993a3a84706a9284a6de3990efd8d36a22de16e2edd6b11429cc55f9f17f82  ../../materials/history-preservation-20261021/counterexample-evidence/C093_RETURN_BINDING_REQ1.json
cd5c2409735d42f24642aa6dacd8e7200950520395a1428793278bfe95636d29  ../../materials/history-preservation-20261021/counterexample-evidence/C093_resp1_structured.json
540655de60ca8441bc47dee23e5954e926cfea033efb26bb627db9b27617f760  ../../materials/history-preservation-20261021/counterexample-evidence/C095_revision__MINIMAL_CORRECTION.diff
8b747df74ab40800e8955093bcb8a99abfb92e027410c2649dbeafd3c32d5420  ../../materials/history-preservation-20261021/counterexample-evidence/C095_reviews__REVISION_EQUIVALENCE.md
e7f0daef85b1881cb104d1870d0b14bd6396e1cad5a407daca22c27df2e88550  ../../materials/history-preservation-20261021/counterexample-evidence/C095_reviews__COMPLETENESS_AND_PACKAGE.md
7a287d3a02963d32993ba16eed4e0c19559ed5d7e58596dd3b15ea7f085a118d  ../../fact_graph/facts/e069ec44db95bf21.md
0e122aaba8a05862cb77f6e373f0a308efaf31d8e143440429c0a76011d12a27  ../../fact_graph/facts/9777c4cd61c4e2fd.md
7bafadd8d213786983c1eb04792e961b2bf7fff59412c61f0dbdd22263ce295d  ../../fact_graph/facts/c9b870abbc056ca4.md
0dfcd8c58f4904440cad09e30d38d41000f429a4bda74733370e5212b0344ce4  ../../fact_graph/facts/f0504a2b98a31670.md
9a31ca09e981de93c067eb874d2b8f65076ca76503ef6e098efa993c4558536d  ../../fact_graph/facts/80586ba8c9e84cbe.md
