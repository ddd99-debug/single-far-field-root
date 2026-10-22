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
