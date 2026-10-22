# Actual two-column comparison on the surviving P-zero branch

Execution backend: PHAROS. Stage11 author A, controlled round05.
AUTHOR_UNVERIFIED continuation, separate from the immutable submitted A05
whole payload. That payload was accepted at 03:28:26 UTC on 2026-10-14 as
fact ca96da6a801f83a9, with no critical errors or gaps. No second native
call is authorized. The new identities below remain one AUTHOR_UNVERIFIED
proof attempt; native acceptance does not extend to this continuation.
The preacceptance bytes linked by finding e7a2fe236c9ac4bb are retained in
PZERO_ACTUAL_COLUMN_COMPARISON_PREACCEPTANCE.md.

## 1. Exact original objects and the comparison being tested

Retain every hypothesis of accepted fact 49bf9327e2f93d1d: the fixed k>0,
fixed d in S^2, coefficient-one p=exp(ik d dot x), the original CB obstacles,
their complete connected own exteriors, the exposed closed orthogonal loop,
the adapted real frame, nowhere-zero tau, and the entire D0 layer. Use its
complete finite operator, both full original wall substitutions, and all
actual Taylor coefficients. Suppose the two complete complex far fields
agree. Let U_i=p+s_i be the actual total field in its OWN G_i, and E the
unbounded common-fluid component. Equality of U_1 and U_2 is used only in E.

Choose one constant unit phase eta so that A_i=Re(eta U_i) has first
transverse order n with leading coefficient alpha h_n, alpha>0, and
B_i=Im(eta U_i) has first order m>n with leading coefficient beta h_m,
beta a nonzero real number. The accepted two-origin entrance supplies
these finite positive even n,m. Put a_i=A_i/alpha and b_i=B_i/beta only
for the coefficient extraction below. These are the two actual real
columns, normalized by constants, not additional physical inputs.

Every local symbol in this note uses the definitions in 49bf and the
submitted A05 statement. In particular

 u=delta/tau, w=exp(2 psi), rho2=w^2/tau,
 h_j=sqrt(abs(tau(0))/abs(tau)) exp(-(j+1)psi),
 Lambda=w(a^2-e^2)/2, V_old=w Vaux,
 DeltaLambda=Lambda(s)-Lambda(0), DeltaV=V_old(s)-V_old(0),
 I0(s)=integral_0^s (w/tau)(d1-d2+B),
 IR(s)=integral_0^s (w/tau)R.

Here a,e are the quadratic wall coefficients; the lowercase a_i above
has an obstacle index and denotes a normalized field. The functions B,R,
Vaux are the COMPLETE geometric expressions of 49bf, with no terms
removed. D0 makes I0 and IR smooth periodic with value zero at 0 and L.
The current branch additionally has the complete second polynomial P=0.
The two-term formula and complete pole expression are now cited from
accepted fact ca96da6a801f83a9. No other A05 continuation is a premise.

The candidate strengthening being tested is this: perhaps correlation of
these two actual columns forces either integral I0 IR'=0 or the separate
signed fifth-wall contribution to vanish. No independence of these
geometric functions is presumed in testing that implication.

## 2. Recovering the two forced primitives from the actual next states

For j=n or m, let z_j be the additional H_(j+2) coefficient in the actual
normalized column after applying the exact positive real gauge
W=(1-xX-yY)^(1/2) times that field and the harmonic-free inverse of 49bf.
It is a full smooth function, not a constant. Accepted49bf(2) says

 z_j/h_j=w^(-1)[C_j-kappa_j I0-j kappa_j DeltaLambda
                 -kappa_j DeltaV/(j+3)-kappa_j c_j IR],       (2.1)
 kappa_j=j(j+3)/(j+2),       c_j=2/((j+1)(j+3)).

The constants C_n,C_m are the ACTUAL constants of the respective fields.
All their complete descendants remain. Define the actual corrected trace

 T_j=(w/kappa_j)(z_j/h_j)+j DeltaLambda+DeltaV/(j+3),
 t_j=T_j-T_j(0).

No field is changed by forming these scalar expressions. Centering a
scalar at its own initial value does not set any physical coefficient to
zero. It removes a constant from this one diagnostic quantity only.
Equation (2.1) gives exactly

 t_j=-I0-c_j IR,       t_j'=-I0'-c_j IR'.                    (2.2)

Since 2<=n<m, c_n>c_m. Set Delta_c=c_n-c_m>0. Then

 IR=(t_m-t_n)/Delta_c,
 I0=(c_m t_n-c_n t_m)/Delta_c.                             (2.3)

These are formulas for the same actual correlated geometry in terms of
the two actual column traces. They do not assign new data or imply any
surjectivity for the possible functions t_n,t_m.

Define the closed-curve skew integral

 W_nm=integral_0^L (t_n t_m'-t_m t_n') ds.

Periodicity gives integral t_j t_j'=0 and
integral t_m t_n'=-integral t_n t_m'. Substitution of (2.3) therefore yields

 integral_0^L I0 IR'=-W_nm/(2 Delta_c).                    (2.4)

For a pointwise check, the complete density is

 t_n t_m'-t_m t_n'=Delta_c(IR I0'-I0 IR').                 (2.5)

The derivative of I0 IR has a PLUS between the two terms on the right.
Consequently the actual periodicity cancels their symmetric sum; it does
not cancel (2.5). This distinction leaves a concrete correlated term and
does not rely on a freely specified coefficient example.

## 3. The full pole identity expressed in the actual columns

Use the complete pole expression of accepted fact ca96da6a801f83a9, with
its entire finite residue prescription, and set

 S5=d1+d2,
 Vstar=k^2+(x^2+y^2)/4-tau^2+ell0'+ell0^2,
 ell0=-tau'/(2tau),
 Hc=-5a^2+2e^2-Vaux-Vstar/16+tau^2/2-ell0 u/2-u^2-u'/4,
 H00=H0-Vstar S5/4.

H0 is the coefficient independent of J,J',J'',J''' in the COMPLETE
four-row residue expression, J=IR/w. It is fully defined by the finite
recurrence and the full expansion embedded in the submitted A05 proof;
H00 is not an unspecified remainder. In particular all curved, potential,
mixed, wall and derivative terms in H00 remain. The A05 formula is

 Cminus=-integral rho2[Vstar S5+4H00-4Hc R]
                                  +8 integral I0 IR'.      (3.1)

Using (2.4) gives the exact actual-column form

 Cminus=-integral rho2[Vstar S5+4H00-4Hc R]
                                  -(4/Delta_c) W_nm.        (3.2)

Thus the proposed source comparison does correlate the signed fifth-wall
sum and the primitive term: it identifies the latter as the skew pairing
of two actual next transported states. It does not discard either term.
On P=0 their complete SUM vanishes. An assertion that W_nm=0, or that
the first integral has a sign, would be a new unproved physical assertion.

## 4. Full next transported states: the apparent extra equation is the period

Let y_j denote the actual additional H_(j+4) coefficient in the same
normalized column, with the full relative-degree-five descendant retained.
Accepted49bf(11) and its solution give

 (y_j/h_(j+4))'=-(j+5)/(j+4) rho2 E_j(C_j).               (4.1)

Here E_j is the ENTIRE residual. It includes the degree j+5 section,
both wall sums through j+6, the full forced z_j and all its derivatives.
No top-wall-only residual occurs in (4.1).

The pole calculation uses a particular constant

 C_j^*=-j^2(j+3)Lambda(0)/(j+2)-j V_old(0)/(j+2).

Changing C_j to C_j^* cannot be made just in (4.1) while dropping the
response. Put eps_j=C_j-C_j^*. The exact full constant-response chain in
49bf gives, for p=j+2,

 E_j(C_j)-E_j(C_j^*)=eps_j w^(-1) E_p^(1),
 L_(j+4) z_p(0)=-(j+6) h_p E_p^(1).                      (4.2)

E_p^(1) is the canonical COMPLETE first residual normalized by
(p+4)h_p, and z_p(0) is its entire periodic solution with initial constant
zero. Equation (4.2) includes all origin-p descendants through degree p+3;
it is the constant-response proof of 49bf, not a substitution of its zero
integral into a pointwise formula.

Define, only to compare representatives,

 yhat_j=y_j-eps_j z_(j+2)(0),
 X_j=(j+4)/(j(j+5)) times yhat_j/h_(j+4).

The full propagated subtraction (4.2) and (4.1) prove

 X_j'=-rho2 E_j(C_j^*)/j.                                (4.3)

Every actual C4_j remains in y_j and hence in X_j. It is constant after
division by h_(j+4), so its derivative is zero for a stated reason. All
functions in (4.3) are periodic on the hypothetical actual P-zero pair.
For the two ACTUAL origins one consequently has the full attempted identity

 integral rho2(E_n(C_n^*)/n-E_m(C_m^*)/m)
                  =integral (X_m-X_n)'=0.                (4.4)

Let D_j=(j+1)(j+5) and

 r_nm=1/D_n-1/D_m=(m-n)(n+m+6)/(D_n D_m)>0.

By accepted ca96da6a801f83a9's two-term formula, the left side of (4.4) equals
r_nm Cminus. Combining with (3.2), including ALL terms, gives

 integral rho2[Vstar S5+4H00-4Hc R]+(4/Delta_c) W_nm
                 =-(1/r_nm) integral (X_m-X_n)'=0.        (4.5)

This is the precise whole-curve relation supplied by these two complete
next states. Its right side is the existing full transport period. It
does not split the two signed terms on the left into separate zero
identities. In particular replacing either full inhomogeneous y_j by a
homogeneous state would erase exactly the term that pays for (4.4).

## 5. Local cross-current with both actual moving walls

Use the unnormalized actual A=Re(eta U), B=Im(eta U) in the exposed
common-fluid sector. Their gauge transforms are WA=h^(1/2)A,
WB=h^(1/2)B, h=1-xX-yY. Set v=(1,tau Y,-tau X), D=v dot grad, and

 Jg=WA grad_perp WB-WB grad_perp WA
                    +v h^(-2)(WA D WB-WB D WA).

Both solve the same complete real gauged operator, so div Jg=0 by the
product rule. Their exact zero traces on each of the two original
exposed walls make the full wall conormal flux zero, including its
longitudinal part. Integrate over the actual moving sector of radius R,
over the whole periodic s circle, excising radius epsilon first. Since
n,m>0 the inner flux tends to zero. The periodic longitudinal terms
cancel, while v has zero radial transverse component. Therefore

 K(R)=integral_0^L integral_theta1(s,R)^theta2(s,R)
          R[WA partial_R WB-WB partial_R WA] dtheta ds=0. (5.1)

The endpoints theta1,theta2 are those of the ACTUAL walls. This is an
exact local identity for the two actual fields. In physical coordinates
it is the flux of A grad B-B grad A: the physical cap area h R ds dtheta
cancels the factor h^(-1) in this cross-current. No field on a negative
graph ray inside the other material has been supplied by (5.1).

The vanishing is a bilinear Green identity for the full solutions. It
does not assert that the scalar skew trace (2.5) vanishes separately.
Discarding the other finite-state, angular endpoint, or conormal terms
would not be the expansion of (5.1).

## 6. Actual continuation in the own-fluid domains and its first source term

The global comparison must use A_i,B_i on each OWN G_i. For the SAME
two real fields take their fixed-direction derivatives

 aDi=partial_d A_i,       bDi=partial_d B_i.

They satisfy Helmholtz because d is constant. On the complete original
wall let aQi=partial_nu_i A_i, bQi=partial_nu_i B_i,
delta_i=d dot nu_i, d_Ti=d-delta_i nu_i, and
H_i=div_Gamma_i nu_i. Exact differentiation of the zero wall trace gives

 aDi=delta_i aQi,       bDi=delta_i bQi,
 partial_nu_i aDi=d_Ti dot grad_Gamma_i aQi-H_i delta_i aQi,
 partial_nu_i bDi=d_Ti dot grad_Gamma_i bQi-H_i delta_i bQi.

Hence the complete material-normal flux is

 (aDi grad bDi-bDi grad aDi) dot nu_i
    =delta_i[aQi d_Ti dot grad bQi-bQi d_Ti dot grad aQi]
    =delta_i Im(conjugate(q_i) d_Ti dot grad q_i).        (6.1)

The constant unit phase eta has cancelled. Unlike the original A_i,B_i,
their derivatives do not have zero Dirichlet trace on the original wall.
Equation (6.1) is the first physical term that a false zero-boundary
continuation would delete.

On a small ACTUAL exposed sector, divergence of this derivative current
is zero and its radial cap flux equals the sum of (6.1) over its two
exposed wall portions. It is not zero in general. The local exposed wall
portions use positive graph parameters; they are not the full signed
collars on the two separate own walls.

On the bounded truncation of G_i, the divergence identity instead gives

 integral_Gamma_i delta_i Im(conjugate(q_i) d_Ti dot grad q_i)
  =lim_(R->infinity) integral_S_R
       Im(conjugate(partial_d U_i) partial_R partial_d U_i).

Accepted edce6d1507222d53, its complete own-exterior calculation in
Sections 0--5, evaluates this limit with the full fixed incident plane:

 Fgap=k/(16pi^2) integral_S2[1-(d dot omega)^2]|F|^2>0,
 integral_Gamma_i delta_i Im(conjugate(q_i) d_Ti dot grad q_i)
                            =-k^2 Fgap.                 (6.2)

This is applied separately on G_1 and G_2. Their far fields are equal,
so subtracting the two full identities cancels the infinity term and
only asserts equality of the two complete wall integrals. For the actual
signed collars C_i(epsilon) computed in A05, and their ENTIRE own-wall
complements R_i(epsilon), it gives exactly

 R_i(epsilon)=-k^2 Fgap-C_i(epsilon),
 R_1(epsilon)-R_2(epsilon)=C_2(epsilon)-C_1(epsilon).       (6.3)

The finite source expansion in the whole A05 proof gives C_i->0. Thus
both complete remaining-wall currents tend to -k^2 Fgap<0. Local (5.1)
and the actual next-state identity (4.5) do not remove this term. Its
sign is retained, not replaced by a hypothetical nonnegative remainder.

## 7. A cross-obstacle continuation without a hidden common field

There is also a direct check of what happens if one compares the two
original own-domain realizations instead of integrating them separately.
Let tilde A_i,tilde B_i equal A_i,B_i on G_i and zero in D_i. Their zero
traces make them locally H^1 and locally Lipschitz. Accepted edce's
distributional source identity, applied to the real and imaginary parts,
gives

 L tilde A_i=aQi delta_Gamma_i,
 L tilde B_i=bQi delta_Gamma_i,       L=Delta+k^2.

Set wA=tilde A_1-tilde A_2 and wB=tilde B_1-tilde B_2. They are compactly
supported, since the actual fields agree in E outside a common large ball.
The weak product identity, obtained by testing their equations with
wB phi and wA phi and subtracting, is

 div(wA grad wB-wB grad wA)
 =-(tilde A_2 bQ1-tilde B_2 aQ1) delta_Gamma_1
  -(tilde A_1 bQ2-tilde B_1 aQ2) delta_Gamma_2.            (7.1)

The Sobolev traces in this formula are continuous zero-extension traces;
no product of two surface distributions occurs. A compact cutoff equal
to one on the support of wA,wB yields the ENTIRE source relation

 integral_Gamma_1(tilde A_2 bQ1-tilde B_2 aQ1)
 +integral_Gamma_2(tilde A_1 bQ2-tilde B_1 aQ2)=0.         (7.2)

Each trace is zero on portions lying in the other material and on the
exposed common exterior wall. On wall portions adjacent to bounded
common-fluid components it is retained; equality in E does not identify
it with zero. This calculation neither assumes nor manufactures a common
field in hidden fluid. It also does not convert either complete own-wall
phase current in (6.3) into the local pole integral.

## 8. Result of the attempted strengthening

The whole-curve signed primitive is now expressed directly as (2.4) in
the two actual next transported profiles. Keeping their entire next
forced states gives (4.5), exactly the existing full Green/transport
period. It supplies no separate elimination of the primitive skew term
or the signed fifth-wall sum. The global continuation keeps the exact
wall term (6.1), its complete negative remainder (6.3), and the possible
hidden traces (7.2). These are explicit unpaid physical terms.

The candidate automatic extra constraint has not been proved. The useful
next question is a NEW relation restricting W_nm and the full source
currents together, or a sign/nondegeneracy theorem for the complete terms
in (4.5), using the unchanged actual original sources. Periodicity of
t_n,t_m, the zero cap flux (5.1), or equality of the two far fields does
not by the calculations here split (4.5). No physical counterpair,
changed wall, extra incident data, source truncation or resonant deletion
has been introduced. General CB/SC uniqueness and this P-zero branch
remain open.
