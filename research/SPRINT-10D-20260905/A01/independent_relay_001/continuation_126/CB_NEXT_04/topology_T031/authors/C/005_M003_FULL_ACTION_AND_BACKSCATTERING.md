# 005. M003 independently reconstructed and evaluated on actual sources

## Status and exact object

AUTHOR C contribution, not a final review. M003_ACTUAL_INNER_SOURCE_WORK.md was read FULL. This file independently verifies its stated action and derives an explicit ACTUAL response identification and a physical symmetry countertest. It does not establish a critical point or an original-p pair.

Fix k,d,p as in J031. Work in the strict nesting subclass: smooth nonempty bounded materials satisfy closure(D1) subset D2, and each D_j, ENTIRE Gamma_j, and own exterior G_j are connected. Choose a fixed sphere Sigma=partial B_R enclosing both materials with a positive margin. Let Omega=D2 minus closure(D1). Normals nu_j point from D_j into its own fluid. Thus the shell outward normal is -nu1 at its inner wall and +nu2 at its outer wall.

The shell is connected. Indeed the connected compact inner wall has a connected exterior tubular collar contained in D2. Every point of Omega can be connected inside connected D2 to a point of D1; before its first contact with closure(D1), this path stays in Omega and reaches that collar. Every component therefore meets the same connected collar. This proof uses the entire inner wall and positive separation, with no ball-like or genus assumption.

All physical U_j=p+s_j are used only on their own G_j. The shell field v is an independent mathematical variable in H^1_0(Omega;C); it is not initially a physical extension of U2 through D2. At field stationarity it is smooth up to both disjoint smooth walls by ordinary elliptic regularity.

## Full outer operator and bilinear symmetry

Let Lambda_out:H^{1/2}(Sigma)->H^{-1/2}(Sigma) be the COMPLETE outgoing exterior DtN. No angular modes are removed. If P f and P g are its outgoing solutions, Green's second identity on the exterior annulus gives

    integral_Sigma [f Lambda_out g-g Lambda_out f]=0.

The remote term vanishes for TWO outgoing fields: their leading ik products cancel, with the full outgoing expansions controlling the remainder. Hence Lambda_out is symmetric for the complex BILINEAR pairing, not Hermitian. Its Hermitian quadratic imaginary part is instead

    Im integral_Sigma conjugate(f)Lambda_out f
       =k/(16pi^2)||f_(P f)||^2 >0 for f nonzero.

Define g=(partial_r-Lambda_out)p. This is the full nonzero fixed-p forcing. It cannot be replaced by zero or a projected forcing. A solution on B_R minus D with zero whole inner trace and partial_r u-Lambda_out u=g extends exactly as p plus an outgoing field: extend u-p outside Sigma by the outgoing map and use both value and normal matching.

## Field variation and all signs

For complex bilinear products set

    E_D(u)=1/2 integral_(B_R minus closure(D))
                  (grad u.grad u-k^2 u^2)
            -1/2 integral_Sigma u Lambda_out u-integral_Sigma g u.

Allow arbitrary complex variations with zero trace on Gamma. Bilinear symmetry gives

    delta E_D(u)[z]=-integral L u z
          +integral_Sigma z(partial_r u-Lambda_out u-g).

Thus the critical field is precisely the ACTUAL fixed-p U_D; outgoing exterior Dirichlet uniqueness is used, not a first-kind single-layer inverse. Interior Dirichlet resonances of D are not excluded.

Let E_shell(v)=1/2 integral_Omega(grad v.grad v-k^2 v^2). Its field stationarity is L v=0 with zero trace on BOTH walls. This retains the WHOLE complexified Dirichlet eigenspace at k^2. At nonresonance the only stationary shell field is v=0; it must not be eliminated and replaced by a selected nonzero mode. A nonzero target requires actual shell resonance and full Cauchy compatibility, not merely membership in a guessed eigenmode.

Define J=E_shell(v)+E_D2(U2)-E_D1(U1). For real independent normal velocities h1,h2, the field-stationary shape derivative is

    delta J=1/2 integral_Gamma1 (b^2-q1^2)h1
             +1/2 integral_Gamma2 (q2^2-a^2)h2,       (005.1)

where b=partial_nu1 v, a=partial_nu2 v and qj=partial_nuj Uj are actual sources. To check the signs, the stationary Dirichlet energy has shape derivative -1/2 integral_boundary (partial_n v)^2(V.n). This yields +b^2 h1/2 at the inner shell wall, -a^2 h2/2 at the outer shell wall, and +q_j^2 h_j/2 for a true exterior because its inner outward normal is -nu_j. The negative E_D1 supplies the required -q1^2 term. Every square is bilinear; replacing it by |q|^2 changes the stationarity system.

## Genuine stationarity recovers the complete physical Cauchy data

Both complex components of delta J must vanish for every smooth REAL h1,h2. Independent collar-supported velocities preserve strict nesting for sufficiently small parameters, so (005.1) gives pointwise

    b^2=q1^2 on Gamma1,   a^2=q2^2 on Gamma2.

Actual q1 is nonzero on some open patch (in fact it is not identically zero on any open patch). On a smaller connected patch its ratio with b is continuously one of +1,-1, hence a fixed sign epsilon. The fields v and epsilon U1 have equal zero trace and equal signed normal on that inner patch, viewed from their SAME true shell side. Extend their difference by zero locally across the smooth wall; its zero value and normal remove the surface distribution. Elliptic regularity and local continuation give v=epsilon U1 on a shell open set and then throughout connected Omega.

The outer zero trace of v now gives U1=0 on the ENTIRE Gamma2. Its restriction to G2 has exactly the fixed p plus an outgoing scattered field, so exterior uniqueness gives U1=U2 on G2. All outgoing modes match. Their mathematical layers then satisfy the two complete internal-p identities from 001. No density was prescribed and no physical U2 was evaluated in its solid.

The nonzero patch suffices; no division across q1 zeros or sign selection at each zero is needed. Neither simple shell spectrum nor interior nonresonance is assumed. Once the inner squared equality and shell field equation hold, the outer squared equality follows from the recovered common field (with the same global sign epsilon). Conversely any lawful matched nested pair supplies v=U1 (or -U1), field stationarity and both squared equalities.

## A new explicit evaluation of the actual-response term

Use the fixed normalization s_D(r theta)=exp(ikr) f_D(theta)/(4pi r)+O(r^-2). Green representation gives

    f_D(theta)=-integral_Gamma exp(-ik theta.x)q_D(x)dS.

At the actual field critical point, testing the field equation with U_D yields

    E_D(U_D)=-1/2 integral_Sigma g U_D.

Let E_empty denote the same expression with no material and field p. Then

    E_D(U_D)-E_empty=-1/2 integral_Sigma g s_D.

Bilinear symmetry of Lambda_out and the outgoing identity partial_r s_D=Lambda_out s_D on Sigma give

    integral_Sigma g s_D
       =integral_Sigma (s_D partial_r p-p partial_r s_D).

Green's identity for p,s_D on the TRUE annulus B_R minus closure(D) transfers this to

    integral_Gamma(s_D partial_nu p-p partial_nu s_D)
       =-integral_Gamma p q_D=f_D(-d),               (005.2)

since s_D=-p and partial_nu s_D=q_D-partial_nu p on the whole wall. Thus

    E_D(U_D)=E_empty-1/2 f_D(-d).                   (005.3)

At shell field stationarity E_shell(v)=0, even when v is a nonzero complex eigenfield. Consequently the corrected action has exact actual value

    J=1/2 [f_D1(-d)-f_D2(-d)].                     (005.4)

It is the difference of BACKSCATTERING amplitudes, not the forward optical-theorem datum and not an exterior norm. This evaluation retains all full source modes; it is a scalar projection of the complete physical response, not a finite-mode field ansatz.

## Where existence genuinely enters

Equations (005.1)-(005.4) are necessary identities at a putative stationary point and an exact identification of its physical meaning. They do not supply such a point. At fixed nonresonant Omega, v=0 is the sole shell field critical point and cannot satisfy b^2=q1^2. At resonance, the complete eigenspace survives, and the shape gradient still demands the full actual Cauchy data of U1. One cannot first solve away the shell by a nonresonant inverse and retain the missing nonzero v.

The field-stationary shell energy vanishes only ON the resonant set. Differentiating it as the identically zero reduced function while varying geometry off that set would discard the b^2,a^2 work. Real normal variations are taken in the full function/geometry bundle, with arbitrary transported field variations; they need not preserve the spectrum at intermediate parameters.

Existence would therefore require an actual critical-point/zero method for this complex shape system, preserving the complete eigenspace and paying strong regularity, normal-source response, nonlinear errors, reach, separation and topology. A scalar zero of (005.4) or a formal stationary signature supplies none of these estimates. Exact response symmetries and minimization failures are tested in 006.

## Scope and reproduction

All derivations are analytic and source-specific. Inputs used: M003, the exact task, 001, and standard Green/trace identities proved in the displayed calculations. No C033/C084/C088/C097 theorem is carried. The discussion does not apply to arbitrary nonnested CB, where hidden fluid remains part of J031; it proves no equivalence reduction to nesting. In this strict nesting subclass the common fluid is G2, so there is no bounded hidden common-fluid component to delete.

No new physical geometry or response range was obtained. Correctness is an author proof awaiting any root-selected review; targeted novelty of the backscatter evaluation is unassessed beyond the read comparisons. The single first open arrow is existence or incompatibility of a NONZERO full complex stationary point with the stated actual source equations and lawful geometry. Reproduce from bilinear Green's identity and the exact normal signs; no computation or service verdict is claimed.
