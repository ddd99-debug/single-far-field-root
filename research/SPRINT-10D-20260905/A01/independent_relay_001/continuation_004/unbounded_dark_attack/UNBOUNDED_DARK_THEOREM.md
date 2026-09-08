# Unbounded dark resonance: radiation control and a closed-node obstruction

Contract A_INDEPENDENT_RELAY_V1_20260908. A-only bounded independent author
candidate, completed 2026-09-09. No native verification is called by this subtask.
The original unrestricted obstacle problem remains open.

## 1. Exact statement

Fix \(k>0\), \(d\in S^2\), and the incident plane
\(p(x)=e^{ikd\cdot x}\), with coefficient one. Let \(\alpha,\beta\) be the
first and second positive zeros of the spherical Bessel function \(j_1\),
and set \(r_*=\alpha/k,\ R_*=\beta/k\). On the sphere \(S_R\) remove two
open geodesic disks of physical radius \(\varepsilon\), with fixed
nonparallel center directions \(\omega_1,\omega_2\).
The two closed window disks are disjoint for sufficiently small
\(\varepsilon\). Let \(U_\varepsilon\) be the exact finite-energy
Dirichlet screen total field for this screen, with the stated incident
plane and an outgoing scattered part.

Let \(g_R\) be the exterior radial derivative on \(S_R\) of the physical
closed-sphere total field. Assume
\[
 g_i=g_{R_*}(R_*\omega_i),\qquad
 \operatorname{Im}(\overline{g_1}g_2)\ne0.                 \tag{1.1}
\]
Write \(P=\operatorname{span}(\omega_1,\omega_2)\), and fix a unit normal
\(n\) to \(P\). Use the pole-removed effective vector \(t_\varepsilon\)
defined explicitly in Section 2, and write
\(t_\varepsilon=t_{P,\varepsilon}+\tau_\varepsilon n\).
Suppose
\[
 R_\varepsilon\longrightarrow R_*,
 \qquad \frac{R_\varepsilon-R_*}{\varepsilon^3}\longrightarrow0,
 \qquad |\tau_\varepsilon|\longrightarrow\infty.           \tag{1.2}
\]

**Theorem.** There exist \(h>0\) and \(\varepsilon_0>0\), with
\(0<r_*-h<r_*+h<R_*\), such that, for every
\(0<\varepsilon<\varepsilon_0\), there is a direction
\(\theta_\varepsilon\) for which
\[
 U_\varepsilon(r\theta_\varepsilon)\ne0
 \quad(r_*-h\le r\le r_*+h).                              \tag{1.3}
\]
In particular no nonempty open domain \(\Omega\) can satisfy
\[
 B_{r_*-h}\subset\Omega,\qquad
 \overline\Omega\subset B_{r_*+h},\qquad
 U_\varepsilon=0\text{ on all of }\partial\Omega.          \tag{1.4}
\]
No regularity of \(\Omega\), detuning series, or amplitude growth rate is
assumed. For each fixed sufficiently small \(\varepsilon\), (1.3) and
(1.4) persist for sufficiently thin smooth physical thickenings of the
screen, with thickness chosen last.

The proof also gives the explicit universal upper scale
\[
 |\tau_\varepsilon|\le C\varepsilon^{-5}.                 \tag{1.5}
\]
This includes any unbounded dark amplitude lying within its radiative
resonance width; it does not assume a noncritical detuning.

## 2. Exact foundations and notation

The complete pole-removal and uniform disk proofs are in
../resonant_shape_attack/SYNCHRONOUS_POLE_THEOREM.md. The exact finite-jet
classification used below is in
../resonant_shape_attack/derivatives_extension/FINITE_JET_KERNEL_CLASSIFICATION.md.
Their relevant hypotheses and formulas are repeated here; the present
proof supplies the new unbounded-amplitude estimates and normalization.

Choose a small real interval about \(R_*\) in which no other spherical
angular degree is resonant and \(j_1'(kR)\ne0\). With physical area measure
on \(S_R\), define the real orthonormal degree-one basis
\[
 e_j^R(R\theta)=\sqrt{C_R}\,\theta_j,\qquad
 C_R=\frac3{4\pi R^2},\qquad E_Rt=\sqrt{C_R}\,t\cdot\theta.
 \tag{2.1}
\]
The outgoing exterior DtN eigenvalues are
\[
 \tau_l^{\rm ext}(R)=k\frac{h_l^{(1)\prime}(kR)}{h_l^{(1)}(kR)}.
 \tag{2.2}
\]
The regular interface operator \(A_R\) has eigenvalues
\[
 k\frac{j_l'(kR)}{j_l(kR)}-\tau_l^{\rm ext}(R)\quad(l\ne1),
 \qquad -\tau_1^{\rm ext}(R)\quad(l=1).
 \tag{2.3}
\]
It is defined at \(R=R_*\). Decompose it as
\[
 A_R=C_R^{\rm op}-iJ_R,                                  \tag{2.4}
\]
where \(C_R^{\rm op}=\operatorname{Re}A_R\) is a real self-adjoint operator
and \(J_R=\operatorname{Im}T_R^{\rm ext}\) is a real smoothing operator
with strictly positive eigenvalues
\[
 j_l^{\rm rad}(R)
 =\frac1{kR^2|h_l^{(1)}(kR)|^2}>0.                        \tag{2.5}
\]
These eigenvalues and their fixed \(R\)-derivatives decay faster than any
power of \(l\), uniformly on the chosen interval. Thus its kernel and all
derivatives are uniformly smooth there.

The closed-sphere load has the uniformly smooth convergent expansion
\[
 g_R(R\theta)=\frac{-ik}{(kR)^2}
  \sum_{l\ge0}\frac{(2l+1)i^l}{h_l^{(1)}(kR)}
                  P_l(d\cdot\theta).                    \tag{2.5a}
\]
It follows by differentiating the usual closed-sphere radial solution
and using \(j_l'h_l^{(1)}-j_lh_l^{(1)\prime}=-i/(kR)^2\).
For \(kR\) in the fixed positive compact interval, the reciprocal Hankel
coefficients decrease faster than exponentially with \(l\). This proves
all smooth bounds on \(g_R\) and its dependence on \(R\) used below.

Let \(V_{R,\varepsilon}\) be the closure in \(H^{1/2}(S_R)\) of smooth
functions supported in the two open windows, extended by zero. If
\(B_{0,R}\) is the Laplace interface operator, whose eigenvalues are
\((2l+1)/R\), write \(q_{0,R}(v)=\langle B_{0,R}v,v\rangle\).
The following estimates are uniform in the chosen \(R\)-interval:
\[
 \|v\|_2^2\le C\varepsilon q_{0,R}(v),\qquad
 \operatorname{Re}\langle A_Rv,v\rangle
 =\langle C_R^{\rm op}v,v\rangle\ge\tfrac12q_{0,R}(v).
 \tag{2.6}
\]
Both \(A_R-B_{0,R}\) and \(C_R^{\rm op}-B_{0,R}\) are uniformly bounded on
\(L^2(S_R)\). Consequently the restrictions of \(A_R\) and
\(C_R^{\rm op}\) to \(V_{R,\varepsilon}\) have variational inverses.
Denote the first inverse by \(S=S_{R,\varepsilon}\).

Define
\[
 M=E_R^*SE_R,\quad b=E_R^*Sg_R,\quad
 \sigma_R=\frac{j_1(kR)}{k j_1'(kR)}
           =(R-R_*)+O((R-R_*)^2).
 \tag{2.7}
\]
The physical screen problem is exactly equivalent, including at the pole,
to
\[
 (\sigma_R I+M)t=b,\qquad
 h=S(g_R-E_Rt),\qquad E_R^*h=\sigma_Rt.                   \tag{2.8}
\]
Here \(h\) is its window trace, zero-extended to the sphere. The exact
interior field is
\[
 U_\varepsilon(r\theta)
 =j_1(kr)\frac{E_R(\theta)t}{k j_1'(kR)}
       +P_R^{\rm reg}h(r\theta),                          \tag{2.9}
\]
where \(P_R^{\rm reg}\) is the real interior Poisson operator with degree
one omitted. Its kernel is uniformly smooth, with all derivatives, on
fixed compact balls in \(B_{R_*}\), jointly with the source variable
and \(R\).

The matrix \(\sigma_RI+M\) is invertible for every real \(R\) in the
interval and sufficiently small positive \(\varepsilon\). The precise
positivity identity is, for every complex vector \(c\),
\[
 \operatorname{Im}(c^*Mc)=
 \langle J_RSE_Rc,SE_Rc\rangle>0\quad(c\ne0).              \tag{2.10}
\]
The bracket on the right is the real positive Hermitian quadratic form.
This follows by testing the variational equation and using (2.4)-(2.5).

The rescaled principal form for either inverse in (2.6) is \(2|D|\)
on the unit disk. Let \(\Psi_0,\Psi_1,\Psi_2\) be the real supported disk
solutions
\[
 2|D|\Psi_0=1,\qquad 2|D|\Psi_j=y_j\quad(j=1,2).
 \tag{2.11}
\]
Their relevant moments, by rotations and reflection of the disk, are
\[
 \int\Psi_0=\kappa>0,\quad
 \int\Psi_j=0,\quad \int y_j\Psi_0=0,\quad
 \int y_j\Psi_m=\kappa_1\delta_{jm},\quad\kappa_1>0.
 \tag{2.12}
\]
Positivity of \(\kappa,\kappa_1\) follows by pairing each equation with its
nonzero solution. The flat limit holds for convergent polynomial loads,
not only constant loads: rescaling the uniformly coercive exact
fractional form and using the \(L^2\)-bounded remainder gives this directly.

## 3. Reflection and boundedness of the planar amplitude

Reflection in \(P\) preserves each individual window, \(A_R\), and its
inverse \(S\). Degree-one functions with axes in \(P\) are even, whereas
\(e_n^R=\sqrt{C_R}\,n\cdot\theta\) is odd. Therefore
\[
 M_{P,n}=M_{n,P}=0                                       \tag{3.1}
\]
exactly. Write \(V\) for the \(3\)-by-\(2\) real matrix with columns
\(\sqrt{C_*}\omega_i\). The uniform constant-load disk limit gives
\[
 \varepsilon^{-3}M\longrightarrow\kappa VV^T,\qquad
 \varepsilon^{-3}b\longrightarrow\kappa Vg.               \tag{3.2}
\]
The restriction of \(VV^T\) to \(P\) is positive definite. Since
\(\sigma_R/\varepsilon^3\to0\), the exact planar block equation implies
\[
 t_P\longrightarrow t_P^0\in P\otimes\mathbb C,\qquad
 V^Tt_P^0=g.                                             \tag{3.3}
\]
In particular the planar amplitude is bounded independently of the dark
amplitude. No product of the latter with an approximate off-block entry
is being dropped: the off-block entries are exactly zero.

The scalar dark equation is
\[
 \tau=\frac{b_n}{\sigma_R+M_{nn}}.                        \tag{3.4}
\]

## 4. The exact \(\varepsilon^{10}\) dark radiation coefficient

Put \(v_\varepsilon=Se_n^R\). The load has size \(O(\varepsilon)\) on
the windows, since it vanishes at both centers. Equations (2.6) give
\[
 q_{0,R}(v_\varepsilon)=O(\varepsilon^5),\qquad
 \|v_\varepsilon\|_2=O(\varepsilon^3),\qquad
 \|v_\varepsilon\|_1=O(\varepsilon^4).                    \tag{4.1}
\]
For example, the right side of its energy equation is bounded by
\(C\varepsilon^2\|v_\varepsilon\|_2\); combining this with (2.6) proves
the first two estimates, and the window area gives the third.

The function \(v_\varepsilon\) is exactly odd under reflection in \(P\).
Since each window is itself preserved by that reflection,
\[
 \int_{\text{window }i}v_\varepsilon\,dS=0\quad(i=1,2).    \tag{4.2}
\]
In physical geodesic coordinates at \(R\omega_i\), with one tangent axis
chosen as \(n\), the disk limit with the linear load gives
\[
 v_\varepsilon(\operatorname{Exp}_{R\omega_i}(\varepsilon y))
       /\varepsilon^2
 \rightharpoonup (\sqrt{C_*}/R_*)\Psi_n(y).
 \tag{4.3}
\]
Here \(\Psi_n\) is the solution corresponding to the coordinate in
direction \(n\). The weak convergence is in the supported
\(H^{1/2}\) space, and all fixed moments converge.

Pull measures to the unit sphere by testing them on \(\psi(\theta)\).
Equations (4.1)-(4.3) show
\[
 \nu_\varepsilon[\psi]
 =\varepsilon^{-5}\int_{S_R}
          v_\varepsilon(R\theta)\psi(\theta)\,dS_R
 \longrightarrow D[\psi],\qquad
 D=\frac{\kappa_1\sqrt{C_*}}{R_*^2}
          \sum_{i=1}^2 D_n\delta_{\omega_i}.              \tag{4.4}
\]
The source-position convention is
\(\langle D_n\delta_\omega,\psi\rangle=n\cdot\nabla_{S^2}\psi(\omega)\).
There are two factors \(R_*^{-1}\) in (4.4): one from the physical
gradient of \(e_n^R\), the other from that of the unit-sphere test.

The convergence here is strong enough to apply smooth kernels uniformly:
\(\nu_\varepsilon\) is uniformly bounded in the dual of \(C^1(S^2)\),
and converges to \(D\) in the dual of \(C^2(S^2)\).
Indeed subtract the center value of a test on each window using (4.2).
The remaining first-order Taylor term is bounded by
\(\varepsilon\|\psi\|_{C^1}\), which with (4.1) gives the \(C^1\)-dual
bound. The second-order remainder after division by \(\varepsilon^5\)
is \(O(\varepsilon)\|\psi\|_{C^2}\); the first moments converge by (4.3).
This argument uses no bounded total variation for \(\nu_\varepsilon\).

Write \(\mathcal J_R(\theta,\omega)=J_R(R\theta,R\omega)\) for the
physical kernel expressed in unit directions. Its uniform smoothness
and (4.4) imply
\[
 \varepsilon^{-5}(J_Rv_\varepsilon)(R\theta)
 \longrightarrow (\mathcal J_*D)(\theta)
 \quad\text{in every fixed }C^m(S^2).                    \tag{4.5}
\]
Apply the same distribution bound to the second kernel variable. The
identity (2.10) then gives the exact positive limit
\[
 \frac{\operatorname{Im}M_{nn}}{\varepsilon^{10}}
 \longrightarrow c_{10}:=\langle\mathcal J_*D,D\rangle>0.
 \tag{4.6}
\]
To check the strict inequality, in an orthonormal real harmonic basis on
the unit sphere the quadratic form is
\[
 c_{10}=\frac1{R_*^2}
    \sum_{l,m}j_l^{\rm rad}(R_*)\,|D[Y_{lm}]|^2.
 \tag{4.7}
\]
The sum converges by smoothness and every weight is positive. The
distribution \(D\) is nonzero, since its two nonzero dipoles have distinct
supports. Completeness of harmonics for distributions makes at least one
coefficient nonzero. Thus \(c_{10}>0\), rather than merely nonnegative.

The complex bilinear symmetry of \(S\) gives
\(b_n=\int v_\varepsilon g_R\,dS\). The smoothness of \(g_R\), (4.2), and
(4.1) imply \(b_n=O(\varepsilon^5)\). Since \(\sigma_R\) is real,
(3.4) and (4.6) prove
\[
 |\tau|\le\frac{|b_n|}{\operatorname{Im}M_{nn}}
          \le C\varepsilon^{-5}.                         \tag{4.8}
\]
The estimate does not require locating the intervening real pole shifts.

## 5. Uniform control of the radiative load

Decompose the trace exactly as
\[
 h=h^0-\tau v_\varepsilon,\qquad
 h^0=S(g_R-E_Rt_P).                                      \tag{5.1}
\]
The load defining \(h^0\) has uniformly bounded smooth norms by (3.3).
Thus the constant-load energy estimate gives
\(\|h^0\|_1=O(\varepsilon^3)\), and
\[
 \|J_Rh^0\|_{C^m}=O(\varepsilon^3),\qquad
 \|J_Rv_\varepsilon\|_{C^m}=O(\varepsilon^5).              \tag{5.2}
\]
All these norms are for functions pulled back to the unit sphere.
Equations (4.8) and (5.2) yield
\[
 \|J_Rh\|_{C^m}\le C_m\quad\text{for every fixed }m.        \tag{5.3}
\]
The dark part \(J_Rv_\varepsilon\) is odd in \(P\); hence it vanishes
exactly at both window centers. At these centers
\[
 (J_Rh)(R\omega_i)=(J_Rh^0)(R\omega_i)=O(\varepsilon^3).   \tag{5.4}
\]
Only this radiative dark part vanishes exactly at the centers. The later
transformed total load has center values tending to zero, with no rate
asserted or needed.

## 6. A real invertible change of the two field components

Set \(T_\varepsilon=|\tau_\varepsilon|\), so \(T_\varepsilon\to\infty\),
and choose \(\zeta_\varepsilon\in S^1\) so that
\(\zeta_\varepsilon\tau_\varepsilon=T_\varepsilon\).
Define the constant real-linear map on complex numbers
\[
 Q_\varepsilon w
 =T_\varepsilon^{-1}\operatorname{Re}(\zeta_\varepsilon w)
       +i\operatorname{Im}(\zeta_\varepsilon w).           \tag{6.1}
\]
It is invertible with positive real determinant \(T_\varepsilon^{-1}\).
Thus \(Q_\varepsilon U(x)=0\) if and only if \(U(x)=0\).
This map is only used to study the already defined physical field's
zeros. The transformed field is not asserted to have the original
incident plane or an outgoing scattered part.

Since the regular interior Poisson operator and degree-one basis are
real, applying (6.1) to (2.9) gives the exact identity
\[
 U'=Q_\varepsilon U
   =j_1(kr)A'_\varepsilon(\theta)+P_R^{\rm reg}h',
 \quad h'=Q_\varepsilon h,\quad
 A'_\varepsilon=\frac{E_Rt'}{k j_1'(kR)},\quad
 t'=Q_\varepsilon t.                                    \tag{6.2}
\]
In particular
\[
 t'=n+\frac{\operatorname{Re}(\zeta_\varepsilon t_P)}
                    {T_\varepsilon}
           +i\operatorname{Im}(\zeta_\varepsilon t_P).    \tag{6.3}
\]
Along a subsequence with \(\zeta_\varepsilon\to\zeta_0\), its limit is
\[
 t'_0=n+i b_P,\qquad b_P=\operatorname{Im}(\zeta_0t_P^0)\in P.
 \tag{6.4}
\]
The vector \(b_P\) is nonzero. Otherwise (3.3) would make
\(\operatorname{Im}(\zeta_0g_1)=\operatorname{Im}(\zeta_0g_2)=0\),
contrary to (1.1). Compactness of \(S^1\) gives a uniform positive lower
bound for \(|b_P|\). Thus the real and imaginary coefficient vectors of
every limiting degree-one field \(A'_0\) are independent.
At the centers its values are, up to the common real nonzero factor
\([k j_1'(\beta)]^{-1}\),
\[
 E_*t'_0(\omega_i)=i\operatorname{Im}(\zeta_0g_i).
 \tag{6.5}
\]
At least one center is not a zero of this field. Both need not be nonzero.

Applying the real operator \(C_R^{\rm op}\), rather than the complex
operator \(A_R\), is essential. The exact original equation is
\[
 C_R^{\rm op}h=g_R-E_Rt+iJ_Rh.
 \tag{6.6}
\]
Because \(C_R^{\rm op}\) commutes with the real-linear map \(Q_\varepsilon\),
the transformed trace is exactly the real coercive inverse applied to
\[
 F_\varepsilon=Q_\varepsilon(g_R-E_Rt+iJ_Rh),
 \qquad C_R^{\rm op}h'=F_\varepsilon
       \quad\text{on the windows}.                       \tag{6.7}
\]
Its two components, without any omitted coupling, are
\[
 \begin{aligned}
 \operatorname{Re}F_\varepsilon
 &= -e_n^R+
   T_\varepsilon^{-1}\big[
       \operatorname{Re}(\zeta_\varepsilon(g_R-E_Rt_P))
       -\operatorname{Im}(\zeta_\varepsilon J_Rh)\big],\\
 \operatorname{Im}F_\varepsilon
 &=\operatorname{Im}(\zeta_\varepsilon(g_R-E_Rt_P))
       +\operatorname{Re}(\zeta_\varepsilon J_Rh).
 \end{aligned}                                          \tag{6.8}
\]
By (3.3), (5.3), and \(T_\varepsilon\to\infty\), these loads are uniformly
bounded in every \(C^m\) norm and
\[
 \operatorname{Re}F_\varepsilon\longrightarrow-e_n^*
                 \quad\text{in every }C^m,\qquad
 F_\varepsilon(R\omega_i)\longrightarrow0.               \tag{6.9}
\]
The second statement uses (3.3), (5.4), and \(e_n^R(R\omega_i)=0\).

Their smooth precompactness can also be read directly from the formulas.
Along a further subsequence,
\(T_\varepsilon\varepsilon^5\to\ell\in[0,C]\). Then (4.5), (5.1), and
(5.2) show
\[
 \operatorname{Im}F_\varepsilon\longrightarrow
 \operatorname{Im}\big(\zeta_0(g_*-E_*t_P^0)\big)
          -\ell\,\mathcal J_*D
 \quad\text{in every fixed }C^m.                         \tag{6.10}
\]
In particular the limiting real physical gradients at BOTH centers are
\[
 \nabla_{\rm phys}\operatorname{Re}F_\varepsilon
          (R\omega_i)\longrightarrow
          -(\sqrt{C_*}/R_*)n\ne0.                        \tag{6.11}
\]

## 7. First-moment compactness and the support that survives

Fix orthonormal physical tangent frames at the two centers with one axis
equal to \(n\). Let \(c_{\varepsilon i}=F_\varepsilon(R\omega_i)\) and
let \(b_{\varepsilon i}\in\mathbb C^2\) be the two first physical
derivatives there. Define
\[
 L_\varepsilon
 =\max_{i,j}\big\{|c_{\varepsilon i}|,
                      \varepsilon|b_{\varepsilon i,j}|\big\}.
 \tag{7.1}
\]
Equations (6.9)-(6.11) imply
\[
 L_\varepsilon\to0,\qquad
 L_\varepsilon\ge c\varepsilon>0.                        \tag{7.2}
\]
On each rescaled unit disk, Taylor's theorem gives
\[
 \frac{F_\varepsilon(\operatorname{Exp}_{R\omega_i}
                          (\varepsilon y))}{L_\varepsilon}
 =C_{\varepsilon i}+B_{\varepsilon i}\cdot y+O(\varepsilon)
 \tag{7.3}
\]
in each fixed smooth norm, where
\(C_{\varepsilon i}=c_{\varepsilon i}/L_\varepsilon\) and
\(B_{\varepsilon i}=\varepsilon b_{\varepsilon i}/L_\varepsilon\).
These coefficients are bounded with maximum modulus one.
The remainder follows from the uniformly bounded higher derivatives and
the lower bound in (7.2).

Pass to a subsequence on which these coefficients converge to
\(C_i,B_i\), and \(r_\varepsilon=\varepsilon/L_\varepsilon\to r\ge0\).
The limiting polynomial pair \(C_i+B_i\cdot y\) is nonzero, and
\[
 \operatorname{Re}B_i=-r(\sqrt{C_*}/R_*)n_{\rm coord}
       \quad(i=1,2).                                    \tag{7.4}
\]
In particular, if \(r>0\), the real linear coefficient is nonzero at
both centers; if \(r=0\), all \(B_i=0\), because the unnormalized
derivatives are bounded.

Set
\[
 H_{\varepsilon i}(y)
 =\frac{h'(\operatorname{Exp}_{R\omega_i}(\varepsilon y))}
         {\varepsilon L_\varepsilon}.
 \tag{7.5}
\]
The real coercivity of \(C_R^{\rm op}\) and (7.3) give a uniform supported
\(H^{1/2}\) bound. The flat inverse limit, now applied to (6.7), yields
\[
 H_{\varepsilon i}\rightharpoonup
 H_i=C_i\Psi_0+B_{i1}\Psi_1+B_{i2}\Psi_2.                 \tag{7.6}
\]
Consequently the limiting moments are exactly
\[
 m_{i0}=\kappa C_i,\qquad
 m_{ij}=\kappa_1 B_{ij}\quad(j=1,2).                      \tag{7.7}
\]

Use the exact area density \(j_{\varepsilon i}(y)\to1\), and define
\[
 m_{\varepsilon i0}=\int H_{\varepsilon i}j_{\varepsilon i},\qquad
 m_{\varepsilon ij}=\int y_jH_{\varepsilon i}j_{\varepsilon i},
 \quad
 M_\varepsilon=\max_{i,j}
          \{|m_{\varepsilon i0}|,\varepsilon|m_{\varepsilon ij}|\}.
 \tag{7.8}
\]
Then
\[
 c'\varepsilon\le M_\varepsilon\le C.                    \tag{7.9}
\]
For the lower bound, a contrary sequence would make all limiting moments
in (7.7) zero after selection of the normalized coefficient limit.
Positivity of \(\kappa,\kappa_1\) would make all \(C_i,B_i\) zero,
contradicting their maximum-modulus normalization.

Set \(a_\varepsilon=\varepsilon^3L_\varepsilon M_\varepsilon>0\) and
define the unit-sphere distribution
\[
 \mu_\varepsilon[\psi]
 =a_\varepsilon^{-1}
       \int_{S_R}h'(R\theta)\psi(\theta)\,dS_R.             \tag{7.10}
\]
Taylor expansion of this test in physical coordinates gives
\[
 \mu_\varepsilon
 =\sum_i\frac{m_{\varepsilon i0}}{M_\varepsilon}\delta_{\omega_i}
  +\sum_{i,j}\frac{\varepsilon m_{\varepsilon ij}}{M_\varepsilon}
                D_{ij,R}\delta_{\omega_i}
  +\mathcal E_\varepsilon,\qquad
 \|\mathcal E_\varepsilon\|_{(C^2)^*}=O(\varepsilon).       \tag{7.11}
\]
Here \(D_{ij,R}\) is positive evaluation differentiation in the physical
tangent direction, acting on the unit-sphere test; it includes the factor
\(R^{-1}\). The error is bounded by
\(C\varepsilon^2/M_\varepsilon\), which is \(O(\varepsilon)\) by (7.9).
All displayed coefficients are bounded, their maximum modulus is one,
and the point and first-derivative functionals are independent at the
two distinct centers. Every sequence therefore has a subsequence
converging in \((C^2)^*\) to a nonzero distribution \(\mu\) of order at
most one, supported at those centers.

The following dichotomy is stronger than mere nonvanishing:

* If \(\varepsilon/M_\varepsilon\to0\), every dipole coefficient in
  (7.11) tends to zero. The limit is a nonzero purely atomic distribution.
* Otherwise pass to a subsequence with
  \(\varepsilon/M_\varepsilon\to s>0\). Then
  \(M_\varepsilon=O(\varepsilon)\), so all \(C_i=0\) by (7.7).
  The nonzero normalized polynomial pair is therefore linear. This
  forces \(r>0\), because \(r=0\) makes all \(B_i\) zero.
  Equations (7.4), (7.7), and (7.11) show that the limiting real dipole
  coefficient at EACH center has the nonzero component
  \[
    -s\kappa_1 r(\sqrt{C_*}/R_*)n_{\rm coord}.             \tag{7.12}
  \]
  When expressed in unit tangent derivatives a further common
  \(R_*^{-1}\) appears; nonvanishing is unchanged.

Unknown residual center loads are retained throughout this dichotomy.
In particular they may dominate the moments even when they tend to zero.
They do not have to vanish to order \(\varepsilon\), or to any prescribed
order.

## 8. The exact phase obstruction after the transformation

By the uniform distribution bound (7.11), the regular Poisson kernels give,
along every subsequence selected above,
\[
 W_\varepsilon=P_R^{\rm reg}h'/a_\varepsilon
       \longrightarrow W_0
 \quad\text{in every fixed interior }C^m\text{ norm}.     \tag{8.1}
\]
At the first zero sphere,
\[
 W_0(r_*\theta)=R_*^{-2}T\mu(\theta),\qquad
 T_l=\frac{j_l(\alpha)}{j_l(\beta)}\ (l\ne1),\quad T_1=0.  \tag{8.2}
\]
The adjacent multiplier ratios tend to
\(\rho=\alpha/\beta\) and \(\rho^{-1}\), with \(0<\rho<1\).

We use the exact finite-point classification in the following precise
form. If \(Y=a\cdot\theta+i b\cdot\theta\), with real independent \(a,b\),
then a finite-point distribution satisfies
\(\operatorname{Im}(\overline Y\,T\mu)=0\) only if it is supported at the
two zeros of \(Y\), and there is a real polynomial in \(\Delta_{S^2}\)
of the phase-matched dipole at each such zero. Among distributions of
order at most one, the only possibilities are real multiples of those
dipoles; no atomic term is permitted.

Apply this result with \(Y=A'_0\), whose real and imaginary coefficient
vectors are independent by Section 6. In the first case of the dichotomy,
the source is nonzero and purely atomic, so it cannot be in this kernel,
irrespective of its support relative to the zeros. In the second case,
both centers carry a nonzero real dipole. At least one center is not a
zero of \(A'_0\), by (6.5), so this case also cannot be in the kernel.
Thus every possible limiting pair satisfies
\[
 \operatorname{Im}\big(\overline{A'_0(\theta)}
                            W_0(r_*\theta)\big)
 \not\equiv0.                                           \tag{8.3}
\]
This is why using only an off-zero theorem at both centers would have
left a gap. One center may be a polar zero after the real transformation,
but the support dichotomy excludes the polar exception.

All quantities used to select limits lie in compact bounded coefficient
sets: the phases \(\zeta_\varepsilon\), the planar amplitudes, the
radiative amplitudes \(T_\varepsilon\varepsilon^5\), and the two finite
moment normalizations. The smooth kernels and (7.11) give uniform
derivative bounds for the phase residual near \(r_*\). A compactness
contradiction using (8.3) therefore yields a number \(\gamma>0\) with
\[
 \sup_{\theta\in S^2}
   \left|\operatorname{Im}\big(\overline{A'_\varepsilon(\theta)}
                       W_\varepsilon(r_*\theta)\big)\right|
       \ge 2\gamma
 \quad\text{for all sufficiently small }\varepsilon.     \tag{8.4}
\]
Otherwise a sequence with supremum tending to zero would have one of
the limiting pairs just excluded.

Choose \(\theta_\varepsilon\) realizing at least \(2\gamma\) in (8.4).
A uniform bound for the radial derivative of the residual supplies
one \(h>0\), independent of \(\varepsilon\), for which
\[
 \left|\operatorname{Im}\big(\overline{A'_\varepsilon(\theta_\varepsilon)}
                   W_\varepsilon(r\theta_\varepsilon)\big)\right|
       \ge\gamma\quad(r_*-h\le r\le r_*+h).              \tag{8.5}
\]
Shrink \(h\) to stay inside the interval \((0,R_*)\).

The exact identity (6.2), with real \(j_1(kr)\), gives
\[
 a_\varepsilon^{-1}
 \operatorname{Im}\big(\overline{A'_\varepsilon(\theta)}
                      U'(r\theta)\big)
 =\operatorname{Im}\big(\overline{A'_\varepsilon(\theta)}
                      W_\varepsilon(r\theta)\big).       \tag{8.6}
\]
Thus \(U'\), and hence the physical \(U\), is nonzero on the entire
selected radial segment. This proves (1.3). The first exit of that ray
from any domain satisfying (1.4) would be a boundary point on this
segment, contradicting its zero Dirichlet value.

For each fixed \(\varepsilon\), uniform convergence on this compact
segment under sufficiently thin smooth screen thickening preserves its
positive minimum of \(|U_\varepsilon|\). The standard fixed-screen
thickening result is applied only after fixing \(\varepsilon\); no
uniform thickness rate is used. This proves the final assertion.

## 9. Audit conclusions and remaining original scope

The dark imaginary matrix scale is \(\varepsilon^{10}\), because its
outgoing trace begins as an \(\varepsilon^5\) dipole distribution. Oddness
at each individual window, rather than a total-variation estimate at
that scale, is required to justify the smooth quadratic-kernel limit.
Strict positivity of every outgoing DtN harmonic weight makes the
limiting coefficient positive.

The transformed equation must use the real coercive operator
\(C_R^{\rm op}\). Applying the transformation directly through the complex
operator \(A_R\) would be false. Formula (6.8) keeps the radiation terms
exactly and shows their uniform boundedness. The transformed center
loads tend to zero but are not set equal to zero.

The first-moment limit need not be a dipole at every center in every
subsequence. If small residual center constants dominate, it is purely
atomic. If dipoles survive, the transformed real derivative forces them
to survive at both centers. These are the two alternatives needed for
the exact finite-jet theorem.

The underlying total field throughout remains the exact screen solution
with the original fixed coefficient-one plane. The real component change
only preserves and analyzes its zeros. It is not itself a scattering
normalization and is not used to claim new physical data.

This completes a scoped exclusion of annular domains under (1.2).
Together with the separate bounded-amplitude theorem it addresses both
amplitude alternatives in the specified dark scaling, but no result for
arbitrary moving outer walls or arbitrary original obstacle pairs follows
without additional geometry and analytic arguments. No original equal-data
pair is constructed or ruled out in full here.

Status: complete author candidate. No fresh verifier, numerical
experiment, installation, recursive team, B action, or publication was
performed in this subtask.
