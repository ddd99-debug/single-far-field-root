# Independent audit: Lemma 2 and Propositions 3–4

Run: `20260910T133241Z_e83e41a12cd7`.
RH_MODE=AUDIT_RH. Allowed history: the supplied current mathematical packet only. Requested mathematical role: gpt-6-astra / ultra, inherited; effective backend identity is not independently verified. These notes do not issue a final verdict or promote project state. Lemma 1 and the exact computational certificate are being reconstructed separately by the parent verifier.

## Scope, hypotheses, and order of checking

I checked the supplied Lemma 2, Proposition 3, and Proposition 4 in their written order, and then checked the differentiated version of the Lemma 2 estimate needed in Proposition 5. The fixed inputs are the first two positive zeros a<b of j1, their elementary enclosures 4<a<9/2 and 77/10<b<8, alpha=a/b<3/5, c=alpha^2, beta=b^2/a, and the explicitly normalized j,y,h and Legendre polynomials. The later arguments in this subset are conditional on Lemma 1's actual bounded solution, recurrence (3), and estimates (6)–(7). No numerical diagnostics, prior verdict, or external asymptotic theorem was used.

No critical error or mathematical gap was found in this subset. Details below reconstruct the potentially delicate deductions rather than relying on a summary of the author argument.

## Lemma 2: normalized regular radial series

Write the normalized j series as 1-w plus its remaining terms, with w=r^2/[2(2l+3)]. Its mth absolute term is bounded by w^m/m!, since every subsequent odd denominator is at least 2l+3. The tail from m=2 is therefore at most w^2 exp(w)/2, exactly as asserted. The difference between w and r^2/(4l) is at most 24/l^2 for r<=8. For l>=128, w<=1/8 and exp(w)<2, so an explicit uniform bound of 280/l^2 suffices for the remainder in 1-r^2/(4l). Thus (9)'s j estimate is an actual all-integer estimate, not a formal expansion.

## Lemma 2: reversed Hankel product and explicit remainder

Reversing the supplied exact finite Hankel polynomial gives exactly

    h_l(r)=-i B_l r^(-l-1) e^(ir) sum_(s=0)^l a_(l,s)(-ir)^s/s!,
    a_(l,s)=prod_(v=0)^(s-1)(1-v/l)/(1-v/(2l)).

The normalization at s=0 and the factor (-i)^s are correct. To verify (12), for s^2<=l set u_v=v/(2l-v), U=sum u_v, and A=s(s-1)/(4l). Then 0<=u_v<=v/l, U<=s(s-1)/(2l)<=1/2, and

    |U-A| <= sum v^2/(2l^2) <= s^3/(2l^2).
    |prod(1-u_v)-1+U| <= U^2 exp(U)/2.

Their sum is bounded by 10(1+s)^4/l^2 with considerable room. For s^2>l, the product is in [0,1], so the absolute error is at most 1+s^2/(4l). Since s^2/l>1, this is at most (5/4)s^4/l^2, hence less than the stated bound. If s>l, put a_(l,s)=0; the same second argument applies. This verifies the omitted exponential-series terms as well as the finite polynomial terms.

The absolute error after summation is

    (10/l^2) sum_(s>=0)(1+s)^4 r^s/s!
    = (10 e^r/l^2)(r^4+10r^3+25r^2+15r+1).

The polynomial in (13) is exactly the fourth shifted Poisson moment. Summing the two retained terms gives

    sum [1-s(s-1)/(4l)](-ir)^s/s!
    = e^(-ir)(1+r^2/(4l)).

Multiplication by e^(ir) has modulus one for real r, so (13) is valid as written. Taking the imaginary part of h gives the asserted y estimate. All bounds are uniform on [a,b]. For example, using e<3, the uniform error constant in (13) can be taken to be 720000000 for all l>=1 and r<=8. This is deliberately generous; it shows that the eventual quotient denominators can be bounded away from zero using an explicit finite threshold such as l>=1000000 before increasing constants for subsequent operations. No sharp threshold is needed for a sufficiently-large-degree assertion.

## Lemma 2: nonzero y, signs, and quotient expansions

From (6), |j_l(r)/h_l(r)|<=epsilon_l<1 on 0<r<=8 for l>=128. Thus y_l(r)^2=|h_l(r)|^2-j_l(r)^2>0 throughout that connected interval. Its negative small-r sign follows from the finite recurrence/leading term, so y_l(r)<0 there. This establishes that Q_l is defined and positive.

In terms of the modulus q ratio, the y ratio satisfies

    Q_(l+2)/Q_l <= |q_(l+2)/q_l|/(1-epsilon_128^2).

The supplied strict bound |q_(l+2)/q_l|<18/25 and the exact tiny epsilon_128 bound leave sufficient room below 3/4. This inference does not identify y with h; it explicitly controls the distinction.

Quotient expansion of the two normalized y factors yields Q_l=alpha^(l+1)[1+(b^2-a^2)/(4l)+O(l^-2)]. The ratio of this expansion at l+2 and l has no 1/l term, giving Q_(l+2)/Q_l=c[1+O(l^-2)]. Independent uniform O(l^-2) bounds at the two degrees are sufficient; a bound on their discrete derivative is not required.

Finally,

    eta_l(r)=-r^(2l+1)/[B_l(2l+1)!!] [1+O(l^-1)].

Subtracting its a and b values gives (10). The a contribution is smaller by alpha^(2l+1), which is dominated by every inverse power. Consequently theta_l has the displayed positive leading factor and is positive in every sufficiently large integer degree.

## Proposition 3: actual forcing and actual infinite solution

The recurrence estimate (16) uses only boundedness of the actual x and (7). Relative to beta^(l-2)/(2l-3)!!, its right side is superpolynomially small: the epsilon_(l-2) denominator contains two double factorials, while the leading x scale contains only one. No numerical bound on M is needed for this asymptotic conclusion; M is a fixed finite constant.

The exact q/Q identity shows that replacing q by Q in the forcing introduces only a double-factorial-small relative error. In the principal forcing,

    j_l(b)/Q_l = (b/a) beta^l/(2l+1)!!
                [1-(2b^2-a^2)/(4l)+O(l^-2)].

Here Q_l j_l(a)/j_l(b)=O(alpha^(2l+1)), G_(l+2)/G_l=O(l^-2), and

    d_l=-(1-c)Q_l[1+O(l^-2)]

up to the negligible radiation correction. These give exactly (17), including C_a=(b/a)/[2(1-c)] and its minus sign. Since (-i)^(l-2)=-(-i)^l, f_(l-2) has the positive phase in (14). The ratio f_l/f_(l-2)=O(l^-2), and replacing 1/(l-2) by 1/l costs O(l^-2). Substitution into (16) therefore gives the precise relative correction in (14) for all sufficiently large integer degrees.

The radial ratio is

    h_l(r)/h_l(a)=(a/r)^(l+1)
       [1+(r^2-a^2)/(4l)+O(l^-2)].

Multiplying (14) by it gives C_r=C_a a^3/r^3=b a^2/[2r^3(1-c)] and gamma_r=b^2/r. The first correction combines to -(2b^2-r^2)/(4l), as in (15). The leading coefficient is nonzero and the uniform relative error tends to zero, so an eventual lower bound in each integer degree follows.

## Proposition 4: exact radiation identities and cubic factorial remainder

The identities (24) are algebraically exact. In particular,

    q-Q=-Q theta/(eta+i),
    delta=2i Q theta/(1+eta^2).

With d=-(1-c)Q[1+O(l^-2)], these give

    p_l=-2i kappa_l theta_l/(1-c)[1+O(l^-2)].

For f-f0, a common denominator calculation controls the denominator change by O(Q_l theta_l) and the numerator change by O(Q_l theta_l j_l(a)). The latter is smaller than O(theta_l j_l(b)); the l+2 terms are smaller still. Since the principal comparison numerator is bounded below by a fixed positive multiple of j_l(b), this proves |f_l-f0_l|<=C theta_l |f0_l| without circularly assuming the desired radiation remainder.

Subtracting the exact comparison definition from recurrence (3) gives (26) with the displayed signs. Theta_l is bounded by C K^l/(l!)^2, while f0_l and actual x_l have factorial bounds. Fixed shifts and polynomial factors can be absorbed in K. Each term in (26) is therefore bounded by C K^l/(l!)^3. The finitely many degrees below the comparison cutoff can be absorbed in C, proving (19) for the complete sequence.

Only after that bound is proved does it imply x_l/x0_l=1+o(l^-N) for every fixed N, using the established nonzero leading asymptotic for x0_l. Thus there is no circular assumption of the leading radiation term.

Put j=l-2. The leading summand in (26) is p_j x_j. The precise relative comparisons are:

* (f_j-f0_j)/(p_j x0_j)=O(j^-3), using f0_j/x0_j=O(j^-2) and |p_j| comparable to j theta_j.
* The analogous forcing error at j+2 is smaller.
* Each term (t_j-p_(j+2))x_(j+2), divided by p_j x0_j, is O(j^-6), using theta_(j+2)/theta_j=O(j^-4) and x_(j+2)/x0_j=O(j^-2).
* The final t_(j+2)x_(j+4) term is smaller again.
* Replacing x_j by x0_j has a relative error smaller than every inverse power, by (19).

Together with the relative O(j^-2) estimate for p_j, these comparisons prove (20). Substituting theta_j and x0_j gives exactly the three double factorials (2l-7)!!, (2l-5)!!, and (2l-3)!! in H_l. The phase is +i(-i)^l because the factor -2i is multiplied by (-i)^(l-2)=-(-i)^l. Thus H_l is positive and (21) is a nonzero complex leading term.

## Proposition 4: propagation to a fixed radius

Equation (28) follows from the same exact quotient identity as (24). Uniformly for r in [a,b], |eta_l(a)-eta_l(r)|<=C theta_l, by the normalized radial estimates and b-dominance. The extra radial-replacement contribution has size

    C (a/r)^(l+1) theta_l |x0_l|.

Dividing this by the propagated leading radiation term, whose scale is (a/r)^(l+1) l theta_(l-2)|x0_(l-2)|, yields O(l^-7). The two ingredients are theta_l/theta_(l-2)=O(l^-4) and x0_l/x0_(l-2)=O(l^-2), with a further 1/l from kappa_(l-2). Thus the second term cannot cancel the leading term. The ordinary radial ratio contributes the stated factor (a/r)^(l+1)[1+O(l^-1)]. The cubic-factorial bound remains valid after geometric rescaling.

## Proposition 4: entire upper growth bound

Let D_l(r)=X_l(r)-X0_l(r). From the double-factorial identities and elementary log(l!) estimates,

    log[H_l(a/r)^(l+1)]
       =l log(b^4/(8r))-3 log(l!)+O(log l).

In particular there are fixed constants C,D such that

    |D_l(r)| <= C l^D [b^4/(8r)]^l/(l!)^3

for all sufficiently large l. The finite head is a polynomial. Cauchy's derivative estimate with radius one and the supplied Legendre integral bound give

    |P_l''(z)| <= 2 [R+1+sqrt(1+(R+1)^2)]^l, |z|=R.

This proves locally uniform convergence and hence entirety. It also supplies the claimed upper type. To make the summation fully explicit, absorb l^D into C_epsilon(1+epsilon)^l and use

    sum_(l>=0) T^l/(l!)^3 <= exp(3 T^(1/3)), T>=0,

which follows from (3l)!/(l!)^3<=3^(3l). Since the angular base is 2R+O(1), the resulting limsup is at most 3[(1+epsilon)b^4/(4r)]^(1/3). Letting epsilon decrease to zero gives the asserted upper constant. This is an alternative explicit justification of the author's majorant/saddle summation, with the same exact constant and no new hypothesis.

## Proposition 4: directional lower growth and no infinite cancellation

Every nonzero monomial of (-i)^l P_l''(iR) has negative real sign for R>0. Indeed, a Legendre monomial with index k has sign (-1)^k and degree l-2k; after two derivatives its phase is

    (-1)^k (-i)^l i^(l-2k-2)=-1.

The leading coefficient of P_l'' is exactly (2l-1)!!/(l-2)!. Write the established coefficient asymptotic as

    D_l(r)=i(-i)^l H_l(a/r)^(l+1)(1+epsilon_l),
    |epsilon_l|<=C/l.

For every sufficiently large l, Re(1+epsilon_l)>=1/2. Thus all the corresponding terms D_l(r)P_l''(iR) have strictly negative imaginary parts, uniformly in R>0. Absolute convergence permits summing these inequalities. The entire infinite tail therefore cannot cancel a selected tail summand in that imaginary component.

Choose the integer l_R nearest to [b^4 R/(4r)]^(1/3). It lies beyond the fixed sign threshold for large R, and the leading monomial alone yields

    log |Im[D_(l_R)(r)P_(l_R)''(iR)]|
      >=3[b^4 R/(4r)]^(1/3)+O(log R).

The missing power R^-2 from taking two derivatives contributes only -2 log R. The log of the Legendre leading coefficient is l log 2+O(log l), and the all-degree coefficient estimate ensures that the nearest integer saddle degree is available. The finite head is polynomial in R and is eventually negligible compared with this positive exponential scale. Hence it cannot cancel the lower bound either. This proves the directional limit for log|R_r(iR)|/R^(1/3), as well as the matching lower maximum-modulus type. The positive type implies nonpolynomiality and exact order 1/3.

## Differentiated remainder needed in Proposition 5

The remainder can be differentiated before taking asymptotics. Set

    T_l(r)=e^(ir) sum_(s>=0) a_(l,s)(-ir)^s/s!
           =1+r^2/(4l)+E_l(r),

where a_(l,s)=0 for s>l. Apply (12) termwise to the difference from the two explicitly summed terms. The derivative series is absolutely uniformly dominated on [a,b], and

    |E_l'(r)| <= (10 e^r/l^2)(2r^4+24r^3+80r^2+80r+17).

The additional polynomial comes from differentiating the exponential factor and the fourth-moment sum. Thus both E_l and E_l' are uniformly O(l^-2). An explicit crude derivative constant is 1800000000 for r<=8. Since T_l is bounded away from zero beyond a finite threshold,

    h_l'/h_l=-(l+1)/r+T_l'/T_l
            =-(l+1)/r+r/(2l)+O(l^-2).

This establishes the derivative estimate by a controlled derivative of the finite sum and its majorant; it does not differentiate an unspecified bare O-term. Subtracting the expansions at n+2 and n and using conjugation gives lambda_(n+2)-conjugate(lambda_n)=-2/r+O(n^-2), with the small imaginary part consistent with the exact Wronskian formula.

## Findings and reproducibility

This mathematical reconstruction is reproducible directly from the displayed products, series, factorial identities, and inequalities above; no executable calculation or external-paper theorem is a premise of these notes. There are no detected errors or gaps to report in the delegated subset. This conclusion remains conditional on the separate exact audit of Lemma 1 and does not certify Proposition 5 or Proposition 6, QTAIL, or the original obstacle problem. The user's stated nonlinear open arrow is not addressed by the order-1/3 result.
