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

## proof
# Complete proof of the controlled-class physical exclusion

Original mathematical author: stage11r2b, round22.
Whole-gate preparation and self-audit: stage11n, round16. execution_backend: PHAROS.
This is the complete candidate proof for the single authorized native review. Original status labels inside the four verbatim source blocks are historical provenance.

## 1. Proof organization, attribution, and exact source interpretation

The proof consists of the integration argument in Sections 1--8 and FOUR
verbatim blocks appended below:

| Internal reference | Entire original file, relative to results/launch-20261021/ | Attribution |
|---|---|---|
| L.S | X_LOCAL_OBSERVATION_STABILITY/STATEMENT.md | stage11r2b round20, GM 5b0577465ac87917 |
| L.P | X_LOCAL_OBSERVATION_STABILITY/PROOF.md | same author candidate |
| G.S | X_COMPLETE_PROPAGATION_TAIL/STATEMENT.md | stage11r2b round21, GM 1ac24bf263a510da |
| G.P | X_COMPLETE_PROPAGATION_TAIL/PROOF.md | same author candidate |

The four blocks are complete, including all internal analytic arguments.
They are incorporated as proof text of THIS candidate, not cited as
unverified fact predecessors. Their author-status statements remain intact.
Each occurrence of STATEMENT.md inside L.P refers to L.S; each such
occurrence inside G.P refers to G.S. Section and equation references with
prefix L or G are confined to that source block. Unprefixed Sections 1--8
here refer to the integration argument. Labels (I1)--(I18) refer to this
packet's STATEMENT.md. The markers around the blocks are not source bytes.

There are two radius notations in the originals. L.S/L.P's \(R\) is
\(R_{\rm ref}\) here. G.S/G.P's enclosing-material \(R\) is
\(R_{\rm env}\) here; their \(R_{\rm ref}\) is our \(R_{\rm ref}\).
The local source's \(\rho\) is a cylindrical coordinate; the global
source's \(\rho=b-24r\) is its enclosing source-sphere radius. The local
source's \(\delta_*\) is called \(\delta_{\rm loc}\) here; the final
\(\delta_*\) of (I16) is chosen only after the global thresholds.
The derivative-order integer \(D\) in L.S is unrelated to the obstacles.
All of \(k,o,a,Z,F_K,P,Q,t_0,t_b,W\) otherwise agree literally.

The sole native fact invoked is **e069ec44db95bf21**, and only its
conclusion \(U_1=U_2\) on the unbounded common exterior \(E\) under
equality of the original full far fields. All its original CB and
coefficient-one hypotheses are present in (I3)--(I4).

The only specialized historical premise is the originally accepted
C046/phase035 local statement (B), precisely restated and applied in
L.P Sections 1, 4 and 5. Its fixed original source, proof and actual
acceptance identifiers are recorded there and in SOURCE_SCOPE.md.
The premise supplies actual finite angular support and per-mode
constant phase only after full limiting wall regularity and all-order
ambient-jet agreement have been established. Neither unverified GM
entry is a correctness source, and the historical acceptance does
not certify either new module or this integration.

## 2. Physical matching supplies exactly the local pair hypotheses

Fix the data in the statement and a physical member of its controlled
class. Suppose, for contradiction, that
\[
F_1(\theta;d,k)=F_2(\theta;d,k)\quad\text{for all }\theta\in\mathbb S^2.
\tag{IP1}
\]
The original fields, walls, incident coefficient and own exteriors meet
all hypotheses of fact e069ec44db95bf21. Its first conclusion gives
\[
U_1=U_2\quad\text{on }E.
\tag{IP2}
\]
No conclusion about a hidden component is used.

Each \(\Omega_j^{t_b}\) and their intersection are complete circular
tubes over the connected meridian sides described in L.P Section 2.
Thus \(\mathcal O^{t_b}\) is connected. Since \(\Phi\) is one common
injective map,
\[
\Omega_{1,\Phi}\cap\Omega_{2,\Phi}
  =\Phi(\mathcal O^{t_b}).
\tag{IP3}
\]
This is a connected subset of \(G_1\cap G_2\). By (I6) it meets \(E\);
the defining maximality of connected components then places all of it
in \(E\). In particular (IP2) holds throughout the FULL local overlap.
Every point of \(\Phi(\Gamma^0)\) is approached by that overlap and
belongs to both original walls. Hence the mapped circle is exposed.
The images of the transverse reference bands have independent normals:
their tangent spaces are transported by the same invertible derivative.
Each image band is a patch of the corresponding smooth actual wall,
so those are also the actual tangent spaces. This confirms the stated
X geometry and also rules out \(D_1=D_2\) for a member of this class.
No exposure information is inferred for any other intersection.

Restrict \(U_j\) to \(\Omega_{j,\Phi}\). By (I8)--(I9) the restriction
is \(H^1\) on its entire side, not only locally \(H^1\). It satisfies
the original Euclidean Helmholtz equation there because the side is
contained in its own actual fluid. Its trace on the entire band is
zero because \(\Sigma_{j,\Phi}\subset\Gamma_j\) has the same fluid
side and the original sound-soft condition holds on the whole wall.
The matching condition is (IP2)--(IP3). These are exactly the three
local hypotheses in L.S. They require no extension through material.

## 3. The two full physical norms pay the exact pullback cost

Choose the local cutoff from L.P Section 3 below \(1/4\); it can be
reduced without changing the proof. Eventually
\(d_1(\Phi)\le\delta_*\le\delta_{\rm loc}<1/4\), in particular
\(\|D\Phi-I\|_{\rm op}\le1/2\). Every singular value lies in
\([1/2,3/2]\), the determinant is positive and at least \(1/8\),
and \(\|D\Phi\|_{\rm op}^2\le9/4\).

For each actual restriction \(u_j=U_j|_{\Omega_{j,\Phi}}\), the
first-order chain rule and change of variables give
\[
\begin{split}
\|u_j\circ\Phi\|_{H^1(\Omega_j^{t_b})}^2
&=\int_{\Omega_{j,\Phi}}
 \frac{|u_j(y)|^2+
 |D\Phi(\Phi^{-1}y)^T\nabla u_j(y)|^2}
 {\det D\Phi(\Phi^{-1}y)}\,dy\\
&\le 8\int_{\Omega_{j,\Phi}}|u_j|^2
       +18\int_{\Omega_{j,\Phi}}|\nabla u_j|^2\\
&\le18\|U_j\|_{H^1(\Omega_{j,\Phi})}^2.
\end{split}
\tag{IP4}
\]
Taking square roots, then the sum of the two inequalities, yields
\[
\mathcal N_{\rm loc}
:=\sum_j\|u_j\circ\Phi\|_{H^1(\Omega_j^{t_b})}
\le\sqrt{18}\sum_j\|U_j\|_{H^1(\Omega_{j,\Phi})}
\le\sqrt{18}\,A.
\tag{IP5}
\]
The last inequality uses each full inclusion in (I8) and the actual
sum bound (I9). No extra factor is lost by replacing the sum with a
squared-sum norm; that replacement is not made. Only first derivatives
of \(\Phi\) are used.

## 4. The genuine local moduli and one common constant phase

The embedded L.P Sections 2--7 are the internal proof of (I15).
Their exact roles in this whole argument are as follows.

The common pullback satisfies the divergence-form equation with
\(A_\Phi=(\det D\Phi)D\Phi^{-1}D\Phi^{-T}\) and mass coefficient
\(\det D\Phi\). Both converge uniformly to the identity coefficients.
Weak \(H^1\)/strong \(L^2\) compactness on each fixed full side passes
the equation, both full zero traces and the entire overlap equality
to a limiting pair. Boundary regularity on the limiting spherical
bands, away from artificial edges, gives all one-sided derivatives;
limits from the open common sector give their equality at every
point of the circle. The exact historical C046(B) then applies.

For the high differential observations, L.P Section 3 first proves
that fixed physical interior buffers belong to the mapped domains.
Sections 4 and 6 identify the physical and pullback limits in \(L^2\).
Interior regularity for the fixed Euclidean equation upgrades
convergence on \(W\) to \(H^{1+\max(\deg P,\deg Q)}\). Thus the
observations are \(P(Z)u_j\) and \(Q(Z)u_j\), not the generally
different \(P(Z)(u_j\circ\Phi)\) and \(Q(Z)(u_j\circ\Phi)\).
No second derivative of a moving map is required or assumed.

C046's exact finite support kills the limiting \(P\) observation,
while \(Q\) keeps just its possible zero mode. That mode has a
constant complex phase; equality on the overlap makes one phase
work for both fields. L.P Section 7 proves boundedness and
convergence to zero of the full class suprema by a subsequence
contradiction. It covers a zero limiting pair or zero filtered
component and every empty-set or missing-zero-mode case.

For nonunit size, divide both abstract local fields by the same
positive number \(\mathcal N_{\rm loc}\), when this number is nonzero,
and restore it after the local homogeneous estimate. For the phase
minimum, positive scaling multiplies every candidate norm by that
number, so also multiplies its minimum. If the number is zero, both
fields vanish on their full sides and no division is needed.
This normalization is internal to the abstract local proof; the
physical field \(U_j=p+s_j\) used below keeps coefficient one.

Consequently (IP5) and the complete L.P yield
\[
\max_j\|P(Z)U_j\|_{H^1(W)}
 \le\sqrt{18}\,A\,\omega_P(d_1(\Phi)),
\tag{IP6}
\]
\[
\min_{\beta\in\mathbb R/(\pi\mathbb Z)}
\max_j\|\operatorname{Im}(e^{-i\beta}Q(Z)U_j)\|_{H^1(W)}
 \le\sqrt{18}\,A\,\omega_Q(d_1(\Phi)).
\tag{IP7}
\]
The phase minimum is attained because its norm is a continuous
function on the compact phase circle. Choose one representative
once, common to both fields, if the axial branch is needed.

## 5. Complete global budget, with all its hypotheses checked

The fields in (IP6)--(IP7) are the same physical total fields as in
G.S equation (2); \(k,d,o,a,P,Q\) are unchanged. The enclosing radius,
chain radius, center bound, step bound, endpoint, full annulus and
norm regions in (I3), (I7)--(I9) imply G.S (3)--(6) exactly.
The added local-side inclusion only ensures the cost (IP5); it
does not alter G.P or strengthen a global closeness assumption.
L.P's physical-buffer inclusion gives \(\overline W\subset G_1\cap G_2\)
for this range of \(\Phi\), and (I3) supplies the fixed starting ball.

The entire G.P is reproduced below. Sections 1--2 pay all finite
rotation derivatives, the terminal value and gradient, and
three-ball propagation from the baseline \(H^1\) bound. The exponent
is \(3^{-J}\) for at most \(J\) steps. Sections 3--4 pay the complete
Cauchy traces on \(S_{b-24r}\), the full sphere Green representation,
every finite rotation derivative of its known kernel, outgoing
behavior, and the all-degree outgoing DtN operator. They yield
\[
|T(Z)s_j(x)|\le T_TA/|x-o|\quad(|x-o|\ge b-16r),\qquad T=P,Q,
\tag{IP8}
\]
and \(\|\Lambda_b^{\rm out}\|_{H^{1/2}\to H^{-1/2}}\le k+1+b^{-1}\).
These estimates include all angular modes and the full contribution
of every piece of original material. There is no new forward norm
on a region growing with a later choice of \(L\).

G.P Sections 5--6 give, when \(P(Z)p\ne0\),
\[
0<b_P\le C_PA\,t_P^{\theta_0},\qquad
t_P=\min\{\varepsilon_P/A,1\},
\tag{IP9}
\]
whenever the left side of (IP6) is at most \(\varepsilon_P\).
The identity used is
\(\mathcal B_b(P(Z)U_j)=\mathcal B_b(P(Z)p)\), which cancels the
entire outgoing scattered field; positivity of \(b_P\) is proved
for the known nonzero entire plane derivative, not assumed as an
unknown source-image separation.

For the exceptional axial branch let
\(h_j=\operatorname{Im}(e^{-i\beta}Q(Z)U_j)\), with exactly the constant
phase from (IP7). Since \(Q\) is real and \(Z\) commutes with
Helmholtz, this is a real Helmholtz field on its entire own exterior.
G.P Section 7 extends each actual chain by a great-circle arc on
\(S_b\) and a radial segment to every point of
\(\mathcal A_L=\{L<|x-o|<2L\}\). The added length is at most
\(\pi b+2L-b\); all new radius-\(16r\) buffers are outside the
enclosing material. Equation (IP8) and \(Q(Z)p=p\) provide the
uniform per-ball bound used along the extension. Its full count
is \(N_L\) in (I13), so \(\theta_L\) deteriorates with \(L\).

With \(\|v\|_{{\rm av},\mathcal A_L}
=|\mathcal A_L|^{-1/2}\|v\|_{L^2(\mathcal A_L)}\), G.P Sections 7--8 give
\[
\|h_j\|_{{\rm av},\mathcal A_L}
\le C_QA\,t_Q^{\theta_L},\qquad t_Q=\min\{\varepsilon_Q/A,1\},
\]
\[
b_{\rm ph}(L)
:=\min_{\gamma\in\mathbb R/(\pi\mathbb Z)}
 \|\sin(kd\cdot x-\gamma)\|_{{\rm av},\mathcal A_L}
\le C_QA\,t_Q^{\theta_L}+T_QA/L.
\tag{IP10}
\]
The phase-uniform known-plane value is
\[
b_{\rm ph}(L)^2=\frac{1-|J(2kL)|}{2},\qquad
J(t)=\frac{3[\sin(2t)-2t\cos(2t)-\sin t+t\cos t]}{7t^3}.
\tag{IP11}
\]
In particular \(b_{\rm ph}(L)\ge1/2\) for \(L\ge k^{-1}\).
The scattered imaginary part in this calculation is bounded by
the entire tail (IP8). It is never claimed to be outgoing.
The choice of \(\beta\) is not changed at any step of the chain.

## 6. Choice and contradiction in the P branch

The calculation in G.P Section 5 shows that \(P(Z)p\ne0\) for
every nonaxial \(d\), and for axial \(d\) precisely when
\(0\notin F_K\). It includes \(F_K=\varnothing\), \(P=1\).
In this branch the fixed global parameters already determine
\(C_P,\theta_0,b_P>0\). Define \(\varepsilon_P^*\) by (I17).
The local convergence proved in L.P makes
\[
\sqrt{18}\,A\omega_P(\delta_*)\le\varepsilon_P^*
\]
possible for some positive \(\delta_*\le\delta_{\rm loc}\).
For every map with smaller deviation, monotonicity and (IP6)
supply the bound \(\varepsilon_P=\sqrt{18}A\omega_P(d_1(\Phi))
\le\varepsilon_P^*\). Equation (IP9) would imply
\[
0<b_P\le C_PA
\left(\min\{\varepsilon_P^*/A,1\}\right)^{\theta_0}
\le b_P/2.
\tag{IP12}
\]
For completeness, if the minimum in (I17) selects 1, its defining
inequality is \(b_P/(2C_PA)\ge1\), which still gives the last
inequality in (IP12). Otherwise it follows by taking the stated
power. Thus both cases contradict \(b_P>0\).

## 7. Choice and contradiction in the axial Q branch

Here \(d\parallel a\), \(0\in F_K\), \(P(Z)p=0\), and \(Q(Z)p=p\).
After fixing the original \(A\) and geometry budgets, choose \(L_*\)
from (I18), then the resulting \(\theta_*\), then the positive
\(\varepsilon_Q^*\). In particular \(\varepsilon_Q^*/A<1\), since
\(C_Q,A\ge1\). Only after these choices use the local convergence
to select \(\delta_*>0\) with
\(\sqrt{18}A\omega_Q(\delta_*)\le\varepsilon_Q^*\).

For a map with \(d_1(\Phi)\le\delta_*\), take the attained common
constant phase from (IP7) and
\(\varepsilon_Q=\sqrt{18}A\omega_Q(d_1(\Phi))\le\varepsilon_Q^*\).
At \(L=L_*\), (IP10) gives
\[
\frac12\le b_{\rm ph}(L_*)
\le C_QA(4C_QA)^{-1}+\frac{T_QA}{L_*}
\le\frac14+\frac18=\frac38,
\tag{IP13}
\]
a contradiction. The potentially tiny \(\theta_*\) has already
paid the entire longer chain. It is positive for this finite
\(L_*\), so convergence of the genuine local modulus is sufficient.
No rate of convergence or effective estimate for the required
dyadic index is inferred.

## 8. Quantifiers, scope, and the literal amount of new mathematics

The two cases exhaust the fixed incidence and fixed reference
operators. In each, the choice of \(\delta_*\) depends only on the
original \(k,d\), fixed local reference and observation set, and
the independently fixed global budgets. Neither \(\omega_T\) nor
the propagation/tail constants depend on a particular physical
pair, its unspecified remote shape, or its complete global distance
from any reference obstacle. Thus the contradictions prove (I16)
for every member of the declared class.

This conclusion is already mathematically contained in the two
complete prior author arguments once their interfaces, (IP2)--(IP7),
and the ordering of constants are made explicit. The integration
adds a precise physical statement, the actual exposure and restriction
check, the exact \(\sqrt{18}\) norm conversion, and the closed threshold
selection. It supplies no new analytic estimate beyond those texts.
Its value is one self-contained reviewable physical consumer.

All original sources, exclusive fluid, complete walls, resonant
components and both original fields remain. Only the named local
overlap is identified through \(E\). There is no assertion of
general X entry, independent general-CB response bounds, uniformly
controlled corridors from connectedness, global compactness, a
numerical deviation certificate, or general uniqueness.

The remaining text is part of this proof: it gives every analytic
step summarized in Sections 3--7, verbatim and with original
attribution. SOURCE_SCOPE.md records the exact source hashes.

# Appendix L.S — verbatim local statement

<!-- BEGIN L.S -->
# Uniform interior observations for complete local two-wall pairs

Worker: stage11r2b. Execution backend: PHAROS.
Status: **AUTHOR_UNVERIFIED; no native fact submission in this round.**
The historical input is the original accepted C046/phase035 statement (B),
in its exact local scope. Its original acceptance does not verify this new
stability proposition. Source identifiers and reading limits are in
SOURCE_SCOPE.md.

## Reference geometry and fixed operators

Fix \(k>0\), \(R>0\), \(o\in\mathbb R^3\), and a unit vector \(a\).
Choose a positively oriented orthonormal frame \((e_1,e_2,a)\). Write

\[
x=o+\rho(\cos\phi\,e_1+\sin\phi\,e_2)+za,
\qquad \phi\in\mathbb R/(2\pi\mathbb Z).
\]

Let \(c_1=o+\sqrt3Ra/2\), \(c_2=o-\sqrt3Ra/2\),

\[
b_j(x)=|x-c_j|^2-R^2,\qquad
\Gamma=\{\rho=R/2,\ z=0\},\qquad
T_t=\{(\rho-R/2)^2+z^2<t^2\}.
\]

Fix \(0<t_0<t_b<R/16\), reduced if necessary so that C046(B) applies on
\(T_{t_0}\). Fix signs \(\sigma_1,\sigma_2\in\{-1,1\}\), and set

\[
\Omega_j^t=T_t\cap\{\sigma_jb_j>0\},\qquad
\Sigma_j^t=T_t\cap\{b_j=0\},\qquad
\mathcal O^t=\Omega_1^t\cap\Omega_2^t.
\]

These are complete tubes around the entire circle, not angular patches.
Each meridian side and the meridian overlap are connected. The bounded
domains \(\Omega_j^{t_b}\) are Lipschitz; their only nonsmooth boundary
points are the transverse artificial edges at \(\partial T_{t_b}\).
Either side of each spherical band is permitted.

Fix a nonempty bounded Lipschitz open set \(W\) with
\(\overline W\subset\mathcal O^{t_0}\). The observation norm is exactly

\[
X(W)=H^1(W),\qquad
\|f\|_{H^1(W)}^2=\int_W(|f|^2+|\nabla f|^2)\,dx.
\]

Set \(K=(kR)^2\), and define the fixed finite symmetric set

\[
F_K=\left\{m\in\mathbb Z:\ 
K=3m^2+6n^2+36n+\frac{165}{4}
\text{ for some }n\in3\mathbb N_{>0}\right\}.
\]

Let

\[
Z=[a\times(x-o)]\cdot\nabla_x,\qquad
P(t)=\prod_{m\in F_K}(t-im),\qquad
Q(t)=\prod_{\substack{m>0\\m\in F_K}}\frac{t^2+m^2}{m^2}.
\]

Every empty product is one. Both polynomials are real, and \(Q(0)=1\).
They depend on the fixed reference geometry, not on a perturbed field.
Put \(D=1+\max\{\deg P,\deg Q\}\), a fixed finite integer.

## Nearby complete local pairs

A permitted map \(\Phi\) is a \(C^\infty\) diffeomorphism on a neighborhood
of \(\overline{T_{t_b}}\) onto its image. The SAME map is used for both
walls, both full sides, and their full overlap. Its distance from the
identity is measured in the fixed, scaled \(C^1\) norm

\[
d_1(\Phi)=t_b^{-1}\sup_{\overline{T_{t_b}}}|\Phi(x)-x|
 +\sup_{\overline{T_{t_b}}}\|D\Phi(x)-I\|_{\rm op}.
\tag{1}
\]

Thus the sufficient fixed differentiability index is **\(r=1\)**. Individual
maps are smooth, but no uniform second or higher derivative bound is assumed.

Define the actual domains and bands by

\[
\Omega_{j,\Phi}=\Phi(\Omega_j^{t_b}),\qquad
\Sigma_{j,\Phi}=\Phi(\Sigma_j^{t_b}).
\]

Let \(u_j\in H^1(\Omega_{j,\Phi};\mathbb C)\), \(j=1,2\), satisfy

1. \((\Delta_x+k^2)u_j=0\) weakly on its WHOLE own side
   \(\Omega_{j,\Phi}\), with the original Euclidean Laplacian.
2. Its own trace is zero on the WHOLE band \(\Sigma_{j,\Phi}\).
   No boundary condition is imposed on the artificial outer tube boundary.
3. \(u_1=u_2\) on the actual common-fluid overlap
   \(\Omega_{1,\Phi}\cap\Omega_{2,\Phi}=\Phi(\mathcal O^{t_b})\).

The complete buffered-side size is

\[
\mathcal N_\Phi(u_1,u_2)=
\|u_1\circ\Phi\|_{H^1(\Omega_1^{t_b})}
+\|u_2\circ\Phi\|_{H^1(\Omega_2^{t_b})}.
\tag{2}
\]

Both full sides are included, including their exclusive-fluid portions.
There is no incident-wave, radiation, source-selection, angular-cutoff,
or phase-normalization assumption on this local class.

## Proposition

There exist \(\delta_*>0\) and finite nondecreasing functions
\(\omega_P,\omega_Q:[0,\delta_*]\to[0,\infty)\), depending only on the
fixed data above, such that

\[
\omega_P(0)=\omega_Q(0)=0,\qquad
\lim_{\delta\downarrow0}\omega_P(\delta)
=\lim_{\delta\downarrow0}\omega_Q(\delta)=0.
\tag{3}
\]

For every permitted map and pair with \(d_1(\Phi)\le\delta\le\delta_*\),
the fixed PHYSICAL set \(\overline W\) is contained in both actual sides,
and

\[
\max_{j=1,2}\|P(Z)u_j\|_{H^1(W)}
\le\omega_P(\delta)\,\mathcal N_\Phi(u_1,u_2),
\tag{4}
\]

\[
\min_{\beta\in\mathbb R/(\pi\mathbb Z)}
\max_{j=1,2}
\|\operatorname{Im}(e^{-i\beta}Q(Z)u_j)\|_{H^1(W)}
\le\omega_Q(\delta)\,\mathcal N_\Phi(u_1,u_2).
\tag{5}
\]

In (5), a representative of \(\beta\) is a single spatially CONSTANT
real number, common to both fields. The norm is independent of its
representative modulo \(\pi\). In particular (4)--(5) give the requested
unit bounds when (2) is at most one. The minimum is attained; continuity
of a minimizing phase as the field varies is not asserted.

All differential operators in (4)--(5) act in the original Euclidean
coordinates BEFORE any optional pullback. In particular, the expressions
are not \(P(Z)(u_j\circ\Phi)\) or \(Q(Z)(u_j\circ\Phi)\).

The proposition includes \(F_K=\varnothing\), absence of \(m=0\), arbitrary
complex amplitudes, and zero limiting fields. No positive power rate or
computable size for the moduli is asserted. The proof establishes their
convergence by a compactness contradiction over the entire normalized
local class; a supremum definition alone is not used as a proof.

The scope is this fixed reference neighborhood and bounded complete local
solution class. The proposition does not provide an original-unit-plane
response bound, global propagation constants, full exterior trace or tail
bounds, or a general X/CB exclusion. RESULT.md maps its precise output
to the separately conditional B-P and B-Q budgets.
<!-- END L.S -->

# Appendix L.P — verbatim complete local proof

<!-- BEGIN L.P -->
# Proof of the uniform local observation proposition

Worker stage11r2b; execution_backend: PHAROS.
**AUTHOR_UNVERIFIED.** This is the complete new author argument, not a
native verifier verdict. All notation and quantified assumptions are in
STATEMENT.md. The sole specialized mathematical input is the original
accepted C046/phase035 S(B), stated precisely in Section 1 below. We do not
re-prove its resonance calculation or use its global scattering conclusion.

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

Take \(\delta_*<1/4\), decreasing it below as required by the fixed
observation buffers. For \(d_1(\Phi)\le\delta_*\), every singular value
of \(D\Phi\) lies between \(1-\delta_*\) and \(1+\delta_*\). Its
determinant \(J_\Phi\) is positive. Both \(J_\Phi\) and its inverse
are uniformly bounded, as are \(D\Phi\) and its inverse.

For \(v_j=u_j\circ\Phi\), the chain rule and change of variables give
\[
\nabla_xv_j=D\Phi(x)^T(\nabla_yu_j)(\Phi(x)),
\tag{12}
\]
and hence a constant \(C_0\), independent of the permitted map, such that
\[
C_0^{-1}\|v_j\|_{H^1(\Omega_j^{t_b})}
\le \|u_j\|_{H^1(\Omega_{j,\Phi})}
\le C_0\|v_j\|_{H^1(\Omega_j^{t_b})}.
\tag{13}
\]
The constants need only the first derivative and determinant bounds.

The EXACT pullback equation is
\[
\int_{\Omega_j^{t_b}}
A_\Phi\nabla v_j\cdot\nabla\overline\psi
-k^2J_\Phi v_j\overline\psi=0,
\quad \psi\in C_c^\infty(\Omega_j^{t_b}),
\tag{14}
\]
where
\[
A_\Phi=J_\Phi D\Phi^{-1}D\Phi^{-T}.
\tag{15}
\]
The inverses in (15) are matrix inverses of \(D\Phi(x)\) at the same
reference point \(x\). Equation (14) follows by using
\(\psi\circ\Phi^{-1}\) as the physical test. It is not the Euclidean
Helmholtz equation for \(v_j\). If \(d_1(\Phi_\nu)\to0\), then
\[
\|A_{\Phi_\nu}-I\|_\infty+
\|J_{\Phi_\nu}-1\|_\infty\longrightarrow0.
\tag{16}
\]

Choose fixed open sets with positive buffers,
\[
\overline W\subset V_0,\quad
\overline{V_0}\subset V_1,\quad
\overline{V_1}\subset V_2,\quad
\overline{V_2}\subset\mathcal O^{t_0}.
\tag{17}
\]
They can, for instance, be finite unions of small balls with further
open neighborhoods between the displayed compact sets. All are bounded.
Their definition is made once for the fixed reference, not for a field.

For every sufficiently small \(\delta_*\), all of
\(\overline{V_2}\) lies in each ACTUAL domain
\(\Phi(\Omega_j^{t_b})\). A direct proof avoids any unproved set
identification. Write \(\Phi=I+h\), let \(y\in\overline{V_2}\), and
let \(b=\|h\|_\infty\le t_b\delta_*\). The closed ball
\(\overline{B(y,2b)}\) lies in both reference sides when \(b>0\) and
\(2b\) is smaller than their fixed distance from \(\overline{V_2}\).
The map \(x\mapsto y-h(x)\) maps this ball into itself and is a
contraction, since \(\|Dh\|<1/4\) and the whole segment between two
points stays in this ball. Its fixed point satisfies \(\Phi(x)=y\)
and belongs to both reference sides. If \(b=0\), inclusion is the
identity-map assertion. This proves the inclusion uniformly.

By further reducing \(\delta_*\), also
\(\Phi(\overline{V_0})\subset V_1\), and the segment from each
\(x\in\overline{V_0}\) to \(\Phi(x)\) lies in \(V_1\). Only displacement
and fixed buffer distances enter this reduction.

The map is common and injective, so
\[
\Phi(\Omega_1^{t_b})\cap\Phi(\Omega_2^{t_b})
=\Phi(\mathcal O^{t_b})
\tag{18}
\]
exactly. Consequently
\[
v_1=v_2\text{ on }\mathcal O^{t_b},\qquad
\operatorname{Tr}_{\Sigma_j^{t_b}}v_j=0.
\tag{19}
\]
No field is pulled across its own wall or into common material. The
first identity is a statement about the whole pulled-back overlap.

## 4. Compactness of the entire normalized pair and its boundary limit

Consider any sequence of permitted maps and complete pairs with
\[
d_1(\Phi_\nu)\longrightarrow0,\qquad
\|v_{1,\nu}\|_{H^1(\Omega_1^{t_b})}
+\|v_{2,\nu}\|_{H^1(\Omega_2^{t_b})}\le1,
\quad v_{j,\nu}=u_{j,\nu}\circ\Phi_\nu.
\tag{20}
\]
Apply the fixed-domain compactness from Section 2 to both sequences
and take a common subsequence. There are \(v_j\in H^1(\Omega_j^{t_b})\)
such that
\[
v_{j,\nu}\rightharpoonup v_j\text{ in }H^1,\qquad
v_{j,\nu}\longrightarrow v_j\text{ in }L^2.
\tag{21}
\]
Weak lower semicontinuity gives
\(\|v_1\|_{H^1}+\|v_2\|_{H^1}\le1\). There is no positive lower bound
on either limiting norm.

Use (16) and (21) in (14). For a fixed test function, the contribution
of \(A_{\Phi_\nu}-I\) tends to zero by the uniform \(H^1\) bound, the
remaining gradient term passes by weak convergence, and the mass term
passes by strong \(L^2\) convergence and \(J_{\Phi_\nu}\to1\).
Thus
\[
(\Delta+k^2)v_j=0\text{ on }\Omega_j^{t_b}.
\tag{22}
\]

Each \(v_{j,\nu}\) has zero trace on the same reference band by (19).
The weak closedness of the zero-trace subspace, applied on every
relatively compact wall patch, gives
\[
\operatorname{Tr}_{\Sigma_j^{t_b}}v_j=0.
\tag{23}
\]
By (19), the difference \(v_{1,\nu}-v_{2,\nu}\) is zero on
\(\mathcal O^{t_b}\). Restricting the two strong \(L^2\) convergences
in (21) proves
\[
v_1=v_2\quad\text{on }\mathcal O^{t_b}.
\tag{24}
\]
These steps use both full-side norms and both full-band zero traces.
No agreement on only a shrinking overlap is being substituted.

The boundary regularity argument of Section 2 applied to (22)--(23)
makes \(v_j\) smooth up to \(\Sigma_j^{t_0}\); the artificial edges
are a positive distance away. Its interior representative is smooth
as well. The common overlap in (24) approaches EVERY point of
\(\Gamma\): the two reference wall arcs are transverse, and each
chosen pair of strict sides contains a meridian sector with vertex
at their intersection. For a point \(x_0\in\Gamma\) and any Cartesian
multiindex \(\alpha\), take a sequence in this open overlap tending
to \(x_0\). Interior equality gives equality of the \(\alpha\)-th
derivatives along the sequence. Continuity of the respective
one-sided derivatives up to the walls gives
\[
\partial^\alpha v_1(x_0)=\partial^\alpha v_2(x_0).
\tag{25}
\]
This proves the full ambient-jet hypothesis, for all orders and the
whole circle. It is derived for the limit, not assumed to converge
from high boundary derivatives of the perturbed fields.

## 5. Exact observations of the limiting pair

Equations (22)--(25), smoothness, both bands, and the complete circle
verify all hypotheses of the historical local theorem in Section 1.
It gives the actual finite sum
\[
v_j(\rho,z,\phi)=\sum_{m\in F_K}f_{j,m}(\rho,z)e^{im\phi}.
\tag{26}
\]
Here \(Z=\partial_\phi\) on the reference tube. The all-mode statement
(26), rather than a truncated approximation, implies
\[
P(Z)v_j=0\quad\text{on }\Omega_j^{t_0}.
\tag{27}
\]
Also
\[
Q(Z)v_j=
\begin{cases}
f_{j,0},&0\in F_K,\\
0,&0\notin F_K.
\end{cases}
\tag{28}
\]
The allowed \(m=0\) coefficient, if nonzero, has a spatially constant
complex phase by the same local theorem. Therefore on \(W\) there
exists a constant \(\beta_0\in\mathbb R/(\pi\mathbb Z)\) for which
\[
\operatorname{Im}(e^{-i\beta_0}Q(Z)v_j)=0,\qquad j=1,2.
\tag{29}
\]
To use the SAME phase for both \(j\), observe that (24) and interior
smoothness give \(Q(Z)v_1=Q(Z)v_2\) on \(W\). A phase supplied for
the first field therefore works for the second there. If this common
function is zero, take \(\beta_0=0\).

When \(F_K=\varnothing\), (26) says both fields vanish, and \(P=Q=1\);
all of (27)--(29) hold. When \(0\notin F_K\), (28) vanishes even if
there are nonzero allowed modes, and again any phase works. No
division by a field, a mode amplitude, or a limiting norm occurs.
Different nonzero modes in (26) are allowed different phases: (29)
is a conclusion about \(Q(Z)v_j\), not about the entire unfiltered
field \(v_j\).

## 6. Strong convergence of the fixed high-order physical observations

The physical functions \(u_{j,\nu}\) are all defined on \(V_2\) for
large \(\nu\), by Section 3. Their physical \(H^1(V_2)\) norms are
uniformly bounded by (13) and (20). They solve the SAME constant
coefficient Helmholtz equation there. Thus (8)--(11) give, in
particular,
\[
\sup_{\nu,j}\|\nabla u_{j,\nu}\|_{L^\infty(V_1)}<\infty.
\tag{30}
\]
Every segment joining \(x\in V_0\) to \(\Phi_\nu(x)\) stays in \(V_1\).
Since \(v_{j,\nu}(x)=u_{j,\nu}(\Phi_\nu(x))\), the fundamental theorem
along that segment proves
\[
\|u_{j,\nu}-v_{j,\nu}\|_{L^2(V_0)}
\le |V_0|^{1/2}
 \|\nabla u_{j,\nu}\|_{L^\infty(V_1)}
 \|\Phi_\nu-I\|_{L^\infty(T_{t_b})}
\longrightarrow0.
\tag{31}
\]
Combine (21) and (31) to get \(u_{j,\nu}\to v_j\) in \(L^2(V_0)\).
Both terms now solve Euclidean Helmholtz on the fixed set \(V_0\).
Apply (8) to their difference and to the fixed buffer
\(\overline W\subset V_0\). It yields
\[
\|u_{j,\nu}-v_j\|_{H^D(W)}
\le C_D\|u_{j,\nu}-v_j\|_{L^2(V_0)}
\longrightarrow0.
\tag{32}
\]
This argument works for each prescribed finite derivative order.
It does not differentiate a pullback \(D\) times or assume a
uniform analytic radius near the moving walls.

A polynomial \(T(Z)\) of degree \(M\) is a differential operator of
order at most \(M\) whose coefficients are fixed smooth polynomials
in \(x-o\). The product rule on the bounded set \(W\) gives
\[
\|T(Z)h\|_{H^1(W)}\le C_{T,W}\|h\|_{H^{M+1}(W)}.
\tag{33}
\]
Taking \(T=P,Q\) in (33) and using (32) proves
\[
P(Z)u_{j,\nu}\to P(Z)v_j,\qquad
Q(Z)u_{j,\nu}\to Q(Z)v_j
\quad\text{strongly in }H^1(W).
\tag{34}
\]
The first limits vanish by (27). For the second use the ONE fixed
phase \(\beta_0\) of the limiting pair in (29). Taking imaginary
parts is a contraction on the underlying real \(H^1\) space, so
\[
\max_j\|\operatorname{Im}
(e^{-i\beta_0}Q(Z)u_{j,\nu})\|_{H^1(W)}\longrightarrow0.
\tag{35}
\]
This conclusion remains valid if the limiting pair, or just its
filtered component, is zero.

This is the reason \(r=1\) suffices for the stated observations:
first derivatives of the map control the weak equation and norm,
while all high-order estimates are made on fixed physical interior
sets for the original Euclidean PDE.

## 7. Uniform moduli, their convergence, and arbitrary amplitudes

For \(0\le\delta\le\delta_*\), let \(\mathcal A_\delta\) be the class
of ALL permitted maps and pairs with \(d_1(\Phi)\le\delta\) and
\(\mathcal N_\Phi\le1\). No mode or phase restriction is added.
For a member of this class set
\[
E_P=\max_j\|P(Z)u_j\|_{H^1(W)},\qquad
E_Q=\min_{\beta\in\mathbb R/(\pi\mathbb Z)}
\max_j\|\operatorname{Im}(e^{-i\beta}Q(Z)u_j)\|_{H^1(W)}.
\tag{36}
\]
The phase function is continuous and its norm has period \(\pi\);
minimization on the compact interval \([0,\pi]\) proves attainment.
The physical fields agree on a neighborhood of \(W\), so their
filtered observations agree there too; keeping the maximum makes
the pair formulation explicit.

The interior estimates (8), (13), and (33) give a common finite upper
bound for \(E_P,E_Q\), independent of the member of
\(\mathcal A_{\delta_*}\). Define
\[
\omega_P(\delta)=\sup_{\mathcal A_\delta}E_P,\qquad
\omega_Q(\delta)=\sup_{\mathcal A_\delta}E_Q.
\tag{37}
\]
The classes contain at least the zero pair for the identity map.
The functions are finite and nondecreasing. At \(\delta=0\) the
map is the identity on the tube. Boundary regularity, matching on
the overlap, and the argument of Sections 4--5 apply directly,
so both suprema are zero.

Here is the essential convergence proof. If
\(\omega_P(\delta)\not\to0\), there are an \(\epsilon>0\), a
sequence \(\delta_\nu\downarrow0\), and members of
\(\mathcal A_{\delta_\nu}\) with \(E_P\ge\epsilon\), after decreasing
\(\epsilon\) to accommodate approximation of the supremum.
Sections 4--6 furnish a subsequence with \(E_P\to0\), a
contradiction. If \(\omega_Q(\delta)\not\to0\), make the same
selection with \(E_Q\ge\epsilon\). For the subsequence, (35) gives
one candidate constant phase with defect tending to zero. The
minimum \(E_Q\) is no larger than that defect, a contradiction.
Thus both limits in (3) are proved. No modulus or positive power
rate was assumed in this contradiction.

For an unnormalized pair with \(N=\mathcal N_\Phi>0\), divide BOTH
fields by the positive real scalar \(N\). All domain, equation,
trace, and matching hypotheses persist and the new size is one.
The errors in (36) are homogeneous under this division, including
the phase minimum. Multiplying the unit estimates by \(N\) proves
(4)--(5). If \(N=0\), both \(H^1\) functions vanish and the same
inequalities hold. This permits all original complex amplitudes;
it does not select a real phase before taking a limit.

## 8. Coordinate and scope checks

The result observes \(P(Z)u_j\) and \(Q(Z)u_j\) at fixed PHYSICAL
points of \(W\). Inclusion of those points was proved by the
contraction argument, so no identification with unavailable
points is hidden. If observations instead need to be recorded as
\([P(Z)u_j]\circ\Phi\) or \([Q(Z)u_j]\circ\Phi\) on \(W\), the same
sequential proof still gives convergence in \(H^1(W)\): apply (32)
on a slightly larger fixed neighborhood and at sufficiently high
finite order to get \(C^2\) convergence of the filtered fields;
composition converges in \(H^1\) by \(\Phi\to I\) in \(C^1\) and
the first-order chain rule. The exact limits remain (27)--(29).
This optional observation convention also admits moduli by Section 7.

In contrast, no estimate for \(P(Z)(u_j\circ\Phi)\) is asserted
under only \(C^1\) control when high derivatives are present.
Those expressions differentiate the map repeatedly. They are
also not the fixed physical commuting operators needed by the
consumer. For the latter, writing \(Z=b(x)\cdot\nabla\), the
matrix \(\nabla b\) is skew symmetric and \(\Delta b=0\); therefore
\[
[\Delta,Z]h
=2\sum_{\ell,r}(\partial_\ell b_r)\partial_{\ell r}h=0.
\tag{38}
\]
Consequently \(P(Z)u_j\) and the real field
\(\operatorname{Im}(e^{-i\beta}Q(Z)u_j)\) solve Helmholtz on their
actual physical domains. A general pushed-forward tangential
operator does not have (38); no such replacement has been made.

Only the limiting pair was Fourier decomposed, on its complete
reference tube. Every perturbed field retained all angular
frequencies, both real components, both full sides, and all
contributions that might have produced that field. Compactness
was not obtained by deleting a tail. The proof imposes no global
bound, incident wave, or absence of resonance. Its exact new
conclusion is the local uniform observation proposition; the
independent original-p budgets are explicitly left in RESULT.md.
<!-- END L.P -->

# Appendix G.S — verbatim global statement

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

# Appendix H — exact carrying historical reference and original acceptance evidence

This appendix supplies source evidence for the sole specialized external premise,
C046/phase035 S(B), at fixed original commit
5afeef3da02a27edf671e3b35f90083fd504ec03. It is a previously reviewed project
manuscript, not an arXiv publication and not a native fact of this project.
The complete original statement follows verbatim so that its symbols and scope
are available in this submission. Only its part (B) is invoked in this proof;
part (A) records its historical formal background and part (C) is not used.
The full original response and root review are then reproduced as evidence of
the original acceptance. Their historical operation names, commands, links and
run identifiers are quoted records, not current execution instructions or
claims that this new candidate has already passed.

The original directory is
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_046/phase035/.
Exact fixed-commit source identities:

- native_phase_035/S.md: Git blob 25cfd8512a57e8899fa74316149257eeae89f856;
  SHA256 e73f5c11d6f85a51732cc95096da0aaa10c956ec01917c888b812877688d2093.
- native_phase_035/P.md: Git blob 87467922c2000da5f7e9c4e5d86c05cae75f31fc;
  SHA256 5bdbef36f66bdc7c0dd8f15f1917100dcccabc64148b3ba4274031245a9931b9.
- native_phase_035/resp1_body.json: Git blob 3287677617ca12e199b6360f8fe6d8c2b86ae463;
  SHA256 4421d87b70306fc3ca4e1fa1af51a249f2bf38d8d1815163627963937050b4c6.
- verification/req1/results/20260917T170524Z_e73f5c11d6f8/RESULT.md:
  Git blob 6ea4f803dae3cc084c29817b4ac14b13b65c94c5;
  SHA256 2aa325ea41eee347db7457d248f6850fb4fcbb205556c0fb0871430a7a1db240.

All four exact blobs, including the complete historical proof, are accessible
in this new packet's HISTORICAL_SOURCE directory and in the project-local
materials/rethlas-history-20261021/repository.git at the fixed commit.
The gate preparer read the complete original S, actual response and root
review, and reused the already recorded original-P reading and review scope.
No new historical resonance computation, certificate replay, or proof of S(A)
is asserted. The copied complete original P remains a source artifact.

Applicability is proved internally in L.P Sections 2--5: the weak limiting
fields are on the full rotational reference tube and either prescribed side;
both full-band zero traces pass to the limit; fixed smooth wall regularity
makes the limits smooth up to their own bands; equality on the full open
overlap yields every ambient jet at every circle point. These are precisely
S(B)'s hypotheses. Its conclusion concerns actual Fourier coefficients and
constant meridian phases, not only formal series. The original-p exterior
exclusion S(C), historical computational certificate, and contextual arXiv
paper are not additional premises of the present argument.

## H.S — complete original C046 statement, verbatim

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

## H.R — complete actual original response, verbatim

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

## H.V — complete original root review, verbatim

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

## intuition
Original author stage11r2b's complete local compactness and explicit global propagation/tail argument, integrated as one physical controlled-class exclusion. Whole-gate preparation by stage11n preserves the mathematical text and all four embedded original blocks; the single specialized historical C046(B) premise is fully stated with exact original acceptance evidence and structured source binding. Independent A and actual corridor geometry are fixed before all thresholds. No general X or CB claim.
