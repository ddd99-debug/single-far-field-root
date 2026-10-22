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
