# One-sided local observations and their single-field physical consumer

Worker stage11b, round10. execution_backend: PHAROS.
**AUTHOR_UNVERIFIED. No fact_submit is authorized or made.**

The new assertion is the first-field normalization in (OS-P)--(OS-Q).
The physical conclusion below uses that assertion and the separate-field
propagation/tail argument inside accepted fact **ab6f20c968358530**.
It is not obtained by applying that fact's two-field theorem with a
renamed bound. Original local/global module attribution: stage11r2b;
original integrated native gate: stage11n. Historical C046 S(A) and its
finite-boundary-order proof have the precise scope recorded in SOURCE_SCOPE.

## 1. Fixed local data, without any change of observation set

Fix \(k>0\), \(R_{\rm ref}>0\), \(o\in\mathbb R^3\), a unit vector \(a\),
and a positively oriented orthonormal frame \((e_1,e_2,a)\). Write
\[
x=o+\varrho(\cos\phi\,e_1+\sin\phi\,e_2)+za,
\qquad\phi\in\mathbb R/(2\pi\mathbb Z).
\]
Set \(c_1^0=o+\sqrt3R_{\rm ref}a/2\),
\(c_2^0=o-\sqrt3R_{\rm ref}a/2\), and
\[
b_j(x)=|x-c_j^0|^2-R_{\rm ref}^2,
\quad \Gamma^0=\{\varrho=R_{\rm ref}/2,z=0\},
\quad T_t=\{(\varrho-R_{\rm ref}/2)^2+z^2<t^2\}.
\]
Keep the original fixed \(0<t_0<t_b<R_{\rm ref}/16\), with \(t_0\)
small enough for C046's local reference, and either fixed choice of
each sign \(\sigma_1,\sigma_2\in\{-1,1\}\). Define
\[
\Omega_j^t=T_t\cap\{\sigma_jb_j>0\},\qquad
\Sigma_j^t=T_t\cap\{b_j=0\},\qquad
\mathcal O^t=\Omega_1^t\cap\Omega_2^t.
\tag{1}
\]
These are full-circle tubes, whole spherical bands, and whole own sides.
Their meridian sides and overlap are connected. Fix the original
nonempty bounded Lipschitz open set \(W\), with
\(\overline W\subset\mathcal O^{t_0}\). Throughout,
\[
\|v\|_{H^1(V)}^2=\int_V(|v|^2+|\nabla v|^2)\,dx.
\]
Put
\[
K=(kR_{\rm ref})^2,\qquad
F_K=\{m\in\mathbb Z:K=3m^2+6n^2+36n+165/4
                         \text{ for some }n\in3\mathbb N_{>0}\},
\]
\[
Z=[a\times(x-o)]\cdot\nabla_x,\qquad
P(t)=\prod_{m\in F_K}(t-im),\qquad
Q(t)=\prod_{\substack{m>0\\m\in F_K}}\frac{t^2+m^2}{m^2}.
\tag{2}
\]
The finite symmetric set \(F_K\), real polynomials \(P,Q\), and operator
\(Z\) are fixed. Empty products equal one and \(Q(0)=1\). Every
observation below acts in physical Euclidean coordinates, before any
optional pullback.

A permitted map \(\Phi\) is a smooth diffeomorphism on a neighborhood
of \(\overline{T_{t_b}}\) onto its image. One and the same map moves both
whole sides and bands. Define
\[
d_1(\Phi)=t_b^{-1}\sup_{\overline{T_{t_b}}}|\Phi-I|
                   +\sup_{\overline{T_{t_b}}}\|D\Phi-I\|_{\rm op},
\quad \Omega_{j,\Phi}=\Phi(\Omega_j^{t_b}),
\quad \Sigma_{j,\Phi}=\Phi(\Sigma_j^{t_b}).
\tag{3}
\]
No uniform second or higher derivative bound is imposed.

Let \(u_j\in H^1(\Omega_{j,\Phi};\mathbb C)\), \(j=1,2\), solve
Euclidean \((\Delta+k^2)u_j=0\) weakly on their whole own sides,
have zero trace on their whole own bands, and satisfy
\[
u_1=u_2\quad\hbox{on }\Phi(\mathcal O^{t_b})
                 =\Omega_{1,\Phi}\cap\Omega_{2,\Phi}.
\tag{4}
\]
There is no incident-wave or outgoing hypothesis for this local class.
Its sole controlled size is
\[
N_1=\|u_1\circ\Phi\|_{H^1(\Omega_1^{t_b})}.
\tag{5}
\]
The second field exists in its entire own \(H^1\) side, but its norm
is not bounded by any parameter of the assertion.

## 2. Local proposition

There exist \(0<\delta_{\rm loc}<1/4\) and finite nondecreasing functions
\(\eta_P,\eta_Q:[0,\delta_{\rm loc}]\to[0,\infty)\), depending only
on the fixed local data above, with
\[
\eta_P(0)=\eta_Q(0)=0,\qquad
\eta_P(\delta),\eta_Q(\delta)\longrightarrow0
                       \quad(\delta\downarrow0),
\tag{6}
\]
such that every pair (3)--(5) with \(d_1(\Phi)\le\delta\le\delta_{\rm loc}\)
has \(\overline W\) inside its physical overlap and obeys
\[
\max_{j=1,2}\|P(Z)u_j\|_{H^1(W)}\le\eta_P(\delta)N_1,
\tag{OS-P}
\]
\[
\min_{\beta\in\mathbb R/(\pi\mathbb Z)}
\max_{j=1,2}\|\operatorname{Im}(e^{-i\beta}Q(Z)u_j)\|_{H^1(W)}
                                  \le\eta_Q(\delta)N_1.
\tag{OS-Q}
\]
The phase is one spatial constant, common to both observations; the
minimum is attained. Both observations agree on \(W\) by (4). All
angular modes, empty \(F_K\), absence of zero mode, arbitrary complex
amplitudes, \(N_1=0\), and zero limiting fields are included. No rate,
computable threshold, or uniform bound for the second whole-side norm
is asserted.

Equivalently, the moduli can be chosen as the two error suprema over
the entire class (3)--(5) with \(d_1\le\delta\) and \(N_1\le1\).
Their convergence is proved by one-side compactness and the fixed
interior observation estimates, not inferred from this definition.

## 3. Physical class with the original geometry and one forward budget

Fix \(d\in\mathbb S^2\) and the coefficient-one plane
\(p(x)=e^{ikd\cdot x}\), before choosing any obstacles. In addition to
the fixed local data choose, independently of any far-field matching,
\[
A_1\ge1,\quad R_{\rm env}>0,\quad r>0,\quad
b>R_{\rm env}+64r,\quad S\ge b,\quad N\in\mathbb N_0,
\quad e\in\mathbb S^2,\quad c_*\in\mathbb R^3,
\quad\overline{B_r(c_*)}\subset W.
\tag{7}
\]
Put \(c_b=o+be\). For \(j=1,2\) retain all of the following assumptions.

* \(D_j\subset\mathbb R^3\) is a nonempty bounded open original CB
  obstacle: its material is path connected, its complete boundary
  \(\Gamma_j=\partial D_j\) is connected, compact, embedded, smooth and
  one-sided, and \(G_j=\mathbb R^3\setminus\overline D_j\) is connected.
  All material satisfies \(\overline D_j\subset B_{R_{\rm env}}(o)\).
* \(U_j=U_{D_j}[p]=p+s_j\) is its actual sound-soft field, locally \(H^1\)
  up to its whole boundary, solving Helmholtz in \(G_j\) and zero on all
  of \(\Gamma_j\). The complete \(s_j\) is outgoing: for \(\ell=|x-o|\),
  \(s_j=O(\ell^{-1})\) and \((\partial_\ell-ik)s_j=o(\ell^{-1})\),
  uniformly in direction. Its original complete complex FF4 is
  \[
  s_j(t\theta)=\frac{e^{ikt}}{4\pi t}F_j(\theta;d,k)+O(t^{-2}),
  \qquad\theta\in\mathbb S^2.
  \tag{8}
  \]
* The common map (3) satisfies \(\Omega_{j,\Phi}\subset G_j\) and
  \(\Sigma_{j,\Phi}\subset\Gamma_j\), with the mapped side the actual
  fluid side. If \(E\) is the unbounded component of \(G_1\cap G_2\),
  impose the original exposure condition
  \[
  \Phi(\mathcal O^{t_b})\cap E\ne\varnothing.
  \tag{9}
  \]
  The connected overlap is consequently entirely in \(E\). Both full
  local sides, including their exclusive-fluid parts, are retained.
* The actual own-fluid chains and finite open norm regions satisfy
  \[
  c_{j,0}=c_*,\ldots,c_{j,n_j}=c_b,\qquad n_j\le N,
  \quad |c_{j,l+1}-c_{j,l}|\le r,\quad |c_{j,l}-o|\le S,
  \quad\operatorname{dist}(c_{j,l},\overline D_j)\ge17r,
  \tag{10}
  \]
  and, with \(\mathcal C_b=\{b-32r<|x-o|<b+32r\}\),
  \[
  \Omega_{j,\Phi}\ \cup\ \mathcal C_b\ \cup\!
       \bigcup_{l=0}^{n_j}B_{16r}(c_{j,l})
  \ \subset\mathcal K_j\subset G_j\cap B_{S+32r}(o).
  \tag{11}
  \]
  No boundary regularity is required of \(\mathcal K_j\).

The sole uniform forward norm hypothesis, replacing the sum of both
norms in ab6f20c968358530, is
\[
\|U_{D_1}[p]\|_{H^1(\mathcal K_1)}\le A_1.
\tag{12}
\]
It must be independently supplied for the declared original-unit-plane
class before assuming matching or a second zero wall. No uniform bound
on \(U_2\) on \(\mathcal K_2\), any larger second side, or any second core
is imposed. The full second geometry and chain assumptions are retained
to leave the original geometric envelope unchanged; only the first
chain and first norm are used in the consumer.

Outside the local tube the geometries may vary subject to the displayed
conditions. Handles and resonances, all original material, all walls,
all fluid components and complete responses remain. No global reference
proximity or compactness hypothesis is added.

## 4. Exact global constants inherited from the accepted module

The following are the constants in ab6f20c968358530, (I10)--(I14),
with no field norm inside their definitions. For \(z\in\mathbb R^4\),
\(\zeta\in\mathbb S^3\), and a three-dimensional multiindex \(\alpha\), put
\[
\mathcal P_1(z,\zeta)=\frac{1-|z|^2}{|\mathbb S^3||z-\zeta|^4},
\quad c_\alpha=\sqrt{2|\mathbb S^3|}\,2^{|\alpha|+3/2}
 \max_{\zeta\in\mathbb S^3}|\partial_z^{(\alpha,0)}\mathcal P_1(0,\zeta)|,
\]
\[
E_q(k,t)=\sqrt2e^{kt}\sum_{|\alpha|\le q}c_\alpha t^{-|\alpha|-3/2},
\qquad H=(2e^{8kr})^{3/2},\qquad V_8=|B_{8r}(0)|.
\tag{13}
\]
For \(T=P,Q\), write
\(T(Z)=\sum_{|\alpha|\le m_T}a_{T,\alpha}(x)\partial^\alpha\),
\(m_T=\deg T\), and define
\[
A_T(B)=\sum_{|\alpha|\le m_T}\max_{|x-o|\le B}|a_{T,\alpha}(x)|,
\quad D_T=\max\{1,V_8^{1/2}A_T(S+8r)E_{m_T}(k,4r)\}.
\tag{14}
\]
For the source sphere set
\[
\rho=b-24r,\quad r_*=b-16r,\qquad
C_{\rm cau}=2(4\pi\rho^2)^{1/2}[E_1(k,4r)+1+k].
\]
Here \(\rho\) is a sphere radius, distinct from the cylindrical
coordinate \(\varrho\). For \(0\le t\le r_*^{-1}\),
\(\theta\in\mathbb S^2\), and \(y\) near \(S_\rho(o)\), put
\[
\xi=y-o,\quad g=(1-2t\theta\cdot\xi+t^2|\xi|^2)^{1/2},\qquad
\mathcal A(t,\theta,y)=\frac1{4\pi g}
 \exp\left(ik\frac{-2\theta\cdot\xi+t|\xi|^2}{g+1}\right).
\]
Let \(\nu_y=(y-o)/\rho\) on the source sphere, extend the normal
derivative radially near it, and set \(Z_y=[a\times(y-o)]\cdot\nabla_y\).
Define
\[
G_T=\max_{\substack{0\le t\le r_*^{-1}\\\theta\in\mathbb S^2}}
 \left(\|T(-Z_y)\mathcal A(t,\theta,\cdot)\|_{L^2(S_\rho)}
 +\|T(-Z_y)\partial_{\nu_y}\mathcal A(t,\theta,\cdot)\|_{L^2(S_\rho)}\right),
\qquad T_T=C_{\rm cau}G_T.
\tag{15}
\]
These are finite known-kernel maxima, including \(t=0\). Finally set
\[
N_0=N+\lceil\pi b/r\rceil+2,\quad\theta_0=3^{-N_0},
\quad C_\Lambda=k+1+b^{-1},
\]
\[
C_P=\max\{1,(4\pi b^2)^{1/2}(1+C_\Lambda)E_1(k,r)HD_P\},
\]
\[
D_Q^{\rm ext}=V_8^{1/2}\left(1+\frac{T_Q}{b-8r}\right),
\quad M_Q=\max\{D_Q,D_Q^{\rm ext},1\},
\quad C_Q=\max\{1,E_0(k,r)HM_Q\},
\]
\[
N_L=N_0+\lceil(2L-b)/r\rceil+2,\qquad\theta_L=3^{-N_L}
\quad(L\ge2b).
\tag{16}
\]
On \(S_b(o)\) the complete outgoing Dirichlet-to-Neumann operator has
all spherical-harmonic multipliers
\[
\lambda_\ell=k\frac{h_\ell^{(1)\prime}(kb)}{h_\ell^{(1)}(kb)},
\qquad\ell=0,1,\ldots.
\]
Here \(h_\ell^{(1)}\) is the outgoing spherical Hankel function. For
the basis \(Y_{\ell m}^b\) orthonormal for area, use
\[
\|f\|_{H^s(S_b)}^2
 =\sum_{\ell,m}(1+\ell(\ell+1)/b^2)^s|f_{\ell m}|^2,
\quad\mathcal B_bv=\partial_{\rm rad}v|_{S_b}
                          -\Lambda_b^{\rm out}(v|_{S_b}),
\quad b_P=\|\mathcal B_b(P(Z)p)\|_{H^{-1/2}(S_b)}.
\tag{17}
\]

## 5. Single-field-budget physical conclusion

For the fixed data above there is \(\delta_*>0\) such that every
physical pair satisfying (7)--(12) with \(d_1(\Phi)\le\delta_*\) obeys
\[
F_1(\cdot;d,k)\ne F_2(\cdot;d,k).
\tag{18}
\]
This is inequality of complete functions, not an assertion at each
individual observation direction. The constants may be chosen as follows.

If \(P(Z)p\ne0\), equivalently in all nonaxial cases and in axial
cases with \(0\notin F_K\), then \(b_P>0\). Set
\[
\varepsilon_P^*=A_1\min\left\{1,
       \left(\frac{b_P}{2C_PA_1}\right)^{1/\theta_0}\right\}>0.
\tag{19}
\]
Choose \(0<\delta_*\le\delta_{\rm loc}\) so that
\(\sqrt{18}A_1\eta_P(\delta_*)\le\varepsilon_P^*\).

In the remaining axial case \(d\parallel a\), \(0\in F_K\), first choose
\[
L_*=\max\{2b,k^{-1},8T_QA_1\},\qquad
\theta_*=3^{-N_{L_*}},\qquad
\varepsilon_Q^*=A_1(4C_QA_1)^{-1/\theta_*}>0,
\tag{20}
\]
and only then choose \(0<\delta_*\le\delta_{\rm loc}\) with
\(\sqrt{18}A_1\eta_Q(\delta_*)\le\varepsilon_Q^*\).

The ordering is independent first-field budget and geometry, then
the axial radius if needed, then propagation exponent, absolute
observation threshold, and finally local geometric deviation. The
proposition's proven convergence makes these choices possible.

This candidate removes the uniform second response budget from this
controlled near-C046 consumer. It neither supplies \(A_1\) nor proves
that general X geometries enter this neighborhood with uniform actual
corridors. General X, N, CB and SC uniqueness remain open.
