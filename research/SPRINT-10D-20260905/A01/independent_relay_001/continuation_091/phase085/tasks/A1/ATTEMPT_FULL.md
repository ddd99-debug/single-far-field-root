# Full actual-residual coupling: incoming cancellation and the sign barrier

AUTHOR_RESEARCH. No verifier or nonauthor review has been performed by A1. This is a complete directly derived diagnostic proposition and a fully recorded unsuccessful rigidity argument, not a proof of hypothesis (P) or of the original inverse problem. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE_WITH_SCOPED_DEPENDENCIES. All fields below are actual fields of the indicated complete obstacle.

## 1. Hypotheses, conventions, and selected statement

Fix the original k>0, d in S², and unit plane p(x)=exp(ik x·d). Let D1,D2 be admissible bounded smooth sound-soft obstacles with connected individual exteriors Gj. All components of each boundary Γj are retained. Let Uj=p+sj be their actual total fields, zero on every component of Γj, with outgoing sj and normalization

    sj(rω)=exp(ikr) fj(ω)/(4πr)+O(r^-2).

Let R=f1-f2, r0=||R||L²(S²), and assume r0>0 only where explicitly stated. Let I_R(x)=∫S² exp(-ikθ·x) conjugate(R(θ)) dθ, and let Zj be the unique actual total response to I_R on Gj, zero on the whole Γj, with outgoing scattered part zj=Zj-I_R and corresponding far field Aj. Write qj=∂νj Uj and ζj=∂νj Zj. Normal νj points from material to fluid.

The following exact diagnostic assertions hold.

1. Set α=8π² i/k. On the unbounded common exterior G∞, W=U1-U2=s1-s2 is outgoing with far field R. The field I_R-α conjugate(W), and hence each Zj-α conjugate(W), is outgoing there. On any bounded common fluid components only the local Helmholtz statement applies; no condition at infinity or continuation from G∞ is asserted there.
2. If r0>0, there is a direction ω with 0<|ω·d|<1 and R(ω)≠0 such that, for EACH j separately, Re(Uj(rω)Zj(rω)) takes strictly positive and strictly negative values at arbitrarily large r. The positive and negative sequences need not be the same for j=1 and j=2. No stationarity assumption is needed.
3. Actual mixed reciprocity gives Aj(-d)=∫ fj conjugate(R). Therefore

       Re[U1(-rd)Z1(-rd)-U2(-rd)Z2(-rd)]
          = r0²/(4πr)+O(r^-2)>0

   for all sufficiently large r when r0>0.
4. At a hypothetical simultaneous whole-wall stationary pair Re(qj ζj)=0, the quotient Hj=Zj/(i conjugate(Uj)) is smooth up to every local wall patch where qj≠0; its boundary value is real and its normal derivative is zero. Unlike the old projected-shell adjoint, it has no forced pole from a nonzero adjoint Dirichlet trace on a retained B wall. Nevertheless, its exact weight conjugate(Uj)² is not accretive after ANY constant complex rotation, even arbitrarily far out where Uj has no zeros. Consequently the usual positive weighted-energy argument is unavailable. This assertion does not prove that Hj has a singularity in the fluid, or that no different estimate can succeed.

Assertions 1–4 do NOT imply that (P) is true or false. In particular, assertion 2 is a physical hostile test against an intermediate one-sign principle, not a stationary pair or a counterexample to the original problem.

## 2. Dependencies and exact source scope

The required direct-scattering foundation is the whole-exterior well-posedness, smooth wall/angle regularity, far-field asymptotics with radial derivatives, and full reciprocal kernel reconstructed in C090 phase084 SUBMITTED_PROOF_REQ1 §§1–4. Its scope and normalization were read in full, together with §§5–8 and the actual resp1. No inverse conclusion or old correct verdict is a premise. Green uniqueness on a connected exterior and local zero-Cauchy continuation for Helmholtz are used in their elementary stated scopes below. The local analytic continuation proof is the constant-coefficient harmonic-lift argument already given in the C090 foundation.

The calculations below supply their own stationary-phase coefficient, reciprocal sign, trigonometric sign argument, quotient equation, and physical nonaccretivity proof. No external theorem is imported from a search snippet. Two attempted downloads of Colton's background survey failed with real transport errors; it is not a bearing source. SEARCH2_RAW and SEARCH3_RAW preserve actual native search results, which were not sufficiently applicable to replace these calculations.

C067/C068 are read for deduplication, not used as hidden assumptions. Their precise overlap and differences are in §8.

## 3. Exact incoming coefficient and cancellation

Fix ω and average the smooth function conjugate(R) over the latitude θ·ω=t:

    aω(t)=∫0^(2π) conjugate(R(tω+sqrt(1-t²)eφ)) dφ,

where eφ runs around the unit circle perpendicular to ω. The longitude average is smooth on the closed interval [-1,1]. This follows in smooth coordinates about either pole: odd transverse Taylor monomials integrate to zero and even monomials give smooth powers of 1-t²; the Taylor remainder gives the required finite derivatives. In particular aω(±1)=2π conjugate(R(±ω)). The spherical measure is dφ dt, so two integrations by parts give

    I_R(rω)
      = (2π i/(kr))[exp(-ikr) conjugate(R(ω))
                        -exp(ikr) conjugate(R(-ω))]+O(r^-2).

The same calculation after differentiating in r gives the corresponding differentiated expansion; the errors are uniform for smooth R on the sphere. Thus

    I_R(rω)
      = [exp(-ikr) α conjugate(R(ω))
                    -exp(ikr) α conjugate(R(-ω))]/(4πr)
          +O(r^-2).                                      (3.1)

On G∞ the conjugate of W has incoming expansion exp(-ikr) conjugate(R(ω))/(4πr)+O(r^-2), including radial derivatives. Hence I_R-α conjugate(W) satisfies Sommerfeld; its uncancelled leading part is outgoing. Adding zj proves assertion 1. This is an exact radiation classification from the differentiated remainder, not a finite angular truncation.

Both original walls lie in some common ball. Assertion 1 is used only in its actual domain outside that ball and in G∞ by the Helmholtz equation. No field U2 is evaluated in D2, no field U1 is evaluated in D1, and no equality is pushed through a solid. If cross-wall values are desired at an exposed patch of Γ1 lying in G2, then W=-U2 there and Z1-α conjugate(W)=α conjugate(U2). At an exposed Γ2 patch lying in G1, W=U1 and Z2-α conjugate(W)=-α conjugate(U1). These formulas cannot be assigned to hidden or crossing portions by notation alone.

The actual adjoint expansion is therefore

    Zj(rω)=[exp(ikr) Cj(ω)+exp(-ikr) B(ω)]/(4πr)
              +O(r^-2),
    B(ω)=α conjugate(R(ω)),
    Cj(ω)=Aj(ω)-α conjugate(R(-ω)).                       (3.2)

The incoming coefficient B is COMMON to the two actual responses and is fixed by R. Cj is the complete actual outgoing coefficient; it is not freely chosen. If R=0, then I_R=0 and complete outgoing uniqueness gives Z1=Z2=0; every subsequent nonzero/sign assertion is explicitly restricted to R≠0.

There is also an exact own-domain flux constraint, stronger than merely saying that the new adjoint is not outgoing. Green's first identity for Zj on its complete truncated exterior has zero imaginary inner-wall contribution, since Zj=0 on ALL Γj. Inserting (3.2) in the outer sphere flux gives

    0=lim Im ∫|x|=r conjugate(Zj) ∂rZj
      =k( ||Cj||²-||B||² )/(16π²).

The leading incoming/outgoing cross term is real: it is ik times a complex number minus its conjugate. Differentiated errors contribute o(1). Hence

    ||Aj-α conjugate(R(-·))||²=|α|² ||R||².              (3.3)

This balance retains both incoming and outgoing waves. It does NOT say that the positive outgoing flux vanishes. Stationarity supplies no replacement of the incoming norm by zero. This directly repairs the misleading transfer of the old purely outgoing adjoint flux calculation to the present Herglotz adjoint; it is standard conservation, not claimed as a new reachability theorem.

## 4. Full physical sign change, with no free angular model

If R≠0 then continuity supplies a nonempty open subset of S² on which R≠0. The equator {ω·d=0} and poles {ω=±d} have empty interior. Choose ω in that open subset with 0<|t|<1, t=ω·d. Since Uj(rω)=exp(ikrt)+O(r^-1), (3.2) yields

    4πr Re(Uj(rω)Zj(rω))=Tj(r)+O(r^-1),
    Tj(r)=Re[Cj(ω) exp(ik(t+1)r)
                       +B(ω) exp(ik(t-1)r)].            (4.1)

The two nonzero absolute frequencies k(1+t), k(1-t) are distinct because t≠0. Thus, as L→∞,

    (1/L)∫0^L Tj(r)dr → 0,
    (1/L)∫0^L Tj(r)²dr → mj=(|Cj(ω)|²+|B(ω)|²)/2>0.

These limits follow by integrating each nonconstant exponential explicitly; the only zero-frequency terms in the square are the indicated diagonal conjugate pairs. They do not require a rational frequency ratio or ergodic theory.

Let Mj=|Cj(ω)|+|B(ω)|>0 and δj=mj/(4Mj)>0. If eventually Tj≥-δj, then |Tj|≤Tj+2δj and Tj²≤Mj(Tj+2δj). Taking long averages gives mj≤2Mjδj=mj/2, impossible. If eventually Tj≤δj, apply the same argument to -Tj. Therefore there are arbitrarily large radii with Tj>δj and with Tj<-δj. For sufficiently large members of these sequences, the O(r^-1) error in (4.1) has magnitude below δj/2. This proves strict signs for the ACTUAL product, assertion 2.

All sufficiently large radii lie in both own exteriors, irrespective of wall crossings, hidden bounded common components, or disconnected material. The argument uses the whole far-field difference only; R is not replaced by finitely many coefficients. It also handles Aj=0 and zeros of qj without modification. The exceptional equator matters: if t=0 the two absolute frequencies coincide and cancellation can occur, so that direction was deliberately not used.

## 5. Actual backward coupling and its remaining sign limitation

For the own-wall reciprocal kernel Kj(θ,x)=∂νj Uj^(-θ)(x), C090's bilinear representation is Fj b(θ)=∫Γj b Kj. Since sj has boundary -p, fj=Fj(-p). For the testing field, ζj(x)=∫ Kj(θ,x) conjugate(R(θ))dθ. All walls and all feedback are retained. Consequently

    ∫ fj(θ) conjugate(R(θ))dθ = -∫Γj p(x) ζj(x)dSx.

For completeness, the reciprocal plane-wave identity can be checked from the same kernel without a hidden assumption. Let uβ and u_-α be the outgoing scattered parts for pβ and p_-α. The outgoing bilinear Green identity and their boundary values -pβ,-p_-α give ∫Γ[pβ ∂νu_-α-p_-α ∂νuβ]=0. The incident waves are entire and solve Helmholtz, so their bilinear Green identity on every material component gives ∫Γ[pβ ∂νp_-α-p_-α ∂νpβ]=0. Adding these equalities gives ∫Γ pβ ∂νU^-α=∫Γ p_-α ∂νU^β. The own-wall kernel formula with scattered boundary datum -p therefore yields f_D(α;β)=f_D(-β;-α). Applying it inside the actual Herglotz superposition gives

    Aj(-d)=∫ f_Dj(-d;-θ) conjugate(R(θ))dθ
          =∫ fj(θ) conjugate(R(θ))dθ.                    (5.1)

Thus A1(-d)-A2(-d)=r0². This checks the normalization without an extra 4π: Aj and fj both use exp(ikr)/(4πr). In particular

    r0²=-∫Γ1 p ζ1+∫Γ2 p ζ2.                             (5.2)

Subtract the two expansions in (3.2). Their incoming coefficients and their subtracted free outgoing coefficients cancel, leaving Z1-Z2=exp(ikr)(A1-A2)/(4πr)+O(r^-2) on the common far exterior. As U1-U2=O(r^-1) and Zj=O(r^-1),

    U1Z1-U2Z2=p(Z1-Z2)+O(r^-2).

At x=-rd the phase p=exp(-ikr) cancels the outgoing exponential. Formula (5.1) now proves assertion 3.

The tempting next line would turn whole-wall Re(qj ζj)=0 into a sign or vanishing of the right side of (5.2). That line is unsupported: the multiplier in (5.2) is p, not qj times a proved real function. Dividing by qj is impermissible at its zeros and, even on a nonzero patch, p/qj is generally complex. Using complex shape speeds would change the original real-control problem. Backward positivity in assertion 3 is therefore compatible with the oblique sign changes in assertion 2.

## 6. Quotient repair with the old boundary pole genuinely removed

Assume stationarity and fix one j, suppressing its index. Near a patch with q≠0, write q=a exp(iθ), a>0, and ζ=i b conjugate(q) with b real smooth. This follows from Re(qζ)=0 and is asserted only on that patch. If t is outward fluid normal distance and H is mean curvature, both actual fields have Taylor expansions

    U=tq-(H/2)t²q+(t³/6)[(H²-H'-k²)q-ΔΓq]+O(t⁴),
    Z=tζ-(H/2)t²ζ+(t³/6)[(H²-H'-k²)ζ-ΔΓζ]+O(t⁴).

They follow by evaluating Helmholtz and its normal derivative in Δ=∂t²+H(t)∂t+ΔΓ(t), using both zero traces. Since q is bounded away from zero on a smaller patch, U/t remains nonzero there. Therefore

    V=Z/(i conjugate(U))
      =b-(t²/6)[ΔΓb+2∇Γb·∇Γlog a-2i∇Γb·∇Γθ]+O(t³).

In particular V=b on the wall and ∂νV=0. All OWN walls have zero Z trace; no old B boundary value survives to force a quotient pole. This is an actual difference from C067 ATTACK §6. At q=0 the division is not made, and the original polynomial stationary relation Re(qζ)=0 remains the correct condition.

Wherever U≠0, direct differentiation of two Helmholtz solutions gives

    div(conjugate(U)² ∇V)=0.                             (6.1)

Write U=ρ exp(iφ) locally and V=A+iB. Then, for L=Δ+2∇logρ·∇,

    LA+2∇φ·∇B=0,
    LB-2∇φ·∇A=0.                                       (6.2)

The imaginary part has no autonomous scalar homogeneous equation or signed source. There is no maximum principle supplied by (6.2). For the real product P=Re(UZ), the zero-safe identity on the whole own exterior is

    (Δ+2k²)P=2 Re(∇U·∇Z).                              (6.3)

Its source has no established sign. At stationary walls its Taylor coefficient can be written without division as

    P(t,x)=(t⁴/3) Re(∇Γq·∇Γζ)+O(t⁵).

On a nonzero-q phase patch this equals -(t⁴/3)|q|²∇Γb·∇Γθ+O(t⁵). Stationarity alone imposes no sign on this coefficient. Even a Hessian-derived extra sign would be a separate condition and would not create a sign-preserving volume equation in (6.3).

## 7. Exact physical nonaccretivity countertest and failure of the repair

There is a radius R* such that |U-p|<1/2 outside B_R*, so U has no zeros there. In that zero-free region V=O(r^-1), and the quotient is legitimate. Nevertheless, for EVERY fixed unit complex number c,

    Re[c conjugate(U(x))²]

takes both signs arbitrarily far out. Indeed, along x=s d, conjugate(U(x))²=exp(-2iks)+O(s^-1). Choose two sequences s_n→∞ for which c exp(-2iks_n)=+1 and -1, respectively. For large n the corresponding real parts exceed 1/2 and are below -1/2. By continuity, each has an open ball in the true exterior on which the sign persists. A nonzero real smooth test ψ supported in one of these balls consequently gives either sign of

    Re ∫ c conjugate(U)² |∇ψ|².

This is an exact test on the ACTUAL unit-plane background, with no invented adjoint or finite-mode surrogate. No constant phase rotation makes the principal weighted form positive, even after excluding every zero of U and eliminating the old B pole.

It is therefore false that equation (6.1), zero normal quotient derivative on the nonzero-q wall patches, and decay alone automatically supply a coercive weighted-energy estimate by taking a real part. Interior nodal sets and the infinity boundary term would additionally need treatment in a full integration, but failure of constant-phase accretivity already occurs in the actual zero-free outer region.

This refutes a proposed proof technique, not (P). An estimate using the coupled first-order system or special residual self-consistency could still exist. This packet does not construct a nonzero stationary geometry.

## 8. Exact deduplication and terminal effect

C067's projected-shell objective uses an outgoing adjoint v with v|B=conjugate(z), v|C=0. Its ratio v/(i conjugate(U)) has a forced retained B pole. That argument cannot be copied here: our Zj vanishes on the entire OWN Γj and has Herglotz incidence. We removed the B-pole in §6 and tested the remaining equation on its actual zero-free far region in §7.

C067 already derived the local variable-phase lock, its normal product expansion, a local Cauchy countermodel, and the lack of a scalar product maximum principle. We do not count those repeated local identities as new. C068 already used far-out oscillatory products for remote common-ball control of a projected shell-normal objective and recorded the endpoint/topology limits. The present §4 retains the full R-generated incoming term in BOTH actual adjoints and applies without a shell, projection, or shared component; its sign argument also holds for any nonzero smooth Herglotz density, so it is not unique to residual self-consistency. The strictly positive backward difference in §5 is where the actual residual coupling is essential. These together give an explicit test of the proposed physical bridge, but no worldwide novelty or new ball-descent theorem is claimed. C068's rejected rotation seed illustrates that a backward identity can veto a specific adjoint ansatz; §5 does not pretend that the same identity vetoes arbitrary variable multipliers.

C090 is only the retained direct-scattering/forward tool. No forward Hessian norm is converted to a sign or inverse. The own-wall stationary system remains compatible with every exact identity proved here. No admissible counterpair, P counterexample, exclusion of all nonzero stationary pairs, or quantitative efficiency lower bound has been obtained.

**First open arrow, exactly one:** derive from simultaneous whole-wall Re(q1 ζ1)=Re(q2 ζ2)=0, together with the actual R-generated common incidence and complete exterior problems, an additional global restriction incompatible with the nonzero incoming coefficient B=α conjugate(R).

Concrete next test: retain system (6.2) on each zero-free outer region and its actual incoming/outgoing coefficients, and seek a paired (not individually coercive) boundary identity that forces B=0. Any candidate must survive the exact sign changes in §4, the positive backward difference in §5, and the nonaccretivity test in §7. No such identity is claimed or assumed here.

## 9. Reproducibility

No floats, scattering solves, optimization, package installation, model session, or verifier was used. The derivation can be checked from C090's stated complete reciprocal kernel, two integrations by parts in the latitude integral, elementary exponential averages, normal Taylor expansion of Helmholtz, and direct quotient differentiation. Exact symbolic checks of the quotient and frequency averages are supplied separately where executed; they verify algebra only and are not physical certificates. All A1 artifacts remain under this task directory, with append-only native memory records.
