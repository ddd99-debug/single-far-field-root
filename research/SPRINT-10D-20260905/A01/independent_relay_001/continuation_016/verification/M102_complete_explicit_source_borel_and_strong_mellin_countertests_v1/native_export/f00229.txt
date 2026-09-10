# Complete proof of the fixed-cutoff tangential counterexample

Status: independent AUTHOR proof; no native or formal verifier was invoked. All functions and both endpoint contributions below are the exact functions being considered. This proof establishes an auxiliary instability statement, not a claim about the actual forced source.

## 1. Coefficients, common germ, and entire functions

Fix b,tau>0 and 0<T<log(2), and write

    q=exp(-T), lambda=exp(-T/2), c=1/sqrt(2).

Thus lambda>c. Define, including n=0,

    epsilon_n=q^n cos(pi n/2),
    a_n=1+integral_0^T exp(-ns) ds+epsilon_n.                 (1)

This has exactly the prescribed form with P(n)=1 and K(s)=1. K belongs to L1(0,T), is analytic at zero, and is nonzero there. In fact it is entire. The error satisfies |epsilon_n|<=q^n.

At n=0, (1) gives a_0=2+T. At n>=1 it gives

    a_n=1+(1-q^n)/n+q^n cos(pi n/2).                        (2)

In particular a_n>=1-q^n>=1-q>0 for n>=1, and |a_n|<=2+T for every n. These estimates do not use a sign assumption on an unspecified error; they verify positivity for this explicit error.

For every fixed 0<S<=T, keep the SAME P=1 and K=1 and set

    epsilon_n^(S)=integral_S^T exp(-ns) ds+epsilon_n.

Since n>=0,

    |epsilon_n^(S)| <= (T-S)exp(-Sn)+exp(-Tn)
                       <= (1+T-S)exp(-Sn).                 (3)

Consequently the counterexample belongs to the same-germ class for all sufficiently small fixed cutoffs simultaneously. No change of kernel or polynomial with S is involved. Equation (2) also shows

    a_n=1+1/n+O(exp(-Tn))  (n>=1),                         (4)

which gives the complete inverse-power expansion 1+1/n: the remainder is O(n^(-N)) for every fixed N.

Define A and F as in the statement. The boundedness of a_n gives convergence of the series for A on every compact set. More explicitly, for x>=0 and s=x^(1/3), the diagonal terms in the product of three series for exp(s) give

    sum_{n>=0} x^n/(n!)^3 <= exp(3x^(1/3)).

Hence

    |A(w)| <= (2+T) exp(3(tau|w|)^(1/3)),
    |F(w)| <= 2(2+T) exp(b|w|+3(tau|w|)^(1/3)).            (5)

F is entire and F(-w)=F(w). The n=0 term is retained, not removed as a harmless convention.

## 2. A self-contained I_0 lemma with the needed complex sector

Let

    I_0(v)=sum_{n>=0} (v^2/4)^n/(n!)^2.

Its integral representation for every complex v is

    I_0(v)=(1/pi) integral_0^pi exp(v cos(theta)) dtheta.   (6)

To verify it, expand exp((v/2)e^(i theta)) exp((v/2)e^(-i theta)). The expansions converge absolutely and uniformly for theta in [0,2pi] on every compact v-set. Integrating eliminates terms with distinct indices and gives I_0(v). The symmetry of cos(theta) converts the normalized integral over [0,2pi] to (6).

It follows immediately that

    |I_0(iu)|<=1 for real u,
    |I_0(v)|<=exp(Re v) if Re v>=0.                        (7)

We also require the uniform asymptotic

    I_0(v)=exp(v)/sqrt(2 pi v) (1+O(|v|^(-1)))             (8)

as |v| tends to infinity in the closed sector |arg v|<=pi/4. The square root in (8) is the principal one.

Here is a direct proof. Put rho=|v|, so Re v>=rho/sqrt(2). Factor exp(v) out of (6). Choose a fixed, sufficiently small h>0 and split the integral at h. On [h,pi], cos(theta)-1<=cos(h)-1<0, so this part of the factored integral is O(exp(-c_1 rho)) for a positive fixed c_1. On [0,h], write

    cos(theta)-1=-theta^2/2+r(theta),
    |r(theta)|<=theta^4/24.

By |exp(u)-1|<=|u|exp(|u|), the difference between the integrand and exp(-v theta^2/2) has modulus at most

    C rho theta^4 exp(-c_2 rho theta^2),

provided h is small enough; this follows from Re v>=rho/sqrt(2). Its integral is O(rho^(-3/2)), by the substitution t=sqrt(rho) theta. Extending the Gaussian integral from [0,h] to [0,infinity) costs an exponentially small error. Finally,

    integral_0^infinity exp(-v theta^2/2) dtheta
      =sqrt(pi/(2v))   (Re v>0).

The latter identity follows first on positive real v from the real Gaussian integral and then throughout Re v>0 by holomorphy and dominated convergence on compact subsets. Thus the factored integral in (6) is

    1/sqrt(2 pi v)+O(rho^(-3/2)),

which proves (8), including uniformity on both sector boundaries. In particular I_0(v) has no zeros there once rho is sufficiently large. This proof also gives (8) on the positive real axis. No numerical asymptotic fitting or unstated Stokes-sector assertion is used.

## 3. Exact Borel transform and justified summation

For H(w)=sum h_N w^N define

    B H(zeta)=sum_{N>=0} N! h_N zeta^(-N-1).

First take H_+(w)=exp(bw)A(-w). Writing N=m+k and using the bound |a_m|<=2+T, the absolute double sum for |zeta|>b is bounded by

    sum_{m,k>=0} (m+k)! tau^m |a_m| b^k
       /[(m!)^3 k! |zeta|^(m+k+1)].

For each m, the binomial-series identity gives

    sum_{k>=0} (m+k)! b^k/[k! |zeta|^(m+k+1)]
      =m!/(|zeta|-b)^(m+1).

The remaining m-sum is bounded by

    (2+T)/(|zeta|-b)
       *sum_{m>=0} [tau/(|zeta|-b)]^m/(m!)^2 < infinity.

Absolute convergence therefore justifies rearrangement of all terms. Performing the signed k-sum instead gives

    B H_+(zeta)=1/(zeta-b)
       *sum_{n>=0} a_n[-tau/(zeta-b)]^n/(n!)^2.            (9)

The same argument with -b gives, for H_-(w)=exp(-bw)A(w),

    B H_-(zeta)=1/(zeta+b)
       *sum_{n>=0} a_n[tau/(zeta+b)]^n/(n!)^2.             (10)

The compact interval integral in (1) can be interchanged with these sums: for any fixed complex u the integrand series is bounded in absolute value by sum |u|^n/(n!)^2, uniformly in s in [0,T].

Introduce the even entire function of v

    D(v)=I_0(v)+integral_0^T I_0(v exp(-s/2)) ds
         +(1/2) I_0(lambda exp(i pi/4)v)
         +(1/2) I_0(lambda exp(-i pi/4)v).                  (11)

The final two terms are exact because

    epsilon_n=(q^n/2)(i^n+(-i)^n).

Equations (9)-(11) become

    B F(zeta)=D(2 sqrt(-tau/(zeta-b)))/(zeta-b)
               +D(2 sqrt(tau/(zeta+b)))/(zeta+b).           (12)

All square-root choices in (12) are immaterial, since D is even. Equivalently each expression is its convergent power series in the squared argument. This also proves that (12) is a single-valued holomorphic continuation to C minus {b,-b}. It agrees with the Borel series on |zeta|>b. In particular every tangential point b+iy with real y!=0 already lies in that convergence region, since |b+iy|>b.

Because b>0, the SECOND term of (12) is holomorphic and bounded in a neighborhood of zeta=b. This assertion applies to the full reflected term, including its Mellin integral, oscillatory error, and n=0 coefficient. The compact interval in (11) permits local uniform convergence and differentiation there.

## 4. The complete exact-Mellin base retains the Phi main term

Remove epsilon_n only, retaining both exponential summands and the full K=1 integral. Denote the resulting function by F_0 and put

    C(v)=I_0(v)+integral_0^T I_0(v exp(-s/2)) ds.

For zeta=b+iy define

    R=2 sqrt(tau/|y|), z=R exp(i sign(y) pi/4).

Then z^2=-4tau/(iy), as required in (12). For 0<=s<=T, every z exp(-s/2) belongs to the sector in (8) and has modulus at least lambda R. The estimate (8), including the nonzero denominator, gives

    |I_0(z exp(-s/2))/I_0(z)|
      <= C_T exp(s/4)
          exp(-Re z [1-exp(-s/2)])                        (13)

for all sufficiently large R, uniformly in s and in the sign of y. For this fixed T, there exists d_T>0 such that 1-exp(-s/2)>=d_T s on [0,T]. Since Re z=R/sqrt(2), integration of (13) gives

    C(z)=I_0(z)(1+O(R^(-1))).                             (14)

The reflected base term is bounded near b, while |I_0(z)/(iy)| grows exponentially by (8). Thus the full base satisfies

    B F_0(b+iy)=I_0(z)/(iy)(1+O(R^(-1))).                 (15)

In particular it is nonzero for all sufficiently small nonzero y, and

    log|B F_0(b+iy)|=R/sqrt(2)+O(log(1/|y|)).              (16)

The argument has retained the exact positive-interval Mellin integral. It has not silently replaced the entire base by P alone.

## 5. Exact rotated error and the new leading asymptotic

Set t=lambda R. If y>0, the two rotated arguments in (11) are it and t, respectively. If y<0 they are t and -it. Since I_0 is even, in BOTH cases the sum of the error terms is exactly

    (1/2)[I_0(t)+I_0(it)].                                (17)

The second term is bounded in modulus by 1, by (7). In contrast (8) on the positive real axis gives

    I_0(t)=exp(t)/sqrt(2 pi t)(1+O(t^(-1))).              (18)

The base terms admit the simple complete upper bound

    |C(z)| <= (1+T) exp(R/sqrt(2)),                       (19)

by (7), without any assumption on cancellation inside C. Let J(y) be the complete reflected term of (12), which is bounded near y=0. Equations (12) and (17) yield the EXACT expression

    B F(b+iy)=1/(iy)[C(z)+(1/2)I_0(t)+(1/2)I_0(it)]
                 +J(y).                                 (20)

Put kappa=lambda-1/sqrt(2)>0. By (18)-(20), the ratios to I_0(t)/(2iy) of the C(z), I_0(it), and J(y) contributions are, respectively,

    O(sqrt(R) exp(-kappa R)),
    O(sqrt(R) exp(-lambda R)),
    O(|y| sqrt(R) exp(-lambda R)).

All constants are uniform for the two signs of y. Therefore

    B F(b+iy)=I_0(lambda R)/(2iy)
                 [1+O(sqrt(R)exp(-kappa R))].             (21)

Combining (21) with (18) proves

    B F(b+iy)=exp(lambda R)/(2iy sqrt(2 pi lambda R))
                 (1+O(R^(-1))).                         (22)

The main term in (22) is nonzero. The error tends to zero in complex modulus, so taking logarithms of moduli is justified for all sufficiently small nonzero y:

    log|B F(b+iy)|=lambda R-log|y|
       -(1/2)log(2 pi lambda R)-log(2)+O(R^(-1)).          (23)

Since sqrt(|y|) R=2sqrt(tau), equations (16) and (23) prove both limits in the statement. Equations (15) and (22), or just their modulus bounds, prove |B F_0/B F|->0. This demonstrates failure of the proposed base relative main term and its exact logarithmic constant. It demonstrates no failure of a weaker positive lower bound: the present function grows more strongly.

For the explicit admissible value T=log(3/2), q=2/3 and lambda=sqrt(2/3), the new limit is sqrt(8tau/3). The phases cos(pi n/2) are exactly 1,0,-1,0 cyclically. No floating-point decision enters the example.

## 6. Reflection, parity, and arbitrary finite heads

The whole reflected term was bounded in Section 3, and its contribution was estimated explicitly in (20)-(21). Evenness of F implies that only even Taylor coefficients occur. On |zeta|>b the Borel series consequently obeys

    B F(-zeta)=-B F(zeta).

By the explicit continuation (12), this identity holds away from the two endpoints. In particular

    B F(-b+iy)=-B F(b-iy),                                (24)

so the opposite endpoint has the same modulus growth. This reflection identity does not discard either summand of F.

For completeness, change arbitrarily finitely many coefficients a_n, say for 0<=n<=N. If the changes are d_n, the corresponding Borel change is exactly

    sum_{n=0}^N [tau^n d_n/(n!)^2]
       [(-1)^n/(zeta-b)^(n+1)+1/(zeta+b)^(n+1)].          (25)

Near b this is O(|y|^(-N-1)), and therefore is negligible relative to either exponential main term (15) or (22). Such finite modifications can also be absorbed in a new error bound C exp(-Tn), since only finitely many constants exp(Tn)|d_n| have been added. The original example does not require these modifications; its full n=0 value was already fixed and used.

## 7. The precise cutoff boundary and the first open arrow

For this complementary estimate let T_*>0 be an arbitrary fixed cutoff, independently of the counterexample parameter T. Consider an error sequence eta_n with |eta_n|<=C exp(-T_* n), and let its contribution to A be sum tau^n eta_n w^n/(n!)^3. The same exact computation (9) gives, on zeta=b+iy,

    |B(exp(bw) A_eta(-w))(b+iy)|
       <= C/|y| * sum [tau exp(-T_*)/|y|]^n/(n!)^2
       = C/|y| I_0(exp(-T_*/2)R).                        (26)

Its reflected contribution is holomorphic and bounded near b. The proof of (15) for P=K=1 works for any fixed finite cutoff T_*, since Section 4 needs only exp(-T_*/2)>0. The positive-axis asymptotic and that base formula show that the ratio of the bound in (26) to the modulus of the base main term is at most a constant times

    exp((exp(-T_*/2)-1/sqrt(2))R).                        (27)

Thus for this base P=K=1, T_*>log(2) is a sufficient gap for every such error to be exponentially negligible. At smaller cutoffs the bound alone is insufficient, and our counterexample with T_*=T attains its larger exponential scale, with the exact factor 1/2 in (21). No conclusion at equality T_*=log(2) is asserted.

The strengthened small-cutoff statement (3) is essential: the example already has a common nonzero analytic germ for ALL 0<S<=T. Nevertheless those cutoffs cannot be made arbitrarily deep with this prescribed kernel. Indeed, if S>T and P=K=1 are kept, the necessarily remaining error for n>=1 would be

    eta_n^(S)=q^n cos(pi n/2)-q^n/n+exp(-Sn)/n.            (28)

For n divisible by 4 and n>=2, (28) is at least q^n/2. It is therefore not O(exp(-Sn)). This proves the claimed distinction for the fixed kernel in the example. We make no unproved assertion classifying alternative kernels that are only locally analytic and may change away from zero.

The example is consistent with every theorem concerning an exact positive-interval Mellin representation without arbitrary remainder. Its error uses the two complex multiplicative weights iq and -iq, although its sequence a_n is real and positive. Positivity of a_n therefore does not remove this obstruction. The example also does not challenge a theorem about a single carrier exp(gamma w)G(w) under that theorem's different hypotheses.

For an actual-source application, the missing arrow is control of the complete complex-sector Borel error, a valid representation with a sufficiently deep cutoff, or another direct noncancellation argument. Neither a common analytic germ at all sufficiently small cutoffs nor a complete inverse-power coefficient expansion establishes the claimed relative leading term here. Whether the stated assumptions alone imply a weaker universal positive-growth lower bound remains outside this proof. No conclusion about actual Psi_1, a physical family, or the original inverse-obstacle endpoint follows from this counterexample.
