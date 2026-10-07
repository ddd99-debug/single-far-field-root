# Complete proof of the actual boundary phase countertest

This is an author proof of the exact statement in STATEMENT.md. No verifier was called by this role. All mathematical objects use the original fixed k,d and coefficient-one plane. The ball is a diagnostic actual obstacle, not an original counterpair.

## 1. Physical normalization and the exact full normal density

Use dimensionless radius t=k|x| and mu=d.x/|x|. This does not change the original k or d: the selected physical obstacle has radius 3/k. Axial symmetry of the ball and the incident plane, together with uniqueness of the outgoing direct problem, makes U a function of t,mu.

Let P_l be the Legendre polynomial normalized by P_l(1)=1. Let j_l,y_l be the real spherical Bessel functions and h_l=j_l+i y_l the outgoing spherical Hankel function. They solve

    f''+2 f'/t+(1-l(l+1)/t^2)f=0.

The original unit plane has the complete expansion

    exp(i t mu)=sum_(l=0)^infinity i^l(2l+1) j_l(t) P_l(mu).       (1)

One direct derivation projects the exponential onto P_l and integrates the Rodrigues formula by parts l times. This gives the regular radial solution j_l and the coefficient i^l(2l+1); its normalization follows at t=0. The expansion is the actual entire plane, not a truncated incidence. Formula (1) is also NIST DLMF 10.60.7, https://dlmf.nist.gov/10.60.E7 (paper_id=NIST_DLMF; theorem_id=10.60.7; arXiv_id=not applicable).

For each angular mode, the outgoing scattered radial solution is a multiple of h_l. Zero trace at t=a gives the actual total-field coefficient

    i^l(2l+1)[j_l(t)-j_l(a)h_l(t)/h_l(a)],  a=3.                 (2)

There is no exceptional real a in this formula. The Wronskian is

    j_l h_l'-j_l' h_l=i/t^2,                                   (3)

so h_l(a) cannot vanish at a>0. For completeness, the radial equation gives that t^2 times this Wronskian is constant; the elementary leading behavior j_l(t)~t^l/(2l+1)!! and y_l(t)~-(2l-1)!!/t^(l+1) gives the constant i. This is the special-function identity NIST DLMF 10.50.1, https://dlmf.nist.gov/10.50.E1 (paper_id=NIST_DLMF; theorem_id=10.50.1; arXiv_id=not applicable). We used its proof mechanism, not an unexamined normalization.

Taking the physical radial derivative k partial_t at t=a and using (3) yields the COMPLETE physical normal density

    q/k = -i/a^2 sum_(l=0)^infinity i^l(2l+1)P_l(mu)/h_l(a).

Consequently

    z(mu)= -i/a^2 exp(-i a mu)
                 sum_(l=0)^infinity i^l(2l+1)P_l(mu)/h_l(a).    (4)

This is q itself, obtained from the direct solution, not an arbitrary solution of a resonant first-kind boundary equation. The standard smooth sound-soft direct problem used here is: for a bounded obstacle with smooth boundary and connected exterior, each smooth incident Helmholtz field has a unique total field with that whole zero trace and outgoing scattered part. In the present sphere case (2) also constructs it explicitly. Uniqueness follows by the outgoing imaginary Green identity, the vanishing outgoing harmonic coefficients, and continuation; it is not the inverse uniqueness under study.

The convergence needed for (4) follows from the all-mode estimate in Section2. Alternatively, first take each Legendre coefficient of the actual smooth normal trace; (2)-(3) compute that coefficient, and the factorial bound below shows its complete Fourier-Legendre reconstruction is uniformly convergent. Thus no differentiation of an unproved approximate series is required.

## 2. Positive Hankel modulus identity and infinite tail

The explicit finite formula is

    h_l(t)=exp(it) sum_(m=0)^l i^(m-l-1)
                  (l+m)!/[2^m m! (l-m)! t^(m+1)].             (5)

It follows by induction from h_0=-i exp(it)/t, h_1=-exp(it)(1+i/t)/t, and h_(l+1)=(2l+1)h_l/t-h_(l-1). The same recurrence follows by substitution in the radial equation. This is NIST DLMF 10.49.6 with its coefficient formula 10.49.1, https://dlmf.nist.gov/10.49.E6 and https://dlmf.nist.gov/10.49.E1.

For all real t>0 and all integers l>=0,

    |h_l(t)|^2 = sum_(m=0)^l c_(l,m) t^(-2m-2),
    c_(l,m)=(2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!].                 (6)

Here is an all-l derivation, included to justify the tail without a finite numerical extrapolation. Write v=t h_l and Q=1-l(l+1)/t^2, so v''+Qv=0. Direct differentiation of M=v conjugate(v) gives

    M'''+4 Q M'+2 Q' M=0.

Formula (5) makes M a finite polynomial in 1/t. Its odd terms cancel in conjugate pairs, its constant term is one, and its highest possible degree is 2l. Write M=sum c_m t^(-2m). Comparing the coefficient t^(-2m-3) in the third-order equation gives

    c_(m+1)=(2m+1)[l(l+1)-m(m+1)] c_m/[2(m+1)], c_0=1.

This recurrence yields exactly (6), with termination at m=l. Thus every coefficient in (6) is positive. The complete statement is also NIST DLMF 10.49.17-18, https://dlmf.nist.gov/10.49.E17 and https://dlmf.nist.gov/10.49.E18 (paper_id=NIST_DLMF; theorem_ids=10.49.17,10.49.18; arXiv_id=not applicable). The DLMF surrounding derivation via the half-integer modulus formula was read; the elementary ODE proof here avoids importing an asymptotic series as an equality.

The highest coefficient is ((2l-1)!!)^2, hence

    1/|h_l(a)| <= a^(l+1)/(2l-1)!!.                            (7)

Also |P_l(mu)|<=1 for -1<=mu<=1. One proof uses the integral representation

    P_l(mu)=(1/pi) integral_0^pi
              [mu+i sqrt(1-mu^2) cos phi]^l dphi,

whose integrand has modulus at most one; the representation follows by expanding the binomial and comparing the Legendre generating function. Therefore the modulus of the lth term in (4) is at most

    t_l=(2l+1)a^(l-1)/(2l-1)!!.

The exact ratio is

    t_(l+1)/t_l=a(2l+3)/(2l+1)^2.

For a=3 and l>=25 this is less than 1/2 and decreases. Truncating after L=24 leaves the UNIFORM full tail bounded by

    T=2*51*3^24/49!! < 10^(-17).                              (8)

Both the ratio inequality and last rational inequality are checked exactly by the certificate. The uniform bound holds at every latitude, not only at the three selected points. Polynomial growth of any fixed Legendre derivative can also be absorbed by the same factorial decay, so the density is smooth.

## 3. Exact finite-head arithmetic

Set r_l=exp(-ia)h_l(a). Formula (5), or the following recurrence, shows r_l is a Gaussian rational at a=3:

    r_0=-i/a, r_1=-1/a-i/a^2,
    r_(l+1)=(2l+1)r_l/a-r_(l-1).

At each rational mu in {-1,1/2,1}, P_l(mu) is rational by

    P_0=1, P_1=mu,
    P_(l+1)=((2l+1)mu P_l-l P_(l-1))/(l+1).

Thus

    S_mu=(-i/a^2)sum_(l=0)^24 i^l(2l+1)P_l(mu)/r_l

is computed in exact rational real and imaginary arithmetic. The finite head of z is exp(-i a(1+mu)) S_mu. For each real rational t=a(1+mu), Taylor's integral remainder gives

    |exp(-it)-sum_(n=0)^80 (-it)^n/n!| <= |t|^81/81!,

because the modulus of every real-variable derivative of exp(-it) is one. Multiplying this error by |Re S_mu|+|Im S_mu| and adding T from (8) gives a rigorous bound on EACH coordinate error. No machine float enters the certificate assertions.

The executable exact_phase_certificate.py checks these strict rational boxes for the actual infinite sum:

| mu | Re z | Im z |
|---|---|---|
| -1 | (5788/10000,5789/10000) | (-21084/10000,-21083/10000) |
| 1/2 | (4112/10000,4114/10000) | (-294/10000,-292/10000) |
| 1 | (-1846/10000,-1844/10000) | (1398/10000,1401/10000) |

Every finite Gaussian rational sum, exponential error bound and total coordinate error is preserved in exact_phase_certificate.json. The raw execution reports ALL EXACT ASSERTIONS PASSED. The earlier floating diagnostic is saved separately and is not a proof premise.

## 4. Convex geometry and every constant-phase repair

Let v_1=z(-1), v_2=z(1/2), v_3=z(1), considered as vectors in R^2, and det(v,w)=Re(v)Im(w)-Im(v)Re(w). Rational interval arithmetic from the above boxes gives

    det(v_1,v_2) in (8499133/10000000,2126237/2500000),
    det(v_2,v_3) in (1301463/25000000,2612633/50000000),
    det(v_3,v_1) in (30766663/100000000,48171/156250).

In particular all three determinants exceed 1/20. The identity

    det(v_2,v_3)v_1+det(v_3,v_1)v_2+det(v_1,v_2)v_3=0

shows that zero is a strictly positive barycentric combination of the three vertices. Their triangle is nondegenerate, since its signed twice-area is the positive sum of the three determinants. The boxes also give |v_i|<3, so each edge has length less than 6. The distance from zero to the line through v_i,v_(i+1) is

    det(v_i,v_(i+1))/|v_(i+1)-v_i| > 1/120.

Since zero is inside the triangle, the closed disk of radius 1/120 lies strictly inside all three defining half-planes and hence strictly inside the triangle. Each real linear functional z -> Re(exp(-i alpha)z) of unit norm therefore has maximum over the three vertices greater than 1/120 and minimum less than -1/120. Multiplication by the positive original k proves assertions1-2.

This tests the stronger alternative of choosing the best constant phase for each obstacle; merely finding a negative real part at one point would not have tested that alternative.

## 5. Strictly positive smooth cancellation weight

Choose one point at each of the three latitudes and disjoint small caps around them. Choose nonnegative smooth functions eta_i supported in the caps and normalized by integral eta_i dS=1. By continuity the three averaged values

    w_i=integral eta_i(x) [q(x)/(k p(x))] dS(x)

can be made arbitrarily close to v_i. Strict positivity of all three cyclic determinants is open, so the caps may be chosen with zero still strictly inside the w_i triangle. There are then positive lambda_i with sum lambda_i w_i=0. The vectors w_1,w_2 are linearly independent.

Let B=integral_(partial D) q/(kp) dS. For a small epsilon>0 solve the two-real-dimensional linear equation

    delta_1 w_1+delta_2 w_2=-epsilon B.

Its solution depends linearly on epsilon, so for sufficiently small positive epsilon, lambda_1+delta_1 and lambda_2+delta_2 stay positive. Define

    b=epsilon+(lambda_1+delta_1)eta_1
                    +(lambda_2+delta_2)eta_2+lambda_3 eta_3.

Then b is smooth, b>=epsilon>0 on the complete sphere, and integral b q/(kp)=0 exactly. This proves assertion3; multiplying by k changes nothing. No finite sampling argument substitutes for this exact continuity and linear-algebra construction.

## 6. The tested variable-phase repair and the actual scalar sign failure

The exact demodulated field F=p^(-1)U satisfies

    Delta F+2ik d.grad F=0,
    F|partial D=0, F=1+O(1/r).

Write F=A+iB. Its real system is

    Delta A-2k d.grad B=0,
    Delta B+2k d.grad A=0.                                     (9)

It is not a scalar real convection-diffusion equation for A. At the shadow pole mu=1, the certified box has Re(q/p)<0. Taylor expansion into the exterior along the normal gives

    Re F(x+s nu)=s Re(q(x)/p(x))+O(s^2)<0

for all sufficiently small s>0. Yet Re F tends uniformly to one at infinity and is zero on the complete sphere. This proves assertion4 and supplies a direct actual-field failure of the tempting maximum-principle step.

The remaining repair is to choose a nonconstant real phase theta and set V=exp(-i theta)F so its boundary normal derivative is nonnegative where the density is nonzero. Substitution gives the EXACT transformed equation

    Delta V+2i(kd+grad theta).grad V
       +[i Delta theta-2k d.grad theta-|grad theta|^2]V=0.       (10)

Thus the phase alignment adds drift and zeroth-order terms. In particular it does not supply a scalar ordered elliptic equation. If theta differs for the two physical fields, their transformed equations differ as well; their common original outer data cannot be compared as data for one unchanged real operator. If theta is cut off near the wall, the original exterior normalization is retained, but the same terms in (10) remain in the cutoff region. A global phase may in addition have topological obstructions, but none is needed for this countertest.

Equation (10) is the fully executed repair audit: it identifies exactly the terms that a proposed variable-phase comparison would have to control. It does not claim that every possible phase-dependent method fails.

## 7. Static-pair scope, first false line, and terminal effect

For the unchanged hypothetical one-active pair, D_j=A_j union C with all original walls and hidden fields retained, one may form F_j=p^(-1)U_j and Q_j=q_j/p on EACH actual wall. The common full outer Cauchy data imply equality of F_1,F_2 and their derivatives in the unbounded common exterior. They do not remove the imaginary coupling in (9), nor give a sign for either Q_j in hidden regions.

The first FALSE line in the tested route is: 'actual coefficient-one plane incidence and outgoingness imply Q_j lies in some closed half-plane through zero.' The ball above satisfies every individual physical hypothesis and refutes that line, including obstacle-dependent rotation. The positive-weight variant is also false by Section5. A pair-specific consequence of exact equality could conceivably be stronger; it has not been ruled out or established here. Thus the theorem does not eliminate any hypothetical same-data pair and must not be presented as doing so.

No old stress/source/moment identity is asserted as the new result. The physical sphere normal density is obtained from the full direct problem, all angular modes and the actual unit plane. The remaining first open arrow is precisely the joint two-density restriction stated in STATEMENT.md. Original uniqueness and an exact original counterpair remain unresolved.

## 8. Reproduction and dependency boundary

Run the already-installed interpreter on exact_phase_certificate.py from this workspace. It uses only Python standard-library fractions, math, pathlib and json, writes exact_phase_certificate.json, and reports the strict rational assertions. No package installation, alternate interpreter, service, external paid API or verifier is needed. The analytic identification with the actual field and the all-l estimate are Sections1-2; the code alone without them would not certify an infinite physical field.

Only standard separation of variables for the actual sphere, Legendre completeness, Taylor's theorem, the explicitly proved radial formulas, elementary convex geometry, and smooth bump functions are used. Native theorem search returned no applicable new theorem; its real outputs and the NIST source search are saved. NIST formulas are stated with all variables and signs above, and the necessary mechanisms are proved. No historical verdict is a premise. No C085 repair theorem, old phase theorem, or source-moment identity is needed for the selected theorem.
