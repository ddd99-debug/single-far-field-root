# R2A15: bounded Gevrey bandwidth audit on the actual physical wall

Worker stage11r2a; execution_backend: PHAROS; 2026-10-22 UTC.
Status: **AUTHOR_UNVERIFIED / BOUNDED FAILURE TO COMPLETE THE ASSIGNED
SIGNED RESPONSE THEOREM.** No gate is authorized or requested.

The positive calculations below are internal parts of this one author
analysis, not new facts or an accepted repair of N37/R2A14. The precise
failure is an unproved uniform physical regularity estimate, not a
counterexample to the proposed physical mechanism.

## 1. Physical object and independent domains

Fix the preassigned real k>0 and d in S² and the sole physical incident
field p(x)=exp(ik d·x), of coefficient exactly one. A legal CB material
D is nonempty, bounded and open, with path-connected material, connected
compact embedded one-sided C∞ complete boundary Γ_D, and connected
complete own exterior G_D=R³\closure(D). Its actual total field U_D=p+s_D
solves (Δ+k²)U_D=0 on all G_D, has zero trace on all Γ_D, and s_D is
outgoing. Full complex FF4 means
s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^-2). The material normal points into G_D.

Fix ONE finite positive-width body D_* from native fact
710f3a7e2925744b, Part B, after both of its parameters have been fixed.
Write q_*=∂νU_D*. This is that fact's g, not its adjoint q.
Select one of its specified transverse conormal zeros x_*.
The construction really leaves a spherical open patch of S_L,
L=(π+1)/k, around x_* unchanged, separated from the complete mouth,
rounding and inner tuning. P §1 checks this from the accepted geometry.
No Gevrey assertion is made about the rest of Γ_*.

Choose a disk on which q_* is one-to-one, with real coordinates
z=(Re q_*,Im q_*); let x_*(z) denote its inverse. P §2 gives an internal
fixed-body analytic argument for this chart. Choose compactly nested
annuli A_0⊂⊂A_1⊂⊂A_2⊂⊂A_3 in this disk, all avoiding z=0.
All annuli have positive inner radius and positive gaps. All controls
are supported in these protected patches. Let μ_*(z)>0 be defined by
dS_*=μ_*(z) dz_1 dz_2. The reference patch, annuli and margins are fixed
before any target or response size is selected.

Fix a Gevrey order s>1. For functions on the reference coordinate disk
define the concrete norm

    |v|_(s,ρ)=Σ_(α∈N²) ρ^|α|/(|α|!)^s ||∂^α v||_∞,       (G0)

where ρ>0 is a derivative width and the supremum is over that disk;
supported functions are extended by zero. Choose ρ below the widths
of the finitely many fixed Gevrey cutoffs used on these annuli.

An independent local base class is

    B_(s,ρ)(δ)={f∈C∞(Γ_*;R): supp f⊂x_*(closure A_3),
                         |f∘x_*|_(s,ρ)≤δ}.               (G1)

Here support at the annular boundary is understood with smooth zero
extension. For δ sufficiently small, each D_f is the normal graph
of f over D_*, realized by the fixed tubular ambient isotopy.
Native fact 9c6765dbbdd8695f, Part II, and the norm's C^6 bound give
one common smaller q_f-coordinate disk and persistence of the selected
transverse zero. Write x_f(z) for the inverse of the actual q_f on that
disk and dS_f=μ_f(z) dz. These are well-defined smooth objects, without
presuming a uniform Gevrey bound for them.

Independently specify the signed target class

    T_(s,ρ)(R0)={rhat∈C∞_c(A_0;R): |rhat|_(s,ρ)≤R0,
                              ∫ μ_* rhat dz=0}.          (G2)

The exact actual-area transport is

    r_f(x_f(z))=μ_*(z) rhat(z)/μ_f(z).                     (G3)

It preserves the zero mean and support. Its uniform Gevrey norm is
one of the costs to be proved; (G3) does not prove that cost.
These classes are not defined as the image of any construction.

Fix an enclosing legal observation body B with positive separation
from D_*. Use the complete observation norm X consisting of the
supremum of the full FF4 far field on a fixed compact complex
characteristic-sphere neighborhood, plus the supremum of the outgoing
field on a fixed complex neighborhood of a complete real collar of
∂B. The latter neighborhood lies beyond a fixed offset of Γ_* and
has imaginary width less than half the source-to-collar clearance.
No analyticity of B is required. All these choices and their positive
clearances precede f, rhat and ε. They survive small C^1 graphs.

## 2. What this audit obtains, and what it does not

At the fixed body f=0, the actual q_* and the full observation Poisson
kernels have factorial tangential derivative bounds on smaller
unchanged spherical patches. The argument uses commuting rotations,
the complete actual forward inverse, and the physical zero trace.
It does not deduce analyticity from the construction's C^j limit and
does not replace the actual field by the limiting point-port field.

Consequently, for any fixed finite list ξ_j∈R²\{0}, and amplitudes
a_j supported in A_2 with Σ_j|a_j|_(s,ρ)≤H, the actual first variation

    h_N(x_*(z))=Σ_j a_j(z) cos(N ξ_j·z),
    W_N=-E_*[q_*h_N]

satisfies |W_N|_X≤C H exp(-c N^(1/s)), for real N≥1 and constants
independent of N and of the amplitudes in this ball. E_* is the
complete outgoing Dirichlet solver on the actual G_*.
This is a first-variation result on a fixed physical body, not the
requested signed nonlinear realization for (G1)–(G3).

There is also an exact whole-response decomposition at f=0. Put

    g_N=H_* h_N²+2h_N Re(Λ_*(q_*h_N)/q_*),
    ρ_(N,t)=t h_N+t²g_N/2,

using the complete outgoing DtN Λ_*, actual mean curvature H_*=divΓν,
and division only near supp h_N. The second Eulerian derivative has

    Z_N=E_*[2i h_N Im(bar(q_*)Λ_*(q_*h_N))/bar(q_*)].

The full X increment is tW_N+t²Z_N/2+Rem, where
|Rem|_X≤C|t|³N⁵ if |t|N³≤1. Every mixed carrier is included in this
single compensator. For all fixed integers j≥0,
|ρ_(N,t)|_Cj≤C_j(|t|N^j+t²N^(j+3)). No factorial bound on C_j is
inferred from this statement.

For Lε=log(1/ε), N=(A Lε)^s and t=sqrt(ε N), all fixed C^j graph
costs tend to zero. The normalized first variation is bounded by
C ε^(cA-1/2)(A Lε)^(s/2); the normalized complete Taylor remainder
is bounded by C ε^1/2(A Lε)^(13s/2).
The exact remaining second-order term is N Z_N/2 minus the desired
direction. This audit has NOT proved its uniform signed-target bound.
Even a paid O(1/N) bound for it would give only logarithmic relative
error O((log(1/ε))^-s), not a positive ε power.

The Gevrey carrier bound is

    |h_N|_(s,ρ')≤H exp(b N^(1/s)),
    b=s(ρ' max_j|ξ_j|_1)^(1/s).                           (G4)

An optimistic compensator estimate with growth exp(2b N^(1/s))
would require b<c to choose a common schedule
1/(2c)<A<1/(2b). Actual DtN input width and chart-transport losses
must be included in b. This is a diagnostic of the missing estimate,
not a conditional substitute for the requested theorem. It rules
out inferring a Gevrey self-map from the fixed-j costs.

## 3. First unsupported physical step and bounded stopping point

The first missing uniform assertion for the independently defined
base class is a positive, specified ρ_q and bound C_q such that

    sup_(f∈B_(s,ρ)(δ))
      |q_f∘(Id+fν_*)∘x_*|_(s,ρ_q) ≤ C_q,                (M1)

with its dependence on ρ, ρ_q, δ and the local collar recorded.
The corresponding actual full Green/observation-kernel estimate
uniform in f and the entire observation set is also missing.
Native 9c gives C^6→C^1, not (M1). The fixed spherical rotation
argument no longer has homogeneous zero boundary data after a
nonzero graph; P §5 identifies the exact resulting commutator.

After (M1), further unpaid inputs would still be a width-controlled
localized actual DtN estimate, chart inversion and area-transport
bounds, and the finite-seminorm full mixed-carrier second-order
remainder. The last item is not borrowed from rejected N37 or
unsupported R2A14 §3. The present task stops at (M1), rather than
asserting the remaining arrows as hypotheses of a purported solution.

The exact primary source read, Kukavica–Vicol arXiv:1007.2012v1,
§2 and §5, provides a relevant factorial-recursion method and
explicit radius absorption for an elliptic Neumann pressure problem.
Its norms, boundary operator and fields are different. This audit
does not claim its Lemma 5.2 is an actual outgoing Dirichlet/DtN
theorem on our changing body. Nor does it claim that no applicable
theorem exists elsewhere.

Finally, P §7 constructs a real symmetric positive rank-one
C∞ smoothing kernel whose response to supported Gevrey carriers
fails every exp(-c N^(1/s)) bound. This refutes only the abstract
inference from smoothness to stretched-exponential decay. It is
explicitly not a physical DtN example and does not refute (M1).

No full signed Gevrey response, Gevrey self-map, iterative repair,
same-body target inverse, second zero wall, original counterpair or
general uniqueness conclusion is claimed. The current candidate
mechanism is returned incomplete, with the first unpaid estimate
identified. No autonomous successor is started.
# Evidence and first missing estimate

AUTHOR_UNVERIFIED. This is the proof and failure analysis for S.md.
All new deductions are internal to this one author packet. The only
native predecessors used are 710f3a7e2925744b and the indicated finite
regularity portions of 9c6765dbbdd8695f. No new fact is promoted.

## 1. The selected patch is actually spherical

In native 710 Part B the finite material is the positive set of a
mollified minimum of the inner-sphere, outer-sphere and channel defining
functions. In a region where the outer-sphere defining function is
separated from the other two by more than twice the mollification
radius, the minimum is that single coordinate throughout the averaging
box. The zero-mean even convolution therefore leaves that coordinate
exactly unchanged. This is equality, not convergence as h tends to zero.

The accepted proof's final choice makes the entire mouth and rounding
cap smaller than ε_port/8, while the two zero disks are near distance
ε_port from the port and have radii smaller than ε_port/8. Their smaller
patches are separated from the mouth by more than ε_port/4. Its tuning
map is supported at radii below R+1/(2k), whereas the outer radius is
L=R+1/k. Thus that map is the identity in a neighborhood of the chosen
outer-wall patch.

Fix ε_port and then one sufficiently small, strictly positive h once
and for all. Around either accepted zero, Γ_* is exactly S_L; its
material normal is the outward radial normal. Choose a compact patch
P_3, a larger open spherical patch P_4, and an exterior collar V_4 over
P_4, with positive separation from the aperture, rounding, every other
wall portion and the artificial collar edges. These are fixed
positive numbers. No claim of uniformity in h or ε_port is used.

This use of native 710 is limited to its finite actual geometry,
specified zeros and complete forward problem. The limiting field
W_ε and the limiting point-source model are never substituted for U_*.

## 2. An actual fixed-body factorial estimate

### 2.1. Local rotations with the full field retained

For a constant vector a let Ω_a=(a×x)·∇. These fields commute with
Δ+k² and with ∂r, and are tangent to every concentric sphere.
If v solves (Δ+k²)v=0 on V_4 and v=0 on P_4, every finite word in
the Ω_a has the same local PDE and zero spherical trace. This
statement is local; the rotations do not have to preserve D_* away
from this patch. We never assert that a rotated field is another
physical scattering solution on the whole exterior.

Here is a quantitative local estimate. For nested collar patches
V'⊂V with artificial-boundary separation δ0>0 and the same spherical
zero boundary, a cutoff η equal to one on V' and vanishing near the
artificial boundary of V gives, by testing against η² bar(v),

    ||∇v||_L2(V') ≤ C(k+δ0^-1)||v||_L2(V).               (2.1)

The physical-wall term vanishes because v has zero trace there.
To see the estimate, integrate the equation to obtain the gradient
square, bound 2η v∇η·∇bar(v) by half that square plus
2|∇η|²|v|², and retain k²|v|² on the right. The cutoff has
|∇η|≤C/δ0. The same reasoning applies to complex v.

The vector fields Ω_a have bounded coefficients on the fixed collar.
Divide a fixed separation d0 into m+1 equal pieces and apply (2.1)
successively to the m commuting words. For |a_i|≤1 this gives

    ||Ω_(a_m)...Ω_(a_1)v||_L2(V_2)
         ≤ [C(1+(m+1)/d0)]^m ||v||_L2(V_4)
         ≤ C0 C1^m m! ||v||_L2(V_4).                   (2.2)

The last bound follows from m!≥(m/e)^m and enlarging the fixed
constant for m=0. Only first-derivative cutoffs enter this iteration.

Reserve a fixed additional separation between V_2 and V_1, independent
of m. The local homogeneous zero-Dirichlet H4 estimate on V_1,
followed by the normal trace H^(5/2)→C^0, gives

    ||Ω_(a_m)...Ω_(a_1) ∂r v||_C0(P_1)
         ≤ C2 C1^m m! ||v||_L2(V_4).                   (2.3)

For clarity, this last estimate uses only a fixed finite number of
regularity steps for each word: tangential difference quotients of a
flattened spherical patch, the equation for the missing second normal
derivative, then two further differentiations and trace. Its finite
order proof is the local mechanism explicitly present in native
9c Part II.2, (R13)–(R14); a first Caccioppoli estimate replaces the
H1 norm there by the L2 norm on a larger patch. The operator, charts
and collar gaps in this final step are fixed. No m-dependent H4
constant is inserted into (2.3).

Products of two fixed rotation flows parametrize a small spherical
patch. At the center of such a chart, each mixed derivative of their
pullback is a word of the two rotation generators. At a nearby center
the generators are fixed rotations of these vectors, still bounded.
Consequently (2.3) supplies C C1^m m! for chart derivatives of total
order m after a fixed exponential adjustment of C1. Equivalently,
the Taylor coefficient of degree (a,b) is bounded by
C C1^(a+b)(a+b)!/(a!b!)≤C(2C1)^(a+b); Taylor's remainder tends to
zero on a smaller disk by the same derivative estimates. This proves
real analyticity and a positive uniform local complex radius for
the normal trace. It is a written boundary argument, not an inference
from real-analyticity at interior points alone.

For v=U_*, the full physical weak inverse bounds the initial norm by
C||B_*^-1||||ell_p||. The field has exactly the original zero wall
and the original nonzero load. Thus q_* has the stated factorial bound.

### 2.2. Full kernels, including their remote-body dependence

Let O be the fixed complete complex observation set specified in S.
For a real observation point o, write the outgoing Dirichlet Green
function near the wall as

    G_o(y)=Φ_k(y-o)-E_*[Φ_k(·-o)|Γ_*](y),
    Φ_k(x)=exp(ik|x|)/(4π|x|).                           (2.4)

It has zero trace on the complete actual wall. For o in the allowed
complex neighborhood use the branch of sqrt((y-o)·(y-o)) whose real
part is positive at real separated points. The source-to-wall
clearance and the chosen imaginary width bound this branch and all
fixed boundary derivatives uniformly. The full outgoing inverse,
applied with a fixed boundary lift, bounds the H1 norm of the second
term on V_4 uniformly in o. In that collar the first term also has a
uniform bound, and G_o solves the homogeneous PDE with zero trace.

Apply (2.3) to G_o. By bilinear Green reciprocity, the normal trace
P_*(o,y)=∂ν_y G_o(y) is exactly the full Poisson observation kernel
with physical area measure:
E_*b(o)=∫Γ_*P_*(o,y)b(y)dS_y. This identity is first checked for real
o and extends to the compact complex set through the displayed
representations. Its derivative estimates hold uniformly in o.
All remote geometry is still present in E_* in (2.4). It is not
discarded as an unspecified smoothing term.

For the full FF4 kernel use the same argument for the actual zero-wall
total solution with the mathematical test plane exp(-ik ζ·y), where
ζ ranges over the fixed compact complex characteristic sphere.
The right side of the full outgoing weak problem is bounded uniformly
in ζ. Mixed reciprocity identifies its material normal trace with
the FF4 Poisson kernel in the stated normalization. These test fields
supply a kernel representation; the physical shape perturbation still
uses only p.

This proves a common factorial bound for the source-variable
derivatives of both complete observation kernels. It also explains
why the non-Gevrey remote rounding does not by itself destroy local
analyticity at this fixed spherical patch.

Since Dq_*(x_*) has real rank two, the analytic inverse function
theorem gives an analytic inverse x_*(z) on a smaller disk. For a
direct radius interpretation, choose a complex neighborhood on which
Dq differs from its invertible value by less than half its least
singular value; the inverse is obtained by the uniform contraction
map there. Shrinking the disk once gives fixed positive complex
margins for x_*, μ_*, q_* and every observation kernel after pullback.
On compact annuli avoiding zero, 1/q_* and 1/bar(q_*) are real
analytic as well. Conjugation here is of real-coordinate functions.

These constants depend on the fixed h, ε_port, full inverse norm,
collar clearances, analytic chart and inverse-Jacobian margin. There
is no claim of bounded constants in a degenerating one-port family.

## 3. Gevrey norm calculations and the actual first variation

The norm (G0) is a Banach algebra on the fixed disk:

    |uv|_(s,ρ)≤|u|_(s,ρ)|v|_(s,ρ).                      (3.1)

Indeed for β≤α, with m=|α| and l=|β|, the coefficient in the
weighted Leibniz rule is at most
binom(m,l)(l!(m-l)!/m!)^s=binom(m,l)^(1-s)≤1.
Summing over α and β proves (3.1).

For 0<ρ'<ρ and a coordinate derivative, the explicit width-loss bound is

    |∂_j v|_(s,ρ')
      ≤ ρ^-1 sup_(m≥1) m^s(ρ'/ρ)^(m-1) |v|_(s,ρ).      (3.2)

The displayed supremum is finite and grows at most
C_s(1-ρ'/ρ)^-s as the ratio tends to one. Higher derivatives
have the corresponding products (m+1)...(m+l) to power s.
Thus finite differentiation is bounded only after a recorded
width loss in this norm. A positive real lower bound of a multiplier
alone does not give a uniform Gevrey bound for its reciprocal;
derivatives and a smaller width must also be paid.

Analytic functions on our compact chart have finite (G0) norm for
every fixed ρ because s>1: the derivative bound C R^-m m! gives
a convergent series Σ(m+1)(ρ/R)^m/(m!)^(s-1).
The resulting constants can grow with ρ/R and remain fixed here.
Compactly supported cutoffs are chosen of order s>1 and at an
admissible width. The usual explicit flat function
exp(-x^(-1/(s-1))) for x>0, zero for x≤0, supplies such cutoffs
after products, rescaling and normalization on separated intervals.
One can check its order by differentiating in complex disks of
radius proportional to x and maximizing x^-m exp(-c x^-1/(s-1)):
the bound is C^(m+1)(m!)^s. This also records the dependence on
the support gap through the rescaling factor. For s=1 a compactly
supported analytic function on a connected chart is zero.

For the fixed finite carrier family in S, write the X-valued
integrand of each first variation as

    A_(o,j)(z)=P_*(o,x_*(z)) q_*(x_*(z)) μ_*(z) a_j(z).

Section 2 and (3.1) give a uniform bound
sup_o |A_(o,j)|_(s,ρ)≤C|a_j|_(s,ρ).
Let e=ξ_j/|ξ_j|. The directional derivative obeys
||D_e^m A||∞≤C H (sqrt(2)/ρ)^m(m!)^s.
There is no boundary term because the amplitude is supported
strictly inside the coordinate domain. Integrating by parts m times,

    |∫A_(o,j)(z) exp(iNξ_j·z)dz|
      ≤ C H [sqrt(2)/(ρ N|ξ_j|)]^m(m!)^s.               (3.3)

Put Y=(ρ N|ξ_j|/(2sqrt(2)))^(1/s). For Y≥2, choose
m=floor Y. Since m!≤m^m, the bracketed expression is at most
2^-m. Increasing the front constant for Y<2 yields

    |W_N|_X≤C H exp(-c N^(1/s)),                         (3.4)

with, for example, a smaller fixed c than
(log 2) min_j(ρ|ξ_j|/(2sqrt(2)))^(1/s).
This is a uniform actual full-X estimate for this fixed body and
independently bounded amplitude family. No lower decay bound,
strict positivity of |W_N|, or relation to every target rhat is
needed or claimed.

For real ξ the norm of exp(iNξ·z) is bounded by
Σ_m (ρ'N|ξ|_1)^m/(m!)^s. For nonnegative b_m,
Σ b_m^s≤(Σ b_m)^s when s≥1. Apply this with
b_m=(ρ'N|ξ|_1)^(m/s)/m! to obtain the exact convenient bound

    |exp(iNξ·z)|_(s,ρ')≤exp[s(ρ'N|ξ|_1)^(1/s)].          (3.5)

Together with (3.1), this proves (G4). It is an upper bound, not a
matching asymptotic or a lower bound for the constructed graph.

## 4. The entire physical response, and the exponent balance

### 4.1. Exact compensated jets and Taylor remainder

Let h=h_N be the TOTAL real sum of all carriers and define the single
g=g_N in S. Outside a slightly larger nonzero-q annulus set it to zero.
The outer factor h ensures smooth extension at its support edge;
Λ_*(q_*h) is still the response of the complete actual outgoing problem.

For the true normal graph ρ(t)=t h+t²g/2, differentiating the whole
zero-wall trace gives the outgoing Eulerian derivatives

    W|Γ_*=-h q_*,
    Z|Γ_*=-2h∂νW-h²∂ν²U_*-g q_*.

The boundary PDE, with zero tangential trace, gives
∂ν²U_*=-H_*q_*, and W=-E_*[q_*h] gives
∂νW=-Λ_*(q_*h). Substitution proves exactly the Z formula in S.
Every h_iΛ(qh_j) and every H h_i h_j is retained. Summing compensators
computed carrier by carrier would fail this identity.

The fixed physical forward map is analytic in a small C1 graph ball.
To specify the complete source, use a fixed tubular extension Ψ_ρ
equal to the identity near an outer sphere S_R. On the fixed exterior
inside that sphere its form is

    B_ρ(u,v)=∫[A_ρ∇u·∇bar(v)-k²J_ρ u bar(v)]
                         -<T_R u,v>,
    A_ρ=J_ρ DΨ_ρ^-1 DΨ_ρ^-T, J_ρ=det DΨ_ρ,
    ell_p(v)=<(∂r-T_R)p,v>.                              (4.1)

The complete outgoing T_R, mass, metric and ell_p are unchanged or
pulled back exactly as displayed. The reference inverse exists at
this actual fixed body. Since ||B_ρ-B_0||≤C||ρ||C1, its Neumann
inverse is uniformly bounded and analytic for sufficiently small
complexified C1 norm. The complexification is only of coefficients.
All physical graphs are real. A fixed offset-surface representation
maps the solution boundedly into X; thus the third Taylor remainder
is bounded by B3||ρ||C1³. This is the same fixed-body forward mechanism
as native 9c Part II.1 and the historical C127 §§1–2, restated here.

The fixed finite-order DtN Sobolev estimates imply, for each fixed j,

    ||h_N||Cj≤C_j N^j,   ||g_N||Cj≤C_j N^(j+3).         (4.2)

For the second inequality use the complete bounded map
Λ_*:H^(j+3)→H^(j+2), surface H^(j+2)→Cj, multiplication by fixed
q_*, and Leibniz. In a product with an l-th derivative of h, use
the (j-l)-th bound for the other factor, giving N^(j+3), not
N^(2j+3). This is only a finite-order estimate for each j.

The second-order Taylor terms not in tW+t²Z/2 are the Hessian
terms involving t³(h,g) and t⁴(g,g). Together with the cubic remainder,

    ||Rem||X ≤ C[|t|³N⁵+|t|⁴N⁸+(|t|N+t²N⁴)³]
             ≤ C'|t|³N⁵,  if |t|N³≤1.                  (4.3)

All constants in (4.2) at any specified j are uniform on the bounded
amplitude family because (G0) bounds every needed finite derivative.
This does not control their growth as j tends to infinity.

### 4.2. What the logarithmic substitution actually pays

For a desired target r on the actual annulus, denote its desired
outgoing direction by V_r=(i/4)E_*[r/bar(q_*)].
Put N=(A log(1/ε))^s, t=sqrt(ε N), for ε small enough that N≥1.
The exact decomposition is

    (O(ρ_(N,t))-O(0)-εV_r)/ε
        = sqrt(N/ε) W_N + (N Z_N/2-V_r) + Rem/ε.        (4.4)

Here O denotes the outgoing field increment observed in all of X;
the difference of actual total fields is outgoing. From (3.4) and
(4.3), with Lε=log(1/ε),

    ||sqrt(N/ε)W_N||X
        ≤ C ε^(cA-1/2)(A Lε)^(s/2),                    (4.5)
    ||Rem/ε||X
        ≤ C ε^1/2(A Lε)^(13s/2).                       (4.6)

The condition tN³≤1 follows from
sqrt(ε)(A Lε)^(7s/2)→0.
Equation (4.2) gives, for every fixed j,

    ||ρ_(N,t)||Cj
      ≤ C_j[sqrt(ε)(A Lε)^(s(j+1/2))
                       +ε(A Lε)^(s(j+4))]→0.          (4.7)

In particular the C2 graph radius, reach, all legal CB conditions
and observation gap are paid at this fixed base for small ε.
The full source and full outgoing tail have not been truncated.

The middle term of (4.4) is the complete signed-response obligation.
If it were bounded by C/N for the required target construction, its
contribution would be C(A Lε)^-s. That assertion is NOT proved here
for the independent moving-base and target classes. The exact
conditional algebra (4.4) does not make it a premise of a new theorem.
The calculation also shows precisely why a positive ε-power cannot
be assigned to a generic 1/N second-order bound.

To examine a Gevrey graph norm, suppose only for this diagnostic
that a localized DtN estimate could use input width ρ_1 and output
width ρ_2<ρ_1, with finite width-loss constant C_DtN, and that all
coordinate changes were already paid. Set
b=s(ρ_1 max_j|ξ_j|_1)^(1/s). The product formula for g would then
give a bound of the form C_DtN N^p exp(2b N^(1/s)), with a fixed
finite p; the factor Hh² has the same or smaller exponential rate.
The two graph contributions would be bounded by

    C sqrt(N) ε^(1/2-bA),
    C_DtN N^(p+1) ε^(1-2bA).                            (4.8)

Thus these upper estimates make the graph small only with bA<1/2,
whereas (4.5) needs cA>1/2. The sufficient interval for A is

    1/(2c)<A<1/(2b),  which is nonempty if b<c.          (4.9)

A smaller output width may make this possible. Merely saying
“take a smaller width” does not specify ρ_1, the remaining ρ_2,
or C_DtN. For fixed multiphase lists the largest carrier enters b
and the smallest decay exponent enters c. Phase separation by
very large rescalings worsens this ratio. The constants in (3.2)
already diverge as widths coalesce. An operator or chart estimate
with a further width factor must be accounted for before (4.9).

Failure of (4.9) for particular upper bounds is not a theorem that
no control exists. Conversely, (4.7) is not evidence for (4.8).
Even a successful one-step choice could consume a fixed fraction
of the width at each call; no positive limiting width or iteration
would follow without another argument.

## 5. First missing moving-body estimate

The base class (G1) is physically lawful independently of its output.
For instance its coordinate C6 norm is at most
δ Σ_(j=0)^6 (j+1)(j!)^sρ^-j. Fixed analytic chart and collar factors
convert this to the ambient C6 norm. Choose δ below the native
9c C6 radius and below the gap and inverse-Jacobian thresholds.
Then the complete weak inverse is uniformly bounded, and q_f is
uniformly C1-close to q_* after scalar material pullback. A quantitative
inverse-function contraction gives the common smaller q-coordinate
disk, selected zero and annuli. This proves only those finite-norm
and topological statements.

The first new estimate needed is (M1), with a width ρ_q bounded
below in terms of the independently fixed input parameters and
with no dependence on uncontrolled higher derivatives of f.
A full observation-kernel analogue is required uniformly over
the entire complex observation set. These cannot be obtained by
letting the integer j in a finite Cj estimate vary without bounding
its constants.

There is a concrete reason why §2 cannot simply be repeated.
On a nonspherical graph Γ_f, a fixed rotation Ω is no longer
tangent to the actual zero wall. It satisfies

    (Ω U_f)|Γ_f=(Ω·ν_f) q_f,                            (5.1)

which is generally nonzero. Its Caccioppoli argument therefore
has a boundary lift. Differentiating that lift repeatedly introduces
derivatives of the moving normal and of q_f itself. Equivalently,
in fixed flattened coordinates, for
L_f=div(A_f∇)+k²J_f and a tangential multi-index α,

    L_f ∂^α u_f
      =-Σ_(0<β≤α) binom(α,β)
          [div((∂^β A_f)∇∂^(α-β)u_f)
                        +k²(∂^β J_f)∂^(α-β)u_f].       (5.2)

The coefficients locally have Gevrey derivative bounds inherited
from the graph, but (5.2) is a recursion, not its weighted solution.
One must solve the tangential/normal derivative recurrence on
shrinking collars with explicit factorial constants and sum the
weighted convolutions. The low-norm full inverse supplies the
initial norm, not the absorption of those convolutions.

The scalar physical trace also retains the exact factor

    q_f∘Ψ_f=|DΨ_f^-T ν_*| ∂ν_* (U_f∘Ψ_f).              (5.3)

It is not the flux density with an area Jacobian. Formula (5.3)
follows from the zero tangential trace, and is exactly native
9c (R27). A Gevrey estimate for its right side and its parameter
uniformity has not been supplied here. This is the declared
first unsupported step.

Once (M1) were proved, the following would still require actual
bounds, not merely definitions:

* Inversion of q_f as a real Gevrey map with fixed inverse-Jacobian
  margin, composition by x_f, and the resulting metric and area
  μ_f. Formula (G3) requires a controlled reciprocal μ_f^-1;
  a zero integral alone pays none of these norm costs.
* For cutoffs χ_1,χ_2 supported on nested protected patches, an estimate
  of |χ_1Λ_f(χ_2 v)|_(s,ρ_out) by a specified norm of v at a larger
  positive width, with the norm of the actual full forward inverse
  and the nonlocal response included. The radiation part and every
  tail from outside the patch must satisfy the claimed factorial
  bound; ordinary smoothing is insufficient.
* A uniform finite-order classical symbol and oscillatory remainder
  estimate for the complete mixed-carrier quadratic expression. The
  unproved R2A14 layer remainder is not used for this step. The a39
  fixed-smooth repair is a distinct task and has not been assumed.
* The finite Gevrey partition, divergence lift and positive square
  roots used to produce both signs of each rhat. Radial integrations
  have finite support costs; differentiations, changes of chart and
  square roots of positive coefficients consume width. The earlier
  algebraic tensor construction does not fix their constants.
* Conversion of the final graph over Γ_f to a graph over Γ_*.
  It is not f+ρ. The actual normal projection, its inverse and the
  composition must obey a normed-scale estimate at the remaining
  width before one can speak of a physical base-class self-map.

This list records downstream debts; no proof is claimed by assuming
the entire list. The candidate mechanism stops at (M1).

## 6. What the exact primary paper supplies

The source personally read is Igor Kukavica and Vlad Vicol,
“On the analyticity and Gevrey class regularity up to the boundary
for the Euler Equations”, arXiv:1007.2012v1, submitted 2010
(the arXiv page currently lists only v1; related journal DOI
10.1088/0951-7715/24/3/004). Its Definition 2.1 uses
||∂^αv||∞≤M(|α|!)^s/τ^|α|. Its X_τ norm is instead a sum of
weighted L2 seminorms on nested, transported subdomains, with
a small weight on the number of normal derivatives.

The precise relevant system in its §5, (5.19)–(5.20), is an
elliptic NEUMANN problem

    -Δp=A_ij∂_ij p+B_j∂_j p+f,
    -∂_3 p=C_j∂_j p+g,

with A_33=C_3=0, small leading/boundary coefficient perturbations,
and Gevrey coefficients arising from the fixed flattened boundary.
Its Lemma 5.1 starts with a finite H2 estimate. Equations
(5.25)–(5.37) track tangential commutators and normal derivatives.
The key sums in (5.38)–(5.51) contain coefficients proportional
to η/(1-η) and ε_normal/(1-η), with η=τ/τ_*.
Lemma 5.2 absorbs them by choosing
ε_normal=1/(1+4C_*) and τ≤ε_normal τ_*.
Remark 2.2 also records a possible fixed radius loss on composition
with the boundary chart.

These are relevant proof techniques and a concrete warning about
near-equal widths. They are not a theorem for Λ_f on the present
exterior Dirichlet geometry. The source does not identify our
C_*, ρ_q, complex-observer constants, nonhomogeneous Dirichlet trace
lift, or family-uniform normal-chart inversion. We have not performed
that specialization and do not invoke Lemma 5.2 as a black box.
In particular, a Neumann pressure equation is not converted into
our outgoing Dirichlet problem merely by calling both elliptic.

Matlas searches returned finite Sobolev and unrelated results, not
the needed factorial theorem. That retrieval outcome is not a
nonexistence assertion about the literature. The direct PDF reading,
rather than those snippets, is the source of this comparison.
No external theorem is imported into a new fact or submitted.

## 7. A precise diagnostic: smooth tails do not imply Gevrey decay

This construction tests only an abstract inference about smoothing
operators. It is not an outgoing DtN realization and has no physical
CB conclusion.

Work first on R. Choose a nonzero real compactly supported Gevrey-s
function η, and let a=η*tilde(η), where tilde(η)(x)=η(-x).
Then a is real, even, compactly supported and Gevrey-s, and its Fourier
transform is |hat(η)|²≥0. Choose η with nonzero integral. Hence
hat(a²) is a positive normalization constant times hat(a)*hat(a),
so hat(a²)(ξ)≥0 and hat(a²)(0)=∫a²>0.
Shrink the support by a fixed rescaling if desired.

Let N_j=2^j and c_j=exp(-j²), j≥1, and define

    v(x)=a(x) Σ_(j≥1)c_j cos(N_j x),
    h_j(x)=a(x)cos(N_j x).                              (7.1)

For every fixed m, Σ c_j N_j^m converges; Leibniz therefore proves
v∈C∞_c and permits termwise differentiation and integration.
Using the cosine product identity and the nonnegative Fourier
transform of a² gives

    I_j=∫v h_j
       =1/2 Σ_l c_l[hat(a²)(N_l-N_j)+hat(a²)(N_l+N_j)]
       ≥ (c_j/2)∫a².                                  (7.2)

All terms are real and nonnegative, so no unspecified cancellation
is involved. Define the rank-one operator

    (K u)(x)=v(x)∫v(y)u(y)dy.
Its kernel v(x)v(y) is real, symmetric, compactly supported and C∞;
it is positive on real L2, and is a smoothing operator of every
finite order. Yet

    ∫h_j K h_j=I_j²≥(∫a²)² exp(-2j²)/4.                (7.3)

For any c>0 and finite s>1,
exp(-2j²)/exp(-c N_j^(1/s))→∞. Thus no
C exp(-c N_j^(1/s)) bound holds for this quadratic response.
The linear scalar response I_j fails the analogous bound as well.

The same example can be put in a two-dimensional protected coordinate
rectangle by taking tensor products with fixed Gevrey bumps in the
second variable. Translation puts it in any open annulus patch;
fixed rescaling changes constants but not the contradiction.
It retains compact support, a Gevrey carrier amplitude and
a real positive symmetric C∞ smoothing kernel.

This refutes “C∞ smoothing plus Gevrey carrier amplitudes gives
stretched-exponential decay”. It does NOT refute the physical
localized kernel estimate: §2 already explains additional actual
PDE structure at the unchanged spherical patch. It only prevents
using a classical smoothing remainder as a substitute for the
missing factorial source-kernel estimate after a moving graph.

## 8. Bounded result and next decision

The new frequency schedule removes the previous fixed-j algebraic
blowup at the level of (4.7). The complete first variation and Taylor
tail at the fixed body really allow logarithmic frequencies, with
the powers and polynomial factors in (4.5)–(4.7).
That is a useful positive check, but it does not settle the question
asked: the actual Gevrey scale for the total physical compensator,
moving conormal chart, signed functional family and its complete
second-order response remains unpaid.

The first missing estimate is (M1), with its full observation-kernel
counterpart; the first exact obstructing calculation is (5.1)–(5.2),
which explains why the fixed-sphere proof does not give it. The
smoothing diagnostic prevents a shortcut, but is no physical
impossibility theorem. No complete author signed-response theorem
has been obtained, and the candidate is stopped at this boundary.

Route worth continuing: uncertain. A future separately assigned
attempt would have to solve the actual uniform weighted Dirichlet
boundary recursion and its nonhomogeneous DtN version before using
the exponent interval (4.9). Merely inserting “Gevrey” into the old
symbol ledger or declaring a smaller width would repeat the old
unsupported step. No successor, gate or iteration is launched here.
