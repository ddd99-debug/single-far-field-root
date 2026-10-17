# R005 A008: full characteristic primitives and the absolute-source obstruction

Status: AUTHOR_RESEARCH / completed method screen. This is the second actual calculation in the C009 followup. It retains the fixed actual source, both original plane terms, all J/E/log terms, the complete characteristic path and its actual turns. It tests cancellation of the exponential action majorant; it does not claim that the majorant is attained, that the actual global weight diverges, or that M is false.

## 1. The exact weight being tested

Fix a regular actual z-source mixed endpoint e=(b,c,R_e) with b in Gamma and c in G*. Let chi run from bar(b) to c, otherwise in G*, with its initial transverse departure and its actual arriving logarithm. Put

    K_a(w)=E(t_a)-J(t_a)Log_a(b,w)/(4pi),
    K_a^c=K_a-iJ(t_a)/2,       t_a=(b-a)(w-bar(a)),
    L=integral K_a q(a)ds,     M=integral K_a^c bar(q(a))ds,
    p=exp(lambda b+eta w),     f=p-L, g=p^(-1)-M.

The original interior identity and its physical trace give L=p,M=p^(-1) at the initial endpoint. The actual two-phase equations give the same equalities at the final mixed endpoint. They do not hold along chi.

Use the full R004 kernels

    X_a=integral_chi p^(-1)(K_a'+eta K_a)dw,
    Y_a=integral_chi p(eta K_a^c-(K_a^c)')dw,
    Z_ah=integral_chi [K_a(K_h^c)'-K_h^c K_a']dw.

The C009 absolute-source weight is, up to harmless additions such as an absolute plane increment,

    W_ker=1+2|eta||c-bar(b)|
       +integral |q(a)X_a|ds
       +integral |bar(q(a))Y_a|ds
       +integral integral |q(a)bar(q(h))Z_ah|ds_a ds_h.       (1)

The absolute value is AFTER the characteristic integration, but BEFORE the source integration. A still stronger weight puts absolute values inside chi as well. The first derivatives have only the integrable path/source Cauchy endpoint loss, so both weights are finite at each finite actual endpoint.

For comparison define W_int by taking the absolute value only AFTER each complete single or double source integration in (1). Then W_int<=W_ker. A bound for W_int alone would not pay Fubini for the separate source/angular integrals in (1). This distinction is used below; no surrogate weight is silently substituted.

Dependencies fully read: R004 B/MIXED_ACTION_FULL_SOURCE_001 and LOCALIZED_ANGULAR_ACTION_003; R003 B/SOURCE_ACTION_002; R002 N2b full jumps and I full source growth; C009; main M005; A007. Their status remains author input except for their separately frozen scopes. No external theorem is imported.

## 2. Exact first primitive and where Sq=p cancels

Differentiate the actual kernels on chi, retaining their continued logs. Ordinary integration by parts gives, for almost every source point a,

    X_a=[p^(-1)K_a]_start^end+2eta integral_chi p^(-1)K_a dw,
    Y_a=-[p K_a^c]_start^end+2eta integral_chi p K_a^c dw.       (2)

The logarithmic source singularity at a=b is integrable; the equalities may first be written on a truncated transverse departure and then integrated in a using the already paid first-derivative bounds. After the FULL source integrations,

    integral q X = [p^(-1)L]+2eta integral_chi p^(-1)L dw,
    integral bar(q)Y = -[pM]+2eta integral_chi pM dw.            (3)

Here the two bracketed terms vanish EXACTLY, because their values at both endpoints are 1. This uses the original interior Sq=p at the initial point and both original equations at the actual final point. It does not replace an off-physical interior trace by p.

Consequently the complete two linear contributions are

    X_full=2eta integral_chi p^(-1)L dw,
    Y_full=2eta integral_chi pM dw.                           (4)

The cancellation in (3) takes place after source integration. It does not say that [p^(-1)K_a] or [pK_a^c] vanishes for individual a; nor does it bound their absolute source integrals. Therefore (3) by itself gives no reduction of log W_ker. Even for W_int, the two full path integrals in (4) remain and can contain the same square-root exponential source growth.

Writing a0(w)=L/p and b0(w)=pM (these are field ratios, not new densities), the complete uncollapsed action is

    f dg-g df
      =d(a0-b0)+a0 db0-b0 da0
          -2eta(1-a0)(1-b0)dw.                             (5)

The first term integrates to zero. The other two terms remain, including the complete quadratic source contribution. The product L M=1 is known at the endpoints and on the separate actual S, not on this fixed-b path. A004 proves its fixed-b fiber is nonidentical, so inserting an interval of product zeros would be invalid. Equation (5) is consistent with C009, and is not counted as a new independent relation.

## 3. A second primitive exposes the actual normal jets and the full remainder

There is a legitimate additional calculation AFTER integrating the source, with the actual initial endpoint interpreted as its one-sided trace. Put primes for w derivatives. A second integration by parts in (4) yields

    X_full+Y_full
       =-(2/eta)[p^(-1)L'+pM']_start^end
          +(2/eta) integral_chi (p^(-1)L''+pM'')dw.          (6)

One may initially truncate chi at distance epsilon from its source endpoint. The justification for the signed source-integrated second derivatives at the limit is given in section 4. All finite extra turns stay in chi, in the actual logs and in the integral remainder.

Since L'=eta p-U_w and M'=-eta p^(-1)-U#_w, define

    Lambda=p^(-1)U_w+p U#_w.

Then (6) is equivalently

    X_full+Y_full
       =(2/eta)[Lambda]_start^end
          +(2/eta) integral_chi (p^(-1)L''+pM'')dw.          (7)

The two endpoint zero equations do not set Lambda to zero. At the physical source start the original normal derivative gives, with complex nu=nu_x+i nu_y=-i tau,

    U_w=nu q/2,       U#_w=nu bar(q)/2,
    Lambda_start=(nu/2)(p0^(-1)q+p0 bar(q)),
    p0=exp(ik d dot b).

At the actual mixed endpoint Lambda is the full original normal jet of the two-phase correspondence. It has no proved estimate that turns (7) into a polynomial bound. The second integral is not discarded. Expanding its kernels gives the same entire J/E source system, not a freely optimizable forcing.

On any truncated compact path, further formal primitive steps would give successive endpoint jets and a last nonzero integral. No convergence of an infinite derivative expansion is asserted. In particular taking a finite number of integrations by parts does not remove an exp(C sqrt(r)) majorant; a polynomial gain cannot do so.

## 4. An actual-source endpoint diagnostic: the new absolute second-derivative weight is infinite

The exact second derivative of the full kernel is

    K_a''=(b-a)^2 E''(t_a)
       -(1/(4pi))[(b-a)^2 J''(t_a)Log_a
          +2(b-a)J'(t_a)/(w-bar(a))
          -J(t_a)/(w-bar(a))^2].                          (8)

The companion has the additional entire term -(i/2)(b-a)^2J''(t_a). All actual sheet factors remain in Log_a. Since J(0)=1, the leading source pole in (8) is

    +1/[4pi(w-bar(a))^2].

Take any physical start b=gamma(0) with actual q(b)!=0. Let the initial path be w_epsilon=bar(b)+epsilon v, where v is a fixed transverse exterior vector; arclength s is centered at b. For |s|<=c epsilon,

    |w_epsilon-bar(gamma(s))| is comparable to epsilon,
    |b-gamma(s)|=O(epsilon),     |q(gamma(s))|>=c0>0.

In this range the other terms in (8) are bounded or O(epsilon^2 |log epsilon|), whereas the displayed pole has magnitude comparable to epsilon^(-2). Reducing epsilon if needed gives

    integral_(|s|<=c epsilon) |q(gamma(s))K_gamma(s)''(w_epsilon)|ds
          >= c1/epsilon.

Therefore

    integral_(initial transverse chi) integral_Gamma |q(a)K_a''(w)|ds |dw|
          =infinity.                                      (9)

The same assertion holds for K^c and bar(q). This diagnostic uses the ACTUAL q at a point where it is nonzero; it does not change or optimize the density. It concerns the new second-derivative absolute integral created by the attempted primitive iteration. It does NOT say that the original first-derivative W_ker in (1) is infinite.

The signed source-integrated second derivative remains regular at the same point. To see the essential cancellation directly, split

    J(t_a)/(w-bar(a))^2
      =1/(w-bar(a))^2
        +(b-a) J1(t_a)/(w-bar(a)),
    J1(t)=(J(t)-1)/t, an entire function.

The second term is absolutely bounded on a transverse departure after source integration, because |b-a|/|w-bar(a)| is locally bounded. For the first term use periodic source arclength and nonvanishing tangent tau:

    integral_Gamma q(a)/(w-bar(a))^2 ds
       =-integral_Gamma d_s(q/bar(tau))/(w-bar(a)) ds.       (10)

Indeed d_s(1/(w-bar(gamma(s))))=bar(tau)/(w-bar(gamma(s)))^2, and the full-circle boundary term is zero. The right side is the Cauchy transform of a smooth density. Its one-sided transverse boundary value is bounded: subtract the density value at the nearest source point, which makes the remainder absolutely integrable, and integrate the constant density's elementary logarithm with its fixed one-sided branch. Away from that point compactness applies. All remaining terms of (8) have the already described integrable logarithms or the canceling (b-a)/(w-bar(a)) factor. This proves the signed source-integrated L'' and M'' have the needed bounded transverse traces, validating (6)-(7).

Equations (9)-(10) identify exactly where exchanging source integration and a stronger absolute path estimate fails. A bounded angular multiplier cannot repair (9): this is already an infinite source/path integral for a fixed finite endpoint whose multiplier is nonzero. Any use of the stronger derivative representation must preserve its signed source cancellation before estimating, and must still justify the subsequent ORIGINAL angular interchanges separately.

## 5. Outcome of the cancellation attempt

The original interior identity pays the endpoint cancellation (3), and a complete-circle source integration by parts pays the local regularity in (10). Neither gives the missing global angular majorant for (1). The first leaves the full path integrals (4); the second is a signed cancellation whose absolute source/path version fails explicitly by (9). The next normal-jet formula (7) retains both phases and its integral remainder, with no sign or size estimate strong enough to remove the characteristic exponential growth.

Together with A007, the current paid result is log-weight integrability on actual coordinate-bounded disk covers. The global original-mu transfer remains unpaid. This screen does not prove that the desired global bound is impossible from the full source equations; it proves that the specific proposed primitive cancellations have not supplied it, and identifies a false stronger absolute-interchange step if they are iterated without care.

## Reproduction

Differentiate the full K twice before simplifying, verify both signs in (2), use the original endpoint identities only after the complete source integration, and derive (6). At a physical start use partial_w=(partial_x+i partial_y)/2 and the original nu q. For (9) restrict to |s|<=c epsilon before taking an absolute value; for (10) integrate the complete closed source circle before estimating. The entire remainder, actual log turns and moving endpoint choices have not been replaced by a final integer alone.

First unpaid line of this action route: integral log W_ker dmu<infinity for the ORIGINAL global actual angular measure, or an alternative justified action identity that bypasses that particular interchange.

First open arrow for M: the complete original fixed-source equations exclude positive original angular-mu mass of same-S mixed collars.

Terminal verdict: CHECKPOINT.
