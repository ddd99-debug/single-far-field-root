# Direct plane-wave full-action bulk residual: bounded feasibility screen

sub3, 2026-10-21 UTC. AUTHOR advice only. This answers
tasks/helper_full_action_residual_architecture_20261021.md.
The earlier 722-line shrinking-margin report and all source audits are
preserved. No computation, gate, actor, assignment, shared-store edit,
Goal change, or outward publication was made.

**Conclusion.** The proposed full-action bulk approximation does **not**
follow from (35) and the accepted boundary-current expansion. There is,
however, a concrete direct-plane construction worth one bounded probe.
Its first new unpaid statement is a **Dirichlet glancing Poisson-field
construction, with controlled complex-normal bulk error and all-order
matching to the outgoing first transverse mode on a logarithmic
overlap**. Matching the value of the current alone does not establish
that statement.

The new quantitative inverse has a real use: once that construction and
the subsequent global patching produce the right weighted forcing
defect, any desired fixed algebraic current-error order can be obtained
by increasing a finite truncation order. The old exponential loss in
this error transfer has disappeared under the stated assumption.
Neither the missing construction nor its boundary/normal matching has
thereby been proved.

Direct use of the original plane can avoid a point-source-to-plane
limit. It does so only if the glancing **field**, its boundary data, and
its outgoing choice are constructed from that plane. Substituting the
new leading boundary coefficient into a point-source formula does not
perform this replacement.

## 1. The sole new estimate assumed, and its exact consumer

Use exactly the finite-list analytic, strictly convex,
positive-curvature compact-similarity class of the previous report:
\[
 \mathcal C=\{aRB_j+v:\ a_-\le a\le a_+,\ R\in SO(2),\
                       |v|\le Z_0,\ 1\le j\le J\}.
\]
The incidence is every \(\alpha\in\mathbb S^1\), the incident field is
\(p(x)=e^{iK\alpha\cdot x}\) with coefficient one, and
\(w=K^{-1}\partial_\nu U\). These are auxiliary convex-family
quantifiers, not an alteration of the unrestricted fixed PROBLEM.

Let \(N=K^{1/3}\), \(\omega=e^{i\pi/3}\),
\(\lambda=2^{-1/3}(\sqrt3/2)a_1\), where \(\operatorname{Ai}(-a_1)=0\)
is the first Airy zero. In periodic arclength and complex normal
coordinates \(X(s)+\omega t\nu(s)\), write
\[
 A(s,t)=1+\omega\kappa(s)t,\qquad
 P_K=-\omega^{-2}A^{-1}\partial_t(A\partial_t)
       -A^{-1}\partial_s(A^{-1}\partial_s)-K^2.                 \tag{1}
\]
Let \(\Gamma_\pm=\lambda S_\pm\), with
\(S_\pm=\int\kappa^{2/3}\,ds\) along the two oriented shadow paths
from the actual tangencies, and
\(\Gamma=\min(\Gamma_+,\Gamma_-)\) on shadow, zero on illumination.
The action in every bulk norm below is this same function of \(s\);
it is independent of \(t\).

Assume precisely (35) of
[the earlier report](sharp_margin_uniformity_feasibility.md), on
\[
 b_K=c_b A_0\frac{\log K}{N},\qquad
 C_{b_K}=(\mathbb R/L_B\mathbb Z)\times(0,b_K):
\]
for every periodic \(e\in H^2(C_{b_K})\) with zero traces at both
normal ends,
\[
 \left\|e^{N\Gamma}K^{-1}\partial_t e|_0\right\|_2
 \le C\frac{K^{A_0\Gamma_*-2/3}}{\log K}
                 \left\|e^{N\Gamma}P_Ke\right\|_2.             \tag{2}
\]
Here the constants, collar regime and \(\Gamma_*\) are those of that
interface, uniformly in the stated family and incidence.
The factor \(\omega^{-1}\) converts to the physical current.

No other unverified conclusion of that report is silently assumed.
In particular, (2) is not a boundary lifting theorem, a normal
continuation theorem, or an estimate of the exact source at the top of
the shrinking collar. Max3's separate task owns its energy proof,
thin-width estimates and exact-source cutoff estimates. They are not
re-proved here.

If a proposed approximation \(V_M\) belongs to the same two-ended
Dirichlet domain as the exact cut-off field \(U_c\), the needed estimate
is
\[
 \|e^{N\Gamma}(P_KU_c-P_KV_M)\|_{L^2(C_{b_K})}
                       \le C_MK^{-M}.                        \tag{3}
\]
It then gives
\[
 \|e^{N\Gamma}(w-w_M)\|_{L^2(\partial B)}
 \le C_M(\log K)^{-1}K^{-M-2/3+A_0\Gamma_*},\qquad
 w_M=\omega^{-1}K^{-1}\partial_tV_M|_0.                       \tag{4}
\]
This is an absolute weighted complex-current error. It is not an
error divided by either branch or by their possibly cancelling sum.
For a desired fixed order \(K^{-H}\), a fixed
\(M>H+A_0\Gamma_*-2/3\) suffices.

## 2. Paid input, with its actual scope

| Input | Available content | Content it does not supply |
| --- | --- | --- |
| Native 51d952a7eaff5c6e, conclusion (2) | Actual unit-plane current has \(\|q\|_2\le CK\), uniformly on the finite-list similarity class and all incidence directions. | An Airy-scale lower bound or a bulk glancing expansion. |
| Native 0cd40f0fda527b7d, proof §3 | Exact outgoing layer, its complex-normal branch, qualitative \(H^2\) membership at each finite \(K\), physical zero trace and \(\partial_tU|_0=\omega q\); complete source-cutoff identity. | Quantitative high-order normal asymptotics, or its fixed-width constants evaluated at \(b_K\). |
| Native 4a6b18fc73ef4082, entire proof read | Actual boundary-symbol input; derivation of the first illuminated correction from the full current equation; exact principal glancing normalization; relative first-pole control on fixed logarithmic strips; both physical phases retained. | A complex-normal field parametrix, all transverse profiles, or all-order matching of such profiles to the shadow transport system. |
| ER06/ER09 and DGS07 | Arbitrarily high fixed algebraic boundary-current expansions, with tangential derivative estimates, for the actual plane-wave problem. | A full-action weighted bulk remainder. |
| ZF83/84 | Genuine two-oriented-path complex approximation and exponentially weighted defect/correction mechanisms in their stated kernel geometries. | Automatic direct-plane normalization, differentiated remainder on the present collar, or the required family-uniform theorem. |
| Assumption (2) | Polynomial propagation of a properly weighted, homogeneous-domain bulk error to a current error. | Construction of that error or payment of boundary mismatch. |

The accepted 4a statement is about its specified two reference bodies
and the SAME 459d balanced sequence. Its source proof begins with a
general fixed convex plane-wave problem and checks incidence uniformity
for those references; its final statement must not be recast as an
accepted all-family bulk theorem. A probe formulated on \(\mathcal C\)
must give its own finite-list/all-incidence bookkeeping. Similarities
require no shape-differentiation theorem: at \(x=aRy+v\),
\[
 w_{B,K,\alpha}(x)
   =e^{iK\alpha\cdot v}
       w_{B_j,aK,R^{-1}\alpha}(y).                            \tag{5}
\]
The action scales by \(a^{1/3}\), so \(N\Gamma_B\) is the reference
action at frequency \(aK\). The unit-modulus translation factor in
(5) must remain in the complex formula.

### What the accepted normalization establishes

Use 4a's \(V=K^{-1}e^{-iK\alpha\cdot X}q\). On its glancing charts,
for arbitrary fixed \(L\) and finitely many tangential derivatives,
\[
 V=\sum_{\ell,m}K^{-1/3-2\ell/3-m}
       b_{\ell m}(\alpha,s)\Psi^{(\ell)}(N\zeta(\alpha,s))+R_L,
 \qquad |\partial_s^jR_L|\le C_{L,j}K^{-L+j/3}.                \tag{6}
\]
At a tangency of radius \(r\), with \(v\) the normal angle increasing
into shadow, it identifies
\[
 \zeta=-b_rv+O(v^2),\quad
 b_{00}=-\frac{2i}{a_0b_r}+O(v),\quad
 b_r=(r/2)^{1/3},\quad a_0=4\pi e^{-i\pi/3}.                  \tag{7}
\]
The derivation uses the actual equation
\(q+2D_Kq=2\partial_\nu p\), including its remote portion, to obtain
the illuminated coefficient \(d_1=\kappa/(\alpha\cdot\nu)^2\).
Thus (7) is more than a frozen model normalization.

The proof then pays the additive remainder on \(u=Nv\le D\log K\)
by taking \(L\) sufficiently large compared with
\(\beta b_rD\), where \(\beta=\operatorname{Im}(a_1\omega)\).
It keeps the full canonical \(\Psi\), and separately records the
next-pole error. This gives an actual \(1+o(1)\) relative statement
there. It does not say that retaining just (7) gives an error of every
fixed order. The \(O(v)\) coefficients, nonlinear coordinate, higher
symbols and transport corrections must all be retained to achieve
that stronger accuracy.

### What the published symbol theorem actually controls

DGS07 Theorem 5.1 and Remark 5.2 concern the **boundary** function
\(V(s,K)\) and its \(S^\mu_{2/3,1/3}\) remainder. Corollary 5.3 gives
the normalized exponent
\(-\min\{2(L+1)/3,M+1\}+j/3\).
ER09 Theorem 2.1 gives, after dividing its current by \(K\),
\(-1-\min\{2P/3,Q\}+j/3\); ER06 prints instead
\(-1-\min\{2P/3,Q+1/3\}+j/3\).
All allow arbitrarily high fixed order. These exponents should not
be merged into a single claimed quotation.

DGS07's complete proof through (5.15), pp.496–498, explicitly permits
arbitrary smooth continuation of the Airy coefficients into deep
shadow at this algebraic precision. Hence that continuation cannot
identify the physical creeping amplitude or its curvature-action
transport on a fixed shadow arc. The derivatives in these symbol
bounds are boundary-position/frequency derivatives, not normal
derivatives of a bulk field. See the
[DGS primary text](../papers/dominguez-graham-smyshlyaev-2007.pdf)
and [ER09 primary text](../papers/ecevit-reitich-2009.pdf).

## 3. The exact source equation that a construction must match

The accepted physical attachment gives
\[
 s_c(s,t)=-\int_{\partial B}\frac{i}{4}
 H_0^{(1)}\!\left(K\sqrt{(X(s)+\omega t\nu(s)-y)^2}\right)
 q(y)\,ds_y,\qquad
 p_c=e^{iK\alpha\cdot(X+\omega t\nu)}.                         \tag{8}
\]
It uses the full actual current. No point source and no adjustable
density have been introduced.

Retain the cutoffs of the shrinking-margin report, with its
illumination cutoff \(\eta_{0,K}\), shadow cutoff \(\eta_{1,b}\),
and tangential \(\chi_N\). Write
\[
 \eta=(1-\chi_N)\eta_{0,K}+\chi_N\eta_{1,b},\qquad
 U_c=\zeta_b s_c+\eta p_c,\qquad
 f_K=P_KU_c=[P_K,\zeta_b]s_c+[P_K,\eta]p_c.                   \tag{9}
\]
All cutoffs are one near the physical wall as required in (9);
\(U_c\) has zero trace at both ends and derivative \(\omega q\)
at zero.

The plane-cutoff forcing \([P_K,\eta]p_c\) is not a negligible
defect. For example the old illumination normal cutoff has a
polynomially large cost. It must occur identically in the exact and
approximate equations.

A concrete candidate assembly would construct a scattered-field
approximation \(S_M\) from the original plane and the geometry, with
\(S_M|_0=-p_c|_0\), and set
\[
 V_M=\zeta_b S_M+\eta p_c.
\]
Then its exact error equation is
\[
 P_K(U_c-V_M)
   =[P_K,\zeta_b](s_c-S_M)-\zeta_bP_KS_M.                    \tag{10}
\]
This cancellation preserves every plane forcing term and its phase.
In a shadow chart one may construct the homogeneous total
approximation \(C_++C_-\), and put
\(S_M=C_++C_--p_c\) there. In illuminated and glancing charts one
needs the corresponding directly excited scattered approximations.
At an overlap the common \(-p_c\) cancels in the field differences.

Thus the global task is not to put two homogeneous creeping modes on
a two-ended zero-Dirichlet cylinder and assert \(P_KV_M=O(K^{-\infty})\).
That would omit the actual forcing; (2) would in fact force such a
field's normalized wall derivative to be correspondingly small.

There is a parallel, explicitly separate top-of-collar obligation:
\[
 \|e^{N\Gamma}[P_K,\zeta_b]s_c\|_2=O(K^{-M})
                 \quad\text{for every fixed }M.              \tag{11}
\]
It is exactly the shrinking-depth complete-layer estimate assigned
to max3. The earlier report proposes it using the
\(b_K^{3/2}\) attenuation and the unweighted actual-current bound.
It is not implied by (2), and the fixed-depth statement in 0cd
does not by itself prove it. The present screen neither imports
that unverified argument as a fact nor duplicates it.
The approximation must also supply the analogous top cutoff control
for \(S_M\). Formula (10) makes both dependencies visible.

## 4. What a direct construction could look like

The following is a proposed proof architecture, not an actual-current
formula.

1. Construct outgoing scattered GO fields on illuminated charts with
   Dirichlet data \(-p\). Near each tangency replace them by a
   direct-plane Fourier–Airy/Poisson field. Keep the exact incident
   factor and match their field values and the derivatives used by
   the cutoff commutators.
2. On the shadow part of each glancing chart extract the first
   outgoing transverse mode, including as many transport corrections
   as the desired fixed error order requires. Determine its complex
   launch data from that same glancing field. Equation (7) fixes the
   leading boundary normalization; it is a check on this construction,
   not a replacement for it.
3. Propagate these data along BOTH oriented shadow paths, solving the
   finite transport hierarchy for the exact operator (1). Retain
   both waves in the region where their actions compete.
4. Patch the resulting total field, subtract the incident field once
   to obtain \(S_M\), use exactly (9)'s plane cutoff, and account for
   every bulk, seam and boundary defect in (10).
5. After boundary lifting if needed, apply only (2) to the exact
   difference. This last step supplies (4), not a lower bound.

### First transverse mode and the missing higher equations

Set \(y=N^2t\). The frozen normal operator underlying the proposed
shadow hierarchy is
\[
 H_\kappa=-\partial_y^2+2\kappa y,\qquad
 \phi_{1,\kappa}(y)=\operatorname{Ai}((2\kappa)^{1/3}y-a_1),
 \quad E_1=a_1(2\kappa)^{2/3}.                               \tag{12}
\]
The wall trace of \(\phi_1\) is zero and its normal derivative there
is nonzero. An oriented candidate carrier is
\[
 \exp\!\left\{iK\big(\alpha\cdot X(g_\pm)+\ell_\pm(s)\big)
       +i\omega a_1\,2^{-1/3}N S_\pm(s)\right\}.             \tag{13}
\]
Here \(\ell_\pm\) is positive arclength along its path. Differentiation
with respect to the fixed periodic coordinate has the corresponding
opposite signs for the two orientations. The modulus of (13) is
\(e^{-N\Gamma_\pm}\). The rapid phase \(K\ell_\pm\), the source
phase at its own tangency, the real part of the Airy correction,
and every later complex transport coefficient must remain.

A finite-mode ansatz has (13) multiplying profiles whose first
term is \(a_\pm(s)\phi_{1,\kappa(s)}(y)\). At successive orders,
projection onto this ground state gives a transport equation;
the complementary equation involves \(H_\kappa-E_1\).
The next Airy eigenvalue is separated uniformly when curvature
is bounded above and below. This is a credible mechanism for a
finite-order construction, not a completed variable-coefficient proof.

The proof would have to retain \(A_s=\omega\kappa't\), all metric
expansions, derivatives of the transverse profile, detuning terms
and solvability conditions. Each corrected profile must satisfy
the physical Dirichlet condition. A leading Airy function with
a boundary-matched scalar leaves these terms unpaid. The derivative
of its transverse profile also does not automatically give the
actual current: that conclusion is obtained only after (10)–(4).

### Why the logarithmic overlap is genuinely helpful

Choose, for a desired fixed accuracy, a shadow overlap
\[
 \ell_\pm\in[D\log K/N,\ 2D\log K/N].                         \tag{14}
\]
On it \(e^{N\Gamma}\le K^{C D}\), uniformly in the stated family.
Tangential cutoff derivatives cost at most fixed powers of
\(N/\log K\). Thus arbitrary fixed algebraic source orders can
pay the weight and these derivatives.

The first/second pole gap gives a potential suppression
\(K^{-cD}\) in this region. One may choose \(D\) large for the
target accuracy, then choose the finite symbol and transport orders
large for that \(D\), and finally take \(K\) large. There is no
frequency-dependent number of transport terms in this proposal.

Two qualifications matter. First, a fixed lower endpoint
\(u_0\) gives only the fixed \(O(e^{-c u_0})\) next-pole error,
not arbitrary \(K^{-M}\). Second, the boundary first-pole estimate
does not bound the higher-mode tail throughout a growing normal
interval. A uniform two-variable Airy contour/residue estimate,
including the necessary derivatives, must be supplied in the
glancing-field matching lemma. Neither qualification is removed
by choosing a large boundary truncation index.

## 5. The first unpaid statement is a bulk lifting/matching statement

The normal derivative on \(t=0\), together with zero Dirichlet data,
would determine an actual analytic solution locally if one already
had the exact compatible Cauchy data. Here one has asymptotic
boundary information with finite-order error bounds. Those are
different inputs.

The accepted estimates do not give a stable high-frequency Cauchy
extension of this remainder into \(t>0\); do not supply a holomorphic
extension of the smooth symbol coefficients with uniform bounds; and
do not control a possible unwanted growing normal component.
Formal differentiation of the PDE gives normal jets but not the
needed remainder throughout the collar. The scaled height of the
full collar is \(N^2b_K\asymp N\log K\), so a finite normal Taylor
polynomial is particularly insufficient there.

The first missing arrow is consequently

    actual boundary Fock normalization and symbols
       -> directly plane-excited outgoing Dirichlet glancing FIELD
       -> value/derivative matching to corrected transverse-mode FIELDS.

It is not just “choose the WKB coefficient to match \(q\).”
Even complete knowledge of the leading first-pole boundary coefficient
does not identify all the complementary transverse profiles and
their launch constants.

There is a useful primary source for this precise interface.
Melrose–Taylor's author manuscript, §1.5 and Proposition 7.1.9,
constructs a bulk Fourier–Airy Dirichlet operator. Its boundary
restriction is an elliptic Fourier integral operator \(J\); the
boundary input enters through \(J^{-1}f\). Eikonal equations,
transport equations and the boundary condition on the second Airy
amplitude all occur before taking the normal derivative. Its
displayed construction gives microlocal smoothing residuals in
real variables. The read passages do not give the quantitative
extension to \(X+\omega t\nu\), logarithmic normal matching and
full-action norm needed here. This is a source of a method, not
an already applicable lemma.
[Author primary manuscript](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/glide.pdf),
§1.5, pp.19–21; §7.1, pp.110–113.

In particular, this manuscript is not being confused with the
separate published “Near peak scattering” Theorem 9.27 cited by
DGS/ER. Its local bulk construction explains what the boundary
theorem has forgotten. It does not repair that interface merely
by being cited.

## 6. Stress test of the remaining interfaces

### Homogeneous physical boundary and lifted mismatch

Prefer exact cancellation \(S_M|_0=-p|_0\), and zero wall trace
of each homogeneous creeping correction. Then the common cutoffs
in (9) put both fields in the domain of (2).

If instead \(V_M|_0=g_M\), this mismatch cannot be omitted.
A concrete lift can use \(L_M(s,t)=\rho(Kt)g_M(s)\), where
\(\rho=1\) near zero and is supported before \(2/K<b_K\).
It has bottom value \(g_M\), zero top value, and zero bottom
normal derivative. The corrected approximation is \(V_M-L_M\),
so (10) acquires \(+P_KL_M\) in the error equation.

The elementary derivative ledger for this proposed lift requires
control of
\[
 K^{3/2}\|e^{N\Gamma}g_M\|_2
 +K^{-1/2}\big(\|e^{N\Gamma}\partial_sg_M\|_2
                    +\|e^{N\Gamma}\partial_s^2g_M\|_2\big).   \tag{15}
\]
These are sufficient polynomial costs, not an optimal trace-space
claim. No differentiation of the nonsmooth minimum \(\Gamma\)
is needed in this ledger. An all-order unweighted mismatch supported
in the logarithmic patches can pay (15); the same unweighted bound
on a fixed deep-shadow arc cannot. A top mismatch would need its
own lift, but the outer cutoff can enforce that trace exactly.

### Two branches and the action switch

The total approximation is a sum of the two complex branch fields,
not an exponential whose phase uses \(\min(S_+,S_-)\).
The minimum is only the norm weight. Since
\[
 e^{N\Gamma}|C_\pm|
       =e^{-N(\Gamma_\pm-\Gamma)}\,|\text{profile}_\pm|,
 \qquad \Gamma_\pm-\Gamma\ge0,
\]
estimates for each branch in this common absolute norm remain
meaningful at equal action. The switch creates no differentiated
phase corner if the sum is kept. It also provides no noncancellation
or weaker-branch-relative accuracy.

The only smoothing of the weight required to use (2) is already
inside its assumed proof. It should not be replaced by cutting the
field at the switch and selecting whichever branch is larger.

### Periodic seam and complete laps

The domain of (2) is a full periodic cylinder, with no artificial
Dirichlet conditions in \(s\). A single unrolled carrier
\(e^{iK\ell}\) is not in general periodic. Local transport formulas
must therefore be assembled as actual smooth functions on the circle.

A possible implementation carries each branch across the shadow,
including the equal-action region, and terminates it near the
opposite tangency or just into illumination. At those terminal
cutoffs its traversed action exceeds the local minimum by a fixed
positive amount, uniformly in incidence. This follows geometrically
from positive curvature and the fixed compact family; the corresponding
field/derivative decay still has to be proved by its transport
construction. The resulting cutoff defect is then exponentially
small times a fixed polynomial, including logarithmic endpoint
cutoff costs. The periodic seam can lie in a region with a well-defined
illuminated patch.

This describes a way to avoid a separate formal infinite-lap series:
build a periodic approximation, estimate its complete forcing defect,
and compare with the actual periodic field using (2). All omitted
global returns are then part of that exact error, controlled only
after (3) has been established. One must not assert in advance that
the actual field has no returning waves.

Alternatively an explicit lap sum needs estimates of the transport
monodromy and its denominator, with the phase \(KL_B\) retained.
Bare attenuation in a formal first carrier is not yet a proof of
those estimates. Nothing in the boundary symbol theorem supplies them.

### Normal cutoffs on the shrinking collar

At \(b_K\), cutoff derivatives cost \(b_K^{-1}\) and \(b_K^{-2}\),
both polynomial. Small derivative costs alone do not make the
commutator small; the fields and their first normal derivatives on
its support must be small in the weighted norm. For the exact
layer this is precisely max3's separate obligation (11).

A possible way to control the homogeneous creeping approximation is
to confine its transverse construction to
\[
 t\lesssim h_K=H K^{-2/3}(\log K)^{2/3},\qquad h_K\ll b_K.     \tag{16}
\]
For a controlled Airy-mode hierarchy the normal tail would have
\(\exp(-cK h_K^{3/2})=K^{-cH^{3/2}}\), after its tangential action
is removed. By choosing fixed \(H\) and then the finite construction
order, one could pay \(h_K^{-1},h_K^{-2}\) and every other fixed
polynomial cost. On this active normal range,
\(y=O((\log K)^{2/3})\); exact-metric Taylor remainders and polynomial
normal factors have a plausible finite-order budget.

This is only a strategy for the homogeneous creeping pieces.
The frozen mode's tail cannot be substituted for a proof of the
exact variable-coefficient profiles or extended without justification
to \(y\asymp N\log K\). Nor can the entire total field be cut off
this early on illumination: the incident field must keep the exact
cutoff and forcing in (9). A glancing scattered Poisson field needs
its outgoing completion and overlap bounds beyond (16).

### Full commutator, not just boundary traces

For a scalar cutoff \(h\), the exact operator has
\[
 [P_K,h]v=
 -\omega^{-2}\{2h_tv_t+(h_{tt}+A^{-1}A_th_t)v\}
 -2A^{-2}h_sv_s-A^{-2}h_{ss}v+A^{-3}A_sh_sv.                 \tag{17}
\]
Thus a tangential transition between two fields requires their
values and tangential derivatives throughout its normal support.
A normal transition also requires normal derivative control.
Equality of their Dirichlet and leading Neumann traces at zero
does not estimate (17). This is the concrete reason the boundary
glancing result alone fails the bulk test.

### Uniformity

Every fixed transport order uses finitely many curvature derivatives,
positive lower curvature, bounded length, and finitely many charts
on each fixed reference body. The two tangencies vary smoothly with
incidence because the Gauss map is nonsingular. These facts make
uniform construction plausible; the bounds for its Poisson operator,
normal contours, transport coefficients and remainders still have
to be given. No arbitrary moving-shape analytic family or incident
angle derivatives of measured data are needed or asserted.

## 7. What can actually be reused from ZF83/84

The old positive source findings remain intact. ZF83 constructs a
bulk approximation from an osculating-circle boundary-source field
and two creeping fields. Its (1.2) separately records a PDE defect
\(Q\) and a boundary defect \(Q_\Gamma\). Its (1.8)–(1.9) then
correct those defects through an integral equation. ZF84 extends the
construction to outgoing Friedlander–Keller pieces; (2.4)–(2.6)
split the two oriented bulk defects and explicitly contain
differences of fields and their gradients at the cutoffs. These
are positive, relevant mechanisms, not mere upper estimates.

The direct-plane adaptation would replace the near-source circular
kernel by the direct-plane glancing Poisson field in §5, replace its
kernel-correction consumer by (2), and retain the two-oriented
transport and complete cutoff ledger. It can bypass the remote-source
limit because the source is specified as \(p\) at the beginning.

Three transfers are still needed:

1. A boundary-source circular **field** is not replaced by a
   boundary-current coefficient. Its full normal profile and matching
   errors must be replaced as well.
2. The papers' \(K^{-1/3+\epsilon/2}\) tangential and
   \(K^{-2/3+\epsilon}\) normal transitions do not by substitution
   give the logarithmic overlaps and exact complex-normal
   \(L^2\) bulk residual here.
3. Their weighted corrected-kernel estimates do not automatically
   give the differentiated profile estimates and all-incidence,
   finite-family constants of the proposed construction.

The earlier audit's specific cautions also remain: ZF84's printed
(1.11) has \(\kappa^{-2/3}\) while its ray formula and proof use
\(\kappa^{2/3}\); the identity \(\partial_{n_\xi}G=\Phi\) does identify
that particular normal derivative, but does not permit differentiating
every remainder; and an unnormalized source-distance
bound is not automatically a normalized complex plane-wave bound.
The direct construction avoids using the discrepant printed weight
as a premise by working with (1), (7), (12) and the specified
\(\Gamma\). It does not declare the printing discrepancy resolved.
No missing-appendix search was repeated.

For sources and the inherited full-paper reading, see
[the two-path audit](two_phase_creeping_source_audit.md).
The [sharp upper-source audit](sharp_action_actual_source_upper_audit.md)
retains its positive exact-operator/source mechanism at its original
scope; its historical gate status is not a new status claim here.

## 8. One bounded worker probe is justified

**Proposed question: uniform direct-plane glancing-to-creeping bulk
matching, at one tangency, with arbitrary fixed algebraic accuracy.**
This is the first interface to test. It is not an assignment issued
by this note.

A precise candidate claim is as follows.

Fix the class \(\mathcal C\), all \(\alpha\), and the collar regime in
(2). For every fixed \(M>0\), can one choose fixed \(D,H\), finitely
many symbol/transport terms, and \(K_M\), uniformly in that class,
and construct at each of its two tangencies:

* a scattered glancing parametrix \(S_{g,M}\), constructed from
  \(p=e^{iK\alpha\cdot x}\) and the boundary geometry, with
  \(G_{g,M}=p_c+S_{g,M}\);
* a homogeneous first-mode creeping field \(C_{g,M}\), with all
  required finite transport corrections, outgoing orientation and
  normal cutoff/completion;

such that the following hold?

**(a) Physical data and bulk defect.** On the glancing patch
\(|s-g|\le2D\log K/N\), \(G_{g,M}\) has zero physical Dirichlet
trace, or an explicit lift whose (15) cost is \(O(K^{-M})\).
The creeping field has zero physical Dirichlet trace, including
each retained correction. Both \(P_KG_{g,M}\) on the glancing
patch and \(P_KC_{g,M}\) on the overlap have weighted \(L^2\)
norm \(O(K^{-M})\), including their prescribed normal completion
or cutoff defects. The scattered glancing component has an
outgoing normal completion for which its top-cutoff commutator
is \(O(K^{-M})\). These assertions concern the exact coefficients
of (1), not just the frozen parabolic equation.

**(b) Full overlap control.** On
\(\mathcal O_g=\{D\log K/N\le\ell_g\le2D\log K/N,\ 0<t<b_K\}\),
one sufficient quantitative requirement is
\[
 \|e^{N\Gamma}(G_{g,M}-C_{g,M})\|_{L^2(\mathcal O_g)}
 +K^{-1}\|e^{N\Gamma}\nabla_{s,t}
                   (G_{g,M}-C_{g,M})\|_{L^2(\mathcal O_g)}
                  \le C_M K^{-M-2}.                        \tag{18}
\]
The harmless reserve of two powers pays the derivatives of a
standard cutoff in (14) through (17). An equally precise anisotropic
bound directly estimating the commutator would suffice. The
normal tail and every higher-mode/pole remainder must be included.
One can implement (18) using an active range (16), but must also
control its complementary normal region.

**(c) Actual normalization, including higher launch data.** Let
\(w_{\mathrm{Fock},L}\) be (6)'s finite sum multiplied by the
original factor \(e^{iK\alpha\cdot X}\). For a sufficiently high
fixed truncation \(L\), require, on the glancing wall patch,
\[
 \sum_{j=0}^2 K^{-j}
 \left\|e^{N\Gamma}\partial_s^j
 \left(\omega^{-1}K^{-1}\partial_tG_{g,M}|_0
                         -w_{\mathrm{Fock},L}\right)\right\|_2
                       \le C_MK^{-M}.                       \tag{19}
\]
Any further fixed derivative orders actually used in constructing
the transports must be included with their stated bounds.
The leading normalization is (7), with the original incident
multiplier and the same outgoing Airy contour.
The higher launch coefficients of
\(C_{g,M}\) are obtained from this same field matching. No independent
phase adjustment is allowed at the second tangency.

The functions must be constructed from the plane, geometry and their
finite-order transport/Poisson equations. Defining them to be the
unknown actual \(U\), or defining launch coefficients from an unknown
exact global current, is not a proof of this claim.

This local statement deliberately asks for the missing bulk content.
It does not ask for a cap lower bound, a global phase Gram theorem,
the all-weight comparison, or an equal-far-field construction.
It also does not ask the worker to duplicate max3's energy,
thin-width or exact-source-layer proof.

The claim is sufficiently concrete to be proved or to fail at a
named point: the outgoing complex-normal Poisson extension, a
normal-uniform first-mode extraction, or compatibility of the
all-order launch data with the exact transport equations.
A negative result at one of these interfaces would be informative.
Another derivation of (7), or a formal WKB expression with no
normal remainder, would not answer it.

## 9. Dependency graph and decision after that probe

    Accepted 51d + 0cd:
      actual current norm, exact layer, traces and source identity (9)
                           |
      max3-owned source-tail estimate (11), still not assumed here
                           |
                           +--------------------------------------+
                                                                  |
    Accepted 4a + ER/DGS actual boundary symbols                    |
                           |                                      |
      UNPAID local direct-plane Poisson/matching claim §8          |
                           |                                      |
      UNPAID finite transport on both oriented shadow arcs         |
                           |                                      |
      exact boundary/lift + normal cutoffs + periodic assembly ----+
                           |
      complete weighted forcing defect (3), arbitrary fixed order
                           |
      assumed arbitrary-forcing interface (2)
                           |
      absolute full-action weighted current error (4)

The first unpaid parametrix statement is §8. The source-tail edge is
separate work already owned by max3, and is not hidden inside the
assumption of (2). A positive local probe would justify considering
the subsequent finite-transport/global-assembly task; it would not
complete that task by itself. No standing global lower-bound
allocation is justified merely by the present screen.

An apparent shortcut through a single layer with the global
unweighted ER/DGS truncated density has the same problem in another
form. The layer solves the bulk PDE away from the wall, but its
Dirichlet mismatch is a nonlocal transform of the density error.
Unweighted \(O(K^{-M})\) does not make that mismatch small after
multiplication by \(e^{N\Gamma}\) on a fixed shadow arc. The exact
layer with the exact unknown density, conversely, is already the
actual solution and supplies no new explicit approximation.

Thus the bounded answer is: **the direct method is plausible enough
for this one local probe, but the proposed full-action residual is
not presently provided by the accepted matching data.** There is
no contradiction exposed that kills the method; there is a specific
unpaid field/interface theorem.

Even if every arrow above closes, later lower bounds still need
quantitative nonzero coefficients where consumed, control of
interference when the paths are comparable, and a lower estimate
in every real phase direction. A complex norm lower bound does not
pay that last obligation. No such conclusion is attempted here.
R017's complete pressure/source terms and C093–C095's actual
same-plane joint-feedback mechanism remain positive historical
baselines, with no two-dimensional transfer or arbitrary-density
interpretation added.

## 10. Reading and preservation record

* Read the task, fixed parent PROBLEM, current GUIDANCE and current
  reporting preferences. This helper home has no separate problem.
  Route/checkpoint context was inspected for task boundaries; no
  complete independent global strategy audit is claimed.
* Read the entire 722-line shrinking-margin report and both required
  prior source audits. Their existing contents were not edited.
* Successful project-pinned native reads: entire statement and proof
  of 4a6b18fc73ef4082; statement and exact source-attachment proof §3
  of 0cd40f0fda527b7d; statement of 51d952a7eaff5c6e.
  The first explicit-project read failed; successful pinned reads
  are the evidence used.
* Fresh narrow primary reading: DGS07 §5 through the full
  Corollary 5.3 proof and (5.15), pp.493–498; ER09 Theorem 2.1,
  Corollary 2.1 and Remark 2.1, pp.280–282; ER06 actual current
  setup and (2.12)–(2.13); Melrose–Taylor author manuscript §1.5
  and the complete Proposition 7.1.9 proof in §7.1.
* Fresh visual checks of existing ZF scans: ZF83 printed pp.49–50,
  especially the two defects, two-mode composite and integral
  equation; ZF84 printed p.53, (2.1)–(2.8), including the gradient
  terms at the joins. The older audits' full ZF reading is inherited,
  not falsely described as newly repeated.
* One narrow public author-title lookup/open confirmed the
  Melrose–Taylor primary manuscript used above. No unavailable
  appendix or broad literature search was repeated. Local document
  viewing and preservation hashes were not mathematical computation.

Input preservation hashes at this screen:

| Existing note | SHA-256 |
| --- | --- |
| sharp_margin_uniformity_feasibility.md | dd0f6f8d0ddfdb27f517379205ff1a768fb6df5f5dd600889c8ec9c7c67ad9cf |
| two_phase_creeping_source_audit.md | a7eeb205837a35fa386d125b5cb93cecda79dd78de3ade789e4a8d5c722feff8 |
| sharp_action_actual_source_upper_audit.md | 63aee6e4785d80ef38ea880a7db1919f130936b07bb9f15bfc1652e71e5de89e |

Only this requested new note was written. All mathematical construction
claims proposed here remain advice for a worker and the native verifier,
not accepted project facts.
