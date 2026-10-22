# A smooth CB obstacle with an actual critical latitude circle

Worker stage11r2a, native continuation round 11, U3/X share.
Execution backend: PHAROS.
Status: **AUTHOR_UNVERIFIED complete candidate. No fact_submit is authorized
or made.** The historical C045 root certificate is reused at its original
reviewed scope; it is not a native fact or a new certificate execution.

Fix \(k>0\) and a real unit vector \(d\) before choosing the obstacle. The
incident wave is exactly \(p(x)=\exp(ikd\cdot x)\). A legal CB obstacle is a
nonempty bounded path-connected open material with a complete compact,
connected, one-sided embedded \(C^\infty\) boundary and connected own exterior.
For an obstacle \(D\), \(U_D=p+s_D\) denotes its complete outgoing sound-soft
total field, and \(u_D\) is its extension by zero in the material. The full
complex far field has convention

\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}).
\]

Use aligned dimensionless coordinates \(y=kx\), with axial coordinate

\[
z=y\cdot d,\qquad \rho=|y-zd|.
\]

All decimal constants below are exact rationals. Set

\[
a=3,\quad C=7.898134241737266,\quad M=0.858404163805996,
\quad \delta=10^{-13},\quad \eta=0.005,
\]
\[
I=[C-\delta,C+\delta],\quad
J=[M-\eta/2,M+\eta/2],\quad
Q=I\times[M-\delta,M+\delta].
\]

Let

\[
\kappa(s)=Z^{-1}\begin{cases}e^{-1/(1-s^2)},&|s|<1,\\0,&|s|\geq1,
\end{cases}
\qquad Z=\int_{-1}^1e^{-1/(1-s^2)}\,ds,
\]
\[
f(t)=\int_{-1}^1\max\{t-s,1\}\kappa(s)\,ds,
\qquad h=h(\varepsilon)=\frac{\varepsilon}{1+100\varepsilon}>0.
\]

For each finite \(\varepsilon>0\), \(c\in I\), and \(|z|<c+a\), define

\[
q_c(z)=a^2-(|z|-c)^2,
\qquad
g_{h,c}(z)=
\begin{cases}
h^2f(q_c(z)/h^2),&|z|\leq c,\\
q_c(z),&c\leq|z|<c+a.
\end{cases}                                                    \tag{S1}
\]

The agreement at \(|z|=c\) is exact on a neighborhood. Define the complete
dimensionless material and its two-ball reference by

\[
\mathcal D_\varepsilon(c)=
\{y: -c-a<z<c+a,\ \rho^2<g_{h,c}(z)\},
\qquad
\mathcal D_0(c)=B_3(cd)\cup B_3(-cd).
                                                               \tag{S2}
\]

The physical obstacle is \(D_\varepsilon(c)=k^{-1}\mathcal D_\varepsilon(c)\).
For dimensionless scattering write \(U_{\varepsilon,c}\), \(u_{\varepsilon,c}\),
and \(F_{\varepsilon,c}\), with incident wave \(e^{iz}\) and wavenumber one.
The same symbols with subscript zero refer to the complete two-ball response.
On the unchanged upstream spherical band set

\[
y=-cd+r\omega,\quad \omega\in\mathbb S^2,\quad \mu=\omega\cdot d,
\qquad
\alpha_\varepsilon(c,\mu)=\partial_rU_{\varepsilon,c}(-cd+r\omega)|_{r=3}.
                                                               \tag{S3}
\]

The normal in (S3) points out of material into fluid. Axisymmetry makes the
quantity independent of the azimuth. Physical material conormal is

\[
q^{\rm phys}_\varepsilon(c,\mu)=k\alpha_\varepsilon(c,\mu).
\]

**Candidate conclusion.** The following all hold for the explicit family.

1. For every finite positive \(\varepsilon\) and every \(c\in I\),
   \(D_\varepsilon(c)\) is legal CB. It contains the two open reference balls
   and has a cylindrical middle neck of positive radius \(h/k\). The full
   closed symmetric difference, including the smooth junction regions, has
   Newtonian capacity tending to zero uniformly in \(c\). The whole upstream
   band \(\mu\in J\), with a larger spherical band and a fixed radial collar,
   is separated uniformly from every changed cap and neck point.

2. The complete original-load material-zero fields satisfy

   \[
   \sup_{c\in I}\|u_{\varepsilon,c}-u_{0,c}\|_{H^1(B_{16})}\longrightarrow0,
   \qquad
   \sup_{c\in I,\,\mu\in J}
   |\partial_\mu^j(\alpha_\varepsilon-\alpha_0)(c,\mu)|\longrightarrow0,
   \quad j=0,1,2.                                             \tag{S4}
   \]

   The \(H^1\) norm includes the function and all three weak first spatial
   derivatives on the entire ball. In physical coordinates the ball is
   \(B_{16/k}\). The full sources
   \(\Sigma_{\varepsilon,c}=(\Delta_y+1)u_{\varepsilon,c}\), including the
   complete neck reaction, converge uniformly in \(H^{-1}(B_{16})\).
   The full complex far fields converge uniformly, and in each fixed
   \(C^m(\mathbb S^2)\) norm. For each fixed positive \(\varepsilon\),
   \((c,\mu)\mapsto\alpha_\varepsilon(c,\mu)\) is continuous on \(I\times J\).

3. There exists a qualitative \(\varepsilon_*>0\) such that for every
   \(0<\varepsilon<\varepsilon_*\) there is a pair

   \[
   (c_\varepsilon,\mu_\varepsilon)\in\operatorname{int}Q
   \]

   for which the actual field of \(D_\varepsilon(c_\varepsilon)\) vanishes,
   together with its entire spatial gradient, on the complete circle

   \[
   \Gamma_\varepsilon=
   \{x: |kx+c_\varepsilon d|=3,\quad
            (kx+c_\varepsilon d)\cdot d/3=\mu_\varepsilon\}.
                                                                 \tag{S5}
   \]

   Its radius is \(3\sqrt{1-\mu_\varepsilon^2}/k>0\). The scattered far
   field is nonzero. At this circle,

   \[
   \alpha_\varepsilon=0,\qquad
   \partial_\mu\alpha_\varepsilon\ne0,\qquad
   \operatorname{Im}
   \frac{\partial_\mu^2\alpha_\varepsilon}
        {\partial_\mu\alpha_\varepsilon}>3.87.                 \tag{S6}
   \]

4. The actual fluid field is \(C^\infty\) up to the unchanged wall near the
   complete circle. For each fixed such positive \(\varepsilon\), there
   are \(b_\varepsilon,t_\varepsilon>0\) such that, with
   \(n=|kx+c_\varepsilon d|-3\) and
   \(\mu=(kx+c_\varepsilon d)\cdot d/|kx+c_\varepsilon d|\), it has no zero
   when

   \[
   0<n<t_\varepsilon,\qquad
   |\mu-\mu_\varepsilon|<b_\varepsilon,
   \]

   at any azimuth. On the closure \(0\leq n<t_\varepsilon\) its zero set is
   exactly the spherical wall \(n=0\). Thus no distinct real zero-wall patch
   can enter this fluid collar through the critical circle. This is the
   smooth **one-sided** alternative explicitly permitted in TASK.md;
   no assertion about the zero extension inside material is intended.

The historical input is the original reviewed C045/phase034 S(A–C), together
with its complete physical conormal on the parameter square and the strict
degree and derivative enclosures in its original P.md. Its identity and
precise read scope appear in SOURCE_READINGS.md. Native inputs are the
fixed-reference capacity/response argument in fact 788781237016f43a,
proof §1, and the independent forward form/pullback argument in fact
f0504a2b98a31670, Part F. No weak-reference hypothesis \(W\) is imported.

The candidate gives one connected obstacle with a critical circle. It gives
no pair of different obstacles with equal data and no general CB uniqueness
theorem. It claims neither uniqueness nor a smooth nondegenerate branch of
the roots, no convergence of \(\partial_c\alpha_\varepsilon\), no numerical
lower bound for \(\varepsilon_*\), and no uniform local rigidity radius.
# Independent whole reconstruction of the C045 positive-width CB candidate

Reader: stage11b. Date: 2026-10-22 UTC. Execution backend: PHAROS.
Status: INDEPENDENT_RECONSTRUCTION_UNVERIFIED. No native verifier was called.

I reconstructed all conclusions of the exact target statement in
TARGET_STATEMENT.md. I found no carrying gap in the permitted smooth,
one-sided scope. This is a proof-attempt finding, not acceptance and not a
new fact. The original author's native finding is ed94f40646303ef3; its
complete evidence is byte-identical to the supplied WHOLE.md, SHA256
53739851e65f0933e273381b896837c7efedfe3979b027f61ed4c0bbfa90e943.
The original candidate is not used as an unverified premise: the new
interfaces are reconstructed below.

The historical C045 input remains the exactly reviewed original req1
S/P(A–C), run 20260917T161254Z_4af9914d032e. Its actual original response,
full-system bounds and strict enclosures are explicit historical premises,
not Pharos facts. The only native mathematical inputs used here are
788781237016f43a, proof §1, and f0504a2b98a31670, part 0 / Part F, at their
independent forward scopes. Neither a weak-reference condition (W) nor a
uniqueness/fiber conclusion from those facts is imported.

## 1. Fixed data and the exact historical consumer

Fix the original real frequency k>0 and real unit direction d. Rotate the
axis to e3 and put y=kx, z=y3, rho=sqrt(y1²+y2²). The dimensionless wave
is exactly p(y)=exp(iz), with frequency one and coefficient one. Returning
to physical coordinates at the end does not change the prescribed
incidence. Throughout the proof a=3 and

\[
C=7.898134241737266,\quad M=0.858404163805996,\quad
\delta=10^{-13},\quad\eta=.005,
\]
\[
I=[C-\delta,C+\delta],\quad
J=[M-\eta/2,M+\eta/2],\quad
Q=I\times[M-\delta,M+\delta].
\]

Every displayed finite decimal is an exact rational. Write
A0(c)=B3(ce3) union B3(-ce3). Its actual total field is U0,c, with
material-zero extension u0,c. The upstream conormal is

\[
\alpha_0(c,\mu)=\partial_rU_{0,c}(-ce_3+r\omega)|_{r=3},
\qquad\mu=\omega\cdot e_3.
\]

The historical full response is holomorphic for
|c-C|,|mu-M|<eta with the stated bound below 2675. In its notation,
the complete infinite equations are (I+Mmat)x=gcos and
(I-Mmat)y=gsin, and the actual plane coefficients are x+iy and
(-1)^ell(x-iy). The old conormal is the full infinite sum with
multiplier i/[9 j_ell(3) h_ell(3)]. Thus the old derivative is the
actual derivative for the original plane and the entire original
two-ball obstacle. The finite core in that source is used with its
whole-operator inverse and full residual bounds, not as the physical
field. This is the exact scope credited to the reviewed original.

Let A be the real 2 by 2 matrix formed from the following exact stored
complex centers, with first column (Re vc,Im vc) and second column
(Re vmu,Im vmu):

\[
\begin{split}
v_c={}&0.6065658893952276299187345544598721695279938434071686759764282295408745570658731011990779810428171690\\
 &+i\,0.3733439365005587883097387540828443294857748794294916440130035419494296117878921791566700069090255754,\\
v_\mu={}&-1.865845391528504447001518573830341423713296806619348623324681691489419437363084663564462461688395354\\
 &-i\,2.025373925010257555655387752668023910274641091773939737750151851158805991663396118097703021455022394.
\end{split}
\]

Here “columns” means A=(Re vc, Re vmu; Im vc, Im vmu).
The original exact inverse bound is
7.315412834030069644625933009172047793471082456127118331724154758967931865371840224015454978990686014,
which is less than 7.316. The exact original degree bound is

\[
T=1.941667339552684973513907662940328669583118381139594822527460826121332791883819225690421454478839999\,10^{-14}.
\]

With F0=(Re alpha0, Im alpha0) and x=(c-C,mu-M), the original
estimate is

\[
\sup_Q\|A^{-1}F_0-x\|_\infty\le T<\delta.                 \tag{R1}
\]

I checked the exact stored vc, vmu, inverse bound and T against the
original P568–623. No rounded approximation to T is substituted in
the new degree test. The negative old center determinant is harmless
because the normalized degree map uses A inverse. A is not identified
with the new field's Jacobian.

The original bivariate Cauchy estimates explicitly hold at every point
of Q, although the stored fields are named alpha_mu_at_root and
alpha_mumu_at_root. They add 12 M_alpha delta/eta² and
64 M_alpha delta/eta³ to the center enclosures, independently of
whether a point is a root. The first full-Q ball has center vmu and
complex L1 radius

0.0001283693544921445662057424689688399353269200144239638751279277604762590132508254280427655417144089354.

The second has center

\[
4.393082940010093088140132193802418916378773222149069563810466800062549023230638047990634597894954529
-i\,11.28929782774315593008627603568084362125891630136202945508157978652614925973122447698384368452702136
\]

and radius

0.1369273114551604681400191563623323624916976352873873722789483131338098936880299591844734884769134118.

They give, throughout Q,

\[
|\alpha_{0,\mu}|>1.8,\qquad |\alpha_{0,\mu\mu}|<16.        \tag{R2}
\]

For the quotient ball, the exact imaginary center and radius are

3.950899535723113127391142416581244610336378067807331531083765955389381827569523671344806738373727901

and

0.07239814216719865265256740367389081998979090640092060395576627304239671258803030149366194658691363700.

One can avoid the original printed lower endpoint's last-place upward
rounding altogether: this center is greater than 3.9508995 and this
radius is less than .0723982, so the exact difference is greater than
3.8785013, hence greater than 3.8785. Therefore

\[
\operatorname{Im}(\alpha_{0,\mu\mu}/\alpha_{0,\mu})>3.8785
\quad\hbox{throughout }Q.                                \tag{R3}
\]

These are rational comparisons on the supplied enclosing balls, not a
rerun of the arithmetic certificate. The actual original root review
already discharged the full inverse and arithmetic obligations. Its
physical subaudit alone was conditional; I did not confuse that
CHECKPOINT with the root's correct/0/0 verdict.

## 2. Complete material, wall, and exterior at every positive width

Let kappa be the even nonnegative smooth mass-one bump supported on [-1,1]
defined in the target statement, and

\[
f(t)=\int_{-1}^1\max(t-s,1)\kappa(s)\,ds,\qquad
h=\varepsilon/(1+100\varepsilon).
\]

For every finite positive epsilon, 0<h<.01. Direct differentiation in
the smoothed convolution yields

\[
f'(t)=\int_{s<t-1}\kappa(s)\,ds,\qquad f''(t)=\kappa(t-1).
\]

All higher derivatives match at t=0 and t=2 because kappa is flat at
its support endpoints. Thus f is smooth, f=1 on t<=0, f=t on t>=2,
0<=f'<=1, and f>=max(1,t). The last inequality follows by integrating
the two inequalities max(t-s,1)>=1 and >=t-s and using the zero mean.
Monotonicity also gives f<=2 on t<=2.

Put q_c(z)=9-(|z|-c)², and use precisely the target profile

\[
g_{h,c}(z)=
\begin{cases}
h^2f(q_c(z)/h^2),&|z|\le c,\\
q_c(z),&c\le|z|<c+3.
\end{cases}
\]

Denote its open solid of revolution by

\[
A_h(c)=\{-c-3<z<c+3,\ \rho^2<g_{h,c}(z)\}.
\]

At the axial origin q_c is negative on a neighborhood, uniformly for
c in I. The profile is exactly h² there; the absolute-value cusp
therefore disappears before any differentiation is taken. At |z|=c,
q_c is near 9>2h², so the two definitions coincide identically on a
neighborhood. At the two transition levels q_c=0 and q_c=2h² the
flat endpoint matching of f gives smoothness. At the extreme axial
endpoints the profile is exactly the sphere's polynomial. These facts
also establish joint smoothness in c,z on the open axial interval
for each positive h.

Every interior cross section has positive radius. Reference ball
cross sections are contained because g>=q whenever q>0, with equality
on the outward hemispheres. In the entire gap |z|<=c-3 the section is
the disk of radius h. A material point joins the axis by a radial
segment in its cross section, and the open axis interval joins all
such points. Thus the material is nonempty, open, bounded and
path connected.

Away from the two extreme poles the full boundary is the single
embedded surface rho=sqrt(g), parametrized by height and azimuth.
The function rho²-g has nonzero radial gradient there, with its
negative side equal to material. No additional end disk or inner
component is a boundary: all interior axial radii are positive.
The two missing pole charts are exactly spherical caps. This proves
smoothness, compactness, connectedness, embeddedness, and the complete
one-sided property of the full wall.

We also have 0<g<=9: where q<=2h² use g<=2h²<9, and elsewhere use
g=q<=9. Any exterior point at a height in the body's axial interval
can be joined radially to rho=4 while remaining strictly above the
wall radius; for starting radius greater than 4 move inward only
as far as 4. At heights outside that interval the horizontal plane
is unobstructed except for a boundary pole, which is not exterior.
The full cylinder rho=4 connects these paths to one another and
to infinity. The own complete exterior is path connected.
All CB conditions hold for every finite positive epsilon.
The body is contained in B12 because |z|<11 and rho<=3.

## 3. Full closed defect and a uniformly untouched complete band

Let

\[
K_{h,c}=\overline{A_h(c)\triangle A_0(c)}.
\]

Since A0(c) is contained in Ah(c), only added material is involved.
The profiles can differ only on the facing halves with q<2h²,
where g<=2h². Taking the closure does not remove that bound. Hence

\[
K_{h,c}\subset\{\rho\le\sqrt2h,\ |z|\le c\}
           \subset\{\rho\le\sqrt2h,\ |z|<8\}.             \tag{R4}
\]

This is the full closed symmetric difference, including every old
cap portion no longer exposed and every smoothed junction. It is not
a set obtained by deleting the cap contribution.

For a fixed smooth psi equal to one on [-9,9], supported in (-10,10),
with values in [0,1], set Lh=log(1/(2h)) and

\[
v_h(\rho)=
\begin{cases}
1,&\rho\le2h,\\
\log(1/\rho)/L_h,&2h<\rho<1,\\
0,&\rho\ge1,
\end{cases}
\qquad \zeta_h(y)=\psi(z)v_h(\rho).
\]

The plateau contains a neighborhood of every set (R4). Direct
cylindrical integration gives

\[
2\pi\int |v_h'|^2\rho\,d\rho=2\pi/L_h,\qquad
\int v_h^2\rho\,d\rho\le2h^2+1/(4L_h^2).
\]

The second integral uses the exact integral
int_0^1 rho log²(1/rho) d rho=1/4. Axial differentiation of psi costs
only a fixed constant times that second integral. Thus

\[
\|\zeta_h\|_{H^1(\mathbb R^3)}^2
 \le C(L_h^{-1}+L_h^{-2}+h^2)\longrightarrow0,            \tag{R5}
\]

uniformly in real c. Smooth positive mollification with radius less
than half the plateau-to-defect distance leaves value one near K,
keeps compact support and cannot increase the gradient L2 norm.
These are admissible Newtonian capacity tests, so cap_N(Kh,c) tends
to zero uniformly. The H1 cutoffs before mollification are sufficient
for the recovery sequences below.

Take the larger spherical collar

\[
\mathcal C_c=\{-ce_3+r\omega:|r-3|<.1,\
                         \omega\cdot e_3\in(M-\eta,M+\eta)\}.
\]

Throughout this collar,

\[
\rho\ge2.9\sqrt{1-(M+\eta)^2}>1.4.
\]

The other ball is absent because its center distance is at least
2(C-delta)-3.1>12. Its distance from the full defect is greater than
1.4-sqrt(2)/100>1.3. Both material assignments here are exactly r<3,
both walls are r=3, and both fluid assignments are r>3. The closed
target latitude interval J has a fixed positive buffer inside the
larger interval. These properties hold at every azimuth and at
every allowed h,c. The collar also lies in B12 and has z<-3;
these two facts will identify the positive-width parameter map.

## 4. The physical variational problem and compact parameter uniformity

Let H=H1(B16;C). For any of these smooth obstacles B, define

\[
V_B=\{v\in H:v=0\text{ a.e. in }B\}.
\]

This is the full inner-zero space with free outer trace. Across the
complete smooth inner wall, the two traces of an H1 function agree,
so membership gives the exterior zero trace. Conversely, zero trace
allows H1 extension by zero. No outer zero-trace condition is imposed.

Let gamma be the trace on S16, T:H^(1/2)(S16) to H^(-1/2)(S16)
the complete outgoing DtN at frequency one, and T0 the diagonal operator with all multipliers
-(ell+1)/16. The two native forward inputs supply

\[
\begin{split}
a(v,w)&=\int_{B16}(\nabla v\cdot\nabla\bar w-v\bar w)
                      -\langle T\gamma v,\gamma w\rangle,\\
f_p(w)&=\langle\partial_rp-T\gamma p,\gamma w\rangle,\\
b(v,w)&=\int_{B16}(\nabla v\cdot\nabla\bar w+v\bar w)
                      -\langle T_0\gamma v,\gamma w\rangle.
\end{split}                                                \tag{R6}
\]

Forms are linear in the first argument. The form b is coercive on H
and a-b is compact: the volume difference factors through the compact
L2 embedding, and the full DtN difference has multipliers
O((ell+1)^(-1)) in the stated trace spaces. All angular degrees
and orders are retained. Positivity of every imaginary outgoing
multiplier, with exterior continuation, proves zero kernel on V_B
when the full exterior is connected; the compact Fredholm argument
then proves invertibility. This applies to the two-ball reference
as well as every positive-width connected body. No interior spectral
condition or nonzero-set condition enters.

For the material-zero actual field,

\[
a(u_B,w)=f_p(w)\quad(w\in V_B).                            \tag{R7}
\]

Conversely this identity imposes the complete zero inner trace and
the outer relation that uB-p is outgoing. It identifies exactly the
unit original-plane response. This load contains no arbitrary phase,
amplitude, density or obstacle-dependent entire remainder.

Now let h_n tend to zero and c_n be any sequence in I. After extraction
c_n tends to c_*. Choose smooth cutoffs chi_plus and chi_minus equal
to one on B4(plus/minus c_*e3), supported in the disjoint balls
B5(plus/minus c_*e3). These supports are contained in B14. With
t_n=c_n-c_*, put

\[
\Phi_n(y)=y+t_n(\chi_+(y)-\chi_-(y))e_3.                  \tag{R8}
\]

For large n its perturbation has Lipschitz norm below 1/2. This
gives injectivity, and solving y=x-(Phi_n(y)-y) by contraction gives
surjectivity. The nonsingular derivative gives a smooth global
inverse. It is identity outside B14 and maps each complete
reference ball by the required translation. Thus

\[
\Phi_n(A_0(c_*))=A_0(c_n),\qquad \Phi_n\longrightarrow{\rm id}
\quad\hbox{in }C^1.
\]

Set B_n=Phi_n^(-1)(Ah_n(c_n)) and B_*=A0(c_*). Then B_n contains
B_*, and its full closed difference from B_* is
Phi_n^(-1)(Kh_n,c_n). The functions eta_n=zeta_h_n composed with
Phi_n equal one near that full difference and tend to zero in H1
by the uniformly bounded Jacobians and derivatives.

Both limiting space conditions can now be checked directly.
If z_n in V_Bn converges weakly in H to z, it is zero on B_* for
every n, so the weak L2 limit is zero there. Thus z belongs to V_B*.
For recovery, smooth functions on the closed outer ball vanishing
near the closed B_* are dense in V_B*. The fixed smooth-wall
zero-trace Hardy inequality supplies this density: cut off a shrinking
inner collar, bound its extra gradient by |v|²/dist², whose integral
on that shrinking collar tends to zero, then extend at the outer
sphere and mollify. The reference is fixed here; no uniform neck
chart is used. For each such smooth v,

\[
v_n=(1-\eta_n)v\in V_{B_n},\qquad v_n\longrightarrow v
\quad\hbox{strongly in }H.
\]

The product estimate follows from bounded v and its first derivatives
and eta_n tending to zero in H1. A diagonal approximation gives
recovery for every element of V_B*. These are exactly the two Mosco
conditions, paid for the actual spaces.

Let j_n=det D Phi_n>0 and G_n=j_n(D Phi_n)^(-1)(D Phi_n)^(-T),
with the matrix operations evaluated at the same reference point.
Changing variables in the entire physical problem gives

\[
a_n(v,w)=\int_{B16}(G_n\nabla v\cdot\nabla\bar w-j_nv\bar w)
                 -\langle T\gamma v,\gamma w\rangle,\qquad
\|a_n-a\|_{H\times H}\longrightarrow0.                    \tag{R9}
\]

Because the maps are identity on an outer collar, the transformed
right side is exactly f_p, including the original plane's outer
phase. The physical pullbacks v_n^phys=u_h_n,c_n composed with
Phi_n solve a_n(v_n^phys,w)=f_p(w) on V_Bn.

Here is the complete inverse argument for the changing forms; it
does not claim a_n-b is compact. If their inverse norms were
unbounded, take unit z_n in V_Bn whose restricted residuals tend
to zero. Weak compactness and the weak space condition give
z in V_B*. For each w in V_B*, use its strong recovery w_n.
Equation (R9) and boundedness imply a(z,w)=0. The fixed two-ball
inverse gives z=0. Testing the residual with z_n gives
a_n(z_n,z_n) tending to zero, so a(z_n,z_n) tends to zero.
Compactness of a-b and weak convergence to zero then give
b(z_n,z_n) tending to zero, contradicting coercivity and unit norm.
Every a_n restriction was invertible by physical pullback, so this
proves the required eventual bound on its full inverse.

Consequently the physical v_n are bounded. The same recovery test
identifies every weak limit with u_*=u0,c_*. For e_n=v_n-u_*,
using the equation tested with v_n and then weak convergence gives

\[
\begin{split}
a(e_n,e_n)
&=a(v_n,v_n)-a(v_n,u_*)-a(u_*,v_n)+a(u_*,u_*)\\
&\longrightarrow f_p(u_*)-a(u_*,u_*)=0.
\end{split}
\]

Compactness of a-b and coercivity of b give strong H1 convergence.
There was no test of the variational equation against e_n, which
need not lie in V_Bn.

The reference pullback u0,c_n composed with Phi_n solves a_n with
the same load on the fixed space V_B*. The fixed inverse and the
norm-small perturbation give its strong convergence to the same
u_*. Subtract the two pullbacks and compose with Phi_n^(-1), whose
H1 operator norms are uniformly bounded by change of variables.
It follows that

\[
\|u_{h_n,c_n}-u_{0,c_n}\|_{H^1(B16)}\longrightarrow0.
\]

If the supremum over c in I failed to tend to zero, a violating
sequence and a compact c subsequence would contradict this result.
This proves the claimed uniform whole-ball response convergence.
The identical contradiction proves a uniform inverse bound for
all sufficiently small h and c in I. Nowhere is the closed
difference of shifted whole balls assumed capacity-small.

## 5. Full reaction source and complete FF4

Distributional integration by parts, with material normal nu, gives

\[
\Sigma_B=(\Delta+1)u_B=(\partial_\nu U_B)\delta_{\partial B}.
\]

The fluid domain's inner outward normal is -nu, so the displayed
sign is positive. Its complete compact support lies in B12.
For all H1_0(B16) tests, the distributional definition gives

\[
\|\Sigma_{h,c}-\Sigma_{0,c}\|_{H^{-1}(B16)}
\le\|u_{h,c}-u_{0,c}\|_{H^1(B16)}.                         \tag{R10}
\]

This includes the entire new neck and all changed caps, without any
area or pointwise conormal estimate on them.

With Phi_1(y)=exp(i|y|)/(4 pi |y|), one has
(Delta+1)Phi_1=-delta_0 and u_B=p-Phi_1*Sigma_B. The difference of
the two sides is a globally regular homogeneous solution outgoing
outside a ball; outgoing uniqueness makes it zero. For a cutoff
chi supported in B16 and equal to one near the closed B12,
the bilinear distribution pairing gives the FF4 amplitude

\[
F_B(\theta)=-\langle\Sigma_B,\chi(y)e^{-i\theta\cdot y}\rangle.
\]

Every fixed number of angular derivatives of these tests is uniformly
bounded in H1 because their support is fixed. Equation (R10) proves
uniform convergence of the full complex far fields in every fixed
C^m norm. No mode projection or deletion of a source part is used.

## 6. Exact parameter map at a positive width

Fix h>0 and c0 in I. Choose a smooth odd s with |s|<=1 and
s(z)=sign(z) for |z|>=3, and a smooth chi equal to one on B12
and zero outside B14. For t=c-c0 sufficiently small define

\[
\Psi_t(y)=y+t\chi(y)s(z)e_3.
\]

The same global contraction argument makes this a smooth
diffeomorphism close to identity in C1. On the entire material
chi=1, so it preserves rho and uses the scalar height map
Z_t(z)=z+t s(z). This map is strictly increasing when
|t| times the derivative bound of s is less than one.

The exact profile equality is

\[
g_{h,c0+t}(Z_t(z))=g_{h,c0}(z)
\quad(-c0-3<z<c0+3).                                    \tag{R11}
\]

For |z|>=3, signs are unchanged for small t and
|Z_t(z)|-(c0+t)=|z|-c0. Both the q value and the choice of
facing/outward piece are preserved. For |z|<3, both heights
lie strictly within their constant-radius cylinders because
c-3>4.8; both sides of (R11) equal h². The map carries the
two outer height endpoints to -(c0+t)-3 and (c0+t)+3.
Its monotonicity makes it onto the intervening interval.
Equation (R11), together with unchanged rho, therefore proves
Psi_t(Ah(c0))=Ah(c0+t) exactly. This also explains the author's
middle-interval wording: its endpoints move from -3,3 to
-3-t,3+t, all within the unchanged-radius neck.

On the one fixed inner-zero space V_Ah(c0), pulling back the physical
equation gives an operator-norm O(|t|) perturbation with exactly f_p.
Its fixed inverse and Neumann perturbation give

\[
u_{h,c0+t}\circ\Psi_t\longrightarrow u_{h,c0}
\quad\hbox{in }H^1(B16).                                 \tag{R12}
\]

This is the independent forward mechanism of f0504a2b98a31670,
Part F, applied at fixed positive width. Near the entire band of
§3, chi=1 and z<-3, so Psi_t(y)=y-te3 exactly. The sphere
center, normal, latitude, local PDE and fluid side are preserved
by this translation. The local estimates in §7 below turn (R12)
into C²(J) continuity of the conormal in c. This pays the
joint continuity needed by degree without any c-derivative
statement or passage of a derivative through h=0.

## 7. Local boundary estimates with the lower solution norm retained

The precise external source checked is MIT 18.156, Spring 2004,
Lecture 21, Higher Elliptic Regularity, May 4; instructor Jeff
Viaclovsky, notes attributed in the supplied source ledger to Yanir
Rubinstein. Source identifier MIT-18.156-2004-L21, boundary theorem
and proof pp.4–6, higher-order corollary p.6.
The source is the
[official PDF](https://ocw.mit.edu/courses/18-156-differential-analysis-spring-2004/16363414749538ad5a128830b18e6c95_da10.pdf).

The specialization used is: on a fixed smooth bounded domain Omega,
for an integer m>=2, a zero-Dirichlet H1 solution of a smooth real
uniformly elliptic second-order equation Lw=f, f in H^(m-2), belongs
to H^m and obeys

\[
\|w\|_{H^m}\le C_m(\|w\|_{H^1}+\|f\|_{H^{m-2}}).          \tag{R13}
\]

The source allows a trace datum phi; here phi=0 has every required
regularity. The lower solution norm is essential and is retained.
The source's boundary-flattening proof preserves ellipticity,
controls tangential difference quotients with zero trace, obtains
the remaining normal second derivative from the PDE, and gives
the higher-order boundary corollary. The displayed global H2
formula has an incidental Omega-prime notation; the statement,
covering argument and higher-order corollary specify the whole
smooth domain. No estimate deleting the lower norm is inferred.

For the actual difference w=Uh,c-U0,c in the common fluid collar,
(Delta+1)w=0 and its trace on r=3 is zero. Use finitely many fixed
spherical charts covering the whole closed band J, translated by
-ce3. Their buffers lie in the larger collar of §3. A cutoff
supported away from the artificial boundaries gives a function
chi w in H1_0 of a fixed smoothly rounded chart domain and

\[
(\Delta+1)(\chi w)
=2\nabla\chi\cdot\nabla w+(\Delta\chi)w.                  \tag{R14}
\]

At the first step the right side is L2 and is bounded by the local
H1 norm. Estimate (R13) gives H2 on a smaller chart. At each next
step choose another cutoff supported within the region already
controlled. If w is H^(m-1) there, the right side of (R14) is
H^(m-2), bounded by that known norm. Inductively,

\[
\|w\|_{H^m(\text{smaller fluid collar})}
\le C_m\|u_{h,c}-u_{0,c}\|_{H^1(B16)}.                    \tag{R15}
\]

The coefficients of the flattened Laplacian, all cutoffs, ellipticity
constants, chart sizes and buffers are fixed up to translation.
There is no constant depending on neck curvature. This localization
also shows directly why neither a global inverse estimate at an
eigenvalue nor a false uniform global boundary chart is needed.

In three dimensions H5 embeds in C^{3,beta}, beta<1/2, on these
fixed smooth domains. Two latitude derivatives of a normal
derivative use spatial derivatives only through order three; their
coefficients are bounded on the band because it avoids the poles.
Consequently

\[
E_j(h):=\sup_{c\in I,\mu\in J}
|\partial_\mu^j(\alpha_h-\alpha_0)(c,\mu)|\longrightarrow0,
\qquad j=0,1,2.                                         \tag{R16}
\]

Apply the identical estimate to the translated actual differences
in (R12) to obtain C² conormal continuity in c. Each individual
field is one-sided C-infinity at the band by the same argument
for every finite m. Both real and imaginary parts obey the real
estimate. This proves the requested regularity of the actual
new field, independently of remote wall smoothness constants.

## 8. The new critical circle and its strict ratio

Rotations about e3 preserve the complete new geometry, original
plane and outgoing condition; uniqueness makes the actual field
axisymmetric. Thus alpha_h(c,mu) is independent of azimuth.
By §6 it is continuous on Q. Choose h small enough that

\[
7.316 E_0(h)<(\delta-T)/2,\qquad
E_1(h)<10^{-3},\qquad E_2(h)<10^{-3}.                     \tag{R17}
\]

This choice exists by (R16). No quantitative neck threshold is
inferred. With Fh=(Re alpha_h,Im alpha_h), (R1) and (R17) give

\[
\sup_Q\|A^{-1}F_h-(c-C,\mu-M)\|_\infty
<T+(\delta-T)/2<\delta.                                  \tag{R18}
\]

At each boundary point of Q at least one displacement coordinate
has modulus delta. That component cannot vanish in the straight
homotopy between the identity displacement and A^(-1)Fh.
The degree is one, and there is an interior pair (c_h,mu_h)
with alpha_h=0. This argument selects at least one root at
each small h; it does not choose a unique or differentiable branch.

At that root, the actual wall trace vanishes, all tangential
derivatives vanish, and the material normal derivative vanishes.
Axisymmetry gives U=0 and the full gradient zero on the full
positive-radius latitude circle.

To retain the strict ratio, put A1=alpha0,mu, B1=alpha0,mumu,
Ah1=alphah,mu and Bh1=alphah,mumu. On Q,

\[
|A_{h1}|>1.799,\qquad
\left|B_{h1}/A_{h1}-B_1/A_1\right|
<\frac{.001}{1.799}+\frac{16(.001)}{1.8(1.799)}
=\frac{89}{16191}<\frac{3}{500}=.006.
\]

The last exact comparison is 44500<48573. Equations (R2)–(R3)
therefore imply alphah,mu is nonzero and

\[
\operatorname{Im}(B_{h1}/A_{h1})>3.8785-.006
=3.8725>3.87.
\]

Vanishing scattered far field would force the scattered solution
to vanish on the connected exterior. Its total field would then
be the nowhere-zero plane with zero complete boundary trace,
which is impossible. Thus the new scattered far field is nonzero.

## 9. Actual smooth one-sided exclusion of a second zero wall

Fix any one positive width and root supplied by §8. Let n=r-3>=0,
let mu0 be this root latitude, and suppress the fixed c,h labels.
The entire collar is actual fluid for n>0. Its field is smooth
up to n=0 and has zero trace. Define

\[
V(n,\mu)=\int_0^1\partial_n U(tn,\mu)\,dt.
\]

Then U=nV on this one-sided collar, V is smooth up to the wall,
and V(0,mu)=alpha(mu). This is division of the fluid field, not
division of its zero extension through material.

The axisymmetric Helmholtz equation is

\[
U_{rr}+\frac2rU_r+\frac1{r^2}L_\mu U+U=0,\qquad
L_\mu=(1-\mu^2)\partial_\mu^2-2\mu\partial_\mu.
\]

Using the trace and then differentiating this equation once in r
gives on r=a

\[
U_{rr}=-2\alpha/a,\qquad
U_{rrr}=(6/a^2-1)\alpha-L_\mu\alpha/a^2.
\]

All limits here are legitimate one-sided limits of the actual
smooth solution. At the root alpha=0, U=nV consequently gives

\[
V_n(0,\mu_0)=0,\qquad
\tfrac12V_{nn}(0,\mu_0)
=-\frac{(1-\mu_0^2)\alpha_{\mu\mu}-2\mu_0\alpha_\mu}{6a^2}.
                                                               \tag{R19}
\]

Let A1=alpha_mu(mu0), which is nonzero, and R=Re(V/A1).
At the base point R_mu=1 and R_n=0. Choose a small closed
one-sided rectangle on which R_mu>1/2. At n=0, the two
latitude endpoints on opposite sides of mu0 have strictly opposite
signs; for small n>=0 the signs persist. Strict monotonicity and
the intermediate value theorem give a unique mu=phi(n) containing
every zero of R in this rectangle. Implicit differentiation for
n>0, followed by continuous one-sided limits and induction, makes
phi smooth up to zero with phi(0)=mu0 and phi'(0)=0.
In particular phi(n)-mu0=O(n²).

Taylor's theorem with a one-sided remainder now gives

\[
\operatorname{Im}\frac{V(n,\phi(n))}{A_1}
=-\frac{1-\mu_0^2}{6a^2}
  \operatorname{Im}\frac{\alpha_{\mu\mu}}{\alpha_\mu}\,n^2
  +o(n^2).                                               \tag{R20}
\]

Indeed the radial linear term is zero, and the latitude linear
term is phi(n)-mu0 because V_mu/A1=1, hence is real. The mixed
term is O(n³) and the pure latitude quadratic term O(n⁴).
The term -2mu0 in (R19) is real after normalization. This leaves
exactly the coefficient in (R20).

Since |mu0|<1 and the quotient's imaginary part exceeds 3.87,
that coefficient is strictly negative. For all sufficiently small
n>0 the imaginary part is nonzero. A zero of V would have to
lie on the unique R=0 curve and hence would contradict (R20).
Thus U has no off-wall zero in a sufficiently small fluid collar.
At n=0 its trace on the entire retained spherical band is zero. Axisymmetry means the
same two scalar intervals work at all azimuths, giving the claimed
neighborhood of the whole circle for this fixed positive width.

No analytic continuation across the new wall, two-sided assertion,
uniform rigidity radius, c-derivative limit, or smooth root branch
is needed or asserted.

## 10. Scaling, scope, and independent assessment

Undoing the rotation and y=kx gives the exact target obstacle,
with full critical circle

\[
|kx+c_hd|=3,\qquad (kx+c_hd)\cdot d/3=\mu_h.
\]

Its radius is 3sqrt(1-mu_h²)/k>0. Physical conormal is k alpha_h;
its two latitude derivatives have the same factor, so the ratio
is unchanged. Whole-ball H1 and H^-1 convergence transfer with
constants depending only on the fixed k. Newtonian capacity scales
as cap_N(k^-1 K)=k^-1 cap_N(K); physical FF4 is k^-1 times the
dimensionless amplitude (with the corresponding rotated direction).
The finite-width geometry remains legal CB.

All items of the original target have thus been independently
reconstructed using the specified historical premise, the two
accepted forward facts, and the precisely applied local regularity
input. No carrying gap or required mathematical repair was located.
The explicit identity (R11) and the exact quotient comparison are
clarifications of existing steps, not changes of geometry or scope.

This independent assessment is not a verifier verdict. It supports
a future authorized whole review of the one-obstacle CB
critical-circle result. It produces no two distinct equal-data
obstacles and no proof of general X, N, or CB uniqueness. The
one-sided rigidity continues to block a second zero wall entering
this particular circle's fluid collar; it supplies no global
two-wall restriction for arbitrary matching obstacles.
# Independent U3 whole-read result

Worker stage11b, 2026-10-22 UTC. Execution backend: PHAROS.
Status: INDEPENDENT_RECONSTRUCTION_UNVERIFIED; no fact_submit and no
native verifier verdict.

The entire candidate ed94f40646303ef3 was independently reconstructed.
No carrying mathematical gap was located within its stated smooth
one-sided scope. The exact target statement is saved in
TARGET_STATEMENT.md; the independent argument is RECONSTRUCTION.md.
SOURCE_READINGS.md records the actual reading and its limits.

The reconstruction covers every positive-width CB condition, the full
closed defect including changed caps and junctions, uniform logarithmic
capacity cutoffs, and separation of the entire preserved spherical
band. It checks both varying-domain zero-trace space limits, norm
convergence of the actual pulled forms, the unchanged original load,
full compact/coercive inverse control and strong whole-ball H1
convergence uniform in the real separation parameter. Full sources,
all neck reactions, all modes and complete FF4 are retained.

The exact positive-width axial map carries the actual radius profile.
Fixed local boundary estimates retaining the lower H1 norm yield two
latitude derivatives of conormal convergence and c continuity. The
exact original rational degree bound supplies a root for each small
positive width. The latitude derivative stays nonzero and the ratio's
imaginary part stays above 3.87. Actual one-sided smooth division,
the boundary PDE, an explicit one-sided implicit curve and a Taylor
remainder exclude every off-wall fluid zero near the entire new circle.

No repair to the statement or construction is proposed. Two useful
clarifications appear in the reconstruction: the exact axial profile
identity, and a rational quotient-margin comparison that avoids the
last-place rounding of the old displayed lower endpoint.

Route worth continuing: **yes**, to a future whole native review if
separately authorized by main. This return does not authorize a call;
the current assignment reserves the sole slot to C1/a33.

The result remains one physical CB obstacle, not an equal-data
counterpair. It claims no c-derivative limit, unique smooth root branch,
two-sided analytic extension, quantitative width threshold, uniform
rigidity radius, or general X/N/CB closure.
# Exact reading, source identity and action ledger

Reader: stage11b, 2026-10-22 UTC. Execution backend: PHAROS.
This is this reader's scope, not inherited credit from stage11r2a,
sub58, the historical verifier, or another worker.

## Direction and retrieval

Read the whole installed TASK.md first and saved its exact copy as
ASSIGNMENT.md. It assigns independent reconstruction of U3's actual
CB critical-circle candidate and explicitly forbids a gate, private
memory access, new actors and an automatic successor. No own or
other-worker private memory was read or written.

Read the complete supplied control card
control/launch-20261021/X_C045_PHYSICAL_STABILITY_AND_CB_INTERFACE.md
and the complete staged
subagents/sub58/review_binding/c045_physical_stability/READER_EVENT_DELTA.json.
These supply direction and source identities, not new mathematical facts.
Read expert_guidance/GUIDANCE.md lines79–135, including the do-not-cite
section, before the public official-source lookup.

Used query-memory, direct-proving and search-math-results skills.
Relevant shared queries were:

- gm_search: ed94f40646303ef3 C045 CB stability U3.
- gm_search restricted to verification/obstacle/dead_end:
  ed94f40646303ef3 failure gap review.
- fact_search: capacity original response full H-1 varying domain
  788781237016f43a.
- gm_get of the exact candidate ed94f40646303ef3.
- fact_get of 788781237016f43a and f0504a2b98a31670, with proofs.

Some large tool returns were truncated on first display; those displays
are not counted as complete reading. The exact relevant files and
sections were subsequently read as specified below. The search found no
candidate-specific rejection to repair. It did recall the known
788781 retrieval appendix boundary issue, irrelevant to its complete
Section1 read here; I did not infer that a returned prefix was its whole
historical appendix.

No new theorem search was needed: the task supplied the exact MIT
regularity source and the relevant native facts. I reused this source
path rather than repeat the author's prior Matlas/arXiv search.
That earlier search, the rejected arXiv estimate and the old addition
paper are not new literature-reading credit in this round.

## Candidate binding and whole reading

The exact native evidence of ed94f40646303ef3 was fetched and saved as
sources/CANDIDATE_NATIVE_EVIDENCE.md. Its 56,731 characters equal the
author's public/c045_cb_stability/WHOLE.md byte for byte (cmp exit0).
Both have SHA256
53739851e65f0933e273381b896837c7efedfe3979b027f61ed4c0bbfa90e943.
It consists of the five complete sections listed below plus wrappers.

The following exact author files were read in full:

| File | Actual read scope | Recomputed SHA256 where used to bind target |
|---|---|---|
| STATEMENT.md | All181 lines | 57b72ed3658a2a4967d806a48967a88e30d4632a98b7cb64c269875caca120fa |
| PROOF.md | All919 lines, in blocks1–430,431–900,901–919 | a808f9359c1854595e386b6910a9561b60a42fe7a72c587513b29d963e62a621 |
| SOURCE_READINGS.md | All193 lines | Bound through whole evidence |
| SELF_AUDIT.md | Whole file, with an untruncated second display | Bound through whole evidence |
| RESULT.md | Whole file, with an untruncated second display | Bound through whole evidence |
| GM_RECORD.json | Whole object | Independently checked against native evidence |

The author source directory was listed only to locate the task-specified
public copies. No worker private files were read. TARGET_STATEMENT.md
is the exact author statement; sources/CANDIDATE_PROOF.md is the exact
original candidate proof. Reading the favorable self-audit was not a
substitute for the complete proof reconstruction.

## Original C045 premise and review

Fixed historical commit:
5afeef3da02a27edf671e3b35f90083fd504ec03.
Original prefix:
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_045/phase034/.
Exact original run: 20260917T161254Z_4af9914d032e.

I used only the already-authorized public copies supplied by the task,
not another project or private historical workspace.

| Historical object | Actual new reading/check in this round |
|---|---|
| native_phase_034/S.md | All17 lines |
| native_phase_034/P.md | Lines1–210: complete mathematical exposition, reconstruction, infinite-system interface, degree and local rigidity arguments; lines568–626: full displayed conormal, exact degree/derivative/ratio output and closing lines |
| Root RESULT.md | Whole131-line report |
| physical_audit/AUDIT_NOTES.md | Whole111-line report |
| physical_audit/RESULT.md | Whole13-line conditional result |
| verification.json | Whole actual verdict object |
| native_phase_034/ACCEPT.md | Whole11-line exact-scope acceptance |
| native_phase_034/BIND.json | Whole binding object |
| native_phase_034/resp1_body.json | Whole actual response body |
| execution/TERMINAL_SERVICE_BINDING.json | Whole116-line binding record |
| SCOPE.md | Whole13-line scope record |
| native_phase_034/req1.json | Both mathematical payloads extracted with jq -j and compared, not a separate full escaped-JSON prose read |

The full embedded program body at P211–567 was **not** read or executed
in this round. Saving its full source in the request-proof extraction
does not claim otherwise. I did not read or replay the separate
arithmetic audit, all20 audit_records, replay logs, or root interval
check scripts; nor did I read ATTACK or other exploratory C045 branches.
The original verifier's replay is a historical fact reported in its
review, not this reader's action.

Byte comparisons independently made here:

- extracted req1.statement equals the supplied original S, exit0;
- extracted req1.proof equals the supplied original P, exit0;
- extracted resp1_body.statement equals req1.statement, exit0.

The response has no proof echo. The extracted complete strings are
preserved in sources/C045_REQUEST_STATEMENT.txt,
sources/C045_REQUEST_PROOF.txt and sources/C045_RESPONSE_STATEMENT.txt.
Their identity does not turn the historical result into a native fact.

Recomputed historical SHA256 identities:

- S: 4af9914d032e84042669df5ed4f3eb0f8b2d3917edf123f5cb2edd02fe734c63.
- P: f16c270413f9a0cdaae025340937acfa0c7895ca344f56cec05b1e61459d1d18.
- req1: 38f85c32d1c496f16b291b0234d0d5446a4be7f6157a429ecc34d88b1edaf7a3.
- resp1_body: 87d407bfa6fe23e9003611bc3f4e6c157331f792e11aee2da64957ac1d89745a.
- root RESULT: 4bd2b5d93ccd332704e42e9f8982fa0964a2c2d6fa94f2a9457c8dbdc10289e2.
- physical AUDIT_NOTES: e80884323e18ef2da255743f2580f0476b1b9f771e48f6b159252dde45e1c2e0.

The root report and actual body say correct with no critical errors and
no gaps for S(A–C). The physical subaudit explicitly conditioned its
work on the upstream full inverse/arithmetic; the root report discharged
those conditions. The terminal record's general-original-goal
unresolved fields do not negate its explicit narrow author acceptance.
No result outside the exact original S/P scope inherits that verdict.

## Accepted native mathematical inputs

For fact788781237016f43a I read the raw named fact file's lines1–95
for definitions/scope and lines256–483 for the **complete proof §1**,
including capacity cutoffs, both space conditions, the full outgoing
form, exact original load, compact/coercive inverse and strong
convergence. Whole-file hash:
af95b2ea795bfc8f92d16c7748e5bfe6ce22a85404c0870b2181938e76c406b7.

For factf0504a2b98a31670 I read the raw named file's lines278–299
(complete part0 statement) and lines449–692 (PartF context and
F.1/F.2/F.3 through the whole-ball H1 estimate). This covers the
inner-zero space, every outgoing harmonic mode, fixed load, actual
coordinate pullback, operator-norm perturbation and return to
physical coordinates. Whole-file hash:
0dfcd8c58f4904440cad09e30d38d41000f429a4bda74733370e5212b0344ce4.

I do not claim to have read the entire large fact files or their
historical appendices in this round. Hashing a whole file and
fact_get transport are not whole-proof reading. Only the stated
forward scopes are used. Neither reference's W-dependent,
C142, spectrum, nonanalyticity, all-fiber or global uniqueness
conclusions are applied.

C043 full physical source/inverse mechanisms and C137 coordinate
response mechanisms retain the historical credit recorded in the
accepted facts and the supplied steering card. I did not newly read
their original manuscripts or reviews. The compactness proof is
written internally in RECONSTRUCTION.md; I claim no fresh reading
of the CHHMB paper referenced inside fact788781.

## Exact boundary regularity source

Read all428 extracted text lines, corresponding to all8 pages, of
the supplied author's downloads/mit_18156_lecture21.txt. The saved PDF
is downloads/mit_18156_lecture21.pdf under stage11r2a, explicitly
designated by TASK.md. Recomputed PDF SHA256:
2fcb509a8e55ed121b29a3b83770cb7107af980af12b6964f90ebf07e133867b.
No duplicate text extraction was run.

I also opened the [official eight-page PDF](https://ocw.mit.edu/courses/18-156-differential-analysis-spring-2004/16363414749538ad5a128830b18e6c95_da10.pdf)
through the public web tool. Its title/date and displayed boundary
theorem/proof match the supplied lecture text. Source identifier:
MIT-18.156-2004-L21, Higher Elliptic Regularity, May4,2004, boundary
theorem/proof pp.4–6, higher boundary corollary p.6. The attribution to
Jeff Viaclovsky / Yanir Rubinstein is retained from the supplied
source ledger; I did not separately reread the course index in this round.

The actual application uses the lower H1 norm, zero trace datum,
real smooth coefficients, fixed rounded chart domains and nested
cutoffs. It treats real/imaginary parts separately. The source's
notation slips in some intermediate/global displays are not copied
as stronger assertions; the exact specialization and its localization
are stated in RECONSTRUCTION §7. The local PDE and uniform charts
are checked there. No global estimate omitting the lower solution
norm is used, and no remote neck curvature bound is assumed.

The lecture's earlier difference-quotient result is explained by
reference to its previous lecture; I did not read that previous
lecture or claim independent whole-course coverage. The current
boundary proof, its coefficient transformation, recovery of normal
derivatives and its higher-order corollary were read here.

## Actions and endpoint boundary

No mathematical computation or certificate replay was needed.
Exact comparisons in the reconstruction are written rational
inequalities. Tool arithmetic was limited to document metadata,
byte equality and hashes. No bare numerical/symbolic script was run.

No fact_submit, retry, subagent, actor launch, root control edit,
fact/GM backing edit, private-memory operation, other-project/C158
access, Goal/model/account change, external message/publication or
automatic successor occurred. The official source lookup was a
read of public mathematics. Findings are recorded only through
the native internal gm_add tool with exact readback.

The round produces an independent unverified whole reconstruction
and a timestamped worker report. Correctness promotion remains the
native verifier's exclusive authority. The task's one-sided rigidity
scope is retained exactly.
