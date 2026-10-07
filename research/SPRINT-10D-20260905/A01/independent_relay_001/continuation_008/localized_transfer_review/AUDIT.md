# Independent full review of localized actual output transfer

Reviewer: final_scope_audit, A-only GPT-6 Astra/ultra. Contract
`A_INDEPENDENT_RELAY_V1_20260908`. This is an independent mathematical
review, not a native verifier result and not completion of the original Goal.

The frozen author proof has SHA256
`4bf4780478a50e4849d2d49226e967e97bb612b8d06fd00b1af239dd28c4627f`;
the statement has SHA256
`910f372823f4de3b9c6755de82b540825aa6cc6ea9d8fe4305af0bddcd375ee2`.
Exact snapshots and full source mappings are in `SOURCE_SNAPSHOTS.json`.
The originals were not edited.

## Verdict

I found no mathematical error or missing load-bearing argument in the five
stated results. The localized moment theorem is compatible with failure of
a full finite-measure Mellin representation on [0,1]. Its constants depend
on the positive cutoff, and it has a nonzero, fully bounded remainder.
The complete actual N representation follows with the stated E_3 remainder
and an additional error of arbitrarily small positive exponential type.
The pure-carrier countertest disproves the stated strict entire-amplitude
closure, without proving anything about noncancellation of actual N.

No author repair is required by this review. Two harmless reading details
are recorded below: nu_0 is only a finite extension of the sequence, and
the exact projection cross-reference in Section 5 should point to (4.3a),
whereas (4.3) is its estimate. Neither changes a formula or conclusion.

## 1. Texts actually examined and dependency boundary

I read every section of the 506-line author proof and the whole statement,
as well as the complete new Fraction checker and its actual output. I read
the following mathematical texts, not their verifier verdicts:

- M37 author `EXACT_OUTPUT_TRANSFER.md`, all 539 lines, including the
  projection normalization, normalized Neumann series, all-index angular
  bounds, complete Poisson tails and the two pure-carrier corrections.
- M40 author `COMPLETED_CHANNEL_REDUCTION.md`, all 489 lines, including
  the E_s/A_s closure argument, six/four actual channel identities,
  paired-endpoint theorem and exact load-level countermodel.
- M35's complete main decomposition, Sections 1--10, at the start of its
  submitted `proof.md` bundle (before the first accompanying-file marker
  at line 499). This includes the actual sequences, bootstrap, exact
  standing comparison, Wronskian errors, radiation and output replacement.
- The complete M33 first-order construction embedded in that same bundle,
  all eleven sections, and the whole embedded
  `HIGHER_ORDER_ASYMPTOTIC_NOTE.md`. In particular I checked its infinite
  inverse, analytic tails, polar reconstruction, complete plane residual
  and the additive/interpolating convention.

The snapshot of the 3279-line M35 submitted bundle preserves all dependency
bytes; I do not claim to have newly reread every other, noncarrying
accompanying artifact in that bundle in this task. The already examined
finite M33 Arb inverse certificate is a mathematical certificate dependency;
this task did not rerun that old computation. No old native verdict was
used to supply a mathematical step. No additional external theorem or
new literature lookup was needed for the localized argument: the beta
integrals, generating-function identity and complex maximum principle
used here are explicitly proved or applied with their hypotheses below.

## 2. Localized normalized-y formula: all m, all l

Write A=R^2/4 and
u_l=-R^(l+1)y_l(R)/(2l-1)!!. The exact series

    u_l=sum_{m>=0} (-A)^m/[m!(1/2-l)_m]

has no vanishing denominator at any integer l>=0. M37 derives it from the
ordinary Bessel power series and the half-integer spherical recurrence;
at l=0 it gives u_0=cos R, as it must. Thus l=0 is a genuine normalized
Neumann value in this theorem, not an arbitrary extension.

For 1<=m<=l, the m negative factors in (1/2-l)_m cancel (-1)^m.
The beta integral is finite even at m=l, where its first exponent is
-1/2, and is exactly

    integral_0^1 x^(l-m-1/2)(1-x)^(m-1) dx
      =(m-1)!/product_{j=0}^{m-1}(l-m+1/2+j).

This verifies (2.4), including the factorial normalization. On (0,delta),
use (1-x)^(m-1)<=1 and l-m+1/2>=1/2. The lost mass is at most

    2 sqrt(delta) delta^l
      sum_{m>=1}(A/delta)^m/[m!(m-1)!].

That sum converges for every fixed positive delta, independent of l.
It need not stay bounded as delta tends to zero.

The hypergeometric portion m=l+s, s>=1, is distinct from that lost mass.
Exactly

    |(1/2-l)_{l+s}|=(1/2)_l(1/2)_s,
    (l+s)!>=l!s!,       (1/2)_l>=l!/2^l.

Its total absolute value is therefore bounded by

    (2A)^l/(l!)^2 * sum_{s>=1} A^s/[s!(1/2)_s].

This is O(delta^l) for every fixed delta>0, including all large indices;
the finite remaining ones can be absorbed in the constant. Finally the
integral of the density terms m>l on [delta,1] is bounded by

    delta^(-1/2) sum_{m>l}(A/delta)^m/[m!(m-1)!].

The summand ratio is (A/delta)/(m(m+1)), eventually at most delta/2.
This controls the entire remaining sum by O(delta^l), not just its first
term. The density series is uniformly convergent on [delta,1]. These
three estimates prove the exact decomposition with a uniform-in-l
remainder, including l=0 by an increased constant. They do not assert
integrability of the full density at zero or permit exchanging delta->0
with the uniform bound.

The I_1 formula also has the correct factor: its leading term at x=1 is
A x^(-3/2), so f_R(1)=A. Substituting x=e^-y gives

    rho_R(y)=A e^(y/2)
      sum_{j>=0}[A(e^y-1)]^j/[j!(j+1)!].

This is entire in y, with rho_R(0)=A and rho_R'(0)=A/2+A^2/2.

## 3. Volterra quotient and finite-mode conventions

For each complex disk the straight-segment convolution series has nth
term bounded by 2 M^(n+1)|y|^n/n!, when both rho inputs have modulus at
most M there. Each term is holomorphic, the series is locally uniformly
convergent, and its sum solves the Volterra equation. Iterating the
homogeneous equation with the same factorial bound proves uniqueness.
The solutions for different finite intervals are therefore restrictions
of one entire m, real on the real axis. This avoids any unproved
complex-degree interpolation or reciprocal zero exclusion.

Fix L>0 and set A_l, B_l, M_l to the three finite Laplace integrals in
the proof. They are uniformly bounded for integer l>=0. Splitting
[0,L]^2 into y+v<=L and y+v>L gives the *exact* identity

    (1+A_l)(1+M_l)-(1+B_l)
      = integral_{[0,L]^2, y+v>L}
          rho_a(y)m(v)e^(-l(y+v)) dy dv.

In particular its sign and the factor 1 are correct. The triangle
convolution on y+v<=L is precisely the Laplace transform of rho_a*m;
there is no neglected second convolution tail. The displayed integral
is O(e^-lL). Using the localized theorem with delta=e^-L changes this
to

    u_l(a)(1+M_l)-u_l(b)=O(e^-lL).

Since the finite Laplace integral tends to zero as l->infinity and
the exponential error tends to zero, u_l(a)->1. Division is legitimate
for all sufficiently large l, with |u_l(a)|>=1/2. At those indices

    nu_l=xi^(l+1)u_l(b)/u_l(a),

so the absolute quotient error is bounded by
C xi^(l+1)e^-lL <= C' (xi e^-L)^l. This is an absolute all-tail
estimate. It assumes no nonvanishing of a low y_l(a).

The actual V uses P_l', l>=1. The finitely many lower nu_l are the
unchanged M35 comparison values; since xi e^-L>0, any fixed finite
changes are absorbed in the constant C_L. The Section 3 extension to
l=0 is read as an arbitrary fixed finite real value (the M35 convention
allows Re tau_0); it affects only r_(L,0). It is never used by V or N.
This is not an index gap, and must not be confused with the genuine u_0
in Section 2. The cutoff defining the *fixed* M35 finite convention is
independent of the freely chosen localization length L here.

Evaluating the equation and its first derivative at zero gives

    m(0)=D/4,
    m'(0)=D/8+D^2/32,    D=b^2-a^2.

The subtraction rho_a(0)m(0) is necessary and has the correct sign.
The l=n+1 shift changes the second inverse-degree coefficient to
D^2/32-D/8, exactly the M37 value.

## 4. Exact Gegenbauer reconstruction and global type bound

For C_n=C_n^(3/2)=P_(n+1)', the leading coefficient is
L_n=2^n(3/2)_n/n!. Rodrigues integration against weight 1-t^2 gives

    [t^(n+2r)]_{C_n}
      =L_n^-1 (n+2r)!/[n! 4^r r! (n+5/2)_r].

This notation means the C_n coefficient of that monomial. Lower degrees
and opposite parity vanish. The beta ratio in M37 checks the denominator
n+5/2; it is not the scalar Legendre projection with a different weight.
Multiplying the completed function's coefficients by (3)_n/n! yields
exactly (4.3a), with its one factor n! in the inner denominator.

For the probability measure dmu=(2/pi)sqrt(1-u^2)du,

    E u^(2r)=(1/2)_r/(2)_r,
    (3)_(2r)(1/2)_r/[(2r)!(2)_r]=(3/2)_r/r!.

Consequently, near the generating origin,

    sum_{n>=0}(3)_n/n! E[t+u sqrt(t^2-1)]^n z^n
      = (1-2tz+z^2)^(-3/2).

Equality of polynomial coefficients proves the angular identity at
every n. It is not inferred from the 41 finite checks. The odd u
moments vanish, so each coefficient is a polynomial in t, independent
of the square-root branch; the locally uniformly convergent resulting
sum is entire also at t=+/-1.

If |a_n|<=C B^n/n! for the completed f, then the exact projection gives

    |f_n^G|<= C B^n/[2^n(3/2)_n]
                  exp(B^2/[4(n+5/2)]).

Every entire function of finite exponential type admits such B,C after
slightly increasing B: Cauchy at radius n/B_0 initially gives a harmless
polynomial factor, which can be absorbed in B^n. The ratio
(3)_n/(3/2)_n has polynomial growth. Hence J_f has a bound of the form
C(1+|z|)^p exp(B|z|/2), and is entire.

Using |sqrt(t^2-1)|<=|t|+1 in the integral gives S_s f a polynomial
times exp(Bs|t|) bound, up to a fixed factor. More generally the exact
polynomial integral gives

    |C_n(t)|<=[(3)_n/n!](2|t|+1)^n.

Combining this with the projection estimate proves the same type
control for every diagonal sequence |d_(n+1)|<=C_0 s^n, without any
phase assumption on d or f. Polynomial factors may be absorbed in an
arbitrarily small extra type. This last allowance matters when an
explicit global C_epsilon exp(epsilon|t|) bound, rather than only an
indicator upper bound, is requested.

## 5. Exact transfer and actual channel reduction

The shift l=n+1 is consistent throughout:

    S_s multiplier = s^(n+2)=s^(l+1),
    e^y (xi e^-y)^(l+1)=xi^(l+1)e^-ly.

Thus (5.1) follows coefficient by coefficient with the displayed e^y,
not e^0 or e^-y. On a fixed y interval the coefficient bounds are
uniform, so summation and its ordinary finite integral can be exchanged
on every compact complex t set. No singular angular contour is moved.

For r_(L,l), put s=xi e^-L. Its bound is C_L s^l, or a constant times
s^n in the Gegenbauer index. Choose L so that Bs is strictly below
epsilon, with room to absorb the polynomial factor. The preceding
estimate proves |R_L f(t)|<=C_epsilon exp(epsilon|t|) on the entire
plane. Arbitrary prescribed low modes give a finite polynomial and
satisfy the same bound. C_epsilon may grow without bound as epsilon
decreases; neither a limit of these errors nor E_2 membership is implied.

I checked the actual carrying reduction rather than assuming it:

1. The exact M33 equation HS=q gives a bounded S. The tail of H-I is A_2
   and q is A_1. First S=q-(H-I)S is A_1; then a second application gives
   S-q in A_3. Comparing q with the explicit real-tail S^0 uses the
   geometric lower bounds for e and e^0, giving S-S^0 and Y-Y^0 in A_3.
2. Exactly rho_l=tau_l-nu_l=[j_l(b)-nu_l j_l(a)]/h_l(a) is A_2,
   while Re tau_l-nu_l is A_4. Hence alpha_b-alpha_b^0 is A_3 as well.
3. The real standing logarithmic derivative mu has
   lambda-mu=-1/(R^2 y_l(R)h_l(R)) in A_2. The complete plane residual
   has difference g-g^0=(2l+1)i^l j_l/(R^2 y_l h_l) in A_3. The angular
   B operator preserves factorial classes by its full parity tail.
   Therefore K-K^0, L-L^0 and P-P^0 are all E_3. The plane residual has
   not been dropped in this conclusion.
4. Products of E_3 functions remain E_3 as *functions*. This is not
   coefficientwise multiplication. All displayed actual functions are
   E_1; their completed output coefficients are A_1 by weighted
   projection of Taylor tails. Thus (T-V)q_a is E_5, hence E_3.
5. With H=P-(1-t^2)L#, the numerator KH-K#H# is exactly
   KP+(1-t^2)K#L-K#P#-(1-t^2)KL#. The sign in q=-Im_#(KH)/kappa
   is correct. Expanding K=K^0+E and H=H^0+h gives the four X's and
   the exact six-product contrast, plus the explicitly retained X^3.
6. The standing coefficient phases imply (X^0)#(t)=X^0(-t).
   Its Im_# contribution is odd. The real diagonal V commutes with
   #, reflection and Pi, so taking the even part removes precisely
   those pure-standing terms and leaves the four mixed products.

These checks justify the actual R_3 in the candidate without appealing
to an old verdict. Substitution of the *completed* A into (5.1) gives
(5.3) exactly. The new error is -Im_# Pi R_L A; # preserves its global
bound, and Pi subtracts only a constant. The even version is equally
exact. Evaluating Im_# requires the separate A# transform; taking the
ordinary imaginary part of S_s A(iT) would be wrong, and the candidate
explicitly avoids it.

## 6. Full-tail pure-carrier test and nonclosure

I checked the source of (6.0), including its uniformity, from the complete
M37 derivation. At iT the angular polynomial has the form

    C_n(iT)=i^n L_n T^n E_n(T),
    1<=E_n(T)<=exp(n/(4T^2)).

The first two lower-power terms are the exact rational expressions
n(n-1)/[4(n+1/2)T^2] and
n(n-1)(n-2)(n-3)/[32(n+1/2)(n-1/2)T^4]. Its subsequent entire tail is
bounded by exp(n/(4T^2))(n/(4T^2))^3/6. The carrier projection includes
the entire 0F1(n+5/2;-z^2/4), whose full remainder after order n^-2 is
O(n^-3). Thus, for an exactly geometric multiplier, the normalized
sum is a Poisson expectation of mean mu=zsT, with

    A=-z^2/4, B=z^4/32+5z^2/8.

The exact normalized coefficients are bounded at all n. Exponential
Markov bounds with the angular weight make the part outside
[mu/2,2mu] exponentially small. On this central interval the angular
remainder is O(T^-3). The inverse Poisson moments are
E(1/X)=1/mu+1/mu^2+O(mu^-3) and
E(1/X^2)=1/mu^2+O(mu^-3), with the fixed low indices treated separately.
Expanding with the centered moment bounds up to order four proves these
estimates rather than using a formal saddle approximation.

This gives

    g_1=A/(zs)+zs/4=z(s^2-1)/(4s),
    g_2=(A+B)/(z^2 s^2)-3/8+z^2s^2/32+A/4
       =g_1^2/2+3(1-s^2)/(8s^2).

All constants can be chosen uniformly for s in the fixed compact
[xi e^-L,xi], since zs is bounded above and away from zero. No uniformity
as L->infinity is needed: L is chosen once before T->infinity.

In the finite Volterra integral set u=1-e^-y. Exactly
e^y s^2 dy=xi^2 du. At its endpoint u=0,
m(-log(1-u))=m(0)+m'(0)u+O(u^2). The complementary fixed subinterval
has an exponentially decaying weight; on the small endpoint interval
the Taylor remainder integrates to O(T^-3). The uniform O(T^-3) in
the carrier factor contributes at most that order (in fact O(T^-4)).
Thus the integral adds

    m(0)/(zxi T)
      +[m'(0)/(z^2xi^2)+g_1(xi)m(0)/(zxi)]/T^2+O(T^-3).

Choosing the remainder type below zxi makes R_L exponentially small
after normalization. The resulting coefficients are exactly

    c_1=(1-xi^2)(b^2-z^2)/(4zxi),
    c_2=c_1^2/2+[b^2-a^2+3z^2(1-xi^2)]/(8z^2xi^2).

At z=b, c_1=0 but c_2=(1-xi^2)/(2xi^2)>0. Thus the first surviving
correction is not lost under angular reconstruction or localization.
Finite-mode conventions add only a polynomial and do not affect it.

The slit-plane lemma is also valid with the stated strict threshold.
An entire F with growth at most exp(C|z|^sigma), sigma<1/2, bounded on
one ray can be rotated so that this ray is the cut negative axis.
Choose max(0,sigma)<s<1/2. On the cut annulus,
Re z^s>=cos(pi s)|z|^s. For each eta>0 the outer boundary of
F(z)exp(-eta z^s) tends uniformly to zero; the slit and shrinking inner
circle are bounded by a constant independent of eta. The maximum
principle followed by eta->0 makes F bounded entire, hence constant.
There is no missing sector boundary growth assumption.

In a proposed decomposition e^-iat F+e^iat G+Z_0, division on iT by
e^aT makes F(iT) bounded and tending to xi^2. The lemma forces
F=xi^2. The remaining permitted terms are bounded by
exp(O(sqrt T))+exp(-aT+O(T^sigma)), whereas the exact difference is
asymptotic to xi^2 c_2 e^aT/T^2. This contradiction proves Proposition
6.1. It only rejects the stated strict entire-amplitude representation
for this test input and actual V; it makes no assertion about the
completed physical A/B contrast after its possible cancellations.

## 7. Independent finite replay and its limits

I copied the exact author source to the new `replay/` directory and ran
it once with the existing interpreter:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe
      -B -X utf8 replay/exact_localized_kernel_checks.py

It exited zero. The replay JSON is byte-identical to the author JSON.
`REPLAY_RECORD.json` records the command, hashes and comparisons.
The counts are 820 beta coefficients, 41 generating-function
coefficients, 72 density coefficients and 648 quotient coefficients,
through inverse-degree order eight. No old Arb calculation was rerun.

The polynomial-grid claim is valid: the coefficient of inverse degree
n in u has degree at most n in its scalar parameter; rho's coefficient
of y^j has degree at most j+1. The convolution recurrence for m preserves
total parameter degree at most j+1, and the inverse/quotient recurrence
preserves total degree at most n. Therefore each checked identity has
degree at most eight separately in A and B; the 9-by-9 grid proves those
finite polynomial identities. It cannot prove the all-l or all-m bounds,
which were instead checked directly in Sections 2--6 above.

## 8. Reading notes and exact remaining mathematical boundary

The single optional cross-reference correction is in Section 5's sentence
"using the exact projection (4.3) before taking its bound": the exact
formula is (4.3a), and (4.3) is the bound. This is a labeling issue only;
both displayed formulas are correct. The finite nu_0 convention is
explained in Section 3 above and requires no change to the actual operator.

The actual joint endpoint asymptotic of J_A, J_(A#), B and B# is still
unproved. An arbitrarily small-type error is not automatically one
fixed E_2 function, nor has actual N been shown outside E_2. There is no
second-order nonrange theorem, nonlinear fixed-plane continuation,
distinct exact same-far-field admissible obstacle pair, or full uniqueness
proof here. The original Goal remains open. This review is ready to be
provided as independent evidence alongside a complete fresh native input;
it does not replace that check or assert that it has occurred.
