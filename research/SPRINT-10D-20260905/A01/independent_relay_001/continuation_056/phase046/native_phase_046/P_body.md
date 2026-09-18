# Complete proof and scope

All mathematical content required for this standalone geometry test is given here. The coefficient table appended below DEFINES exact rational h_n; it is not interpreted as an interval enclosing an unknown exact physical solution. The table was extracted from one actually executed finite nonlinear trial, whose role was to test a continuation strategy. No accuracy or solvability claim concerning that PDE trial is used in this proof.

## 1. Exact arithmetic and classical polynomials

P_n is defined by P_0=1,P_1=x,(n+1)P_{n+1}=(2n+1)xP_n-nP_{n-1}. Its leading coefficient is c_n=2^{-n}binom(2n,n), by induction. For real |x|<=1, |P_n(x)|<=1. For completeness its Laplace representation is
P_n(x)=(1/pi) integral_0^pi (x+i sqrt(1-x^2)cos v)^n dv.
Expanding the power and integrating even cos powers, integral cos^{2j}/pi=binom(2j,j)/4^j, gives the same polynomial recurrence and initial values, hence the formula. The modulus of the integrand is at most one. The even-cos integral follows by integration by parts from I_0=1, I_j=(2j-1)I_{j-1}/(2j). These facts cover the endpoints by continuity.

The supplied standard-library rational certificate parses EVERY coefficient with Fraction, not rounded Decimal arithmetic. It verifies
S=sum|h_n|<10^-22, |h_64|>3*10^-30,
and L*4^64>1, where L=|h_64|binom(128,64)/4^64.
The full source and full output are appended. All inequalities can also be verified directly by clearing the positive powers of ten in the table. No Newton tolerance or missing all-mode estimate is used in these inequalities.

The bounds on a,b follow from the same rational script. Here are all analytic foundations for that script. The alternating series for arctan x at |x|<1 has its remainder between zero and the first omitted term of the appropriate sign; this follows either by integrating the finite geometric identity for 1/(1+x^2), or the alternating-series bound. Machin's identity pi=16 arctan(1/5)-4 arctan(1/239) follows by the tangent addition formula: tan(4 arctan(1/5)-arctan(1/239))=1, and the angle lies strictly between0 andpi/2. The latter follows from 0<arctan(1/239)<1/239 and 1/5-(1/5)^3/3<arctan(1/5)<1/5. The script encloses pi using20 and8 terms respectively, encloses positive square roots by integer square-root floor on a denominator10^80 grid, and evaluates interval endpoints monotonically (or outward by independent lower/upper terms). It proves 0.7<a<0.71 and b/a>9 using exact rational comparisons. The square-root routine is valid because floor(sqrt(floor X))=floor(sqrt X) for X>=0. Strict upper endpoints are retained. Thus 0.7-S<rho(x)<0.71+S<1 for real |x|<=1.

## 2. Real admissible geometry

Define D={r omega:omega in S^2,0<=r<rho(omega_3)}, with the origin included. Since rho>0 and is analytic on a neighborhood of [-1,1], this is a nonempty bounded open star-shaped set. Its boundary is the image of the analytic map omega ->rho(omega_3)omega. This map is injective because distinct rays have distinct unit directions and all radii are positive. Its derivative on a tangent vector v is (d rho)(v)omega+rho v; the two terms are orthogonal in real Euclidean space, so its norm is at least rho|v|. Hence it is an analytic embedding and the boundary is one-sided. The polar defining function r-rho(omega_3) has nonzero radial derivative, giving the two local sides. The exterior is connected: a point outside the closure can move radially outward to a common enclosing sphere and then on that sphere. The same reasoning gives connected complement exterior in either customary inclusion convention. No trace of a Helmholtz field is asserted on this geometric surface.

## 3. Elementary reciprocal-root argument

Let F(lambda)=lambda^64 rho((lambda+lambda^-1)/2). This is a polynomial of degree128. Its leading and constant coefficients are BOTH the nonzero signed number ell=h_64 binom(128,64)/4^64. It is reciprocal: F(lambda)=lambda^128 F(1/lambda). On |lambda|=1, rho(cos theta)>0, so F has no unit-circle zeros and no zero at0. Its roots therefore come in reciprocal pairs, counted with multiplicity, with exactly64 inside and64 outside the unit circle.

For a complex alpha off the unit circle,
(1/(2pi)) integral_0^{2pi} log|e^{i theta}-alpha|dtheta=log max(1,|alpha|).
To prove this without an external theorem, if |alpha|<1 use log|1-alpha e^{-i theta}|=Re[-sum_{m>=1}(alpha e^{-i theta})^m/m]; the series is uniformly absolutely convergent and has zero mean. If |alpha|>1 factor out |alpha| and apply the first case to1/alpha. Factorization of F and this identity give
mean log|F(e^{i theta})|=log|ell|+sum_{|alpha_j|>1}log|alpha_j|.
The left side is mean log rho(cos theta)<0, since rho<1 on the unit circle. If every outside root had modulus at least4, the right side would be at least log(|ell|4^64)>0 by the exact arithmetic above. This is impossible. Therefore some root lambda0 satisfies1<|lambda0|<4. Its distinct reciprocal satisfies1/4<|1/lambda0|<1. Since neither is0 and F vanishes there, rho((lambda+lambda^-1)/2)=0 at both. The displayed holomorphic meridian Gamma takes both parameters to(0,0). This proves noninjectivity on the stated open annulus, with no assertion about the actual field at a complex source point.

The scalar complex-coordinate meridian Psi=Gamma_2+i Gamma_1=lambda rho((lambda+lambda^-1)/2) also vanishes at both reciprocal parameters and therefore is not injective. On the real unit circle it is precisely the polar meridian z+i x. No unproved identification with a conformal coordinate is used.

The leading Laurent coefficient of rho((lambda+lambda^-1)/2) is ell at lambda^64. Cauchy's coefficient formula, here simply Fourier orthogonality for a finite Laurent polynomial on |lambda|=4, gives |ell|4^64 <= max_{|lambda|=4}|rho((lambda+lambda^-1)/2)|. The certified strict inequality |ell|4^64>1 proves the last assertion of(B).

## 4. Downstream use and first unproved physical line

The exact computed trial is a perfectly admissible REAL geometric surface, but its particular polar meridian formula fails the injectivity required of a univalent map on the tested complex annulus. Consequently small real coefficients, finite Newton convergence and small samples cannot supply that extension for this formula. This is an actually executed validation test of the numerical construction, not an arbitrary-load example. We do NOT identify this radial parameter with any prior conformal coordinate without proof. A different parametrization might have a different continuation domain; neither its existence nor failure is asserted. An exact physical correction might change every coefficient. Likewise, cancellation of complex field singularities is not addressed.

The numerical field has incidence (1-t)q0+t exp(iz) at t=10^-40, so even an exact zero there would be auxiliary incidence, not the original endpoint. The first unsupported physical transfer is promotion of the continued finite projected equations to an exact solution of both WHOLE zero-wall equations with the omitted outgoing response and geometry controlled sufficiently to advance toward t=1. No accepted predecessor theorem is refuted or used as a hidden premise. This proof is solely(A)-(C), not original-problem completion.

## Exact coefficient table, complete certificate source and output

The following material is deterministically appended in full. It contains all65 exact decimal coefficients, all rational-check code and the actual output. The snapshot's numerical residual diagnostics are explicitly noncarrying provenance. Reproduction requires only existing Python's standard library; no package or network is needed. For independent reproduction place the exact appended snapshot beside geometry_test.py; the script then reads that immutable list rather than requiring any nonlinear solver file.
