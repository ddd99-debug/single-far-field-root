# R41 — Actual inward housing migration and the unpaid physical source handoff

execution_backend: PHAROS. Worker stage11r2b, continuation R41.
AUTHOR_RESEARCH / UNVERIFIED. No native fact submission is authorized.
This packet is a finite geometric probe and a failed full-bridge account.
It does not assert H, a source-compensated migration, or an exact pair.

## Fixed instance and the region being tested

Fix the original k>0, d in S² and the sole physical plane
p(x)=exp(ik d·x), with coefficient one. Every physical field is the
complete outgoing sound-soft solution for that plane. Its scattered
far field uses FF4: s(rω)=exp(ikr)F(ω)/(4πr)+O(r^-2).

Use the LITERAL INITIAL state D_0=D_(h_*,τ=0) of accepted fact
affc6ad13adab66d. Its already chosen n, all n² existing channels, one
three-mode cavity, six actual tuning parameters, rounding and positive
h_* are frozen. Neither accepted updated state is silently substituted.
The unmodified accepted root at τ=0 is denoted u_*.

In the accepted coordinates, e3=d, let R=32/k, a=8/k,
ε_B be the accepted complete inward continuation width of U_B,
δ=min(ε_B/4,1/(2k)), b=a-δ, and

 S(x)=sqrt((sqrt(x1²+x2²)-R)²+x3²),
 B={S<a}, C={S<b}, Γ=∂C.

Thus S is distance to the core circle {(R cosφ,R sinφ,0)} and is
globally 1-Lipschitz. The accepted continuation W equals U_B on G_B
and is defined in the complete inward collar of width ε_B. The proof
of be009316fe50f7a8 establishes this collar before restricting it to
G_C. We use that proved collar, without claiming deeper continuation.

Retain the SAME certified closed nonzero ball of the geometric screen:

 V=closed Ball(x_V,r_V), x_V∈Γ, r_V>0, |W|≥m_V>0 on V.

It is not reselected or thinned in this packet. The supplied diagnostic
specifies such a ball existentially; it supplies no numerical center,
radius or lower bound. The construction below is valid for every such
fixed ball and uses its original r_V. If a future consumer names a more
general region instead of a ball, its geometry must be checked anew.
At the initial state, the exposed wall piece giving the screen has its
fluid side in the component containing G_C and infinity. The diagnostic
is AUTHOR only; P1 rebuilds the exclusion argument at its exact scope.

Keep the MASTER observations unchanged:

 X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
 Yplus=H²({46/k<|x|<54/k};C) ⊕ H²(S²;C),

with squared-sum norms and the complete complex FF4 term. All physical
maps in the actual probe are supported inside |x|<40/k, hence inside
the required 44/k ball. The full weak-form sphere is 45/k.

## The actual path that is constructed

The positive lower bound on V forces r_V<δ. Define

 z_f=(δ+r_V)/2,       b_z=b-z,       C_z={S<b_z},
                         0≤z≤z_f.                         (S1)

Let χ be the explicitly specified smooth radial cutoff in P2. It is
zero for S≤11/(2k), one on 7/k≤S≤b+δ/4, and zero for S≥b+δ/2.
Its positive derivative is at most k; its negative derivative is paid
by the fixed δ-dependent cutoff bounds. In toroidal coordinates

 Y_s(θ,φ)=((R+s cosθ)cosφ,(R+s cosθ)sinφ,s sinθ)

define

 Φ_z(Y_s(θ,φ))=Y_(s-zχ(s))(θ,φ),     D_z=Φ_z(D_0).       (S2)

Outside this coordinate band Φ_z is the identity. This transports the
ENTIRE actual domain, including every channel wall, mouth and rounded
lip. It is not a replacement domain obtained by applying the old field
to new geometry. Its actual original-plane field U_(D_z) is solved at
every z.

The whole proof below gives the following partial conclusion.

1. Each Φ_z is a global smooth diffeomorphism. Its smallest singular
   value is at least 1/2. It maps C onto C_z and fixes B. The cavity
   core is fixed; the existing channels and all their rounding are
   transported, with no channel added or removed. All legal CB
   connectedness and topology conditions are preserved.

2. There are positive explicit finite bounds for channel thickness,
   complete reach, wall separation, every fixed C^j map/inverse/velocity
   cost, and a finite sequence of complete normal regraphs. They are
   given in P2–P4 and the ledger. In particular,

   dist(closure D_z,∂B)≥δ+z,
   dist(closure D_zf,V)≥z_f-r_V=(δ-r_V)/2>0.              (S3)

   The second inequality removes the entire complete wall from V. It
   is stronger than moving the old marked point or exposed chart.

3. The common outer fluid G_(C_z) is connected, lies in G_(D_z), and
   remains inside the SAME paid continuation of W, since

                  δ+z≤δ+z_f<2δ≤ε_B/2.                  (S4)

   It connects every exposed housing patch to infinity. No continuation
   through the deep cavity/channel fluid is asserted or needed for
   this common branch. Escape is not inferred from losing W.

4. The complete weak inverse and all actual fields/conormals have
   finite fixed-order bounds on this explicit compact physical path.
   P4 gives an exact full-operator quantity M_mig and a terminating
   finite-mesh recipe to bound it; it is not a 3-by-3 substitute.
   If e_0=||U_B-U_(D_0)||_X, then

   max_z ||U_B-U_(D_z)||_X
       ≤e_0+C_obs ||L_p|| B_1 M_mig² z_f.               (S5)

   Here L_p is the actual original-plane outer load, B_1 bounds the
   derivative of the full pulled-back form, and C_obs is the fixed
   complete exterior observation bound. All are defined in P4.
   The analogous Yplus bound is paid separately with its own C_obs.
   This is a priced finite forward bound, not a favorable amplification
   factor relative to e_0. It supplies no net reduction.

5. Actual q_z, surface area, transported supports and the unchanged
   original q_B are accounted for. The transported old chart need not
   remain an inverse chart for the NEW q_z. No preserved phase zero or
   source-compensated root equation is claimed for (S2).

## The source-tracking test and the exact failure to close

For the moving housing put V_z^bg=U_(C_z), g_z=W|∂C_z and let P_z
be its complete outgoing Poisson operator. Exactly

 W=V_z^bg+P_z g_z.                                      (S6)

P5 proves uniform ordinary housing-kernel bounds, independent target
phases and positive continuous three-column radiation Gram on the
whole interval (S1). These use only the known W and actual housings.
They do not constitute a normalized thin-channel transfer theorem.

P6 gives the necessary changing physical rows, cavity-entry directions,
route lengths, positive radii, rounding and six-root equation for a
source-compensated alternative. It also writes its exact endpoint
target law and a concrete finite correction test. This alternative
would be a DIFFERENT path from (S2); no properties of one are silently
assigned to the other.

For the frozen accepted h_*, the missing comparison is the uniform
physical defect and controller margin on the needed interval:

 E_mig(h_*;[0,z_f]) + source remainder
       ≤ the original-e_0 recovery and next-input tolerances,       (S7)

simultaneously with positive moving-entry/route/root and q-chart
margins. P7 spells out the normalized defect and tolerances. The
accepted bound at z=0, or even the entire accepted fixed-housing
strength box, does not imply (S7). A compact geometric parameter
interval alone does not imply a normalized transfer estimate.
No derivative of a C0 model error is taken.

The actual source reserve has NOT been shown smaller than the
required displacement. It has also NOT been shown to contain it.
The geometry and continuation comparisons pass. The specific full
bridge fails to be certified at the source/recovery/handoff comparison,
not at an alleged geometric prohibition or a t_h^-2 necessity bound.

A new jointly selected n,h before any H qualification could be tested
against the enlarged estimates, but it would be a new initial
qualification. This packet neither reduces the literal accepted h_*
nor substitutes that proposed initial choice for the frozen state.
There is no moving-B alternative here: fixed-B inward geometry has
not failed. No native fact, full H or exact pair is asserted.
