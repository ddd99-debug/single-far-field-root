# Transverse original-source zeros and one complete-wall descent step

stage11b, continuation round18. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. This is one complete author candidate, not a fact.
No fact_submit is authorized or performed.**

## 1. Physical setting and the full residual objective

Fix \(k>0\) and \(d\in S^2\) before choosing any geometry, and retain
the coefficient-one incident plane \(p(x)=e^{ikd\cdot x}\).
A legal CB material \(D\) is nonempty, bounded and connected, with a
complete connected compact embedded one-sided \(C^\infty\) boundary
\(\Gamma\), and connected own exterior
\(G=\mathbb R^3\setminus\overline D\).
Its actual total field \(U=p+s_D\) solves
\((\Delta+k^2)U=0\) on all of \(G\), vanishes on all of \(\Gamma\),
and has outgoing scattered field. FF4 means
\(s_D(r\omega)=e^{ikr}F_D(\omega)/(4\pi r)+O(r^{-2})\).
Let \(n\) point out of \(D\) and put \(g=\partial_n U|_\Gamma\).

Let \(\Sigma=\partial E\) be another complete smooth legal CB boundary,
with \(\overline D\Subset E\), normal \(N\) out of \(E\), and
\(\Omega=E\setminus\overline D\). Put
\[
 T=U|_\Sigma,\qquad r=\partial_NU|_\Sigma,\qquad M=\int_\Sigma|T|^2 .
\]
This is an observation wall for \(U\); adding \(E\) as a scatterer
is not part of the definition.
For a material normal graph \(f\) supported in a fixed open patch
\(P\subset\Gamma\) and an observation normal graph \(\sigma\), define
\[
 K(f,\sigma)=\frac12\int_\Sigma
    |U_{D_f}(x+\sigma(x)N(x))|^2\,dS_x.                 \tag{1}
\]
The reference area is fixed, and the physical incident plane is fixed.
Every variation is of the complete actual outgoing problem.

Let \(\Lambda_\Gamma\) and \(\Lambda_\Sigma\) denote the complete outgoing
exterior Dirichlet-to-Neumann maps, with normals pointing out of the
respective bounded materials. Define the actual residual adjoint by
\[
 (\Delta+k^2)v=-\overline T\,\delta_\Sigma\quad\hbox{in }G,
 \qquad v|_\Gamma=0,\qquad v\hbox{ outgoing},\qquad q=\partial_n v .
                                                               \tag{2}
\]
It is continuous at \(\Sigma\) and
\([\partial_Nv]_{\rm out-in}=-\overline T\).
Set
\[
 {\cal E}_\Sigma(T)=
    \operatorname{Re}\int_\Sigma T\Lambda_\Sigma\overline T .     \tag{3}
\]
All these objects belong to the same actual \(D,U,\Sigma\).

## 2. Exact transverse-zero consumer

Suppose \(M>0\), \({\cal E}_\Sigma(T)\ne0\), and there is \(x_*\in P\)
such that
\[
 g(x_*)=0,\qquad
 \det_{\mathbb R}D_\Gamma(\operatorname{Re}g,\operatorname{Im}g)(x_*)\ne0.
                                                               \tag{4}
\]
Then \((0,0)\) is not a local minimum of (1) under the permitted real
smooth controls. More precisely, one of the following occurs:

1. A real material control supported in \(P\), or a real control on
   the complete observation wall, has \(K'(0)<0\).
2. Both exact first-stationarity equations
   \(\operatorname{Re}(gq)=0\) on \(P\) and
   \(\operatorname{Re}(\overline T r)=0\) on all of \(\Sigma\) hold.
   There is then a fixed real \(\rho\in C_c^\infty(P)\) with the
   actual material-only second variation \(K''(\rho,0)<0\).

In either case there is a genuine finite, arbitrarily small positive
graph parameter with \(0<K(f,\sigma)<K(0,0)\). Both complete materials
remain legal, strictly nested and distinct. The step size is chosen
after its fixed smooth direction and the fixed positive-\(h\) body.
No uniform frequency, aperture or iteration efficiency is asserted.

The local reason is exact. At (4), the equation
\(\operatorname{Re}(gq)=0\) forces
\[
                  q=i b\,\overline g
\]
with a smooth real \(b\) THROUGH the zero. Nonnegativity of the full
actual Hessian implies, on the punctured coordinate disk,
\[
 db=\lambda\,d\arg g,\qquad\lambda\ge0 .
                                                               \tag{5}
\]
Here \(d\arg g=\operatorname{Im}(dg/g)\) is a single-valued one-form;
no global real phase is chosen. Circles in the actual \(g\)-coordinates
force \(b\) to be constant on a neighborhood. Continuing
\(v-i b\overline U\) through the entire connected \(\Omega\), and then
using the full jump in (2), forces \({\cal E}_\Sigma(T)=0\), a
contradiction. Continuation is not made through the layer at \(\Sigma\).

## 3. Realization by a specified passive positive-channel body

The following construction is internal to this same author candidate.
It is the scalar, one-port specialization of the n29 geometry, with
its full source proof supplied in P.md and its unaccepted source
material reproduced in the packet. No n27/n29 assertion is adopted as
a verified predecessor.

Put \(R=\pi/k\) and \(L=(\pi+1)/k\). Let \(V\) be the actual unit-plane
total field of the filled ball \(B_L\), and \(g_0=\partial_rV|_{S_L}\).
Choose a point \(y\in S_L\) satisfying
\[
 B=g_0(y)\ne0,\qquad a=d_{S_L}\arg g_0(y)\ne0 .           \tag{6}
\]
Such a point exists by accepted fact **2c98210dc59fde04**, part 1.
A deterministic choice is the first point in a fixed dense countable
stereographic enumeration satisfying these two strict conditions.
Set \(\xi=y/L\).

Let \(P_y\) be the complete outgoing exterior Poisson kernel of \(B_L\),
normalized by physical surface area, and write \(P_y^\infty\) for its
ordinary far field, with outgoing term \(e^{ikr}P_y^\infty/r\).
Set
\[
 J=\int_{S^2}|P_y^\infty|^2>0,\quad
 a_\varepsilon=-\frac1{2\pi\varepsilon^3},\quad
 z_\varepsilon=\frac{B}{a_\varepsilon-ikJ},\quad
 W_\varepsilon=V+z_\varepsilon P_y .                    \tag{7}
\]
First fix one sufficiently small positive physical length
\(\varepsilon\). It remains fixed while the channel width tends to zero.
This is a passive coefficient, not an arbitrary complex amplitude.

In dimensionless coordinates \(z=kx\), drill one radial circular channel
of radius \(h\) along \(\xi\) through \(\pi<|z|<\pi+1\).
The complete smooth material is
\[
 \widehat D_h=\{m_{h^2/100}(G_{\rm in},G_{\rm out},G_{\rm tube})>0\},
\]
where
\[
 G_{\rm in}=(|z|^2-\pi^2)/(2\pi),\quad
 G_{\rm out}=((\pi+1)^2-|z|^2)/(2(\pi+1)),
\]
\[
 G_{\rm tube}=(|z|^2-(z\cdot\xi)^2-h^2)/(2h)
                      +2(\pi+1)[1-\zeta(z\cdot\xi)] .
                                                               \tag{8}
\]
Here \(\zeta\) is a fixed smooth increasing cutoff equal to zero below
\(\pi/4\) and to one above \(\pi/2\). The function \(m_\delta\) is the
minimum convolved with three copies of a fixed even smooth probability
density supported in \((-\delta,\delta)\).
This completely specifies the rounding, including both junctions.

Apply the real ambient radial map
\[
 T_s(r\omega)=(r+R\chi(r)s)\omega                         \tag{9}
\]
with \(\chi=1\) near \(R\), supported away from zero and in
\(r<R+1/(2k)\). The unique small real \(s=s_h\) is chosen by the
exact scalar equation
\[
 \operatorname{Re}Z_h(s_h)=t_h^2 A_\varepsilon,\qquad
 t_h=h^3e^{-\mu/h},\qquad A_\varepsilon=m^2a_\varepsilon. \tag{10}
\]
The scalar \(Z_h\) is the full outgoing cavity Schur form after
removing the single normalized ground state
\(\phi(r)=\sin(kr)/(r\sqrt{2\pi R})\); its definition, complete
complement, exact load and radiation identities are in P §4.
Here \(\mu\) is the square root of the first Dirichlet eigenvalue on the
unit disk, \(A_{\rm in}>0\) is the full entrance-cell coefficient defined
in P §4, \(q_*=\phi'(R)<0\), and
\[
                       m=-2\mu A_{\rm in}^2q_*/k^3>0 .   \tag{11}
\]
Thus the actual column, load, Gram and coefficient are linked:
\[
 H=mP_y,\quad b=mB,\quad G=m^2J,\quad
 c=(A_\varepsilon-ikG)^{-1}b,\quad mc=z_\varepsilon .
                                                               \tag{12}
\]
For each fixed \(\varepsilon\), (10) has a unique small root
\(s_h=O(h^3)\) for all sufficiently small positive \(h\).
The actual material is \(D_{h,\varepsilon}=T_{s_h}(k^{-1}\widehat D_h)\).
It has connected material, connected smooth genus-zero boundary and
connected own fluid; its cavity is connected to infinity by a strictly
positive channel. All complete sources and all complementary modes
are retained.

Choose an orthonormal tangent frame at \(y\) with
\(e_1=a^\sharp/|a|\) and \(e_2\perp e_1\).
For all sufficiently small fixed \(\varepsilon>0\), the conormal of
\(W_\varepsilon\) on \(S_L\setminus\{y\}\) has two transverse zeros
\[
 x_{\varepsilon,\pm}
       =\exp_y\{\varepsilon(\pm e_2+o(1))\}.             \tag{13}
\]
In the oriented geodesic coordinates \((e_1,e_2)\), their real
Jacobian determinants are respectively
\[
 \frac{|B|^2}{\varepsilon}
           \bigl(\mp3|a|+o(1)\bigr).                   \tag{14}
\]
For that fixed \(\varepsilon\), the actual source
\(g_h=\partial_nU_{D_{h,\varepsilon}}[p]\) converges with every fixed
tangential derivative on compact subsets of \(S_L\setminus\{y\}\)
to this limiting conormal. In particular it has two actual transverse
zeros near (13) for all sufficiently small positive \(h\).
Their neighborhoods can be chosen at least \(\varepsilon/4\) from
the entire mouth and its rounding. No zero of a freely chosen source
or of a finite angular truncation is used.

## 4. A complete non-spherical observation-wall application

Fix one of these finite-positive-\(h\) bodies and one zero patch.
For any enclosing legal \(\Sigma\) with \(M>0\) and
\({\cal E}_\Sigma(T)\ne0\), §2 gives a genuine strict descent of the
whole objective (1), with the inner construction parameter \(s_h\)
held fixed. During a new outer-patch deformation its full Schur value,
load and radiation Gram follow the actual changed geometry; they are
not frozen or retuned.

This application is nonempty even with a non-spherical observation
wall. Choose a sphere \(S_{\mathcal R}\) so large that
\(|s_D|\le1/2\) there. Then \(M_0>0\), and the complete spherical
outgoing map gives
\({\cal E}_{S_{\mathcal R}}(T_0)\le-M_0/\mathcal R<0\).
For
\[
 \Sigma_\delta=\{(\mathcal R+\delta[(d\cdot\omega)^2-1/3])\omega:
                      \omega\in S^2\}
                                                               \tag{15}
\]
all sufficiently small nonzero real \(\delta\) preserve strict
enclosure and satisfy
\({\cal E}_{\Sigma_\delta}(T_\delta)<-M_0/(2\mathcal R)\).
P §8 proves this by continuity of the full outgoing map and the
actual trace, after the spherical sign has been evaluated.
It does not assert that sign for an arbitrary non-spherical surface.

The result is one original-plane source-zero realization and one-step
full-residual descent mechanism. It supplies no complete second zero
wall, equal-FF4 obstacle pair, convergent iteration, uniform inverse,
or contradiction to any accepted whole-fiber uniqueness theorem.
