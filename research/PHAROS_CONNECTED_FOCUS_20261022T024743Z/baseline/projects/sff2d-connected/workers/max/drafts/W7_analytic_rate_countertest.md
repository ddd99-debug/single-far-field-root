# What the analytic propagation estimate cannot improve by itself

Status: written diagnostic construction, UNVERIFIED. These are not actual
scattering sources. They test only a proposed improvement of the analytic
propagation estimate in W7_analytic_cap_tail.md.

Take even integers N>=2, set p(theta)=(1+cos(theta))/2, and define the
trigonometric polynomial

    A_N(theta)=sum_(j=N/2)^N binomial(N,j)
                            p(theta)^j (1-p(theta))^(N-j),
    w_N(theta)=A_N(theta) exp(iN theta),
    W_N(theta)=(Re w_N(theta),Im w_N(theta))^T.

On the real circle, 0<=A_N<=1. On the fixed arc E_- where cos(theta)<=-7/8,
one has p<=1/16. For each summand j>=N/2, p^j<=4^(-N), and
(1-p)^(N-j)<=1. Summing the binomial coefficients gives

    A_N<=2^(-N) on E_-.

On the fixed arc E_+ where cos(theta)>=7/8, one has 1-p<=1/16. Apply the
same estimate to the complementary binomial sum j<N/2 to obtain

    A_N>=1-2^(-N) on E_+.

For every unit real phase b, integral_(E_+) (b.W_N)^2 is bounded below
by a positive constant independent of N for sufficiently large N. Indeed
replace A_N^2 by one at an error O(2^(-N)); then the square of the sine
or cosine with an arbitrary phase has integral |E_+|/2+O(1/N), uniformly
in that phase. The real-axis norm also satisfies |w_N|<=1 everywhere.

On any fixed complex strip |Im theta|<eta, both p and 1-p have bounded
moduli. The binomial theorem in absolute value gives

    |A_N(theta)| <= (|p(theta)|+|1-p(theta)|)^N <= C_eta^N.

Also |exp(iN theta)|<=exp(N eta). Thus w_N and the holomorphic extensions
of each real phase of w_N are bounded by exp(C'_eta N) on a fixed strip.

Nevertheless,

    tr integral_(E_-) W_N W_N^T dtheta
       <= |E_-| 4^(-N).

Consequently no uniform positive lower bound c N^(-M)exp(-A N^(1/3))
for the smallest cap eigenvalue follows from just these three premises:
uniform real-axis boundedness, a uniformly positive complete-wall mass
for every real phase, and a fixed holomorphic strip with exp(CN) growth.
For any proposed constants c,A,M the displayed upper bound is smaller
for sufficiently large N.

The cap matrices here are still positive definite. If one phase square
integrated to zero on an open subarc, its real-analytic phase would vanish
there; A_N is positive in the interior of E_-, whereas a nonzero sine or
cosine with frequency N cannot vanish on an interval. This also shows that
qualitative phase independence does not repair the inference.

The construction does not satisfy the full exterior Dirichlet scattering
problem or assert the illuminated physical coefficient 2i alpha.nu.
It is not a counterexample to the new actual-source candidate, to S_W,
or to an estimate that uses additional physical propagation. Its precise
role is to show that the exp(-CK) propagation method cannot, on its own,
produce the sharper K^(1/3) shadow scale. That sharpening must retain
additional actual source dynamics, such as relative creeping-wave
amplitudes and phase transport.
