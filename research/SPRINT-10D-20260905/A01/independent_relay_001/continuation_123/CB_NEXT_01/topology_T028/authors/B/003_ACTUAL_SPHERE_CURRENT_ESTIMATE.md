# B003: source-locked current estimate on A's actual sphere response

AUTHOR_RESEARCH; bounded attempt, not a carrying theorem or a K7 certificate. The direct-proving skill is used to screen this proposed sign mechanism; the counterexample skill tests its first proposed termwise estimate. Known denied memory/search are not retried.

## Exact object and source

FULL reads: A/005_COMMON_OBJECT_UPDATE.md and A/006_MESSAGE_TO_M.md. Use dimensionless x -> kx, preserving original d and coefficient-one p; K=kR (A chose K=7). Set s=k|x|, t=d.x/|x|. For EVERY K>0 retain

    u(s,t)=sum_l a_l(K) w_l(s;K) P_l(t),
    w_l(s;K)=j_l(s)y_l(K)-j_l(K)y_l(s),
    a_l(K)=(2l+1)i^(l+1)/h_l(K).

This is exactly A's complete actual sphere response, analytically continued only as an auxiliary field on s>0. In particular w_l(K)=0 and w_l'(K)=-1/K^2. Its actual dimensionless normal coefficients are

    Q_l(K)=-a_l(K)/K^2,
    Q(t)=sum_l Q_l(K)P_l(t)=partial_s u(K,t).

No phi_j, normal density, response phase or mode is chosen independently.

## Candidate nonlocal sign mechanism

Let J_s=Im(conjugate(u) partial_s u) and F=Im(conjugate(u) partial_t u). The full Helmholtz equation gives

    partial_s(s^2 J_s)+partial_t((1-t^2)F)=0.

Define the actual cap-current function

    Psi(s,t)=s^2 int_t^1 J_s(s,z) dz.

It satisfies partial_t Psi=-s^2 J_s and partial_s Psi=(1-t^2)F. It vanishes on the outer zero sphere and on the positive axis. Any connected complete inner zero wall enclosing0 must also have Psi=0 on its entire boundary: u=0 makes the current and the gradient of Psi zero on the wall; connectedness makes Psi constant, and the wall meets the positive axis. This argument retains all simultaneous zeros and winding and does not require a phase lift. It is a necessary obstruction test, not a new version of the old general current theorem.

On the equator the exact source-specific test becomes

    Psi(s,0)=-int_s^K Im(conjugate(E(v)) O(v)) dv,          (B3)
    E(v)=sum_(l even) a_l w_l(v)P_l(0),
    O(v)=sum_(m odd) a_m w_m(v)P_m'(0).

Thus a strict sign for Psi(s,0) on the entire interval0<s<K would exclude arbitrary enclosing inner walls, without imposing a sphere or a star-shaped inner graph. This is a proposed NEW ESTIMATE TARGET, not a proved sign. It is independent of replacing the field by a finite angular block.

An equivalent all-mode formula is

    Psi(s,0)=-sum_(l even,m odd)
        Im(conjugate(a_l)a_m)P_l(0)P_m'(0)
        int_s^K w_l(v)w_m(v)dv.                           (B4)

For fixed s>0 the series and derivatives converge normally on [s,K]; hence the integration/interchange is legitimate. The ordinary spherical Hankel factorial bounds in the fully read C098 proof supply the majorant, with40 replaced by the fixed positive K. Neither s=0 nor a parameter-uniform limit is interchanged with a sum.

## Actual first attempted estimate and its failure

The first attempted estimate was to make the even/odd source coupling nonnegative mode by mode and integrate(B4). It fails for the ACTUAL q_B coefficients, with no abstract density counterexample.

The first four exact coefficients, derived by the spherical Hankel recurrence, obey

    Q_0=e^(-iK)/K,
    Q_1/Q_0=-3K/(K+i),
    Q_2/Q_0=5K^2/(K^2-3+3iK),
    Q_3/Q_0=-7K^3/[K^3-15K+i(6K^2-15)].

For D_lm=Im(conjugate(Q_l)Q_m)P_l(0)P_m'(0), the actual entries are

    D_01=3/[K(K^2+1)] >0,
    D_03=-(21/2)K(6K^2-15)/
         [(K^3-15K)^2+(6K^2-15)^2].                    (B5)

Consequently D_03<0 for EVERY K>sqrt(5/2), including both K7 and K40. This is an all-parameter exact sign conflict in the physical source's coefficient matrix. It is not a claim that the COMPLETE F or Psi has either sign or that an inner wall exists. All other coefficients remain present. Near the outer wall, every w_l has the same leading (K-s)/K^2, so these competing signs persist at the same Taylor order and cannot be dismissed as radial sign changes.

The next natural absolute-value estimate is only

    |Psi(s,0)| <= int_s^K |E(v)| |O(v)| dv.

It gives no sign and no nonzero lower bound. Dropping the negative D_03 term would invalidate a lower bound; dropping the positive terms would invalidate the corresponding opposite estimate. The actual radial factors and the rest of the source phases must be coupled, not selected independently. I have not proved a bound in which the positive all-mode contributions dominate the negative ones, or conversely.

## First unpaid physical arrow at the comparison boundary

Obtain a signed bound on the COMPLETE actual-source integral(B3), uniformly along a ray to the original wall, or another source-coherent constraint ruling out its required zero level. The present termwise positivity proposal is FALSE by(B5), while the full signed integral remains UNDETERMINED. This is an attempted estimate with an exact failure, not a claim of an actual bad-sign field or a new physical exclusion.

## Prior gate and limitations

inputs/c099/continuation_098/STATEMENT.md, PROOF.md and ATTEMPTS_AND_FAILURES.md were read FULL. C098 already proves Re u(s,0)<0 for fixed K40 using a finite upper bound, a signed complete tail, exact interval coverage and endpoint estimates; it excludes nonspherical/nonstarshaped enclosing materials. Its source certificate was read as printed, NOT executed or independently reproduced. Merely changing40 to7 would be a parameter calibration, and is not undertaken here.

The generic current/zero-level observation is standard and the older current/winding material is not claimed new. The substantive test here is(B3)-(B5) for the actual source, identifying why a uniform all-K coupling proof cannot use modewise positivity. No broad novelty or terminal CB/SC claim is made. No scan, floating scattering, source optimization, large interval computation or verifier call has run.

The earlier proposed small-r oscillatory-axis asymptotic was not used: the full C098 failure record explicitly documents why relative high-order coefficient errors do not control that oscillatory sum. No such asymptotic is asserted here.

Reproduce(B5) from h_0=-i e^(iK)/K and h_(l+1)=(2l+1)h_l/K-h_(l-1), then use P_0(0)=1, P_1'(0)=1 and P_3'(0)=-3/2. All algebra is exact and requires no numerical run.
