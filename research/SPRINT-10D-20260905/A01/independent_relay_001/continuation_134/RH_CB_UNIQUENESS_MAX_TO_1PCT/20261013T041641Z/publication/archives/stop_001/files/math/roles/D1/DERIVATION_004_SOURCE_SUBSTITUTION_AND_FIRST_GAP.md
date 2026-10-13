# D1: substitute the complete source into the phase-cut flux

AUTHOR_RESEARCH on J-U001. FRESH_NOT_SUBMITTED; NOT_FORMALIZED.
This executes the next deduction in DERIVATION_003. It does not use free q, change the plane, or discard wall/cut terms.

## 1. The exact mixed flux and the connected full source

In the own fluid of one actual obstacle put W=conj(p)U and

    C=conj(p)grad U-U grad(conj(p))
      =grad W+2ik d W.                                  (17)

Then div C=0 in the own fluid. Its zero-extension distribution has div C=b delta_Gamma, where b=conj(p)q; the statement refers to the flux obtained from the plane-normalized zero extension, not an extension of the physical field through material.

Let Sigma be any compact oriented smooth cut piece in the own fluid at positive distance from the source wall. Use U=p-S_Gamma q, with the complete actual q. Direct substitution yields

    integral_Sigma C.n
      =2ik integral_Sigma d.n
        -integral_Gamma q(y) K_Sigma(y) dS_y,             (18)

    K_Sigma(y)=integral_Sigma
        [conj(p(x)) partial_nx Phi(x,y)
            -Phi(x,y) partial_nx conj(p(x))] dS_x,
    Phi(x,y)=exp(ik|x-y|)/(4pi|x-y|).

Positive separation makes differentiation and Fubini legitimate. Cut pieces approaching a wall can be handled only with their matching truncation caps retained; no singular-limit interchange is used here. Formula (18) is the entire original source in the cut term of (12), not a far-field or mode approximation.

For a closed oriented smooth surface Sigma=boundary(T), disjoint from Gamma, Green's formula for Phi and conj(p) gives

    K_boundary(T)(y)=-conj(p(y)) 1_T(y),   y not on boundary(T).

The incident area integral is zero by the divergence theorem. Therefore

    integral_boundary(T) C.n
       =integral_{Gamma intersect T} conj(p)q.           (19)

If boundary(T) lies in the own fluid and the whole Gamma is connected, Gamma is entirely inside or entirely outside T. This follows because its intersections with T and with the exterior of cl(T) are disjoint relatively open sets whose union is Gamma. Consequently the source flux in (19) is respectively

    -F(d)   or   0,                                     (20)

in FF4. Whole-wall connectedness is used here exactly, rather than silently substituted for simple connectivity of the fluid minus field zeros. For a finite oriented sum of such surfaces the flux is the corresponding integer multiple of -F(d).

This is a usable full-source restriction on CLOSED mixed-flux surfaces. It is not a restriction on the phase circulation around zeros: the cuts in (12) have boundaries on field zeros, original walls, or retained excision pieces. To replace their fluxes by (20), one would need actual completing two-chains with the claimed boundaries, and would have to include their mixed fluxes. Connectivity of the material or of Gamma does not supply those chains in the zero-set complement.

The distinction is visible without an abstract topology theorem. Around a regular interior zero curve, a transverse small loop has nonzero phase period, while U and C are smooth across the curve. The divergence theorem applies to C through the zero curve, but cannot be applied to beta=Im(dU/U) there. Thus closing a C-flux surface through the zero set does not close a phase homotopy through a zero-free region. Equating these two operations is the unsupported step.

## 2. Phase-weighting the full source value equation

One could next hope that the source value equation V_Gamma q=p makes the phase-weighted wall term in (12) sign-definite. The following exact calculation tests this hope without relaxing the equation.

For any bounded measurable real weight f on the complete wall, put

    I_f=Im integral_Gamma f(x) conj(q(x)) V_Gamma q(x) dS_x.

For the actual q this equals Im integral f conj(q)p. Write Phi=R+iI, with R=cos(k|x-y|)/(4pi|x-y|), I=sin(k|x-y|)/(4pi|x-y|), and write z=conj(q(x))q(y). Symmetrizing the absolutely integrable weakly singular double integral gives

    I_f=(1/2) double_integral_Gamma
           [(f(x)-f(y)) R(x,y) Im z
             +(f(x)+f(y)) I(x,y) Re z] dS_x dS_y.        (21)

Proof: before symmetrizing its integrand is f(x)[R Im z+I Re z]. Swapping x,y changes Im z to -Im z and leaves Re z, R, I unchanged. Averaging proves (21).

For f=1 the difference term disappears and (21) is the positive radiation form (15). For a chosen phase branch f=phi_q, wherever q=A exp(i phi_q), the first integrand becomes

    -(phi_q(x)-phi_q(y)) R(x,y) A(x)A(y)
                    sin(phi_q(x)-phi_q(y)).

Neither R nor the factor t sin t has one sign for the unrestricted distances and phase differences allowed by CB. The second term also has the nonconstant weight phi_q(x)+phi_q(y); positivity of the unweighted radiation operator does not imply positivity of this weighted expression. On branch cuts or q zeros one must use the actually chosen bounded branch or a truncated weight, not assume a global wall phase. Formula (21) itself is valid for either such bounded weight without any lift hypothesis.

A constant shift f->f+c changes I_f by c times the full radiation form. The corresponding branch change in (12) is balanced by its cut/Green terms. Consequently a sign claimed from the wall phase term alone is not even invariant under the allowed phase-branch choices.

The second actual Cauchy equation is still required:

    (1/2+K'_Gamma)q=ik(d.nu)p.

Taking its weighted pairing with conj(q) gives exactly

    Im integral f conj(q)(1/2+K')q
       =k Re integral f(d.nu)conj(q)p.                  (22)

The half-identity contributes no imaginary part. The factor d.nu changes sign on any complete smooth closed boundary (a nonzero constant d has extrema of d.x on the enclosed compact region with opposite supporting normals). No positive bound follows from (22) as written. This does not refute a more subtle consequence of the two simultaneous Cauchy equations. It records the actual result of this specific attempted weighting, with both equations retained.

## 3. What has been rejected and what has not

Rejected as deductions:

- Replacing an open vortex cut by a closed enclosing surface without constructing the completing fluid chains and counting their flux.
- Retaining the complete source term from the plane-weighted identity while replacing its bulk term by the positive bulk term obtained with a different test.
- Using the positive unweighted radiation form as if it remained positive under a multivalued phase weight.
- Taking whole-boundary connectivity to remove zeros from the own-fluid spanning surfaces.

These are failures of specified implications, not evidence that CB uniqueness is false. The exact source equations may have further nonlocal consequences not captured by this test.

## First open arrow and concrete source-dependent continuation

First open arrow: derive from the simultaneous complete Cauchy equations and the two actual zero walls a restriction excluding the source overshoot (14), or controlling the open mixed-flux cut terms in (12) with the sign and magnitude needed to contradict the positive phase energy. Whole-source fluxes (19)-(20) and weighted pairings (21)-(22) do not yet provide it.

A concrete continuation is to retain the kernel K_Sigma from (18) for an actual discrepancy cut and combine its complete boundary pairing with BOTH value and normal source relations. Any cancellation must be checked on that same cut and its actual completing chains, not on an arbitrarily selected test surface. A new sign/coercivity estimate for this constrained pairing, or a proof of the needed completing-chain geometry with controlled flux, would be new input. No such estimate or chain construction has been proved in this role.

## Reproducibility, limitations, and status

All displayed relations are exact integral identities obtained by substituting the full single-layer source and applying Green's formula or kernel symmetry. There is no numerical computation, tail deletion, spectral restriction, field evaluation in an opponent's material, or nonphysical incident replacement. The closed-surface statement assumes the stated genuine fluid surface; the open-cut calculation retains its boundary limitations. It does not settle arbitrary singular zero sets, hidden fluid, or the global geometric coverage.

N/X/CB/SC OPEN. This is a method-boundary contribution, not a carrying uniqueness theorem. Terminal verdict: CHECKPOINT
