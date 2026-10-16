# M / R002 / an intrinsic Hardy source class and its exact cancellation rule

RH_MODE=RETHLAS_ONLY. Author synthesis using X2's actual-source split. The theorem below removes dependence on the chosen physical expansion center. It does not supply the missing global branch relation.

## Hypotheses and statement

Fix the original k>0 and d=(cos alpha,sin alpha). For a physical center o, let P_+^o and P_-^o be the entire Fourier-Bessel halves of the SAME coefficient-one plane p(x)=exp(ik d dot x), with half the zero mode, as defined in X2/ACTUAL_SOURCE_HARDY_SPLIT_001.md. Let Hcal be the vector space of entire Helmholtz waves represented by periodic entire angular densities whose Fourier coefficients satisfy C B^|m|/|m|! for some C,B.

Then:

1. P_+^o-P_+^{o'} and P_-^o-P_-^{o'} belong to Hcal for every pair of physical centers, with explicit densities below.
2. For finite scalars t_j and centers o_j, sum_j t_j P_+^{o_j} belongs to Hcal if and only if sum_j t_j=0. The same assertion holds for the negative halves.
3. Therefore the actual interior source branch A_q^in has one center-independent nonzero class [P_+] modulo Hcal for EVERY original obstacle. Branch changes of its logarithms alter only the Hcal remainder. Subtracting two interior branches cancels that class, independently of source geometry.

No exterior branch is identified with an interior branch. No extra illumination is measured.

## The distributional density with exact normalization

Put omega(beta)=(cos beta,sin beta), t=beta-alpha, and define the periodic distribution

    h_+(t)=(1/(2pi)) [1/2+sum_(m>=1) exp(i m t)].

The series is understood as its Abel limit, or equivalently by pairing its bounded Fourier coefficients with rapidly decreasing Fourier coefficients of a smooth periodic test function. The exact physical angular density of P_+^o, expressed against exp(ik omega(beta) dot x), is

    g_o(beta)=M_o(beta) h_+(beta-alpha),
    M_o(beta)=exp(ik [d-omega(beta)] dot o).               (1)

Indeed the centered density has coefficients p0 exp(-im alpha)/(2pi), m>0, with half its constant term and p0=exp(ik d dot o). Multiplication by exp(-ik omega(beta) dot o) converts the centered Herglotz kernel into the physical kernel. This is exactly (1); it is not an arbitrary distribution chosen to match one trace.

For reference, the same distribution is

    h_+(t)=delta_per(t)/2+(i/(4pi)) PV cot(t/2).           (2)

This identity follows directly from the Abel kernels: the real part is half the Poisson approximate identity, while the imaginary part tends to the periodic principal-value cotangent. Alternatively its Fourier coefficients give (2) term by term. The Abel formula alone suffices below.

## Center changes cancel the pole, with no remaining atom

Let a(beta)=M_o(beta)-M_o'(beta). It is periodic entire and a(alpha+2pi l)=0 for every integer l. Multiplying the Abel kernels by a and taking the limit gives the ORDINARY function

    g_o-g_o'
      = a(beta)/(4pi) * [1+exp(i(beta-alpha))]/
                         [1-exp(i(beta-alpha))].         (3)

At every apparent pole beta=alpha+2pi l the numerator a has a zero, so all such singularities are removable. There is no delta term, since a(alpha)=0. One can justify the ordinary-function limit without a distribution shortcut: after factoring a by 1-exp(i t), the remaining ratio (1-exp(i t))/(1-r exp(i t)) is uniformly bounded for r near one, and tends to one away from t=0. Dominated convergence applies on the compact real circle. Formula (3) thus defines a periodic entire density.

It has factorially decreasing Fourier coefficients. On the horizontal lines Im beta=+/-Y with Y>=1, the rational factor in (3) is uniformly bounded and

    |M_o(beta)|+|M_o'(beta)| <= C exp(C0 exp Y).

The entire removable extension is bounded on the intervening compact strip. Shift the Fourier contour to the sign giving exp(-|m|Y), and choose exp Y proportional to |m| for large |m|. This gives a bound C(B/|m|)^|m| and hence C B^|m|/|m|!, since |m|!<=|m|^|m|. Therefore (3) represents a wave in Hcal, proving the first assertion for P_+. The P_- difference is its negative because P_+^o+P_-^o=p is independent of o.

## Nonzero total coefficient cannot be regular

By the first assertion,

    sum_j t_j P_+^{o_j}
       = (sum_j t_j) P_+^{o_0} + H,   H in Hcal.         (4)

The positive angular coefficients of the centered incoming density of P_+^{o_0} have constant nonzero modulus; they do not tend to zero. In contrast, an Hcal density has factorially decreasing coefficients. These properties cannot cancel if sum_j t_j is nonzero.

For completeness, the angular representation of an entire Helmholtz wave is injective on periodic distributions of this type. Its centered Fourier-Bessel expansion has coefficient i^m J_m(kr) times the density's m-th Fourier coefficient. If the entire wave is zero, the coefficient vanishes for every r; J_m is not identically zero, so every density coefficient is zero. This argument does not divide by J_m at one possibly resonant measurement radius. Thus the nonregular density cannot represent an Hcal wave. Equation (4) proves the iff assertion.

The argument for P_- uses its negative half-axis. The zero-mode convention is retained throughout; changing it only adds a multiple of the regular entire J0 wave.

## Actual source interpretation and both phases

X2 proved from the exact compact actual density and the interior identity S q=p that

    A_q^in=P_+^o+H_q^o,      B_q^in=P_-^o-H_q^o,
    H_q^o in Hcal.

That proof uses all signed modes, the actual plane amplitude, and a two-radius cross-extension argument; no Schwarz function is assumed. Equations (3)-(4) now make its nonregular class intrinsic even when different local constructions use different centers.

Changing the source logarithm branches adds a bounded measurable integer multiple of the compact J0 source kernel. Its angular density is an integral of exp(-ik omega(beta) dot y) against that fixed compact source. The same contour estimate proves factorial coefficient decay. Hence this changes only Hcal. This statement is about actual allowed branch choices, not a free source adjustment.

Conjugating the physical field sends the unit direction d to -d and reverses angular signs. Thus the reflected positive half is the negative half for the opposite incident direction, modulo the corresponding regular center correction. The two original phases must both be retained; this operation does not identify the two incoming atoms or add a new experiment.

## Exact method boundary

Any valid identity that equates a finite sum of INDIVIDUAL interior A branches with a wave in Hcal must have total coefficient zero. In particular a legally proved relation retaining one uncancelled individual branch would contradict the original unit source.

However, the identities currently established by equal data have balanced coefficients: A_1^in-A_2^in is regular, and A_1^out-A_2^out is regular on its separately proved continuation. Neither supplies the missing identification between interior and exterior branches. A formal graph that assumes this identification would simply put the desired contradiction into its edges.

The first unpaid step remains a legal full-geometry continuation or source relation with an uncancelled class, or a different incompatibility in the actual complete comparison system. The present theorem pays center and branch-choice ambiguity, not that step.

## Reproduction and dependencies

Reconstruct X2's full source split first. Then verify (1) from the signed Jacobi-Anger coefficients, cancel the simple cotangent poles in (3), shift periodic Fourier contours, and use all radii rather than a nonresonance assumption for injectivity. Native search is saved in runtime/M_hardy_center_native_search_011.json; its three returned results were not applicable and none was imported. Every additional assertion is proved above. Original target UNRESOLVED; whole-problem verifier NOT_COVERED.

