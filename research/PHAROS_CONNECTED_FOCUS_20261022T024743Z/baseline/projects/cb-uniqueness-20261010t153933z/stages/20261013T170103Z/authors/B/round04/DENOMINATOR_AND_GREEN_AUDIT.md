# Complete local Q3 denominator cancellation by the actual Green flux

Stage11 B04. PHAROS. AUTHOR_UNVERIFIED developing whole proof.
No native submission is authorized. The full definitions of the six
columns B_lj, both unique inverses I_l=A_l^{-1}, and the residue R are
those reproduced in the accompanying WHOLE_Q3_DEVELOPING.md. This audit
uses every bulk Q0--Q6 and every actual wall coefficient through nine.
It applies to arbitrary smooth x,y,kappa and walls at a simple zero
with delta(0)/kappa(0)=-P/6, P positive odd and 3 not dividing P.
No model-wall condition is imposed.

## 1. The full first inverse has a much smaller denominator

Write u=delta/tau, a=f_(1,2), e=f_(2,2), b=f_(1,3), f=f_(2,3),
v=(f-b)/2, Q=d1-d2+B, Lambda=(a^2-e^2)/2, and V=V_aux.
B,R,V_aux are the COMPLETE geometric expressions in accepted
5c672a0e2a039ba2, not only their wall terms. In particular

 V=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
    +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
    +3(ay+ex)/2+(x^2-y^2)/2.

Set I=I1 Q and J=I1 R. The accepted first-row algebra, reproduced
pointwise on each punctured side and then as finite Laurent germs,
gives

 B_10(n)1=n[n A1 Lambda+Q+R/(n+1)+(A1 V-R)/(n+3)].       (1)

Here no period identity is used. Applying the UNIQUE entire inverse
I1, and using I1 A1 Lambda=Lambda and I1 A1 V=V, gives exactly

 Z1=-n^2(n+3)/(n+2) Lambda-n(n+3)/(n+2) I
       -2n/[(n+1)(n+2)] J-n/(n+2) V.                 (2)

The noninteger exponent P/3 makes both inverse identities valid even
when V has negative powers. Formula (2) retains I, J and all their
derivatives. Its denominator divides A1 A2, where from now on
A_b=n+b denotes a PARAMETER factor; the transport remains written
A_l^transport=tau partial_t+2l delta when needed to avoid ambiguity.

## 2. Complete second forcing and cancellation in the second inverse

Use the finite array recurrence, with the SAME h_n for every relative
section. The first forced sine is (2), while the second is initially
zero. The frequency-resolved bounds are

 section   offsets (in order)       particular denominator bounds
 V2        0                        A1
 V3        -1,1                     A1, A2
 V4        -2,0,2                   A1, A1 A2, A1 A2 A3
 V5        -3,-1,1,3                A1, A1 A2, A1 A2 A3, A1 A2 A4.

Their harmonic bounds are respectively A1 A2, A1 A2,
A1 A2 A3, A1 A2 A3 A4. Each new angular inverse at (j,q)
introduces only A_((j+q)/2); a multiplication by rho, beta or
zeta changes the signed tag by at most its transverse degree.
Derivatives in t do not change a parameter denominator. The full
wall shifts are polynomial in n and introduce none.

In the final relative-six wall sum the relative-five section enters
only through its two first transverse derivatives, multiplied by a
and e. Put d=n+5 and m=n+q. Combining a particular with its forced
harmonic correction multiplies its first-wall sine derivative by
m-d sin(5pi/2)sin(qpi/2). Division by (d-m)(d+m), for
q=-3,-1,1,3, gives -1/(2A1),1/6,-1/(2A3),1/2.
The corresponding second-wall cosine factors have the same parameter
poles. This cancels A4 before any residue is taken. The other wall
terms involve only V0--V4. The selected bulk tags -4,0,4 add the
factors A1,A3,A5, respectively. Therefore the ENTIRE E2/h_n has
pointwise denominator dividing

                  A1 A2 A3 A5.                    (3)

This repeats the finite algebra of accepted49bf Section6 at its
pointwise scope, not its periodic A2 cancellation. It remains valid
with the local inverse values I,J because the printed derivative
relations are A1^transport I=Q and A1^transport J=R; no choice of a
periodic primitive or free constant has been imported.

The actual second inverse is

        Z2=-(n+5)/(n+4) I2(E2/h_n).

I2 is independent of n and preserves every finite Laurent order.
The numerator n+5 cancels the LAST odd parameter factor in (3).
Consequently

              denominator(Z2) divides A1 A2 A3 A4. (4)

This cancellation uses the full lower-state response; omitting the
factor (n+5)/(n+4) would falsely predict repeated odd poles later.

## 3. Rebuild all sections and the final full source

After inserting (4), the nonharmonic V4 coefficients remain those
in Section2, while its harmonic sine has denominator A1 A2 A3 A4.
V5's nonharmonic coefficients also remain unchanged. Its new odd
response is -(n+4)Z2[a C_(n+5)+e H_(n+5)], and hence its new part
has denominator A1 A2 A3. The whole harmonic bound is still
A1 A2 A3 A4.

The complete last two nonharmonic rows obey

 section  offsets                  particular denominator bounds
 V6       -4,-2,0,2,4               A1; A1 A2; A1 A2 A3;
                                   A1 A2 A3 A4; A1 A2 A3 A4 A5
 V7       -5,-3,-1,1,3,5            A1; A1 A2; A1 A2 A3;
                                   A1 A2 A3 A4; A1 A2 A3 A4 A5;
                                   A1 A2 A3 A4 A6.

For instance V6's top particular can receive the entire Z2 only at
q=4, so its new inverse supplies A5, not a second copy of an old
factor. V7 at q=5 receives the harmonic V5 and V4 through Q0 and
Q1 respectively, each bounded by A1 A2 A3 A4; its inverse adds A6.
All lower offsets follow by the same tag bound just stated. The
harmonic bounds are A1...A5 and A1...A6, respectively. The final
free sine is zero ONLY in the source representative.

In the final relative-eight wall sum V7 enters only through its
first derivatives multiplied by a,e. Now sin(7pi/2)=-1. For
q=-5,-3,-1,1,3,5, the first-wall particular/harmonic derivative
factor after division is

        -1/(2A1), 1/10, -1/(2A3), 1/6, -1/(2A5), 1/2.

Indeed the numerator is m-d sin(7pi/2)sin(qpi/2), d=n+7,
m=n+q. For alternating tags it equals -(d-m), and for the others
d+m. The second-wall factors differ in fixed signs only and have
exactly the same denominators. The missing A6 is thus removed
POINTWISE from the complete last wall contribution.

The selected final bulk tags -6,-2,2,6 have predivision bounds
1, A1 A2, A1 A2 A3 A4, A1 A2 A3 A4 A5. Their final factors are
A1,A3,A5,A7. All remaining wall terms use only V0--V6. Therefore

 Dstar(n)=(n+1)(n+2)(n+3)(n+4)(n+5)(n+7)

clears the COMPLETE E3/h_n, with NO repeated parameter factor. This
is a pointwise density statement, before the local residue.

The apparent additional 1/n in f(n)=E3/(n h_n) is removable pointwise:
at n=0, H0=0; (2) vanishes; every nonharmonic inverse is regular;
the first two complete forced states and all their descendants
vanish after coincident signed modes are combined. Thus E3/h_n is
zero at n=0. No assumption about a physical zero-degree origin is
used. Consequently Dstar f is a polynomial in n with finite
Laurent-smooth geometric coefficients.

## 4. The full moving-wall Green identity, BEFORE taking the t residue

For n=2,8,14,... put m=-n-8. Form BOTH complete finite columns F,G
through relative degree seven, each with its own two unique forced
states and only its last free sine set to zero. All lower bulk and
both-wall equations hold. Their leading amplitudes satisfy

 h_n h_m=sign(kappa(0)) w,
 w=t^(-P)exp(6M)/tau,
 W=t^(-P)exp(6M),       w=W/tau.

For the exact real gauged operator
L=Delta_perp+D(h^(-2)D)+V, D=partial_t-tau J_rot,
put J_t=h^(-2)(G D F-F D G). Let theta1(t,R),theta2(t,R) be the
actual wall angles bounding the local quadrant sector. Define the
explicit finite coefficient

 K(n;t)=Res_R {R integral_(theta1(t,R))^(theta2(t,R)) J_t dtheta}.
                                                               (5)

Only total relative advance six contributes; the finite columns,
metric expansion and finite endpoint Taylor substitutions determine
(5) completely. No unknown higher section enters this definition.

The exact Green product rule is GLF-FLG=div J, with transverse
current G grad_perp F-F grad_perp G plus the D conormal contribution.
Integrate in the moving angular sector and take Res_R. A radial
derivative has zero Laurent residue. Leibniz differentiation in t
accounts exactly for the endpoint motion; the remaining two lateral
terms are the actual conormal fluxes. The first nonzero wall values
are at degrees n+8,m+8. Their products with the opposite leading
outward derivatives are the ONLY terms at radial degree -1; the
normal/measure corrections raise degree and the D conormal terms
raise degree by at least two. Both wall fluxes are therefore

 m h_m(S_n,1-sigma S_n,2)-n h_n(S_m,1-sigma S_m,2).

The volume coefficient is h_m Pi_(n+8)G8_n-h_n Pi_(m+8)G8_m.
Subtracting the lateral terms gives

 h_m Rraw_n-h_n Rraw_m = partial_t K(n;t).

Since Rraw_n=(n+8)n h_n f(n), this is the POINTWISE identity

 f(m)-f(n)=A3^transport Z(n),
 Z(n)=K(n;t)/[n m sign(kappa(0)) W].                (6)

All angular integrals in (5), after pairing the signed frequencies
and substituting m=-n-8, are rational in n on the even progression.
The endpoint corrections have the same property. Clearing a fixed
finite denominator and using infinitely many n proves (6) as a
rational identity with finite Laurent-smooth coefficient germs.
Equation (6), not just its integrated version, is the required
certificate modulo COMPLETE A3 derivatives.

Applying R gives C(n)=C(-n-8). No periodic total derivative is used:
R(A3^transport Z)=Res_t (WZ)'=0 for integer Laurent germs. The
weight, the two walls, both inverse states and both minus signs from
the negative-degree angular sine have all been retained.

## 5. Exact removal of the even poles and the surviving odd residues

At n=-2 the reflected f(m) is regular, because m=-6 and Dstar has
no factor m+6. Taking the coefficient residue of (6) therefore makes
the ENTIRE n=-2 pole an A3 derivative. At n=-4 the reflection sends
n+4 to -(n+4). The pointwise pole is at most simple, so (6) gives
minus twice its coefficient as an A3 derivative. These are explicit
primitives: respectively -Res_(n=-2)Z(n) and
-Res_(n=-4)Z(n)/2. They contain the whole Green current (5).

Thus the COMPLETE LOCAL RESIDUE C(n) has only the simple poles
n=-1,-3,-5,-7. Put lambda=(n+4)^2. Reflection then gives

 C(n)=P(lambda)+C9/(lambda-9)+C1/(lambda-1),          (7)

where P is a real polynomial. At this stage boundedness of P at
infinity has NOT been proved; (7) is not yet a three-dimensional
span claim or an original-pair exclusion.

Here are exact full-word prescriptions for the actual pole coefficients.
Put L(n)=Dstar(n) E3/h_n, using the four complete operator words,
with all scalar denominator cancellations made before evaluating.
Then

 C9= -R(L(-1))/24,        C1= -R(L(-3))/24.          (8)

For n=-1 the derivative of Dstar is 144 and the extra division by
n is -1, so Res_(n=-1)C=-R(L(-1))/144; multiply by
2(n+4)=6 to get C9. At n=-3 the derivative is 16 and n=-3,
giving -R(L(-3))/48; multiply by 2(n+4)=2 to get C1.
Equations (8) do not fit sampled origins. They are exact finite
geometric-word formulas, although expansion into short geometric
invariants and determination of their correlation are still unpaid.

The top wall coefficient f_(1,9)-f_(2,9) enters C as its residue
with coefficient one, because the leading H_n first-wall derivative
is n and the normalized second-wall derivative is also n. No such
coefficient enters either forced inverse or another term at this
normal degree. Hence it changes only the constant part of P. This
is coefficient dependence for the GIVEN source, not a permitted
wall deformation or an equal-data realization.

## 6. Precise remaining gap

The first unpaid identity is that every positive-degree coefficient
of P in (7) vanishes as an A3 derivative. Full finite-field Laurent
checks with all geometric/mixed terms at P=1 and P=5 support this,
but they are not a universal proof. A symbolic differential-jet
calculation is now extracting the top complete coefficients, keeping
I, J and the second inverse response. Even if P is constant, the
three scalar coefficients in (7) still need a proved correlation
or positive normalization before two physical origins can be excluded.
No such sign follows merely from (7), and no sixty-inequality condition
is being substituted for that missing physical argument.
