# The selected nonlocal path: exact middle-crossing source cut current

AUTHOR_RESEARCH. This tests the finite middle of017, not another far
norm estimate. It identifies a concrete extra source term required by
the fixed original-source formula. It does not claim a global solution
of the resulting continuation problem.

## 1. Actual parameter and principal reference

Use a regular B chart on the fixed-t curve017, so x(B) is the selected
algebraic branch and Y(B) is fully specified. For each REAL source v,

    q_v(B)=(x(B)-v1)^2+(alpha-v2+iBt2)^2
                            +(beta-v3+iBt3)^2,
    q'_v(B)=2(x-v1)x'-2B
                     +2i[(alpha-v2)t2+(beta-v3)t3].    (M1)

Define S_pr,sigma(B) by the original q_D^sigma integral using the
principal square root at each target separately. Where the cut meets
the source wall, use its locally integrable representative; do not
call that choice a holomorphic continuation. Immediately beyond the
proved support crossing the source chart has a uniformly nonzero
eta derivative of Im q, and the new incidences have source rank two.
The estimates below are valid there, with the full source partition
retained. Other source patches have a uniform gap in that small region.

## 2. The exact kernel jump and its source current

On the negative q axis, put q=-s^2, s>0. The upper and lower roots
are +is and -is. The upper-minus-lower jump is

    Phi_sigma(-s^2+i0)-Phi_sigma(-s^2-i0)
       =-i cosh(kappa s)/(2pi s),                     (M2)

for BOTH sigma signs. This is the C-type jump, not the entire J-type
difference. Distributionally in the q plane,

    partial_bar_q Phi_sigma,pr(q)
       =[cosh(kappa sqrt(-Re q))/(4pi sqrt(-Re q))]
             1_(Re q<0) delta(Im q).                 (M3)

The factor i/2 multiplying the jump is from
partial_bar_q=(partial_Re q+i partial_Im q)/2. There is no additional
point mass at q=0: the small-circle boundary integral is O(sqrt(radius))
and tends to0. Thus the locally integrable branch singularity is fully
accounted for by its cut jump.

Pullback by the holomorphic q_v(B) and integration over the real source
wall yield the EXACT reference-layer defect

    partial_bar_B S_pr,sigma(B)
      = int_GammaD W(q_v(B)) q_D^sigma(v)
                      overline(q'_v(B)) delta(Im q_v(B)) dS(v), (M4)

    W(q)=1_(Re q<0) cosh(kappa sqrt(-Re q))
                                      /(4pi sqrt(-Re q)).

Near the actual first crossing this has the ordinary coarea form

    int_(GammaD intersect {Im q=0,Re q<0})
       [cosh(kappa sqrt(-Re q))/(4pi sqrt(-Re q))]
       q_D^sigma overline(q'_v)
                 /|grad_GammaD Im q| d ell.          (M5)

All source cutoffs and Jacobians are included. The cut endpoints are
the actual rank-two incidences, and the inverse square root in(M5)
is integrable at them. The moving-zero estimates justify the preceding
distributional integration. At later critical source points one cannot
divide by a zero source gradient or declare an arbitrary delta pullback
well defined. Any later version of(M4) would require a specified JOINT
(B,v) regularization, proof of local integrability, existence and
independence of its weak limit, and estimates for all endpoint currents.
None of those claims at a later critical configuration is proved here.
In particular this text does not assert that a regularized limit exists
or obeys the displayed chain rule there. An explicit coarea formula at
those points is also not paid. The ordinary pullback and(M5) are asserted
only on the present regular source patch; no regularity of the later
geometry is assumed.

## 3. The actual holomorphic field requires an additional source term

Let U_act^sigma denote the actual holomorphic branch wherever it has
already been paid (currently the initial interval and full endpoint
germ). Relative to the principal reference U_pr=p_sigma-S_pr,sigma,
put R_pr=U_act-U_pr. Then

    partial_bar_B R_pr=partial_bar_B S_pr,sigma,       (M6)

with the right side(M4), not zero. On the paid Q interval U_act=0,
so its actual normalization is R_pr=S_pr,sigma-p_sigma there.
This equality is NOT extended to unproved parts of the path by decree.

The per-target principal reference resets roots when they cross the
cut. It is different from014's pointwise transported root allocation.
At the basepoint of014's closed loop R_pr=0 again; relative to the
TRANSPORTED allocation the final correction is -C_E q_D. Confusing
these two references would incorrectly erase that nonzero contact
period. Equations(M2)-(M6) describe the cut-reset terms explicitly.

The two phases retain different actual densities q_D^+ and q_D^-.
Although(M2)'s scalar jump is the same, they do not cancel in(M4).
One cannot conjugate the field at the same complex target: q'_v and
the target remain fixed in this formula. The legitimate full sharp
continues from its own initial germ as throughout the task.

## 4. Why this does not yet cross the whole middle cloud

Solving(M6) alone does NOT construct the actual continuation. Solutions
differ by a holomorphic function of B, and the original coefficient-one
plane is invisible to partial_bar_B. The full ambient Helmholtz germ,
its two traces and the already known actual normalization must fix this
freedom; a scalar correction chosen to make U=0 on the curve cannot
be substituted for them. In particular R_pr=S_pr-p everywhere would
merely prescribe the desired zero, with no supplied full source chain.

Likewise repeated source integration by parts from011 cannot simply
be reused across these cuts without(M2)'s seam contributions. That
argument originally had a single holomorphic kernel branch throughout
the source chart; the rank-two middle incidences do not have that
property. Omitting the moving cut creates precisely the false zero
defect that014 already disproves for its local loop.

The concrete first missing arrow on017 is therefore a full ambient
source-field continuation through this finite cut-current region,
with its holomorphic normalization and both traces paid, yielding
either the physical far germ or018's eventually fixed compact system.
The exact original-source current is now explicit; its nonlocal
normalization is still unproved. No new incoming constraint or original
competitor exclusion follows from(M6) alone.
