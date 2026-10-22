# H: actual normalized operator, fluid-collar gain and phase symbol

AUTHOR_RESEARCH; RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Candidate derivation, not independent review. Requested model gpt-6-astra/ultra; backend UNKNOWN. Correctness assessment: author-derived, not independently checked. Repository novelty: NOVELTY_UNRESOLVED. Contribution: M; no new attained state region, zero-control solvability bound, or original-plane endpoint.

## 1. Actual state, conventions and precise claim

Fix the actual C105 zero-control arc and its attained positive state S0 at s0=s*/4, as reconstructed in ACTUAL_STATE_AND_OPERATOR_001.md. Work in its uncentered common-meridian coordinates first. The source is exactly I=(1-t)q0(u,chi)+tp with c_sec=0, and U=I+P_A[-I|A]. All statements concern the same whole outgoing exterior solver. Centering is handled in section 8.

Let M_r,J_r,X_r be the C095 meridian factors, r=e^s. Write D=log(1/Q), p*=1/4. Choose a FIXED positive sigma with H=sigma+D strictly below the actual retained meridian width Hret. All domains may be chosen with strict additional angular slack. The actual positive state is not replaced by a spherical state.

For a physical inner datum, the regular gauge is y=e^(s/2)sqrt(M_r)w. The actual normalized outgoing transfer is

    K^+ = Q^(-N) M_1^(1/2) E^+ Q^(-1/2) M_Q^(-1/2),
    E^+ = Tr_B P_A,

on A_sigma^(p*), where N Y_l0=l Y_l0. K^- is its coefficient reflection, equivalently the incoming companion on the real geometry; it is not another physical source.

Claim H-a. At this actual state,
    
    K^+- = sqrt(Q) I + R^+-,
    R^+- : A_sigma^(p*) -> A_sigma^(p*+1) bounded.                 (1)

In particular each R^+- is compact on A_sigma^(p*), and its approximation numbers are O(1/(n+1)). No reduction of the output analytic width occurs in (1). The constants depend on an actual fluid-collar forward bound specified below; no uniform bound outside the old forward chart is asserted.

Claim H-b. The actual complete shifted high shape operator, after unitary coefficient weighting, is a scalar Toeplitz operator T_lambda plus a compact remainder. Its symbol is written explicitly in (11). The two genuine control columns, both low rows, weighted constant recovery and barycenter equation are retained. The statement is about the actual augmented operator; it does not grant the Q_j as legal zero-control rates.

## 2. A fluid collar beyond the outer zero wall

Choose delta>0 sufficiently small that

    H+2delta < Hret,    r_c=exp(delta).

The real level surfaces X_r for Q<=r<=r_c are embedded, nested, and regular, by the actual small conformal chart and its strict margins. The collar 1<r<=r_c belongs to the same actual exterior of A. X_r_c is an auxiliary fluid interface, not a new material or a zero wall. No field is continued into either material.

Set

    Phi_c(w)=Phi(r_c w),   Q_c=Q/r_c,   b_c=b r_c.

The outer angular width for propagation to X_r_c is H+delta. The rescaled meridian annulus requires original arguments with moduli between exp(-H) and exp(H+2delta), strictly inside the retained annulus. Its inner width is still sigma. The physical gauge is unchanged: the factor sqrt(r_c) in the rescaled divided difference cancels exp(-delta/2) from the shifted logarithmic radial coordinate.

The full C095 propagation proof applies to this rescaling for small delta. It uses no two-sphere resonance and no seed shape inverse: the radial Green functions have inner-zero and outer-outgoing conditions, not two Dirichlet conditions. At delta=0 the strict old perturbation bounds hold. On a smaller retained angular domain, the finite-derivative coefficients, rescaled conormal, all low radial denominators, and large-degree Green estimates vary continuously with delta in their normalized fixed spaces. The perturbation has strict norm slack at zero; hence this remains a valid forward Neumann construction for sufficiently small positive delta. This is the ONLY use of old smallness in discharging the forward-collar premise at S0.

Consequently the SAME actual solution has the bound

    sup_(s0<=s<=delta) ||y(s)||_(sigma+s-s0,p*) <= C_col ||g||_(sigma,p*),
    s0=log Q,  y(s0)=g.                                        (2)

This bound also holds for the incoming reflection. The exact exterior solver is identified by gluing the true normal derivative at X_r_c and whole-exterior uniqueness. No shell spectral inverse, finite-mode propagation, or guessed outer data are used.

Scope distinction: for another, non-small, real analytic geometry the argument below is valid IF (2), the stated multiplier bounds and the actual conormal bound hold there. We have not proved (2) uniformly on an enlarged attained zero-control region. It must not be presented as automatic from real physical well-posedness.

## 3. Exact Green estimate at the original wall

Use the reference radial solutions with the SAME original inner radius bQ,

    A_l(s)=exp(s/2)[j_l(b exp s)y_l(bQ)-y_l(b exp s)j_l(bQ)],
    C_l^+(s)=exp(s/2)H_l^+(b exp s),

and their incoming reflections. On [s0,delta] the exact kernel is

    G_l(s,s')=b A_l(min(s,s')) C_l(max(s,s')) / H_l(bQ),
    Z_l(s)=-G_l(s,delta),     D_l(s)=C_l(s)/C_l(s0).

The Wronskian gives the derivative jump +1 and outer Robin lift +1. The complete radial series in C095 gives, uniformly including all finite low modes,

    |G_l(s,s')| <= C/(l+1) exp(-(l+1/2)|s-s'|),
    |Z_l(0)| <= C/(l+1) exp(-(l+1/2)delta).                     (3)

The reflected Green product is no larger. The potential is exactly

    V(s)=exp(2s)(J_r-b^2)+(J_r/M_r^2-1)/(4(1-mu^2)),

with its removable pole values. No flat normal or surface factor has replaced it. At the outer collar interface let DeltaB be the actual gauged exterior conormal minus the spherical outgoing one. C095's corrected r=0 signature gives

    DeltaB : A_(H+delta)^(p*) -> A_(H+delta)^(p*-1) bounded.      (4)

Only (4), not a false zero-order DtN difference, is needed.

The exact integral equation, evaluated at the ORIGINAL wall s=0, is

    y(0)=D(0)g - integral_(s0)^delta G(0,s') V(s')y(s') ds'
                     + Z(0) DeltaB y(delta).                    (5)

For the volume term put w(s')=sigma+s'-s0=H+s'. After Q^(-N) normalization, the angular exponential comparison with its input width is exp(-l s'). Thus (3) implies

    (l+1) exp(-l s') |G_l(0,s')| <=
      C exp(s'/2)                         when s'<=0,
      C exp(-(2l+1/2)s')                   when s'>=0.            (6)

Minkowski's inequality, the exact multiplier bound for V on each A_w^(p*), and (2) therefore bound the normalized volume term in A_sigma^(p*+1) by C(D+delta) sup||V|| C_col ||g||. This is a polynomial-order gain at the SAME sigma.

For the boundary term the difference between output p*+1 and load p*-1 contributes (l+1)^2. By (3) its normalized diagonal bound is

    C(l+1) exp(-(2l+1/2)delta),

which has finite supremum. Equations (2) and (4) thus give the same one-order gain. In fact this boundary contribution has any fixed polynomial gain, with delta-dependent constants. No higher differentiated conormal estimate is being claimed: the exponential factor pays for these output powers after the r=0 estimate.

Finally,

    Q^(-l) D_l(0)
       =Q^(-l-1/2)H_l(b)/H_l(bQ)
       =sqrt(Q)+O(1/(l+1)),                                 (7)

by the complete radial asymptotics; all low denominators are nonzero. Combining (5)–(7) proves (1).

The inclusion A_sigma^(p*+1) -> A_sigma^(p*) has diagonal singular values 1/(l+1). It is a norm limit of finite-rank projections. This proves compactness and the O(1/n) approximation bound directly. It also gives square-summability of singular values, not their absolute summability. This distinction prevents a false trace-class or stronger tail assertion.

The gain persists after composing with any bounded actual inner/output multiplier, reflected product, fixed shift and bounded row normalization in the correct spaces. Such compositions need not retain the displayed simple output-tail bound, but they retain compactness.

## 4. The full real product, with its genuine multipliers

At the actual full zero state define a,b,R,S,b_R,m,J_b,c0 as in the first reconstruction; a_R=R a and a_I=S a are real-coefficient analytic functions. Then a=a_R+zeta a_I. Let M_f mean multiplication by f and put C_Q(f)=Q^(-N)M_f Q^N.

The exact full real h-block is

    Q^(-N) A_S
      = c0 sqrt(Q)/(2iv) [
          C_Q((1+m conjugate(zeta)) M_1^(-1/2)) K^+
                         M_(M_Q^(1/2)a)
        - C_Q((1+m zeta) M_1^(-1/2)) K^-
                         M_(M_Q^(1/2)a#) ].                    (8)

All reflection and normal/gauge factors are in their actual order. Insert (1). Its remainder in (8) is compact; the boundedness of each C_Q multiplier follows at the OUTER width H, not sigma. The principal part becomes

    c0 Q [
       C_Q(M_1^(-1/2)) M_(M_Q^(1/2)a_I)
       -C_Q(m M_1^(-1/2)) M_(M_Q^(1/2)a_R) ].                  (9)

This is not yet pointwise multiplication: C_Q cannot be commuted away. Neither inner nor outer source factor is replaced by its seed value.

## 5. Coefficient proof of the Toeplitz principal part

Let W_sigma f=(exp(sigma*l)(l+1)^(p*) f_l)_l in normalized Y_l0 coefficients; it identifies A_sigma^(p*) with l2(N0). Let S+ be the unilateral forward shift, with Toeplitz symbol z on |z|=1. Multiplication by mu has Jacobi entries

    a_l=(l+1)/sqrt((2l+1)(2l+3)) -> 1/2.

Therefore its W_sigma conjugate differs compactly from

    J_sigma=(exp(sigma)S+ + exp(-sigma)S+*)/2.

Proof: each difference diagonal has entries tending to zero and is the norm limit of its finite head. A finite sum of shifted such diagonals is compact.

For a polynomial f, repeated multiplication and S+*S+=I, S+S+*=I-P0 give

    W_sigma M_f W_sigma^(-1)
        = T_(f(mu_sigma(z))) + compact,
    mu_tau(z)=(exp(tau)z+exp(-tau)z^(-1))/2.                    (10)

For an actual analytic multiplier with spare angular width, approximate by its Legendre polynomials. Their coefficient decay and the full multiplier row/column bound from C095 give operator-norm convergence at sigma; their symbols converge uniformly on |z|=1. Thus (10) holds for every multiplier in (9). Products of Toeplitz operators have product symbols modulo compact operators: for Laurent polynomials this follows from the same shift identities; uniform trigonometric approximation and the estimate ||T_f||<=||f||_infinity extend it to these analytic symbols. This also proves that all compact remainders occur on the same l2 space.

Exactly, W_sigma C_Q(f) W_sigma^(-1)=W_H M_f W_H^(-1), since H=sigma+log(1/Q); the polynomial weights are identical. Hence the symbol of C_Q(f) is f(mu_H), not f(mu_sigma).

Define

    a_sym(z) = c0 Q
       M_1(mu_H(z))^(-1/2) M_Q(mu_sigma(z))^(1/2)
       [ a_I(mu_sigma(z)) - m(mu_H(z)) a_R(mu_sigma(z)) ].

The square-root branches are the actual continued positive geometric branches. This entire difference, including both source phases, is essential.

For the seed denominator,
    
    d_n(u)=D_n(u)/Qbar^(n+1) -> d_infinity,
    d_infinity=(5v/16)(alpha Qbar^3-beta) !=0.

Indeed M_(n+3,n)->5/16, Re E_n/Qbar^(n+1)->1, and the imaginary radial ratios decay superfactorially; the complete seed denominator formula has no missing double-M term on this parity. Finitely many exceptional denominators only make a finite-rank difference.

When the exact P_l row n+3 normalization is converted to normalized Y_l0, it contains sqrt((2n+7)/(2n+1)). Including this factor and W_sigma, the high-row shift has limiting multiplier Q^2 exp(-3sigma)/d_infinity. All difference diagonals tend to zero. Consequently the ACTUAL high operator satisfies

    W_sigma B_S W_sigma^(-1) = T_lambda + K_high,
    lambda(z)= Q^2 exp(-3sigma)/d_infinity * z^(-3) a_sym(z),
    K_high compact on l2.                                    (11)

This derives the symbol from the physical equation. It does not posit an abstract matrix model.

## 6. Principal solvability and index

If lambda is nonzero on |z|=1, it remains nonzero on a sufficiently thin annulus. Let kappa be its winding about zero. Then z^(-kappa)lambda has a holomorphic logarithm h on that annulus. Split its exponentially summable Laurent series into h_- (strictly negative powers) and h_+ (nonnegative powers). Put f_-=exp h_-, f_+=exp h_+. Their reciprocals have the same one-sided analytic properties. Direct projection of Fourier series gives the EXACT factorization

    T_lambda = T_(f_-) T_(z^kappa) T_(f_+).                    (12)

The first and last factors are bounded invertible triangular Toeplitz operators, with inverses T_(1/f_-) and T_(1/f_+). The middle factor is a unilateral shift or its adjoint. Thus the principal operator has closed range, index -kappa, and solvability reduces to its explicit |kappa| shift conditions. In particular if kappa=0 it is an isomorphism, with an inverse bound supplied by the Wiener norms of exp(-h_+) and exp(-h_-), without a small-symbol perturbation argument.

The compact remainder in (11) preserves Fredholm index. One direct justification is to compose the shift parametrices from (12), giving identity plus compact modulo finite rank; approximate each compact remainder in norm by finite rank and factor the remaining norm-small operator. The remaining kernel/cokernel/index calculation is finite dimensional. In the zero-winding case, the complete high operator is equivalent to I+compact; it may still have a nonzero finite kernel. There is no inverse bound from index alone.

These factorizations can be performed on the complexification. The actual matrix and Laurent symbol have real coefficients. Their kernels and ranges are conjugation invariant; complex kernels are the complexifications of their real parts. Thus the same Fredholm index applies over the real spaces, and an invertible principal operator has an inverse preserving real sequences. No complex source rate is introduced by the Fourier factorization.

At the seed, exact substitution gives

    lambda_seed(z)
      = Qbar^3 exp(-3sigma) v/d_infinity * z^(-3)
           [alpha P3(mu_sigma(z))-beta P3(mu_H(z))].

The leading constant coefficient is exactly 1, since
P3((w+w^(-1))/2)=(5/16)(w^3+w^(-3))+(3/16)(w+w^(-1)).
All other powers are z^-2,z^-4,z^-6. Put a_seed=|alpha|/beta, which is positive, and write lambda_seed=1+c2 z^-2+c4 z^-4+c6 z^-6. Since alpha<0<beta, their EXACT positive coefficients are

    c2=(3/5) exp(-2sigma)(Qbar^2+a_seed Qbar^3)/(1+a_seed Qbar^3),
    c4=(3/5) exp(-4sigma)(a_seed Qbar^3+Qbar^4)/(1+a_seed Qbar^3),
    c6=      exp(-6sigma)(a_seed Qbar^3+Qbar^6)/(1+a_seed Qbar^3).

In particular the last two coefficients still contain a_seed Qbar^3; they cannot be bounded by replacing those terms by a fixed multiple of Qbar^4 or Qbar^6. With A=21/800, a_seed<A, Qbar<21/200 and sigma>0, bounding the positive denominator below by 1 and exponentials above by 1 gives

    c2+c4+c6
       <= (3/5)(Qbar^2+A Qbar^3)
          +(3/5)(A Qbar^3+Qbar^4)+(A Qbar^3+Qbar^6)
        < 432391892121/64000000000000 < 7/1000 < 1.

The original beta+|alpha|Qbar^3 denominator is thus bounded below by beta. The finite Laurent identity and this rational inequality are independently expanded in seed_bound_exact.ps1, with actual output saved. This repairs the failed seed upper bound in the immutable version revisions/H_OPERATOR_DERIVATION_v001_FAILED_SEED_BOUND.md; see SEED_BOUND_REPAIR_005.md. Thus straight contraction of the nonconstant terms never crosses zero and winding(lambda_seed)=0. At all sufficiently early actual arc states the same nonvanishing and zero winding persist, by the actual analytic normal/gauge estimates. At the particular C105 S0 this can alternatively be inferred without a NEW shrinking: its complete high operator is already an isomorphism by its defining strict old chart. Since (11) holds there, a zero of lambda would contradict Fredholmness, and its index forces winding zero. For completeness, if an analytic lambda had a circle zero, normalized long packets of coefficients exp(-in theta0), supported increasingly far out with increasing length, give a weakly null sequence on which T_lambda tends to zero; approximate lambda by Laurent polynomials to verify it. This contradicts Fredholmness even after compact perturbation.

This last use of the OLD high inverse only identifies the symbol index at the fixed attained state; it is not a new high inverse or enlarged interval. The general principal factorization (12) does not use smallness.

## 7. Both low rows and all genuine control columns

Order the augmented domain as (h,d1,d2), and output as (high,row1,row2). Use exactly G_j=e_S(Q_j), with all their high entries. Define P_S on the weighted domain by

    P_S=diag(T_lambda,-I_R2).

The difference Ltilde-P_S is compact: its high h block is K_high; its two high control columns have finite-dimensional domain; all low rows have finite-dimensional target. These observations keep the ACTUAL columns and rows in the remainder and do not replace the physical equation by the principal block. The chosen -I is a convenient finite-dimensional principal completion, not a claim that the actual Q-response matrix is -I away from the seed.

If lambda has winding zero, P_S is explicitly invertible by (12); the augmented operator has index zero. The zero-control SHAPE map, with the two low equations retained but without the two d variables, has index -2 (at zero winding). It still imposes two genuine compatibility conditions after the full high solve. Compactness gives no license to solve them using disallowed Q_j rates.

The actual constant row is recovered, at a complete zero state, by

    C0=-omega1 C1-omega2 C2,
    omega_j=integral_B b_R P_(j,S) dS / integral_B b_R dS.

The denominator, normal, transported profiles and actual area are those of the source-specific state. It is not a discarded spherical row zero. At a state outside this chart its nonzero margin must be separately checked.

## 8. Gauge, true source, and what remains to be solved

The true barycenter functional is ell(h)=Vol(A)^(-1) integral_(boundary A)(x3-z)h dS. With tau_A=e3.nu_A, ell(tau_A)=1. Every uncentered h has the unique decomposition h=X_A+s tau_A, ell(X_A)=0, s=ell(h); the outer velocity is centered by the same s tau_B. Thus (X_A,s) is a coordinate reconstruction of h, not an added control.

The exact identity L(tau_A,tau_B)=M D I, D=partial3-i, yields A_S tau_A=-e_S(DI). The centered source derivative therefore contributes the positive s DI exactly once and reproduces the uncentered equation. At c_sec=0,

    f_true=t_dot(p-q_z)
            +(1-t)(q_z,u u_dot+i q_z chi_dot+z_dot Dq_z).

No extra Q_j rate is legal. If high inversion is known, the two actual conditions are C_S(f_true)=0, including the full high solution inside C_S; the center column cancels in that core by the above identity but remains in coordinate costs. The field derivative is the actual exterior solution P_A[-f_true|A-partial_nuA U X_A]. All tail/core/source couplings remain.

The result supplies a concrete compact-plus-principal structure at the ACTUAL C105 state. It does not prove a uniformly bounded forward collar, nonvanishing symbol, finite-core solvability, q-zero compatibility or nonlinear width/geometry/source budgets on a newly attained larger state region.

First unproved arrow for H1 continuation: prove the actual critical-width collar bound (2), with positive annular slack, on a non-small zero-control continuation beyond the old SECTION. Symbol separation, the complete finite-core source solvability and nonlinear analytic/geometry budgets are additional downstream obligations. The bounded source/core follow-through is recorded separately in SOURCE_CORE_FOLLOWTHROUGH_006.md.

## 9. Dependencies, limitations and reproduction

All math uses the exact staged C095/C105 definitions and full proofs, plus elementary coefficient, Green, compactness and Fourier arguments written here. No public theorem or historical verdict is a black-box premise.

C095 commit d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5:
- analytic_foundations.tex, an:radial-asymptotics; an:variational; an:rotation; an:gauge; an:propagation and complete kernels; an:leibniz with differentiated inputs; an:normal-bounds; an:real-inverse; actual weighted flux.
- infinite_inverse.tex, complete denominator and radial tail; Hilbert completion, exact Q_j.
- central.tex, actual selected local-input section.

C105 commit 277867aac075f0a6a9f4a4e3110963e00f26f08a: PROOF Parts I–IX, especially common retained widths, actual state origin, all normalization factors, reflected products, source center and weighted constant. The carrying state remains conditional on this frozen mathematical dependency chain, whose old certificate is not rerun.

Nearest prior C102 actual multiplier/centered-tail proofs are explicitly compared in PRIOR_COMPARISON.md. Existing index lookup does not certify firstness. There are no new floats, scattering computations, matrix solves, interval sweeps, model descendants, reviewer requests or verifier calls.

Reproduction is analytic: rescale the ACTUAL meridian map as section 2; verify (3)–(7) degree by degree; insert the exact reflected factorization (8); use the Jacobi recurrence and complete norm-convergent multiplier approximation in section 5; include the row shift and finite rows; then check the Fourier factorization. The only new executable calculation is the tiny exact seed Laurent/rational check, not a scattering or numerical near-root calculation.
