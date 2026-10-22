# Result and exact consumer interface

Worker stage11r2b; execution_backend: PHAROS.
**AUTHOR_UNVERIFIED. No fact_submit was authorized or called.**

The bounded question has a positive author-level answer with the explicit
common-map hypotheses of STATEMENT.md. There are qualitative,
geometry-uniform moduli for both requested observations in \(H^1(W)\).
The sufficient map norm is \(C^1\), although the fixed polynomials can
have large finite degree. The complete new proof is PROOF.md.

The important distinction is the location of differentiation. Pullbacks
are used for full-side weak compactness, trace passage, and exact overlap
matching. The high derivatives of the observations are taken in fixed
physical coordinates on an interior buffer. There the original fields
all solve the same Euclidean Helmholtz equation, so interior estimates
upgrade strong \(L^2\) convergence to every required finite order.
No high derivative of a moving map enters this upgrade.

The limit has both full spherical zero traces and, by limiting overlap
agreement plus boundary regularity, all matching ambient jets around
the complete circle. This supplies the exact hypotheses of C046 S(B).
Its local conclusion gives zero \(P\)-observation and a constant-phase
\(Q\)-observation. A compactness contradiction proves convergence of the
suprema over ALL normalized local pairs. The phase is a single constant
on \(W\), common to both fields. Zero limits require no special
normalization or division.

This is a theorem about the entire bounded local solution class with
arbitrary complex amplitudes. It is not merely continuity of the
scattering solution for one globally fixed obstacle pair, and it does
not assume that a family of physical pairs stays matched under
deformation.

## What the new local result supplies to the helper card

The comparison here refers to
control/launch-20261021/X_C046_LOCAL_TRANSPORT_BUDGET.md.
Its B-P/B-Q contracts remain conditional contracts, not accepted facts.
Use \(L\) for an outer observation radius below, to avoid confusing it
with the fixed reference sphere radius \(R\).

For an original matching CB pair, retain \(k,d\), the coefficient-one
\(p(x)=e^{ikd\cdot x}\), both complete own exteriors \(G_j\), both
complete walls, and the full complex FF4 data. Suppose its actual
complete local two-wall tube is described by ONE map satisfying
STATEMENT.md, with the correct own-fluid side labels. Restrict the
actual \(U_j=p+s_j\) to these full local sides. Define
\[
N_{\rm loc}=\sum_{j=1}^2
\|U_j\circ\Phi\|_{H^1(\Omega_j^{t_b})}.
\tag{R1}
\]
If \(N(U_1,U_2)\) is the helper's finite-region response size, it must
include this full quantity: \(N_{\rm loc}\le N\).

The actual local overlap must lie in the already-identified unbounded
common exterior \(E\). Fact e069ec44db95bf21 gives such an overlap in a
sufficiently small complete neighborhood of each exposed circle. To
apply the present result one must additionally verify the specified
simultaneous map, side identifications, buffer, and distance
\(d_1(\Phi)\le\delta_*\). For a complete crossing tube without extra
walls, the mapped overlap is connected; if the whole circle is exposed,
it meets \(E\), hence lies in \(E\). This does not identify fields on
any other, hidden common-fluid component.

With these application checks made, the new output is precisely
\[
\|P(Z)U_j\|_{H^1(W)}\le\omega_P(\delta)N_{\rm loc}
\le\omega_P(\delta)N,
\tag{L-P paid locally}
\]
\[
\min_{\beta\in\mathbb R/(\pi\mathbb Z)}
\max_j\|\operatorname{Im}(e^{-i\beta}Q(Z)U_j)\|_{H^1(W)}
\le\omega_Q(\delta)N_{\rm loc}
\le\omega_Q(\delta)N.
\tag{L-Q paid locally}
\]
Thus the helper's local error coefficients may be taken to be
\(\varepsilon_P=\omega_P(\delta)\) and
\(\varepsilon_Q=\omega_Q(\delta)\), with \(X(W)=H^1(W)\).
The fixed reference, its buffers, and the full local class determine
these moduli; they are not defined using an unknown single physical
source or the distance of \(p\) from a source image.

## Independent inputs still unpaid

| Input | Exact remaining obligation |
|---|---|
| Geometric entry | A general exposed X circle has not been shown to admit this simultaneous near-identity description by the specified complete spherical reference tube. Being a smooth rational-angle circle is insufficient. |
| Original-p response R-p | Obtain \(N(U_1[p],U_2[p])\le A_*\), \(A_*\ge1\), from the original coefficient-one forward problems, without assuming a second zero wall or equality of far fields to obtain the bound. The response size must include (R1), the necessary finite-region derivative budgets, and full baseline exterior traces. |
| Actual-domain propagation T | Give buffered paths inside each actual \(G_j\), with the required quantitative constants and exponent, from this fixed physical \(W\) to an exterior observation region. Connectedness alone supplies no uniform path width, length, covering, or norm estimate. |
| Derivative and trace bounds | Pay the a priori finite-region norms of the actual \(P(Z)U_j\) or constant-phase \(Q(Z)U_j\), and the trace loss needed for the selected exterior observation. Local \(H^1(W)\) estimates do not supply those bounds at a remote sphere. |
| Full outgoing response | Control all the required fixed-order angular derivatives of the complete scattered field from full Cauchy data on one fixed sphere enclosing ALL material. No partial wall source, omitted common remote material, or finite far-field cutoff is allowed. |
| Strict comparison | Evaluate a strict B-P or B-Q inequality for the actual geometry. The existence of a qualitative local modulus does not supply a numerical threshold, a power rate, or an upper bound on the product with an unknown response/propagation cost. |

For example, if a separately established propagation estimate for the
appropriate Helmholtz field \(w\) is
\[
\|w\|_{Y(\mathcal A_L)}
\le C_{\rm con}(L)\|w\|_{H^1(W)}^\theta
\|w\|_{\mathcal Z(\mathcal K_L)}^{1-\theta},
\qquad 0<\theta\le1,
\tag{T still conditional}
\]
then one must separately bound
\(\|w\|_{\mathcal Z(\mathcal K_L)}\le C_M(L)A_*\).
The fixed physical \(Z\) commutes with Helmholtz on each actual domain.
For the phase field this requires the SAME constant \(\beta\) selected
on \(W\). Neither the moving pullback equation nor a general tangential
operator is substituted in this propagation step.

## Substitution into B-P

Assume \(P(Z)p\ne0\), and let \(S_L=\{|x-o|=L\}\) enclose all original
material. With the complete outgoing Dirichlet-to-Neumann operator
\(\Lambda_L^{\rm out}\), the helper uses
\[
\mathcal B_L v=(\partial_r-\Lambda_L^{\rm out})v|_{S_L},\qquad
b_P(L)=\|\mathcal B_L(P(Z)p)\|_{H^{-1/2}(S_L)}>0.
\]
This keeps every spherical harmonic. The conditional consumer must
justify outgoing behavior of \(P(Z)s_j\), complete trace control, and
the identity \(\mathcal B_L(P(Z)U_j)=\mathcal B_L(P(Z)p)\).
The original exact C046 proof explains the fixed-order outgoing
derivative mechanism; this round supplies no uniform global response
bound for it.

After R-p, T, derivative bounds, and traces are independently paid,
the helper's sufficient budget becomes exactly
\[
C_P(L)\,\omega_P(\delta)^\theta A_*<b_P(L).
\tag{B-P with new local input}
\]
This case includes an empty \(F_K\), when \(P=1\), and axial incidence
with \(0\notin F_K\), when \(P(0)\ne0\). Constants may depend on the
fixed reference and incidence; no lower bound uniform as the axis
approaches a degenerate incidence is asserted.

## Substitution into B-Q

In the exceptional axial case \(d\parallel a\) and \(0\in F_K\),
\(P(Z)p=0\) while \(Q(Z)p=p\). Use the single local constant phase
and the real Helmholtz field
\[
h_\beta=\operatorname{Im}(e^{-i\beta}Q(Z)U_j)
=\sin(kd\cdot x-\beta)
 +\operatorname{Im}(e^{-i\beta}Q(Z)s_j).
\]
The last term is generally NOT outgoing. Therefore the complex
outgoing DtN cancellation from B-P cannot be applied to \(h_\beta\).

On \(\mathcal A_L=\{L<|x-o|<2L\}\), with the volume-normalized
\(L^2\) norm, the helper uses the known-plane threshold
\[
b_{\rm ph}(L)=
\min_{\beta\in\mathbb R/(\pi\mathbb Z)}
\|\sin(kd\cdot x-\beta)\|_{{\rm av},\mathcal A_L}>0.
\]
Independently of the new local result, it still requires the full tail
bound
\[
\|Q(Z)s_j\|_{{\rm av},\mathcal A_L}\le\tau_Q(L)A_*.
\tag{O-Q still conditional}
\]
A \(C/L\) form requires the complete fixed-baseline Cauchy budget and
the fixed-order Green-kernel derivative estimate; its constant is
not supplied by the local norm alone.

With those independent bounds in place the budget is
\[
\big[C_Q(L)\omega_Q(\delta)^\theta+\tau_Q(L)\big]A_*
<b_{\rm ph}(L).
\tag{B-Q with new local input}
\]
One first obtains a baseline \(A_*\), then chooses the exterior
radius while tracking propagation and tail constants, then compares
the local geometry error. Sending \(L\) to infinity while allowing
uncontrolled growth of \(A_*\) or propagation constants is not
justified.

## Scope, calibration, and continuation decision

No actual source term was removed: when an original field is inserted,
its complete local restriction already contains the effects of all
original wall sources, including common remote material and all
resonances. The full-side size in (R1) does not bound those complete
global sources. Normalizing a large original response also normalizes
its incident coefficient; it cannot leave the coefficient-one
threshold unchanged.

The C045 critical-circle example lacks the second wall hypothesis,
and the C050 two-phase mechanism does not give this complete local
two-wall matching hypothesis. The C093--C095/R019 disconnected-material
construction has no exposed crossing circle of this type. These
scope checks use the supplied history cards only; no construction
or certificate was rerun. The proposition is not a blanket phase-rank
or source-impossibility assertion.

**Current route worth continuing: yes, as a local input.** The new
proof resolves the assigned compactness interface at author level,
including the seemingly high-regularity observation issue. A native
carrying gate, if wanted, is for main to decide. Further global use
requires the independent response, propagation, trace, and tail
inputs just listed, as well as an actual geometric entry into this
fixed reference neighborhood. General N, X, CB, and SC uniqueness
remain open. This round starts no automatic next task.
