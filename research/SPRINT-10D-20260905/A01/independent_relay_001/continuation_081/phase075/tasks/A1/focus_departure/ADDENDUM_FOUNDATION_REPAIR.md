# Complete Hankel and complex-neighborhood foundations

This is an explicit carrying-text repair for the frozen A1 first packet and its follow-through. The frozen packet is preserved unchanged. Its copied AppendixF referred to an amplitude identity in a missing Section5; the interval programs used the reciprocal bound below. This addendum supplies the complete identity and proof, and the complete geometric/Legendre Cauchy bounds. No prior verdict or sampled check substitutes for this proof.

## Lemma 1: exact outgoing radial polynomial and positive amplitude

For every integer n≥0 and real z>0, define the outgoing spherical Hankel solution

h_n(z)=e^(iz) sum_(m=0)^n i^(m−n−1) A_nm z^(−m−1),

A_nm=(n+m)!/[2^m m!(n−m)!].

It solves z²h''+2zh'+[z²−n(n+1)]h=0, with outgoing leading coefficient(−i)^(n+1). This follows by substituting the displayed finite sum: successive inverse-power coefficients obey A_n,m+1/A_nm=(n+m+1)(n−m)/(2(m+1)); at m=n the recurrence terminates. The initial two solutions are h0=−ie^(iz)/z and h1=−e^(iz)(z^-1+iz^-2). The finite formula obeys h_(n+1)=(2n+1)h_n/z−h_(n−1), as direct factorial coefficient comparison shows.

This also identifies the functions used by the certificate code. Its regular j_n Frobenius series has initial values j0=sin(z)/z and j1=sin(z)/z²−cos(z)/z and obeys the same three-term recurrence, verified termwise in its convergent series. Its y0=−cos(z)/z and y1=−cos(z)/z²−sin(z)/z are continued by that recurrence. Hence j_n+iy_n agrees with the finite h_n above by induction. No unproved convention change of Hankel normalization is used.

The exact positive identity is

|h_n(z)|²=z^-2 sum_(m=0)^n [(n+m)!/(n−m)!] binom(2m,m)/(2z)^(2m).       (H)

Here is a proof. Put v=zh_n, L=n(n+1), and S=v conjugate(v) on the positive real axis. The radial ODE becomes v''+(1−L/z²)v=0. Differentiate S three times and use this real-coefficient ODE for v and its conjugate. The result is

S'''+4(1−L/z²)S'+4L S/z³=0.

The finite expression for h_n implies that S is a polynomial in z^-1 with constant1 and degree2n. Only even powers survive: in the coefficient with indices m,l, the phase is i^(m−l); pairing the conjugate term gives zero when m−l, equivalently m+l, is odd. Thus S=sum_(m=0)^n c_m z^-2m with c0=1. Comparing the coefficient of z^(-2m−3) in the differential identity gives

c_(m+1)=[(2m+1)(L−m(m+1))/(2(m+1))]c_m.

Solving this recurrence yields

c_m=[(n+m)!/(n−m)!] binom(2m,m)/2^(2m),

which proves(H). Every c_m is nonnegative, c0=1, and

c_n=[(2n)!/(2^n n!)]²=((2n−1)!!)^2,

with(−1)!!=1. Therefore h_n(z) never vanishes for real z>0 and

1/|h_n(z)|≤min(z,z^(n+1)/(2n−1)!!).                            (I)

In particular the exact bound used by every retained-mode certificate is

1/|h_n(6)|≤min(6,6^(n+1)/(2n−1)!!), n=0,...,72.

The proof actually covers all n; it does not rely on a check of73 floating-point values. At a complex radius r with |r|>28/5 and |e^(ir)|<2 the same finite formula gives

|h_n(r)|≤2 sum_m A_nm(5/28)^(m+1),

|h_n'(r)|≤2 sum_m A_nm(5/28)^(m+1)[1+5(m+1)/28].              (D)

The second inequality follows by differentiating each e^(ir)r^(−m−1) term. Combining(D) with(I) justifies exactly the radial-polynomial and radial-derivative majorants in interval_support.py and current_wall_certificate.py. This is a radial derivative at fixed angle.

## Lemma 2: complete complex radius and exponential bounds

Let r(mu)=6+sum_(j=0)^8 beta_j binom(8,j)((1+mu)/2)^j((1−mu)/2)^(8−j), with every REAL beta_j in[−1/5,9/5]. On the real interval[-1,1], Bernstein positivity and partition of unity imply29/5≤r≤39/5.

Let rho=1/64, and let z have distance at most rho from[-1,1]. Choose mu0 in[-1,1] with |z−mu0|≤rho. Then

|1+z|+|1−z|≤2+2rho.

By the binomial theorem the sum of absolute degree-m Bernstein basis values is at most(1+rho)^m. The polynomial derivative identity is

r'(z)=4 sum_(j=0)^7(beta_(j+1)−beta_j)B_j^7((1+z)/2).

Since |beta_(j+1)−beta_j|≤2, it follows that

|r'(z)|≤8(65/64)^7<9,

where the last inequality is the integer comparison8·65^7<9·64^7. The straight segment from mu0 to z stays in the tube, so

|r(z)−r(mu0)|≤9rho,

|r(z)|≥29/5−9/64=1811/320>28/5.

Because r(mu0) is real, |Im r(z)|≤9/64<1/2. Also

|Im(r(z)z)|≤(39/5)rho+9rho+9rho²<1/2.

For the latter estimate expand r(z)z−r(mu0)mu0 into the two first-order differences and their product, using |mu0|≤1. Thus

|e^(ir(z))|<2, and |e^(ir(z)z)|<2.                             (E)

Indeed both are bounded by e^(1/2)<2; the elementary exponential series gives e<3<4. These estimates hold on the WHOLE closed tube, including complex neighborhoods of both poles. For the radial plane derivative, |z|≤65/64 gives |iz e^(ir(z)z)|<65/32<3, explaining the constant3 in the derivative majorant.

If eta(z)=sum eta_j B_j^8((1+z)/2) and H=max_j|eta_j|, the same absolute binomial identity gives

|eta(z)|≤H(65/64)^8.                                         (V)

Consequently the Cauchy bound used for W+eta partial_r V is valid with

K_defect=K_W+H(65/64)^8 K_(partial_r V).

## Lemma 3: Legendre bound throughout the tube

Let R=5/4. Its Bernstein ellipse has foci±1 and focal-distance sum R+R^-1=41/20. Every point in the radius1/64 tube satisfies

|z−1|+|z+1|≤65/32<41/20,

and hence lies strictly inside that ellipse.

For completeness, on its boundary write z=(w+w^-1)/2 with |w|=R and choose s=(w−w^-1)/2, so s²=z²−1. The polynomial identity

P_n(z)=(1/pi)integral_0^pi(z+s cos theta)^n dtheta

follows by taking generating functions in a parameter t near0: the integral of[1−t(z+s cos theta)]^-1 equals[1−2zt+t²]^-1/2. The integral equality follows by the substitution u=tan(theta/2), giving an elementary integral of a quadratic denominator; equality near t=0 fixes the positive square-root branch. Comparing Taylor coefficients proves the identity, independent of the choice of s.

Now z+s cos theta=((1+cos theta)/2)w+((1−cos theta)/2)w^-1. Its absolute value is at most R, as it is a convex combination of two complex numbers of magnitudes R and R^-1. Therefore |P_n(z)|≤R^n on the ellipse boundary. Since P_n is an entire polynomial, the maximum-modulus principle gives

|P_n(z)|≤(5/4)^n

throughout the filled ellipse and therefore throughout the entire tube. There is no unproved angular-tail assumption in this estimate.

## Cauchy remainders and exact use

If an analytic wall function is bounded by K on a complex disk of radius rho around any real cell midpoint, its Taylor coefficient a_j obeys |a_j|≤K/rho^j by Cauchy's integral formula. With cell halfwidth delta=1/512 and q=delta/rho=1/8, truncation after degree20 has value and derivative tails bounded by

K q^21/(1−q),

(K/rho)q^20(21−20q)/(1−q)^2.

These follow by summing the geometric series and its derivative. They are exactly the expressions in the frozen code and new copies. All arithmetic evaluations already enclose rounding with rational integer endpoints. Lemmas1–3 supply the previously missing analytic justifications for those endpoints; they do not turn any finite optimizer into an exact physical field. The full PDE error transfer in the first A1 PROOF.md remains essential.

Dependency repair scope: this addendum completes the indicated foundational implication for both the frozen first packet and the present departure. It does not claim an independent verifier acceptance, an exact zero endpoint, or that passing radial-width necessary tests is sufficient for physical matching.
