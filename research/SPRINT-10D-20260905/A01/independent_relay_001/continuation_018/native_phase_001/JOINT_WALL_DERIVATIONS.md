# Joint-wall continuation: derivations and rejected bridges

RH_MODE=RETHLAS_ONLY. Exposure: own initial judgment preceded the supplied references and three B documents; now history-aware. Original target UNRESOLVED. These are author derivations, not an independent verification.

## 1. General smooth zero-wall jets

Let S be a smooth surface, n its chosen normal, B=Dn restricted to tangent vectors, H=tr B, and Q=tr(B²). Set x(s,t)=s+t n(s). Assume a complex C-infinity Helmholtz field U is defined on the relevant side of S and U|S=0. Use finite Taylor expansions only: no analyticity across an arbitrary smooth obstacle is assumed. Write a=partial_n U|S. The normal-coordinate Laplacian is
\[
\Delta=\partial_t^2+H_t\partial_t+\Delta_{S_t},\qquad H_0=H,\quad H'_0=-Q.
\]
Evaluation and one normal differentiation give
\[
U_{tt}|_0=-Ha,\qquad
U_{ttt}|_0=(H^2+Q-k^2)a-\Delta_Sa.
\]
Thus
\[
U=ta-\tfrac12t^2Ha+\tfrac16t^3[(H^2+Q-k^2)a-\Delta_Sa]+O(t^4).
\]
All curvature terms displayed are real multiples of a. The first normal phase defect is
\[
\Im(\bar a\,U)=-\tfrac16t^3\Im(\bar a\Delta_Sa)+O(t^4)
=-\tfrac16t^3\operatorname{div}_S\Im(\bar a\nabla_Sa)+O(t^4).
\]
For J=Im(conj(U) grad U),
\[
J\cdot n=-\tfrac13 t^3\Im(\bar a\Delta_Sa)+O(t^4),\quad
J_{\tan}=t^2\Im(\bar a\nabla_Sa)+O(t^3).
\]
The signs agree with div J=0. If a=A exp(i phi) locally with A>0, the surface current is A² grad_S phi. Its divergence has integral zero on a closed surface, not a strict sign. At a=0 the unfactored formulas still hold; division by a is prohibited.

First unsupported implication: a surface divergence of zero integral cannot be promoted to a pointwise signed obstruction. Nor can a finite Taylor expansion control a distant second wall.

## 2. Exact local hostile test, including a varying phase

Let alpha,beta be positive with alpha²+beta²=k², and
\[
U(x,y,z)=e^{i\alpha x}\sin(\beta z).
\]
This exactly solves Helmholtz and has two whole smooth zero planes z=0 and z=pi/beta. Its normal derivative phase varies linearly along both planes and its normal current vanishes identically, while J=alpha sin²(beta z)e_x. Curvature is zero; the tangential phase current has zero divergence. Thus local PDE plus two zero walls plus phase variation is consistent. The planes are unbounded and the field is not the prescribed plane plus an outgoing correction. This is not an admissible obstacle pair.

A second exact flat-wall test takes U=e^{i alpha x}sin(beta z)+c e^{i gamma x}sin(delta z), where alpha²+beta²=gamma²+delta²=k². Both summands vanish at z=0. At that wall a=beta e^{i alpha x}+c delta e^{i gamma x}. For real c,
\[
\Im(\bar a\,a_{xx})=c\,\beta\delta(\alpha^2-\gamma^2)\sin((\gamma-\alpha)x),
\]
which changes sign. It directly kills the candidate pointwise phase sign already at a single zero wall. No radiation or compactness is claimed.

## 3. Exact coupled shape equations

For a differentiable family of common total fields and moving zero walls, write U_tau=U+tau W+tau² Z/2+o(tau²), and the wall graph x_tau=x+tau v n+tau² b n/2+o(tau²) in a fixed normal parametrization. Here v,b are real. The exact Taylor consequences on each complete wall are
\[
W=-va,\qquad
Z+2v\partial_nW+ba-Hv^2a=0.
\]
If incidence p_tau varies, W-dot-incidence and Z-double-dot-incidence must each be outgoing fields on the appropriate exterior. On points a≠0,
\[
\Im(W\bar a)=0,\quad
v=-\Re(W\bar a)/|a|^2.
\]
At critical points a=0 one must instead enforce W=0. The second equation requires
\[
\Im[(Z+2v\partial_nW)\bar a]=0.
\]
Tangential reparametrizations can be fixed to obtain the displayed normal-graph form. These equations must hold for both walls with one common exterior W (and Z), not independently chosen outgoing fields.

The formulas themselves follow by the chain rule. For context, Kirsch's Theorem 2.1 proves the domain derivative characterization for a C² obstacle boundary and a C² real perturbation, at fixed k and fixed incident plane wave: the far-field derivative is the far field of the unique outgoing Helmholtz solution with boundary value -(a_vec dot n) partial_n U. Source: A. Kirsch, "The domain derivative and two applications in inverse scattering theory", Inverse Problems 9 (1993), 81–96, DOI 10.1088/0266-5611/9/1/005; paper_id=Kirsch1993-domain-derivative; theorem_id=Theorem 2.1; arXiv id=none. The paper's obstacle is bounded and connected with C² boundary; the theorem is read in the physical exterior setting of its Section 2. Its proof uses an outer-sphere outgoing DtN operator, pullback to a fixed domain, Fredholm invertibility, and convergence of material difference quotients, then subtracts the transport derivative. We read the entire proof on pp.83–87 and the remarks on p.88. Its local derivative result supplies no global injectivity and no existence of a two-wall continuation. Our scoped theorem explicitly assumes the required differentiated-field limits, rather than silently extending this citation to a moving incident field.

## 4. Full spherical-shell obstruction, without a multiplicity assumption

Let 0<a<b. If a real Helmholtz field V on r>a is zero on both spheres, its spherical-harmonic coefficients v_lm satisfy
\[
(r^2v'_{lm})'+(k^2r^2-l(l+1))v_{lm}=0.
\]
Multiplication by conjugate(v_lm) and integration across [a,b] yield
\[
\int_a^b r^2|v'|^2+
\int_a^b [l(l+1)-k^2r^2]|v|^2=0.
\]
For l(l+1)>k²b² this forces v=0. ODE uniqueness propagates the vanishing for all r>a. All remaining finitely many coefficients are real combinations of j_l(kr),y_l(kr), each O(1/r). Thus V=O(1/r) uniformly at infinity.

Consequently no W=e^{ik x dot d}+g+S with real-valued entire Helmholtz g and outgoing S can have real traces on two concentric spheres: its imaginary part would both decay and equal sin(k x dot d)+O(1/r). Taking x=r d along r=(pi/2+2pi N)/k contradicts this.

Application: start with any real entire Helmholtz q0 that vanishes on two concentric spheres. The exact auxiliary pair of balls has common U0=q0 and zero scattered field. If a differentiable isoscattering path with arbitrary real smooth velocities of both complete boundaries and incidence q0+tau(p-q0) existed, its common derivative W would have real boundary traces because W=-v partial_n q0. The preceding obstruction excludes it. This remains valid if partial_n q0 has zero curves, and regardless of shell spectral multiplicity.

Examples include q0=j0(kr), radii n pi/k and m pi/k, and q0=j1(kr)(d dot x)/r, radii any two positive zeros of j1. In the latter example the normal derivative vanishes on an equator on each sphere. No noncritical-boundary assumption has been introduced.

## 5. Why every finite truncation can mislead

For the radial q0=j0, expand the plane exactly in Legendre modes:
\[
p(r,\theta)=\sum_{l=0}^{\infty}(2l+1)i^l j_l(kr)P_l(d\cdot\theta).
\]
Set A_l=(2l+1)i^l for l>0 and A_0=0 for p-q0. A putative outgoing derivative is S=sum c_l h_l^(1)(kr)P_l. In every sufficiently high l, the real-trace conditions at a,b force
\[
\Im(A_l+c_l)=0,\quad \Re(c_l)=0,\qquad c_l=-i\Im A_l.
\]
For any FINITE N choose this same c_l for every l≤N. Then
\[
W_N=\sum_{l≤N}[\Re A_l\,j_l+\Im A_l\,y_l]P_l
\]
is exactly real and solves Helmholtz on r>0. It is the finite regular incident perturbation sum A_l j_l P_l plus a finite outgoing sum. On both base spheres choose the real velocities v_j=-W_N/partial_r j0(k r_j). They are smooth and satisfy the complete first-order boundary equations exactly, not only at sample points.

But for high odd l, |c_l|=2l+1 and fixed r,
|h_l^(1)(kr)| behaves as (2l-1)!!/(kr)^(l+1). The full outgoing series cannot even have terms tending to zero at the pole d dot theta=1. Corresponding boundary velocities fail to converge. This is an exact obstruction to taking the infinite-mode limit; the finite truncations are auxiliary incidence problems, not approximate proofs about the physical plane.

Reproduction: source exact_tests.py checks differential identities with rational arithmetic on finite exponential sums, then computes the actual finite-mode growth with Python standard-library recurrence. Numerical values are diagnostics only; the proof is the shell-energy argument.

## Scope and first open physical arrow

These calculations exclude a concrete path into the target and explain exactly why its finite truncations give false encouragement. They do not prove uniqueness for arbitrary nonconcentric physical obstacles. At a general complex physical base, partial_n U has variable phase, so the boundary equation W=-v partial_n U does not make Im W zero. Replacing it by a real-trace condition would be the first false simplification. A construction through other incidence paths, nonradial base pairs or paths without the assumed differentiability is not excluded by Section 4.

