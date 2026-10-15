# C138 restricted algebraic-patch theorem — statement packet 001

Status at freeze: AUTHOR_CANDIDATE, not independently verified or accepted.
RH_MODE: RETHLAS_ONLY. This packet does not assert the unrestricted target T_sph.

## Exact field and normalization

Fix arbitrary k>0, d in S^2, a>0 and c in R^3. The incident field is exactly exp(ik d dot x), with coefficient one. Let U_B be the total sound-soft scattering field of B_a(c), continued by its complete spherical series to R^3 minus {c}. Put

    A=ka,
    rho=k |(x-c)-((x-c) dot d)d|,
    z=k (x-c) dot d,
    t=sqrt(rho^2+z^2).

After removing only the constant nonzero factor exp(ik d dot c), this continued field is

    V_A(t,z)=exp(iz)+(i exp(it)/t) sum_(l=0)^infinity
       a_l(A) Q_l(i/t) P_l(z/t),

    a_l(A)=(2l+1)j_l(A)/h_l^(1)(A),
    Q_l(w)=sum_(m=0)^l (l+m)!/[m!(l-m)!] (w/2)^m.

Here j_l and y_l are the standard real spherical Bessel functions, h_l^(1)=j_l+i y_l, and P_l is the Legendre polynomial. Every angular degree and the entire outgoing tail are retained.

## Restricted theorem

Let I be a nonempty open real interval and let gamma:I -> R^2, gamma(s)=(rho(s),z(s)), be a smooth embedded regular arc with rho(s)>0. Suppose a nonzero real polynomial P(rho,z) vanishes on gamma(I), and

    V_A(sqrt(rho(s)^2+z(s)^2),z(s))=0

for every s in I. Then

    rho(s)^2+z(s)^2=A^2

for every s in I.

Thus the only algebraic open off-axis meridian patches of the simultaneous real/imaginary zero set are patches of the original sphere. In particular there is no such patch in 0<t<A. The assertion concerns a single open patch, not just an entire algebraic wall. “Algebraic patch” means containment in the zero set of a nonzero polynomial; the parametrization itself need not initially be assumed analytic or polynomial.

## Physical consequence in the stated CB setting

Let D be any bounded C-infinity sound-soft obstacle admissible in the current CB class, with connected own exterior, c in D, and closure(D) compactly contained in B_a(c). Impose the additional, explicit condition that some nonempty relatively open patch of boundary(D) is contained in the zero set of a nonzero real polynomial in the three Cartesian coordinates. Then D and B_a(c) have unequal complete complex far fields for the same coefficient-one incident plane exp(ik d dot x).

Equivalently, under a hypothetical equality of those far fields for an unrestricted smooth D, the entire boundary must be axisymmetric about c+R d, and none of its nonempty open off-axis meridian arcs can be algebraic. All boundary components are covered by the comparison and tangency argument. No star-shapedness or radial graph is inferred.

## Explicit non-conclusions

This is an additional-algebraic-patch theorem, with no frequency restriction. It does not prove that a general C-infinity or real-analytic common-zero wall has an algebraic patch or a meromorphic end. It does not prove T_sph for arbitrary smooth D, general N/CB uniqueness, a counterpair, or pointwise nonvanishing of the sphere field. Isolated complex zeros do not refute T_sph. No new result is accepted before independent actual verification.
