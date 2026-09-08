# Complete ideal cubic-sector Watson statement

Fix chi,gamma>0 and epsilon in (0,pi). Let

    F(X)=sum_{n>=0} X^n/[n!(1/2)_n(3/2)_n], theta=X d/dX,
    A=1/(4 sqrt(3)), w=X^(1/3), |arg X|<=pi-epsilon,

where w is the principal cube root. Then for every fixed integer m>=0,

    theta^m F=A exp(3w)w^(m-1)
        [1+(-5/36+m(m-3)/6)/w+O(|w|^-2)].

Every fixed jth derivative in w of each normalized remainder is
O(|w|^(-2-j)), uniformly on that closed sector. In particular
theta^3 F/theta^4 F=1/w+O(|w|^-2), and, writing

    P_W(theta)=2theta^4-(7/2)theta^2+(3/2)theta,
    P_Q(theta)=4theta^4-4theta^3-theta^2+theta,

one has P_Q F/P_W F=2[1-1/w+O(|w|^-2)].

Let P_l be the Legendre polynomial normalized by P_l(1)=1, let
D_l=(2l-1)!!, d_l=l(l-1)/(2(2l+1)), and set

    g_l=gamma d_(l-2) chi^(3(l-2))/(D_(l-3)D_(l-2)D_(l-1)), l>=4,
    K_sigma(t)=sum_{l>=4}(-i)^l g_l sigma^l P_l''(t),
    X_sigma=-i chi^3 sigma t/4, w_sigma=X_sigma^(1/3).

For every fixed delta in (0,1), uniformly for sigma in [delta,1] and
|arg X_1|<=pi-epsilon as |t| tends to infinity, the complete entire
angular kernel satisfies

    K_sigma=-2 gamma sigma^2 A exp(3w_sigma)w_sigma^3
                [1+19/(36w_sigma)+O(|w_sigma|^-2)].

Its principal Taylor comparison is -gamma sigma^2 P_W(theta)F(X_sigma);
their ratio is 1+O(|w_sigma|^-5). Neither denominator vanishes for
sufficiently large |t| on the stated sector. Applying (t d/dt)^m to K
replaces its displayed power 3 by m+3 and its first correction by
19/36+m(m+5)/6. The normalized remainders have the derivative bounds
above; fixed ordinary derivatives satisfy K_sigma^(m)/K_sigma=O(|t|^(-2m/3)).

The same complete angular kernels obey

    K_sigma/K_1=sigma^3 exp(3w_1(sigma^(1/3)-1))
      [1+19/(36w_1)(sigma^(-1/3)-1)+O(|w_1|^-2)],

and hence |K_sigma/K_1|<=C exp(-c |t|^(1/3)(1-sigma)) and
|K_1|>=c |w_1|^3 exp(3 Re w_1). Constants can depend on the fixed
sector, delta, chi, gamma. These assertions hold for every such fixed
delta; none asserts uniformity as delta tends to zero. Reflection
K#(t)=K(-t) uses X_sigma=+i chi^3 sigma t/4 and the same sector rule.

Here is a precise localized-symbol consequence. Suppose real c_l obey,
for every sufficiently small fixed delta>0,

    c_l/g_l=integral_[delta,1] sigma^l dmu_delta(sigma)+O_delta(delta^l),

where mu_delta is a finite signed measure of the form delta_1 plus
rho(sigma)d sigma in a fixed neighborhood of 1, with rho of class C^1
and independent of the cutoff there. Its remaining measure is supported
a positive distance below 1. With an arbitrary fixed angular polynomial
added, let W(t)=sum_{l>=4}(-i)^l c_l P_l''(t). Then

    W/K_1=1+rho(1)/w_1+O(|w_1|^-2).

All fixed derivatives of the normalized remainder have the preceding
Cauchy bounds. An added entire function bounded globally by
C exp(A_0(1+|t|)^p), with 0<=p<1/3, does not change this conclusion.
W (with this addition) has a global bound C(1+|t|)^M exp(A_1(1+|t|)^(1/3)),
is eventually zero-free on every stated closed sector, and obeys
W'/W=O(|t|^-2/3) there, also on a slightly larger sector when the
smaller one is fixed in advance.

All conclusions are proved by exact compact beta integrals and uniform
complex endpoint estimates, including the whole angular error. The
finite Fraction check is only an algebraic countercheck. The theorem
does not claim completed actual N noncancellation, an outgoing shape
family, or a counterexample/proof for the original obstacle problem.
