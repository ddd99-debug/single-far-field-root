started_at_utc: 2026-10-21T18:29:25.133051+00:00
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
session id: 01a15fb9-abe8-7671-a765-37da76ca15a7
--------
user
Run_id: 20261021T182925Z_10a0aa7ea541. Statement: # One-sided local observations and their single-field physical consumer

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
. Proof:
# Proof candidate: one controlled side, two full trace constraints

Worker stage11b, round10. execution_backend: PHAROS.
**AUTHOR_UNVERIFIED. All new steps are internal to this one candidate.**

Notation and hypotheses are those of STATEMENT.md. The native facts
used are **ab6f20c968358530**, for its accepted analytic local/global
proof modules, and **e069ec44db95bf21**, only for equality on the
unbounded common exterior under equal complete far fields.
No old unverified GM entry is a predecessor.

The specialized new historical use is C046/phase035 S(A), together
with its carrying finite-boundary-order lemma and the modal mechanism
of P Sections 1 and 4. Their fixed source is commit
5afeef3da02a27edf671e3b35f90083fd504ec03, S blob
25cfd8512a57e8899fa74316149257eeae89f856 and P blob
87467922c2000da5f7e9c4e5d86c05cae75f31fc. The original review is
20260917T170524Z_e73f5c11d6f8 and reports correct, with no critical
errors or gaps, for S(A)--(C). This is a reviewed historical input,
not a new native fact identifier. Its use is paid explicitly below.
In particular, S(B)'s literal two-field hypothesis is not applied to
a single limiting field.

## 1. The exact historical input and analytic tools

Here are the complete specialized statements used.

**C046 S(A).** Let \(K>0\), \(m\in\mathbb Z\), and \(M=1-4m^2\).
For formal complex Taylor series \(v(x,y)\), \(w=x+iy\), solving
\[
(\Delta_w+V)v=0,\qquad
V=\frac{K}{(1-w)^2(1-\overline w)^2}
                         +\frac{M}{(1-w\overline w)^2},
\tag{21}
\]
and with identically zero formal traces on both lines
\(y=x/\sqrt3\) and \(y=-x/\sqrt3\), every nonzero series has least
degree \(n\in3\mathbb N_{>0}\) and satisfies
\[
K=3m^2+6n^2+36n+165/4.
\tag{22}
\]
For fixed \(K,m\), this space has complex dimension at most one and,
if nonzero, is generated by a series real in the real variables
\(x,y\). No existence or convergence of a nonzero series is asserted.
The reviewed sixth-increment identity is
\[
\frac{nK(4K+3M-24n^2-144n-168)}
 {16(n+1)(n+2)(n+4)(n+5)}.
\]
We use its already reviewed all-\(n\) conclusion, with all its
parameters unchanged; there is no new recurrence or certificate run.

**C046 finite-boundary-order lemma.** A nonzero real Helmholtz
solution on a connected open neighborhood on one side of a smooth
graph, smooth up to that graph and zero on it, has a nonzero
finite-order derivative at every graph point. No uniform order is
claimed. Its carrying proof in C046 P, before Section 1, uses the
harmonic lift \(e^{kt}u(x)\), a shifted-center weighted Rellich identity
with its signed boundary term, and a dyadic finite-power lower bound.
The full proof has been read; it concerns real components on either
smooth side, and requires neither analytic continuation through the
wall nor convergence of a boundary Taylor series.

The fixed domains \(\Omega_j^{t_b}\) are bounded connected Lipschitz
domains. To check the artificial edges, put \(s=\varrho-R_{\rm ref}/2\).
Their wall meridians satisfy
\[
s^2+z^2+R_{\rm ref}(s\mp\sqrt3z)=0.
\tag{23}
\]
Their crossing at the origin is transverse. Tangency to
\(s^2+z^2=t_b^2\) would require \(t_b=2R_{\rm ref}\), excluded by
the specified bound. The full rotation has \(\varrho>0\).
These are the same domains as in ab6f20c968358530, local module L.P
Section 2. No side or observation region is reduced.

We use the following analytic steps in that accepted module:
weak \(H^1\)/strong \(L^2\) compactness on a fixed bounded Lipschitz
domain; bounded patch traces with weakly closed zero-trace kernels;
smoothness up to a fixed smooth zero-Dirichlet wall; and interior
estimates for the physical Euclidean equation. Their mechanisms are,
respectively, Lipschitz graph extension and finite cube approximation,
the one-dimensional trace estimate in flattened coordinates, iterated
tangential difference quotients and the elliptic equation for normal
derivatives, and cutoff energy estimates followed by the multiplier
\((1+|\xi|^2)^{-1}\). In particular, for fixed positive interior buffers
\(\overline V\subset V'\) and every finite integer \(q\),
\[
\|h\|_{H^q(V)}\le C_{q,V,V',k}\|h\|_{L^2(V')}
\quad\text{when }(\Delta+k^2)h=0\text{ in }V'.
\tag{24}
\]
This also yields every fixed \(C^l\) bound on a smaller buffer.
Smooth boundary regularity will be used only on the exact limiting
sphere; no high derivative bound for a moving map or wall is used.
The internal trace variant needed next is proved directly.

## 2. Transfer the entire interior half-band trace before taking a limit

Define the fixed open hypersurface
\[
H_{2|1}^0=\Sigma_2^{t_b}\cap\Omega_1^{t_b}.
\tag{25}
\]
It consists of the whole open meridian half-arc of the second sphere
lying on the selected first side, rotated through the entire circle.
This definition works for either \(\sigma_1\); the second-side sign
\(\sigma_2\) selects the side from which its trace is taken.
For the common injective map,
\[
\Phi(H_{2|1}^0)=\Sigma_{2,\Phi}\cap\Omega_{1,\Phi}.
\tag{26}
\]

Let \(v_j=u_j\circ\Phi\). Each \(v_j\) belongs to its own fixed
\(H^1\) side. The trace change-of-variables property gives zero trace
on \(\Sigma_j^{t_b}\), and (4) gives \(v_1=v_2\) on
\(\mathcal O^{t_b}\). Fix a relatively compact smooth patch of
\(H_{2|1}^0\). Cover it by coordinate boxes whose closures lie in
\(\Omega_1^{t_b}\) and in which \(\Sigma_2^{t_b}\) divides the box
into two smooth half-boxes. The half-box on the \(\Omega_2^{t_b}\)
side is contained in the overlap. On that half-box the \(H^1\)
functions \(v_1\) and \(v_2\) are equal. Their traces on the dividing
face are equal, and the trace of \(v_2\) is zero.

For an \(H^1\) function on the full box the traces from its two
half-box restrictions coincide. Indeed approximate the function
in the full-box \(H^1\) norm by smooth functions and apply the
bounded half-box trace maps; the equality holds for every smooth
approximant and passes to the limit. Thus the internal trace of
\(v_1\) on our patch is zero. Since the patches exhaust (25),
\[
\operatorname{Tr}_{H_{2|1}^0}v_1=0
\quad\text{locally on the entire open half-band}.
\tag{27}
\]
Pulling back or forward gives the equivalent physical trace in
(26). This argument uses the second field's individual \(H^1\)
membership and zero trace, never an estimate for its norm.
It takes no codimension-two Sobolev trace on \(\Gamma^0\).

## 3. Compactness of the first whole side preserves both constraints

Consider any sequence in the local class with
\[
d_1(\Phi_\nu)\longrightarrow0,\qquad
\|v_{1,\nu}\|_{H^1(\Omega_1^{t_b})}\le1,\qquad
v_{1,\nu}=u_{1,\nu}\circ\Phi_\nu.
\tag{28}
\]
There is no condition on the sizes of \(u_{2,\nu}\). After passage
to a subsequence, on the entire fixed first side,
\[
v_{1,\nu}\rightharpoonup v\text{ in }H^1,\qquad
v_{1,\nu}\longrightarrow v\text{ in }L^2,\qquad
\|v\|_{H^1}\le1.
\tag{29}
\]
The limit may be zero.

Write \(J_\nu=\det D\Phi_\nu\) and
\(A_\nu=J_\nu D\Phi_\nu^{-1}D\Phi_\nu^{-T}\), where the inverses
are matrix inverses at the same reference point. The exact weak
pullback equation is
\[
\int_{\Omega_1^{t_b}}
A_\nu\nabla v_{1,\nu}\cdot\nabla\overline\psi
           -k^2J_\nu v_{1,\nu}\overline\psi=0,
\qquad\psi\in C_c^\infty(\Omega_1^{t_b}).
\tag{30}
\]
Only first derivatives enter. From \(d_1(\Phi_\nu)\to0\),
\(A_\nu\to I\) and \(J_\nu\to1\) uniformly. The coefficient error
times the bounded \(H^1\) norm tends to zero; the remaining
gradient term passes by weak convergence and the mass term by
strong \(L^2\) convergence. Therefore
\[
(\Delta+k^2)v=0\quad\text{on }\Omega_1^{t_b}.
\tag{31}
\]

On every relatively compact first-wall patch, the trace kernel is
weakly closed, so
\(\operatorname{Tr}_{\Sigma_1^{t_b}}v=0\).
On every internal patch used in Section 2, restriction from the
fixed \(H^1(\Omega_1^{t_b})\) space to either fixed half-box is
bounded and linear. Its trace map is bounded and linear as well.
It carries weak convergence to weak convergence and carries
each \(v_{1,\nu}\) to zero by (27). Consequently
\[
\operatorname{Tr}_{\Sigma_1^{t_b}}v=0,\qquad
\operatorname{Tr}_{H_{2|1}^0}v=0.
\tag{32}
\]
This proves all open-half-band constraints, by exhaustion if needed;
no uniform patch size at \(\Gamma^0\) is asserted or needed.

Boundary regularity for (31) on the fixed spherical first wall
makes \(v\) smooth up to \(\Sigma_1^{t_0}\). The artificial edge is
a positive distance away. Interior smoothness makes it smooth
on \(\Omega_1^{t_b}\); the internal trace in (32) is thus its
pointwise zero value on \(H_{2|1}^0\).

## 4. One actual meridian jet has both formal traces

This is the new application interface, proved without constructing
a second limiting solution. On the full rotation-invariant first
side define, for every integer \(m\),
\[
f_m(\varrho,z)=\frac1{2\pi}\int_0^{2\pi}
                     v(\varrho,z,\phi)e^{-im\phi}\,d\phi.
\tag{33}
\]
The whole circle in the local domain is essential here. Interior
and one-sided boundary smoothness justify differentiation under
this integral at every finite order. Integration by parts in
\(\phi\) gives exactly
\[
(f_m)_{\varrho\varrho}+\varrho^{-1}(f_m)_\varrho
 +(f_m)_{zz}+(k^2-m^2/\varrho^2)f_m=0.
\tag{34}
\]
The first wall gives zero on its full meridian arc. The internal
half-band in (32), at every angle, gives zero on the entire
second-wall meridian half-arc lying inside the first side.

Let \(J_m\) be the one-sided meridian Taylor jet of \(f_m\) at
\((R_{\rm ref}/2,0)\). The first arc restriction has zero Taylor
series. To verify the second one, parameterize its smooth arc
by \(\gamma_2(s)\), with \(\gamma_2(0)=(R_{\rm ref}/2,0)\) and
\(\gamma_2(s)\) in the first side for \(0<s<s_0\), reversing \(s\)
if necessary. The function \(f_m(\gamma_2(s))\) is identically
zero for \(s>0\), and smooth up to \(s=0\) from that side.
Every right derivative at zero is therefore zero.

The chain rule identifies these right derivatives with the formal
composition of \(J_m\) and the Taylor series of \(\gamma_2\).
One way to justify the chain rule at all orders is to use a smooth
extension of \(f_m\) across its first smooth boundary in a chart;
only a smooth-function extension is involved, with its boundary jet
fixed by the given one-sided derivatives. No equation is asserted
on the extension and no continuation radius is used. Equivalently,
apply finite-order one-sided Taylor's formula for each order.
It follows that the formal restriction of \(J_m\) to the whole
second arc is zero: a formal one-variable series with all these
coefficients zero is identically zero on either parameter ray.
This is stronger than merely knowing a zero value on the circle.
Taking boundary limits in (34) and in each of its derivatives
also gives the equation for \(J_m\) to every Taylor order.

For completeness, the exact reduction in C046 P Section 1 is as
follows. Put \(r_0=R_{\rm ref}/2\) and \(g_m=\sqrt{\varrho}f_m\).
The real, nonvanishing gauge changes (34) into
\[
(g_m)_{\varrho\varrho}+(g_m)_{zz}
       +[k^2+(1/4-m^2)/\varrho^2]g_m=0.
\tag{35}
\]
Use \(\zeta=(\varrho+iz)/r_0\) and \(w=(\zeta-1)/(\zeta+1)\).
These are nonsingular real analytic coordinate changes near the
meridian crossing, and
\[
\varrho+iz=r_0\frac{1+w}{1-w},\qquad
\left|\frac{d(\varrho+iz)}{dw}\right|^2
              =\frac{R_{\rm ref}^2}{|1-w|^4},\qquad
\varrho=r_0\frac{1-|w|^2}{|1-w|^2}.
\tag{36}
\]
The two sphere meridians become the two real lines
\(y=\pm x/\sqrt3\), for \(w=x+iy\). The two-dimensional
conformal Laplace rule gives exactly (21), with
\(K=(kR_{\rm ref})^2\) and \(M=1-4m^2\).
The two formal arc restrictions just proved become both full
formal line restrictions. This checks every hypothesis of S(A)
for one actual meridian jet; it does not invoke S(B).

By (22), if \(m\notin F_K\), \(J_m\) is flat. The actual
three-dimensional lift
\[
H_m(\varrho,z,\phi)=f_m(\varrho,z)e^{im\phi}
\]
solves Helmholtz, is smooth to its own first sphere, has zero
trace there, and is flat at every point of \(\Gamma^0\).
Indeed meridian derivatives vanish and angular derivatives only
multiply by powers of \(im\); cylindrical and Cartesian coordinates
are smooth and nonsingular here. If \(H_m\) were nonzero near
the crossing, some real or imaginary component would contradict
the reviewed finite-boundary-order lemma. It vanishes on a
neighborhood, and interior analytic continuation in the connected
first side makes it zero throughout \(\Omega_1^{t_0}\).
The same reasoning applies to an allowed \(m\) if its jet is flat.

For a nonflat allowed \(m\), S(A)'s real generator supplies a
constant \(\beta_m\) such that the jet of
\(e^{-i\beta_m}f_m\) is real. The inverse real analytic coordinate
change and positive gauge preserve reality. Thus
\(h_m=\operatorname{Im}(e^{-i\beta_m}f_m)\) is a real solution of
(34), zero on the first sphere and flat at the crossing.
Its real Helmholtz lift \(h_m(\varrho,z)\cos(m\phi)\) has the same
properties. If nonzero it contradicts the same boundary lemma;
interior continuation gives \(h_m=0\) on the connected meridian
side. Each nonzero actual allowed mode is therefore a constant
complex multiple of a real function.

All integer \(m\) have been treated. Full-circle Fourier uniqueness
now gives the actual finite sum on \(\Omega_1^{t_0}\),
\[
v(\varrho,z,\phi)=\sum_{m\in F_K}f_m(\varrho,z)e^{im\phi}.
\tag{37}
\]
For each meridian point subtract this finite sum; every Fourier
coefficient of the resulting smooth periodic function is zero,
so its \(L^2\) norm, and then the function, is zero.
Consequently, in the original physical reference coordinates,
\[
P(Z)v=0,\qquad
Q(Z)v=\begin{cases}f_0,&0\in F_K,\\0,&0\notin F_K.\end{cases}
\tag{38}
\]
There is one constant \(\beta_0\) with
\[
\operatorname{Im}(e^{-i\beta_0}Q(Z)v)=0
                       \quad\text{on }\Omega_1^{t_0}.
\tag{39}
\]
If the filtered field is zero, take \(\beta_0=0\). If \(F_K\)
is empty, (37) makes \(v=0\), and \(P=Q=1\).
Different nonzero nonaxial modes may have different phases;
(39) concerns precisely the \(Q\)-filtered zero mode.
No field, mode amplitude or limiting norm has been divided by.

## 5. The observations converge on the original physical \(W\)

Fix once, without replacing \(W\), buffered bounded open sets
\[
\overline W\subset V_0,\quad
\overline{V_0}\subset V_1,\quad
\overline{V_1}\subset V_2,\quad
\overline{V_2}\subset\mathcal O^{t_0},
\tag{40}
\]
each compact inclusion having positive separation. Decrease only
\(\delta_{\rm loc}<1/4\) as needed for these fixed buffers.
For all maps with \(d_1\le\delta_{\rm loc}\), their singular values
are uniformly bounded above and below. The first-order chain rule
and change of variables give, for a universal fixed-data \(C\),
\[
\|u_1\|_{H^1(\Omega_{1,\Phi})}
                    \le C\|u_1\circ\Phi\|_{H^1(\Omega_1^{t_b})}.
\tag{41}
\]

To check the physical inclusions, write \(\Phi=I+h\) and
\(b_h=\|h\|_\infty\). For \(y\in\overline{V_2}\), the closed
ball \(\overline{B_{2b_h}(y)}\) lies inside both reference sides
when \(b_h>0\) and the cutoff is small enough. The map
\(x\mapsto y-h(x)\) takes that ball into itself and is a
contraction because \(\|Dh\|<1/4\). Its fixed point has
\(\Phi(x)=y\) and is in both reference sides. For \(b_h=0\)
the inclusion is immediate from \(\Phi=I\) on the tube.
Thus \(\overline{V_2}\) is inside both actual sides uniformly.
The map's injectivity identifies their intersection with the full
mapped overlap. We can also arrange that each segment from
\(x\in V_0\) to \(\Phi(x)\) lies in \(V_1\).

Apply (41) to (28). The physical \(u_{1,\nu}\) are uniformly
bounded in \(H^1(V_2)\), and solve the same Euclidean equation
there. Interior estimates give a uniform \(L^\infty(V_1)\)
bound on their gradients. The fundamental theorem on the
displayed segments therefore gives
\[
\|u_{1,\nu}-v_{1,\nu}\|_{L^2(V_0)}
\le |V_0|^{1/2}\|\nabla u_{1,\nu}\|_{L^\infty(V_1)}
                         \|\Phi_\nu-I\|_\infty\longrightarrow0.
\tag{42}
\]
Together with (29) this identifies \(u_{1,\nu}\to v\) in
\(L^2(V_0)\). Both now solve Euclidean Helmholtz on \(V_0\);
(24) applied to their difference yields
\[
u_{1,\nu}\longrightarrow v\quad\text{in }H^q(W)
                  \quad\text{for every fixed finite }q.
\tag{43}
\]
The fixed polynomial differential operators \(T(Z)\), \(T=P,Q\),
have order \(\deg T\) and bounded smooth coefficients on \(W\).
The product rule bounds their \(H^1(W)\) norms by a fixed
multiple of the \(H^{1+\deg T}(W)\) norm. Hence (38)--(43) imply
\[
\|P(Z)u_{1,\nu}\|_{H^1(W)}\longrightarrow0,\qquad
\|\operatorname{Im}(e^{-i\beta_0}Q(Z)u_{1,\nu})\|_{H^1(W)}
                                                 \longrightarrow0.
\tag{44}
\]
At every \(\nu\), \(u_{2,\nu}=u_{1,\nu}\) on a neighborhood of
\(\overline W\), with equality of all interior derivatives. Both
observations for \(j=2\) are thus identical to those for \(j=1\).
There is no compact subsequence of \(u_{2,\nu}\), no extension
of a field through material, and no high differentiation of \(\Phi_\nu\).

## 6. Uniform moduli over the entire one-sided normalized class

For \(0\le\delta\le\delta_{\rm loc}\) let \(\mathscr L_\delta^{(1)}\)
be all local triples satisfying (3)--(5) of the statement with
\(d_1\le\delta\) and \(N_1\le1\). Define their errors
\[
E_P=\max_j\|P(Z)u_j\|_{H^1(W)},\qquad
E_Q=\min_{\beta\bmod\pi}\max_j
       \|\operatorname{Im}(e^{-i\beta}Q(Z)u_j)\|_{H^1(W)}.
\]
The phase function is continuous and \(\pi\)-periodic, so the
minimum is attained. By (41), the fixed physical buffers, and
(24), both errors have a common finite upper bound throughout
\(\mathscr L_{\delta_{\rm loc}}^{(1)}\), using only \(N_1\le1\)
and equality on \(W\). The zero pair for the identity map is
allowed. Set
\[
\eta_P(\delta)=\sup_{\mathscr L_\delta^{(1)}}E_P,\qquad
\eta_Q(\delta)=\sup_{\mathscr L_\delta^{(1)}}E_Q.
\tag{45}
\]
These functions are finite and nondecreasing. At \(\delta=0\),
the map is the identity on the tube. Sections 2 and 4 apply
directly to the first field after fixed-wall regularity, so
both suprema are zero.

If \(\eta_P(\delta)\) failed to tend to zero, there would be
\(\epsilon>0\), \(\delta_\nu\downarrow0\), and class members
with \(E_P\ge\epsilon\), taking a smaller positive \(\epsilon\)
if necessary to approximate suprema. Sections 2--5 give a
subsequence for which (44) makes this error tend to zero, a
contradiction. The same choice for \(E_Q\ge\epsilon\) is
contradicted by the second estimate in (44): the minimum is
no larger than the error at the single limiting phase
\(\beta_0\). Zero limits and zero filtered components need no
additional argument.

For an arbitrary pair with \(N_1>0\), divide both fields by
the same positive scalar \(N_1\). Every local hypothesis is
preserved; the second norm stays finite but remains unrestricted.
The two errors are homogeneous, including the phase minimum,
so multiplication back gives (OS-P)--(OS-Q). If \(N_1=0\),
the first field is zero on its whole side and the second is
zero on the overlap. Their observations on \(W\) are zero.
This completes the local proposition as an internal candidate
proof, without normalizing away the physical incident amplitude.

## 7. Enter the local class with only the first physical budget

Suppose the physical hypotheses of the statement hold and the
complete FF4 functions are equal. Fact **e069ec44db95bf21**
gives \(U_1=U_2\) on the unbounded common exterior \(E\).
The mapped overlap is connected and meets \(E\), so it is
entirely contained in \(E\); equality holds on the full local
overlap. The original inclusions and fluid-side identifications
give both Euclidean equations and both complete zero-band traces.

Each restriction \(u_j=U_j|_{\Omega_{j,\Phi}}\) is individually
in \(H^1\) on the whole local side. For \(j=1\) this follows
also from (11)--(12). For \(j=2\), the closure of the mapped
bounded side is a compact subset of \(\overline{G_2}\).
Local \(H^1\) up to the actual whole smooth wall, and interior
regularity elsewhere in \(G_2\), give a finite cover of this
compact set by patches with finite \(H^1\) integral. Their sum
is finite. This gives membership for this field only, without
any uniform norm estimate on the second side or on \(\mathcal K_2\).

For \(d_1\le\delta_{\rm loc}<1/4\), we may use the coarser
bounds that the singular values of \(D\Phi\) lie in
\([1/2,3/2]\), \(\det D\Phi\ge1/8\), and
\(\|D\Phi\|_{\rm op}^2\le9/4\). Exactly as the individual
inequality (IP4) in ab6f20c968358530,
\[
\begin{split}
N_1^2
&=\int_{\Omega_{1,\Phi}}
\frac{|u_1(y)|^2+
 |D\Phi(\Phi^{-1}y)^T\nabla u_1(y)|^2}
 {\det D\Phi(\Phi^{-1}y)}\,dy\\
&\le8\int_{\Omega_{1,\Phi}}|u_1|^2
             +18\int_{\Omega_{1,\Phi}}|\nabla u_1|^2
 \le18 A_1^2.
\end{split}
\tag{46}
\]
Thus \(N_1\le\sqrt{18}A_1\). No second norm enters this conversion.
The local proposition supplies an absolute \(P\) error at most
\(\sqrt{18}A_1\eta_P(d_1)\), or an absolute \(Q\) error at most
\(\sqrt{18}A_1\eta_Q(d_1)\) for one attained constant phase.
All subsequent propagation is on the first actual own exterior.

## 8. Reuse the accepted global module on the first field alone

This section explicitly reproduces the part of accepted fact
**ab6f20c968358530**, embedded G.P, that is consumed. Its
estimates are individual-field estimates: the sum bound in its
old statement was used only to infer
\(\|U_j\|_{H^1(\mathcal K_j)}\le A\) separately. Here every
occurrence is justified instead by (12) for \(j=1\). The old
two-field exclusion theorem itself is not being invoked with
a weakened hypothesis.

The physical identities \([\Delta,Z]=0\) and
\([\Delta+k^2,T(Z)]=0\) hold on every open set: the derivative
matrix of the linear vector field \(a\times(x-o)\) is
antisymmetric and its coefficient Laplacians vanish. No rotation
of an entire obstacle is required. The interior estimate G.P (29)
and ball iteration G.P (35) read
\[
\sum_{|\alpha|\le q}|\partial^\alpha v(c)|
                      \le E_q(k,t)\|v\|_{L^2(B_t(c))},
\tag{47}
\]
\[
\|v\|_{L^2(B_r(c_m))}
 \le HM\delta^{3^{-m}}
 \quad\text{if }\|v\|_{L^2(B_{8r}(c_l))}\le M,\ 
 \|v\|_{L^2(B_r(c_0))}\le M\delta,\ 0\le\delta\le1.
\tag{48}
\]
Centers have increments at most \(r\). These are precisely the
accepted constants in statement (13). The first is obtained from
the four-dimensional harmonic lift \(e^{kt}v\) and its Poisson
kernel. The second follows from the complete homogeneous harmonic
expansion, whose squared-ball norm is
\(\sum_{n\ge0}a_ns^{2n+4}\), \(a_n\ge0\). Its log convexity gives
the three-ball inequality
\(\|v\|_{B_{2r}}\le2e^{8kr}\|v\|_{B_r}^{1/3}\|v\|_{B_{8r}}^{2/3}\);
iteration gives the exponent and \(H=(2e^{8kr})^{3/2}\).
All degrees and the zero function are included.

For a first-chain center, or a center on \(S_b\), each
\(B_{4r}(x)\), \(x\in B_{8r}(c)\), lies in the corresponding
\(B_{16r}\) buffer inside \(\mathcal K_1\). Applying (47) to
\(U_1\) and its fixed differential coefficients gives the individual
version of G.P (30),
\[
\|T(Z)U_1\|_{L^2(B_{8r}(c))}\le D_TA_1,\qquad T=P,Q.
\tag{49}
\]

The full baseline annulus pays the entire first scattered Cauchy
data on \(S_\rho\), \(\rho=b-24r\). Apply (47) on \(B_{4r}(y)\)
for each \(y\in S_\rho\), subtract the unchanged plane, and use
\(|p|=1\), \(|\nabla p|=k\), and \(A_1\ge1\). With
\(f=s_1|_{S_\rho}\), \(g=\partial_{\nu_y}s_1|_{S_\rho}\),
\[
\|f\|_{L^2(S_\rho)}+\|g\|_{L^2(S_\rho)}
                                      \le C_{\rm cau}A_1.
\tag{50}
\]
The enclosing sphere contains all original material. For
\(\Psi_k(x-y)=e^{ik|x-y|}/(4\pi|x-y|)\), the full outgoing
representation is
\[
s_1(x)=\int_{S_\rho}
\big[f(y)\partial_{\nu_y}\Psi_k(x-y)-g(y)\Psi_k(x-y)\big]\,dS_y.
\tag{51}
\]
It comes from Green's identity in the exterior annulus. On its
outer sphere of radius \(M\), the paired integrand is
\(s_1(\partial_M-ik)\Psi_k-\Psi_k(\partial_M-ik)s_1
=O(M^{-3})+o(M^{-2})\), so its integral tends to zero.
There is no local-wall replacement of either Cauchy density.

Simultaneous rotations give \(Z_x\Psi_k=-Z_y\Psi_k\), and the
radial derivative in \(y\) commutes with \(Z_y\). For
\(x=o+\ell\theta\), \(t=\ell^{-1}\), rationalizing the distance
gives
\(\ell e^{-ik\ell}\Psi_k(o+\ell\theta-y)=\mathcal A(t,\theta,y)\).
On the compact parameter set in statement (15),
\(g\ge1-\rho/r_*>0\). The kernel, including its indicated
derivatives, is smooth down to \(t=0\). Differentiate (51) on
the kernel side and use (50). This is exactly G.P (41)--(43):
\[
|T(Z)s_1(x)|\le\frac{T_TA_1}{|x-o|}\quad(|x-o|\ge r_*),
\tag{52}
\]
and \(T(Z)s_1=e^{ik\ell}\ell^{-1}a_T(\ell^{-1},\theta)\)
with \(a_T\) smooth. In particular
\((\partial_\ell-ik)T(Z)s_1=O(\ell^{-2})\).
This pays the complete outgoing property as well as the full tail.
No field norm on an enlarging exterior region has been assumed.

The full DtN calculation G.P Section 4 gives, for every
\(\ell=0,1,\ldots\),
\[
\operatorname{Im}\lambda_\ell>0,\qquad
|\lambda_\ell|\le
(k+1+b^{-1})\sqrt{1+\ell(\ell+1)/b^2}.
\tag{53}
\]
Thus \(\|\Lambda_b^{\rm out}\|_{H^{1/2}\to H^{-1/2}}
\le C_\Lambda\), with exactly the spectral norms of the statement.
Every smooth outgoing field has its complete normal trace equal
to this DtN value: each spherical harmonic has its outgoing
Hankel radial factor, and the incoming factor is excluded by
Sommerfeld. For (52) the required outgoing property has just
been paid. This is an all-mode identity, with no truncation.

## 9. The first-field \(P\) consumer, reproducing G.P (53)--(55)

First, \(P(Z)p\ne0\) whenever \(d\not\parallel a\). In fact,
write \(Zp=\ell_1(x)p\), with
\(\ell_1=ik[a\times(x-o)]\cdot d\). If \(Z^qp=R_qp\), then
\(R_{q+1}=ZR_q+\ell_1R_q\). The top homogeneous term is
\(\ell_1^q\); \(P\) is monic. The degree-zero case is \(P=1\).
For axial \(d\), \(Zp=0\), hence \(P(Z)p=P(0)p\), nonzero
exactly when \(0\notin F_K\), while \(Q(Z)p=p\).
These expressions retain the original translated plane phase.

When \(v_p=P(Z)p\ne0\), the known \(b_P\) is positive.
Otherwise its entire regular solution would have Cauchy data
\(f_p,g_p\) on \(S_b\) with \(g_p=\Lambda_b^{\rm out}f_p\).
Interior Green's identity makes \(\int g_p\overline{f_p}\) real,
whereas (53) makes its imaginary part
\(\sum_{\ell,m}\operatorname{Im}\lambda_\ell |(f_p)_{\ell m}|^2\).
Every weight is positive, so all coefficients vanish.
Then both Cauchy data vanish; Green representation makes \(v_p\)
zero inside the sphere, contrary to its nonzero polynomial times
plane expression. No lower bound uniform in \(\ell\) is required.

Let \(w_1=P(Z)U_1\) and suppose
\(\|w_1\|_{H^1(W)}\le\varepsilon_P\). Put
\(t_P=\min\{\varepsilon_P/A_1,1\}\). Its initial radius-\(r\)
norm is at most \(D_PA_1t_P\), using the observation when
\(\varepsilon_P/A_1\le1\) and (49) otherwise.
For any point \(x\in S_b\), append to the first supplied chain
the shorter great-circle arc from \(c_b\) to \(x\), with steps
at most \(r\). This adds at most \(\lceil\pi b/r\rceil+1\)
steps and all buffers lie in the full baseline annulus. There
are at most \(N_0\) steps. Applying (48) and then (47) gives
the original G.P (53) at \(j=1\),
\[
|w_1(x)|+|\nabla w_1(x)|
       \le E_1(k,r)HD_PA_1t_P^{\theta_0}.
\tag{54}
\]
For the full spectral traces, \(\|f\|_{H^{1/2}}\le\|f\|_{H^1}\)
and \(\|g\|_{H^{-1/2}}\le\|g\|_{L^2}\); the surface gradient
is bounded by the Cartesian gradient. Thus G.P (54) becomes
\[
\|\mathcal B_bw_1\|_{H^{-1/2}(S_b)}
 \le(4\pi b^2)^{1/2}(1+C_\Lambda)
       E_1(k,r)HD_PA_1t_P^{\theta_0}
 \le C_PA_1t_P^{\theta_0}.
\tag{55}
\]
The entire scattered term is outgoing by (52), so its full
DtN residual is zero. G.P (55) is consequently
\[
\mathcal B_bw_1=\mathcal B_b(P(Z)p),\qquad
0<b_P\le C_PA_1t_P^{\theta_0}.
\tag{56}
\]
There has been no use of \(U_2\) anywhere in (47)--(56).
If \(\varepsilon_P\le\varepsilon_P^*\) in statement (19),
the last upper bound is at most \(b_P/2\).
When the minimum in (19) selects one, this follows from
\(b_P\ge2C_PA_1\); in the other case it follows by substitution.
Both contradict \(b_P>0\), including zero observations.

## 10. The first-field axial \(Q\) consumer, reproducing G.P (56)--(59)

Suppose \(d\parallel a\) and \(0\in F_K\). Fix the one attained
constant phase \(\beta\) supplied on \(W\) by (OS-Q), and assume
its error is at most \(\varepsilon_Q\). Define on all of \(G_1\)
\[
h_1=\operatorname{Im}(e^{-i\beta}Q(Z)U_1).
\tag{57}
\]
This is G.P (56) for \(j=1\). Since \(k,Q\) are real and
\(\beta\) is constant, \(h_1\) solves Euclidean Helmholtz.
The phase is kept fixed at every subsequent point and radius.

For a center \(c\) with \(|c-o|\ge b\) and \(y\in B_{8r}(c)\),
all its required buffers are outside all original material.
Since \(Q(Z)p=p\), (52) gives the exact G.P (57) estimate
\[
|h_1(y)|\le1+|Q(Z)s_1(y)|
                  \le\left(1+\frac{T_Q}{b-8r}\right)A_1.
\tag{58}
\]
The radius-\(8r\) norm is at most \(D_Q^{\rm ext}A_1\),
independent of the radius of \(c\). On the original first
chain it is at most \(D_QA_1\) by (49), so \(M_QA_1\)
bounds every ball used below.

For \(L\ge2b\) and \(x=o+\ell\theta\) in
\(\mathcal A_L=\{L<|x-o|<2L\}\), append the arc on \(S_b\)
from \(c_b\) to \(o+b\theta\), followed by the radial segment
to \(x\). The respective lengths are at most \(\pi b\) and
\(2L-b\). With steps at most \(r\), there are at most \(N_L\)
steps in total. The original buffers have their declared
own-material clearance; the appended buffers lie outside
\(B_{b-16r}\), which encloses all material.
Set \(t_Q=\min\{\varepsilon_Q/A_1,1\}\).
The initial norm is at most \(M_QA_1t_Q\).
Equations (48) and (47) with \(q=0,t=r\) yield G.P (58),
\[
|h_1(x)|\le E_0(k,r)HM_QA_1t_Q^{\theta_L}
                              \le C_QA_1t_Q^{\theta_L}.
\tag{59}
\]
For \(\|v\|_{{\rm av},\mathcal A_L}
=|\mathcal A_L|^{-1/2}\|v\|_{L^2(\mathcal A_L)}\), the
same bound holds for the average norm.

The original unit plane and the same phase give G.P (59),
\[
h_1(x)=\sin(kd\cdot x-\beta)
              +\operatorname{Im}(e^{-i\beta}Q(Z)s_1(x)).
\tag{60}
\]
Its second term is bounded by the full tail (52); it is not
declared outgoing and no DtN cancellation is applied to it.
Thus, with the known-plane quantity
\[
b_{\rm ph}(L)=\min_{\gamma\bmod\pi}
          \|\sin(kd\cdot x-\gamma)\|_{{\rm av},\mathcal A_L},
\]
we have
\[
b_{\rm ph}(L)\le C_QA_1t_Q^{\theta_L}+\frac{T_QA_1}{L}.
\tag{61}
\]

For clarity, the accepted known-plane comparison is also retained
exactly. The annulus volume is \(28\pi L^3/3\), and direct radial
integration gives
\[
\frac1{|\mathcal A_L|}\int_{\mathcal A_L}e^{2ikd\cdot x}\,dx
       =e^{2ikd\cdot o}J(2kL),\qquad
J(t)=\frac{3[\sin(2t)-2t\cos(2t)-\sin t+t\cos t]}{7t^3}.
\]
Minimizing the identity for \(\sin^2\) over its constant phase
gives \(b_{\rm ph}(L)^2=(1-|J(2kL)|)/2\).
For \(t\ge2\),
\[
|J(t)|\le(6+9t)/(7t^3)\le3/7<1/2.
\]
Hence \(b_{\rm ph}(L)\ge1/2\) for \(L\ge k^{-1}\).

Now fix \(L_*\), then \(\theta_*\), then \(\varepsilon_Q^*\)
exactly as in statement (20). The tail term in (61) is at most
\(1/8\). If \(\varepsilon_Q\le\varepsilon_Q^*\), its first
term is at most \(1/4\). Equation (61) would make a number at
least \(1/2\) no larger than \(3/8\), a contradiction.

## 11. Choose the local deviation only after all physical costs

In the \(P\) branch choose \(\delta_*\le\delta_{\rm loc}\) so that
\(\sqrt{18}A_1\eta_P(\delta_*)\le\varepsilon_P^*\).
In the exceptional axial branch first fix (20), and only then
choose \(\delta_*\) with
\(\sqrt{18}A_1\eta_Q(\delta_*)\le\varepsilon_Q^*\).
Section 6 proves that such positive cutoffs exist, and its
monotonicity covers every smaller deviation. Section 7 supplies
the corresponding absolute observation error. Sections 9 and 10
contradict equal far fields in all incidence/mode cases.

The local normalization in Section 6 was only a proof of a
homogeneous estimate; (46) restores it to the actual coefficient-one
field before any physical comparison. Both full local fields,
both full walls, the exposed overlap, the complete enclosing
material and the original own-fluid corridors have been retained.
Only the first original-unit-plane norm has been consumed. No
general single-body forward bound or general X/CB closure has
been proved. The new result remains AUTHOR_UNVERIFIED pending
the separately authorized whole review.


---

# Round11 gate metadata and source access

execution_backend: PHAROS. This appendix changes no mathematical claim
in the preceding round10 statement/proof. Their historical
AUTHOR_UNVERIFIED/no-authorization labels are preserved author bytes:
the current TASK.md authorizes one whole submission after the required
completed independent reading and author self-audit. Only the actual
native terminal receipt and a written fact determine acceptance.

The theorem under review is exactly the complete original local
OS-P/OS-Q proposition and its first-field-only physical consumer.
The source finding is GM12c1af8b96abddf6. No local-only/module gate,
weaker substitute, duplicate ab6 theorem, or automatic retry is authorized.

Original statement SHA256:
10a0aa7ea5416b95eb3ea890969ffa06fdecc39e2993554372ca5319077c3158.
Original proof SHA256:
abd90d88223f3b4911a5dbfb2bfde4a89c1f52d6caca6a5625de7d8f48575e32.
The request statement is unchanged. The request proof begins with every
original proof byte and adds only this source-access appendix.

## Mathematical dependencies and their precise uses

Native fact ab6f20c968358530 is a two-budget theorem. Its full statement
was read again. This submission does not apply its final conclusion
under a weaker norm hypothesis. The individual derivative, three-ball,
full Cauchy/Green tail, all-mode outgoing DtN, and known-unit-plane
arguments are applied and reproduced at j=1 in original PROOF Sections
8--10. The exact accepted global module statement and proof are included
below so that their original sum-budget hypothesis and individual
derivations remain available together. Original module attribution is
stage11r2b; the integrated native gate was stage11n. Both copied global
blocks are exact contiguous subtexts of that native fact's full proof;
their old author status lines are provenance.

Native fact e069ec44db95bf21 supplies equality of the actual fields only
on the unbounded common exterior E. Its complete statement was read
again. The geometric exposure condition in the new statement puts the
full connected overlap inside E. No hidden-fluid equality is used.

C046/phase035 is a reviewed historical project manuscript, not a
published paper and not a fabricated native fact. The additional use is
precisely S(A), with the finite-boundary-order lemma in P and the
Fourier/gauge/formal-to-actual mechanism of P Sections 1, 3--4. S(B) is
not applied to one field. Original PROOF Sections 2--4 check the new
single-field/two-formal-trace interface internally. The complete original
S and P, actual original response, and original root review follow
verbatim. The response/review document the original source scope; their
verdicts do not certify the new theorem.

Fixed C046 commit: 5afeef3da02a27edf671e3b35f90083fd504ec03.
Source directory:
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_046/phase035/native_phase_035/.
S blob: 25cfd8512a57e8899fa74316149257eeae89f856.
P blob: 87467922c2000da5f7e9c4e5d86c05cae75f31fc.
Actual response blob: 3287677617ca12e199b6360f8fe6d8c2b86ae463.
Original review run: 20260917T170524Z_e73f5c11d6f8.
All three Git blob identities were checked from the exact supplied copies
without changing Git state. Full copies also reside in this gate's
SOURCES directory. The historical certificate source/output is preserved
inside P; no certificate replay or new mathematical computation was made.

The paper arXiv:1909.10174 mentioned by the historical manuscript is
context only and is not a premise of this theorem. No new external
published mathematical result is imported. C070, C043, C137 and R019
remain their precise historical scope/counterpressure, not additional
proof premises or new claims in this gate.

The complete candidate and its source appendices are one request.
The independent reading is advice only. Its completed-card reading and
exact identity are recorded separately in REVIEW_BINDING.json.

## H.S — C046 complete original statement

<!-- BEGIN H.S -->
# A complete-circle spherical-contact exclusion for the original plane

This is a scoped contact theorem, not full original-class injectivity. Fix the original k>0 and d in S^2 and the coefficient-one plane p(x)=exp(ik d dot x).

(A) For K>0 and an integer m, put M=1-4m^2. Consider formal complex Taylor series v(x,y) at (0,0), w=x+iy, satisfying

  (Delta_w+V)v=0,
  V=K/((1-w)^2(1-wbar)^2)+M/(1-wwbar)^2,

and having identically zero formal traces on the two real lines y=+x/sqrt(3) and y=-x/sqrt(3). Every nonzero such series has least degree n in 3N_{>0} and necessarily

  K=3m^2+6n^2+36n+165/4.                         (R)

For fixed K,m this space of formal series has complex dimension at most one and is spanned, if nonzero, by a series real in the real variables x,y. No convergence or existence of a nonzero formal series is asserted. The signed sixth-increment resonance is the exact rational-function identity

  nK(4K+3M-24n^2-144n-168)/[16(n+1)(n+2)(n+4)(n+5)].

(B) Let two equal spheres of radius R>0 have centers o +/- (sqrt(3)R/2)a, with |a|=1, and intersection circle Gamma. In cylindrical coordinates (rho,z,phi) about the oriented line through o in direction a, Gamma is rho=R/2,z=0. Let T be a sufficiently small full rotation-invariant tubular neighborhood of Gamma. Choose either one-sided region Omega_j in T bounded by sphere j. Let U_j be complex Helmholtz solutions smooth up to their respective spherical bands, zero on those bands, with all their one-sided ambient jets agreeing at every point of Gamma. Define their full azimuthal Fourier coefficients f_{j,m}(rho,z) on Omega_j. Each coefficient with m outside the finite set

  F_K={m in Z: there exists n in 3N_{>0} satisfying (R)}, K=(kR)^2,

vanishes on its connected meridian neighborhood. Each nonzero f_{j,m} is a constant complex multiple of a real function there. Thus each U_j is an actual finite Fourier sum on its own one-sided tube. This does not assume that the fields or their domains are globally rotation-invariant.

(C) Let D1,D2 be original admissible bounded open one-sided C-infinity obstacles, with connected exteriors and their actual outgoing sound-soft solutions U_j=p+s_j. Suppose there are spheres and a full tubular neighborhood T as in (B) such that

  boundary(D_j) intersect T = sphere_j intersect T,

with the usual one-sided obstacle property there. Suppose also that every point of Gamma lies in the closure of the unbounded component E of R^3 minus closure(D1 union D2). Then the two complete complex far fields cannot be equal. This holds for every original k,d, every R>0, either consistent local side of either sphere, and arbitrary admissible geometry and components outside T.

The full-circle spherical-band and accessibility conditions in (C) are genuine hypotheses. No assertion is made for merely a small spherical arc, arbitrary nonspherical contact circles, inaccessible cavities, or separated nested walls. No original admissible counterpair or full-class uniqueness theorem is asserted.
<!-- END H.S -->

## H.P — C046 complete original proof including preserved certificate text

<!-- BEGIN H.P -->
# Complete standalone dependency closure for S(A)-(C)

## Carrying finite-boundary-order lemma and its full proof

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.



# Complete proof and dependency boundary

All statements below concern the actual fixed k and the original coefficient-one plane when an incident field is used. The only previous carrying lemma is the finite boundary vanishing-order lemma B, included with its complete direct proof before this text in the submitted P. The code and exact rational output used in the signed identity are also included in P. No earlier verdict, conditional continuation theorem, physical fiber theorem, or numerical cutoff is a premise.

## 1. Actual local Fourier reduction

Write the circle radius as r0=R/2. Use cylindrical coordinates about the line through the sphere centers, with origin o at their midpoint. In a small tubular set T one has rho>0. The sphere meridians are the two intersecting circles

  rho^2+(z +/- sqrt(3)R/2)^2=R^2.

For definiteness the meridian tube can be a small disk about (r0,0), times the complete phi circle. Each choice of one side of one meridian is connected after shrinking the disk. Its three-dimensional rotation is the one-sided domain Omega_j. Nothing here requires the obstacle or field outside T to have this symmetry.

For a smooth Helmholtz solution on Omega_j, define

  f_{j,m}(rho,z)=(2pi)^(-1) integral_0^(2pi) U_j(rho,z,phi) exp(-im phi) dphi.

This is legitimate on the whole fixed meridian side, since the local domain is rotation-invariant. Differentiation under the integral and periodic integration by parts give the EXACT modal equation

  f_rhorho+rho^(-1)f_rho+f_zz+(k^2-m^2/rho^2)f=0.       (1)

The functions are smooth to their sphere meridians and have zero trace there. Equality of all the two fields' one-sided ambient jets on Gamma implies equality of every meridian derivative of these modal fields at (r0,0). Denote the shared formal meridian Taylor jet by J_m. Both zero trace identities hold for J_m, one from each field. The equation also holds to every Taylor order at that point. This use of jets does not extend a physical field into a missing quadrant or assume convergence of a smooth boundary Taylor series.

Conjugate by g=sqrt(rho)f. Direct differentiation of f=rho^(-1/2)g changes (1) into

  g_rhorho+g_zz+[k^2+(1/4-m^2)/rho^2]g=0.             (2)

Set zeta=(rho+iz)/r0 and w=(zeta-1)/(zeta+1). Then

  rho+iz=r0(1+w)/(1-w),
  |d(rho+iz)/dw|^2=R^2/|1-w|^4,
  rho=r0(1-|w|^2)/|1-w|^2.

These are real analytic nonsingular changes near (r0,0), whose image is w=0. The meridian circles |zeta +/- i sqrt(3)|^2=4 become the two real lines y=+/-x/sqrt(3). Indeed their equations become 4 Re(w) +/- 4 sqrt(3) Im(w)=0. The two-dimensional conformal Laplace rule applied to (2) gives exactly the equation in S(A), with K=(kR)^2 and M=1-4m^2. In particular the term containing m^2 is retained; no replacement by a planar Helmholtz equation is made. The full physical axes rho=0 are outside this local tube, so there is no axis singularity being ignored in the local reduction.

## 2. Formal parity and the first same-parity resonance for arbitrary n

Temporarily take K,M as formal real parameters. The potential is real analytic at 0 and even in y. In independent variables w,wbar its coefficient of w^p wbar^q is

  V_pq=K(p+1)(q+1)+M(p+1)1_(p=q).                  (3)

The Laplacian is 4 partial_w partial_wbar. A nonzero formal solution with both zero line traces has a least nonzero homogeneous term H_n. It has n>0, is harmonic, and vanishes on both lines. Put theta=pi/6. For H_n=c w^n+d wbar^n the determinant of its two line traces is a nonzero constant times sin(2n theta). Therefore n is a positive multiple of 3. Its one-dimensional leading harmonic space is generated by

  w^n+epsilon wbar^n,
  epsilon=+1 when n=3 mod6, epsilon=-1 when n=0 mod6. (4)

The first choice is real on real (x,y); multiply the second by 1/i to make it real. This normalization never changes a zero compatibility condition.

The whole formal solution splits into its even and odd y-reflection parts. Both separately satisfy the same equation and both zero traces, since reflection interchanges the two lines. Work with a nonzero part, whose leading term is (4) after division by its scalar coefficient. Its fixed reflection parity is epsilon. Only formal jets are reflected; no physical-domain symmetry of the field is asserted.

Put q0=exp(i theta). Since q0^(2n)=-epsilon, the trace at the positive ray of the parity-paired monomial

  w^(n+a) wbar^b+epsilon w^b wbar^(n+a)

divided by 2i q0^n is sin((a-b)theta). This elementary identity is the signed trace rule, valid for both parities. The negative ray trace follows from parity. Values on the opposite rays follow by homogeneity. The representation by these pairs may be redundant for small n; it is an additive representation, so coincident monomials are added with their full multiplicity.

We compute the homogeneous terms of degrees n+1 through n+6. If a term of degree n+a+b has paired coefficient C_ab, multiplication by the potential coefficient (3) and inversion of the Laplacian contributes the following particular term to degree n+a+b+p+q+2:

  -C_ab V_pq/[4(n+a+p+1)(b+q+1)]

times the pair with new indices (a+p+1,b+q+1). Symmetry V_pq=V_qp ensures that adding all p,q gives exactly the reflected companion as well. The denominator is never zero for n>0 and nonnegative indices.

At each increment j=1,...,5 add a homogeneous harmonic correction h_j times

  w^(n+j)+epsilon wbar^(n+j).

Its normalized trace is h_j sin(j theta), nonzero for 1<=j<=5. Thus its coefficient is uniquely minus the particular trace divided by sin(j theta). This accounts for ALL same-parity homogeneous freedom. At increment 3 the harmonic vanishing on both lines has the opposite parity, and belongs to the OTHER reflection part, rather than being a discarded parameter in this computation.

At increment 6 the homogeneous same-parity correction has zero trace. Its particular trace must therefore vanish. Normalize the even-increment sines by sqrt(3)/2. Exact substitution of (3) in the preceding recurrence gives

  R_n(K,M)=nK(4K+3M-24n^2-144n-168)
             /[16(n+1)(n+2)(n+4)(n+5)].             (5)

Here is a fully checkable exact evaluation specification, not an extrapolation from sampled n. Treat n as an indeterminate in Q(n). A dictionary key (a,b,h,j) denotes the paired monomial just defined, coefficient in Q(n), multiplied by K^h M^j. Start with key (0,0,0,0), coefficient1. At each increment apply exactly the displayed Laplace inverse to every lower term and every potential coefficient of the needed degree, then add the unique harmonic correction except at increment6. The included alg.py implements addition/multiplication/division in Q(n) by Fraction polynomial arithmetic, Euclidean polynomial gcd and exact division. Its run() is precisely this six-stage recurrence. The included check.py compares the resulting rational functions identically with (5), not by values of n; all assertions hold in the actual output check.json. After cancellation the common denominator is

  (n+1)(n+2)(n+4)(n+5)=n^4+12n^3+49n^2+78n+40.

The three nonzero coefficient numerators for K, KM, K^2 respectively are

  -(3/2)n^3-9n^2-(21/2)n, (3/16)n, (1/4)n.

These display every term of (5), including its sign, and are independent of epsilon by the exact trace identity. This is a finite symbolic proof for arbitrary n; no order cutoff on the full field has been imposed. The certificate source, output and arithmetic routines are appended in full for independent reproduction with standard-library Python. All its divisions are legitimate for positive n; normalized sine denominators are 1/2 or1 or the common nonzero sqrt(3)/2 which is canceled before arithmetic.

When K>0 and the original nonzero leading coefficient is restored, (5) must be zero. Substituting M=1-4m^2 yields exactly (R).

## 3. The formal solution space is at most a real line

For fixed real K>0 and integer m, the right side of (R) strictly increases with positive n. Hence at most one positive n can occur. If both reflection parts of a compatible formal jet were nonzero, each would have a leading degree satisfying (R). The leading harmonics for the two parities cannot have the same degree, by (4), which is a contradiction. Thus each nonzero jet has only the parity determined by its unique n.

If two compatible jets have the same leading coefficient, subtract them. A nonzero difference would have a larger least degree and would still satisfy the same equation and traces, contradicting uniqueness of n. Their difference is therefore the zero formal series. The complex dimension of the formal solution space is at most one. All coefficients of the equation and both traces are real in (x,y). After scaling a nonzero jet to have a real leading harmonic coefficient (using the real normalization of (4)), its imaginary part is another compatible jet with no leading term of that degree. The same argument makes that imaginary part identically zero as a formal series. This proves S(A) completely. No formal existence, convergence or actual singularity has been inferred from these necessary conditions.

## 4. From shared jets to actual full modes

The set F_K in S(B) is finite, since both 3m^2 and 6n^2 on the right side of (R) are nonnegative and n>=3. For m outside this set, J_m must be zero to all orders by the preceding argument and the real nonsingular gauge/map. Then the local three-dimensional lift

  H_m(rho,z,phi)=f_{j,m}(rho,z) exp(im phi)

is a Helmholtz solution on Omega_j, smooth to its sphere, with zero boundary trace and all ambient derivatives zero at any point of Gamma. This follows from the vanishing of every meridian derivative and from phi differentiation only multiplying by im. If it were nonzero, a nonzero real or imaginary component contradicts the full finite boundary-order lemma B supplied above. Hence f_{j,m} is actually zero on the connected meridian side. This holds for each integer m, not just for a finite truncation.

For an allowed m, if the common jet is flat the same reasoning applies. Otherwise section3 gives a constant complex phase beta such that the complete jet of exp(-i beta) f_{j,m} is real. The positive real gauge and the real analytic coordinate transformation preserve this assertion. Put h=Im(exp(-i beta) f_{j,m}); it is a real solution of (1), flat at (r0,0), zero on its sphere. The real Helmholtz lift h(rho,z) cos(m phi) on Omega_j is flat at a point of Gamma and has zero boundary trace. If h is nonzero, this lift is nonzero; lemma B rules that out. Thus f_{j,m} has constant phase on the actual local meridian side. Completeness of the Fourier basis, or uniqueness of Fourier coefficients in L2(S1), now gives the actual finite Fourier expansion of U_j at every meridian point. Smoothness permits differentiation. This proves S(B); it did not require reflecting a field through the sphere or summing formal series.

## 5. Physical equality supplies exactly the needed jets

Suppose for contradiction that the hypotheses in S(C) hold and the full far fields agree. The difference s1-s2 is outgoing outside an enclosing ball and has zero far field. To recall the precise elementary outgoing uniqueness fact used here: projecting an outgoing Helmholtz solution on a large sphere into all spherical harmonics gives radial factors a_lm h_l^(1)(kr); the independent angular far-field coefficients are nonzero constants times a_lm. Zero far field makes every a_lm zero. Completeness of spherical harmonics gives zero on the exterior of the ball. Interior unique continuation for the constant-coefficient Helmholtz equation then gives zero on the connected unbounded common exterior E. Thus U1=U2 there. These facts follow from separation of the radial Helmholtz ODE and analyticity of its solutions and do not identify fields in other common-exterior components.

Each physical U_j is smooth up to its C-infinity Dirichlet boundary. Locally this is the usual elliptic boundary regularity: flatten the smooth boundary, lift the smooth zero trace, and tangential difference quotients plus the equation successively control all normal derivatives; iteration gives H^s on smaller charts for every s and hence C-infinity. We use only this local regularity, not analyticity of the entire obstacle.

The hypotheses on T and one-sidedness make the local exterior side of each spherical band consistent around the connected circle. The intersection of these two sides is a single connected quadrant in the meridian disk, times S1, after the disk is sufficiently reduced. Both meridian circles are transverse at (r0,0). No other obstacle boundary is present in T. Consequently this local common exterior is a connected subset of G1 intersect G2. Accessibility Gamma subset closure(E) implies that it meets E, so it is wholly contained in E. Derivatives of U1,U2 agree at its interior points and, by one-sided smoothness, at their limiting points on Gamma to every order. Each full spherical band is zero for its own field. We may therefore apply the proved local statement (B).

This is the only use of the second actual physical wall. It supplies a complete independent trace constraint on the shared jet along the whole circle. A single critical circle, such as the one in phase034, supplies no such second line trace and is not covered by the conclusion.

## 6. Differential continuation of the local finite angular support

Let L=[a cross (x-o)] dot grad_x, the infinitesimal Euclidean rotation about the axis of centers. On T it is partial_phi. Its coefficients are globally polynomial and it commutes with Delta+k^2, because rotations are Euclidean isometries. This remains true on any open set: applying L differentiates a field locally, and does NOT require that the whole domain be preserved by rotations.

If F_K is empty, (B) makes U1 zero on an open subset of G1. Helmholtz unique continuation makes it zero throughout connected G1, contrary to U1=p+outgoing. Otherwise set

  P(s)=product_(m in F_K)(s-im).

The symmetric set F_K makes this a real monic polynomial. The actual local finite Fourier expansion shows P(L)U1=0 on Omega1. The expression P(L)U1 solves Helmholtz on all of connected G1, so it is zero throughout G1 by interior unique continuation. No rotational averaging of a field across a global obstacle is used.

We will need the following precise exterior estimate. If s is an outgoing smooth Helmholtz solution outside a ball, then for every fixed integer j>=0,

  L^j s(x)=O(1/|x-o|), uniformly in direction.        (6)

One direct proof uses the exterior Green representation on a sphere centered at o enclosing the obstacles. Its two fixed smooth Cauchy densities multiply Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|) and its normal derivative in y. The outgoing radiation condition eliminates the outer-sphere term, by the standard radial outgoing expansion just described. All finitely many angular L_x derivatives of these kernels are O(1/r), uniformly for bounded y and r=|x-o| tending to infinity. To see the bound without a loss from the coefficients of L, write x=o+r omega and |x-y|=r|omega-(y-o)/r|. Any positive angular derivative of this distance is O(1), while the distance itself is comparable to r; the same holds after any fixed number of angular or bounded y derivatives. The product/chain rules give the asserted kernel bound, and differentiation under the fixed-sphere integral proves (6). This also proves the ordinary O(1/r) decay used below. Only decay, not any global boundary trace of a differentiated field, is required.

Write U1=p+s1 in the identity P(L)U1=0. By (6), P(L)p=O(1/r) at infinity. But

  Lp=ik b(x)p, b(x)=[a cross (x-o)] dot d.

For a monic polynomial of degree N>=1, P(L)p is p times a polynomial in x-o of degree at most N, with leading term (ik b(x))^N. This follows by induction: differentiating a polynomial by L preserves its degree, whereas multiplication by the nonzero linear b raises it by one. If d is not parallel to a, then b is a nonzero real linear form. Along a ray where b is nonzero, the leading term grows as r^N. Since |p|=1 for real x, this contradicts the O(1/r) bound. Thus d must be parallel to a.

In that case Lp=0 and P(L)p=P(0)p. The same bound forces P(0)=0, hence 0 in F_K. The remaining nonzero modes can be eliminated by the real polynomial

  Q(s)=product_(m>0, m in F_K)(s^2+m^2)/m^2,

with empty product1. It satisfies Q(0)=1 and Q(im)=0 for every nonzero m in F_K. Define the global differentiated field V=Q(L)U1 on G1. It is Helmholtz there and equals p+O(1/r) at infinity by (6). On Omega1 it is exactly the zeroth local Fourier coefficient f_10.

If f_10 vanishes, unique continuation makes V vanish everywhere, impossible for p+O(1/r). If it does not vanish, the actual constant-phase conclusion in (B) implies Im(exp(-i beta)V)=0 on Omega1 for some constant beta. This real Helmholtz solution must then vanish everywhere in connected G1. Along the ray x=o+r d outside an enclosing ball, however,

  Im(exp(-i beta)V(x))=sin(kr+k o dot d-beta)+O(1/r).

Choose a sequence of positive r tending to infinity on which the sine is1. This is a contradiction. We have used the exact incoming coefficient one; multiplying by the nonzero constant exp(ik o dot d) only shifts this displayed phase. There is no change of incidence and no assumption of global axial symmetry or a new physical boundary condition on V.

## 7. Main physical conclusion and limitation

The contradictions in section6 prove exactly S(C). All original geometric freedom outside the specified full-circle spherical bands is retained, as are outgoing radiation and both whole obstacle Dirichlet traces. No field has been equated in a bounded inaccessible cavity. There is no arbitrary prescribed load, finite-mode substitute for the outgoing field, or source deletion in this proof: finite local support is a derived consequence of the two actual wall constraints and the all-n identity.

This does not establish the complete original alternative. The first unsupported transfer would be to assert that an arbitrary exposed contact of a same-data pair supplies these full spherical bands. Neither the structural theorem from phase033 nor the critical-circle countertest from phase034 does that. Separated nested ambiguity is also unaffected. No existence or impossibility for those remaining configurations is asserted.

## 8. Primary-source grounding, exact relation to antecedents, reproduction

Cao, Diao, Liu and Zou, On nodal and generalized singular structures of Laplacian eigenfunctions and applications in R3, arXiv:1909.10174, Definition1.1 and Theorem2.7/proof, was read in complete relevant context from the full extracted primary PDF preserved in downloads/CDLZ.pdf and CDLZ.txt. Their nodal cells are interior flat planar cells extended inside the equation domain; their theorem assumes the angle alpha*pi avoids q*pi/p for every p<=N-1 and forces vanishing to order at least N, using determinants -2i sin(m alpha*pi). It is context only, NOT an imported theorem here: our angle is resonant, the physical fields initially lie on one-sided exterior domains, and the conformal equation has the nonconstant potential retained in (3). Its flat-constant-coefficient theorem cannot replace sections1--6. The complete finite-boundary-order proof B is included, rather than importing an unavailable theorem or old verdict.

Phase014's author EX calculated four leading orders at the exceptional equal-radius plus-distance contact and retained tangential amplitude derivatives. Those finite calculations are not premises of (5). The exact symbolic identity here covers arbitrary least n, and the complete-circle integer Fourier condition is then used in an actual global incoming-plane contradiction. The added full-circle band hypothesis must not be silently removed when comparing conclusions. Phase034's critical-circle example has only one actual wall locally and does not contradict the two-wall result.

Reproduce the sole new computational claim by putting the appended alg.py and check.py in one directory and running the installed standard-library Python on check.py. It uses exact Fraction rational functions; no installation, floating point, packages, cutoff limit, root finder or extrapolation is needed. The output must equal the included check.json mathematical fields. The procedure overwrites only its own check.json in a reproduction directory; all original submitted source/output bytes remain preserved. No Lean/Horizon formalization or original-goal final audit is claimed.


## Complete certificate alg.py

```python
from fractions import Fraction as F
from pathlib import Path
import json
p=Path(__file__).resolve().parent

def trim(a):
 a=list(a)
 while len(a)>1 and a[-1]==0:a.pop()
 return tuple(a)
def pa(a,b):return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def pn(a):return tuple(-x for x in a)
def pm(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return trim(c)
def divmodp(a,b):
 a=list(trim(a));b=trim(b);q=[F(0)]*max(1,len(a)-len(b)+1)
 while len(a)>=len(b) and any(a):
  j=len(a)-len(b);v=a[-1]/b[-1];q[j]+=v
  for i,x in enumerate(b):a[i+j]-=v*x
  a=list(trim(a))
 return trim(q),trim(a)
def gcd(a,b):
 while any(b):a,b=b,divmodp(a,b)[1]
 return tuple(x/a[-1] for x in a)
class R:
 def __init__(self,a=0,b=1):
  a=trim(tuple(map(F,a)) if isinstance(a,(list,tuple)) else (F(a),))
  b=trim(tuple(map(F,b)) if isinstance(b,(list,tuple)) else (F(b),))
  assert any(b)
  g=gcd(a,b);a,ra=divmodp(a,g);b,rb=divmodp(b,g);assert not any(ra) and not any(rb)
  lead=b[-1];self.a=tuple(x/lead for x in a);self.b=tuple(x/lead for x in b)
 def __bool__(self):return any(self.a)
 def __add__(a,b):
  if not isinstance(b,R):b=R(b)
  return R(pa(pm(a.a,b.b),pm(b.a,a.b)),pm(a.b,b.b))
 __radd__=__add__
 def __neg__(a):return R(pn(a.a),a.b)
 def __sub__(a,b):return a+-b
 def __mul__(a,b):
  if not isinstance(b,R):b=R(b)
  return R(pm(a.a,b.a),pm(a.b,b.b))
 __rmul__=__mul__
 def __truediv__(a,b):
  if not isinstance(b,R):b=R(b)
  return R(pm(a.a,b.b),pm(a.b,b.a))
 def out(a):return {'num':[str(x) for x in a.a],'den':[str(x) for x in a.b]}
 def eval(a,n):
  return sum(x*F(n)**j for j,x in enumerate(a.a))/sum(x*F(n)**j for j,x in enumerate(a.b))
def add(d,key,v):
 if v:
  d[key]=d.get(key,R())+v
  if not d[key]:del d[key]
def sin_norm(delta,stage):
 # sin(delta*pi/6), dividing by sqrt(3)/2 for even stage.
 assert (delta-stage)%2==0
 delta%=12
 if stage%2:return {1:F(1,2),3:F(1),5:F(1,2),7:F(-1,2),9:F(-1),11:F(-1,2)}[delta]
 return {0:F(0),2:F(1),4:F(1),6:F(0),8:F(-1),10:F(-1)}[delta]

def run():
 # Branch monomials z^(n+a) zbar^b plus epsilon times the reflected monomial.
 # key(a,b,h,j) carries K^h M^j with coefficient rational in symbolic n.
 Q={0:{(0,0,0,0):R(1)}}; stages=[]
 for degree in range(1,7):
  part={}
  for prev,terms in Q.items():
   vd=degree-2-prev
   if vd<0:continue
   for a0 in range(vd+1):
    b0=vd-a0
    vs=[(1,0,F((a0+1)*(b0+1)))]
    if a0==b0:vs.append((0,1,F(a0+1)))
    for (a,b,h,j),v in terms.items():
     aa=a+a0+1;bb=b+b0+1
     for dh,dj,f in vs:add(part,(aa,bb,h+dh,j+dj),-v*f/R([4*bb*aa,4*bb]))
  trace={}
  for (a,b,h,j),v in part.items():add(trace,(h,j),v*sin_norm(a-b,degree))
  stages.append({'increment':degree,'trace':{str(k):v.out() for k,v in sorted(trace.items())}})
  if degree<6:
   sn=sin_norm(degree,degree)
   for (h,j),v in trace.items():add(part,(degree,0,h,j),-v/sn)
   Q[degree]=part
  else:
   return trace,stages

```

## Complete certificate check.py

```python
import sys
sys.dont_write_bytecode=True
from alg import *
trace,stages=run()
den=R([40,78,49,12,1]); fac=R([0,1])/(16*den)
expected={(1,0):fac*R([-168,-144,-24]),(1,1):3*fac,(2,0):4*fac}
assert set(trace)==set(expected)
for key in trace:assert not (trace[key]-expected[key])
factors=R([1,1])*R([2,1])*R([4,1])*R([5,1])
assert not (den-factors)
out={'status':'EXACT_RATIONAL_FUNCTION_IDENTITIES_VERIFIED','formal_variables':['n','K','M'],'all_n_not_interpolation':True,'trace':'n*K*(4*K+3*M-24*n^2-144*n-168)/(16*(n+1)*(n+2)*(n+4)*(n+5))','n_domain':'positive multiples of3','K_domain':'K>0','mode_M':'1-4*m^2, m integer','necessary_relation':'K=3*m^2+6*n^2+36*n+165/4','equivalence':'nonzero leading coefficient times trace is zero','coefficient_identities':{str(k):v.out() for k,v in sorted(trace.items())},'finite_stages':'increments1 through6, with arbitrary symbolic n; no discarded same-parity free coefficient before n+6'}
(p/'check.json').write_bytes(json.dumps(out,indent=2).encode());print(json.dumps(out,indent=2))

```

## Complete certificate check.json

```json
{
  "status": "EXACT_RATIONAL_FUNCTION_IDENTITIES_VERIFIED",
  "formal_variables": [
    "n",
    "K",
    "M"
  ],
  "all_n_not_interpolation": true,
  "trace": "n*K*(4*K+3*M-24*n^2-144*n-168)/(16*(n+1)*(n+2)*(n+4)*(n+5))",
  "n_domain": "positive multiples of3",
  "K_domain": "K>0",
  "mode_M": "1-4*m^2, m integer",
  "necessary_relation": "K=3*m^2+6*n^2+36*n+165/4",
  "equivalence": "nonzero leading coefficient times trace is zero",
  "coefficient_identities": {
    "(1, 0)": {
      "num": [
        "0",
        "-21/2",
        "-9",
        "-3/2"
      ],
      "den": [
        "40",
        "78",
        "49",
        "12",
        "1"
      ]
    },
    "(1, 1)": {
      "num": [
        "0",
        "3/16"
      ],
      "den": [
        "40",
        "78",
        "49",
        "12",
        "1"
      ]
    },
    "(2, 0)": {
      "num": [
        "0",
        "1/4"
      ],
      "den": [
        "40",
        "78",
        "49",
        "12",
        "1"
      ]
    }
  },
  "finite_stages": "increments1 through6, with arbitrary symbolic n; no discarded same-parity free coefficient before n+6"
}
```

<!-- END H.P -->

## H.R — C046 complete actual original response

<!-- BEGIN H.R -->
{
  "statement": "# A complete-circle spherical-contact exclusion for the original plane\n\nThis is a scoped contact theorem, not full original-class injectivity. Fix the original k>0 and d in S^2 and the coefficient-one plane p(x)=exp(ik d dot x).\n\n(A) For K>0 and an integer m, put M=1-4m^2. Consider formal complex Taylor series v(x,y) at (0,0), w=x+iy, satisfying\n\n  (Delta_w+V)v=0,\n  V=K/((1-w)^2(1-wbar)^2)+M/(1-wwbar)^2,\n\nand having identically zero formal traces on the two real lines y=+x/sqrt(3) and y=-x/sqrt(3). Every nonzero such series has least degree n in 3N_{>0} and necessarily\n\n  K=3m^2+6n^2+36n+165/4.                         (R)\n\nFor fixed K,m this space of formal series has complex dimension at most one and is spanned, if nonzero, by a series real in the real variables x,y. No convergence or existence of a nonzero formal series is asserted. The signed sixth-increment resonance is the exact rational-function identity\n\n  nK(4K+3M-24n^2-144n-168)/[16(n+1)(n+2)(n+4)(n+5)].\n\n(B) Let two equal spheres of radius R>0 have centers o +/- (sqrt(3)R/2)a, with |a|=1, and intersection circle Gamma. In cylindrical coordinates (rho,z,phi) about the oriented line through o in direction a, Gamma is rho=R/2,z=0. Let T be a sufficiently small full rotation-invariant tubular neighborhood of Gamma. Choose either one-sided region Omega_j in T bounded by sphere j. Let U_j be complex Helmholtz solutions smooth up to their respective spherical bands, zero on those bands, with all their one-sided ambient jets agreeing at every point of Gamma. Define their full azimuthal Fourier coefficients f_{j,m}(rho,z) on Omega_j. Each coefficient with m outside the finite set\n\n  F_K={m in Z: there exists n in 3N_{>0} satisfying (R)}, K=(kR)^2,\n\nvanishes on its connected meridian neighborhood. Each nonzero f_{j,m} is a constant complex multiple of a real function there. Thus each U_j is an actual finite Fourier sum on its own one-sided tube. This does not assume that the fields or their domains are globally rotation-invariant.\n\n(C) Let D1,D2 be original admissible bounded open one-sided C-infinity obstacles, with connected exteriors and their actual outgoing sound-soft solutions U_j=p+s_j. Suppose there are spheres and a full tubular neighborhood T as in (B) such that\n\n  boundary(D_j) intersect T = sphere_j intersect T,\n\nwith the usual one-sided obstacle property there. Suppose also that every point of Gamma lies in the closure of the unbounded component E of R^3 minus closure(D1 union D2). Then the two complete complex far fields cannot be equal. This holds for every original k,d, every R>0, either consistent local side of either sphere, and arbitrary admissible geometry and components outside T.\n\nThe full-circle spherical-band and accessibility conditions in (C) are genuine hypotheses. No assertion is made for merely a small spherical arc, arbitrary nonspherical contact circles, inaccessible cavities, or separated nested walls. No original admissible counterpair or full-class uniqueness theorem is asserted.\n",
  "verification_report": {
    "summary": "The submitted proof is correct for the scoped statements (A)–(C). Sequential verification found no critical errors or gaps. The finite boundary-order lemma, Fourier and conformal reductions, parity recurrence, formal dimension bound, passage from jets to actual modes, accessibility argument, and both incident-plane contradictions are valid. The signed sixth-increment identity was reproduced using exact rational arithmetic and independently reconstructed symbolically for arbitrary n; additional unpaired-monomial checks confirmed the small-degree cases. The contextual citation was checked against the [primary arXiv source](https://arxiv.org/pdf/1909.10174) and is not used as an imported theorem. No unsupported implication remains within the stated scope. This acceptance does not establish full original-class injectivity, existence or convergence of nonzero formal solutions, or conclusions without the full-circle and accessibility hypotheses.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": "",
  "endpoint": "http://127.0.0.1:8092/verify"
}
<!-- END H.R -->

## H.V — C046 complete original root review

<!-- BEGIN H.V -->
# Verification result

Run: `20260917T170524Z_e73f5c11d6f8`  
RH_MODE: `AUDIT_RH`  
Terminal verdict: `PROVED`, restricted to the submitted statements S(A)-(C).  
Verification JSON verdict: `correct`.

The complete submitted proof passes the strict check: zero critical errors and zero gaps. The root verifier reconstructed the proof in written order and reconciled two separately scoped mathematical audits. The computational assertion was reproduced exactly and independently reconstructed for symbolic n. Agreement among reviewers alone is not evidence for this verdict.

## Statement and hypotheses

The frozen statement is the full statement in [prompt.md](prompt.md). S(A) concerns formal complex Taylor series for the exact supplied potential, K>0, integer m, and both complete formal line traces. It asserts only necessary resonance and dimension/reality conclusions. S(B) retains the equal spherical bands, full rotation-invariant local tube, either one-sided choice, smooth zero-trace Helmholtz fields and all-order matching ambient jets on the complete circle. S(C) retains the original k>0, unit d, coefficient-one incident plane, actual outgoing sound-soft fields, bounded smooth one-sided obstacles with connected exteriors, and accessibility from the unbounded common exterior.

## Dependencies and evidence

- [Sequential checks](statement_checks.json) contain 17 ordered records covering the assumptions, boundary lemma, sections 1-8 and appended source.
- [Formal audit](formal_audit/RESULT.md) checks the reduction, parity, complete recurrence, exact identity, formal dimension and real generator.
- [Analytic audit](analytic_audit/RESULT.md) independently derives the boundary lemma and checks the conditional implications from A through B and C.
- [Reference check](reference_checks.json) records the required theorem-search-first sequence and source-context comparison.
- [Dependency graph](DEPENDENCY_GRAPH.mmd) records the scoped proof chain. The contextual paper is deliberately not a mathematical premise.

## Proof and computation

The boundary lemma passes with the displayed plus sign of B in the weighted Rellich formula. The shifted center supplies the needed sign on the entire used radius interval. Pointwise weight inequalities have the correct directions, and the dyadic iteration gives a fixed finite power lower bound contradicting a flat smooth boundary jet. The Helmholtz-to-harmonic lift uses exp(kt), with the correct sign.

The Fourier equation retains -m^2/rho^2. The positive real gauge and conformal map give exactly the stated nonconstant potential and the two lines, without extending a physical field through its boundary. Both parity components satisfy the formal conditions. The recurrence accounts for all same-parity harmonic freedom through increment five, and no opposite-parity parameter is discarded. Coincident paired monomials at small n are counted additively.

The exact signed obstruction is

```text
n*K*(4*K+3*M-24*n^2-144*n-168)
--------------------------------------------------
16*(n+1)*(n+2)*(n+4)*(n+5).
```

The supplied [alg.py](formal_audit/alg.py) and [check.py](formal_audit/check.py) reproduced [check.json](formal_audit/check.json); the raw output is [submitted_reproduction.log](formal_audit/submitted_reproduction.log). A separate [implementation](formal_audit/independent_audit.py), using factored denominators, lcm and synthetic division instead of the submitted polynomial gcd, obtained the same all-n rational functions. Its [output](formal_audit/independent_check.json) and [raw log](formal_audit/independent_reproduction.log) also record exact unpaired-monomial checks for n=3,6,9,12,15,18. Those finite checks audit overlap/parity behavior; the all-n proof is the symbolic identity.

All specialization denominators are nonzero for positive n. K>0 allows cancellation of nK. Substitution M=1-4m^2 gives exactly relation (R). Strict monotonicity of its right side in positive n then proves the at-most-one-dimensional complex solution space and its real generator, without formal existence or convergence.

For actual modes, flat meridian jets lift to flat boundary jets of real Helmholtz components; the proved finite-order lemma makes those modes vanish. The same argument removes the imaginary part after a constant phase rotation. Full-circle Fourier uniqueness gives actual finite sums.

Far-field equality yields equality on the unbounded common exterior. The transverse local sides have a connected common quadrant times the full circle, and accessibility puts that quadrant in the same exterior component. Smooth one-sided limits give all required matching jets. The rotation generator commutes with Helmholtz as a local differential operator on an arbitrary exterior domain. Finite local angular support therefore continues as P(L)U=0 throughout the connected exterior. Its action on the outgoing field remains O(1/r) by the fixed-sphere Green representation. Nonparallel incidence contradicts the polynomial leading term of P(L)p. Parallel incidence reduces to the zeroth mode, whose constant phase contradicts the oscillating coefficient-one plane at infinity.

## Reference boundary

The required arXiv theorem search returned related results but no exact match for the cited theorem. This was treated as a retrieval miss. Built-in web search then located the [primary PDF](https://arxiv.org/pdf/1909.10174), preserved in [references/CDLZ_1909.10174.pdf](references/CDLZ_1909.10174.pdf). Definition 1.1, the angle quantifiers in Theorem 2.7 and its determinant agree with the contextual description. The paper's interior planar setting and its own vanishing-order convention are not substituted for the formal Taylor-degree argument here.

## First unproved or false line and scope

There is no first unproved or false deduction within S(A)-(C). The statement makes no existence or convergence claim for nonzero formal series, and no such claim is needed.

The prospective transfer from arbitrary same-data contact to these complete spherical bands is outside the statement and remains unsupported; it is not used. This audit does not settle the original full injectivity problem, partial spherical arcs, nonspherical contacts, inaccessible cavities or separated nested configurations. It does not claim Lean/Horizon formalization or amend canonical project state.

## Reproducibility

Read the preserved prompt in mathematical order and the 17 sequential records. From the `formal_audit` directory, use the already installed interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B check.py
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B independent_audit.py
```

Both certificate runs returned exit code zero. These scripts write only their own output JSON in that directory. Copy the scripts to a separate local reproduction directory if preserving existing output bytes is desired. No installation or additional package is required.

All new artifacts reside inside this isolated verification workspace. The root [checksum manifest](CHECKSUMS.sha256) covers the stable run artifacts, excluding itself and the harness-owned live `log.md`. Memory channels remain under `memory/20260917T170524Z_e73f5c11d6f8/`.

<!-- END H.V -->

Source-block notation is local to each block: STATEMENT.md in G.P means
G.S, its equation numbers refer to G.S/G.P, and its enclosing-material
radius R is R_env of the new statement. Its old A remains the old
two-field bound; the main proof re-derives/applies the individual
estimates using A1 and never invokes G.S as a weakened two-field theorem.
P in the C046 source means that original proof, while P(Z) in the
mathematical formulas is the explicitly defined polynomial operator.
These are naming clarifications only.

## G.S — Exact global module statement inside native ab6f20c968358530

<!-- BEGIN G.S -->
# Complete propagation and outgoing-tail budget for the original plane

Worker: stage11r2b. Execution backend: PHAROS.
Status: **AUTHOR_UNVERIFIED. No native gate was authorized or called.**

This is one integrated proposed transfer theorem. Its local observations
are hypotheses. The earlier X_LOCAL_OBSERVATION_STABILITY candidate is
not a predecessor and is not used in the proof.

## Fixed operators, fields, geometry, and the sole forward input

Fix \(k>0\), \(d\in\mathbb S^2\), a point \(o\in\mathbb R^3\), a unit
axis \(a\), and the coefficient-one plane \(p(x)=e^{ikd\cdot x}\).
Keep these fixed. Let \(R_{\rm ref}>0\) be the C046 reference wall
radius, put \(K=(kR_{\rm ref})^2\), and define
\[
 F_K=\{m\in\mathbb Z:K=3m^2+6n^2+36n+165/4
                   \text{ for some }n\in3\mathbb N_{>0}\},
\]
\[
 Z=[a\times(x-o)]\cdot\nabla,\qquad
 P(t)=\prod_{m\in F_K}(t-im),\qquad
 Q(t)=\prod_{\substack{m>0\\m\in F_K}}\frac{t^2+m^2}{m^2}.
 \tag{1}
\]
The set is finite and symmetric; the polynomials are real, empty
products equal one, and \(Q(0)=1\). All operators below are in the
original physical coordinates.

Fix also \(R>0\). For \(j=1,2\), let \(D_j\) be a nonempty bounded open
subset of \(\mathbb R^3\), with its complete smooth embedded one-sided
boundary and \(\overline{D_j}\subset B_R(o)\), and let
\(G_j=\mathbb R^3\setminus\overline{D_j}\) be its own fluid domain.
Assume \(G_j\) is connected. The original CB class additionally
requires each material and complete boundary to be connected.
The analytic transfer itself needs only the domains, corridors, and
fields specified here, not material or boundary connectedness. Let
\[
 U_j=p+s_j,\qquad (\Delta+k^2)U_j=0\quad\hbox{in }G_j.
 \tag{2}
\]
The fields are locally \(H^1\); each \(s_j\) is the complete outgoing
field. Concretely, the outgoing conditions used are
\(s_j=O(|x-o|^{-1})\) and
\((\partial_{|x-o|}-ik)s_j=o(|x-o|^{-1})\), uniformly in direction.
Actual sound-soft fields with the stated FF4 convention satisfy these
conditions. They retain their complete original walls and responses.
No equality of the two fields, or extra boundary condition for their
derivatives, is needed by this transfer theorem.

Choose the following data before making a matching assumption:
\[
 r>0,\quad b>R+64r,\quad S\ge b,\quad N\in\mathbb N_0,\quad
 e\in\mathbb S^2,\quad c_*\in\mathbb R^3,
 \qquad c_b=o+be.
\]
Let \(W\) be a fixed bounded open set with
\(\overline W\subset G_1\cap G_2\) and
\(\overline{B_r(c_*)}\subset W\). For each \(j\) require a chain
\[
 c_{j,0}=c_*,\ldots,c_{j,n_j}=c_b,\quad n_j\le N,\quad
 |c_{j,l+1}-c_{j,l}|\le r,\quad |c_{j,l}-o|\le S,
 \tag{3}
\]
\[
 \operatorname{dist}(c_{j,l},\overline{D_j})\ge17r.
 \tag{4}
\]
Thus the buffered balls have radius \(16r\) and clearance at least
\(r\) from every part of the actual own material; consecutive
radius-\(r\) balls overlap in a ball of radius at least \(r/2\).
The chain for \(G_j\) is not asserted to lie in the other configuration's
fluid. If clearance from both configurations is desired, impose (4)
with their union; that stronger class also satisfies the theorem.

Put
\[
 {\cal C}_b=\{b-32r<|x-o|<b+32r\}.
\]
Specify finite open own-fluid norm regions \({\cal K}_j\), with
\[
 {\cal C}_b\ \cup\!
 \bigcup_{l=0}^{n_j}B_{16r}(c_{j,l})
 \ \subset {\cal K}_j\subset G_j\cap B_{S+32r}(o).
 \tag{5}
\]
One may take the union on the left, or prescribe larger regions,
including the complete local sides needed by a later local estimate.
No boundary regularity of these artificial norm regions is required.
The sole forward hypothesis is an independently supplied number
\[
 A\ge1,\qquad
 \sum_{j=1}^2\|U_j\|_{H^1({\cal K}_j)}\le A,\qquad
 \|v\|_{H^1(V)}^2=\int_V(|v|^2+|\nabla v|^2).
 \tag{6}
\]
It must bound both complete coefficient-one forward solutions without
using far-field matching or a second zero wall to obtain the bound.
No high derivative, exterior tail, source-image distance, or freely
renormalized amplitude is part of (6). Existence of such an independently
usable bound on general CB classes is not asserted.

## Constants determined by these inputs

The following definitions make every constant independent of the
unknown fields. Their finiteness and all estimates are proved in
PROOF.md.
Once the displayed fixed parameters and the independent bound \(A\)
are fixed, the estimates and thresholds are uniform over all obstacle
pairs, chains, and norm regions satisfying (2)--(6). Their constants
use only the declared chain bounds, not the individual center
locations or an unrecorded regularity constant of a physical wall.

Let \({\cal P}_1(z,\zeta)=(1-|z|^2)/
(|\mathbb S^3||z-\zeta|^4)\) be the unit four-dimensional Poisson
kernel. For a three-dimensional multiindex \(\alpha\), set
\[
 c_\alpha=\sqrt{2|\mathbb S^3|}\,2^{|\alpha|+3/2}
       \max_{\zeta\in\mathbb S^3}
       |\partial_z^{(\alpha,0)}{\cal P}_1(0,\zeta)|,
\]
\[
 E_q(k,t)=\sqrt2 e^{kt}
       \sum_{|\alpha|\le q}c_\alpha t^{-|\alpha|-3/2},
 \qquad c_3=2e^{8kr},\qquad H=c_3^{3/2},\qquad
 V_8=|B_{8r}(0)|.
 \tag{7}
\]
For \(T=P,Q\), write its finite differential expansion as
\(T(Z)=\sum_{|\alpha|\le m_T}a_{T,\alpha}(x)\partial^\alpha\),
where \(m_T=\deg T\), and put
\[
 A_T(B)=\sum_{|\alpha|\le m_T}
       \max_{|x-o|\le B}|a_{T,\alpha}(x)|,\qquad
 D_T=\max\{1,V_8^{1/2}A_T(S+8r)E_{m_T}(k,4r)\}.
 \tag{8}
\]

For the full outgoing bound define
\[
 \rho=b-24r,\qquad r_*=b-16r,\qquad
 C_{\rm cau}=2(4\pi\rho^2)^{1/2}
              [E_1(k,4r)+1+k].
 \tag{9}
\]
For \(0\le t\le r_*^{-1}\), \(\theta\in\mathbb S^2\), and \(y\) near
\(S_\rho(o)\), let \(\eta=y-o\) and define the explicit smooth kernel
\[
 g=(1-2t\theta\cdot\eta+t^2|\eta|^2)^{1/2},\qquad
 {\cal A}(t,\theta,y)=
 \frac{1}{4\pi g}
 \exp\left(ik\,\frac{-2\theta\cdot\eta+t|\eta|^2}{g+1}\right).
 \tag{10}
\]
This formula includes \(t=0\). Let \(\nu_y=(y-o)/\rho\) on the source
sphere, and let \(Z_y=[a\times(y-o)]\cdot\nabla_y\). Set
\[
 G_T=\max_{\substack{0\le t\le1/r_*\\\theta\in\mathbb S^2}}
 \left[
 \|T(-Z_y){\cal A}(t,\theta,\cdot)\|_{L^2(S_\rho)}
 +\|T(-Z_y)\partial_{\nu_y}{\cal A}(t,\theta,\cdot)\|_{L^2(S_\rho)}
 \right],\qquad T_T=C_{\rm cau}G_T.
 \tag{11}
\]
The normal derivative is the radial derivative in a neighborhood of
the sphere. These are maxima of a known kernel on compact parameter
sets, not unknown solution norms. In particular they retain all
angular modes.

Let
\[
 N_0=N+\lceil\pi b/r\rceil+2,\quad \theta_0=3^{-N_0},\quad
 C_\Lambda=k+1+b^{-1},
\]
\[
 C_P=\max\{1,(4\pi b^2)^{1/2}(1+C_\Lambda)
                         E_1(k,r)H D_P\}.
 \tag{12}
\]
For the axial branch also let
\[
 D_Q^{\rm ext}=V_8^{1/2}\left(1+\frac{T_Q}{b-8r}\right),\qquad
 M_Q=\max\{D_Q,D_Q^{\rm ext},1\},\qquad
 C_Q=\max\{1,E_0(k,r)H M_Q\},
 \tag{13}
\]
and, for \(L\ge2b\), define
\[
 N_L=N_0+\left\lceil\frac{2L-b}{r}\right\rceil+2,\qquad
 \theta_L=3^{-N_L},\qquad
 {\cal A}_L=\{L<|x-o|<2L\},\qquad
 \|v\|_{{\rm av},{\cal A}_L}=|{\cal A}_L|^{-1/2}\|v\|_{L^2({\cal A}_L)}.
 \tag{14}
\]
The constants \(D_T,T_T,C_P,C_Q\) do not depend on \(L\).
The deterioration caused by propagation to larger \(L\) is explicitly
retained in \(\theta_L\).

## Integrated transfer theorem

**Full outgoing and derivative budget.** For \(T=P,Q\), both complete
scattered fields obey
\[
 |T(Z)s_j(x)|\le\frac{T_T A}{|x-o|}
       \quad (|x-o|\ge r_*).
 \tag{15}
\]
Each \(T(Z)s_j\) is outgoing. In particular
\[
 \|Q(Z)s_j\|_{{\rm av},{\cal A}_L}\le \frac{T_Q}{L}A.
 \tag{16}
\]
The proof derives (15) from (6) and the complete Cauchy data on
\(S_\rho\), including every fixed rotation derivative in \(T\).
No far-field truncation or local-\(W\)-to-tail assertion is used.

**The \(P\) comparison.** On \(S_b(o)\) define the complete outgoing
Dirichlet-to-Neumann operator by its multipliers
\[
 \Lambda_b^{\rm out}Y_{\ell m}^b
       =\lambda_\ell Y_{\ell m}^b,\qquad
 \lambda_\ell=k\,\frac{h_\ell^{(1)\prime}(kb)}{h_\ell^{(1)}(kb)},
 \quad \ell=0,1,\ldots,\quad -\ell\le m\le\ell.
 \tag{17}
\]
Here \(Y_{\ell m}^b\) are orthonormal for ordinary area on \(S_b\),
and \(h_\ell^{(1)}\) is the outgoing spherical Hankel function.
Use the exact spectral Sobolev norms
\[
 \|f\|_{H^s(S_b)}^2=
 \sum_{\ell,m}(1+\ell(\ell+1)/b^2)^s|f_{\ell m}|^2.
 \tag{18}
\]
Then \(\|\Lambda_b^{\rm out}\|_{H^{1/2}\to H^{-1/2}}\le C_\Lambda\).
Write \({\cal B}_b v=\partial_r v|_{S_b}
-\Lambda_b^{\rm out}(v|_{S_b})\).

Suppose \(P(Z)p\ne0\), and let \(\varepsilon_P\ge0\) be an upper bound
for the actual local observations:
\[
 \max_j\|P(Z)U_j\|_{H^1(W)}\le\varepsilon_P.
 \tag{19}
\]
Set \(t_P=\min\{\varepsilon_P/A,1\}\). The full cancellation and
propagation estimates give
\[
 {\cal B}_b(P(Z)U_j)={\cal B}_b(P(Z)p),\qquad
 0<b_P:=\|{\cal B}_b(P(Z)p)\|_{H^{-1/2}(S_b)}
       \le C_P A\,t_P^{\theta_0}.
 \tag{20}
\]
The number \(b_P\) is determined solely by the known plane, operator,
and sphere. The condition \(P(Z)p\ne0\) always holds when \(d\) is
not parallel to \(a\); it also holds for axial incidence when
\(0\notin F_K\), including \(F_K=\varnothing\).
Consequently no fields satisfying all these hypotheses can have
\[
 \varepsilon_P\le
 \varepsilon_P^*
 :=A\min\left\{1,\left(\frac{b_P}{2C_PA}\right)^{1/\theta_0}\right\}>0.
 \tag{21}
\]

**The exceptional axial \(Q\) comparison.** Suppose
\(d\parallel a\) and \(0\in F_K\). Then \(P(Z)p=0\) and \(Q(Z)p=p\).
Let \(\varepsilon_Q\ge0\). Suppose there is ONE spatially constant
\(\beta\in\mathbb R/(\pi\mathbb Z)\), common to both fields, such that
\[
 \max_j\|\operatorname{Im}(e^{-i\beta}Q(Z)U_j)\|_{H^1(W)}
       \le\varepsilon_Q.
 \tag{22}
\]
If \(\varepsilon_Q\) is defined by minimizing this expression over
\(\beta\), the minimum is attained. Fix one representative once.
For \(t_Q=\min\{\varepsilon_Q/A,1\}\) and every \(L\ge2b\),
\[
 \|\operatorname{Im}(e^{-i\beta}Q(Z)U_j)\|_{{\rm av},{\cal A}_L}
       \le C_Q A\,t_Q^{\theta_L},
 \tag{23}
\]
\[
 0<b_{\rm ph}(L)
 :=\min_{\gamma\in\mathbb R/(\pi\mathbb Z)}
       \|\sin(kd\cdot x-\gamma)\|_{{\rm av},{\cal A}_L}
 \le C_Q A\,t_Q^{\theta_L}+\frac{T_Q A}{L}.
 \tag{24}
\]
For \(t=2kL\), its known-plane value is
\[
 b_{\rm ph}(L)^2=\frac{1-|J(t)|}{2},\qquad
 J(t)=\frac{3[\sin(2t)-2t\cos(2t)-\sin t+t\cos t]}{7t^3}.
 \tag{25}
\]
In particular \(b_{\rm ph}(L)\ge1/2\) for \(L\ge k^{-1}\).
Choose, in this order,
\[
 L_*=\max\{2b,k^{-1},8T_QA\},\qquad
 \theta_*=\theta_{L_*},\qquad
 \varepsilon_Q^*
       =A(4C_QA)^{-1/\theta_*}>0.
 \tag{26}
\]
No fields satisfying the hypotheses can have
\(\varepsilon_Q\le\varepsilon_Q^*\): the right side of (24) is then
at most \(3/8\), while its left side is at least \(1/2\).
The same \(\beta\) is used from \(W\) to the last annulus.
No outgoing cancellation is applied to an imaginary part.

The comparisons exclude the simultaneous stated inputs; they do not
assert those inputs for every original CB pair. They introduce no
physical incident direction, frequency, or measurement. The constants
may be extremely unfavorable, particularly after the axial choice of
\(L_*\), but are all fixed before testing the local error.

RESULT.md describes precisely how an eventual accepted local modulus
could supply (19) or (22), and which original-CB obligations remain.
<!-- END G.S -->

## G.P — Exact global module proof inside native ab6f20c968358530

<!-- BEGIN G.P -->
# Proof of the integrated transfer theorem

**AUTHOR_UNVERIFIED.** All new claims below are internal steps in this
one candidate. No unverified local-stability result is invoked and no
new fact has been submitted.

Use the definitions in STATEMENT.md. A radius without an indicated
center is centered at \(o\), except for the balls in a chain.
The bound defining \(F_K\) bounds both \(m^2\) and \(n^2\), hence makes
the set finite; its dependence on \(m^2\) makes it symmetric.
Pairing \(m\) and \(-m\) gives the real factors \(t^2+m^2\) in \(P\),
with a possible additional factor \(t\); the printed \(Q\) is real
and has \(Q(0)=1\).

## 1. Interior derivatives with only a baseline field norm

Let \(v\in H^1(B_t(c))\) solve \((\Delta+k^2)v=0\).
The lift
\[
 H_v(x,z)=e^{kz}v(x)
\]
is distributionally harmonic in \(B_t(c)\times\mathbb R\), hence in the
four-dimensional ball \(B_t^4(c,0)\). The usual harmonic mean-value
argument, applied first to mollifications on smaller balls and then
passed to the distributional limit, makes this a smooth harmonic
representative. It also justifies the Poisson formula used next.
For complex \(v\) apply the same argument to its real and imaginary
parts.

By coarea there is a radius \(s\in[t/2,t)\) with
\[
 \|H_v\|_{L^2(\partial B_s^4)}^2
       \le(2/t)\|H_v\|_{L^2(B_t^4)}^2.
 \tag{27}
\]
The radius-\(s\) Poisson kernel scales as
\({\cal P}_s(z,\zeta)=s^{-3}{\cal P}_1(z/s,\zeta/s)\).
Differentiate its integral formula at the center, then use
Cauchy--Schwarz on \(\partial B_s^4\). For a spatial multiindex
\(\alpha\) this gives
\[
 |\partial_x^\alpha v(c)|
 \le c_\alpha t^{-|\alpha|-2}\|H_v\|_{L^2(B_t^4)}
 \le\sqrt2 c_\alpha e^{kt}t^{-|\alpha|-3/2}
                         \|v\|_{L^2(B_t^3(c))}.
 \tag{28}
\]
Indeed the surface factor is
\(|\mathbb S^3|^{1/2}s^{3/2}\), the differentiated kernel is bounded by
\(s^{-3-|\alpha|}\max|\partial^{(\alpha,0)}{\cal P}_1(0,\cdot)|\),
and (27) supplies \((2/t)^{1/2}\). The definition of \(c_\alpha\)
in (7) is exactly a sufficient constant for these factors.
The last inequality uses
\(\|H_v\|_{L^2(B_t^4)}\le(2t)^{1/2}e^{kt}\|v\|_{L^2(B_t^3)}\).
Summing (28) proves
\[
 \sum_{|\alpha|\le q}|\partial^\alpha v(c)|
       \le E_q(k,t)\|v\|_{L^2(B_t(c))}.
 \tag{29}
\]
This proves every finite-order interior estimate used here, with its
radius and frequency dependence; no higher norm has been assumed.

For a prescribed center \(c=c_{j,l}\) and \(x\in B_{8r}(c)\), the ball
\(B_{4r}(x)\) is contained in \(B_{16r}(c)\subset{\cal K}_j\).
The same containment holds for centers on \(S_b\), since
\(B_{16r}(c)\subset{\cal C}_b\).
The coefficient expansion in (8), (29), and (6) therefore give
\[
 \|T(Z)U_j\|_{L^2(B_{8r}(c))}\le D_T A,\qquad T=P,Q.
 \tag{30}
\]
For all such centers, \(|c-o|\le S\) and
\(|x-o|\le S+8r\), as required by \(A_T(S+8r)\).
The real or imaginary part after multiplication by any constant of
modulus one has no larger norm.

The identities \([\Delta,Z]=0\) and
\([\Delta+k^2,T(Z)]=0\) hold as Cartesian differential identities:
the linear coefficient matrix of \(Z\) is antisymmetric, so its
contraction with the symmetric Hessian vanishes and its coefficient
Laplacians vanish. Thus all the fields in (30) solve Helmholtz on their
own actual domains. No rotation orbit is required to stay in a domain,
and no wall condition is assigned to a differentiated field.

## 2. A proved three-ball estimate and its complete iteration

If \(v\) solves Helmholtz near \(\overline{B_{8r}(c)}\), consider the
same lift \(H_v\). A harmonic function in a ball has an expansion into
homogeneous harmonic polynomials. This follows, for example, by
expanding the explicit Poisson kernel on any slightly larger concentric
sphere. Their restrictions of different degree are orthogonal on
\(\mathbb S^3\). Hence
\[
 \|H_v\|_{L^2(B_s^4)}^2=\sum_{n\ge0} a_n s^{2n+4},\qquad a_n\ge0.
 \tag{31}
\]
All degrees are retained. Hölder's inequality on this nonnegative
series, including the identically zero case, proves log convexity in
\(\log s\). Since \(4r=r^{1/3}(8r)^{2/3}\),
\[
 \|H_v\|_{B_{4r}^4}
       \le\|H_v\|_{B_r^4}^{1/3}\|H_v\|_{B_{8r}^4}^{2/3}.
 \tag{32}
\]
The product \(B_{2r}^3(c)\times(-2r,2r)\) lies in \(B_{4r}^4(c,0)\).
Consequently its integral and the elementary upper cylinder bounds give
\[
 (4r)^{1/2}e^{-2kr}\|v\|_{B_{2r}^3}
 \le \|H_v\|_{B_{4r}^4},\qquad
 \|H_v\|_{B_s^4}\le(2s)^{1/2}e^{ks}\|v\|_{B_s^3}.
 \tag{33}
\]
Combining (32)--(33) yields
\[
 \|v\|_{B_{2r}(c)}
 \le\sqrt2 e^{23kr/3}\|v\|_{B_r(c)}^{1/3}
                          \|v\|_{B_{8r}(c)}^{2/3}
 \le c_3\|v\|_{B_r(c)}^{1/3}\|v\|_{B_{8r}(c)}^{2/3}.
 \tag{34}
\]
Here and below unsubscripted ball norms in propagation are \(L^2\).
The exponential frequency factor is not dropped.

Now take any sequence of centers with increments at most \(r\),
and suppose \(\|v\|_{B_{8r}(c_l)}\le M\) at all centers. Since
\(B_r(c_{l+1})\subset B_{2r}(c_l)\), if
\(\|v\|_{B_r(c_0)}\le M\delta\), \(0\le\delta\le1\), iteration gives
\[
 \|v\|_{B_r(c_m)}
 \le c_3^{1+1/3+\cdots+3^{-(m-1)}}M\delta^{3^{-m}}
 \le H M\delta^{3^{-m}}.
 \tag{35}
\]
This also holds for \(m=0\). If there are at most \(J\) steps, replace
\(3^{-m}\) by \(3^{-J}\); the inequality is preserved because
\(\delta\le1\). The terminal point and its gradient can now be bounded
by (29), with radius \(r\). In particular the \(H^1(W)\) observation
pays the starting \(L^2(B_r(c_*))\) norm and the derivative/trace loss
is paid at the terminal point by the equation.

## 3. Full baseline Cauchy control and the full outgoing representation

The sphere \(S_\rho\), \(\rho=b-24r\), encloses all original material.
For \(y\in S_\rho\), \(B_{4r}(y)\subset{\cal C}_b\). Applying (29)
to the complete \(U_j\), subtracting the unchanged plane, and using
\(|p|=1\), \(|\nabla p|=k\), \(A\ge1\), proves
\[
 f_j=s_j|_{S_\rho},\quad g_j=\partial_\nu s_j|_{S_\rho},\qquad
 \|f_j\|_{L^2(S_\rho)}+\|g_j\|_{L^2(S_\rho)}
       \le C_{\rm cau}A.
 \tag{36}
\]
The factor 2 in (9) is a harmless upper bound when passing from
pointwise estimates to this sum of norms. In particular normal
derivative control is derived from the field norm on a two-sided
fluid collar of the sphere, not presumed from an arbitrary \(H^1\)
trace at a boundary.

Let \(\Phi_k(x-y)=e^{ik|x-y|}/(4\pi|x-y|)\), with
\((\Delta+k^2)\Phi_k=-\delta\). Green's identity on the annulus outside
\(S_\rho\), with a small ball about \(x\) removed, gives
\[
 s_j(x)=\int_{S_\rho}
 \left[f_j(y)\partial_{\nu_y}\Phi_k(x-y)
                   -g_j(y)\Phi_k(x-y)\right]\,dS_y,
 \qquad |x-o|>\rho.
 \tag{37}
\]
For completeness, the normal on the inner boundary of the exterior
annulus is \(-\nu_y\), which gives exactly the signs in (37).
The outer boundary integral vanishes in the limit: for fixed \(x\),
\(\Phi_k(x-y)=O(M^{-1})\) and
\((\partial_M-ik)\Phi_k(x-y)=O(M^{-2})\) on \(|y-o|=M\).
The outgoing hypotheses on \(s_j\) make the paired integrand
\[
 s_j(\partial_M-ik)\Phi_k
          -\Phi_k(\partial_M-ik)s_j
       =O(M^{-3})+o(M^{-2}).
 \]
Its surface integral tends to zero. No source has been restricted to a
local wall: (37) uses the complete field enclosing all material.

Simultaneous rotations of \(x\) and \(y\) about the axis through \(o\)
leave \(\Phi_k(x-y)\) invariant. Thus
\[
 Z_x\Phi_k=-Z_y\Phi_k,\qquad
 Z_x^q\Phi_k=(-1)^q Z_y^q\Phi_k.
 \tag{38}
\]
The radial derivative in \(y\) commutes with \(Z_y\). In fact, writing
\(Z_y=(J_a\eta)\cdot\nabla_\eta\) for the antisymmetric matrix
\(J_a\eta=a\times\eta\) and \(n=\eta/|\eta|\), one has
\(Z_y n=J_a\eta/|\eta|=(n\cdot\nabla_\eta)(J_a\eta)\), so the commutator
vanishes. The radial derivative also commutes with \(Z_x\). Therefore
\[
 T(Z_x)\partial_{\nu_y}\Phi_k
       =T(-Z_y)\partial_{\nu_y}\Phi_k.
 \tag{39}
\]
In (38)--(39) derivatives are applied to the kernel; no derivative of
\(f_j\) or \(g_j\) is required.

Write \(x=o+\ell\theta\), \(\ell=|x-o|\), and \(t=1/\ell\).
A direct rationalization of \(|\ell\theta-\eta|-\ell\) gives
\[
 \ell e^{-ik\ell}\Phi_k(o+\ell\theta-y)
       ={\cal A}(t,\theta,y),
 \tag{40}
\]
with (10). On the specified compact set,
\(g\ge1-\rho/r_*>0\). The formula remains smooth in a full
neighborhood of \(S_\rho\), uniformly down to \(t=0\).
All the finite \(y\) derivatives in (11) are therefore continuous
and bounded on a compact set. This proves \(G_T<\infty\) directly,
including at infinity; it is not an appeal to a field-dependent
far-field constant.

Differentiate (37) using (38)--(40), then use Cauchy--Schwarz and (36).
For \(\ell\ge r_*\) the result is
\[
 |T(Z)s_j(o+\ell\theta)|
       \le \ell^{-1}G_T
          \big(\|f_j\|_2+\|g_j\|_2\big)
       \le T_T A/\ell.
 \tag{41}
\]
This proves (15), and its supremum on \({\cal A}_L\) proves (16).

It also proves the required outgoing assertion, rather than merely
pointwise decay. More precisely (37)--(40) write
\[
 T(Z)s_j(o+\ell\theta)=
       \frac{e^{ik\ell}}{\ell}\,a_{T,j}(\ell^{-1},\theta),
 \tag{42}
\]
where \(a_{T,j}\) is smooth on the compact \(t,\theta\) parameter set:
it is the full integral of the smooth kernels against the fixed
\(L^2\) Cauchy data. Differentiation under this compact integral is
justified at every finite order. Hence
\[
 (\partial_\ell-ik)T(Z)s_j
   =-\frac{e^{ik\ell}}{\ell^2}
         [a_{T,j}(t,\theta)+t\partial_t a_{T,j}(t,\theta)]
   =O(\ell^{-2}).
 \tag{43}
\]
Its complete centered FF4 coefficient is
\(F_{T,j,o}(\theta)=4\pi a_{T,j}(0,\theta)\); in the original
origin convention it is
\(F_{T,j}(\theta)=e^{-ik\theta\cdot o}F_{T,j,o}(\theta)\).
All angular modes of the original Cauchy data remain in this formula.

No unbounded-region forward norm is concealed here. For example the
same compact formula with one Cartesian derivative shows
\(|s_j|+|\nabla s_j|\le C A/\ell\) for \(\ell\ge r_*\), with \(C\)
determined by the known kernel. This follows by writing
\(\nabla_x=\theta\partial_\ell+\ell^{-1}\nabla_{\mathbb S^2}\)
in (42) for \(T=1\). Thus the full \(H^1\) norm of \(U_j\) on
\(\{b<|x-o|<2L+16r\}\) is at most
\(C' A(1+L)^{3/2}\). The plane contributes the volume term and the
scattered term contributes at most a constant times \(A L^{1/2}\).
The sharper per-ball bound used in the axial propagation below does
not need even this volume factor.

## 4. The entire outgoing DtN map, including its operator norm

Here is a direct verification of the facts about (17) needed in the
proof. For each integer \(\ell\ge0\), the outgoing radial solution can
be written
\[
 h_\ell^{(1)}(t)=
 (-i)^{\ell+1}\frac{e^{it}}{t}
 \sum_{q=0}^{\ell}
    \frac{i^q(\ell+q)!}{q!(\ell-q)!(2t)^q}.
 \tag{44}
\]
Substituting the finite polynomial in the radial equation verifies
\[
 h''+2t^{-1}h'+[1-\ell(\ell+1)t^{-2}]h=0.
 \tag{45}
\]
For clarity, after factoring \(e^{it}/t\), the polynomial \(B(t)\)
satisfies \(B''+2iB'-\ell(\ell+1)t^{-2}B=0\);
the coefficient recursion is
\(b_{q+1}=i(\ell-q)(\ell+q+1)b_q/[2(q+1)]\), \(b_0=1\).
This gives exactly (44) and terminates at \(q=\ell\).

Let \(F_\ell(t)=|t h_\ell^{(1)}(t)|^2\).
It is an even polynomial in \(t^{-1}\): coefficients in (44) have
the form \(i^q\) times real numbers, so odd powers in the product with
its conjugate cancel. Its constant term is one.
Writing \(w=th_\ell^{(1)}\) and \(L_\ell=\ell(\ell+1)\), equation
\(w''+(1-L_\ell/t^2)w=0\) implies
\[
 F_\ell'''+4(1-L_\ell/t^2)F_\ell'
                    +4L_\ell t^{-3}F_\ell=0.
 \tag{46}
\]
This follows by differentiating \(w\overline w\) three times and
substituting the real-coefficient equation for both factors.
Equating coefficients in (46) gives
\[
 F_\ell(t)=\sum_{q=0}^{\ell}c_{\ell q}t^{-2q},\qquad c_{\ell0}=1,
 \quad
 c_{\ell,q+1}=
 \frac{(2q+1)(\ell-q)(\ell+q+1)}{2(q+1)}c_{\ell q}>0
 \quad(q<\ell).
 \tag{47}
\]
In particular \(h_\ell^{(1)}(t)\ne0\) for every real \(t>0\).

The radial current
\(t^2\operatorname{Im}(\overline h h')\) is constant by (45);
the leading term of (44) at infinity sets it equal to one.
Consequently
\[
 \operatorname{Im}\frac{h'}h=\frac1{F_\ell(t)}\in(0,1],
 \qquad
 \operatorname{Re}\frac{h'}h
  =-\frac1t+\frac{F_\ell'}{2F_\ell}
  \in[-(\ell+1)/t,-1/t].
 \tag{48}
\]
It follows that
\[
 \operatorname{Im}\lambda_\ell>0,\qquad
 |\lambda_\ell|\le k+(\ell+1)/b
 \le (k+1+b^{-1})\sqrt{1+\ell(\ell+1)/b^2}.
 \tag{49}
\]
The last inequality uses
\(\ell+1\le\sqrt{\ell(\ell+1)}+1\).
With precisely the norms (18), (49) proves the bounded extension
\(\|\Lambda_b^{\rm out}\|_{H^{1/2}\to H^{-1/2}}\le C_\Lambda\).
No uniform large-degree asymptotic or finite cutoff is being assumed.

For any smooth outgoing Helmholtz field outside \(S_\rho\), expansion
in the complete orthonormal spherical harmonics reduces the equation
of each coefficient to (45), with argument \(k|x-o|\).
Its two independent solutions are \(h_\ell^{(1)}\) and its conjugate
on positive real arguments. The Sommerfeld condition eliminates the
incoming conjugate: its \((\partial_r-ik)\) term has a nonzero
multiple of \(e^{-ikr}/r\), which is not \(o(r^{-1})\).
Thus its radial logarithmic derivative at \(b\) is \(\lambda_\ell\)
for every coefficient. Smooth traces and the boundedness just proved
give equality of the whole normal trace and \(\Lambda_b^{\rm out}\)
in \(H^{-1/2}\). This proves the claimed full outgoing DtN property.
For the fields \(T(Z)s_j\), smoothness and the required outgoing
condition have already been paid in (42)--(43).

## 5. The nonzero known-plane threshold

Write \(Zp=\ell_1(x)p\), where
\(\ell_1(x)=ik[a\times(x-o)]\cdot d\) is a linear polynomial.
If \(Z^q p=R_q(x)p\), then
\[
 R_0=1,\qquad R_{q+1}=ZR_q+\ell_1R_q.
 \tag{50}
\]
The operator \(Z\) does not increase polynomial degree. If \(d\) is
not parallel to \(a\), \(\ell_1\ne0\), and induction in (50) shows
that the top homogeneous term of \(R_q\), in \(x-o\), is
\(\ell_1^q\). Since \(P\) is monic, \(P(Z)p/p\) has the same nonzero
top term with \(q=\deg P\). The degree-zero case is \(P=1\).
For axial \(d\), \(Zp=0\), so \(P(Z)p=P(0)p\).
The symmetric factors in \(F_K\) give \(P(0)\ne0\) precisely when
\(0\notin F_K\). They give \(Q(Z)p=Q(0)p=p\) in every axial case.
All of these identities retain the original translated phase
\(e^{ikd\cdot o}\).

Let \(v=P(Z)p\ne0\). It is an entire Helmholtz solution, equal to a
polynomial times the fixed plane. Suppose \({\cal B}_b v=0\).
Put \(f=v|_{S_b}\) and \(g=\partial_r v|_{S_b}\). Interior Green's
identity gives
\[
 \int_{S_b}g\overline f
       =\int_{B_b}(|\nabla v|^2-k^2|v|^2)\in\mathbb R.
 \tag{51}
\]
On the other hand \(g=\Lambda_b^{\rm out}f\), and (49) gives
\[
 0=\operatorname{Im}\int_{S_b}g\overline f
       =\sum_{\ell=0}^\infty\sum_{m=-\ell}^{\ell}
                 \operatorname{Im}\lambda_\ell\,|f_{\ell m}|^2.
 \tag{52}
\]
The smoothness of \(f\) justifies this sum. Every coefficient weight
is strictly positive, so all \(f_{\ell m}\) vanish. Thus \(f=0\)
and \(g=0\). The interior Green representation with both zero Cauchy
data makes \(v=0\) in \(B_b\); its polynomial factor must then be the
zero polynomial. This contradicts the choice of \(v\).
It proves \(b_P>0\) without presuming any lower bound on
\(\operatorname{Im}\lambda_\ell\) uniform in \(\ell\).

## 6. Propagation to the full sphere, trace loss, and \(P\) exclusion

Fix \(x\in S_b\). Append to each supplied own-fluid chain the shorter
great-circle arc on \(S_b\) from \(c_b\) to \(x\), subdivided into
arclength pieces at most \(r\). Its length is at most \(\pi b\).
All its \(B_{16r}\) buffers lie in \({\cal C}_b\) and outside all
material. The resulting number of steps is at most \(N_0\).
Every center has the a priori \(L^2(B_{8r})\) bound \(D_PA\) from
(30).

For \(w_j=P(Z)U_j\), the initial radius-\(r\) norm is at most
\(\varepsilon_P\), and also at most \(D_PA\). With
\(\delta=t_P=\min\{\varepsilon_P/A,1\}\) and \(D_P\ge1\), it is
at most \(D_PA\delta\). Formula (35), followed by (29), proves,
uniformly for every point of the entire sphere,
\[
 |w_j(x)|+|\nabla w_j(x)|
       \le E_1(k,r)H D_P A\,t_P^{\theta_0}.
 \tag{53}
\]
This pointwise argument does not introduce a sphere-covering number
or omit any part of the sphere.

For the spectral norms in (18),
\(\|f\|_{H^{1/2}}\le\|f\|_{H^1}\), where the square of the latter is
the surface integral of \(|f|^2+|\nabla_{S_b}f|^2\);
also \(\|g\|_{H^{-1/2}}\le\|g\|_{L^2}\).
The tangential gradient is bounded by the Cartesian gradient in
(53). Thus
\[
 \|{\cal B}_b w_j\|_{H^{-1/2}}
 \le (4\pi b^2)^{1/2}(1+C_\Lambda)
       E_1(k,r)H D_P A\,t_P^{\theta_0}
 \le C_PA\,t_P^{\theta_0}.
 \tag{54}
\]
These are the full value and normal-derivative trace costs, derived
from the original baseline norm and the local observation.

Section 3 makes \(P(Z)s_j\) outgoing, and Section 4 makes
\({\cal B}_b(P(Z)s_j)=0\) on the entire sphere. Therefore
\[
 {\cal B}_b w_j={\cal B}_b(P(Z)p).
 \tag{55}
\]
Equations (51)--(55) prove (20). For (21), the choice of threshold
makes the upper bound in (20) at most \(b_P/2\), even when the
minimum in (21) selects 1. This contradicts \(b_P>0\).
The argument is valid if the observation is zero; no division by an
observation or an unknown field norm occurs.

## 7. Axial propagation with a fixed phase and a paid exterior extension

Suppose now \(d\parallel a\), \(0\in F_K\), and choose the single
constant \(\beta\) in (22). The map from the compact phase circle
to the maximum of the two \(H^1(W)\) norms is continuous, so a
minimizer, when used, exists. Having chosen it, define on the
whole actual own domain
\[
 h_j=\operatorname{Im}(e^{-i\beta}Q(Z)U_j).
 \tag{56}
\]
Because \(k\) and \(Q\) are real and \(\beta\) is constant,
\((\Delta+k^2)h_j=0\). One does not change this phase at any
later center, radius, or angle.

For any center \(c\) with \(|c-o|\ge b\), all of \(B_{16r}(c)\)
is outside all material. For \(y\in B_{8r}(c)\), (41) and \(Q(Z)p=p\)
give
\[
 |h_j(y)|\le 1+|Q(Z)s_j(y)|
       \le\left(1+\frac{T_Q}{b-8r}\right)A.
 \tag{57}
\]
Thus the full \(L^2(B_{8r}(c))\) norm is at most
\(D_Q^{\rm ext}A\), independently of how far out \(c\) lies.
This is a derived exterior bound on the entire field, not a new
forward hypothesis on an enlarging region. On the original supplied
chain, (30) gives \(D_QA\), so \(M_QA\) controls every ball used.

For any \(x=o+\ell\theta\in{\cal A}_L\), append two paths to the
supplied chain: a great-circle arc on \(S_b\) from \(c_b\) to
\(o+b\theta\), then the radial segment to \(x\).
Their lengths are at most \(\pi b\) and \(2L-b\).
Subdivision gives increments at most \(r\) and at most \(N_L\)
steps in total. The original portion has the declared own-material
clearance; every appended buffer lies outside \(B_{b-16r}\),
which contains all material strictly inside it. This proves the
entire long-corridor cost, instead of inferring it from baseline
connectedness or assuming a fixed chain length as \(L\) grows.

The initial radius-\(r\) norm is at most \(M_QA\,t_Q\), by the
same minimum argument used for \(P\). Apply (35) with \(M=M_QA\),
then (29) with \(q=0,t=r\):
\[
 |h_j(x)|\le E_0(k,r)H M_QA\,t_Q^{\theta_L}
       \le C_QA\,t_Q^{\theta_L}.
 \tag{58}
\]
The bound holds at every point in the annulus. Its
volume-normalized \(L^2\) norm has exactly the same upper bound.
This proves (23), with the full deterioration \(3^{-N_L}\)
and no unproved power law for a local geometry modulus.

## 8. Phase-uniform plane lower bound and the strict axial comparison

The actual decomposition, with the same phase, is
\[
 h_j(x)=\sin(kd\cdot x-\beta)
              +\operatorname{Im}(e^{-i\beta}Q(Z)s_j(x)).
 \tag{59}
\]
Its second term need not be outgoing; no DtN identity is used for it.
The triangle inequality, (16), and (23) already imply the upper
bound for \(b_{\rm ph}(L)\) in (24).

We compute and bound that known-plane norm independently. The
volume of \({\cal A}_L\) is \(28\pi L^3/3\). For any \(\sigma>0\),
integrating first over directions parallel and perpendicular to \(d\)
gives
\[
 \int_{|y|<\sigma}e^{2ikd\cdot y}\,dy
       =\frac{4\pi}{(2k)^3}
              [\sin(2k\sigma)-2k\sigma\cos(2k\sigma)].
 \tag{60}
\]
Indeed the angular integral at radius \(u\) is
\(4\pi\sin(2ku)/(2ku)\), and its radial integral is (60).
Subtract the radius-\(L\) ball from the radius-\(2L\) ball, divide
by the annulus volume, and restore the original center \(o\).
The average of \(e^{2ikd\cdot x}\) is
\(e^{2ikd\cdot o}J(2kL)\), with \(J\) as in (25).
Since \(\sin^2 z=(1-\cos 2z)/2\), minimizing over the constant
phase gives exactly (25).

The modulus of this average is strictly below one: equality in the
triangle inequality for the average of unit complex numbers would
force \(e^{2ikd\cdot x}\) to be constant almost everywhere on the
open annulus, and then everywhere there by continuity. Its nonzero
directional derivative \(2ik e^{2ikd\cdot x}\) in direction \(d\)
rules this out. Hence \(b_{\rm ph}(L)>0\) at every positive \(L\).
For \(t=2kL\ge2\), the explicit expression gives
\[
 |J(t)|\le\frac{6+9t}{7t^3}\le\frac37<\frac12.
 \tag{61}
\]
It follows that \(b_{\rm ph}(L)^2\ge2/7>1/4\), in particular
the simpler bound \(b_{\rm ph}(L)\ge1/2\) used in the statement.

Finally fix \(L_*\) from (26), after \(A\) and the baseline geometry
have been supplied. The tail in (24) is then at most \(1/8\).
Its propagation exponent is the already paid
\(\theta_* = 3^{-N_{L_*}}\). Only now choose the local threshold
\(\varepsilon_Q^*\). If (22) holds with
\(\varepsilon_Q\le\varepsilon_Q^*\), (23) is at most \(1/4\).
Equation (59) would make a plane norm of at least \(1/2\) at most
\(1/4+1/8=3/8\), a contradiction.

This completes the integrated proof at author level. Each step used
the original complete fields, fixed \(k,d,p\), and explicitly
buffered actual-fluid regions. The argument never identified fields
on hidden common-fluid components, crossed an original material
wall, removed any original source, or rescaled the incident
coefficient. Whether the hypotheses can be supplied for a given
matching CB pair is the separate consumer question in RESULT.md.
<!-- END G.P -->


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T182925Z_10a0aa7ea541/verification.json.
codex
I’ll apply the three required verification skills in order, check the cited facts, and review the proof using text-only reasoning. I’ll write the verdict JSON to the specified path.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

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
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。

exec
/bin/bash -lc "rg -n '"'^#|''^##|''^###|''^Statement|''^Proof|''^## Statement|''^## Proof|''^'"\\*\\*' ../fact_graph/facts/ab6f20c968358530.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
10:## statement
11:# Local C1 exclusion of equal full far fields in an explicit controlled class
21:## Fixed original experiment and local reference
74:## Fixed global budgets and the physical class
179:## Known constants and the local moduli used to choose the threshold
293:## The integrated physical theorem and the order of its constants
343:## proof
344:# Complete proof of the controlled-class physical exclusion
350:## 1. Proof organization, attribution, and exact source interpretation
396:## 2. Physical matching supplies exactly the local pair hypotheses
442:## 3. The two full physical norms pay the exact pullback cost
479:## 4. The genuine local moduli and one common constant phase
536:## 5. Complete global budget, with all its hypotheses checked
612:## 6. Choice and contradiction in the P branch
638:## 7. Choice and contradiction in the axial Q branch
664:## 8. Quantifiers, scope, and the literal amount of new mathematics
694:# Appendix L.S — verbatim local statement
697:# Uniform interior observations for complete local two-wall pairs
706:## Reference geometry and fixed operators
767:## Nearby complete local pairs
812:## Proposition
866:# Appendix L.P — verbatim complete local proof
869:# Proof of the uniform local observation proposition
872:**AUTHOR_UNVERIFIED.** This is the complete new author argument, not a
878:## 1. The exact historical local input
915:## 2. Fixed-domain analytic ingredients and why they apply
921:**Fixed-domain compactness and traces.** On a fixed bounded Lipschitz
965:**Smoothness at a limiting zero wall.** Suppose an \(H^1\) function solves
989:**Interior estimates in fixed physical coordinates.** If
1030:## 3. Uniform geometry, legitimate pullback, and physical buffers
1120:## 4. Compactness of the entire normalized pair and its boundary limit
1188:## 5. Exact observations of the limiting pair
1232:## 6. Strong convergence of the fixed high-order physical observations
1298:## 7. Uniform moduli, their convergence, and arbitrary amplitudes
1352:## 8. Coordinate and scope checks
1392:# Appendix G.S — verbatim global statement
1395:# Complete propagation and outgoing-tail budget for the original plane
1404:## Fixed operators, fields, geometry, and the sole forward input
1497:## Constants determined by these inputs
1593:## Integrated transfer theorem
1595:**Full outgoing and derivative budget.** For \(T=P,Q\), both complete
1611:**The \(P\) comparison.** On \(S_b(o)\) define the complete outgoing
1658:**The exceptional axial \(Q\) comparison.** Suppose
1713:# Appendix G.P — verbatim complete global proof
1716:# Proof of the integrated transfer theorem
1718:**AUTHOR_UNVERIFIED.** All new claims below are internal steps in this
1730:## 1. Interior derivatives with only a baseline field norm
1801:## 2. A proved three-ball estimate and its complete iteration
1857:## 3. Full baseline Cauchy control and the full outgoing representation
1981:## 4. The entire outgoing DtN map, including its operator norm
2067:## 5. The nonzero known-plane threshold
2111:## 6. Propagation to the full sphere, trace loss, and \(P\) exclusion
2162:## 7. Axial propagation with a fixed phase and a paid exterior extension
2215:## 8. Phase-uniform plane lower bound and the strict axial comparison
2278:# Appendix H — exact carrying historical reference and original acceptance evidence
2324:## H.S — complete original C046 statement, verbatim
2327:# A complete-circle spherical-contact exclusion for the original plane
2359:## H.R — complete actual original response, verbatim
2375:## H.V — complete original root review, verbatim
2378:# Verification result
2387:## Statement and hypotheses
2391:## Dependencies and evidence
2399:## Proof and computation
2421:## Reference boundary
2425:## First unproved or false line and scope
2431:## Reproducibility
2446:## intuition

exec
/bin/bash -lc 'cat ../fact_graph/facts/e069ec44db95bf21.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e069ec44db95bf21
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [2c98210dc59fde04, 4cd51a75ed22d09d]
glossary_introduces: {}
external_refs: [{"key": "C033_COMPLETE", "authors": [], "title": "Complete carrying exposed-contact dependency: Exposed component rigidity for the original physical pair", "arxiv": null, "year": 2026, "cited_for": "Accumulating-open-set tangent-sheet argument; same/opposite exposed tangency, common-wall propagation, compact exposed transverse circles and rational constant angle. Finite boundary order is taken instead from accepted 2c98210dc59fde04.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried file.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C033_COMPLETE", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md", "repository": "ddd99-debug/single-far-field-root", "sha256": "afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c", "source_status": "Historical proof source only; required argument reconstructed, not an accepted predecessor.", "theorem_id": "Selected assertions 1--3; proof Lemmas A--E"}, {"key": "C044_ORIGINAL_COMPONENTS", "authors": [], "title": "Actual component recombination and nested-pair reduction; New topology, whole-field construction and source proof", "arxiv": null, "year": 2026, "cited_for": "Complete exposed-boundary exhaustion and actual-field disjoint contradiction. Current proof specializes directly to connected original boundaries/materials and proves original-pair strict nesting without constructing replacements.", "authorship_note": "Historical project manuscript; individual authorship not specified in the carried files.", "commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "paper_id": "single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03:C044", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/", "proof_file": "N.md", "proof_sha256": "bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6", "repository": "ddd99-debug/single-far-field-root", "source_status": "Historical proof source only; direct original-CB proof supplied, no hybrid theorem imported.", "statement_file": "S.md", "statement_sha256": "f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7", "theorem_id": "S.md(A),(B),(D); N.md Sections 2--4 and 6"}]
---

## statement
# Complete exposed-contact and N/X entrance for the original CB pair

Fix a real number k>0 and a unit vector d in R^3 before choosing any obstacles, and set p(x)=exp(ik d dot x), with coefficient exactly one. For j=1,2 let D_j be a nonempty bounded open subset of R^3 with path-connected material, complete connected compact embedded one-sided C-infinity boundary Gamma_j=boundary(D_j), and connected own exterior G_j=R^3 minus closure(D_j). Here one-sided means that near every boundary point the material and its exterior occupy the two sides of one smooth embedded graph. No restriction on handles or genus is imposed.

Let U_j=p+s_j be the actual sound-soft total field on its complete own exterior: U_j is locally H^1 up to Gamma_j, (Delta+k^2)U_j=0 in G_j, U_j=0 on all of Gamma_j, and s_j is outgoing. Use the full complex far-field normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4 pi r)+O(r^-2)
for omega in the unit sphere, and assume F_1(omega)=F_2(omega) for every omega. Let nu_j be the unit normal from D_j into G_j and let q_j=partial_nu_j U_j be the actual fluid-side normal source.

Let E be the unbounded connected component of G_1 intersect G_2. Define
    B=Gamma_1 intersect Gamma_2 intersect boundary(E),
    T={x in B: nu_1(x) cross nu_2(x) is nonzero}.
Define C to be the set of x in B for which a neighborhood has coincident original walls, coincident material sides, and a common local exterior half-neighborhood contained in E.

The following conclusions hold.

1. U_1=U_2 on E. The exposed intersection is the disjoint union B=C union T. An exposed contact with nu_1=nu_2 belongs to C; an exposed contact with nu_1=-nu_2 is impossible. The set C is relatively open and closed in each complete Gamma_j, so its common patches propagate to complete connected boundary components of both obstacles. In this CB class C nonempty implies D_1=D_2. Consequently a distinct original pair has C empty and B=T.

2. T is a compact smooth embedded one-dimensional manifold without boundary, possibly empty. It is therefore a finite disjoint union of smooth embedded circles. For each connected circle K in T, the angle
    theta_K=arccos(nu_1 dot nu_2)
is constant on K and belongs to pi Q intersect (0,pi). The opening of the tangent common-fluid wedge is
    alpha_K=pi-theta_K,
so alpha_K/pi is also rational and lies in (0,1). The two exclusive-fluid tangent sectors each have opening theta_K, while the common-material tangent sector has opening alpha_K.

More precisely, at every x in T there is a smooth local coordinate box V with coordinates (a,b,t), where Gamma_1={a=0}, Gamma_2={b=0}, G_1={a>0}, and G_2={b>0} inside V. The whole local common-fluid quadrant {a>0,b>0} is contained in E. Hence the two actual fields glue to a smooth Helmholtz solution on V intersect (G_1 union G_2), and for every Cartesian multiindex beta their complete actual one-sided boundary derivatives satisfy
    partial^beta U_1(x)=partial^beta U_2(x).
In particular grad U_1(x)=grad U_2(x)=0 and q_1(x)=q_2(x)=0. These assertions hold all along every circle. A sufficiently small neighborhood of each whole circle can be chosen so that all its common-fluid points lie in E.

3. The original materials intersect: D_1 intersect D_2 is nonempty. If D_1 and D_2 are distinct, exactly one of the following alternatives holds.

(N) T is empty and, after exchanging the original labels if necessary,
    closure(D_-) is compactly contained in D_+.
Here D_- and D_+ are exactly D_1 and D_2 in some order; no union, intersection, filled obstacle, hybrid, or replacement pair occurs. In this case E=G_+ and the original whole boundaries are disjoint.

(X) T is nonempty and is the finite collection of exposed constant-rational-angle circles described in part 2, with exactly its actual-domain and jet conclusions.

For avoidance of an unintended domain extension, all identifications of the two actual fields are confined to E and the stated local overlaps already proved to lie in E. No equality of U_1 and U_2 on a hidden bounded component of G_1 intersect G_2 is asserted. There is no assertion that hidden intersections are transverse or have finitely many components. No PDE field is assigned to common material; smooth extensions used for finite Taylor arguments are not Helmholtz continuations through material. Neither alternative (N) nor (X) is excluded here. No orthogonal circle, analytic wall, Taylor convergence, absence of resonance, extra illumination, or CB/SC uniqueness is concluded.

## proof
# Proof of the complete original-pair entrance

## 0. Exact dependencies and proof sources

The mathematical predecessors are the accepted native facts
    2c98210dc59fde04
and
    4cd51a75ed22d09d.
Only their following exact portions are used.

Fact 2c98210dc59fde04, part 1 and its opening hypotheses, supplies smoothness of each actual field up to its own complete smooth wall and finite full boundary order at every wall point for every real field Im(exp(-i vartheta)U_j), for each real constant vartheta. Taking vartheta=-pi/2 gives finite order for Re U_j. It imposes no material or boundary connectedness, so the present CB obstacles satisfy its assumptions. We do not redo its boundary-frequency proof or assume that an arbitrarily selected low-order coefficient is nonflat.

Fact 4cd51a75ed22d09d, part 1, supplies U_1=U_2 on the unbounded common-fluid component E for the present same fixed coefficient-one plane and complete FF4 data. Its hypotheses allow the current smooth CB pair. No equality on a hidden component, zero-extension H^2 assertion, or source deletion is taken from it.

The proof technique for exposed contact is from the historical source
C033_COMPLETE, "Complete carrying exposed-contact dependency / Exposed component rigidity for the original physical pair", at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/topology_T030/candidate002/dependencies/C033_COMPLETE.md,
fixed repository commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c.
Its selected assertions 1--3 state: for the same complete sound-soft data, exposed equal-normal contact is local same-side common wall, exposed opposite-normal contact is impossible, common exposed patches propagate to complete boundary components, and the remaining exposed intersection is a finite union of constant-rational-angle transverse circles. Its proof Lemmas A--E are reconstructed in Sections 2--5 below. The source itself and its historical verdict are not premises.

The topology and disjoint-field mechanism were read in historical source C044, "Actual component recombination and nested-pair reduction" (S.md), and "New topology, whole-field construction and source proof" (N.md), at
materials/research_archive/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_044/phase033/native_phase_033/.
Both are at the same fixed commit. Their SHA256 values are respectively
f80c29405b033dd31eb889e0c949e0758bc07fee14e467cddf992b08348756b7
and
bf068503870cde5a8ee1e697cd9f02b30464619b2a021e5fd8663f01ab4552d6.
The precise source assertion used as a guide is C044(A): if T is empty, the union of a general original pair is exhausted by finitely many separated complete outer original material components, and each other original component lies strictly inside one of them or is that same component. C044(B),(D) then exclude disjoint original materials by actual-field gluing. For the present CB hypotheses Sections 6--8 give a direct proof on the original pair. No general component-recombination theorem, newly constructed obstacle, or unverified source assertion is invoked as a black box.

All other steps are proved in this proof. No external published theorem is used to import a missing contact, nesting, or uniqueness assertion.

## 1. Elementary domain facts and the finite Taylor input

Put Omega=G_1 intersect G_2. Since the obstacles are bounded, Omega contains the exterior of some ball, a connected set. Every unbounded component of Omega meets that set, so E is its unique unbounded component. Components of an open subset of R^3 are open: a small ball about any of their points stays in the open set and in the same component. In particular E is open, nonempty, and proper. It is proper because it misses the nonempty open D_1. Thus boundary(E) is nonempty; otherwise E would be both open and closed in connected R^3.

One has
    boundary(E) subset Gamma_1 union Gamma_2.                 (1)
Indeed, a point off both walls either lies inside at least one open material, and then cannot be approached by E, or lies in Omega. In the latter case a connected small ball stays in Omega; if it meets E it lies in the same component E, making its center interior to E rather than a boundary point. This proves (1). Also no point of boundary(E) lies in the interior of either material.

A finite smooth extension across an own wall will be used only to compute Taylor polynomials. Here is an explicit construction adequate for every occurrence. Flatten the graph z=f(s), s in R^2, by t=z-f(s). For a function v(s,t) smooth for t>=0, and a fixed nonnegative integer M, choose real coefficients c_1,...,c_(M+1) satisfying
    sum_(ell=1)^(M+1) c_ell (-ell)^r=1,  0<=r<=M.
The coefficient matrix is a Vandermonde matrix on the distinct numbers -1,...,-(M+1), so it is invertible. For t<0 sufficiently small set
    v_ext(s,t)=sum_(ell=1)^(M+1)c_ell v(s,-ell t);
for t>=0 retain v. The displayed equalities match all normal derivatives through order M and, after tangential differentiation, all mixed derivatives of total order at most M. Thus this is a C^M extension on a smaller chart. It need not satisfy any PDE at t<0.

For u=Re U_j and a wall point translated to 0, fact 2c98210dc59fde04 supplies a least degree m>=1 with nonzero full Taylor term P_m. Choose the preceding finite extension with M>=m+1 when needed. The lower Taylor terms are zero, and differentiating the actual equation on the true side and taking boundary limits yields
    Delta P_m=0.                                            (2)
For m>=2 this follows by equating degree m-2 in Delta u+k^2u=0; for m=1 it holds for every linear polynomial. If the wall has tangent plane z=0 at 0, substitution of a smooth wall parametrization into the zero trace gives
    P_m(s,0)=0.                                             (3)
Only the finite jet is involved in (2),(3).

## 2. The accumulating-open-set tangent-sheet argument

We prove the local assertion needed for both tangencies. Let u be Re U_j in a graph chart with true fluid side z>f(s), zero trace on z=f(s), and let the contact point be (s,z)=(0,0). Let g be another smooth graph with
    f(0)=g(0)=0, Df(0)=Dg(0)=0.
There is no open set A in the s-disk, with 0 in its closure, such that
    g(s)>f(s),  u(s,g(s))=0  for every s in A.                (4)

To prove this, take the finite least degree m from Section 1 and a C^(m+1) extension u_ext. Define on a small full s-disk
    H(s)=integral_0^1 partial_z u_ext(s,f(s)+t(g(s)-f(s))) dt.
For s in A, the whole vertical segment from f(s) to g(s) is on the true solution side or its wall. The fundamental theorem of calculus gives
    (g(s)-f(s)) H(s)=u(s,g(s))-u(s,f(s))=0.
Its positive prefactor gives H=0 on the open set A. Consequently every derivative of H of order at most m-1 is zero on A and, by continuity and accumulation at 0, is zero at 0.

Since f(s),g(s)=O(|s|^2), the homogeneous term of degree m-1 of H is exactly
    partial_z P_m(s,0).                                     (5)
For detail, the derivative of the degree-m field term has degree m-1; its terms containing z acquire strictly higher s degree after substituting z=f+t(g-f)=O(|s|^2). Every higher field term contributes degree at least m, and every lower field term is zero. This proves (5), including m=1. Hence partial_z P_m(s,0)=0.

A harmonic polynomial with both its value and its normal derivative zero on z=0 must be zero. To verify this directly, write P_m=sum_r z^r h_r(s), with h_r=0 beyond its degree. Equations (2),(3),(5) give h_0=h_1=0 and
    (r+2)(r+1)h_(r+2)=-Delta_s h_r
for all nonnegative r. Induction makes every h_r zero, contradicting P_m nonzero. This proves the local assertion.

In particular no cone or thickness estimate on A, no lower bound on g-f, no division by a source amplitude, and no convergence of an infinite Taylor series was used.

## 3. Parallel exposed contact and common-wall propagation

Take x in B.

If nu_1(x)=nu_2(x), translate and rotate to x=0 and these normals equal to e_3. In a sufficiently small cylinder each D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Choose the cylinder so both graphs stay below a fixed interior top height and above its bottom. Its common exterior is
    z>max(f_1(s),f_2(s)).
It is connected: raise two points to that fixed height, join them horizontally there, and descend. It meets E because x is in boundary(E), so it is wholly contained in E.

At every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1. Approach it from this common exterior. Equality on E and the complete zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, Section 2 applied to Re U_1 is a contradiction. Exchanging the two indices in this argument also excludes accumulation of {f_1>f_2}. If f_1 and f_2 differed arbitrarily close to 0, an infinite subsequence of such differences would have one of these two signs. They therefore coincide on a smaller disk. The material sides agree, and the common exterior half-chart lies in E. Thus x belongs to C.

If nu_1(x)=-nu_2(x), take nu_1(x)=e_3, and write locally
    D_1={z<f(s)}, D_2={z>g(s)},
with f,g tangent to z=0 at the origin. The local common exterior consists of fibers f(s)<z<g(s) where g>f. Let A be the projection onto the s-disk of the portion of E in a small cylinder containing these graphs between its horizontal faces. The projection of an open set is open. Since x is in boundary(E), there are points of A tending to 0. For s in A the fiber (f(s),g(s)) contains a point of E and is a connected subset of Omega, so the entire fiber lies in E. Letting z increase to g(s) and using U_2's zero trace gives U_1(s,g(s))=0. Section 2, now applied to exactly this accumulating open A and Re U_1, is a contradiction. This uses only the fibers incident to E and makes no claim about inaccessible fibers.

Every exposed intersection is now either in C or has nonparallel normals. The definitions make C and T disjoint, proving B=C union T.

By definition C is relatively open in each Gamma_j. For relative closedness in Gamma_1 take x_l in C with x_l tending to x in Gamma_1. The sets Gamma_2 and boundary(E) are closed, so x lies in B. Smoothness of the normals and nu_1(x_l)=nu_2(x_l) imply nu_1(x)=nu_2(x). The proved same-normal argument puts x in C. This establishes closedness in Gamma_1. The identical sequence argument with Gamma_2 as the containing surface establishes closedness in Gamma_2. A relatively clopen set is a union of complete connected components. In the current class both complete boundaries are connected, so C nonempty forces
    Gamma_1=Gamma_2=C.

This equality of boundaries implies equality of the obstacles under the given connected-exterior hypotheses. The connected G_1 avoids Gamma_2 and lies in the disjoint union D_2 union G_2; it meets G_2 near infinity, so G_1 is contained in G_2. Applying this argument to connected G_2 and Gamma_1 gives the reverse inclusion. One-sidedness implies closure(G_j)=G_j union Gamma_j and D_j=R^3 minus closure(G_j), so D_1=D_2. Thus a distinct pair has no exposed common patch or exposed parallel tangency.

## 4. Local exposed transverse geometry, closedness, and compactness

At x in T choose smooth local wall defining functions a,b positive on G_1,G_2 respectively. Their gradients are independent at x. Add a coordinate t whose differential is nonzero along the intersection of their tangent planes. The inverse function theorem supplies a sufficiently small rectangular coordinate box V in (a,b,t). There the two walls are a=0 and b=0, and their only intersection is the t-axis a=b=0.

The common-fluid quadrant a>0,b>0 in this box is connected. Because x is exposed, it meets E, and therefore it is wholly contained in E. Every point of the local t-axis is in its closure and outside E, so is in boundary(E). Shrinking the box retains nonparallel normals throughout its axis. Consequently T in this box is the entire smooth open axis interval. This proves the local embedded-manifold assertion, with no local boundary.

For global closedness, take any convergent sequence x_l in T. Its limit x is in the closed set Gamma_1 intersect Gamma_2 intersect boundary(E), which is bounded. If its normals remain nonparallel then x is in T. Opposite limiting normals are forbidden by Section 3. If the limiting normals agree, Section 3 gives coincident walls on a neighborhood of x, in which there are no transverse intersection points; this contradicts x_l tending to x. Thus every limit lies in T. It is closed and bounded in R^3, hence compact. This is the step that excludes accumulation through either sort of tangency and accumulation onto a common boundary component; local transversality alone would not have proved it.

For completeness, finitely many connected interval charts cover this compact manifold, and every such chart lies in a single connected component. There are therefore only finitely many components. Each is a circle: the smooth unit vector field
    V_T=(nu_1 cross nu_2)/|nu_1 cross nu_2|
is tangent and never zero. On a compact component its integral curves exist for all real times. Each orbit is open by a one-dimensional flow chart, so connectedness forces one orbit to be the whole component. A nonperiodic orbit would give a bijective local diffeomorphism from R onto the component, hence a homeomorphism, contradicting compactness. Thus the orbit has a positive period; the closed subgroup of its periods is discrete because the flow is locally injective, and is LZ for some L>0. The induced map R/(LZ) onto the component is a bijective local diffeomorphism and gives a smooth circle. The original local submanifold charts give its embedded, rather than merely immersed, inclusion.

The neighborhoods V just constructed cover every circle. The common-fluid portion of each lies in E; their union is a neighborhood of the whole circle with the same property. If a metric tubular neighborhood is desired, compactness of the circle places a sufficiently small one inside this union. No conclusion about the geometry outside these exposed neighborhoods is used.

## 5. Complete jets and the constant rational angle

On the common-fluid quadrant from Section 4, U_1=U_2. Equality of all Cartesian derivatives holds there because both are smooth solutions on open own-fluid domains. At x on the local axis take a sequence from that quadrant to x. Smoothness up to each own wall gives
    partial^beta U_1(x)=partial^beta U_2(x)
for every multiindex beta. On V intersect (G_1 union G_2) the two fields therefore glue on their open overlap to a smooth solution of the same Helmholtz equation. They are not defined by this gluing in the common material.

Their zero wall traces imply grad U_j(x)=q_j(x)nu_j(x). The two gradients coincide, and independent real normals are also linearly independent over C, forcing q_1(x)=q_2(x)=0 and the common gradient to vanish.

To analyze the angle, use Re U_1 and its common finite jet with Re U_2. By fact 2c98210dc59fde04 its leading polynomial P_m at x is nonzero and harmonic. The zero trace of each actual field makes it vanish on that wall's tangent plane. Take orthonormal coordinates (y_1,y_2,z) with the z-axis their intersection line and write
    P_m=sum_(a=0)^m z^a p_a(y_1,y_2).
Choose the largest a for which p_a is nonzero. Harmonicity gives Delta_y p_a=0, since the potentially contributing coefficient p_(a+2) is zero. Vanishing of P_m on either tangent plane makes every p_a zero on the corresponding line in the y-plane. The selected p_a has degree n=m-a>0, since a nonzero constant cannot vanish on a line.

Let theta=arccos(nu_1 dot nu_2), so 0<theta<pi. In the oriented normal plane, the intersection of the two half-planes nu_j dot y>0 is the common-fluid tangent sector. Each allowed half-circle of directions has width pi, and their center directions differ by theta, so their overlap has width
    alpha=pi-theta,  0<alpha<pi.                             (6)
Choose polar angle phi so its two boundary rays are phi=0 and phi=alpha. The common-material sector is its negative and has the same width; the remaining two sectors have width theta.

A homogeneous harmonic polynomial of positive degree n in two variables is
    p_a(r,phi)=r^n(A cos(n phi)+B sin(n phi)).
This follows by inserting r^n h(phi) into the planar Laplacian, giving h''+n^2h=0. Vanishing on phi=0 gives A=0, and nonzero p_a gives B nonzero. Vanishing on phi=alpha then gives sin(n alpha)=0. Hence alpha/pi is rational and, by (6), theta/pi is rational.

The angle theta is continuous on each connected component of T. A continuous image of a connected set in R is an interval, whereas an interval with distinct endpoints contains irrational multiples of pi. Because this image lies in pi Q intersect (0,pi), it is a single point. This proves both constant angles. No constancy of the order m, uniform choice of leading amplitude, or analytic wall has been assumed.

## 6. The complete exposed boundary when T is empty

From now on suppose D_1 is distinct from D_2 and T is empty. Section 3 gives C empty, so
    Gamma_1 intersect Gamma_2 intersect boundary(E) is empty. (7)

For j=1,2 put S_j=Gamma_j intersect boundary(E). It is relatively closed in Gamma_j. To prove relative openness, take x in S_j. By (7) it is not on the other wall. It cannot be in the other material, by (1) and exposure, so it is in the other own exterior. Choose a sufficiently small own-wall chart whose closure avoids the other material and wall. Its exterior half-chart is connected and meets E, so belongs to E. All points of its wall patch are therefore in boundary(E), proving the required openness.

Connectedness of the entire original Gamma_j now gives
    S_j is either empty or all of Gamma_j.                  (8)
At least one is all, since boundary(E) is nonempty and satisfies (1). This proves complete exposure exhaustion for the original CB pair without first recombining any materials.

## 7. Both original boundaries cannot be exposed

Suppose both S_1=Gamma_1 and S_2=Gamma_2. Equation (7) makes the two boundaries disjoint. Neither can meet the other's material because it lies in boundary(E); hence
    Gamma_1 subset G_2,  Gamma_2 subset G_1.                 (9)

We first show closure(D_1) and closure(D_2) are disjoint. The connected material D_1 avoids Gamma_2, by (9). Since R^3 minus Gamma_2 is the disjoint union of the open sets D_2 and G_2, connectedness puts D_1 entirely in one of them. It cannot be contained in D_2: that would imply closure(D_1) subset closure(D_2), contradicting the nonempty Gamma_1 subset G_2 in (9). Thus D_1 subset G_2. Its closure misses the open D_2, and (9) says its interior and boundary also miss Gamma_2. Therefore closure(D_1) misses closure(D_2). This uses actual material connectedness, not merely a property of a newly formed union.

We next prove Omega=E without assuming that two own exteriors automatically have connected intersection. Let H=Omega minus E. It is open, as a union of the other open components of Omega, and bounded, since E contains the entire far exterior. If H were nonempty, its boundary would be nonempty. Every point of boundary(H) is outside Omega: at an Omega point a small connected ball belongs either to E or to one of the other components, and so cannot be a boundary point of H. Since closure(H) lies in closure(Omega), it follows that
    boundary(H) subset boundary(Omega) subset Gamma_1 union Gamma_2.
At any such point only one wall is present because the two closed obstacles are disjoint. Its sufficiently small common-fluid region is the connected exterior half-chart. That half-chart lies in E, since every original wall point is exposed. But points of H approaching this boundary point would have to lie in the same half-chart, which is impossible. Thus H is empty.

Because the closed obstacles are disjoint, the two open sets G_1 and G_2 cover R^3. On their overlap Omega=E the actual fields agree. They glue to an entire smooth Helmholtz solution U. The difference s=U-p is an entire Helmholtz solution and agrees with either original outgoing scattered field near infinity.

Here is the elementary outgoing uniqueness argument for this entire field. For an orthonormal spherical-harmonic basis Y_lm, with -Delta_(S^2)Y_lm=l(l+1)Y_lm, project s(r omega) onto Y_lm. Each radial coefficient c_lm(r) solves
    c_lm''+(2/r)c_lm'+[k^2-l(l+1)/r^2]c_lm=0
on r>0. Its two independent solutions are the spherical Hankel functions h_l^(1)(kr) and h_l^(2)(kr). The Sommerfeld condition removes the second coefficient: its leading term is a nonzero multiple of exp(-ikr)/r and (partial_r-ik) of that term has nonzero order r^-1, whereas the first Hankel term has this residual of order r^-2. Radial ODE uniqueness keeps the same outgoing coefficient for all r>0. But h_l^(1)(kr) has a nonzero singular leading term of order r^(-l-1) at 0, whereas c_lm(r) is bounded there because s is smooth. Its coefficient must also be zero. Completeness of the Y_lm then gives s=0 on every sphere and throughout R^3.

Consequently U=p. On any original wall its value is also the limit of the zero trace of its original total field, so p would vanish there. This contradicts |p(x)|=1 for every real x and the nonempty boundary of the nonempty bounded obstacle. Thus both complete original boundaries cannot be exposed.

## 8. Exactly one exposed boundary gives the original strict nesting

By Sections 6--7, exactly one complete boundary is exposed. Exchange the original labels and call its obstacle D_+, the other D_-. Then
    boundary(E)=Gamma_+,  Gamma_- intersect boundary(E)=empty.
We have E subset G_+. It is relatively open in G_+, and its relative boundary is contained in boundary(E) intersect G_+, which is empty. Thus it is relatively closed as well. The given connectedness of G_+ and nonemptiness of E imply
    E=G_+.                                                   (10)

D_- is disjoint from E, so (10) gives D_- subset closure(D_+). In fact D_- subset D_+: an interior point of the open D_- cannot lie on Gamma_+, since every neighborhood of a one-sided smooth wall point contains G_+ points, contradicting that inclusion. Therefore closure(D_-) subset closure(D_+).

If closure(D_-) met Gamma_+, the intersection point could not be interior to D_- by the preceding argument, so would lie in Gamma_- intersect Gamma_+ intersect boundary(E). This contradicts (7). Hence closure(D_-) is a subset of D_+. It is compact because D_- is bounded, and disjoint from the closed boundary Gamma_+, so it is compactly contained in D_+. Equation (10) also proves the asserted equality of the unbounded common exterior with the original outer own exterior. The entire argument has retained the two original obstacles.

## 9. Material intersection and exhaustiveness

If D_1=D_2, nonempty material intersection is part of the hypotheses. For a distinct pair with T empty, Section 8 gives strict nesting of the nonempty original material, so again the materials intersect.

For a distinct pair with T nonempty, take a transverse exposed point. In the local coordinates of Section 4 the nonempty quadrant a<0,b<0 belongs to D_1 intersect D_2. Thus the original materials intersect in this case as well.

The conditions T empty and T nonempty are exclusive and exhaustive. Sections 6--8 prove (N) exactly in the former case, and Sections 4--5 prove all of (X) in the latter. In particular, strict nesting cannot occur in (X), because strict nesting makes the two original boundaries disjoint. This completes the claimed N/X entrance.

All component and compactness statements refer to the exposed set T. The proof never assigns equality to an inaccessible common-fluid component. The only artificial extensions were the finite C^M extensions in Section 1, used for Taylor coefficients; no Helmholtz equation was imposed there. The fields used in the gluing argument in Section 7 were the original actual fields on their true open exteriors, whose union was proved to be all of R^3 in that contradiction case. This argument supplies no exclusion of either surviving alternative and no general uniqueness theorem.

## intuition
The actual finite boundary order excludes every accessible tangent secondary zero wall. This closes the transverse set before applying compactness. When the exposed transverse set is empty, CB boundary connectedness makes each original whole boundary either exposed or unexposed; two exposed boundaries would glue the actual fields to an impossible entire outgoing solution, so exactly one exposes the original outer obstacle and forces strict nesting. Hidden fluid is never silently identified.

exec
/bin/bash -lc "rg -n 'C046|phase035|SOURCE_SCOPE|original CB|\"CB\"|\"X\"|\"SC\"' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc "sed -n '1,342p' ../fact_graph/facts/ab6f20c968358530.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ab6f20c968358530
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: [e069ec44db95bf21]
glossary_introduces: {}
external_refs: [{"key": "C046_PHASE035_B", "authors": [], "title": "A complete-circle spherical-contact exclusion for the original plane", "year": 2026, "cited_for": "Only statement (B): full-circle two-side local Helmholtz fields, zero on both entire spherical bands, with all-order ambient jets matching on the whole intersection circle, have the exact finite angular support F_K and each nonzero allowed meridian coefficient is a constant complex multiple of a real function. No use of historical global S(C). Full original statement and actual acceptance evidence are embedded in proof Appendix H.", "accessible_full_sources": "workers/stage11n/results/launch-20261021/X_LOCAL_GLOBAL_INTEGRATED_GATE/HISTORICAL_SOURCE/", "actual_response_git_blob": "3287677617ca12e199b6360f8fe6d8c2b86ae463", "author_attribution": "Original C046/phase035 authorship preserved from fixed source; no named personal author supplied by its statement.", "original_proof_sha256": "5bdbef36f66bdc7c0dd8f15f1917100dcccabc64148b3ba4274031245a9931b9", "original_review_run": "20260917T170524Z_e73f5c11d6f8", "original_statement_sha256": "e73f5c11d6f85a51732cc95096da0aaa10c956ec01917c888b812877688d2093", "original_verdict": "correct; zero critical errors; zero gaps, restricted to original S(A)--(C)", "proof_git_blob": "87467922c2000da5f7e9c4e5d86c05cae75f31fc", "root_review_git_blob": "6ea4f803dae3cc084c29817b4ac14b13b65c94c5", "source_commit": "5afeef3da02a27edf671e3b35f90083fd504ec03", "source_directory": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_046/phase035/", "source_type": "historically reviewed project manuscript; not an arXiv publication", "statement_git_blob": "25cfd8512a57e8899fa74316149257eeae89f856"}]
---

## statement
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


exec
/bin/bash -lc "sed -n '878,1030p' ../fact_graph/facts/ab6f20c968358530.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 1. The exact historical local input

C046/phase035 S(B) concerns the two spheres and a full rotation-invariant
tube from STATEMENT.md. For either choice of each one-sided region, it
assumes two complex Helmholtz solutions that are smooth up to their own
whole spherical bands, vanish on those bands, and have equal one-sided
ambient jets of EVERY order at EVERY point of the intersection circle.
It does not assume an incident field or radiation.

For each integer \(m\), take the actual full-circle Fourier coefficient
\[
f_{j,m}(\rho,z)=\frac1{2\pi}\int_0^{2\pi}
v_j(\rho,z,\phi)e^{-im\phi}\,d\phi .
\tag{6}
\]
The theorem says that \(f_{j,m}=0\) on the connected meridian side if
\(m\notin F_K\). Every nonzero allowed coefficient is a constant complex
multiple of a real function on that side. The fields are actual finite
Fourier sums. The set \(F_K\) and its all-positive-multiples-of-three
quantifier are exactly those in STATEMENT.md, not an approximate cutoff.

The source is the fixed historical commit
5afeef3da02a27edf671e3b35f90083fd504ec03,
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_046/phase035/
native_phase_035/S.md, blob 25cfd8512a57e8899fa74316149257eeae89f856.
Its carrying proof is P.md, blob
87467922c2000da5f7e9c4e5d86c05cae75f31fc, in particular the boundary
finite-order lemma and Sections 1--4. The actual original response
3287677617ca12e199b6360f8fe6d8c2b86ae463 reports correct, zero critical
errors, and zero gaps for S(A)--(C). Section 6 of that proof identifies
the polynomials \(P,Q\). The original review run is
20260917T170524Z_e73f5c11d6f8.

The convergence proof below will establish each local hypothesis of S(B)
for its limiting pair. In particular we will not replace the all-order
jet condition by a claim about unsmoothed weak solutions.

## 2. Fixed-domain analytic ingredients and why they apply

We record the elementary Sobolev and elliptic facts used in the argument,
including their local proof mechanisms and the required domain hypotheses.
They are internal analytic steps, not additional proposed facts.

**Fixed-domain compactness and traces.** On a fixed bounded Lipschitz
domain, an \(H^1\)-bounded sequence has a weakly \(H^1\), strongly \(L^2\)
convergent subsequence. To obtain the strong assertion, cover the boundary
by finitely many Lipschitz graph charts, reflect through each graph, and
use a partition of unity. The graph reflection
\((y',y_3)\mapsto(y',2f(y')-y_3)\) and its inverse have bounded first
derivatives almost everywhere. The change-of-variables and chain-rule
estimates therefore give a bounded extension into \(H^1(\mathbb R^3)\),
with support in a common bounded set after a cutoff. Approximate each
extended function by its averages on cubes of side \(h\) in a fixed
enclosing cube. The cube Poincare estimate bounds the \(L^2\) error by
\(C h\) times the \(H^1\) bound. For each fixed \(h\) the averages lie in a
bounded subset of a finite-dimensional space. Taking subsequences at
\(h=2^{-l}\) proves the claimed compactness. Weak \(H^1\) subsequences
follow from the Hilbert-space bound.

On a smooth boundary patch there is a bounded linear trace map from
the local \(H^1\) space to \(L^2\) of the patch. Flattening the patch
reduces its estimate to the one-dimensional fundamental theorem and
Cauchy--Schwarz in the normal variable, integrated over the tangential
variables. Approximation defines the map on \(H^1\). Its kernel is a
closed linear subspace and hence is weakly closed. These observations
also show that a smooth diffeomorphism carries zero Sobolev trace on
one patch to zero trace on its preimage. One can exhaust an open wall
band by relatively compact patches; no condition at an artificial edge
is needed.

The fixed domains \(\Omega_j^{t_b}\) are bounded Lipschitz domains of
exactly this type. Indeed, in the meridian variables
\(s=\rho-R/2,z\), their wall equations are
\[
s^2+z^2+R(s\mp\sqrt3 z)=0.
\tag{7}
\]
For a sufficiently small disk centered at zero each is one smooth arc
through zero, and the two arcs meet transversely only at zero. On
\(s^2+z^2=t_b^2\), tangency of a wall arc to the disk circle would force
the vector \((R,\mp\sqrt3 R)\), of length \(2R\), to be parallel to
\((s,z)\). Its scalar product with \((s,z)\) is \(-t_b^2\) by (7);
this would give \(t_b=2R\), which is excluded. Thus the artificial
edges are transverse. The corresponding sides are connected and their
intersection is one connected meridian sector. Rotation through the
whole circle preserves these properties; \(\rho\) stays positive.

**Smoothness at a limiting zero wall.** Suppose an \(H^1\) function solves
\((\Delta+k^2)v=0\) on one side of a smooth wall and has zero trace
there. On any smaller chart away from other boundaries it is smooth up
to the wall. Here is the regularity mechanism used. Flattening the
smooth wall produces a uniformly elliptic divergence-form equation in
a half-box, with smooth coefficients and zero trace on its flat face.
Tangential difference quotients, tested against the corresponding
backward difference quotient of the cutoff times the forward
difference quotient, give all second derivatives with at least one
tangential derivative in \(L^2\). The elliptic coefficient of the
second normal derivative is bounded below; solving the equation for
that derivative supplies the remaining second derivative. The
commutators contain bounded derivatives of the fixed smooth
coefficients and lower derivatives already controlled. Repeating this
argument for tangential derivatives, then using the equation for the
successive normal derivatives, gives every finite \(H^s\) norm on
smaller half-boxes. Sobolev embedding gives one-sided \(C^\infty\)
regularity. Tests touching the flat face are legitimate by density of
zero-trace tests supported away from the other faces.

We use this argument only for the LIMITING spherical walls. Constants
for high derivatives of the perturbed walls are neither needed nor
asserted.

**Interior estimates in fixed physical coordinates.** If
\(\overline V\subset V'\) are fixed bounded interior regions and
\((\Delta+k^2)h=0\) on a neighborhood of \(\overline{V'}\), then for
every fixed integer \(q\ge0\),
\[
\|h\|_{H^q(V)}\le C_{q,V,V',k}\|h\|_{L^2(V')}.
\tag{8}
\]
The same statement holds when \(V'\) is an open interior region and
the buffer between \(\overline V\) and its complement is positive.
To see the estimate, testing the weak equation against
\(\eta^2\overline h\), taking real parts, and absorbing the cross term
gives
\[
\|\eta\nabla h\|_2^2
\le C_{k,\eta}\|h\|_{L^2(\operatorname{supp}\eta)}^2.
\tag{9}
\]
For nested cutoffs the identity
\[
(1-\Delta)(\chi h)
=(1+k^2)\chi h-2\nabla\chi\cdot\nabla h-(\Delta\chi)h
\tag{10}
\]
and the Fourier multiplier \((1+|\xi|^2)^{-1}\) give two derivatives
from the regularity of the right-hand side. Starting with (9), and
using successively smaller cutoffs, proves (8) for every finite \(q\).
Extension by zero of the cutoff expression is legitimate because its
support is interior. Sobolev embedding, or the Cauchy--Schwarz estimate
for the Fourier integral of its derivatives, also gives
\[
\|h\|_{C^l(\overline V)}
\le C_{l,V,V',k}\|h\|_{L^2(V')}
\quad(l=0,1,\ldots).
\tag{11}
\]
For example \(H^{l+2}\) controls the bounded continuous derivatives
through order \(l\) in dimension three. These constants concern only
fixed physical interior buffers. They contain no derivatives of a
moving wall or moving map.

## 3. Uniform geometry, legitimate pullback, and physical buffers

codex
The trace-transfer step checks out: agreement on the overlap transfers the second field’s zero trace to the part of its wall inside the first side, without using a bound on the second field. I’m now checking how that constraint passes to the limit and supports the formal-mode argument.
codex
The local argument also checks out through the limiting-field step. I reconstructed the sixth-increment resonance identity from the written recurrence without running the certificate code. The global estimates appear to use only the first field; I’m finishing the source and constant checks.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

exec
/bin/bash -lc "sed -n '1713,2277p' ../fact_graph/facts/ab6f20c968358530.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Appendix G.P — verbatim complete global proof

<!-- BEGIN G.P -->
# Proof of the integrated transfer theorem

**AUTHOR_UNVERIFIED.** All new claims below are internal steps in this
one candidate. No unverified local-stability result is invoked and no
new fact has been submitted.

Use the definitions in STATEMENT.md. A radius without an indicated
center is centered at \(o\), except for the balls in a chain.
The bound defining \(F_K\) bounds both \(m^2\) and \(n^2\), hence makes
the set finite; its dependence on \(m^2\) makes it symmetric.
Pairing \(m\) and \(-m\) gives the real factors \(t^2+m^2\) in \(P\),
with a possible additional factor \(t\); the printed \(Q\) is real
and has \(Q(0)=1\).

## 1. Interior derivatives with only a baseline field norm

Let \(v\in H^1(B_t(c))\) solve \((\Delta+k^2)v=0\).
The lift
\[
 H_v(x,z)=e^{kz}v(x)
\]
is distributionally harmonic in \(B_t(c)\times\mathbb R\), hence in the
four-dimensional ball \(B_t^4(c,0)\). The usual harmonic mean-value
argument, applied first to mollifications on smaller balls and then
passed to the distributional limit, makes this a smooth harmonic
representative. It also justifies the Poisson formula used next.
For complex \(v\) apply the same argument to its real and imaginary
parts.

By coarea there is a radius \(s\in[t/2,t)\) with
\[
 \|H_v\|_{L^2(\partial B_s^4)}^2
       \le(2/t)\|H_v\|_{L^2(B_t^4)}^2.
 \tag{27}
\]
The radius-\(s\) Poisson kernel scales as
\({\cal P}_s(z,\zeta)=s^{-3}{\cal P}_1(z/s,\zeta/s)\).
Differentiate its integral formula at the center, then use
Cauchy--Schwarz on \(\partial B_s^4\). For a spatial multiindex
\(\alpha\) this gives
\[
 |\partial_x^\alpha v(c)|
 \le c_\alpha t^{-|\alpha|-2}\|H_v\|_{L^2(B_t^4)}
 \le\sqrt2 c_\alpha e^{kt}t^{-|\alpha|-3/2}
                         \|v\|_{L^2(B_t^3(c))}.
 \tag{28}
\]
Indeed the surface factor is
\(|\mathbb S^3|^{1/2}s^{3/2}\), the differentiated kernel is bounded by
\(s^{-3-|\alpha|}\max|\partial^{(\alpha,0)}{\cal P}_1(0,\cdot)|\),
and (27) supplies \((2/t)^{1/2}\). The definition of \(c_\alpha\)
in (7) is exactly a sufficient constant for these factors.
The last inequality uses
\(\|H_v\|_{L^2(B_t^4)}\le(2t)^{1/2}e^{kt}\|v\|_{L^2(B_t^3)}\).
Summing (28) proves
\[
 \sum_{|\alpha|\le q}|\partial^\alpha v(c)|
       \le E_q(k,t)\|v\|_{L^2(B_t(c))}.
 \tag{29}
\]
This proves every finite-order interior estimate used here, with its
radius and frequency dependence; no higher norm has been assumed.

For a prescribed center \(c=c_{j,l}\) and \(x\in B_{8r}(c)\), the ball
\(B_{4r}(x)\) is contained in \(B_{16r}(c)\subset{\cal K}_j\).
The same containment holds for centers on \(S_b\), since
\(B_{16r}(c)\subset{\cal C}_b\).
The coefficient expansion in (8), (29), and (6) therefore give
\[
 \|T(Z)U_j\|_{L^2(B_{8r}(c))}\le D_T A,\qquad T=P,Q.
 \tag{30}
\]
For all such centers, \(|c-o|\le S\) and
\(|x-o|\le S+8r\), as required by \(A_T(S+8r)\).
The real or imaginary part after multiplication by any constant of
modulus one has no larger norm.

The identities \([\Delta,Z]=0\) and
\([\Delta+k^2,T(Z)]=0\) hold as Cartesian differential identities:
the linear coefficient matrix of \(Z\) is antisymmetric, so its
contraction with the symmetric Hessian vanishes and its coefficient
Laplacians vanish. Thus all the fields in (30) solve Helmholtz on their
own actual domains. No rotation orbit is required to stay in a domain,
and no wall condition is assigned to a differentiated field.

## 2. A proved three-ball estimate and its complete iteration

If \(v\) solves Helmholtz near \(\overline{B_{8r}(c)}\), consider the
same lift \(H_v\). A harmonic function in a ball has an expansion into
homogeneous harmonic polynomials. This follows, for example, by
expanding the explicit Poisson kernel on any slightly larger concentric
sphere. Their restrictions of different degree are orthogonal on
\(\mathbb S^3\). Hence
\[
 \|H_v\|_{L^2(B_s^4)}^2=\sum_{n\ge0} a_n s^{2n+4},\qquad a_n\ge0.
 \tag{31}
\]
All degrees are retained. Hölder's inequality on this nonnegative
series, including the identically zero case, proves log convexity in
\(\log s\). Since \(4r=r^{1/3}(8r)^{2/3}\),
\[
 \|H_v\|_{B_{4r}^4}
       \le\|H_v\|_{B_r^4}^{1/3}\|H_v\|_{B_{8r}^4}^{2/3}.
 \tag{32}
\]
The product \(B_{2r}^3(c)\times(-2r,2r)\) lies in \(B_{4r}^4(c,0)\).
Consequently its integral and the elementary upper cylinder bounds give
\[
 (4r)^{1/2}e^{-2kr}\|v\|_{B_{2r}^3}
 \le \|H_v\|_{B_{4r}^4},\qquad
 \|H_v\|_{B_s^4}\le(2s)^{1/2}e^{ks}\|v\|_{B_s^3}.
 \tag{33}
\]
Combining (32)--(33) yields
\[
 \|v\|_{B_{2r}(c)}
 \le\sqrt2 e^{23kr/3}\|v\|_{B_r(c)}^{1/3}
                          \|v\|_{B_{8r}(c)}^{2/3}
 \le c_3\|v\|_{B_r(c)}^{1/3}\|v\|_{B_{8r}(c)}^{2/3}.
 \tag{34}
\]
Here and below unsubscripted ball norms in propagation are \(L^2\).
The exponential frequency factor is not dropped.

Now take any sequence of centers with increments at most \(r\),
and suppose \(\|v\|_{B_{8r}(c_l)}\le M\) at all centers. Since
\(B_r(c_{l+1})\subset B_{2r}(c_l)\), if
\(\|v\|_{B_r(c_0)}\le M\delta\), \(0\le\delta\le1\), iteration gives
\[
 \|v\|_{B_r(c_m)}
 \le c_3^{1+1/3+\cdots+3^{-(m-1)}}M\delta^{3^{-m}}
 \le H M\delta^{3^{-m}}.
 \tag{35}
\]
This also holds for \(m=0\). If there are at most \(J\) steps, replace
\(3^{-m}\) by \(3^{-J}\); the inequality is preserved because
\(\delta\le1\). The terminal point and its gradient can now be bounded
by (29), with radius \(r\). In particular the \(H^1(W)\) observation
pays the starting \(L^2(B_r(c_*))\) norm and the derivative/trace loss
is paid at the terminal point by the equation.

## 3. Full baseline Cauchy control and the full outgoing representation

The sphere \(S_\rho\), \(\rho=b-24r\), encloses all original material.
For \(y\in S_\rho\), \(B_{4r}(y)\subset{\cal C}_b\). Applying (29)
to the complete \(U_j\), subtracting the unchanged plane, and using
\(|p|=1\), \(|\nabla p|=k\), \(A\ge1\), proves
\[
 f_j=s_j|_{S_\rho},\quad g_j=\partial_\nu s_j|_{S_\rho},\qquad
 \|f_j\|_{L^2(S_\rho)}+\|g_j\|_{L^2(S_\rho)}
       \le C_{\rm cau}A.
 \tag{36}
\]
The factor 2 in (9) is a harmless upper bound when passing from
pointwise estimates to this sum of norms. In particular normal
derivative control is derived from the field norm on a two-sided
fluid collar of the sphere, not presumed from an arbitrary \(H^1\)
trace at a boundary.

Let \(\Phi_k(x-y)=e^{ik|x-y|}/(4\pi|x-y|)\), with
\((\Delta+k^2)\Phi_k=-\delta\). Green's identity on the annulus outside
\(S_\rho\), with a small ball about \(x\) removed, gives
\[
 s_j(x)=\int_{S_\rho}
 \left[f_j(y)\partial_{\nu_y}\Phi_k(x-y)
                   -g_j(y)\Phi_k(x-y)\right]\,dS_y,
 \qquad |x-o|>\rho.
 \tag{37}
\]
For completeness, the normal on the inner boundary of the exterior
annulus is \(-\nu_y\), which gives exactly the signs in (37).
The outer boundary integral vanishes in the limit: for fixed \(x\),
\(\Phi_k(x-y)=O(M^{-1})\) and
\((\partial_M-ik)\Phi_k(x-y)=O(M^{-2})\) on \(|y-o|=M\).
The outgoing hypotheses on \(s_j\) make the paired integrand
\[
 s_j(\partial_M-ik)\Phi_k
          -\Phi_k(\partial_M-ik)s_j
       =O(M^{-3})+o(M^{-2}).
 \]
Its surface integral tends to zero. No source has been restricted to a
local wall: (37) uses the complete field enclosing all material.

Simultaneous rotations of \(x\) and \(y\) about the axis through \(o\)
leave \(\Phi_k(x-y)\) invariant. Thus
\[
 Z_x\Phi_k=-Z_y\Phi_k,\qquad
 Z_x^q\Phi_k=(-1)^q Z_y^q\Phi_k.
 \tag{38}
\]
The radial derivative in \(y\) commutes with \(Z_y\). In fact, writing
\(Z_y=(J_a\eta)\cdot\nabla_\eta\) for the antisymmetric matrix
\(J_a\eta=a\times\eta\) and \(n=\eta/|\eta|\), one has
\(Z_y n=J_a\eta/|\eta|=(n\cdot\nabla_\eta)(J_a\eta)\), so the commutator
vanishes. The radial derivative also commutes with \(Z_x\). Therefore
\[
 T(Z_x)\partial_{\nu_y}\Phi_k
       =T(-Z_y)\partial_{\nu_y}\Phi_k.
 \tag{39}
\]
In (38)--(39) derivatives are applied to the kernel; no derivative of
\(f_j\) or \(g_j\) is required.

Write \(x=o+\ell\theta\), \(\ell=|x-o|\), and \(t=1/\ell\).
A direct rationalization of \(|\ell\theta-\eta|-\ell\) gives
\[
 \ell e^{-ik\ell}\Phi_k(o+\ell\theta-y)
       ={\cal A}(t,\theta,y),
 \tag{40}
\]
with (10). On the specified compact set,
\(g\ge1-\rho/r_*>0\). The formula remains smooth in a full
neighborhood of \(S_\rho\), uniformly down to \(t=0\).
All the finite \(y\) derivatives in (11) are therefore continuous
and bounded on a compact set. This proves \(G_T<\infty\) directly,
including at infinity; it is not an appeal to a field-dependent
far-field constant.

Differentiate (37) using (38)--(40), then use Cauchy--Schwarz and (36).
For \(\ell\ge r_*\) the result is
\[
 |T(Z)s_j(o+\ell\theta)|
       \le \ell^{-1}G_T
          \big(\|f_j\|_2+\|g_j\|_2\big)
       \le T_T A/\ell.
 \tag{41}
\]
This proves (15), and its supremum on \({\cal A}_L\) proves (16).

It also proves the required outgoing assertion, rather than merely
pointwise decay. More precisely (37)--(40) write
\[
 T(Z)s_j(o+\ell\theta)=
       \frac{e^{ik\ell}}{\ell}\,a_{T,j}(\ell^{-1},\theta),
 \tag{42}
\]
where \(a_{T,j}\) is smooth on the compact \(t,\theta\) parameter set:
it is the full integral of the smooth kernels against the fixed
\(L^2\) Cauchy data. Differentiation under this compact integral is
justified at every finite order. Hence
\[
 (\partial_\ell-ik)T(Z)s_j
   =-\frac{e^{ik\ell}}{\ell^2}
         [a_{T,j}(t,\theta)+t\partial_t a_{T,j}(t,\theta)]
   =O(\ell^{-2}).
 \tag{43}
\]
Its complete centered FF4 coefficient is
\(F_{T,j,o}(\theta)=4\pi a_{T,j}(0,\theta)\); in the original
origin convention it is
\(F_{T,j}(\theta)=e^{-ik\theta\cdot o}F_{T,j,o}(\theta)\).
All angular modes of the original Cauchy data remain in this formula.

No unbounded-region forward norm is concealed here. For example the
same compact formula with one Cartesian derivative shows
\(|s_j|+|\nabla s_j|\le C A/\ell\) for \(\ell\ge r_*\), with \(C\)
determined by the known kernel. This follows by writing
\(\nabla_x=\theta\partial_\ell+\ell^{-1}\nabla_{\mathbb S^2}\)
in (42) for \(T=1\). Thus the full \(H^1\) norm of \(U_j\) on
\(\{b<|x-o|<2L+16r\}\) is at most
\(C' A(1+L)^{3/2}\). The plane contributes the volume term and the
scattered term contributes at most a constant times \(A L^{1/2}\).
The sharper per-ball bound used in the axial propagation below does
not need even this volume factor.

## 4. The entire outgoing DtN map, including its operator norm

Here is a direct verification of the facts about (17) needed in the
proof. For each integer \(\ell\ge0\), the outgoing radial solution can
be written
\[
 h_\ell^{(1)}(t)=
 (-i)^{\ell+1}\frac{e^{it}}{t}
 \sum_{q=0}^{\ell}
    \frac{i^q(\ell+q)!}{q!(\ell-q)!(2t)^q}.
 \tag{44}
\]
Substituting the finite polynomial in the radial equation verifies
\[
 h''+2t^{-1}h'+[1-\ell(\ell+1)t^{-2}]h=0.
 \tag{45}
\]
For clarity, after factoring \(e^{it}/t\), the polynomial \(B(t)\)
satisfies \(B''+2iB'-\ell(\ell+1)t^{-2}B=0\);
the coefficient recursion is
\(b_{q+1}=i(\ell-q)(\ell+q+1)b_q/[2(q+1)]\), \(b_0=1\).
This gives exactly (44) and terminates at \(q=\ell\).

Let \(F_\ell(t)=|t h_\ell^{(1)}(t)|^2\).
It is an even polynomial in \(t^{-1}\): coefficients in (44) have
the form \(i^q\) times real numbers, so odd powers in the product with
its conjugate cancel. Its constant term is one.
Writing \(w=th_\ell^{(1)}\) and \(L_\ell=\ell(\ell+1)\), equation
\(w''+(1-L_\ell/t^2)w=0\) implies
\[
 F_\ell'''+4(1-L_\ell/t^2)F_\ell'
                    +4L_\ell t^{-3}F_\ell=0.
 \tag{46}
\]
This follows by differentiating \(w\overline w\) three times and
substituting the real-coefficient equation for both factors.
Equating coefficients in (46) gives
\[
 F_\ell(t)=\sum_{q=0}^{\ell}c_{\ell q}t^{-2q},\qquad c_{\ell0}=1,
 \quad
 c_{\ell,q+1}=
 \frac{(2q+1)(\ell-q)(\ell+q+1)}{2(q+1)}c_{\ell q}>0
 \quad(q<\ell).
 \tag{47}
\]
In particular \(h_\ell^{(1)}(t)\ne0\) for every real \(t>0\).

The radial current
\(t^2\operatorname{Im}(\overline h h')\) is constant by (45);
the leading term of (44) at infinity sets it equal to one.
Consequently
\[
 \operatorname{Im}\frac{h'}h=\frac1{F_\ell(t)}\in(0,1],
 \qquad
 \operatorname{Re}\frac{h'}h
  =-\frac1t+\frac{F_\ell'}{2F_\ell}
  \in[-(\ell+1)/t,-1/t].
 \tag{48}
\]
It follows that
\[
 \operatorname{Im}\lambda_\ell>0,\qquad
 |\lambda_\ell|\le k+(\ell+1)/b
 \le (k+1+b^{-1})\sqrt{1+\ell(\ell+1)/b^2}.
 \tag{49}
\]
The last inequality uses
\(\ell+1\le\sqrt{\ell(\ell+1)}+1\).
With precisely the norms (18), (49) proves the bounded extension
\(\|\Lambda_b^{\rm out}\|_{H^{1/2}\to H^{-1/2}}\le C_\Lambda\).
No uniform large-degree asymptotic or finite cutoff is being assumed.

For any smooth outgoing Helmholtz field outside \(S_\rho\), expansion
in the complete orthonormal spherical harmonics reduces the equation
of each coefficient to (45), with argument \(k|x-o|\).
Its two independent solutions are \(h_\ell^{(1)}\) and its conjugate
on positive real arguments. The Sommerfeld condition eliminates the
incoming conjugate: its \((\partial_r-ik)\) term has a nonzero
multiple of \(e^{-ikr}/r\), which is not \(o(r^{-1})\).
Thus its radial logarithmic derivative at \(b\) is \(\lambda_\ell\)
for every coefficient. Smooth traces and the boundedness just proved
give equality of the whole normal trace and \(\Lambda_b^{\rm out}\)
in \(H^{-1/2}\). This proves the claimed full outgoing DtN property.
For the fields \(T(Z)s_j\), smoothness and the required outgoing
condition have already been paid in (42)--(43).

## 5. The nonzero known-plane threshold

Write \(Zp=\ell_1(x)p\), where
\(\ell_1(x)=ik[a\times(x-o)]\cdot d\) is a linear polynomial.
If \(Z^q p=R_q(x)p\), then
\[
 R_0=1,\qquad R_{q+1}=ZR_q+\ell_1R_q.
 \tag{50}
\]
The operator \(Z\) does not increase polynomial degree. If \(d\) is
not parallel to \(a\), \(\ell_1\ne0\), and induction in (50) shows
that the top homogeneous term of \(R_q\), in \(x-o\), is
\(\ell_1^q\). Since \(P\) is monic, \(P(Z)p/p\) has the same nonzero
top term with \(q=\deg P\). The degree-zero case is \(P=1\).
For axial \(d\), \(Zp=0\), so \(P(Z)p=P(0)p\).
The symmetric factors in \(F_K\) give \(P(0)\ne0\) precisely when
\(0\notin F_K\). They give \(Q(Z)p=Q(0)p=p\) in every axial case.
All of these identities retain the original translated phase
\(e^{ikd\cdot o}\).

Let \(v=P(Z)p\ne0\). It is an entire Helmholtz solution, equal to a
polynomial times the fixed plane. Suppose \({\cal B}_b v=0\).
Put \(f=v|_{S_b}\) and \(g=\partial_r v|_{S_b}\). Interior Green's
identity gives
\[
 \int_{S_b}g\overline f
       =\int_{B_b}(|\nabla v|^2-k^2|v|^2)\in\mathbb R.
 \tag{51}
\]
On the other hand \(g=\Lambda_b^{\rm out}f\), and (49) gives
\[
 0=\operatorname{Im}\int_{S_b}g\overline f
       =\sum_{\ell=0}^\infty\sum_{m=-\ell}^{\ell}
                 \operatorname{Im}\lambda_\ell\,|f_{\ell m}|^2.
 \tag{52}
\]
The smoothness of \(f\) justifies this sum. Every coefficient weight
is strictly positive, so all \(f_{\ell m}\) vanish. Thus \(f=0\)
and \(g=0\). The interior Green representation with both zero Cauchy
data makes \(v=0\) in \(B_b\); its polynomial factor must then be the
zero polynomial. This contradicts the choice of \(v\).
It proves \(b_P>0\) without presuming any lower bound on
\(\operatorname{Im}\lambda_\ell\) uniform in \(\ell\).

## 6. Propagation to the full sphere, trace loss, and \(P\) exclusion

Fix \(x\in S_b\). Append to each supplied own-fluid chain the shorter
great-circle arc on \(S_b\) from \(c_b\) to \(x\), subdivided into
arclength pieces at most \(r\). Its length is at most \(\pi b\).
All its \(B_{16r}\) buffers lie in \({\cal C}_b\) and outside all
material. The resulting number of steps is at most \(N_0\).
Every center has the a priori \(L^2(B_{8r})\) bound \(D_PA\) from
(30).

For \(w_j=P(Z)U_j\), the initial radius-\(r\) norm is at most
\(\varepsilon_P\), and also at most \(D_PA\). With
\(\delta=t_P=\min\{\varepsilon_P/A,1\}\) and \(D_P\ge1\), it is
at most \(D_PA\delta\). Formula (35), followed by (29), proves,
uniformly for every point of the entire sphere,
\[
 |w_j(x)|+|\nabla w_j(x)|
       \le E_1(k,r)H D_P A\,t_P^{\theta_0}.
 \tag{53}
\]
This pointwise argument does not introduce a sphere-covering number
or omit any part of the sphere.

For the spectral norms in (18),
\(\|f\|_{H^{1/2}}\le\|f\|_{H^1}\), where the square of the latter is
the surface integral of \(|f|^2+|\nabla_{S_b}f|^2\);
also \(\|g\|_{H^{-1/2}}\le\|g\|_{L^2}\).
The tangential gradient is bounded by the Cartesian gradient in
(53). Thus
\[
 \|{\cal B}_b w_j\|_{H^{-1/2}}
 \le (4\pi b^2)^{1/2}(1+C_\Lambda)
       E_1(k,r)H D_P A\,t_P^{\theta_0}
 \le C_PA\,t_P^{\theta_0}.
 \tag{54}
\]
These are the full value and normal-derivative trace costs, derived
from the original baseline norm and the local observation.

Section 3 makes \(P(Z)s_j\) outgoing, and Section 4 makes
\({\cal B}_b(P(Z)s_j)=0\) on the entire sphere. Therefore
\[
 {\cal B}_b w_j={\cal B}_b(P(Z)p).
 \tag{55}
\]
Equations (51)--(55) prove (20). For (21), the choice of threshold
makes the upper bound in (20) at most \(b_P/2\), even when the
minimum in (21) selects 1. This contradicts \(b_P>0\).
The argument is valid if the observation is zero; no division by an
observation or an unknown field norm occurs.

## 7. Axial propagation with a fixed phase and a paid exterior extension

Suppose now \(d\parallel a\), \(0\in F_K\), and choose the single
constant \(\beta\) in (22). The map from the compact phase circle
to the maximum of the two \(H^1(W)\) norms is continuous, so a
minimizer, when used, exists. Having chosen it, define on the
whole actual own domain
\[
 h_j=\operatorname{Im}(e^{-i\beta}Q(Z)U_j).
 \tag{56}
\]
Because \(k\) and \(Q\) are real and \(\beta\) is constant,
\((\Delta+k^2)h_j=0\). One does not change this phase at any
later center, radius, or angle.

For any center \(c\) with \(|c-o|\ge b\), all of \(B_{16r}(c)\)
is outside all material. For \(y\in B_{8r}(c)\), (41) and \(Q(Z)p=p\)
give
\[
 |h_j(y)|\le 1+|Q(Z)s_j(y)|
       \le\left(1+\frac{T_Q}{b-8r}\right)A.
 \tag{57}
\]
Thus the full \(L^2(B_{8r}(c))\) norm is at most
\(D_Q^{\rm ext}A\), independently of how far out \(c\) lies.
This is a derived exterior bound on the entire field, not a new
forward hypothesis on an enlarging region. On the original supplied
chain, (30) gives \(D_QA\), so \(M_QA\) controls every ball used.

For any \(x=o+\ell\theta\in{\cal A}_L\), append two paths to the
supplied chain: a great-circle arc on \(S_b\) from \(c_b\) to
\(o+b\theta\), then the radial segment to \(x\).
Their lengths are at most \(\pi b\) and \(2L-b\).
Subdivision gives increments at most \(r\) and at most \(N_L\)
steps in total. The original portion has the declared own-material
clearance; every appended buffer lies outside \(B_{b-16r}\),
which contains all material strictly inside it. This proves the
entire long-corridor cost, instead of inferring it from baseline
connectedness or assuming a fixed chain length as \(L\) grows.

The initial radius-\(r\) norm is at most \(M_QA\,t_Q\), by the
same minimum argument used for \(P\). Apply (35) with \(M=M_QA\),
then (29) with \(q=0,t=r\):
\[
 |h_j(x)|\le E_0(k,r)H M_QA\,t_Q^{\theta_L}
       \le C_QA\,t_Q^{\theta_L}.
 \tag{58}
\]
The bound holds at every point in the annulus. Its
volume-normalized \(L^2\) norm has exactly the same upper bound.
This proves (23), with the full deterioration \(3^{-N_L}\)
and no unproved power law for a local geometry modulus.

## 8. Phase-uniform plane lower bound and the strict axial comparison

The actual decomposition, with the same phase, is
\[
 h_j(x)=\sin(kd\cdot x-\beta)
              +\operatorname{Im}(e^{-i\beta}Q(Z)s_j(x)).
 \tag{59}
\]
Its second term need not be outgoing; no DtN identity is used for it.
The triangle inequality, (16), and (23) already imply the upper
bound for \(b_{\rm ph}(L)\) in (24).

We compute and bound that known-plane norm independently. The
volume of \({\cal A}_L\) is \(28\pi L^3/3\). For any \(\sigma>0\),
integrating first over directions parallel and perpendicular to \(d\)
gives
\[
 \int_{|y|<\sigma}e^{2ikd\cdot y}\,dy
       =\frac{4\pi}{(2k)^3}
              [\sin(2k\sigma)-2k\sigma\cos(2k\sigma)].
 \tag{60}
\]
Indeed the angular integral at radius \(u\) is
\(4\pi\sin(2ku)/(2ku)\), and its radial integral is (60).
Subtract the radius-\(L\) ball from the radius-\(2L\) ball, divide
by the annulus volume, and restore the original center \(o\).
The average of \(e^{2ikd\cdot x}\) is
\(e^{2ikd\cdot o}J(2kL)\), with \(J\) as in (25).
Since \(\sin^2 z=(1-\cos 2z)/2\), minimizing over the constant
phase gives exactly (25).

The modulus of this average is strictly below one: equality in the
triangle inequality for the average of unit complex numbers would
force \(e^{2ikd\cdot x}\) to be constant almost everywhere on the
open annulus, and then everywhere there by continuity. Its nonzero
directional derivative \(2ik e^{2ikd\cdot x}\) in direction \(d\)
rules this out. Hence \(b_{\rm ph}(L)>0\) at every positive \(L\).
For \(t=2kL\ge2\), the explicit expression gives
\[
 |J(t)|\le\frac{6+9t}{7t^3}\le\frac37<\frac12.
 \tag{61}
\]
It follows that \(b_{\rm ph}(L)^2\ge2/7>1/4\), in particular
the simpler bound \(b_{\rm ph}(L)\ge1/2\) used in the statement.

Finally fix \(L_*\) from (26), after \(A\) and the baseline geometry
have been supplied. The tail in (24) is then at most \(1/8\).
Its propagation exponent is the already paid
\(\theta_* = 3^{-N_{L_*}}\). Only now choose the local threshold
\(\varepsilon_Q^*\). If (22) holds with
\(\varepsilon_Q\le\varepsilon_Q^*\), (23) is at most \(1/4\).
Equation (59) would make a plane norm of at least \(1/2\) at most
\(1/4+1/8=3/8\), a contradiction.

This completes the integrated proof at author level. Each step used
the original complete fields, fixed \(k,d,p\), and explicitly
buffered actual-fluid regions. The argument never identified fields
on hidden common-fluid components, crossed an original material
wall, removed any original source, or rescaled the incident
coefficient. Whether the hypotheses can be supplied for a given
matching CB pair is the separate consumer question in RESULT.md.
<!-- END G.P -->


mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: arxiv 1909.10174 "Theorem 2.7" nodal planes alpha vanishing order N
web search: 
web search: Let u be a Laplacian eigenfunction in R3. Two nodal planes intersect with dihedral angle alpha*pi. If alpha is not q/p for p=1,...,N-1 and q=1,...,p-1, then the vanishing order at the origin is at least N. Cao Diao Liu Zou 1909.10174 Theorem 2.7
web search: 
web search: 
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

codex
The reference check confirms that the cited arXiv theorem is contextual and is not used to justify the curved-wall argument. The dependency checks, constants, and both physical contradiction branches pass. I’m writing the verification JSON now.
exec
/bin/bash -lc 'ls -ld /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T182925Z_10a0aa7ea541' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
drwxr-xr-x 2 ddd ddd 4096 Oct 22 02:29 /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T182925Z_10a0aa7ea541

exec
/bin/bash -lc "cat > '/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T182925Z_10a0aa7ea541/verification.json' <<'VERIFICATION_JSON'
{
  \"verification_report\": {
    \"summary\": \"The proof is correct for the complete stated OS-P/OS-Q proposition and its physical consumer with only the independently supplied first-field budget. Sequential verification of Sections 1–11 and the supplied mathematical source appendices found no critical errors or gaps.\\n\\nIn Sections 1–4, the fixed sides have the required connected Lipschitz geometry. Equality on the overlap transfers the second field's zero trace to every relatively compact patch of the second band inside the first side. This uses only the second field's individual H1 membership. First-side weak H1 compactness preserves both this internal constraint and the first-wall trace. The pullback equation involves only first derivatives of the common map, and its coefficients converge uniformly to the Euclidean coefficients. Regularity at the fixed limiting first sphere gives the one-sided smooth jet. Vanishing on the internal second half-arc makes every derivative of its composed trace zero at the crossing, supplying the second full formal trace without taking a codimension-two Sobolev trace or extending the equation through a wall.\\n\\nThe supplied C046 finite-boundary-order proof is valid: the weighted Rellich identity has the stated boundary-term sign, the shifted center supplies that sign over the required radii, and the weight comparisons and dyadic iteration yield the finite-power lower bound. The sixth-increment identity was independently reconstructed by written algebra, without executing the supplied certificate or any mathematical program. In the source's paired-monomial notation B_ab=w"'^(n+a)wbar''^b+epsilon*w''^b*wbar''^(n+a), put A=K+M. The recurrence gives H1=0, H2=-A*B_11/[4(n+1)], and H3=-K*B_21/[2(n+2)]-K*B_12/[4(n+1)]+nK*B_30/[8(n+1)(n+2)]. The terms of H4 relevant to the sixth trace are -3K*B_31/[4(n+3)]-K*B_13/[4(n+1)]+nK*B_40/[2(n+1)(n+3)]; its remaining term is proportional to B_22 and contributes zero to that trace. Only V4*H0, V2*H2, V1*H3 and V0*H4 can contribute at increment six. With D=(n+1)(n+2)(n+4)(n+5), their normalized traces after negative Laplace inversion are respectively -3nK(n''^2+6n+7)/(2D), a pair of contributions from V2*H2 and V0*H4 summing to 3nK(K+M)/(16D), and nK''^2/(16D) from V1*H3. Their total is exactly nK(4K+3M-24n''^2-144n-168)/(16D). The parity split accounts for all harmonic freedom, including coincident monomials at small n. Substitution M=1-4m''^2 gives the stated resonance. Its strict increase with positive n proves the dimension and reality conclusions. The real Helmholtz lifts and finite-boundary-order lemma then justify the passage from formal jets to actual modes. Fourier uniqueness and the P,Q filters cover every integer mode, empty F_K, and absent or zero filtered modes.'"\\n\\nSections 5–6 establish convergence on the original physical W. The fixed buffers remain inside both mapped sides; first-side norm control supplies uniform physical interior estimates. Comparing u1 with its pullback identifies the physical L2 limit, and interior estimates give the required finite-order observation convergence. Equality on W makes both fields' observations identical. The error suprema are finite and monotone, vanish at zero, and converge to zero by the stated subsequence contradiction. Compactness of the phase circle gives an attained common constant phase. Homogeneity and the separate N1=0 argument cover arbitrary complex amplitudes and zero limits.\\n\\nIn Sections 7–11, the hypotheses of e069ec44db95bf21 give equality on the unbounded common exterior; connectedness and exposure place the entire mapped overlap there. The second restriction has finite H1 norm by local regularity and a finite compact cover, without any uniform second-field estimate. The pullback calculation gives N1<=sqrt(18)*A1. Reading ab6f20c968358530 confirms that the consumed derivative, propagation, Cauchy-data, outgoing-tail, DtN and plane-comparison arguments apply individually to the first field. The new proof does not apply its two-budget final theorem under weakened hypotheses. The displayed constants, buffered paths, iteration exponents, full outgoing cancellation and positivity of b_P are valid. The P threshold forces an upper bound b_P/2; the axial Q threshold bounds the propagation and tail terms by 1/4 and 1/8 against a plane norm at least 1/2. The order of choosing all constants and then the geometric deviation is valid. The retained second chain is explicitly redundant.\\n\\nBoth cited native fact statements were checked and contain no inherited unproven residual-narrowing premise. No prohibited substantive citation to a problem statement, unsupported classical-result gesture, or undefined mathematical hypothesis was found. The contextual external reference was checked by arXiv theorem search first and then the primary paper: Definition 1.1 and Theorem 2.7 of [arXiv:1909.10174v1](https://arxiv.org/pdf/1909.10174) match the description of interior planar nodal cells and the angle restriction. Its definitions and vanishing-order convention are not substituted for the present one-sided curved-wall argument. Historical review verdicts were not used to certify the new assertions. Acceptance is restricted to the displayed controlled class; it supplies neither the independent first-field budget nor general X, N, CB or SC uniqueness.\",
    \"critical_errors\": [],
    \"gaps\": []
  },
  \"verdict\": \"correct\",
  \"repair_hints\": \"\"
}
VERIFICATION_JSON" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
codex
{
  "verification_report": {
    "summary": "The proof is correct for the complete stated OS-P/OS-Q proposition and its physical consumer with only the independently supplied first-field budget. Sequential verification of Sections 1–11 and the supplied mathematical source appendices found no critical errors or gaps.\n\nIn Sections 1–4, the fixed sides have the required connected Lipschitz geometry. Equality on the overlap transfers the second field's zero trace to every relatively compact patch of the second band inside the first side. This uses only the second field's individual H1 membership. First-side weak H1 compactness preserves both this internal constraint and the first-wall trace. The pullback equation involves only first derivatives of the common map, and its coefficients converge uniformly to the Euclidean coefficients. Regularity at the fixed limiting first sphere gives the one-sided smooth jet. Vanishing on the internal second half-arc makes every derivative of its composed trace zero at the crossing, supplying the second full formal trace without taking a codimension-two Sobolev trace or extending the equation through a wall.\n\nThe supplied C046 finite-boundary-order proof is valid: the weighted Rellich identity has the stated boundary-term sign, the shifted center supplies that sign over the required radii, and the weight comparisons and dyadic iteration yield the finite-power lower bound. The sixth-increment identity was independently reconstructed by written algebra, without executing the supplied certificate or any mathematical program. In the source's paired-monomial notation B_ab=w^(n+a)wbar^b+epsilon*w^b*wbar^(n+a), put A=K+M. The recurrence gives H1=0, H2=-A*B_11/[4(n+1)], and H3=-K*B_21/[2(n+2)]-K*B_12/[4(n+1)]+nK*B_30/[8(n+1)(n+2)]. The terms of H4 relevant to the sixth trace are -3K*B_31/[4(n+3)]-K*B_13/[4(n+1)]+nK*B_40/[2(n+1)(n+3)]; its remaining term is proportional to B_22 and contributes zero to that trace. Only V4*H0, V2*H2, V1*H3 and V0*H4 can contribute at increment six. With D=(n+1)(n+2)(n+4)(n+5), their normalized traces after negative Laplace inversion are respectively -3nK(n^2+6n+7)/(2D), a pair of contributions from V2*H2 and V0*H4 summing to 3nK(K+M)/(16D), and nK^2/(16D) from V1*H3. Their total is exactly nK(4K+3M-24n^2-144n-168)/(16D). The parity split accounts for all harmonic freedom, including coincident monomials at small n. Substitution M=1-4m^2 gives the stated resonance. Its strict increase with positive n proves the dimension and reality conclusions. The real Helmholtz lifts and finite-boundary-order lemma then justify the passage from formal jets to actual modes. Fourier uniqueness and the P,Q filters cover every integer mode, empty F_K, and absent or zero filtered modes.\n\nSections 5–6 establish convergence on the original physical W. The fixed buffers remain inside both mapped sides; first-side norm control supplies uniform physical interior estimates. Comparing u1 with its pullback identifies the physical L2 limit, and interior estimates give the required finite-order observation convergence. Equality on W makes both fields' observations identical. The error suprema are finite and monotone, vanish at zero, and converge to zero by the stated subsequence contradiction. Compactness of the phase circle gives an attained common constant phase. Homogeneity and the separate N1=0 argument cover arbitrary complex amplitudes and zero limits.\n\nIn Sections 7–11, the hypotheses of e069ec44db95bf21 give equality on the unbounded common exterior; connectedness and exposure place the entire mapped overlap there. The second restriction has finite H1 norm by local regularity and a finite compact cover, without any uniform second-field estimate. The pullback calculation gives N1<=sqrt(18)*A1. Reading ab6f20c968358530 confirms that the consumed derivative, propagation, Cauchy-data, outgoing-tail, DtN and plane-comparison arguments apply individually to the first field. The new proof does not apply its two-budget final theorem under weakened hypotheses. The displayed constants, buffered paths, iteration exponents, full outgoing cancellation and positivity of b_P are valid. The P threshold forces an upper bound b_P/2; the axial Q threshold bounds the propagation and tail terms by 1/4 and 1/8 against a plane norm at least 1/2. The order of choosing all constants and then the geometric deviation is valid. The retained second chain is explicitly redundant.\n\nBoth cited native fact statements were checked and contain no inherited unproven residual-narrowing premise. No prohibited substantive citation to a problem statement, unsupported classical-result gesture, or undefined mathematical hypothesis was found. The contextual external reference was checked by arXiv theorem search first and then the primary paper: Definition 1.1 and Theorem 2.7 of [arXiv:1909.10174v1](https://arxiv.org/pdf/1909.10174) match the description of interior planar nodal cells and the angle restriction. Its definitions and vanishing-order convention are not substituted for the present one-sided curved-wall argument. Historical review verdicts were not used to certify the new assertions. Acceptance is restricted to the displayed controlled class; it supplies neither the independent first-field budget nor general X, N, CB or SC uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
tokens used
142,690
{
  "verification_report": {
    "summary": "The proof is correct for the complete stated OS-P/OS-Q proposition and its physical consumer with only the independently supplied first-field budget. Sequential verification of Sections 1–11 and the supplied mathematical source appendices found no critical errors or gaps.\n\nIn Sections 1–4, the fixed sides have the required connected Lipschitz geometry. Equality on the overlap transfers the second field's zero trace to every relatively compact patch of the second band inside the first side. This uses only the second field's individual H1 membership. First-side weak H1 compactness preserves both this internal constraint and the first-wall trace. The pullback equation involves only first derivatives of the common map, and its coefficients converge uniformly to the Euclidean coefficients. Regularity at the fixed limiting first sphere gives the one-sided smooth jet. Vanishing on the internal second half-arc makes every derivative of its composed trace zero at the crossing, supplying the second full formal trace without taking a codimension-two Sobolev trace or extending the equation through a wall.\n\nThe supplied C046 finite-boundary-order proof is valid: the weighted Rellich identity has the stated boundary-term sign, the shifted center supplies that sign over the required radii, and the weight comparisons and dyadic iteration yield the finite-power lower bound. The sixth-increment identity was independently reconstructed by written algebra, without executing the supplied certificate or any mathematical program. In the source's paired-monomial notation B_ab=w^(n+a)wbar^b+epsilon*w^b*wbar^(n+a), put A=K+M. The recurrence gives H1=0, H2=-A*B_11/[4(n+1)], and H3=-K*B_21/[2(n+2)]-K*B_12/[4(n+1)]+nK*B_30/[8(n+1)(n+2)]. The terms of H4 relevant to the sixth trace are -3K*B_31/[4(n+3)]-K*B_13/[4(n+1)]+nK*B_40/[2(n+1)(n+3)]; its remaining term is proportional to B_22 and contributes zero to that trace. Only V4*H0, V2*H2, V1*H3 and V0*H4 can contribute at increment six. With D=(n+1)(n+2)(n+4)(n+5), their normalized traces after negative Laplace inversion are respectively -3nK(n^2+6n+7)/(2D), a pair of contributions from V2*H2 and V0*H4 summing to 3nK(K+M)/(16D), and nK^2/(16D) from V1*H3. Their total is exactly nK(4K+3M-24n^2-144n-168)/(16D). The parity split accounts for all harmonic freedom, including coincident monomials at small n. Substitution M=1-4m^2 gives the stated resonance. Its strict increase with positive n proves the dimension and reality conclusions. The real Helmholtz lifts and finite-boundary-order lemma then justify the passage from formal jets to actual modes. Fourier uniqueness and the P,Q filters cover every integer mode, empty F_K, and absent or zero filtered modes.\n\nSections 5–6 establish convergence on the original physical W. The fixed buffers remain inside both mapped sides; first-side norm control supplies uniform physical interior estimates. Comparing u1 with its pullback identifies the physical L2 limit, and interior estimates give the required finite-order observation convergence. Equality on W makes both fields' observations identical. The error suprema are finite and monotone, vanish at zero, and converge to zero by the stated subsequence contradiction. Compactness of the phase circle gives an attained common constant phase. Homogeneity and the separate N1=0 argument cover arbitrary complex amplitudes and zero limits.\n\nIn Sections 7–11, the hypotheses of e069ec44db95bf21 give equality on the unbounded common exterior; connectedness and exposure place the entire mapped overlap there. The second restriction has finite H1 norm by local regularity and a finite compact cover, without any uniform second-field estimate. The pullback calculation gives N1<=sqrt(18)*A1. Reading ab6f20c968358530 confirms that the consumed derivative, propagation, Cauchy-data, outgoing-tail, DtN and plane-comparison arguments apply individually to the first field. The new proof does not apply its two-budget final theorem under weakened hypotheses. The displayed constants, buffered paths, iteration exponents, full outgoing cancellation and positivity of b_P are valid. The P threshold forces an upper bound b_P/2; the axial Q threshold bounds the propagation and tail terms by 1/4 and 1/8 against a plane norm at least 1/2. The order of choosing all constants and then the geometric deviation is valid. The retained second chain is explicitly redundant.\n\nBoth cited native fact statements were checked and contain no inherited unproven residual-narrowing premise. No prohibited substantive citation to a problem statement, unsupported classical-result gesture, or undefined mathematical hypothesis was found. The contextual external reference was checked by arXiv theorem search first and then the primary paper: Definition 1.1 and Theorem 2.7 of [arXiv:1909.10174v1](https://arxiv.org/pdf/1909.10174) match the description of interior planar nodal cells and the angle restriction. Its definitions and vanishing-order convention are not substituted for the present one-sided curved-wall argument. Historical review verdicts were not used to certify the new assertions. Acceptance is restricted to the displayed controlled class; it supplies neither the independent first-field budget nor general X, N, CB or SC uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
