# R012 C002 — full stress balance and the original-wave derivative flux

Author/challenger C; RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra/ultra;
actual backend weights UNKNOWN. Native C id supplied by the coordinator:
01a1545d-414b-7752-bc46-fb179384a083. Activation:
CB2D-R012-20261019T132542Z-e359a6e3. T0=2026-10-19T13:25:42Z;
hard end=2026-10-19T19:25:42Z, unchanged.

This is an author derivation and continuing-round checkpoint. It supplies
exact failures of two original-source probes, not a complete exclusion.
The stopped C001 direction is not developed here and no completed C001
proof or turn is invented. The saved C001 calibration is unchanged.

## 1. Hypotheses, physical objects, and actual dependency boundary

Keep the original arbitrary pre-fixed k>0, d in S^1 and
\[
 p(x)=e^{ikd\cdot x},\qquad U_j=p+s_j,\qquad
 \mu_j=q_j\,ds_{\Gamma_j},\quad q_j=\partial_{\nu_j}U_j.
 \tag{1.1}
\]
Each original D_j is the nonempty smooth Jordan material in the input,
G_j is its connected exterior, U_j=0 on all Gamma_j, and only s_j is
outgoing. The full source convention is
\[
 L=\Delta+k^2,\quad L\Phi_k=-\delta,\quad
 \Phi_k=(i/4)H_0^{(1)},\quad
 s_j=-S_jq_j,\quad
 F_j(\theta)=-\int_{\Gamma_j}e^{-ik\theta\cdot y}q_j(y)\,ds_y .
 \tag{1.2}
\]
No source arc, regular part of the kernel, phase, normal zero, or resonance
mode is removed. All derivatives below act on the same actual fields.

When comparing a hypothetical same-data pair, write F_1=F_2=F. Rellich
gives equality only on its common unbounded fluid E. Use the actual complete
comparison domains from R001: the true annulus A in strict N2; or each
complete cell C of Q_j=Omega\cl(D_j) in nonnested X0/X2. On C use V=U_j,
with its entire zero boundary and normal Q_n=partial_n V. The boundary
parts are the other original wall's exposed arcs A_C and the own wall
arcs B_C:
\[
 (n,Q_n)=(\nu_*,q_*)\text{ on }A_C,\qquad
 (n,Q_n)=(-\nu_j,-q_j)\text{ on }B_C.
 \tag{1.3}
\]
These are restrictions of actual fields, not freely chosen elements of a
kernel and not the sufficiency construction of the gluing calibration.
For X2 the two fields remain distinct in hidden common fluid.

The R001 complete-cell and exposed-geometry files, full-source radiation
file, dependency index and erratum were read in full. The full finite-order
ancestor referred to by those files is not in this packet. Consequently
the applications to their geometric classification retain that explicit
supplied dependency; the present stress identities themselves are proved
for the stated actual domains. The R011 C001/C002 and MAIN001/MAIN002/MAIN003 full
computations were read to avoid repeating their paid capacity, clamped-source,
or negative cross-term arguments. No R011 spectral exclusion is reproved or
used as a premise for a new claim.

## 2. First direct attack: the complete total-field stress

For any actual Helmholtz field V define the real symmetric tensor
\[
 T_{ab}[V]=\operatorname{Re}(\partial_a V\,\overline{\partial_b V})
 -\frac12\bigl(|\nabla V|^2-k^2|V|^2\bigr)\delta_{ab}.
 \tag{2.1}
\]
Differentiating, the mixed Hessian terms cancel and
\[
 \partial_aT_{ab}
 =\operatorname{Re}\bigl((\Delta V+k^2V)\overline{\partial_bV}\bigr)=0.
 \tag{2.2}
\]
For a real smooth vector field X put
\[
 a_X=\tfrac12\operatorname{div}X,\qquad
 S_X=\operatorname{sym}DX-a_X I .
\]
The complete bulk term, with its signed part retained, is
\[
 T[V]:DX
 =S_X:\operatorname{Re}(\nabla V\otimes\overline{\nabla V})
   +k^2 a_X|V|^2.
 \tag{2.3}
\]
In two dimensions S_X has trace zero. It is not generally positive.

On a true zero wall, grad V=Q_n n, so
\[
 T[V]n=\tfrac12|Q_n|^2n.
\]
The divergence theorem therefore gives the exact multiplier formula
\[
 \boxed{\frac12\int_{\partial C}(X\cdot n)|Q_n|^2\,ds
 =\int_C\left[
 S_X:\operatorname{Re}(\nabla V\otimes\overline{\nabla V})
 +k^2a_X|V|^2\right]dx.}
 \tag{2.4}
\]
The same formula holds on the true N2 annulus with both boundary components.
Actual U_j has bounded derivatives on the finite comparison closure, from
its original smooth-wall regularity and interior regularity elsewhere.
Remove radius-epsilon pieces at the finite cell vertices: stress and X
are bounded and the added arc lengths are O(epsilon), so those fluxes tend
to zero. Equivalently use weak integration by parts. No extra corner atom
or discarded normal-zero neighborhood is involved.

Three exact specializations are
\[
 \int_{\partial C} n|Q_n|^2\,ds=0,\qquad
 \int_{\partial C}(J(x-o)\cdot n)|Q_n|^2\,ds=0,
 \tag{2.5}
\]
\[
 \boxed{\int_{\partial C}((x-o)\cdot n)|Q_n|^2\,ds
       =2k^2\int_C|V|^2\,dx>0.}
 \tag{2.6}
\]
They use respectively X constant, X=J(x-o), and X=x-o. Nonzero actual V
on each nonempty C follows from UCP in its connected original exterior
and the original plane plus decaying scatter at infinity. No sign of
(x-o).n is assumed.

## 3. Where the original plane and the full second wall actually enter

For a single original material, the full source/Green identity is
\[
 \int_\Gamma f\,\overline q\,ds
 =F_v(d)-\frac{i}{4\pi}\int_{S^1}F_v(\theta)\overline{F(\theta)}\,d\theta ,
 \tag{3.1}
\]
where v is any outgoing Helmholtz field on that same exterior, f is its
full wall trace and F_v its far field in the input normalization. In this
file v is always s or a differential expression in s; it is not an
additional incident scattering solution.

To see the signs and source content, apply the second Green identity to
v and bar U on the region between the entire original wall and a physical
circle. The inner boundary contributes int f bar q. The outer plane
part of the bracket is -F_v(d); the scattered part tends to
i/(4pi) int F_v bar F. Their negative gives (3.1). These constants are
also obtained directly from the source far-field expression in (1.2)
and the two-dimensional outgoing Hankel Wronskian. This is the complete
identity proved in R001/ROOT_FULL_SOURCE_RADIATION_001, re-used with its
exact assumptions, not a new external theorem.

Taking v=s, f=-p, and using F(d)=-int bar p q gives
\[
 \operatorname{Im}F(d)=\frac{\|F\|_2^2}{8\pi}.
 \tag{3.2}
\]
For any real constant vector e take v=e.grad s. Then
\[
 f=(e\cdot\nu)q-ik(e\cdot d)p,\qquad
 F_v(\theta)=ik(e\cdot\theta)F(\theta).
\]
Substitution, with int p bar q=-bar F(d), yields
\[
 \begin{split}
 \int_\Gamma(e\cdot\nu)|q|^2
 &=ik(e\cdot d)(F(d)-\overline{F(d)})
       +\frac{k}{4\pi}\int(e\cdot\theta)|F|^2\\
 &=-\frac{k}{4\pi}\int e\cdot(d-\theta)|F|^2 .
 \end{split}
\]
Hence the full original radiation force is
\[
 \boxed{\mathbf Q_j:=\int_{\Gamma_j}\nu_j|q_j|^2\,ds
       =-\frac{k}{4\pi}\int_{S^1}(d-\theta)|F|^2\,d\theta,}
 \tag{3.3}
\]
\[
 \mathbf Q_j\cdot d
 =-\frac{k}{4\pi}\int(1-d\cdot\theta)|F|^2<0.
 \tag{3.4}
\]
F is nonzero: otherwise Rellich would give s_j=0 and the full original
wall would force p=0, contrary to |p|=1. Smooth nonzero F cannot be
supported on the single direction d, proving the strict inequality.

The incident term -ik(e.d)p in the boundary trace is essential in (3.3).
Removing it would lose the -d term of the force. At every outer circle
the original condition remains
\[
 (\partial_r-\Lambda_{\rm out})U_j
   =(\partial_r-\Lambda_{\rm out})p .
 \tag{3.5}
\]
Total U_j was never treated as outgoing.

Now use the *complete* second wall, not a selected arc. From (2.5) and
(1.3), for each color,
\[
 \int_{A_C}\nu_*|q_*|^2-\int_{B_C}\nu_j|q_j|^2=0.
 \tag{3.6}
\]
Adding all its cells and retaining the common own exposed arcs gives
\[
 \mathbf Q_*=\mathbf Q_j.
 \tag{3.7}
\]
Thus the strictly negative original force is transmitted through the
complete graph. It is not zero on either closed original wall. For strict
N2, (3.6) becomes Q_+=Q_- on the two complete annular walls. It does not
say Q_+=0 or Q_-=0.

In X2 the summation is per color. An other-wall curve inside a cell is not
its boundary and is not assigned a zero trace. Buried coincident arcs keep
their original labels and orientations. No cross-color cancellation there
is used. Formula (3.7) is a necessary balance, not source incompatibility.

### 3.1 The first exact failure: dilation does not remove stored energy

Define the full wall moment
\[
 M_j(o)=\int_{\Gamma_j}((x-o)\cdot\nu_j)|q_j|^2\,ds .
\]
On a physical circle enclosing both materials, (2.2) with X=x-o gives
\[
 M_j(o)=2\int_{C_R}(x-o)\cdot T[U_j]n\,ds
              -2k^2\int_{G_j\cap B_R}|U_j|^2\,dx .
 \tag{3.8}
\]
This is a finite-domain identity: no divergent far-field energy integral
has been subtracted. Equal original exterior fields give the same first
term, but they do not give equal second terms. Using the actual envelope,
\[
 \boxed{M_*(o)-M_j(o)=2k^2\int_{Q_j}|U_j|^2\,dx>0}
 \tag{3.9}
\]
whenever Q_j is nonempty. In genuine N2 this is
\[
 M_+(o)-M_-(o)=2k^2\int_A|U_-|^2\,dx>0.
 \tag{3.10}
\]
For X2, comparison of j=1 and 2 retains the two distinct integrals,
including their different fields on overlapping hidden fluid. Equal
forces make (3.9) independent of the choice of o; changing the center
does not cancel its right side.

The proposed contradiction “same exterior data imply equal dilation wall
moments” therefore fails at (3.8), with exactly the nonzero retained
volume term (3.9). This is a standard Rellich balance, not a new exclusion.
After finding this paid identity, the second probe below changes the
actual input to a purely outgoing derivative of the original scatter.

## 4. Why a geometric cutoff cannot simply make the bulk positive

Before that change, it is useful to delimit a specific multiplier shortcut.
This is a mathematical test of a universal local claim, not an assertion
that all future field-dependent multipliers fail.

Suppose X is a C^1 geometric vector field and the integrand (2.3) is
nonnegative at a point for **every** local Helmholtz solution at the fixed
k. Values and first derivatives can be prescribed independently there:
linear combinations of cos(kx_1), sin(kx_1)/k and sin(kx_2)/k realize any
such jet after translation and rotation. Set the value to zero. Then
S_X must be positive semidefinite on all real gradient vectors. Since its
trace is zero, S_X=0. Next set the gradient zero and value nonzero; this
requires a_X>=0. Conversely these two conditions do make (2.3) nonnegative.

For a concrete two-phase pressure test when S_X is nonzero, let e be its
negative unit eigenvector with eigenvalue -lambda, lambda>0, and f its
orthogonal positive eigenvector. At the point x_0 use
\[
 V(x)=\frac{\sin(k e\cdot(x-x_0))}{k}
       +i\epsilon\frac{\sin(k f\cdot(x-x_0))}{k},
       \qquad 0<\epsilon<1.
 \tag{4.1}
\]
Both real phases are independent, LV=0, V(x_0)=0, and (2.3) equals
-lambda(1-epsilon^2)<0 there. This is an exact nonphysical local test;
it does not satisfy the original full walls or outgoing data.

The condition S_X=0 is exactly the planar Cauchy–Riemann condition for
X_1+iX_2. Thus a multiplier satisfying this universal positivity condition
throughout a connected region is conformal. If it also equals the fixed
translation d on a nonempty open outer collar, analyticity forces it to
be d throughout that region. It then has a_X=0 and no strict positive
bulk term. A nontrivial cutoff or interior geometric modification therefore
introduces the trace-free strain term in (2.3), whose contraction with the
*actual* field must be estimated rather than deleted.

This is the first exact failure of that positivity shortcut. It leaves
open a multiplier whose sign uses extra original-source information;
it does not prove the impossibility of such information.

## 5. Different actual input: an outgoing derivative annihilating original p

For a real constant vector e define
\[
 D_e=e\cdot\nabla-ik(e\cdot d),\qquad
 v_{j,e}=D_eU_j=D_es_j.
 \tag{5.1}
\]
The equality is **exactly** D_ep=0 for the original coefficient-one p;
no incident direction or amplitude is changed. Differentiation commutes
with L. Since v_{j,e} is obtained by differentiating the full original
single-layer potential, it is outgoing, with full far field
\[
 F_{j,e}(\theta)=ik\,e\cdot(\theta-d)F(\theta).
 \tag{5.2}
\]
This is not an auxiliary illumination or a new scattering experiment.
It is a differential test of the same fixed original solution.

Let n be the chosen wall normal, tau=Jn, kappa=div n on a smooth wall
arc, and Q=partial_n U. On a zero wall, differentiating U along its
arclength gives
\[
 \nabla U=Qn,\quad
 {\rm Hess}\,U(\tau,\tau)=\kappa Q,\quad
 {\rm Hess}\,U(n,n)=-\kappa Q,\quad
 {\rm Hess}\,U(n,\tau)=\partial_\tau Q .
 \tag{5.3}
\]
For example gamma''=-kappa n for the tangent tau=Jn, fixing the curvature
sign in the second formula. Consequently
\[
 v_e=(e\cdot n)Q,\qquad
 \partial_n v_e=-\kappa(e\cdot n)Q
       +(e\cdot\tau)\partial_\tau Q-ik(e\cdot d)Q .
 \tag{5.4}
\]
There is no division by Q, so every normal zero stays in the formula.
The imaginary flux is therefore
\[
 \boxed{\operatorname{Im}(\overline{v_e}\partial_n v_e)
 =(e\cdot n)(e\cdot\tau)
       \operatorname{Im}(\overline Q\,\partial_\tau Q)
   -k(e\cdot d)(e\cdot n)|Q|^2.}
 \tag{5.5}
\]
The real curvature term cancels from this imaginary part; it was first
retained in (5.4), not assumed absent.

Integrate the divergence-free current of v_{j,e} in the entire original
exterior. Its outgoing flux is
\[
 {\cal R}_{j,e}=\frac{k^2}{8\pi}
        \int_{S^1}[e\cdot(\theta-d)]^2|F|^2.
 \tag{5.6}
\]
Combining (5.5), (5.6), and the already paid full force (3.3), define
\[
 H_j(e)=\int_{\Gamma_j}(e\cdot\nu_j)(e\cdot\tau_j)
                 \operatorname{Im}(\overline{q_j}\partial_{\tau_j}q_j)\,ds .
\]
One obtains the exact complete-wall identity
\[
 \boxed{H_j(e)=\frac{k^2}{8\pi}\int_{S^1}
       \big[(e\cdot\theta)^2-(e\cdot d)^2\big]|F(\theta)|^2\,d\theta.}
 \tag{5.7}
\]
Indeed the right side before simplification is
R_{j,e}+k(e.d)(Q_j.e), and
(a-b)^2-2b(b-a)=a^2-b^2 with a=e.theta, b=e.d.
In particular
\[
 \boxed{H_j(d)=-\frac{k^2}{8\pi}
           \int[1-(d\cdot\theta)^2]|F|^2<0.}
 \tag{5.8}
\]
For the unit choice e=Jd, the same functional is strictly positive and
equals -H_j(d). The full normal/tangent weight, rather than a sign for an
unweighted phase derivative, is essential.

This is a nonlocal relation tied directly to the original field and data.
It may also be written with the actual envelope q_* in place of q_j:
H_*(e) has the same right side. On that piecewise smooth envelope use
the complete open arcs; original smooth-wall derivatives are bounded at
the finite vertices, and small-circle current fluxes tend to zero. No
undefined curvature delta or phase winding across q=0 is introduced.

Relative to the supplied packet, (5.4)–(5.8) explicitly realize the original
derivative radiation balance as a tangential normal-source functional.
They are not claimed as a new independent source exclusion: the strict
far-field gap is already contained in R001's original-wave derivative
radiation calculation. The new boundary computation is author-level.

## 6. Execute the second-wall test rather than assume its sign

On the genuine bounded C use v_e=D_eV with precisely the same e,d,k.
This field is homogeneous in C, though it is generally not zero on its
boundary. Its total imaginary flux is zero. Formula (5.5) gives
\[
 \int_{\partial C}(e\cdot n)(e\cdot\tau)
       \operatorname{Im}(\overline Q_n\partial_\tau Q_n)\,ds
  =k(e\cdot d)\int_{\partial C}(e\cdot n)|Q_n|^2\,ds=0,
 \tag{6.1}
\]
where the last zero is the translation stress identity (2.5).
For actual fields, second derivatives are bounded at the finite vertices;
the same shrinking-arc argument justifies this use of (5.5).

The signs on the *whole* second wall can be checked without a phase
argument. On B_C,
\[
 n=-\nu_j,\quad\tau=-\tau_j,\quad Q_n=-q_j,\quad
 \partial_\tau Q_n=\partial_{\tau_j}q_j .
\]
Thus its (6.1) integrand is the negative of the corresponding Gamma_j
integrand. On A_C it is exactly the envelope integrand. Summing the
complete cells of a color, including the own exposed portions, gives
\[
 \boxed{H_*(e)=H_j(e).}
 \tag{6.2}
\]
Both sides of (6.2) are strictly negative for e=d by (5.8); the per-cell
difference is zero. In N2, (6.1) is the exact equality H_+(e)=H_-(e)
between the two complete closed walls. There is again no contradiction.

For general X2 this argument uses each actual U_j separately. No internal
hidden other-wall trace is set to zero. No equality of the two fields on
hidden fluid, cross-color orthogonality, or source cancellation at buried
opposite contacts is assumed.

The first false/unpaid next line would be to turn (6.1)'s zero *difference*
into H_*(d)=0 or to give either wall's phase-shear integrand a uniform
geometric sign. The original-field calculation instead gives the compatible
negative equality (5.8), (6.2). At regular q one can write
Im(bar q q_tau)=|q|^2 partial_tau arg q, but that rewrite supplies no sign,
and it is not used across normal zeros. A winding argument that deletes
those zeros or the changing factor (d.nu)(d.tau) would not prove the claim.

## 7. Screened plans, exact failures, and information gained

| Executed step | Calculation | Outcome |
|---|---|---|
| Total-stress translation versus original force | (2.5), (3.1)–(3.7) | The same nonzero force is transmitted; no opposite sign |
| Dilation and equal outer Cauchy data | (3.8)–(3.10) | A strictly positive stored-energy difference remains |
| Universal positive geometric cutoff | (2.3), (4.1) | A nontrivial cutoff retains indefinite trace-free strain |
| Different original input: outgoing annihilating derivative | (5.1)–(5.8) | Exact full-source functional, with strict sign for e=d |
| Full second-wall application of that sign | (6.1)–(6.2) | The negative functional is equal on both complete walls |

None is a repeat of the R011 scattered-capacity substitution, a clamped
volume null-source construction, or deletion of its negative cross term.
The first probe is a total-field geometric stress. After its exact failure
the second uses a purely outgoing differential field of the original
scatter, and retains its full wall flux. Nevertheless both end in compatible
identities; this fact is recorded rather than renamed as an exclusion.

There is no newly excluded original geometry and no independent new
nonlocal incompatibility theorem. The source functional (5.7) is genuinely
connected to q_* by an explicit calculation, but its full-graph value is
already paid by (6.2). Neither an abstract separation nor assumed
nonmembership of q_* was used.

## 8. Scope, one first open arrow, and reproduction

Complete X0, general X2, N2, M and the original CB2D target remain unproved.
High spectral indices, all resonant kernels, both phases, all normal zeros,
nonconvex geometry, arbitrary allowed angles, and buried contacts have
not been removed. The geometric-classification dependency remains explicit.
R005 C and all older limited scopes are unchanged; R009 stays frozen.

The single first open arrow is:

    the original fixed-p source, with the full signed stress and derivative
    balances above, -> impossibility of simultaneous actual full-wall
    realization (in particular all two-color q_* matches in complete X0).

For the tested arguments the exact obstruction is (3.9) plus the compatible
negative equality (5.8), (6.2), not an unspecified small remainder.
Drop an attempt to infer exclusion from these identities alone. Any further
multiplier use would need an independently justified actual-source estimate
on the retained strain/volume or normal-source terms. This is a bounded
lane checkpoint, not a decision to end the round or initiate another round.

The coordinator's separate local diagnostic was reconstructed in
NONLEADING_CHALLENGE_002.md. That nonphysical lemma check is not counted
as the direct physical mechanism, and does not audit unseen strongest
author/main manuscripts. No complete candidate has been assembled, so
the two fresh full reconstructions and whole-original verifier gate have
not been triggered.

Reproduce by differentiating (2.1), evaluating Tn on a true zero wall,
keeping the finite outer-circle term in (3.8), and substituting the full
original-plane boundary trace into (3.1). Then check the three wall Hessian
components (5.3), take the imaginary part (5.5), insert the exact outgoing
normalization (5.6), and verify the orientation reversal on B_C. These are
analytic computations. No numerical certificate, executable mathematical
calculation, formal proof, external search, memory operation, service call,
nested model, Git/control change, or independent acceptance is claimed.
