# Exact adverse test of coefficient-ratio dominance

AUTHOR, NOT_FRESH_VERIFIED. This is an auxiliary counterexample to an
inference from the displayed coefficient bounds. It is not a solution of
the actual forced recurrence or radiation identity and is not a physical
counterpair. All sums below are whole entire functions, with their finite
heads retained.

## 1. Statement

Fix b>0, tau>0 and d>0. Define

    Phi(z)=sum_(n>=0) z^n/(n!)^3,
    J(z)=sum_(n>=1) z^n/[n(n!)^3],
    A(z)=Phi(tau z)+J(-tau z), W_*(z)=-d J(tau z).

For n>=2, the coefficients satisfy

    a_n=tau^n[1+(-1)^n/n]/(n!)^3>0,
    w_n=-d tau^n/[n(n!)^3]<0,
    w_n/a_n=-d/[n+(-1)^n]=-d/n+O(n^-2).                 (1)

Both A and W_* are nonpolynomial entire functions of exact order 1/3 and
order-1/3 type 3 tau^(1/3). They are in the factorial-cubed class F3 and
have log coefficient magnitudes n log tau-3log(n!)+O(log n).
There is an entire V in F3 with nonnegative, eventually positive Taylor
coefficients and V''=A.

Nevertheless, as r tends to infinity through ALL positive real numbers,

    |r W_*(-r)|/A(-r) -> 0, with A(-r)>0 eventually.      (2)

The bound is exponentially strong on the r^(1/3) scale. It therefore also
holds along every good-radius set for W_* furnished by the full good-radius
theorem. No issue about a zero on a selected circle is used.

More precisely let

    M_*(w)=w exp(bw)W_*(-w)-w exp(-bw)W_*(w),
    E_*(w)=exp(bw)A(-w)+exp(-bw)A(w).

Then E_*(r)>0 eventually and |M_*(r)|/E_*(r)->0. In particular the
coefficient ratio (1), eventual coefficient signs, F3 growth and an
exponential comparison remainder with n!|b_n|<=C b^n do not imply
E_*=o(M_*) along good radii. The complete evenization is included.

## 2. An elementary whole-series negative-axis bound

Write s=x^(1/3) for x>=0. Absolute expansion and integration on two unit
circles give the exact constant-term identity

    Phi(-x)=(2pi)^(-2) integral_0^(2pi) integral_0^(2pi)
       exp(s[e^(i theta)+e^(i phi)-e^(-i(theta+phi))]) dtheta dphi. (3)

Indeed the constant term in the three exponential series has all three
indices equal, giving (-s^3)^n/(n!)^3. Absolute uniform convergence on
the compact torus justifies integrating the full series, not a finite
truncation.

Set u=(theta+phi)/2 and v=(theta-phi)/2. The real part of the bracket is

    cos(theta)+cos(phi)-cos(theta+phi)
       =2cos(u)cos(v)-2cos(u)^2+1
       <=2|cos(u)|-2|cos(u)|^2+1<=3/2.

Consequently

    |Phi(-x)|<=exp((3/2)x^(1/3)).                       (4)

Also the diagonal terms in exp(s)^3 give Phi(x)<=exp(3s).
Termwise integration, justified uniformly at zero by Phi(z)-1=O(z), gives

    J(-x)=integral_0^1 [Phi(-t x)-1]dt/t.               (5)

For x>=1 split at t=1/x. On the first interval
|Phi(-tx)-1|<=C tx, so the integral is bounded. On the second interval,
(4) bounds the integral by [exp(3s/2)+1]log x. Thus

    |J(-x)|<=C(1+log x)exp(3s/2), x>=1.                (6)

This is a complete negative-axis estimate with no asymptotic expansion
or numerical fit.

## 3. A positive lower bound and exact growth

For s>=2 take n=floor(s). The single positive term n in J(s^3) gives

    J(s^3)>=s^(3n)/[n(n!)^3].

Monotonicity of log t implies
log(n!)<=n log n-n+1+log n. Since n<=s<n+1,
n[1+log(s/n)]>=n>=s-1. Hence

    log(s^(3n)/[n(n!)^3])
       >=3n[1+log(s/n)]-4log n-3
       >=3s-4log s-6.

In particular

    J(x)>=exp(-6)x^(-4/3)exp(3x^(1/3)), x>=8.          (7)

Together with J(x)<=Phi(x)<=exp(3x^(1/3)), this proves the exact order
and type of J. The coefficients of A are nonnegative: a_0=1, a_1=0,
and a_n>=tau^n/[2(n!)^3] for n>=2. The same single-term lower bound and
the absolute majorant |A(z)|<=2Phi(tau|z|) prove its exact order/type.
W_* has the order/type of J by its nonzero constant multiplier.

Define V(z)=sum_(n>=0) a_n z^(n+2)/[(n+2)(n+1)]. Then V''=A exactly.
Its coefficients are nonnegative and eventually positive. Replacing n
by n-2 changes the factorial-cubed bound only by a fixed polynomial
factor, absorbed into a larger geometric constant. Thus V belongs to F3.

With x=tau r, (4) and (7) imply for all sufficiently large r

    A(-r)=Phi(-x)+J(x)
          >=(exp(-6)/2)x^(-4/3)exp(3x^(1/3))>0.        (8)

Equations (6) and (8) yield

    |r W_*(-r)|/A(-r)
       <=C r^(7/3)(1+log r)exp(-(3/2)(tau r)^(1/3)) ->0. (9)

The constant may depend on tau,d. Since A has nonnegative coefficients,
A(r)>0. Thus E_*(r)>=exp(br)A(-r). Also
|W_*(r)|<=d exp(3(tau r)^(1/3)). The two terms of M_* give

    |M_*(r)|/E_*(r)
       <=C r^(7/3)(1+log r)exp(-(3/2)(tau r)^(1/3))
                         +C r^(7/3)exp(-2br) ->0.     (10)

This proves every assertion, including the reflected endpoint. For any
fixed p with 1/3<p<1/2, W_* satisfies the previously proved good-radius
hypothesis. That theorem excludes zeros on its selected circles, but
cannot alter (9)--(10), which hold on the full positive ray.

## 4. Compatibility with the displayed three-amplitude Taylor algebra

The countertest can preserve more than the bare ratio (1). Fix the actual
constant inequalities 0<a<b, alpha=a/b, c=alpha^2, A_a<0<A_b, and choose

    tau=b^3/4,
    d=2[1/A_b-alpha^(-3)/A_a]/(1-c)>0,
    c_B=a^2/[b(1-c)], c_A=a/(1-c).

This d is exactly Lambda/[b(1-c)] in the actual W formula. Let the
surrogate V_b be V from Section 3. Define V_a by

    V_a''(z)=alpha^(-3) A(z/alpha),

using zero constant and linear integration terms. If I f(z) denotes the
entire function sum_(n>=1)f_n z^n/n, define

    T_a(z)=(2/a) I(V_a'')(z),
    T_b(z)=[-2A(z)-A_b W_*(z)
                     +(A_b c_A/A_a)T_a(alpha z)]/c_B.  (11)

These are whole F3 functions. They satisfy exactly

    W_*=[-2V_b''-c_B T_b]/A_b+c_A T_a(alpha z)/A_a.     (12)

Put B_n=(n+2)(n+1)[z^(n+2)]V_b=a_n and similarly B_(a,n) for V_a.
For all n>=2,

    B_(a,n)=alpha^(-n-3)B_n,
    [z^n]T_a/B_(a,n)=2/(a n),
    [z^n]T_b/B_n=-2(1-c)/(c b)+2/(c b n)+O(n^-2).     (13)

For the last equality insert (1) in (11). The 1/n coefficient is

    [A_b d+2A_b alpha^(-3)/((1-c)A_a)]/c_B
       =2/[(1-c)c_B]=2/(c b).

Thus the three Taylor estimates I1--I3, the coefficient logarithm I4,
the full amplitude identity W1 and its negative eventual coefficient
sign are all compatible with this countertest. In particular this is not
an objection caused simply by forgetting the inner-radius amplitude.

Even the comparison-factor estimates R2 allow E_* as an E_b term:
choose abstract comparison U_r with U_r''=P_r, D_a=0 and
D_b=Dhat_b+A_b exp(bw), using the same definitions of P_r and Dhat_b.
Then the literal E_b in R1 is exactly E_*, and its added large factor
has n! coefficients A_b b^n, satisfying R2. These choices also retain
the stated leading comparison-coefficient bounds I5. Finite integration
constants can be fixed explicitly; they do not change second derivatives.

None of these surrogate choices has been shown to solve D1 or D2, the
actual radial commutator, or the full wall equations. This construction
does not claim that the FULL R after its Q terms equals E_*. It proves
only that the displayed estimates and exact three-amplitude algebra do
not establish the proposed comparison |E_b|=o(|M|), so that comparison
cannot be used to control full R without further actual structure.

## 5. Precise remaining interface

The actual forced sequence could exclude the oscillatory relative
coefficient perturbation (-1)^n/n used here. Proving such an exclusion
requires additional information from its full recurrence and radiation
identities. An adequate argument might give an actual Mellin/common
carrier representation or sectorial, signed-sum estimates strong enough
to compare all V/T amplitudes with W at a common endpoint. A coefficient
error O(n^-2), an all-circle absolute F3 upper bound, or the nonzero W
good-radius minimum alone supplies none of these assertions.

For the full R, both reflected terms and the complete Q action also
remain obligations. R2 gives only |Drem(+-r)|<=C exp(gamma r); it does
not distinguish the desired positive exponential orientation from its
opposite. An endpoint estimate for one pointwise factor cannot be passed
through Q as if Q were dilation. The exact radial-defect calculation in
the native proof already prevents that simplification.

No theorem here contradicts positive type of the actual source. It gives
a rigorous failure of a proposed sufficient inference, and an explicit
test that a future structural proof must pass.
