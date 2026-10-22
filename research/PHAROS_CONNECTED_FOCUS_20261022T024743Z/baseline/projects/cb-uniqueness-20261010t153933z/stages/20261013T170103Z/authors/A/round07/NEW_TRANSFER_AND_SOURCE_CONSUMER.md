# A07: the complete last periodic primitive and its actual source consumer

2026-10-14. Execution backend: PHAROS. AUTHOR_UNVERIFIED.
No fact_submit, helper, new physical data, or physical construction.
The complete self-contained assembly is WHOLE_PERIODIC_TRANSFER.md.
Its only accepted premises are aa913544e84338bb and ca96da6a801f83a9.
The earlier A06 and B04 texts are development material, not facts.

## 7. Exact normalization audit and the last primitive

Sections 1--6 of the whole assembly define the complete normalized source
E3=E_n^(3), the periodic functional G(n)=integral rho3 E3/n, and all
original fields. In particular rho3=w^3/tau, tau is nowhere zero,
psi(L)=0, w=exp(2psi), A_j=tau partial_s+2j tau u, and the lower
periods D0 and P=0 hold. The result of this section is A=0 in (1.2).

Here is the generator-level correspondence with the printed B finite
identity. This correspondence does not import its inverse convention.

* The normalized longitudinal operator is T_q=partial_s+ell+tau(n+q)J,
  J(C,S)=(-S,C), ell=l-(n+1)u, l=-tau'/(2tau). B's D0_q+nV is exactly
  this operator: D0_q=partial_s+l-u+q tau J and V=-u+tau J.
* The two multiplication maps, all Q0,...,Q6, and their ordered products
  agree term by term. In particular the coefficient of beta D is
  q(q+1), and that of beta^2 is 5q(q-1)(q+1)/24. All k^2 terms remain.
* B's coefficient d_(j,q,h,v) is [n^v] of the same finite falling-
  factorial wall coefficient d_(j,q,h) in (2.2). Its second-wall factor
  is the same normalization by sigma_n=(-1)^(n/2); no sign changes.
* The harmonic correction H_r subtracts the complete first-ray cosine
  and, at odd r, its complete second-ray sine. The inverse divisor is
  (r-q)(2n+r+q). Thus both finite recursions give the same sections by
  induction on the relative degree r. Their final projected divisors
  are precisely 14(n+1),10(n+3),6(n+5),2(n+7).
* B's notation E3/h_n in its coefficient appendix denotes our E3.
  Both are the third raw residual divided by (n+8)h_n. There is no
  additional h_n to divide in the periodic integrand.
* The complete first normalized state in both calculations is

      Z1=-n^2(n+3)Lambda/(n+2)-n(n+3)I/(n+2)
                    -2nJ/[(n+1)(n+2)]-nV/(n+2),
      Lambda=(a^2-e^2)/2, A1 I=Q=d1-d2+B, A1 J=R.

  The functions B,R,V, including curvature, potential, fifth-wall
  difference and all derivatives, are those explicitly defined in
  Section 3. In particular V is NOT the operator -u+tau J above.

The periodic inverse T_j is fixed by (3.1), and generally
T_j A_j H=H-w^-j H(0), rather than H. The chosen old constants are

    C(n)=-n^2(n+3)Lambda(0)/(n+2)-nV(0)/(n+2),
    C4(n)=n^4 S4(0)+n^3 S3(0),
    S4=H4/24, S3=I Lambda+H4/4-aev,
    H4=a^4-6a^2e^2+e^4.

These restore exactly the basepoint terms in Z1 and in the n^4,n^3
coefficients of Z2. They do not set the actual fields' constants to
these values. Accepted aa913's complete response formula makes the
period independent of both constants on P=0, including their entire
propagated odd responses. Every use of these gauges is for the scalar
period only.

Write E2=sum g_j n^j+O(n^-1) at parameter infinity. Then

    g4=-A2(H4/24), g3=A2(-I Lambda-5H4/24+aev),
    Z2=n^4 H4/24+n^3(I Lambda+H4/4-aev)+n^2 K2+nK1+O(1),
    A2 K2=-g2-g3+4g4=:F2,
    A2 K1=-g1-g2+4g3-16g4=:F1.                    (7.1)

Indeed A2 Z2=-(n+5)E2/(n+4), and expansion of the scalar factor is
-1-1/n+4/n^2-16/n^3+O(n^-4). Thus (7.1) uses the actual coefficients
of the full periodic state, not fresh choices of inverse constants.
The full g1 includes both seventh-wall coefficients. All g_j are
printed in the whole assembly's finite coefficient appendix.

Periodicity of K1,K2 is a coefficient assertion, not an inverse
uniqueness assertion. The lower zero periods hold for all positive
even n. The states are rational in n with fixed finite denominators,
whose coefficients are smooth on the marked interval. Their endpoint
differences, with every s derivative, are rational functions vanishing
on all these even n, hence vanish identically. Their coefficients at
infinity, including K1,K2, therefore match to every order at 0,L.

Use the ENTIRE local T0 printed in Appendix A, and put

    SJ=-(5a^4-6a^2e^2+5e^4)/12,
    SI=-133(a^4+e^4)/12+23a^2e^2/2-6aev-Lambda V,
    T=T0+[(11/2)SJ-aev]V,
    Phi=Lambda K1+(I+8Lambda)K2-I^3/3-6Lambda I^2
                                             +SJ J+SI I+T. (7.2)

The complete pointwise identity in the common differential ring is

                         e3=A3 Phi,                       (7.3)

where e3=[n^3]E3. For a checkable organization of its finite arithmetic,
put H=6a^2-e^2+(u^2-tau^2)/4 and Pk=Lambda K1+(I+8Lambda)K2.
The K1 portion of the full coefficient is

    A3(Lambda K1)+(a^2/2)A2 K1;

the K2 portion is

    A3((I+8Lambda)K2)+(H-I)A2 K2.                  (7.4)

The K1' coefficient is tau(a^2-e^2/2). Its K1 coefficient is
tau(aa'-ee'+(5a^2-3e^2)u), exactly the coefficient from the full
B32 column. The K2' coefficient in (7.4) is
tau(8Lambda+H)=tau[10a^2-5e^2+(u^2-tau^2)/4]. The apparent I dependence
in its K2 coefficient cancels using A1 I=Q. Thus neither a forced state
nor a homogeneous state term has been silently deleted in (7.4).

Let e3^0 be coefficient extraction setting K1,K2 and their derivatives
to zero, and define Gaux=e3^0+(a^2/2)F1+(H-I)F2. The remaining finite
identities, with all their expanded coefficients supplied in Appendix B,
are

    Gaux-A3(-I^3/3-6Lambda I^2+SJ J)=I FI+FC,
    FI=A2 SI, FC=SI Q+A3 T.                         (7.5)

Here the derivative rules are

    tau'=-2l tau,
    I'=Q/tau-2uI,
    I''=[Q'+(2l-2u)Q]/tau+(4u^2-2u')I,
    J'=R/tau-2uJ,
    V'=(the complete expression for V in Section 3)'.

These are ordinary differential identities on the nonzero-tau circle.
For example the I^2 and J coefficients left in Gaux are respectively
-Q-6A1 Lambda and A2 SJ. They are supplied by the differentiated
-I^3/3-6Lambda I^2 and SJ J. The remaining I coefficient is the
displayed A2 SI, and the remaining constant is SI Q+A3 T.
The product identity A3(I SI)=I A2 SI+SI Q now proves (7.3).
The terms in the O(1) part of Z2 cannot enter e3: the complete B32
column on an n-independent input has order O(n^2), with leading part

    tau[(a^2-e^2/2)Z'+(5a^2u+aa'-3e^2u-ee')Z].

This is also obtained from the four-degree column in (2.1)--(2.3);
its n^4 and n^3 parts vanish before period integration.

There is no local Laurent inverse in this proof. All of I,J,K1,K2,
their derivatives, and 1/tau are smooth periodic. Hence Phi is smooth
periodic. Since (w^3)'=6uw^3,

    rho3 e3=(w^3 Phi)',
    A=integral_0^L rho3 e3=[w^3 Phi]_0^L=0.         (7.6)

The mathematical justification is the finite identities (7.1)--(7.5)
and periodicity. The one supplementary default-tier computation read
the printed e3,g1,...,g4,FI,FC and checked seven exact differences,
including e3-A3 Phi; all were zero. It did not regenerate the large
wall expansion and is not a verifier verdict.

## 8. Whole period and the TWO ACTUAL origin consumer

The full pole audit and periodic Green identity in Sections 4--6,
together with (7.6), give the complete proposed reduction

    G(n)=C0+C9/[(n+1)(n+7)]+C1/[(n+3)(n+5)],       (8.1)
    C0=integral rho3 e1,
    C9=-(1/24)integral rho3 L(-1),
    C1=-(1/24)integral rho3 L(-3),
    L(n)=Dstar(n)E3(n),
    Dstar=(n+1)(n+2)(n+3)(n+4)(n+5)(n+7).

All integrals are over the full s circle. The intermediate formula
C0=integral rho3(e1-16e3) agrees because the e3 integral is zero.
No fifth-, seventh-, eighth- or ninth-wall coefficient is omitted.
The signed parameters -1,-3 are parameter residues only, not new
physical origins. The signed Green reflection uses actual even
parameters before rational continuation, including n=2.

Suppose the original equal-data pair exists on this layer. Its two
real phases are independent by the accepted entrance. At every possible
leading degree the periodic amplitude equation has a one-dimensional
real kernel spanned by h_n. Constant real elimination of equal leading
orders therefore gives two distinct positive even origins n<m. Each
phase has its OWN old constants and last homogeneous constant. Its full
last forced state is periodic, so aa913 gives G(n)=G(m)=0; the zero
period is independent of all old constants as already proved.

Put lambda_n=(n+4)^2, lambda_m=(m+4)^2 and

    D9=(lambda_n-9)(lambda_m-9),
    D1=(lambda_n-1)(lambda_m-1).

Subtract the two equations (8.1). Dividing by lambda_n-lambda_m gives
C9/D9+C1/D1=0. Substitution into either equation yields

    C1=-(D1/D9)C9, C0=8C9/D9=-8C1/D1.             (8.2)

If C9=0, these equations force C1=C0=0, so G is IDENTICALLY ZERO.
This branch remains open. If C9 is nonzero, then

    C9 C1<0,
    -C1/C9=[(lambda_n-1)/(lambda_n-9)]
                           [(lambda_m-1)/(lambda_m-9)],
    1<-C1/C9<=49/33.                               (8.3)

The factor 1+8/(lambda-9) decreases strictly for lambda>=36. The
largest product at two distinct positive even origins occurs at n=2,
m=4, giving (35/27)(63/55)=49/33; equality holds only there. The actual
ratio belongs to the discrete set in (8.3), not an arbitrary point of
the interval. These are necessary ACTUAL-source equations, not a
degree count, generic rank claim, or contradiction.

## 9. A concrete lower-identity test of C1

This section extracts the entire fifth-wall contribution to the
surviving inner pole and tests it against the accepted P=0 identities.
It operates on the source of the given walls; no wall variation is
claimed physically realizable.

Use the same complete tagged recurrence at n=-3. Let

    P=(Pc,Ps)=-(1/4) [Qhat0 V2+Qhat1 V1+Qhat2 V0]_(tag 2)|_(n=-3).
                                                               (9.1)

Everything on the right is regular at -3 and explicit. For clarity its
inputs are

    ell=l+2u, V0 at tag0=(0,1), V1 at tag1=(3a,3e),
    V2 at tag0=(3tau u/2,M/8),
    V2 at tag2=(3(2ae-v),3(J-V)),
    M=Vstar-8tau^2+4lu+4u^2+2u'.                    (9.2)

Use precisely the finite maps in Section 2 to compute (9.1). Thus
(9.1) is a three-operator formula, not a new unspecified coefficient.
Only the tag2 input of V2 can reach tag2 under Qhat0; its other tag is
printed to keep the full regular section visible.

The first parameter residue of the full tower appears in relative
degree four. Its nonharmonic tag2 is P, because that inverse divisor
is 4(n+3). Its forced top cosine at tag4 is -Pc. The complete second
inverse contributes the top sine

    K=Res_(n=-3) Z2=-2 T2 R2,
    R2=Res_(n=-3) E2.                              (9.3)

The polynomial gauge C4 has no pole there. The complete second-period
formula in accepted ca96 has no pole at -3, so integral rho2 R2=0.
Thus K is periodic and A2 K=-2R2. No kernel is discarded: (9.3) is
the chosen representative; changing its kernel only gives the accepted
zero constant-response period. Its actual value is not set to zero.

Here is a finite specification of R2 and of the remainder used below.
Run the full regular first-state recursion of Section 2 through degree
five with Z1 from (3.5), and the top degree-four sine temporarily zero.
Take the coefficient of (n+3)^(-1) in its fully written E2 expression.
Only relative degrees four and five carry residue sections. To obtain
the complete third-pole sections, set the degree-four sine residue to
(9.3), rebuild every section through seven, set the degree-six sine
zero, and use all four bulk terms and both wall sums in (2.3).
This finite prescription uses the same explicit Qhat, wall binomials,
and inverse divisors; it does not hide a missing inverse or load.
All residue arrays and all their derivatives are retained. Define

    R3=Res_(n=-3) E3,
    H3=R3+Ps(d1+d2)-K(d1-d2).                      (9.4)

In fact H3 is independent of fifth and higher wall coefficients in
this coefficient decomposition. To verify this assertion, note first
that Z1 is regular at -3 and Z1(-3)=3(J-V); its I coefficient is zero.
The first residue section is at degree four. Subsequent residue wall
shifts can therefore have total advance at most four, so only the
fifth coefficients can still enter the last source. They enter only
by the single fifth-coefficient shift of this degree-four section.
The fresh inverse pole at relative degree j has tag 6-j. Its regular
numerator can be obtained only from the lower tags of earlier sections;
a harmonic introduced by a fifth or higher wall coefficient cannot
reach that tag. This also proves R2 and K are independent of those
coefficients. Every descendant of a residue section is rebuilt by the
same full row, so this degree argument omits no bulk forcing.

For the single shift just identified, the tag2 derivative factor at
-3 is n+2=-1, and the tag4 derivative factor is n+4=1. The second-wall
sine signs are respectively -1 and +1. The complete contribution is
therefore

    R3|_fifth=-Ps(d1+d2)+K(d1-d2).                  (9.5)

Since Res_(n=-3)G=-(1/3)integral rho3 R3 and the corresponding pole
of (8.1) has residue C1/2, the ENTIRE coefficient is

    C1=-(2/3)integral rho3[H3-Ps S5+K D5],
    S5=d1+d2, D5=d1-d2.                            (9.6)

This keeps both the fifth-wall sum and difference. The original lower
identity A1 I=D5+B and A2 K=-2R2 permit one genuine integration by
parts, because A3(KI)=K A1 I+I A2 K. Thus

    C1=(2/3)integral rho3[Ps S5+K B-H3-2I R2].       (9.7)

The first inverse and the full second-inverse residue remain in (9.7).
Equation (9.7) is the concrete attempt to consume P=0 at C1.

The accepted outer-pole condition of ca96, in its own exact notation,
is

    0=integral rho2[Vstar S5+4L5],
    L5=H00-Hc R-2I R,
    Hc=-5a^2+2e^2-V-Vstar/16+tau^2/2-lu/2-u^2-u'/4. (9.8)

Here H00 is fixed by ca96's complete four-row residue formula: it is
the part independent of J,J',J'',J''' and of Vstar S5/4. It is an
accepted fully prescribed expression, not an adjustable remainder.
For any real constant c0, subtract c0 times (9.8) from (9.7). The
result is the exact ACTUAL-source comparison

    (3/2)C1=integral rho2[(w Ps-c0 Vstar)S5
                       +w K B-w H3-2w I R2-4c0 L5]. (9.9)

This displays the first uncancelled term, rather than assuming that
an unweighted vanishing integral kills it. The two weights are w Ps
and Vstar. Their difference has not been shown to vanish or to have
a favorable sign for the actual geometry.

The coefficient causing this problem can be seen without a large
expansion. From (9.1)--(9.2), only Qhat0 on the tag2 sine contributes
J; substituting A1 J=R gives

    Ps=Ps0-(3/4)Vstar J,                           (9.10)

where Ps0 is the explicit local part of (9.1), obtained by this
substitution and setting the undifferentiated J coefficient to zero.
Indeed ((partial_s+l+2u)^2+V0-tau^2)J
=Vstar J+[R'+(4l+2u)R]/tau, where V0=k^2+(x^2+y^2)/4.
The other two terms of (9.1) have no J. Thus w Ps contains the actual
nonconstant primitive wJ=IR. Its derivative is rho1 R, and D0 fixes
only its total period. No hypothesis states IR is constant. This is
a precise failure of the proposed direct scalar substitution, not a
claim of independently realizable fifth-wall coefficients or a proof
that some different physical identity cannot correlate them.

## 10. Seventh and ninth wall sources and the lower constant equation

The other accepted P=0 scalar also has to be retained. Let g1=[n]E2
in the periodic gauge. Its full seventh/sixth dependence is

    g1=S7+4(e f_(1,6)-a f_(2,6))+g1low,
    S7=f_(1,7)+f_(2,7),
    B6=4(e f_(1,6)-a f_(2,6))+g1low.               (10.1)

Here g1low is coefficient extraction from the COMPLETE second row,
holding all lower states and their derivatives; it is explicitly
printed in Appendix B. The odd response proves the factor 4:
the sixth-wall terms enter its degree-five harmonic as
-n f_(1,6) C_(n+5)-n f_(2,6)H_(n+5). The next displacement gives
n(n+5)(e f_(1,6)-a f_(2,6)), while the direct displacement of the
degree-one section gives -n(n+1) of the same expression. Their sum
divided by n is 4(e f_(1,6)-a f_(2,6)).

The complete polynomial collapse in ca96 makes its constant term
integral rho2 g1. Therefore the actual P=0 condition is

    integral rho2(S7+B6)=0,
    T7(s)=integral_0^s rho2(S7+B6),                (10.2)

where T7 is periodic; it is fixed by the actual full second source.

The seventh-wall part of C9 follows by tracing its first occurrence.
It enters E2 as nS7 and the second state as
-n(n+5)/(n+4) T2 S7. That entire propagated column has only possible
poles -4,-5,-6,-7, so it is regular at -1 and -3. The direct
degree-two displacement has sine coefficients

    s20=-[ell_n'+ell_n^2-n^2 tau^2+V0]/[4(n+1)],
    s22=Z1.

Its contribution to E3/n is s20 D7+(n+2)Z1 S7/n, where
D7=f_(1,7)-f_(2,7). At -1 their residues are -Vstar/4 and -2J.
Multiplying by six gives the exact full dependence

    C9=C9low-(3/2)integral rho3 Vstar D7
                                      -12integral rho3 J S7. (10.3)

C9low is the coefficient independent of both seventh coefficients
in this explicitly defined full source. It includes every earlier
wall coefficient, state and derivative. Eighth/ninth terms have no
parameter pole. Their entire dependence is

    C0=C0low+6integral rho3(e f_(1,8)+a f_(2,8))
                                      +integral rho3(f_(1,9)-f_(2,9)). (10.4)

The odd degree-seven response supplies the factor 6 in (10.4), by
the difference n(n+7)-n(n+1). No bulk term at relative degree eight
contains those wall coefficients. The definitions of C9low,C0low are
formal coefficient extractions of the given source, not alterations
of the original walls. In particular (10.3) is not a physical freedom
or deformation statement.

Using the actual lower equation (10.2) in (10.3) gives a second explicit
comparison. As wJ=IR and IR'=rho1 R,

    integral rho3 J S7
       =-integral rho1 R T7-integral rho3 J B6.

Consequently

    C9=C9low-(3/2)integral rho3 Vstar D7
                  +12integral rho1 R T7+12integral rho3 J B6. (10.5)

The original signed seventh-wall difference and an actual primitive
pairing survive. The lower scalar equation does not delete these
terms. In particular B's formal Taylor-coordinate rank is not being
used as permission to prescribe S7,D7 or any physical source.

Combining (9.9),(10.4),(10.5) with (8.2) is the precise unfinished
physical comparison. For every possible distinct actual n,m it would
be necessary to rule out

    D9 C1+D1 C9=0, C0 D9-8C9=0,                  (10.6)

with C1,C9,C0 given by those full source formulas. The simultaneous
C0=C9=C1=0 case must also be excluded by any successful continuation.
Neither (9.8) nor (10.2) provides the nonconstant-weighted identity or
sign needed to contradict (10.6).

## 11. The original signed current remains intact

The physical normal sources are q_i=partial_(nu_i)U_i on the COMPLETE
original Gamma_i. Accepted ca96 gives, for F=F_1=F_2,

    Fgap=k/(16pi^2)integral_S2[1-(d dot omega)^2]|F|^2>0,
    integral_Gamma_i(d dot nu_i) Im(conjugate(q_i)
          [d-(d dot nu_i)nu_i] dot grad_Gamma_i q_i)=-k^2 Fgap.

For a signed original collar |t|<epsilon let Cwall_i(epsilon) be its
actual contribution and Rwall_i(epsilon) the ENTIRE complementary own
wall contribution. Exactly

    Rwall_i(epsilon)=-k^2 Fgap-Cwall_i(epsilon),
    Rwall_1-Rwall_2=Cwall_2-Cwall_1.

The accepted two-phase collar calculation makes Cwall_i tend to zero;
the complementary currents tend to -k^2Fgap<0. No term is removed or
assigned a favorable sign. There is currently no proved identity that
converts this signed full current into a sign of (9.9) or (10.5).
The off-diagonal Green test already completed in A06 is dependent
on the same last period and is not counted here as a new constraint.

Thus this whole AUTHOR_UNVERIFIED object completes the proposed
periodic primitive transfer and its constant-plus-two-pole actual-origin
consumer, and makes the remaining source comparison explicit. It does
not exclude the P=0 branch. Other X geometries, general N, general CB,
and SC remain OPEN. Main owns review and publication of this draft.
