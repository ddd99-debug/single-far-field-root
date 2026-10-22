# Proof of the complete physical connection candidate

Status: AUTHOR_UNVERIFIED. All new steps below are internal parts of this
single candidate. No new fact has been submitted or accepted. Symbols and
the complete claimed conclusion are in STATEMENT.md.

## 1. Fixed physical normalization and exact historical input

Rotation and \(y=kx\) reduce construction and estimates to \(k=1,d=e_3\).
The incident field is \(e^{iy_3}\) with coefficient one. Rotation about the
axis leaves this wave unchanged. At the end the inverse rotation and
scaling restore the already prescribed \(k,d\); they do not choose a new
incidence. All conormals in this proof point out of material.

The historical source is

`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_045/phase034/`

at commit `5afeef3da02a27edf671e3b35f90083fd504ec03`, native_phase_034/S.md
and P.md. The exact original root review is run
`20260917T161254Z_4af9914d032e`, correct with no critical errors or gaps.
This is an explicitly reused historical premise, not a native fact_id.
The old complete field and its infinite inverse are not re-certified here.

Here is exactly what is used from that source. For the two-ball obstacle
\(\mathcal D_0(c)\), the actual original-plane outgoing conormal
\(\alpha_0(c,\mu)\) is holomorphic on the indicated bidisk of radius
\(\eta=.005\) and is bounded there by 2675. In particular it is continuous
on \(Q\) with the displayed latitude derivatives. Put

\[
\mathcal F_0=(\Re\alpha_0,\Im\alpha_0).
\]

The matrix \(A_0\) has columns equal to the following exact stored centers,
with real and imaginary rows:

\[
\begin{split}
v_c={}&0.6065658893952276299187345544598721695279938434071686759764282295408745570658731011990779810428171690\\
&+i\,0.3733439365005587883097387540828443294857748794294916440130035419494296117878921791566700069090255754,\\
v_\mu={}&-1.865845391528504447001518573830341423713296806619348623324681691489419437363084663564462461688395354\\
&-i\,2.025373925010257555655387752668023910274641091773939737750151851158805991663396118097703021455022394.
\end{split}                                                     \tag{1}
\]

The source establishes that \(A_0\) is invertible,
\(\|A_0^{-1}\|_\infty<7.316\), and

\[
\sup_Q\|A_0^{-1}\mathcal F_0(c,\mu)-(c-C,\mu-M)\|_\infty\leq T<\delta,
                                                               \tag{2}
\]

where the exact stored bound is

\[
T=1.941667339552684973513907662940328669583118381139594822527460826121332791883819225690421454478839999\,10^{-14}.
\]

Its complete first- and second-latitude-derivative balls, obtained using
the bivariate Cauchy bound, apply at **every point of \(Q\)**, not merely
at the numerically located center. They imply the convenient strict bounds

\[
|\alpha_{0,\mu}|>1.8,\qquad |\alpha_{0,\mu\mu}|<16,
\qquad \Im(\alpha_{0,\mu\mu}/\alpha_{0,\mu})>3.8785
\quad\hbox{on }Q.                                           \tag{3}
\]

For auditability, the first ball is centered at \(v_\mu\) with complex
L1 radius

`0.0001283693544921445662057424689688399353269200144239638751279277604762590132508254280427655417144089354`.

The second is centered at

`4.393082940010093088140132193802418916378773222149069563810466800062549023230638047990634597894954529`

minus \(i\) times

`11.28929782774315593008627603568084362125891630136202945508157978652614925973122447698384368452702136`,

with radius

`0.1369273114551604681400191563623323624916976352873873722789483131338098936880299591844734884769134118`.

Thus the first modulus exceeds the magnitude of its real center minus its
radius, which is greater than 1.8; the second modulus is bounded by its
center's L1 norm plus radius, which is less than 16. The original quotient
ball's lower imaginary endpoint is

`3.878501393555914474738575012907353790346587161406410927127999682346985114981493369851144791786814264`.

The original root review explicitly checks the exact endpoint comparison,
including the last displayed subtraction's rounding. The relaxed bound
3.8785 in (3) leaves that last-place issue immaterial. No stored center
matrix is identified with the actual new root's Jacobian.

## 2. Explicit smooth connection and all CB geometry

The even function \(\kappa\) in the statement is nonnegative, smooth,
supported in \([-1,1]\), has mass one and mean zero. Its convolution
definition of \(f\) gives

\[
f\in C^\infty(\mathbb R),\quad 0\leq f'\leq1,
\quad f(t)=1\ (t\leq0),\quad f(t)=t\ (t\geq2),
\quad f(t)\geq\max\{1,t\}.                                 \tag{4}
\]

For example \(f'(t)=\int_{s<t-1}\kappa(s)\,ds\), and

\[
f''(t)=\kappa(t-1).
\]

These formulas also prove smooth matching at both transition endpoints.
The last inequality in (4) follows from convexity of

\[
s\longmapsto\max\{t-s,1\}
\]

and its mean-zero averaging; alternatively average its two lower bounds
1 and \(t-s\). Monotonicity and \(f(2)=2\) imply \(f(t)\leq2\) for

\[
t\leq2.                                                     \tag{5}
\]

For every finite \(\varepsilon>0\), \(0<h<1/100\). The profile

\[
g_{h,c}>0\quad\hbox{on }(-c-a,c+a)
\]

is smooth jointly in \(c,z\). Near \(z=0\), \(q_c<0\), so it is the
constant \(h^2\); this removes the apparent \(|z|\) cusp. Near

\[
|z|=c
\]

one has \(q_c>2h^2\), so both pieces are exactly the same spherical
polynomial. Away from zero and the pieces' interface each expression is
smooth. Near the extreme endpoints it is exactly the original sphere
profile \(a^2-(|z|-c)^2\).

If a reference ball has a nonempty cross section at height \(z\), its
radius squared is \(q_c(z)>0\); the two balls have disjoint axial intervals.
By (4) every such cross section is contained in the new one. The material
contains both balls. In the whole middle gap \(|z|\leq c-a\), its cross
section is exactly the disk of radius \(h\). Every interior cross section
is a disk with positive radius, so each point connects radially to the
axis, and the entire open axis interval connects these paths. This proves
material path connectivity. The material is nonempty and bounded.

For \(-c-a<z<c+a\), its wall is

\[
(z,\phi)\longmapsto
\bigl(\sqrt{g_{h,c}(z)}\cos\phi,
      \sqrt{g_{h,c}(z)}\sin\phi,z\bigr).                     \tag{6}
\]

The radius is positive, so (6) is a smooth embedded cylinder. The only
additional wall points are its two extreme poles; neighborhoods of these
are exactly spherical caps, so the cylinder closes smoothly at both poles.
There is no further boundary component: the defining disk inequalities
give its full boundary. This full wall is compact and connected. At every
nonpolar wall point the defining function

\[
\rho^2-g_{h,c}(z)
\]

has nonzero radial gradient. Its negative and positive signs are precisely
material and fluid. Spherical defining functions give the same one-sided
property at the poles. Thus all of the wall is one-sided and \(C^\infty\)
embedded at each positive width. Its topology is that of a sphere.

The full exterior is path connected as well. At a height inside the axial
interval, an exterior point has \(\rho>\sqrt{g_{h,c}(z)}\), and increasing
\(\rho\) keeps it exterior. It can reach the cylinder \(\rho=4\), since

\[
g_{h,c}(z)\leq a^2=9.
\]

At heights outside the interval, every point except a possible boundary
pole is already in an unobstructed horizontal plane. It too can reach
\(\rho=4\). That cylinder connects vertically and azimuthally and is wholly
exterior. All exterior points therefore connect to it and to infinity.
This proves every CB requirement. The whole material lies in \(B_{12}\),
uniformly in \(h,c\): \(|z|<11\), \(\rho\leq3\) suffice.

## 3. Capacity of the entire closed defect and the fixed band

Let

\[
K_{h,c}=\overline{\mathcal D_\varepsilon(c)\triangle\mathcal D_0(c)}.
\]

The two materials differ only where \(|z|\leq c\) and \(q_c(z)<2h^2\).
On this region (5) gives \(g_{h,c}\leq2h^2\). Hence the **whole closed**
defect satisfies

\[
K_{h,c}\subset\{\rho\leq\sqrt2h,\ |z|\leq c\}
           \subset\{\rho\leq\sqrt2h,\ |z|<8\}.              \tag{7}
\]

The same bound includes every smoothed junction and every affected cap.
No positive-area old wall outside this cylinder is changed.

Choose a fixed smooth \(0\leq\psi\leq1\) with \(\psi=1\) on \([-9,9]\)
and support in \((-10,10)\). Put \(\ell_h=\log(1/(2h))\) and

\[
v_h(\rho)=
\begin{cases}
1,&0\leq\rho\leq2h,\\
\log(1/\rho)/\ell_h,&2h<\rho<1,\\
0,&\rho\geq1.
\end{cases}
\qquad \zeta_h(y)=\psi(z)v_h(\rho).
                                                               \tag{8}
\]

This compactly supported \(H^1\) function equals one on a neighborhood of
every \(K_{h,c}\). Cylindrical integration gives

\[
2\pi\int_0^\infty |v_h'|^2\rho\,d\rho=\frac{2\pi}{\ell_h},
\quad
\int_0^\infty v_h^2\rho\,d\rho
\leq2h^2+\frac{1}{4\ell_h^2}.                              \tag{9}
\]

The latter uses \(\int_0^1\rho\log^2(1/\rho)\,d\rho=1/4\), obtained by
two integrations by parts after \(\rho=e^{-t}\). Consequently

\[
\|\zeta_h\|_{H^1(\mathbb R^3)}^2
\leq C\bigl(\ell_h^{-1}+\ell_h^{-2}+h^2\bigr)\longrightarrow0,   \tag{10}
\]

with \(C\) independent of \(c\). Convolution with a positive smooth kernel
of radius smaller than half the distance from (7) to the edge of the
constant-one region makes the test \(C_c^\infty\), leaves it identically
one near \(K_{h,c}\), and does not increase its gradient L2 norm. This
provides actual tests in the definition

\[
\operatorname{cap}_N(K)=
\inf\{\|\nabla\zeta\|_2^2:
             \zeta\in C_c^\infty(\mathbb R^3),\ \zeta\geq1
             \text{ near }K\}.
\]

Thus the capacity of (7), and hence of the complete defect, tends to zero
uniformly. It is capacity of the closed defect, not its volume, that is
used below. The unsmoothed tests (8) already suffice for the Sobolev
recovery argument.

For the untouched band take

\[
J^+=(M-\eta,M+\eta),\quad \sigma=1/10,
\quad
\mathcal C_c=\{-ce_3+r\omega:
                |r-a|<\sigma,\ \omega\cdot e_3\in J^+\}.    \tag{11}
\]

Its closure after any slight angular shrinking has

\[
\rho\geq (a-\sigma)\sqrt{1-(M+\eta)^2}>1.4.
\]

The other ball is absent there, since its center is at distance at least
\(2(C-\delta)-(a+\sigma)>12\). By (7), the entire collar in (11) is
separated from the closed defect by more than (1.3). Within it the new
and reference material assignments are exactly \(r<a\), their wall is

\[
r=a,
\]

and their fluid side is \(r>a\). The closed band \(\mu\in J\) has a positive
angular buffer inside \(J^+\). All constants are uniform in \(h,c\).

## 4. Full outgoing form and the changing-reference compactness proof

Work in \(H=H^1(B_{16};\mathbb C)\). For any of our smooth admissible
obstacles \(A\), including the disconnected two-ball references, set

\[
V_A=\{v\in H:v=0\text{ a.e. in }A\}.
\]

These are exactly the material-zero extensions of exterior H1 functions
with zero trace on the complete inner wall. The outer trace is free.
With \(\gamma\) the trace on \(S_{16}\) and \(T\) the exact outgoing
Dirichlet-to-Neumann operator there, define

\[
\begin{split}
a(v,w)&=\int_{B_{16}}(\nabla v\cdot\nabla\overline w-v\overline w)
                         -\langle T\gamma v,\gamma w\rangle,\\
f_p(w)&=\langle\partial_r p-T\gamma p,\gamma w\rangle,
\qquad p(y)=e^{iy_3}.
\end{split}                                                    \tag{12}
\]

The independent complete construction in fact 788781237016f43a,
proof §1.2 (and fact f0504a2b98a31670, Part F), supplies these form facts:
all spherical-harmonic multipliers of \(T\) are retained;
\(a=b+K\), with \(b\) bounded coercive and \(K\) compact on \(H\); and
the restriction of \(a\) to \(V_A\) is invertible for every fixed smooth
admissible \(A\) with connected full exterior. For example use

\[
b(v,w)=\int(\nabla v\cdot\nabla\overline w+v\overline w)
                     -\langle T_{0,16}\gamma v,\gamma w\rangle,
\]

where \(T_{0,16}\) has multipliers \(-(\ell+1)/16\). The difference from
the true multipliers is \(O((\ell+1)^{-1})\), so the boundary difference
is compact in the trace spaces, as is the volume mass term. The imaginary
outgoing flux and connected-exterior unique continuation give zero
kernel; Fredholm index zero gives the inverse. No interior eigenvalue
condition is involved. Integration by parts on the actual exterior gives

\[
a(u_A,w)=f_p(w)\quad(w\in V_A).                             \tag{13}
\]

The boundary relation in (13) identifies \(u_A-p\) with an outgoing
scattered field. It is the complete actual original-plane response,
not a chosen source or density.

We reproduce and adapt the relevant §1 argument instead of invoking
the W-dependent conclusion of 788781237016f43a. Take arbitrary sequences

\[
h_n\downarrow0,\quad c_n\in I.
\]

After passing to a subsequence \(c_n\to c_\infty\in I\). Choose smooth
cutoffs \(\chi_\pm\) equal to one on \(B_4(\pm c_\infty e_3)\), supported
in \(B_5(\pm c_\infty e_3)\). Their supports are disjoint and lie in

\[
B_{14}.
\]

For \(t_n=c_n-c_\infty\) define

\[
\Phi_n(y)=y+t_n(\chi_+(y)-\chi_-(y))e_3.                   \tag{14}
\]

For all sufficiently large \(n\), the derivative of its perturbation of
identity has norm below (1/2). The map is a global diffeomorphism: its
lower Lipschitz bound gives injectivity, and the contraction equation

\[
y=x-t_n(\chi_+(y)-\chi_-(y))e_3
\]

gives a preimage for every \(x\); the nonsingular derivative and smooth
inverse theorem give a smooth inverse. It is identity outside \(B_{14}\),
maps each whole reference ball by the appropriate translation, and

\[
\Phi_n(\mathcal D_0(c_\infty))=\mathcal D_0(c_n),
\qquad \|\Phi_n-\mathrm{id}\|_{C^1}\to0.                    \tag{15}
\]

Put

\[
A_n=\Phi_n^{-1}(\mathcal D_{\varepsilon_n}(c_n)),
\qquad A_* =\mathcal D_0(c_\infty).
\]

Their closed defect is exactly \(\Phi_n^{-1}K_{h_n,c_n}\). Pulling back
the tests (8) gives cutoffs \(\zeta_{h_n}\circ\Phi_n\) which equal one
near that defect and tend to zero in H1 by the uniformly bounded
Jacobian and inverse derivative. In particular the pulled defect has
capacity tending to zero. No comparison between the closed differences
of two translated pairs of balls is made.

Here are the two subspace limits needed. If \(z_n\in V_{A_n}\) and

\[
z_n\rightharpoonup z\quad\text{in }H,
\]

then \(z\in V_{A_*}\). Indeed \(A_n\supset A_*\) for this construction,
so weak L2 convergence already preserves zero on \(A_*\). Alternatively
the capacity-to-volume and L6 estimate of §1 gives the same conclusion
without nesting. For strong recovery, smooth functions on the closed
outer ball vanishing near \(\overline{A_*}\) are dense in \(V_{A_*}\).
The fixed smooth two-sphere reference justifies this density: use the
one-dimensional zero-trace Hardy estimate in its fixed normal collars,
cut away a shrinking collar, and mollify. The product-rule error from
cutting away the collar is bounded by the integral of

\[
|v|^2/\operatorname{dist}(y,\partial A_*)^2
\]

over that collar and tends to zero. For such a fixed smooth \(v\), the
functions

\[
v_n=(1-\zeta_{h_n}\circ\Phi_n)v
\]

belong to \(V_{A_n}\), since they vanish in \(A_*\) and near every added
point. Bounded derivatives of \(v\) and (10) give \(v_n\to v\) in \(H\).
A diagonal choice provides recovery for every \(v\in V_{A_*}\).
Thus these spaces Mosco-converge, with both conditions explicitly paid.

Let \(J_n=\det D\Phi_n>0\) and

\[
G_n=J_nD\Phi_n^{-1}D\Phi_n^{-T}.
\]

Here the inverse signs on the matrices mean matrix inverses evaluated
at the same point, not composition with the inverse map. Changing
variables in the whole variational problem gives

\[
\begin{split}
a_n(v,w)&=\int_{B_{16}}
 (G_n\nabla v\cdot\nabla\overline w-J_nv\overline w)
 -\langle T\gamma v,\gamma w\rangle,\\
a_n(v_n^{\rm phys},w)&=f_p(w)\quad(w\in V_{A_n}),\qquad
v_n^{\rm phys}=u_{\varepsilon_n,c_n}\circ\Phi_n .
\end{split}                                                    \tag{16}
\]

The outer map is identically identity on an open collar of \(S_{16}\),
so the load and outgoing operator in (16) are exactly those in (12).
Finite-dimensional determinant and inverse estimates give

\[
\|a_n-a\|_{H\times H}\leq C\|\Phi_n-\mathrm{id}\|_{C^1}\to0. \tag{17}
\]

The fixed-form compactness argument survives this norm-small change.
For completeness, suppose the inverse norms of the restrictions in
(16) were unbounded. Each restriction is invertible by its physical
pullback. There would be \(z_n\in V_{A_n}\) with \(\|z_n\|_H=1\) and
restricted residual norms tending to zero. Pass to a weak limit \(z\).
The weak condition puts it in \(V_{A_*}\); testing against strong recovery
sequences and using (17) gives \(a(z,w)=0\) for every \(w\in V_{A_*}\).
The fixed two-ball exterior inverse implies \(z=0\). The residual tested
against \(z_n\), and (17), give \(a(z_n,z_n)\to0\). Compactness of \(K\)
then gives \(b(z_n,z_n)\to0\), contradicting coercivity. The inverse norms
are consequently bounded along this sequence.

Thus \(v_n^{\rm phys}\) is bounded. The same recovery test identifies each
weak limit with \(u_*:=u_{0,c_\infty}\). Set \(e_n=v_n^{\rm phys}-u_*\).
Since \(a(v_n^{\rm phys},v_n^{\rm phys})=f_p(v_n^{\rm phys})+o(1)\),
sesquilinearity and weak convergence give

\[
\begin{split}
a(e_n,e_n)
={}&a(v_n^{\rm phys},v_n^{\rm phys})
   -a(v_n^{\rm phys},u_*)-a(u_*,v_n^{\rm phys})+a(u_*,u_*)
\longrightarrow{}& f_p(u_*)-a(u_*,u_*)=0.
\end{split}
\]

Compactness of \(K\) and coercivity of \(b\) give strong convergence

\[
u_{\varepsilon_n,c_n}\circ\Phi_n\to u_*\quad\text{in }H.      \tag{18}
\]

Meanwhile \(u_{0,c_n}\circ\Phi_n\) solves exactly the form \(a_n\) with
the same load on the **fixed** space \(V_{A_*}\). The inverse of \(a\)
there and (17), by a Neumann perturbation, give

\[
u_{0,c_n}\circ\Phi_n\to u_*\quad\text{in }H.                \tag{19}
\]

Composition by \(\Phi_n^{-1}\) has uniformly bounded H1 norm, by change
of variables and the chain rule. Subtracting (19) from (18) proves

\[
\|u_{\varepsilon_n,c_n}-u_{0,c_n}\|_H\to0.                  \tag{20}
\]

If the supremum over \(I\) did not tend to zero, a sequence violating it
would have a convergent \(c_n\) subsequence and contradict (20). This is
the required uniform response result. The argument also gives a uniform
inverse bound for all sufficiently small widths and \(c\in I\), by the
same contradiction. It never differentiates a width limit.

## 5. Complete source and full complex far field

For each smooth obstacle, distributional integration by parts gives

\[
\Sigma_A=(\Delta+1)u_A
        =(\partial_{\nu_A}U_A)\,\delta_{\partial A},         \tag{21}
\]

where \(\nu_A\) points out of material. Indeed, on the fluid side the
outward normal of the fluid domain at its inner boundary is \(-\nu_A\);
the term \(U_A\partial_n\varphi\) vanishes and

\[
-\partial_nU_A\,\varphi=\partial_{\nu_A}U_A\,\varphi.
\]

All of the new boundary, including its neck and smoothed junctions, is in
(21). For tests in \(H^1_0(B_{16})\),

\[
\|\Sigma_{\varepsilon,c}-\Sigma_{0,c}\|_{H^{-1}(B_{16})}
\leq\|u_{\varepsilon,c}-u_{0,c}\|_{H^1(B_{16})}.             \tag{22}
\]

This proves full source stability; it is not a separate estimate obtained
by discarding the neck reaction.

Let \(\Phi_1(y)=e^{i|y|}/(4\pi|y|)\), so

\[
(\Delta+1)\Phi_1=-\delta_0.
\]

The complete source is compactly supported in \(B_{12}\), and

\[
u_A=p-\Phi_1*\Sigma_A.                                    \tag{23}
\]

To check (23), its difference from \(u_A\) solves homogeneous Helmholtz
globally and is outgoing outside a ball. The outgoing uniqueness argument
on successively enclosing spheres makes this globally regular outgoing
solution zero. Equivalently one can apply Green's representation with the
actual zero Dirichlet trace. Its far-field expansion therefore gives

\[
F_A(\theta)=-\langle\Sigma_A,\chi(y)e^{-i\theta\cdot y}\rangle, \tag{24}
\]

where \(\chi\in C_c^\infty(B_{16})\) equals one near \(\overline{B_{12}}\).
For every fixed number of angular derivatives the tests on the right have
uniformly bounded H1 norms, since their supports are fixed. Equation (22)
proves convergence in every fixed \(C^m(\mathbb S^2)\) norm. This keeps
the full FF4 data and its original normalization.

## 6. Real parameter continuity at each positive width

Fix \(h>0\) and \(c_0\in I\). Choose a smooth odd function \(s(z)\), with
\(|s(z)|\leq1\), that equals \(\operatorname{sign}(z)\) for \(|z|\geq3\).
Choose also a smooth spatial
cutoff \(\chi=1\) on \(B_{12}\), supported in \(B_{14}\). For small real

\[
t=c-c_0
\]

set

\[
\Psi_t(y)=y+t\chi(y)s(y_3)e_3.                            \tag{25}
\]

It is a global smooth diffeomorphism with \(C^1\) distance \(O(|t|)\) from
identity, by the same contraction argument as for (14). On the whole
material the cutoff equals one. For \(|z|\geq3\), the height changes to

\[
z'=z+t\operatorname{sign}(z),
\quad |z'|-(c_0+t)=|z|-c_0.
\]

Every profile piece in (S1) is therefore carried to the corresponding
piece at \(c_0+t\). For \(|z|<3\), both the old and new heights lie strictly
inside the constant-radius middle cylinder, since \(c-a>4.8\). The
increasing height map sends this middle interval onto itself with its
translated endpoints, and its radius remains \(h\). At the outer axial
endpoints it supplies exactly the translations of the caps. This proves

\[
\Psi_t(\mathcal D_\varepsilon(c_0))=
                    \mathcal D_\varepsilon(c_0+t).          \tag{26}
\]

On the fixed inner-zero space for the body at \(c_0\), the pulled form
is a perturbation of size \(O(|t|)\) in operator norm, with the very
same \(f_p\). Its Neumann inverse yields

\[
u_{\varepsilon,c_0+t}\circ\Psi_t\to u_{\varepsilon,c_0}
               \quad\text{in }H^1(B_{16}).                  \tag{27}
\]

This is exactly the mechanism of fact f0504a2b98a31670, Part F; no
topology change occurs at fixed positive \(h\). Near the upstream band
(11), \(z<-3\) and \(\chi=1\), so \(\Psi_t\) is precisely the translation

\[
y\longmapsto y-te_3.
\]

The latitude coordinate and the material normal are preserved there.
The local estimates proved next applied to (27) give continuity in \(c\)
with values in \(C^2(J)\). Smoothness in latitude then gives the needed
joint continuity on \(I\times J\). No differentiability assertion in \(c\)
is used in the degree argument.

## 7. Actual local boundary estimates on the full band

The regularity input is the homogeneous Dirichlet boundary estimate for
uniformly elliptic operators on fixed smooth domains. A precise source
read here is Jeff Viaclovsky's MIT 18.156 Lecture 21, notes by Yanir
Rubinstein, May 4, 2004, “Higher Elliptic Regularity,” pp.4–6, theorem and
higher-order corollary; source identifier `MIT-18.156-2004-L21`,
[primary PDF](https://ocw.mit.edu/courses/18-156-differential-analysis-spring-2004/16363414749538ad5a128830b18e6c95_da10.pdf).

The needed specialization states: on a bounded smooth domain \(\Omega\),
if \(w\in H^1_0(\Omega)\) solves a uniformly elliptic second-order equation

\[
Lw=f\in H^{m-2}(\Omega),
\]

with smooth real coefficients up to the wall, then \(w\in H^m(\Omega)\)
and

\[
\|w\|_{H^m(\Omega)}\leq C_m
  (\|w\|_{H^1(\Omega)}+\|f\|_{H^{m-2}(\Omega)}),\quad m\geq2. \tag{28}
\]

The boundary must have the corresponding finite smoothness; here it is

\[
C^\infty.
\]

The estimate includes the lower norm, so it assumes no invertibility or
sign restriction on the zero-order coefficient. Complex fields are handled
by applying the real estimate to their two real components. The source
proof flattens the boundary, obtains all tangential second derivatives by
difference quotients preserving zero trace, recovers the remaining normal
derivative from ellipticity and the equation, and iterates. Its coefficient
and chart constants are fixed in this application. We use its local
consequence, with the localization argument specified below.

Set \(w_{h,c}=U_{\varepsilon,c}-U_{0,c}\) on the fluid part of (11). This
is the difference of the actual solutions. It satisfies

\[
(\Delta+1)w_{h,c}=0,
\qquad w_{h,c}|_{r=a}=0.                                  \tag{29}
\]

Choose a smaller radial collar and the closed band \(J\). Cover it by
finitely many fixed smooth boundary charts for the sphere. All domains
for varying \(c\) are their translations by \(-ce_3\). In each chart choose
nested smooth cutoffs supported away from its artificial outer and side
boundaries. One can round those artificial boundaries outside the support
to obtain a smooth bounded domain whose wall agrees with the sphere
where the cutoff meets \(r=a\). Then \(\chi w_{h,c}\) has zero trace on
the whole boundary of that local domain and solves

\[
(\Delta+1)(\chi w_{h,c})
     =2\nabla\chi\cdot\nabla w_{h,c}+(\Delta\chi)w_{h,c}.   \tag{30}
\]

For \(m=2\), the right side is L2 by the global H1 control. Estimate (28)
gives H2 on a smaller chart. If \(H^{m-1}\) has been obtained on one
chart, use the next cutoff whose support is inside that chart; (30) then
belongs to \(H^{m-2}\), giving \(H^m\) on a smaller one. Starting from
the fixed larger collar and choosing finitely many nested cutoffs proves,
for each finite \(m\),

\[
\|w_{h,c}\|_{H^m(\mathcal C'_c\cap\{r>a\})}
       \leq C_m\|u_{\varepsilon,c}-u_{0,c}\|_{H^1(B_{16})}.  \tag{31}
\]

Here \(\mathcal C'_c\) contains the entire closed target band and a
positive one-sided radial collar; all \(C_m\) are independent of \(h,c\).
Translation leaves the Laplacian unchanged. The neck lies outside every
chart by (7)–(11). Its curvature cannot affect these constants.

For \(m=5\), Sobolev extension and embedding on these fixed smooth
three-dimensional local domains give \(H^5\hookrightarrow C^3\) up to
the wall (indeed \(C^{3,\beta}\) for any \(0<\beta<1/2\)). The three
operations

\[
w\longmapsto\partial_\mu^j\partial_rw|_{r=a},\quad j=0,1,2,
\]

are bounded combinations of spatial derivatives through order three in
these coordinates. Their coefficients are uniformly bounded, since the
band stays away from the poles. Thus (20), (31) give exactly

\[
E_j(h):=\sup_{c\in I,\,\mu\in J}
 |\partial_\mu^j\alpha_\varepsilon(c,\mu)
             -\partial_\mu^j\alpha_0(c,\mu)|\to0,
\quad j=0,1,2.                                             \tag{32}
\]

The same localized estimate applied to the translated difference in
(27) proves the continuity used in §6. Applied to each individual field
with arbitrary \(m\), it gives one-sided \(C^\infty\) regularity at the
unchanged band. No claim of a global analytic new boundary enters.

## 8. The actual critical circle from the old strict degree slack

The domain and original plane are axisymmetric. Rotating the actual field
around the axis gives a solution with exactly the same complete boundary
data, radiation, and incident plane; exterior uniqueness makes it the
same solution. Define

\[
\mathcal F_h(c,\mu)=(\Re\alpha_\varepsilon(c,\mu),
                     \Im\alpha_\varepsilon(c,\mu)).
\]

By §6 it is continuous on \(Q\). By (32), choose \(h\) small enough that

\[
7.316 E_0(h)<(\delta-T)/2,
\qquad E_1(h)<10^{-3},\qquad E_2(h)<10^{-3}.                \tag{33}
\]

Then (2) gives

\[
\sup_Q\|A_0^{-1}\mathcal F_h(c,\mu)-(c-C,\mu-M)\|_\infty
       <T+(\delta-T)/2<\delta.                            \tag{34}
\]

At every boundary point of the square at least one displacement coordinate
has absolute value \(\delta\). Therefore the straight homotopy from the
identity displacement to \(A_0^{-1}\mathcal F_h\) never vanishes on the
boundary. Its Brouwer degree at zero is one. There is an interior root

\[
\alpha_\varepsilon(c_\varepsilon,\mu_\varepsilon)=0.
\]

This is a zero of the complete actual scattering response. A root is
obtained for every sufficiently small positive \(h\), hence for every
sufficiently small positive \(\varepsilon\). The entire spherical trace
of the actual field on the retained band is zero, so its tangential
derivatives vanish. Its material normal derivative vanishes at the root.
Axisymmetry supplies the entire positive-radius circle, with full spatial
gradient zero.

To preserve the phase-curvature inequality, write \(A=\alpha_{0,\mu}\),

\[
B=\alpha_{0,\mu\mu},\quad A_h=\alpha_{\varepsilon,\mu},
\quad B_h=\alpha_{\varepsilon,\mu\mu}.
\]

On all of \(Q\), (3) and (33) imply

\[
|A_h|>1.799,
\quad
\left|\frac{B_h}{A_h}-\frac BA\right|
\leq\frac{10^{-3}}{1.799}
 +\frac{16\,10^{-3}}{1.8\cdot1.799}<0.006.                 \tag{35}
\]

Consequently

\[
\Im(B_h/A_h)>3.8785-0.006=3.8725>3.87.                    \tag{36}
\]

This applies in particular at every root furnished by (34). No separation
derivative of the perturbed response is required or asserted.

If the scattered far field of the connected body vanished, outgoing
uniqueness would make its scattered field zero on the connected exterior.
Then \(U=p\), contradicting the exact zero trace of a nowhere-vanishing
plane on the nonempty complete boundary. Its far field is therefore
nonzero.

## 9. Smooth one-sided rigidity at the new circle

Fix one positive width satisfying (33) and one of the roots just obtained.
Suppress its labels. All the following constants may depend on this
fixed width and root. In the actual fluid collar put

\[
n=r-a\geq0,\qquad
V(n,\mu)=\int_0^1\partial_nU(tn,\mu)\,dt.
\]

By zero trace \(U=nV\) for \(n\geq0\), and \(V\) is \(C^\infty\) up to
the one-sided wall by §7. It has \(V(0,\mu)=\alpha(\mu)\).
Axisymmetry and the actual homogeneous equation give

\[
U_{rr}+\frac2rU_r+\frac1{r^2}L_\mu U+U=0,
\qquad L_\mu=(1-\mu^2)\partial_\mu^2-2\mu\partial_\mu.
                                                               \tag{37}
\]

Taking one-sided limits of (37) and its radial derivative is legitimate
for this smooth actual field. At \(r=a\) they give

\[
U_{rr}=-2\alpha/a,\qquad
U_{rrr}=(6/a^2-1)\alpha-L_\mu\alpha/a^2.
\]

Since \(U=nV\), at the root \(\mu=\mu_\varepsilon\) these imply

\[
V_n(0,\mu_\varepsilon)=0,\quad
\frac12V_{nn}(0,\mu_\varepsilon)
=-\frac{(1-\mu_\varepsilon^2)\alpha_{\mu\mu}
                    -2\mu_\varepsilon\alpha_\mu}{6a^2}.   \tag{38}
\]

Let \(A=\alpha_\mu(\mu_\varepsilon)\ne0\), and

\[
R(n,\mu)=\Re(V(n,\mu)/A).
\]

At the root \(R_\mu=1\) and \(R_n=0\). The one-sided implicit argument
can be made without any analytic continuation: shrink the rectangle so
that \(R_\mu>1/2\). At \(n=0\), two sufficiently close latitude endpoints
on opposite sides of the root have opposite signs of \(R\), and by
continuity retain them for all small \(n\geq0\). Strict monotonicity and
the intermediate value theorem supply one and only one

\[
\mu=\phi(n)
\]

with \(R(n,\phi(n))=0\), containing every zero of \(R\) in this rectangle.
Implicit differentiation for \(n>0\), with its continuous one-sided
limits, shows \(\phi\) is smooth up to zero,

\[
\phi(0)=\mu_\varepsilon,\quad \phi'(0)=0,
\quad \phi(n)-\mu_\varepsilon=O(n^2).
\]

Taylor's formula on the one-sided rectangle and (38) now give

\[
\Im\frac{V(n,\phi(n))}{A}
=-\frac{1-\mu_\varepsilon^2}{6a^2}
     \Im\frac{\alpha_{\mu\mu}}{\alpha_\mu}\,n^2+o(n^2)
\quad(n\downarrow0).                                      \tag{39}
\]

In detail the latitude displacement contributes

\[
(V_\mu/A)(0,\mu_\varepsilon)(\phi(n)-\mu_\varepsilon)
=\phi(n)-\mu_\varepsilon,
\]

which is real; the mixed term is \(O(n^3)\), and the pure radial linear
term vanishes. The real contribution \(-2\mu_\varepsilon\) in (38)
also disappears on taking imaginary parts. Equation (36) and

\[
|\mu_\varepsilon|<1
\]

make the quadratic coefficient strictly negative. Thus (39) is nonzero
for every sufficiently small \(n>0\). A zero of \(V\) would first have to
lie on the implicit curve and then contradict (39). Since \(U=nV\), the
actual field has no off-wall zero in a sufficiently small fluid collar.
At \(n=0\) the whole wall remains zero. The same rectangle in \(n,\mu\)
works at every azimuth, and therefore surrounds the full circle.

This proof uses a convergent Taylor remainder of the actual smooth field,
not a formal finite jet or the old two-ball multipole collar. It asserts
exactly the one-sided rigidity in the statement. The material-zero
extension is zero throughout the material and is not the function to
which a two-sided rigidity claim could apply. No analytic extension of
the new field or uniform two-sided collar is claimed.

Finally undo the rotation and scaling. The plane becomes the original
coefficient-one \(e^{ikd\cdot x}\); \(q^{\rm phys}=k\alpha\), so the
latitude derivative ratio is unchanged. H1 and capacity convergence are
preserved with constants depending on the fixed \(k\); capacity scales by

\[
\operatorname{cap}_N(k^{-1}K)=k^{-1}\operatorname{cap}_N(K).
\]

The circle becomes (S5), and the physical FF4 equals \(k^{-1}\) times the
dimensionless far field. All conclusions retain the complete same-plane
scattering solution. This completes the author candidate within the
permitted one-sided local-rigidity alternative.
