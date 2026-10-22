# Complete cancellation of the growing polynomial part

Same Stage11 B recovery. 2026-10-14. PHAROS. AUTHOR_UNVERIFIED.
No native call is authorized. This is one further part of the entire
arbitrary-Q3 proof, using the complete recurrence of Parts I--II.
It supersedes the unpaid high-coefficient step at the end of the
interrupted WHOLE_Q3_DEVELOPING.md, whose original bytes are preserved.

## 1. Additional local notation

Use a,e,c,g,d1,d2,u,Lambda,I,J,V,A_l,H4,H6 as defined in
RECOVERY_HIGH_COEFFICIENTS.md. All these definitions and the full
recurrence are included in WHOLE_Q3_RECOVERY.md. Put

    ell0=-tau'/(2tau),
    Z2=n^4 H4/24+n^3(I Lambda+H4/4-aev)
                                      +n^2 K2+n K1+O(1),
    SJ=-(5a^4-6a^2 e^2+5e^4)/12,
    SI=-133(a^4+e^4)/12+23a^2 e^2/2-6aev-Lambda V.

K2 and K1 are coefficients of the ACTUAL unique second inverse Z2;
they are not free choices or new inverse problems. If the complete
second source before its inverse is

    E2/h_n=n^4 g4+n^3 g3+n^2 g2+n g1+O(1),

then, by expanding -(n+5)/(n+4), their exact equations are

    A2 K2=-g2-g3+4g4=:F2,
    A2 K1=-g1-g2+4g3-16g4=:F1.                    (C1)

Every g_j is obtained from the entire first forced state using the
same complete finite recurrence. In particular no seventh-wall sum
or first-inverse primitive is removed from g1. All the g_j needed
here, and every coefficient of the complete third source, are printed
in the expanded coefficient appendix of the whole manuscript.

Define the following LOCAL geometric function T0. In this one formula
a1=a', a2=a'', e1=e', e2=e'', u1=u', x1=x', y1=y', and l=ell0.
These are derivative aliases, not additional independent data.

```text
T0 = -551*a^6/180 + 67*a^4*e^2/12 + a^4*l*u/6 - 11*a^4*tau^2/12 - 5*a^4*u^2/6 + a^4*u1/12
   + a^3*a1*l/6 - 5*a^3*a1*u/3 + a^3*a2/12 + 11*a^3*c/3 - 5*a^3*e*tau*u/12 + 37*a^3*e*v/6 - 5*a^3*e1*tau/3
   - a^3*l*u*y/12 - 11*a^3*tau^2*y/24 - 21*a^3*tau*u*x/8 + a^3*tau*x1/8 + 5*a^3*u^2*y/12 - a^3*u*y1/24 - a^3*u1*y/24
   + a^2*a1*e*tau/2 - 67*a^2*e^4/12 - a^2*e*e1*u/2 + a^2*e*g + a^2*e*tau^2*x/4 - 3*a^2*e*tau*u*y/4 - a^2*tau*u*v/2 + a^2*v^2
   + a*a1*e^2*u/2 - a*a1*e*tau*y/4 + a*a1*e*u*x/4 - a*a1*tau*v/2 - a*c*e^2 - a*d1*e/2 - a*d2*e/2
   - 5*a*e^3*tau*u/12 - 37*a*e^3*v/6 + a*e^2*e1*tau/2 + a*e^2*tau^2*y/4 + 3*a*e^2*tau*u*x/4 + a*e*e1*tau*x/4 + a*e*e1*u*y/4
   + a*e*l*tau^3/4 - a*e*l*tau*u^2/4 - a*e*tau^3*u/8 + a*e*tau*u^3/8 + a*e*tau*u*u1/4 + 3*a*e*tau*u*x^2/8 + 3*a*e*tau*u*y^2/8
   + a*e1*u*v/2 - a*g*v - a*tau^2*v*x/8 + 3*a*tau*u*v*y/4 + a*u^2*v*x/8 - 5*a1*e^3*tau/3 - a1*e*u*v/2 + c*e*v
   + 551*e^6/180 - e^4*l*u/6 + 11*e^4*tau^2/12 + 5*e^4*u^2/6 - e^4*u1/12 - e^3*e1*l/6 + 5*e^3*e1*u/3 - e^3*e2/12 - 11*e^3*g/3
   - e^3*l*u*x/12 - 11*e^3*tau^2*x/24 + 21*e^3*tau*u*y/8 - e^3*tau*y1/8 + 5*e^3*u^2*x/12 - e^3*u*x1/24 - e^3*u1*x/24
   - e^2*tau*u*v/2 - e^2*v^2 - e*e1*tau*v/2 - e*tau^2*v*y/8 - 3*e*tau*u*v*x/4 + e*u^2*v*y/8.
```

Set

    T=T0+[(11/2)SJ-aev]V,
    Phi=Lambda K1+(I+8Lambda)K2-I^3/3-6Lambda I^2
                                      +SJ J+SI I+T.          (C2)

All terms are finite Laurent-smooth germs, since the two noninteger
inverse operators preserve this class and tau has a simple zero.

## 2. The explicit last growing-coefficient identity

Let e3=[n^3](E3/h_n), the last possibly relevant growing coefficient
after the cancellations in RECOVERY_HIGH_COEFFICIENTS.md. Then the
complete pointwise identity is

                         e3=A3 Phi.               (C3)

Here is a coefficient-by-coefficient organization of the calculation,
including the precise uses of the forced equations.

First isolate all K1,K2 and their derivatives in e3. Write

    H=6a^2-e^2+(u^2-tau^2)/4,
    Pk=Lambda K1+(I+8Lambda)K2.

The exact K1 portion of the collected source is

    A3(Lambda K1)+(a^2/2) A2 K1.

The exact K2 portion is

    A3((I+8Lambda)K2)+(H-I) A2 K2,

using A1 I=Q=d1-d2+B. For example its coefficient of K2' is
tau[10a^2-5e^2+(u^2-tau^2)/4]. Subtracting A3 of this coefficient
times K2 leaves K2 A1(I-H); the product rule
A3(fg)=f A2 g+g A1 f gives the printed form. The same product rule
gives the K1 formula. This shows exactly why the complete equations
(C1), rather than arbitrary deletion of K1,K2, are required.

Let e3^0 denote e3 with K1,K2 and their derivatives set to zero only
for the purpose of extracting its complementary terms, and put

    G=e3^0+(a^2/2)F1+(H-I)F2.

Thus e3=A3 Pk+G as an identity for the actual inverse states.

Now use the full first equations A1 I=Q and A1 J=Rgeo, where Rgeo
is the first-source geometric R, and the COMPLETE expression

    V=[(ae)'+(a'x-e'y)/2-v'/2
                      +u(2ae+ax-ey-v-xy/2)]/tau
                                      +3(ay+ex)/2+(x^2-y^2)/2. (C4)

The following derivative substitution rules specify the collection
without implicit differentiation assumptions:

    tau'=-2ell0 tau,
    I'=Q/tau-2uI,
    I''=[Q'+(2ell0-2u)Q]/tau+(4u^2-2u')I,
    J'=Rgeo/tau-2uJ,
    V'=(right side of (C4))'.

The collected G then satisfies the two finite polynomial identities

    G-A3(-I^3/3-6Lambda I^2+SJ J)=I FI+FC,
    FI=A2 SI,              FC=SI Q+A3 T.           (C5)

These identities are verified by expanding the finite row formulas,
using (C1), substituting (C4), and grouping the powers of I,J. To make
the check explicit, the I^2 coefficient after the substitutions is
-Q-6A1 Lambda, and the J coefficient is A2 SJ. The I^3 and I^2 terms
in (C5) account for the former via A3(I^3/3)=I^2 Q and
A3(Lambda I^2)=I^2 A1 Lambda+2Lambda I Q. The remaining I coefficient
is A2 SI; expanding SI as printed above reproduces its 125 terms.
After its subtraction the remaining geometric expression is A3 T,
with T0 given in full above. The appendix supplies the exact expanded
g_j,e_j, FI and FC, so (C5) is a finite displayed identity, not an
appeal to numerical samples or an unspecified cancellation.

Finally A3(I SI)=I A2 SI+SI Q. This identity and (C5) prove (C3).

The expansion omits no part of Z2 that can affect e3. The complete
operator B32 on a parameter-independent input has growth O(n^2):
its n^4 and n^3 coefficients cancel pointwise. Its leading coefficient
on an input Z is

    tau[(a^2-e^2/2)Z'
                 +(5a^2u+aa'-3e^2u-ee')Z].       (C6)

This follows from its entire four-degree wall/bulk column, with the
odd response retained. Thus the O(1) remainder of Z2 contributes only
O(n^2) to E3/h_n, and cannot enter e3. Likewise the coefficient
truncations at infinity are exact for these finitely many powers.

## 3. Full reduced form and actual meaning

The complete source obeys E3/h_n=O(n^8). Its n^8,n^7 coefficients
vanish pointwise, and its n^6,n^5,n^3 coefficients have just been
exhibited as COMPLETE A3 derivatives. Their local residues vanish.
Consequently C(n)=R(E3/h_n)/n has no powers n^7,n^6,n^5,n^4,n^2.
The full rational Green identity C(n)=C(-n-8) removes the remaining
n^3 and n terms: a nonconstant polynomial invariant under that
reflection has an even degree, and its highest coefficient here
would have to be the already zero n^2 or n^4 coefficient.

Together with the squarefree denominator and even-pole cancellation
proved in Part II, this gives the complete candidate formula

    C(n)=C0+C9/[(n+4)^2-9]+C1/[(n+4)^2-1].       (C7)

C0 is the constant coefficient of the rational expansion at infinity;
C9=-R(L(-1))/24 and C1=-R(L(-3))/24 with the exact complete L of
Part II. Every equality has retained Q0--Q6, both original wall sums,
both unique forced inverse states and their derivatives, and n=2.

This is an AUTHOR_UNVERIFIED full-source structure theorem, with a
substantial explicit primitive rather than a parameter-degree bound.
The matching symbolic calculations are evidence only. They confirm
the exact difference e3-A3 Phi is zero after all forced equations;
the written finite identities (C1)--(C6) are the proposed proof.

It is not an original-pair exclusion. The given physical pair still
requires two distinct allowed zeros, and (C7) can have two. The exact
upper-wall coefficient identities in RECOVERY_SOURCE_JET_RESPONSE.md
identify why an additional source restriction is needed before a
sign/ratio argument can exclude those zeros. General CB remains OPEN.
