# S3 first exact contiguous calculation

AUTHOR_RESEARCH; not independently reviewed. Fixed arbitrary z=kR>0,
D=B_R, p=exp(ik x_3), outward material normal, h_l=j_l+i y_l,
Q_l=-ik/(z^2 h_l), q(t)=sum_(l>=0)(2l+1)i^l Q_l P_l(t).
Every sum below is infinite and converges absolutely at this fixed radius.

Put T_l=|j_l/h_l|^2 and s_l=conjugate(h_l)/h_l=2j_l/h_l-1.
The adjacent Wronskian is

    h_(l+1) conjugate(h_l)-conjugate(h_(l+1)) h_l=-2i/z^2.

Consequently, exactly,

    1/(h_l h_(l+1))=(i z^2/2)(s_l-s_(l+1)),
    Im(Q_l Q_(l+1))=-(k^2/z^2)(T_l-T_(l+1)).             (1)

This is a difference of ACTUAL scattering probabilities, with no termwise
sign assumption on T_l-T_(l+1). The radial recurrence also gives

    Q_l Q_(l+2)=z/(2l+3)
                    [Q_l Q_(l+1)+Q_(l+1) Q_(l+2)].       (2)

Let b_l=(l+1)(l+2)/(2l+3)^2 for l>=0, b_(-1)=0, and
c_l=b_l+b_(l-1), c_(-1)=0. Since
b_l=1/4-1/[4(2l+3)^2], c_l is strictly increasing. Thus

    sum_(l>=0) [2(l+1)(l+2)/(2l+3)] Im(Q_l Q_(l+2))
      =-(2k^2/z) sum_(l>=0)(c_l-c_(l-1)) T_l < 0.       (3)

This strict sign belongs to the WHOLE off-diagonal part of one physical
even moment. It is not yet the sign of that entire moment. Strictness
uses T_l>0 for all sufficiently large l; the leading Bessel series gives
j_l(z)>0 there, while the real-axis Wronskian excludes h_l(z)=0.

The exact physical moment is

    (4pi R^2)^(-1) integral_wall (1-t^2) q(t)q(-t) dS
      = sum_(l>=0) A_l Q_l^2
         +sum_(l>=0) [2(l+1)(l+2)/(2l+3)] Q_l Q_(l+2),  (4)

where

    A_l=(2l+1)/2 -(2l+1)/[2(2l-1)(2l+3)].

This follows by applying tP_l=((l+1)P_(l+1)+lP_(l-1))/(2l+1)
twice; i^(l+2)=-i^l supplies the off-diagonal sign. In particular the
constant-speed moment does not silently replace the even moment (4).

The first open arrow in this calculation is to control the remaining
diagonal imaginary sum in (4), or find a complete physical moment
whose full imaginary part has a strict sign. Equation (3) alone does
not close the exceptional-radius condition. No total-cross-section
monotonicity or CB consequence is inferred.

## Tail justification

For fixed z, |Q_l|<=C_z z^l/(2l-1)!!, and
|j_l|<=C_z z^l/(2l+1)!!. Therefore T_l has a two-factorial squared
bound, and Q_l Q_(l+2) and every polynomially weighted Q_l^2 are
summable. This justifies Legendre products and integrals, index shifts,
and the summation by parts in (3); the terminal term c_N T_(N+1)
tends to zero. No finite-mode approximation is made.

## Scope

S3 uses the displayed exact response from source_author_S1/001 and
the precise conditional target in M_SOURCE_DOMAIN_005 and S1/006-008.
The source-to-general-CB link is not a dependency of this calculation.
No field is evaluated in any solid, and no second obstacle is introduced.

## Reproduction

Reproduce (1) from the adjacent j,y Wronskian, (2) from the three-term
Hankel recurrence, then substitute both into the Legendre moment (4).
No floating computation, radius scan, public search or service call is used.
