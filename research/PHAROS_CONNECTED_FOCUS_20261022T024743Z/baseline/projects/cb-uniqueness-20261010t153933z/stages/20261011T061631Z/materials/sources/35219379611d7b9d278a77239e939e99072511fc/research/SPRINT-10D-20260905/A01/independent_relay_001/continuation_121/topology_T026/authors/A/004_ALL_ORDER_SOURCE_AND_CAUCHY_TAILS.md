# A004 — all-phase source restrictions and explicit complete Cauchy tails

AUTHOR_RESEARCH. Apply to the exact generator A003, with no finite-mode replacement. Put M=||h1||_L1+||h2||_L1, r_*=min a>rho, R_*=max b, tau=rho/r_*<1. Constants in this record depend on these actual finite quantities, not on a presumed uniform geometry class.

## 1. An exact source constraint visible at every order

For every REAL transverse harmonic polynomial Q(y1,y2), including every degree, phi(y)=exp(-iy3)Q(y1,y2) solves (Delta+1)phi=0. If the generator has zero trace on a complete wall Gamma enclosing K, Green's identity on its interior gives

    integral_Gamma exp(-iz) Q(x1,x2) q_Gamma(x)dS
       =integral_K [h2(y)-i h1(y)] Q(y1,y2)dy,        (A004.1)

where q_Gamma is the MATERIAL-outward derivative of the same U. Proof: the auxiliary U is a smooth globally defined forced field with (Delta+1)U=-sigma; its zero wall removes the U partial_nu(phi) term. The explicit potential inside the material is an auxiliary solution, never an assumed physical fluid continuation.

The SAME right side must hold at A and at B after both zero walls. In particular, for the one-real-density subgenerator h2=0,

    integral_Gamma Re(exp(-iz)q_Gamma) Q dS=0
       for EVERY real transverse harmonic polynomial Q.       (A004.2)

The constraint applies to the actual q only after the full zero-wall identification; q is not independently specified. This is an exact infinite family, not sampled phases or additional positive flux. It isolates a genuine restriction of the one-real-density source proposal. The unrestricted two-density generator is not subject to the vanishing in (A004.2).

For Q_n=(x1+i x2)^n, obtained from its two real harmonic parts,

    |integral_Gamma exp(-iz)q_Gamma Q_n dS| <= M rho^n. (A004.3)

These phase-sensitive exponential-type bounds also hold for rotated transverse complex coordinates. They retain the fixed original plane factor. They are useful tests of the proposed source support, not sufficient Cauchy conditions and not a universal obstruction for original obstacles whose fields need not admit this inward support representation.

Equivalently the entire Fourier transform defining (A003.4) obeys

    |f(zeta)| <= M exp(rho |Im zeta|)/(4pi)

at complex vectors zeta, with its physical restriction on the unit sphere. For h2=0 the forward amplitude f(e3)=i integral h1/(4pi) is purely imaginary. For general h2 both components are present. No optical or reciprocity sufficiency is inferred.

## 2. ALL spherical coefficients, including every m

Use real orthonormal Y_lm and h_l^(1)=j_l+i y_l. The outgoing addition formula for |y|<r gives

    s(r omega)=sum_(l>=0,m=-l..l) c_lm h_l^(1)(r)Y_lm(omega),
    c_lm=i integral_K sigma(y)j_l(|y|)Y_lm(y/|y|)dy
         =-integral_K exp(iy3)[h1(y)+i h2(y)]
                        j_l(|y|)Y_lm(y/|y|)dy.        (A004.4)

Values at y=0 use the regular limiting solid harmonic. These are construction unknowns constrained by one actual compact source; none is chosen as a physical loading. No m=0 restriction or angular symmetry is assumed.

For completeness the radial estimates used here are

    |j_l(t)| <= t^l/(2l+1)!! exp(t^2/[2(2l+3)]),
    |h_l^(1)(r)| <= (2l-1)!! r^(-l-1) exp(r),
    |(h_l^(1))'(r)| <= (3l+1)(2l-1)!! r^(-l-2)exp(r).

The first follows by absolute summation of
j_l(t)=t^l sum_(m>=0)(-t^2/2)^m/[m!(2l+2m+1)!!].
The second follows by reversing the exact finite outgoing polynomial
h_l^(1)(r)=(-i)^(l+1)exp(ir)r^(-1) sum_(m=0)^l (l+m)!/[m!(l-m)!](i/(2r))^m;
the relative coefficient of degree j in r is at most r^j/j!.
The last follows from h_l'=l h_l/r-h_(l+1) and (2l+1)!!=(2l+1)(2l-1)!!. These are the same explicit normalized formulas reconstructed in the read C098 proof section1; no old sphere sign certificate is a premise.

## 3. Explicit tails for both value and actual normal

The addition theorem and Cauchy–Schwarz give

    sum_m |Y_lm(eta)Y_lm(omega)| <= (2l+1)/(4pi),
    sum_m |Y_lm(eta)| |grad_S Y_lm(omega)|
       <= (2l+1)sqrt(l(l+1))/(4pi).

Together with the preceding bounds, the ENTIRE degree-l contribution obeys on r_*<=r<=R_*

    |s_l(x)| <= C0 tau^l,
    |grad s_l(x)| <= C1(4l+2)tau^l,
    C0=M exp(R_*+rho^2/6)/(4pi r_*),
    C1=M exp(R_*+rho^2/6)/(4pi r_*^2).             (A004.5)

Here the gradient is Cartesian, including radial and angular derivatives. The estimate uses all m via the addition theorem, not a count of selected coefficients. Therefore, for every integer L>=0,

    |sum_(l>L) s_l| <= C0 tau^(L+1)/(1-tau),
    |sum_(l>L) grad s_l|
       <= C1 tau^(L+1)[(4L+6)/(1-tau)+4tau/(1-tau)^2]. (A004.6)

Since an actual unit normal has norm one, the second bound controls the omitted normal derivative on BOTH complete moving real walls. The plane p and its derivative are retained exactly. These formulas pay the Cauchy tails once the actual M,rho,r_*,R_* are bounded; they do not manufacture a small residual or certify any presently unknown h1,h2,a,b.

For each fixed higher derivative order, differentiating the exact radial polynomial and the spherical harmonics adds a fixed polynomial in l on a smaller clearance region, so the same strict ratio supplies local smooth convergence. Only first derivatives are needed in (A004.6).

## 4. Exact limit of this calculation

(A004.1)-(A004.6) provide a concrete source family, its phase restrictions, and its complete Cauchy tails. They supply no solution of A003.5, no bounded inverse, and no new geometry uniqueness range. A finite moment fit, a good truncated residual, or a change of source density at fixed walls cannot be reported as a physical pair. A005 tests the last purported correction mechanism exactly.

Reproduction requires the displayed convergent source integrals, radial series, addition theorem, Green's identity, and sums of geometric series. No computational claim or new numerical experiment is made. No verifier has been called.
