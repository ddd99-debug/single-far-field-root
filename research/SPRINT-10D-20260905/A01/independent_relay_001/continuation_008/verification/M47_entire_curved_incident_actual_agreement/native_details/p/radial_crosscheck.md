# Independent crosscheck of the factorial, radial and holomorphic bridges

Run: `20260908T223900Z_982211459ab4`  
Mode: `AUDIT_RH`; same packet-only visibility and configured mathematical role.  
Terminal verdict for this bounded crosscheck: `PROVED`.

This is a separate reconstruction of the main proof's Sections 2–4 and the invoked normalized-Bessel limit from ACTUAL_BESSEL_SYMBOLS_v3 Section 3. It does not rerun the finite first-order certificate or check external-source attribution. The canonical infinite row equation and the quoted exact elementary Bessel/Hankel identities are used in their displayed forms; no historical status is used.

## Section 2: the actual factorial forcing estimate

1. The whole-tail estimate |S_j|<=|q_j|+30j H*_(j-2)||S||_infinity supplies an A1 bound once boundedness of S is established. Indeed j!/(2j-3)!! is at most a polynomial times a geometric factor, while j H*_(j-2) is a fixed polynomial times a geometric factor divided by (j!)^2. Thus both right-side terms are bounded by C A^j/j!, after enlarging A. This is an estimate on every sufficiently large row, not a truncation inference.
2. Y_j=S_j-S_(j+2) preserves the bound. In the triangular B formula, the diagonal polynomial factor is absorbed into a larger geometric constant. Its parity tail is bounded by the full factorial tail sum, which is at most twice its first term once j is sufficiently large. The incident coefficients have the same bound from |j_l(a)|<=a^l/(2l+1)!!. Consequently X and Y satisfy the stated A1 bound, conditional on the independent canonical inverse proof.
3. On a fixed radius R=a or b, the ratios h_l(R)/h_l(a) and h_l'(R)/h_l(a) have at most geometric growth times a polynomial in l. The positive Hankel bound gives the first assertion, and h_l'=h_(l-1)-(l+1)h_l/R gives the second. Finitely many initial orders cause no difficulty.
4. The finite Legendre coefficient formula has coefficient sum bounded by C^l, and any fixed number of derivatives adds only a polynomial in l. Therefore each relevant angular series is bounded by a sum C A^l(1+|t|)^l/l!, after adjusting A, hence by C exp(B|t|). The explicit incident derivative it exp(iRt) satisfies the same type of bound. Conjugate reflection K# has the same bound; products and multiplication by fixed polynomials preserve finite exponential type after increasing B.
5. Direct multiplication of f=-(Psi K+bar(Psi)K#)/kappa with partial_r Wp=A+Psi^2 L gives exactly the three displayed modes -1,1,3. The middle term uses Psi^2 bar(Psi)=(1-t^2)Psi. Thus no azimuthal component is dropped, and all three amplitudes are entire functions of t of finite exponential type.
6. For any amplitude F with |F(z)|<=C exp(A|z|), Cauchy's estimate at radius n/A gives |[t^n]F|<=C(eA/n)^n<=C(eA)^n/n! for n>=1; the constant term is handled separately. This justifies the precise factorial Taylor coefficient bound, with a potentially enlarged geometric constant.
7. A Taylor polynomial through degree l-|m|-1, multiplied by Psi^m for m>=0 or bar(Psi)^|m| for m<0, is the restriction of a Cartesian polynomial of total degree at most l-1. Its degree-l spherical-harmonic projection is zero. On the real sphere the transverse factor has modulus at most one. The remaining Taylor tail beginning at l-|m| is bounded by C B^l/l!: the fixed shift contributes only a polynomial in l, which is absorbed geometrically. Testing against a unit L2 harmonic adds at most sqrt(4pi). This proves the full A1 estimate and exact absence of all other azimuthal modes.

## Section 3: resonance correction

1. The flux equality has the stated sign. At either boundary, Im(bar(Wp)partial_r Wp)=-kappa_R Im(bar(Psi)Q_R). Equality of the radius-squared integrated fluxes thus yields the displayed relation. At a zero, the Wronskian gives y1(R)=-1/(R^2 kappa_R), so tau=a^2 kappa_a/(b^2 kappa_b). Consequently Im delta_plus=0.
2. The numerator of the projection of Psi bar(Psi)^2 onto bar(Psi) is integral |Psi|^4=32pi/15 and the denominator is integral |Psi|^2=8pi/3. Their ratio is 4/5. Psi^3 has azimuthal order three and no degree-one component.
3. The displayed h_a is real because delta_plus and tau kappa_a are real and the quadratic terms occur as a conjugate pair. Its projection gives exactly delta_plus Psi+delta_minus bar(Psi), so the signs in F_b-tau F_a cancel. No division by Psi occurs, including at its polar zeros. The finite polynomial correction preserves both the factorial tail and the finite azimuthal support.

## Section 4: exclusion of all additional resonances

1. For l>=2, every positive coefficient with fixed positive m in |h_l(r)|^2 increases with l, and the additional coefficients are positive. Thus |h_l(r)|^2>|h_1(r)|^2. The phase derivative is positive and equal to 1/(r^2|h_l(r)|^2).
2. From h1(r)=-exp(ir)(1+i/r)/r and the two consecutive tangent branches, the phase increment between a and b is exactly pi for l=1. For every l>=2 it is therefore strictly between zero and pi.
3. Im[h_l(b)/h_l(a)]=Delta_l/|h_l(a)|^2, so Delta_l>0 for all l>=2. At l=0, Delta_0=sin(b-a)/(ab), which is nonzero because b-a lies strictly between pi and 3pi/2. No angular degree is omitted by this argument.

## The invoked normalized Bessel limits, with the entire remainder

Put A=R^2/4, J_l=(2l+1)!! j_l(R)/R^l and U_l=-R^(l+1)y_l(R)/(2l-1)!!. The complete normalized series in the packet give

    J_l = sum_m (-A)^m/[m! (l+3/2)_m],
    U_l = sum_m (-A)^m/[m! (1/2-l)_m].

1. The first series satisfies |J_l-1|<=exp(A/(l+3/2))-1, so J_l tends to one.
2. For 1<=m<=l, the mth term of U_l is positive and equals the integral on [0,1] of

    A^m x^(l-m-1/2)(1-x)^(m-1)/[m!(m-1)!].

This follows from the beta integral; the half-integer denominator has exactly m negative factors in this range.
3. Its omitted integral on [0,delta] is at most

    2 sqrt(delta) delta^l (A/delta)^m/[m!(m-1)!].

Summing over m<=l is bounded by the displayed full convergent positive series, and hence by C_delta delta^l.
4. For the original-series tail m=l+s, s>=1, the exact identity is

    (1/2-l)_(l+s) = (-1)^l (1/2)_l (1/2)_s.

Since (l+s)!>=l! s!, its absolute sum is bounded by

    A^l/[l!(1/2)_l] * sum_(s>=1) A^s/[s!(1/2)_s].

The prefactor has ratio A/[(l+1)(l+1/2)] and therefore decreases faster than every geometric sequence. This is O_delta(delta^l) for each fixed positive delta.
5. The extra density terms with m>l integrated on [delta,1] are at most

    delta^(-1/2) sum_(m>l) (A/delta)^m/[m!(m-1)!].

This factorial tail is likewise O_delta(delta^l). Thus all portions of the original series and the added density have been accounted for; there is no unestimated m>l part.
6. For fixed delta in (0,1), the resulting density is bounded on [delta,1]. Its integral against x^l tends to zero, for example by the bound C_delta/(l+1). Combined with the full remainder, this proves U_l tends to one. Since J_l and U_l are real for real R, the eventual bounds 1/2<=J_l,U_l<=2 are justified simultaneously at both fixed radii.

## Quantitative determinant and coefficient estimates

1. In the eventual tail, j_l(a),j_l(b)>0 and y_l(a),y_l(b)<0. Therefore

    Delta_l = j_l(b)|y_l(a)| - j_l(a)|y_l(b)|.

The ratio of the second positive term to the first is at most 16(a/b)^(2l+1), using the four factors bounded between 1/2 and 2. This is eventually at most 1/2.
2. Since D_l/E_l=1/(2l+1), the first term is at least (b/a)^l/[4a(2l+1)]. Keeping half of it gives exactly

    Delta_l >= (b/a)^l/[8a(2l+1)].

3. Applying this reciprocal bound to Cramer's formulas gives the two displayed inequalities for A_lm and B_lm, with all fixed radius factors absorbed into C. The numerator for B is j_l(a)F_b-j_l(b)F_a, in the order written; no signs or radius powers change.
4. D_l/l!=binomial(2l,l)/2^l<=2^l, while E_l>=(l+1)!. Combining these with the A1 forcing gives |A_lm|<=C H^l and |B_lm|<=C H^l/(l!)^2. Polynomial factors in l are absorbed into H, and finitely many nonresonant low degrees and the assigned degree-one coefficients are absorbed into C.
5. At degree one, j1(a)=j1(b)=0, and F_b=tau F_a with tau=y1(b)/y1(a). Thus A_1m=0 and B_1m=F_a/y1(a) satisfy both traces. The finite coefficient choice has no convergence implication.

## Global holomorphic convergence and outgoing convergence

1. The split is algebraically exact: y_l=(h_l-j_l)/i, so A j_l+B y_l=(A+iB)j_l-iB h_l. The signs in v2 and Zs are correct even when the coefficients are complex.
2. For the finite azimuthal orders, the solid harmonic H_lm is a Cartesian homogeneous polynomial. The finite Legendre formula writes it as sums of (x+iy)^m z^(l-2q-m)(x.x)^q, or with x-iy for negative m, times coefficient and normalization factors bounded by C^l times a fixed polynomial in l. Consequently, on a complex Euclidean ball of radius M, |H_lm|<=C^l(1+l)^q M^l. This bound involves x.x, not |x|^2, and is valid on complex points without choosing a square-root branch.
3. In the regular radial series, (2l+2s+1)!!>=E_l(2l+3)^s. Since |x.x|<=M^2, its absolute value is bounded by E_l^(-1) exp(M^2/[2(2l+3)]). After multiplication by the geometric regular coefficients and the solid-harmonic bound, the entire sum is bounded by a convergent factorial series on every fixed complex ball. This is normal convergence on all of C^3, not merely on a finite-radius domain.
4. Every term is entire. Uniform convergence on slightly larger compact balls and Cauchy's inequalities justify convergence of every complex derivative. The Helmholtz equation follows termwise. Explicitly, for a harmonic homogeneous polynomial H_l and q=x.x,

    Delta(H_l q^s)=2s(2l+2s+1) H_l q^(s-1),

and the adjacent radial-series coefficients cancel this factor with the +1 term. This also verifies the equation at the origin, without a polar-coordinate singularity.
5. The outgoing coefficients satisfy, on each a<=r<=M,

    |B_lm h_l(r)| <= C H^l D_l/[a^(l+1)(l!)^2]
                      <= C (2H/a)^l/l!.

The fixed exponential Hankel factor is absorbed into C. Fixed radial derivatives add only polynomial/geometric factors through the derivative recurrence, and fixed angular or Cartesian derivatives have the same harmless effect because r>=a>0. Thus the outgoing series converges smoothly up to the inner sphere on every compact radial interval.
6. Its inner-sphere trace has A1 coefficients. The smooth outgoing spherical Poisson solution for that trace has exactly the modal coefficients -iB_lm h_l(r). Identifying with this Poisson solution on compact radial intervals proves the outgoing condition and smooth far field without passing the infinite series through a nonuniform large-radius asymptotic.

## Findings and scope

Critical errors: none in these reconstructed bridge steps. Gaps: none. No first unsupported implication was found within this bounded crosscheck. The existence and norm control of the canonical infinite inverse and the external-reference checks remain assigned to the root audit. No finite-measure Herglotz representation, global real-space bound, endpoint graph control, or original fixed-plane result is inferred.
