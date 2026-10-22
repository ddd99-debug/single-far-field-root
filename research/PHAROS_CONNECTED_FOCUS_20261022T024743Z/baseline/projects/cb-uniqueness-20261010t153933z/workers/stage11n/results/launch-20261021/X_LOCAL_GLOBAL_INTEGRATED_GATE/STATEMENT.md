# Local C1 exclusion of equal full far fields in an explicit controlled class

Original mathematical author: stage11r2b, round22.
Whole-gate preparation and self-audit: stage11n, round16. execution_backend: PHAROS.
Status: candidate for one complete native review; only the actual terminal receipt and fact graph determine acceptance.

This is one complete physical consumer of the local observation and global
propagation/tail arguments reproduced in PROOF.md. It is a conditional
controlled-class theorem. It does not assert the inputs for general X or CB.

## Fixed original experiment and local reference

Fix arbitrary \(k>0\) and \(d\in\mathbb S^2\) before any obstacles, and set
\[
p(x)=e^{ikd\cdot x}
\]
with coefficient exactly one. Fix a center \(o\in\mathbb R^3\), a unit axis
\(a\), a positively oriented orthonormal frame \((e_1,e_2,a)\), and a reference
radius \(R_{\rm ref}>0\). Use coordinates
\[
x=o+\varrho(\cos\phi\,e_1+\sin\phi\,e_2)+za,
\qquad\phi\in\mathbb R/(2\pi\mathbb Z).
\]
Put \(c_1^0=o+\sqrt3R_{\rm ref}a/2\),
\(c_2^0=o-\sqrt3R_{\rm ref}a/2\), and define
\[
b_j(x)=|x-c_j^0|^2-R_{\rm ref}^2,\qquad
\Gamma^0=\{\varrho=R_{\rm ref}/2,\ z=0\},\qquad
T_t=\{(\varrho-R_{\rm ref}/2)^2+z^2<t^2\}.
\]
Fix signs \(\sigma_j\in\{-1,1\}\) and
\(0<t_0<t_b<R_{\rm ref}/16\), with \(t_0\) small enough for the exact
historical C046/phase035 local statement (B) on this reference tube. Write
\[
\Omega_j^t=T_t\cap\{\sigma_jb_j>0\},\qquad
\Sigma_j^t=T_t\cap\{b_j=0\},\qquad
\mathcal O^t=\Omega_1^t\cap\Omega_2^t.
\tag{I1}
\]
These are the full tubes, bands, and one-sided regions around the entire
circle, with no restriction of the angular variable. Each meridian overlap
is connected. Fix a nonempty bounded Lipschitz open set \(W\) with
\(\overline W\subset\mathcal O^{t_0}\). All volume norms below use
\[
\|v\|_{H^1(V)}^2=\int_V(|v|^2+|\nabla v|^2)\,dx.
\]
The fixed operators are
\[
K=(kR_{\rm ref})^2,\qquad
F_K=\{m\in\mathbb Z:K=3m^2+6n^2+36n+165/4
                    \text{ for some }n\in3\mathbb N_{>0}\},
\]
\[
Z=[a\times(x-o)]\cdot\nabla_x,\qquad
P(t)=\prod_{m\in F_K}(t-im),\qquad
Q(t)=\prod_{\substack{m>0\\m\in F_K}}\frac{t^2+m^2}{m^2}.
\tag{I2}
\]
The set \(F_K\) is finite and symmetric, both polynomials are real, every
empty product is one, and \(Q(0)=1\). They do not vary with an obstacle or
field. All differential observations act in physical Euclidean coordinates
about this same \(o,a\), before any optional pullback.

## Fixed global budgets and the physical class

Fix, independently of a far-field matching assumption, numbers and points
\[
A\ge1,\quad R_{\rm env}>0,\quad r>0,\quad
b>R_{\rm env}+64r,\quad S\ge b,\quad N\in\mathbb N_0,
\quad e\in\mathbb S^2,\quad c_*\in\mathbb R^3,
\quad\overline{B_r(c_*)}\subset W.
\tag{I3}
\]
Let \(c_b=o+be\). The following is the precise class, with these inputs
fixed before the deviation threshold is chosen. For \(j=1,2\):

1. \(D_j\subset\mathbb R^3\) is a nonempty bounded open original CB
   obstacle: its material is path connected, its complete boundary
   \(\Gamma_j=\partial D_j\) is connected, compact, embedded, smooth and
   one-sided, and its own exterior \(G_j=\mathbb R^3\setminus\overline D_j\)
   is connected. Its entire material satisfies
   \(\overline D_j\subset B_{R_{\rm env}}(o)\). Handles and resonances are
   permitted. No boundary component or response is removed.

2. \(U_j=U_{D_j}[p]=p+s_j\) is the actual coefficient-one sound-soft total
   field, locally \(H^1\) up to its whole boundary, satisfying
   \((\Delta+k^2)U_j=0\) in all of \(G_j\) and \(U_j=0\) on all of
   \(\Gamma_j\). The complete scattered field is outgoing. In particular,
   with \(\ell=|x-o|\), \(s_j=O(\ell^{-1})\) and
   \((\partial_\ell-ik)s_j=o(\ell^{-1})\), uniformly in direction.
   Its full complex far field has the original FF4 convention
   \[
   s_j(t\theta)=\frac{e^{ikt}}{4\pi t}F_j(\theta;d,k)+O(t^{-2})
   \quad(t\to\infty),\qquad\theta\in\mathbb S^2.
   \tag{I4}
   \]

3. There is ONE \(C^\infty\) diffeomorphism \(\Phi\) on a neighborhood of
   \(\overline{T_{t_b}}\) onto its image, used for both complete local sides
   and both complete bands. Put
   \[
   \Omega_{j,\Phi}=\Phi(\Omega_j^{t_b}),\quad
   \Sigma_{j,\Phi}=\Phi(\Sigma_j^{t_b}),\quad
   d_1(\Phi)=t_b^{-1}\sup_{\overline{T_{t_b}}}|\Phi-I|
             +\sup_{\overline{T_{t_b}}}\|D\Phi-I\|_{\rm op}.
   \tag{I5}
   \]
   Require \(\Omega_{j,\Phi}\subset G_j\) and
   \(\Sigma_{j,\Phi}\subset\Gamma_j\), with the mapped side being the
   actual fluid side of that band. These are the entire mapped reference
   sides, including their exclusive-fluid portions. Let \(E\) be the
   unbounded component of \(G_1\cap G_2\). Require
   \[
   \Phi(\mathcal O^{t_b})\cap E\ne\varnothing.
   \tag{I6}
   \]
   The mapped overlap is a connected subset of \(G_1\cap G_2\), so (I6)
   is equivalent to \(\Phi(\mathcal O^{t_b})\subset E\). It is an actual
   geometric exposure condition, not a field identity on a hidden fluid
   component. In particular the full mapped circle belongs to
   \(\Gamma_1\cap\Gamma_2\cap\partial E\) and is transverse. Exact
   identities \(G_j\cap\Phi(T_{t_b})=\Omega_{j,\Phi}\) and
   \(\Gamma_j\cap\Phi(T_{t_b})=\Sigma_{j,\Phi}\) are a sufficient way
   of specifying the full local sides, but the stated inclusions and
   exposure are all that the proof uses. No map of either entire global
   obstacle to a reference obstacle is assumed.

4. Each actual own exterior has a chain
   \[
   c_{j,0}=c_*,\ldots,c_{j,n_j}=c_b,\qquad n_j\le N,\qquad
   |c_{j,l+1}-c_{j,l}|\le r,\quad |c_{j,l}-o|\le S,
   \]
   \[
   \operatorname{dist}(c_{j,l},\overline D_j)\ge17r.
   \tag{I7}
   \]
   Thus every radius-\(16r\) buffer has clearance at least \(r\) from all
   of its own material. A chain need not be in the other exterior. Define
   \(\mathcal C_b=\{b-32r<|x-o|<b+32r\}\). Finite open norm regions
   \(\mathcal K_j\) are specified with
   \[
   \Omega_{j,\Phi}\ \cup\ \mathcal C_b\ \cup\!
     \bigcup_{l=0}^{n_j}B_{16r}(c_{j,l})
       \ \subset\mathcal K_j\subset G_j\cap B_{S+32r}(o).
   \tag{I8}
   \]
   Both complete local sides are explicitly included. The artificial
   norm regions need no boundary regularity.

5. The independently supplied original-p forward budget is
   \[
   \sum_{j=1}^2\|U_{D_j}[p]\|_{H^1(\mathcal K_j)}\le A.
   \tag{I9}
   \]
   This is a fixed bound for BOTH complete actual fields on the stated
   class, available before assuming matching or a second zero wall. The
   theorem does not derive it from local proximity, forward uniqueness,
   or matching. Its value cannot be an unknown response renamed after
   choosing the deviation threshold. No derivative norm above \(H^1\),
   tail constant, source-image distance, or rescaled incident coefficient
   is hidden in (I9).

The pairs, chains, and norm regions may vary throughout this class with
the displayed budgets fixed. Outside the prescribed local tube, geometry
is unrestricted subject to these conditions. Global compactness, uniform
wall charts, curvature bounds, and closeness of either complete global
geometry to a fixed reference pair are not additional hypotheses.

## Known constants and the local moduli used to choose the threshold

The following definitions specify the global constants without any
unknown-field norms. Let
\[
\mathcal P_1(z,\zeta)=\frac{1-|z|^2}{|\mathbb S^3||z-\zeta|^4},\qquad
c_\alpha=\sqrt{2|\mathbb S^3|}\,2^{|\alpha|+3/2}
       \max_{\zeta\in\mathbb S^3}
       |\partial_z^{(\alpha,0)}\mathcal P_1(0,\zeta)|,
\]
\[
E_q(k,t)=\sqrt2e^{kt}\sum_{|\alpha|\le q}c_\alpha t^{-|\alpha|-3/2},
\quad H=(2e^{8kr})^{3/2},\quad V_8=|B_{8r}(0)|.
\tag{I10}
\]
Here \(z\in\mathbb R^4\), \(\zeta\in\mathbb S^3\), and \(\alpha\) is
a three-dimensional multiindex. For \(T=P,Q\), expand
\(T(Z)=\sum_{|\alpha|\le m_T}a_{T,\alpha}(x)\partial^\alpha\),
\(m_T=\deg T\), and put
\[
A_T(B)=\sum_{|\alpha|\le m_T}\max_{|x-o|\le B}|a_{T,\alpha}(x)|,
\qquad D_T=\max\{1,V_8^{1/2}A_T(S+8r)E_{m_T}(k,4r)\}.
\tag{I11}
\]
For the complete outgoing tail let
\[
\rho=b-24r,\quad r_*=b-16r,\quad
C_{\rm cau}=2(4\pi\rho^2)^{1/2}[E_1(k,4r)+1+k].
\]
For \(0\le t\le r_*^{-1}\), \(\theta\in\mathbb S^2\), and \(y\) near
\(S_\rho(o)=\{|y-o|=\rho\}\), write \(\eta=y-o\) and define
\[
g=(1-2t\theta\cdot\eta+t^2|\eta|^2)^{1/2},\qquad
\mathcal A(t,\theta,y)=\frac1{4\pi g}
 \exp\!\left(ik\frac{-2\theta\cdot\eta+t|\eta|^2}{g+1}\right).
\]
Let \(\nu_y=(y-o)/\rho\) on \(S_\rho\) and
\(Z_y=[a\times(y-o)]\cdot\nabla_y\), with the normal derivative extended
radially near the sphere. Set
\[
G_T=\max_{\substack{0\le t\le r_*^{-1}\\\theta\in\mathbb S^2}}
\left(\|T(-Z_y)\mathcal A(t,\theta,\cdot)\|_{L^2(S_\rho)}
+\|T(-Z_y)\partial_{\nu_y}\mathcal A(t,\theta,\cdot)\|_{L^2(S_\rho)}\right),
\qquad T_T=C_{\rm cau}G_T.
\tag{I12}
\]
These are finite maxima of known kernels, including \(t=0\). Finally put
\[
N_0=N+\lceil\pi b/r\rceil+2,\quad\theta_0=3^{-N_0},\quad
C_\Lambda=k+1+b^{-1},
\]
\[
C_P=\max\{1,(4\pi b^2)^{1/2}(1+C_\Lambda)E_1(k,r)HD_P\},
\]
\[
D_Q^{\rm ext}=V_8^{1/2}\left(1+\frac{T_Q}{b-8r}\right),\quad
M_Q=\max\{D_Q,D_Q^{\rm ext},1\},\quad
C_Q=\max\{1,E_0(k,r)HM_Q\},
\]
\[
N_L=N_0+\lceil(2L-b)/r\rceil+2,\qquad\theta_L=3^{-N_L}
\quad(L\ge2b).
\tag{I13}
\]
For the \(P\) branch define \(\Lambda_b^{\rm out}\) on \(S_b(o)\) by all
spherical harmonic multipliers
\[
\lambda_\ell=k\frac{h_\ell^{(1)\prime}(kb)}{h_\ell^{(1)}(kb)},
\qquad\ell=0,1,\ldots,
\]
where \(h_\ell^{(1)}\) is the outgoing spherical Hankel function. If
\(Y_{\ell m}^b\) are orthonormal for area on \(S_b\), use
\[
\|f\|_{H^s(S_b)}^2=\sum_{\ell,m}(1+\ell(\ell+1)/b^2)^s|f_{\ell m}|^2,
\quad\mathcal B_bv=\partial_rv|_{S_b}-\Lambda_b^{\rm out}(v|_{S_b}),
\quad b_P=\|\mathcal B_b(P(Z)p)\|_{H^{-1/2}(S_b)}.
\tag{I14}
\]
Here \(\partial_r\) in \(\mathcal B_b\) is the outward radial derivative
about \(o\), not differentiation of the fixed corridor radius parameter.

For the local moduli use the entire abstract local class, not only the
physical pairs. There is a cutoff \(\delta_{\rm loc}\in(0,1/4)\), depending
only on the fixed local reference and \(W\), for which every map (I5) with
\(d_1\le\delta_{\rm loc}\) contains \(\overline W\) in both mapped sides.
For \(0\le\delta\le\delta_{\rm loc}\), let \(\mathscr L_\delta\) consist
of all maps (I5) with \(d_1(\Phi)\le\delta\) and all pairs
\(u_j\in H^1(\Omega_{j,\Phi};\mathbb C)\)
that solve Euclidean Helmholtz on their entire respective sides, have zero
trace on their entire respective bands, agree on
\(\Phi(\mathcal O^{t_b})\), and satisfy
\[
\mathcal N_\Phi(u_1,u_2)
 =\sum_j\|u_j\circ\Phi\|_{H^1(\Omega_j^{t_b})}\le1.
\]
Define
\[
\omega_P(\delta)=\sup_{\mathscr L_\delta}
                  \max_j\|P(Z)u_j\|_{H^1(W)},
\]
\[
\omega_Q(\delta)=\sup_{\mathscr L_\delta}
 \min_{\beta\in\mathbb R/(\pi\mathbb Z)}
 \max_j\|\operatorname{Im}(e^{-i\beta}Q(Z)u_j)\|_{H^1(W)}.
\tag{I15}
\]
The same single spatially constant \(\beta\) is used for both fields.
The embedded local proof proves that these suprema are finite,
nondecreasing, vanish at zero, and tend to zero as \(\delta\downarrow0\).
It proves convergence by compactness over this full normalized class;
the definition alone is not the convergence argument. It includes zero
limits, arbitrary complex amplitudes, every angular mode, empty \(F_K\),
and absence of its zero mode.

## The integrated physical theorem and the order of its constants

For every fixed original experiment, local reference, and independently
supplied budgets (I3), there is \(\delta_*>0\) such that EVERY physical
pair, map, chains, and norm regions satisfying (I1)--(I9) and
\(d_1(\Phi)\le\delta_*\) obey
\[
F_1(\cdot;d,k)\ne F_2(\cdot;d,k).
\tag{I16}
\]
This means the complete complex far-field functions cannot be equal;
it does not assert inequality at each individual observation direction.
Here is a valid choice procedure, which fixes all global costs before
the local smallness requirement.

* If \(P(Z)p\ne0\), which includes all \(d\not\parallel a\) and axial
  incidence with \(0\notin F_K\), use the already fixed sphere \(S_b\),
  exponent \(\theta_0\), and positive number \(b_P\) in (I14). Set
  \[
  \varepsilon_P^*
  =A\min\left\{1,\left(\frac{b_P}{2C_PA}\right)^{1/\theta_0}\right\}>0.
  \tag{I17}
  \]
  Choose \(0<\delta_*\le\delta_{\rm loc}\) so that
  \(\sqrt{18}\,A\omega_P(\delta_*)\le\varepsilon_P^*\).

* In the remaining case \(d\parallel a\), \(0\in F_K\), first set
  \[
  L_*=\max\{2b,k^{-1},8T_QA\},\qquad
  \theta_*=3^{-N_{L_*}},\qquad
  \varepsilon_Q^*=A(4C_QA)^{-1/\theta_*}>0.
  \tag{I18}
  \]
  Only then choose \(0<\delta_*\le\delta_{\rm loc}\) so that
  \(\sqrt{18}\,A\omega_Q(\delta_*)\le\varepsilon_Q^*\).

The proven convergence in (I15) makes either choice possible, for example
by taking a sufficiently far term of \(\delta_{\rm loc}2^{-m}\),
\(m\in\mathbb N_0\). Monotonicity covers all smaller deviations. No upper
bound for \(m\), numerical value of \(\delta_*\), or power law for either
modulus is supplied. This is a **qualitative positive deviation threshold**,
uniform over the declared class, with fully specified propagation and tail
budgets. It is not a rate or an evaluated numerical certificate.

No new physical incidence, frequency, or measurement is introduced. The
independent original-p bound, actual controlled corridors, and entry of
a general X geometry into this particular full common-map neighborhood
remain inputs outside this theorem. General X, N, CB and SC uniqueness
are not concluded.
