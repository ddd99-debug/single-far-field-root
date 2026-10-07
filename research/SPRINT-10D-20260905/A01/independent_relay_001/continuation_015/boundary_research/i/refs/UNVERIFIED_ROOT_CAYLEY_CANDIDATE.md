# Stronger candidate: preserve a genuine physical ball column

New unverified root construction after ROOT_CANDIDATE.md. Preserve both versions.
This remains an ABSTRACT OPERATOR countermodel; it does not construct two
obstacles. Its advantage is that the common fixed-d column is the exact
physical far field of the sound-soft ball of radius 1/k, not an inadmissible
constant monopole far field. All claims below require independent checking.

Use the L² sphere space, ordinary area measure and coefficient-one δ_d density.
Let j_l,y_l be real spherical Bessel/Neumann functions. At argument 1 define

    r_l=−j_l(1)/y_l(1)>0,
    R1 Y_lm = r_l Y_lm,
    S1=(I−iR1)(I+iR1)^−1,
    A1=(S1−I)/i=−2R1(I+iR1)^−1.                 (1)

For the physical sound-soft ball B_(1/k)(0), its far-field kernel is

    F_ball(η,ω)=(i/k) Σ_l (2l+1) j_l(1)/h_l^(1)(1) P_l(η·ω).

Its integral-operator eigenvalue is (4πi/k)j_l(1)/h_l^(1)(1).
Thus the standard normalized S=I+(ik/(2π))F equals S1, and A1=(k/(2π))F_ball.
Check signs directly: 1−2j/(j+iy)=(1−ir)/(1+ir) for r=−j/y.

## Positive analytic reactance and distribution conventions

The alternating series for j_l(1), beginning at 1/(2l+1)!!, gives j_l(1)>0
and an upper bound by that first term. y0(1)=−cos1<0 and
y1(1)=−cos1−sin1<y0(1)<0. The recurrence y_(l+1)=(2l+1)y_l−y_(l−1)
implies, inductively, all y_l<0 and |y_(l+1)|>2l|y_l| for l≥1. Thus r_l>0
and r_l decays at least factorially in both numerator/denominator; all kernels
defined from R1 below extend analytically in both sphere variables.

For distributions use complex-linear action on smooth test functions and
embed f∈L² as φ↦∫fφ. Kernel operators act by (Tf)(η)=f_ω[H(η,ω)]. Sesquilinear
positivity of a smoothing real-symmetric kernel means the usual conjugate
pairing, equivalently the convergent harmonic quadratic form. Polynomial
growth of finite-order distribution coefficients and the above factorial
decay justify all pairings and the smoothing square roots.

In particular R1 is injective on D'(S²), and its quadratic form is strictly
positive on every nonzero distribution: Σ_lm r_l |f_lm|²>0. The maps
(I±iR1)^−1 on D' are well-defined continuous invertible maps of the form
I plus analytic smoothing, via

    (I+iR1)^−1=I−iR1(I+iR1)^−1,

where the rightmost resolvent on L² is bounded and R1 is applied first when
acting on distributions. Its explicit harmonic multiplier provides another
direct definition. These extensions agree with the L² operator and commute
with complex conjugation after switching the sign of i.

## Remove four real distribution vectors from a positive analytic Gram kernel

Define f_+=(I+iR1)^−1δ_d and f_-=(I+iR1)^−1δ_-d. Let

    e1=Re f_+, e2=Re f_-, e3=Im f_+, e4=Im f_-.

All four are REAL distributions. e1=δ_d+analytic, e2=δ_-d+analytic,
whereas e3,e4 are smooth analytic functions with harmonic multipliers
−r_l/(1+r_l²) on δ_±d. They are linearly independent: singular supports
force the coefficients of e1,e2 to vanish; degree-zero and degree-one zonal
coefficients of e3,e4, both nonzero since r0,r1>0, then force the other two
coefficients to vanish. This also proves complex linear independence.

Take T with explicit real analytic kernel exp(η·ω−1)/(4π), as in the previous
candidate. Its degree-l eigenvalues are strictly positive by Rodrigues,
and it is injective on D', positive on all distributions, bounded by 1 on L².
Let J:C⁴→D' have columns e1,...,e4. Define B=J*TJ, a real positive definite
matrix, and

    K=T−TJ B^-1 J*T.                              (2)

All distribution evaluations are on analytic smoothed functions. Just as
before, K=T^(1/2)(I−Π)T^(1/2) on L², so K≥0, and its quadratic form is
nonnegative on distributions as well. Its exact kernel on D' is

    ker_D' K = E = span_C{e1,e2,e3,e4}.           (3)

Proof: Kf=0 ⇒ T[f−JB^-1J*Tf]=0 ⇒ f∈range J; converse KJ=0.
K is nonzero and infinite rank. It is real symmetric and commutes with
antipodal pullback, since R1 and T do, and antipodal pullback swaps e1/e2
and e3/e4. The projection Π is onto an invariant space, so the invariance
does not require any choice of coordinates for B.

## Cayley perturbation preserving the actual ball column

For ANY t>0, put

    R2=R1+tK,
    S2=(I−iR2)(I+iR2)^−1,
    A2=(S2−I)/i=−2R2(I+iR2)^−1.                  (4)

R2 is bounded, positive, self-adjoint on L², and has a jointly analytic
real symmetric antipodally invariant kernel. It is strictly positive on
each nonzero distribution because R1 is and K is nonnegative. Hence it is
injective on D', not merely on L². The Cayley resolvents and the A_j extend
continuously to D' by I-plus-smoothing / smoothing formulas. A_j are injective
on D', so in particular no individual plane column A_jδ_ω can vanish.

S_j are unitary on L², A_j normal, and

    A_j−A_j* = i A_j*A_j.

The kernels of A_j are jointly real analytic. One useful formula is

    A_j=−2R_j+2iR_j(I+iR_j)^−1R_j,

which places explicit analytic kernels on both sides of the bounded middle
L² operator. Kernel transposition commutes with the resolvent of the real
symmetric R_j, so A_j(η,ω)=A_j(ω,η). Antipodal invariance then gives the
usual reciprocity A_j(η,ω)=A_j(−ω,−η). No claim that A_j are real is made.

The exact NONCOMMUTATIVE resolvent identity is

    A2−A1=−2t (I+iR2)^−1 K (I+iR1)^−1.          (5)

For example use S_j=2(I+iR_j)^−1−I; the ordinary resolvent identity fixes the
order of the two inverses. Their extensions are invertible on D'. Thus

    ker_D'(A2−A1)=(I+iR1)E,   dimension = 4.     (6)

By construction f_±∈E, so (6) contains δ_±d. Therefore

    A2δ_d=A1δ_d=(k/(2π)) F_ball(·,d),           (7)

and the common column is nonzero and is the ACTUAL physical ball column,
with no additional measurement, limit, free incidence amplitude, or finite
mode matching. The operators themselves are distinct, since t>0, K≠0 and
the resolvents in (5) are invertible. The four-dimensional kernel contains
singular vectors and cannot be a space of smooth Herglotz densities.

## Physical limitation, optional retained-theorem consequence

This explicitly defeats a proposed inference from analytic kernels, reciprocity,
normality/unitarity, injective individual D' scattering operators and a finite
distributional difference kernel to exclusion of a fixed plane-wave equality.
It still does not make A2 the scattering operator of an admissible obstacle.

The retained C014 M86 result, if supplied and independently accepted in full,
would give a precise NONREALIZABILITY corollary: if A2 were the entire
same-k scattering operator of an original admissible sound-soft obstacle,
(7) and M86 would force that obstacle to be B_(1/k), hence A2=A1 for all
incidences, contrary to (5). This optional consequence must NOT be imported
solely from an old PASS label; its complete source proof is needed if included
in a fresh theorem. It is not needed for the abstract construction itself.

No exact distinct physical pair or unrestricted uniqueness is claimed. The
missing original-target information is the full physical boundary realization,
which these operator axioms do not encode by themselves.
