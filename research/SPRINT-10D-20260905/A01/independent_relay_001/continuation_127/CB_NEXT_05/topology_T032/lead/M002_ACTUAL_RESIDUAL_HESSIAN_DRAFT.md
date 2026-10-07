# M002 — actual residual adjoint and real-wall Hessian: new attempted input

AUTHOR_RESEARCH DRAFT. No stationary point, nonzero residual, inverse or local minimum is assumed attained. The purpose is to test a substantive alternative after M001's interface gives no gain. It concerns the SAME two actual original-p responses, and applies separately on each actual own exterior; no opponent-solid evaluation. It is not yet a carrying theorem. All signs and the full source derivative must be independently checked.

## Actual forcing rather than arbitrary adjoint load

Use f_j in the e^(ikr)/(4pi r) convention, F=f_A-f_B in full L2(S2), and E=||F||^2/2. For each j let U_j^(-theta) be its own actual field for incident e^(-ik theta.x). Reciprocity and the full outgoing Green identity give the source derivative

    dot f_j(theta)=-integral_Gammaj h_j q_j q_j^(-theta) dS.    (1)

The incident amplitudes here are auxiliary TEST fields in a representation, not new physical illumination controls. Define the ONE actual residual-generated entire Herglotz test incident

    H_F(x)=integral_S2 conjugate(F(theta)) e^(-ik theta.x) dtheta,

and its actual sound-soft response V_j on G_j with a_j=partial_nu V_j. All angles are integrated. Then for real h_j, with sigma_A=+1,sigma_B=-1,

    dot E=-sum_j sigma_j Re integral_Gammaj h_j q_j a_j dS.    (2)

F determines H_F; a_j is NOT a selectable multiplier. A full real stationary geometry would require Re(q_j a_j)=0 at every wall point. On a nonzero q_j patch this can be written a_j=i phi_j conjugate(q_j), phi_j real. No division is made at q_j=0. The first-source condition is a whole-function phase relation, not a complete matching conclusion.

## Complete second variation at such a hypothetical stationary geometry

For a pure normal smooth graph path on ONE material, actual normal-source transport at the base wall gives

    q_j'=-Lambda_j(h q_j)-kappa_j h q_j,                      (3)

where Lambda_j is the complete outgoing exterior DtN in material-outward convention. The analogous derivative of a_j at FIXED H_F is
-Lambda_j(h a_j)-kappa_j h a_j. The additional actual change of H_F, since F changes, MUST be retained; it supplies the full nonnegative ||dot f_j||^2 term in the Hessian. Normal/area/graph acceleration terms proportional to Re(q_j a_j) disappear only at this actual full stationary point, not on a trial neighborhood.

Thus the candidate exact stationary Hessian is

    E''[h,h]=||dot f_j[h]||^2
       +2 sigma_j Re integral_Gammaj h a_j Lambda_j(h q_j)dS. (4)

Bilinear symmetry of Lambda_j was used only to combine the two terms. Its Hermitian imaginary part is not deleted. Equations(1)-(4) need full forward smooth dependence on a fixed truncated exterior with complete outgoing DtN; no uniform changing-geometry bound is inferred.

## A nonautomatic high-order test, with its limits exposed

Write q_j=u+i v, and Lambda_j=L_j+i K_j with REAL bilinearly symmetric parts. On a nonzero patch, substituting a=i phi conjugate(q) gives the real-part contribution

    Re integral h a L(hq)
       = integral phi h [v L(u h)-u L(v h)].

For real h this is exactly one half the quadratic form of

    [phi v,[L,u]]-[phi u,[L,v]],                            (5)

with real multiplication operators and commutator [X,Y]=XY-YX. No identification of an unknown Banach-dual extractor with a smooth multiplier occurs: a is the actual residual-generated response.

If the physical smooth exterior DtN is used as its full pseudodifferential operator with material-outward principal symbol -|xi|_metric, (5) is order -1. Its leading symbol is

    (1/2)|q|^2 |xi|^-1
       grad phi . (Id-hatxi tensor hatxi) grad arg(q).       (6)

Here gradients and unit xi use the actual boundary metric and phase is local on the nonzero patch. The sign follows from b grad a-a grad b=-|q|^2 grad arg(q) and the Hessian of -|xi|. Recheck the factors before any theorem is adopted. The full contribution in(4) doubles(6) and multiplies sigma_j.

A proposed local-minimum necessary condition would therefore be

    sigma_j grad phi . (Id-hatxi tensor hatxi) grad arg(q)>=0
    for every nonzero cotangent direction.                 (7)

On a two-dimensional wall and where grad arg(q)!=0, this requires grad phi to be parallel to grad arg(q), with the corresponding sigma sign. At a true matched pair F=0, a=phi=0 and this is automatic. It is NOT a CB uniqueness obstruction.

Crucial unfinished validation: prove the real/imaginary DtN decomposition, smoothing of K and of the full radiation term, and the localized REAL oscillatory test with all lower symbols and surface factors. A real oscillation carries both opposite frequencies; an unsupported complex single-frequency sign test is not allowed. Formula(5) was chosen to retain their cancellation correctly. A failure of any one of these arrows must be recorded rather than called a source-specific counterexample.

Even if(7) closes, no actual geometry with F!=0 and violated condition is identified yet; no useful finite nonlinear correction or new state/range follows automatically. This may only be an application of old double-commutator/Hessian methods. Targeted prior comparison with the actual T022 commutator originals is required before novelty. It is an actual proposed estimate on the complete residual-generated field, not an arbitrary free test forcing.

Next bounded deduction: determine whether this source-specific Hessian condition has any substantive realization/rigidity consequence, or whether it stops at another conditional local optimization criterion. Do not promote it or invoke reviewers merely because the algebra works.

