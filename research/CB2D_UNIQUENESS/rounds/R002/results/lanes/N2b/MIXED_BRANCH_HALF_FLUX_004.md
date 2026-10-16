# N2b: the mixed source branch carries a nonzero half-period flux

RH_MODE=RETHLAS_ONLY. Exact actual-source identity, not a full endpoint
exclusion. This uses the SAME q and the original nonzero far field F.
It strengthens the statement that the mixed term must not be dropped.

## Statement and dependencies

Use the notation and compatible cut branches of
CHARACTERISTIC_BOUNDARY_JUMPS_001.md. Let

    A_t(P)=integral_t^T J((z-gamma(s))(w-conjugate(gamma(s))))q(s)ds,
    P_t=(gamma(t),conjugate(gamma(t))).

The complete branch jumps and U^{ii}=0 give

    U^{ie}(P_t)=+(i/2)A_t(P_t),
    U^{ei}(P_t)=-(i/2)A_t(P_t),
    U^{ee}(P_t)=U^{ii}(P_t)=0.                         (1)

These are source-integral branch traces, not four different physical fields.
The actual mixed pairing satisfies

    Im integral_0^T q(t) conjugate(U^{ie}(P_t))dt
                                      =-||F||_L2(S1)^2/(8pi)<0,        (2)

and

    Im integral_0^T q(t) conjugate(U^{ei}(P_t))dt
                                      =+||F||_L2(S1)^2/(8pi)>0.        (3)

The imaginary parts are independent of the chosen source cut. No sign is
claimed for the real parts or for an off-physical evaluation.

## Proof

On the physical diagonal the entire kernel is real and symmetric:

    K(t,s)=J0(k|gamma(t)-gamma(s)|)=K(s,t).

Define the ordered correlation

    T_q=integral_{0<=t<=s<=T} K(t,s)q(t)conjugate(q(s))ds dt.            (4)

The diagonal t=s has measure zero. Swapping t and s in the other triangle
of the source square conjugates (4), hence

    integral_0^T integral_0^T K(t,s)q(t)conjugate(q(s))ds dt
                                                        =2 Re T_q.   (5)

The exact angular identity, with the original two-dimensional normalization,
is

    J0(k|x-y|)=(1/(2pi))integral_S1 exp(-ik theta.(x-y))dtheta.

Using F(theta)=-integral exp(-ik theta.gamma(t))q(t)dt, Fubini gives

    ||F||_2^2
       =2pi integral_0^T integral_0^T
                       K(t,s)q(t)conjugate(q(s))ds dt
       =4pi Re T_q.                                    (6)

Equations (1) and (4) give

    integral q(t)conjugate(U^{ie}(P_t))dt=-(i/2)T_q.

Its imaginary part is -(1/2)Re T_q, proving (2). Equation (3) follows with
the other sign. Since the final expression in (6) is the complete source
norm, changing the cut cannot change these imaginary parts.

F is nonzero for every original nonempty material: otherwise outgoing
uniqueness would give s=0, whereas p has modulus one and cannot satisfy
the whole zero wall trace. Thus the inequalities are strict.

## Both phases and real involution

The reflected mixed branch satisfies, on the same physical source diagonal,

    U^{#;ie}(P_t)=(i/2)conjugate(A_t(P_t))
                              =conjugate(U^{ei}(P_t)).                 (7)

Thus reflection exchanges the two mixed branches. It does not identify
U^{#;ie} with conjugate(U^{ie}); that erroneous identification would erase
the sign difference in (2)-(3).

For the full period Pi=-(i/2)H=(i/2)integral_0^T Jq, the earlier identity is

    integral_Gamma q conjugate(Pi)ds=-i||F||_2^2/(4pi).

The imaginary part in (2) is exactly half this full-period imaginary flux.
Its origin is the ordered half of the full source square, not a vanished
boundary correction.

## Why it does not yet exclude a mixed endpoint curve

At an actual mixed end (b,w), w in G* and w different from conjugate(b),
the common-zero conditions are

    U^{ie}(b,w)=(i/2)A_t[q](b,w),
    U^{#;ie}(b,w)=(i/2)A_t[conjugate(q)](b,w).           (8)

On the physical diagonal these equalities hold identically by (1), with the
strict nonzero mixed pairing (2). Therefore a proposed cancellation argument
that sets the mixed contribution to zero because the ee field is zero is
incompatible with the exact original source, even on the known original wall.

For an off-diagonal correlation P_t=(gamma(t),w(t)), the kernel becomes

    K_w(t,s)=J((gamma(t)-gamma(s))
                              (w(t)-conjugate(gamma(s)))).

It no longer satisfies K_w(t,s)=conjugate(K_w(s,t)) in general.
The first equality needed to repeat (5) is therefore unavailable, and the
pairing in (2) is not an invariant under a deformation of w(t) away from
conjugate(gamma(t)). Differentiating such a deformation gives an explicit
uncontrolled term

    integral q(t) conjugate(
       partial_w U^{ie}(gamma(t),w(t)) delta_w(t))dt,                  (9)

with partial_w U^{ie} containing the nonlocal source derivative from the
full branch formula. No zero-wall condition makes (9) vanish.

Likewise the real involution sends an end on Gamma x G* to a different end
on G x Gamma*. It supplies the reflected version of (8), not an equality
between the two kernels at the same off-physical pair.

For a hypothetical second physical wall Gamma_+, the identical calculation
with its actual q_+ yields the same number in (2), because F is the same.
Thus the available flux is conserved by the two actual sources. Equality
of those two fluxes is consistent with the conditional two-wall system;
there is no sign reversal or surplus positive term here.

## Failed global proof and first open arrow

The attempted global proof was to fill the two halves of the involutive
outer-wall surface by mixed source branches, use zero on the actual lifted
component to discard the boundary terms, and contradict the nonzero full
period pairing. Equations (1)-(7) show exactly which discarded term carries
the required nonzero flux. No branch filling or topology theorem has been
proved that makes this term vanish at the remaining off-physical ends.

The first open arrow remains the actual-source global compatibility
obstruction for (8) along the canonical outer-wall component. The formula
(2) pays a previously unspecified mixed contribution; it does not establish
that obstruction.

## Reproducibility and source scope

Reproduce the two single-coordinate jumps before using (1); keep conjugation
of i; split the physical double source integral into its two ordered
triangles; use the full angular J0 identity and the exact F normalization.
The only special-function identity is the same explicitly stated J0 angular
formula used in M004's pairing, derived by its entire power series.
Native theorem-search return is preserved in logs/native_search_004.json;
no returned research theorem is imported. No numerical computation, auxiliary
illumination, independent audit or whole-problem verification is claimed.

Terminal verdict: CHECKPOINT

