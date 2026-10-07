# 005 — explicit all-tail obligation for the SAME quadratic source test

This continues 003–004. It is a seed/OLD-domain consequence of the actual C095 tail and C111 complete inverse. It supplies a conservative norm majorant, not a signed enclosure or a new-family estimate. No scan, finite physical truncation or numerical calculation is performed.

## 1. Exact scalar data and first-response envelopes

Restrict the finite certificate substitutions in this document to their exact u interval I=[2/25,9/100], v=1/10, q=a/b. The scalar a,b,gamma,alpha,beta,zeta and full first field are exactly those of 003. H_l denotes outgoing Hankel here; write Hbound for an upper bound on the entire inner-speed coefficient supremum.

Let Vplane=Dstar^-1 P_ge3 r(e^(-i chi)f_plane), with the actual scalar plane load from C095, and set

    Vbound >= ||Vplane||_infinity,
    Hbound=8 Vbound.

C111's two-sided full inverse gives ||h_A||_infinity<=Hbound. Vbound can be defined without a scan by a finite head envelope and the COMPLETE plane tail; each phase combination costs at most2, and changing D(u) to Dstar in the tail costs less than2. For example, take the maximum of the finitely many exact absolute coefficient upper bounds at n<35 and 4 G35, where

    G_l=20000*70^l/(2l-1)!!,
    rho_l=16*7^(2l+1)/[(2l+1)!!(2l-1)!!].

No numerical value of that finite maximum is asserted here. Bounds for its head are explicit finite expressions in the exact seed radial data, using |u|<=.09, |cos chi|,|sin chi|<=1 and old nonzero denominators, not unknown nonlinear fields.

In the ORIGINAL varying-D(u) tail equation the diagonal is1, full forward row sum is<.04, backward sum<=20 rho_l, and each phase-column load is<=G_l. The tail-supremum argument from C095 therefore gives, for l>=35,

    |h_A,l| <= A_l := [2 G_l+20 rho_l Hbound]/.96.       (T1)

Use A_l=Hbound for l<35. This keeps every backward contribution. It does not discard the source peak near degree35 or claim a two-sided tail from a one-sided output estimate.

Write g_l=(a0 h_A)_l. Multiplication by P3 has precisely the four coefficients and column sum1 proved in C095. Thus for l>=38,

    |g_l| <= J_l := |gamma|[A_l+|zeta|
                      (A_(l-3)+A_(l-1)+A_(l+1)+A_(l+3))]. (T2)

For the finitely many lower indices use the same actual multiplication coefficients (or the safe bound |gamma|(1+4|zeta|)Hbound). There is no freely selected source.

At the seed R(zeta times real)=0. Thus the control mismatch contributes zero to the real outer recovery, although it is essential in the LOW imaginary rows and in w_a,w_b. With |alpha|>.2 and |u|/v<=.9, the complete plane bound and |E_l|<=6q^(l+1) give, for l>=38,

    |h_B,l| <= 9.5[16 b^l/(2l-1)!!+6q^(l+1)J_l].     (T3)

This bounds the SAME h_B of 003, not a new outer-obstacle field.

## 2. Both full normal-derivative tails

For x=a,b and l>=33 the radial bounds at l,l-1 imply

    |H_l'(x)/H_l(x)| <= D_l(x):=(l+1)/x+6x/(2l-1).    (T4)

Proof: H_l'=H_(l-1)-(l+1)H_l/x. The old bounds give |H_(l-1)|<3(2l-3)!!x^-l and |H_l|>=.5(2l-1)!!x^(-l-1). The tiny j/y ratio is included in the factor3. All low indices are finite, with nonzero real Hankel denominators.

For l>=38 the incident v_l in 003 has modulus2l+1 because only the actual plane remains at these degrees. Define Eprime_l=6q^(l+1)D_l(b). From J3,

    |w_a,l| <= 2(2l+1)a^(l-1)/(2l-1)!!+D_l(a)J_l,   (T5)

    |w_b,l| <= (2l+1){
            2 b^(l-1)[l+b^2/(2l+3)]/(2l+1)!!
                 +Eprime_l*2 a^l/(2l+1)!!}
                                  +Eprime_l J_l.      (T6)

The regular derivative bound in T6 follows from j_l'=l j_l/x-j_(l+1), with BOTH terms retained. For l<38 use the exact J3 and the two actual control coefficients. C111 supplies |d0,j|<2000 on I, so this is a finite bound from the same full source. No control is set to zero.

T1–T6 decay faster than any fixed exponential after multiplication by any fixed power of l. They justify all product sums below and all first-field derivatives on the stated seed walls. Factorial tails may be summed by their actual successive-ratio bound after a sufficiently late index; before that index every finite term must be retained. Nothing here asserts that an arbitrary convenient cutoff is already in the decreasing regime.

## 3. Product tails without an unsupported Gaunt-positivity assumption

For a coefficient sequence f define

    A_(R,2)(f)=sum_(j>=0)(j+1)^2 R^j |f_j|,
    A_(R,2)^(>m)(f)=sum_(j>m)(j+1)^2 R^j |f_j|,

for R>=1. If N>=1, m=floor((N-1)/2), put

    P_(N,R)(f,g)=A_(R,2)^(>m)(f) A_(R,2)(g)
                         +A_(R,2)(f) A_(R,2)^(>m)(g).

Then

    sum_(l>=N) R^l |(fg)_l| <= P_(N,R)(f,g).         (T7)

Proof: the coefficient of P_l in P_j P_k is (2l+1)/2 times its triple integral. It is zero if l>j+k by polynomial degree/Legendre orthogonality, and its absolute value is at most2l+1 since |P_n|<=1 on [-1,1]. Hence the sum of its absolute weighted coefficients is at most R^(j+k)(j+k+1)^2 <=R^(j+k)(j+1)^2(k+1)^2. For j+k>=N at least one of j,k exceeds m. Absolute convergence from T1–T6 justifies rearrangement. This proves T7 without replacing any actual coefficient by a new field.

## 4. Normalized full quadratic-source tail

Set R=1/q and K_B=|alpha|+|beta zeta|R^3. The exact column-sum1 bound for multiplication by P3 gives

    ||P_geN(P3 f)||_(ell1_R) <= R^3 ||P_ge(N-3)f||_(ell1_R).

For N>=38, split B_lambda of 003 into E0 Ainner+Douter. The full radial tail gives

    ||P_geN E0 Ainner||_(ell1_R)
                          <=6q ||P_geN Ainner||_(ell1_1).

This cancels the full radial weight on propagated inner terms only; it does not erase the reciprocal-radius weight on the separate outer products. Applying T7 yields

    TailB_N :=
      6q{(2|gamma|/a)(1+|zeta|) P_(N-3,1)(h_A,h_A)
                                  +2P_(N,1)(h_A,w_a)}
          +2P_(N,R)(h_B,w_b)+(2/b)K_B P_(N-3,R)(h_B,h_B),

    ||P_geN B_lambda||_(ell1_R) <= TailB_N.            (T8)

The scalar projection r2=Im(conj(B0)B_lambda)/gamma shifts degree by at most3. Since Dstar_n>.049q^(n+1) in absolute value, for the EXACT normalized quadratic load V2 in 004,

    sup_(n>=N) |V2_n|
                  <= [q^2 K_B/(.049 |gamma|)] TailB_N. (T9)

Indeed V2_n=(r2)_(n+3)/Dstar_n, so the inverse radial factor is q^2 R^(n+3)/.049. The low-degree polynomial projection costs K_B and lowers the relevant B-tail threshold from N+3 to N. Every term of T8 is bounded by the actual first-response envelopes T1–T6 and finitely many source/radial head bounds. T9 is a complete source-specific tail inequality, not a numerical signed enclosure.

## 5. What this does and does not pay

T9 provides a concrete all-tail term for the SAME signed calculation S1 of 004. It does not enclose its finite signed head n_b dot(Psi V2-P_12 r2), the actual n_b, or the positive-t remainder. Substituting these conservative absolute bounds for the entire signed head would discard cancellation and yields only an unsigned local estimate. No comparison showing an improvement over C111's existing B_t margin has been obtained.

This is therefore OLD_SEED_TAIL_REUSE applied to a specified quadratic forcing, with no numerical radius/time and no actual state increment. It cannot be exported to changed walls by keeping the seed E_l or finite band. A new-region family still requires its own full real response, nonlinear recovery and cumulative budgets. CB/SC and the original-p endpoint are unchanged.

Reproduction: use the exact first-field formulas J1–J3 of003; apply the original complete tail equation, radial recurrences and Legendre orthogonality as written; then follow T7–T9. No external theorem, external search, code execution, numerical sweep or service call supplies the inequality.
