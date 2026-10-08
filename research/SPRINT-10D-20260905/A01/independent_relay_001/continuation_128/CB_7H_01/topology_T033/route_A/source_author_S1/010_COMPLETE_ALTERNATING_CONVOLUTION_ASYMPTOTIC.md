# 010. Full alternating convolution: two controlled saddles

Author proof candidate for the exact coefficient arrow. Dependencies are the exact coefficient identity in 008 and the proved right-sector interpolants in 009. All z>0 are fixed but arbitrary. This proof has not received independent review or service verification.

## Statement

Put

    C_N=sum_{m=0}^N(-1)^m U_(N-m)V_m,
    X=z^2 N/4,   rho=X^(1/3).

Then, as positive integers N tend to infinity,

    C_N/U_N = (k/sqrt(3)) exp(3rho/2)
       [cos(3sqrt(3)rho/2)+O_z(1/rho)].                  (1)

The error in brackets is ABSOLUTE, not relative to the cosine; in particular no division by a possibly small oscillating leading term is made. The estimate includes the exact Legendre-to-Taylor sums in U_n,V_n, the full finite product convolution, and its discarded-end estimates proved below.

## Why the initial termwise estimate did not suffice

On the real integer axis,

    U_n=(k/z)(2n+1)z^n/n! [1+O(1/n)],
    V_n=k pi n(z^3/4)^n/(n!)^3 [1+O(1/n)].

The absolute convolution concentrates at m of size rho. Directly inserting these estimates produces an error bounded only by O_z(rho^(-1)exp(3rho)). The alternating model has size exp(3rho/2), so that error does NOT prove (1). No directional indicator or cancellation is inferred from these real leading coefficients. The complex-order interpolation in 009 is the extra input that repairs this failure.

## Exact tail reduction and residue representation

From 009 and the finitely many remaining integer values,

    |U_n|<=C(n+1)z^n/n!,
    |V_n|<=C(n+1)(z^3/4)^n/(n!)^3,
    U_N>=c(N+1)z^N/N!

for all n>=0 and all sufficiently large N in the last inequality. Therefore

    |U_(N-m)/U_N|<=C(N/z)^m, 0<=m<=N.

For m>N/2 this bounds the normalized convolution tail by

    C sum_{m>N/2}(m+1)X^m/(m!)^3
       <= exp[-c N log N]                               (2)

for sufficiently large N. The last inequality follows directly from the factorial lower bound: its logarithm is at most m[log X-3log m+3]+O(log(m+1)), which is negative of order N log N throughout this range. Constants may depend on z.

Choose a fixed noninteger R_0 so large that the analytic sector statements of 009 hold for |s|>=R_0 and |arg s|<=pi/3, with a slightly larger sector available. Define

    H_N(s)=pi/sin(pi s) * [U(N-s)/U(N)] V(s).

Use the positively oriented boundary of the annular sector

    R_0<|s|<R_N, |arg s|<pi/3,
    R_N=floor(N/2)+1/2.

There are no poles of U(N-s) or V(s) in this sector for sufficiently large N. The only enclosed poles are the positive integers, with residues

    (-1)^m [U_(N-m)/U_N]V_m.

The finitely many m<=R_0 contribute O(N^J) for some fixed J=J(z,R_0), and the inner arc also contributes O(N^J). Both are negligible compared with exp(3rho/2)/rho as N tends to infinity. No claim about all small complex-order poles is needed: the contour lies wholly outside their region.

The outer arc is negligible as well. Indeed (9) of 009 bounds the gamma ratio there by N^(Re s)exp(CN), while (8) of 009 and Stirling give

    log |H_N(s)| <= -2 Re(s)log N+O_z(N)
                 <= -c N log N.

Here Re(s)>=R_N/2, and the half-integer R_N keeps the sine factor uniformly away from its real zeros; away from the real axis its inverse is bounded by C exp(-pi|Im s|).

With alpha=pi/3, the residue theorem therefore expresses the normalized sum, up to the stated negligible terms, as the lower outward ray integral minus the upper outward ray integral, each multiplied by 1/(2pi i). On those rays,

    pi/sin(pi s)=-2pi i exp(i pi s)
                        [1+O(exp(-2pi Im s))]      (upper),
    pi/sin(pi s)=+2pi i exp(-i pi s)
                        [1+O(exp(-2pi|Im s|))]     (lower).

Thus BOTH dominant integrals occur with positive sign. They are conjugate because U and V have real values on large positive real degrees and satisfy reflection in the sector.

## Localization on the rays

Consider the upper ray s=r exp(i alpha). Stirling in (8) of 009 gives

    V(s)=k pi (2pi)^(-3/2) s^(-1/2)
       exp[s log(z^3/4)-3s Log s+3s]
       [1+O(1/|s|)].                                   (3)

The finite-N shift estimate bounds U(N-s)/U(N) by its (N/z)^s factor times exp[C(r+r^2)/N]. After the dominant exp(i pi s) factor from the sine, the logarithm of the principal modulus on the ray is

    (3/2)r[1+log(rho/r)].                               (4)

The pi Im(s) terms cancel because 3alpha=pi. Function (4) has its unique maximum 3rho/2 at r=rho and second derivative -3/(2rho) there.

Choose fixed 0<epsilon<1 and B>1. For epsilon rho<=r<=B rho, the analytic shift estimate improves to

    U(N-s)/U(N)=(N/z)^s[1+O_z(1/rho)],

uniformly, since rho^2/N=(z^2/4)/rho. All the other error factors in (3) have the same or better size on this interval. The sine correction is exponentially small there.

The remaining ray segments are smaller than the main saddle. For R_0<=r<=epsilon rho, (4) is at most (3/2)epsilon rho[1+log(1/epsilon)], a strict fixed fraction below 3rho/2. For r>=B rho up to R_N, the shift bound adds at most C(r+r^2)/N to (4). Choose B sufficiently large, independently of N: the negative r log(r/rho) term then dominates this extra bound throughout the outer segment (using r<=N/2+1). All its integrals are exponentially smaller than the main saddle. These estimates also control the nonsaddle part of the sine correction. No real-axis absolute envelope exp(3rho) is used in this contour error estimate.

## Evaluation of the upper saddle

On the upper ray the leading integral is

    I_+=k pi (2pi)^(-3/2) exp(i alpha/2)
       integral r^(-1/2)
          exp[3r exp(i alpha)(1+log(rho/r))] dr,

localized to epsilon rho<r<B rho; extending its Gaussian neighborhood incurs the already paid exponential error. Put r=rho+sqrt(rho)u. The phase expands as

    3rho exp(i alpha) -(3/2)exp(i alpha)u^2
       +(1/2)exp(i alpha)u^3/sqrt(rho)+O(u^4/rho).

Its real quadratic part is negative. Taylor expansion on a symmetric growing Gaussian neighborhood, together with the exponentially small outside part, gives a relative O(1/rho) error: the first cubic and amplitude-linear terms are odd and integrate to zero, and the remaining Gaussian moments are finite. The uniform O(1/rho) multiplier errors above are bounded by the ABSOLUTE Gaussian integral on this same ray, whose size is exp(3rho/2), so they have the required size even when the final two-saddle sum cancels.

The leading Gaussian integral is

    integral_R exp[-(3/2)exp(i alpha)u^2]du
       =sqrt(2pi/3)exp(-i alpha/2).

The phases cancel with the ray Jacobian and square-root amplitude. Therefore

    I_+=(k/(2sqrt(3))) exp[3rho exp(i pi/3)]
                              [1+O_z(1/rho)].           (5)

The lower integral is its conjugate. Adding them, and including (2), the arcs, the finite initial coefficients and all ray error terms, proves (1).

## Nonzero even coefficients for EVERY fixed z>0

For large positive integers j choose N_j to be a nearest even integer to

    (4/z^2) [4pi j/(3sqrt(3))]^3.                        (6)

This is a deterministic existence choice of Taylor degree, not a radius scan or a numerical scattering search. Then N_j tends to infinity and

    (3sqrt(3)/2)(z^2 N_j/4)^(1/3)=2pi j+O_z(N_j^(-2/3)).

The cosine in (1) tends to one, while its absolute error tends to zero. Also U_(N_j)>0 for sufficiently large j. Hence C_(N_j)>0 for all sufficiently large j. In particular the exact exceptional equations C_(2n)=0 for every n are impossible at EVERY fixed positive z.

It follows that the actual complete sphere product q(t)q(-t) is not identically real at any z>0. Infinitely many even Taylor degrees witness a nonzero imaginary coefficient. Every coefficient still means the complete sum in 008, not a leading-mode replacement.

## Proof status and review boundary

This is a complete AUTHOR proof candidate for the coefficient arrow. Its essential new step is the explicit complex-degree interpolation and its pole-free right-sector estimates in 009; a real leading coefficient ratio alone would not justify it. The finite residue contour, uniform shifted gamma estimate, and two conjugate saddle errors must be independently checked before any acceptance is inherited. No independent review, fresh verifier call, numeric certificate or global CB/SC promotion is claimed.
