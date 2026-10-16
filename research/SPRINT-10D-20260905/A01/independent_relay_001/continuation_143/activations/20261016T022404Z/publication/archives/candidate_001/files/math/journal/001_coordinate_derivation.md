# C143 derivation 001: actual quotient and full transverse recurrence

Author derivation, not independently reviewed. RH_MODE=RETHLAS_ONLY;
HISTORY_VISIBILITY=V2_FULL_HISTORY, restricted to supplied workspace sources.
T0=2026-10-16T02:24:04.326263Z; HARD_END=2026-10-16T12:24:04.326263Z.
Requested Astra/ultra/priority; backend identity UNKNOWN. Sole native author.

## Fixed problem and analytic prerequisite

Let P(y)=sum(y_i^2+y_i^4)-1 and Omega={P<0}. Normalize the actual field by
u(y)=exp(-ik d.c) U_K(c+a O y), kappa=ka, delta=O^T d. Then
(Delta_y+kappa^2)u=0, p0=exp(i kappa delta.y), and u=p0+s with s outgoing.
The phase and coefficient are exactly those of the original incident wave.

Analytic Dirichlet boundary regularity is needed before the local holomorphic
division u=P A. At this entry this prerequisite is identified, not obtained
from smooth regularity in C048. A primary full-text analytic regularity source
is being acquired and checked. Every assertion below about the actual
holomorphic quotient is contingent on paying that prerequisite. The differential
identities themselves are exact identities for any smooth quotient.

On a conjugation-invariant local extension domain define the FULL reflection
u^sharp(y)=conjugate(u(conjugate(y))) before any curve restriction. Because P
has real coefficients, u^sharp=P A^sharp. This is not a new physical incidence.
On the real boundary nu=grad P/sqrt(chi), chi=sum P_i^2>0, so

    gamma=partial_nu u=sqrt(chi) A0,
    A0=(partial_nu p0-Lambda_out p0)/sqrt(chi).

Lambda_out is the outgoing DtN of this fixed real obstacle. The equality
uses the actual scattered trace -p0; A0 is not prescribed freely.

## Operator derived in all three coordinates

In a P1!=0 chart put tau=P(y), s2=y2, s3=y3 and y1=Y1(tau,s).
For any pulled-back function F,

    partial_y1 F=P1 F_tau,
    partial_yj F=Pj F_tau+F_sj  (j=2,3).

Differentiating these identities once more, including derivatives of Pj,
and summing gives

    L F=chi F_tautau+2 b.grad_s F_tau+Delta_s F+c F_tau+kappa^2 F,
    b=(P2,P3), c=Delta P=6+12(y1^2+s2^2+s3^2).

Thus u=tau A satisfies the COMPLETE equation

    2chi A_tau+2b.grad_s A+c A
      +tau(chi A_tautau+2b.grad_s A_tau+Delta_s A+c A_tau+kappa^2 A)=0.

With A_n=partial_tau^n A(0,s), its first relation is

    2chi_0 A_1+2b.grad_s A_0+c_0 A_0=0.                 (1)

It determines a transverse derivative, not a closed tangential ODE for A0.

## All-orders recurrence, with coefficient derivatives retained

For a coefficient h let h_j=partial_tau^j h(0,s), and put U_n=partial_tau^n
u(0,s). Here U_0=0 and U_n=n A_(n-1) for n>=1. Differentiating L u=0 m times
gives exactly

    sum_(j=0)^m binom(m,j)[chi_j U_(m-j+2)
       +2 b_j.grad_s U_(m-j+1)+c_j U_(m-j+1)]
       +(Delta_s+kappa^2)U_m=0.                       (2)

Because this particular P is separable, b_j=0 for j>=1. Therefore

    (m+2)chi_0 A_(m+1)
      =-sum_(j=1)^m binom(m,j)(m-j+2)chi_j A_(m-j+1)
       -2(m+1)b.grad_s A_m
       -sum_(j=0)^m binom(m,j)(m-j+1)c_j A_(m-j)
       -m(Delta_s+kappa^2)A_(m-1),                    (3)

where the last term is zero when m=0. For example

    3chi_0 A_2=-(2chi_1+2c_0)A_1-4b.grad_s A_1
                 -c_1 A_0-(Delta_s+kappa^2)A_0.       (4)

Every coefficient derivative in (3) is explicit. Set h=y1^2 and
R=1+tau-s2^2-s3^2-s2^4-s3^4. Then h+h^2=R, and on the real positive chart
h=(-1+sqrt(1+4R))/2. On its continued branch,

    partial_tau^n h=(-1)^(n-1) 2^(n-1)(2n-3)!!
                        (1+2h)^(1-2n), n>=1;
    c_j=12 partial_tau^j h, j>=1;
    chi_1=4+24h;
    chi_j=24 partial_tau^(j-1)h, j>=2.

All are evaluated at tau=0 in (3). In particular

    c_1=12/(1+2h), c_2=-24/(1+2h)^3,
    chi_2=24/(1+2h), chi_3=-48/(1+2h)^3.

Tangential derivatives in (3) act on the entire preceding expressions,
including these coefficients. In physical notation the coordinate operators
are D_tau=P1^(-1)partial_y1 and D_sj=partial_yj-(Pj/P1)partial_y1.
For example D_sj chi=2Pj(Pjj-P11) and
D_sj c=24(yj-y1 Pj/P1). Freezing these coefficients would change the PDE.

## Source form and escape calibration

With outward orientation on a real P1>0 graph,
dS=sqrt(chi) ds2 ds3/P1. Therefore

    gamma dS=(chi/P1)A0 ds2 ds3.                      (5)

This is the actual two-variable oriented source form. It removes no kernel
distance branch and supplies no continuation of A0 by itself.

On Y(z)=z(1,Lambda,i Lambda), Lambda^4=(1-z^2-z^4)/(2z^4),
sum Y_i^2=z^2, sum Y_i^4=1-z^2, sum Y_i^6=z^6. Thus P(Y)=0 and

    chi(Y)=4[sum Y_i^2+4sum Y_i^4+4sum Y_i^6]
          =4(4-3z^2+4z^6)=12+4(z^2+1)(2z^2-1)^2.

For real z>rho=sqrt(2/(1+sqrt(5))), chi>=12 and
P1(Y)=2z(1+2z^2)!=0. These are complex bilinear identities, not Hermitian
norm estimates. They do not transport A0 or prove a uniform transverse radius.

## Immediate actual-source route under investigation

Use the full exterior Green formula for s, retain both traces, and then pay
the plane's interior/exterior Green identity before reducing to a total
normal single layer. Investigate an explicit evaluation loop at large complex
radius which changes the sign of every real-source distance square root.
This transports a full three-variable germ with the ACTUAL two-variable
density fixed, and may give an exact outgoing/incoming branch return law.
Its application to an additional real wall must be proved separately.

## First unproved arrow

The exact local recurrence and actual real source -> a source-return or
continuation restriction that excludes an additional accessible real wall.
No T_Q1 or general CB conclusion is made.

## Hostile checks

1. Cauchy-Kowalevski would allow arbitrary analytic A0 locally: (1) cannot
   be a hidden tangential evolution law selecting the actual outgoing datum.
2. u|Y=0 carries no information about the two independent tangential
   derivatives of A0 needed by (3).
3. chi>=12 does not bound A0, the inverse of Lambda_out, or the actual
   analytic continuation radius along any finite nonlocal path.
4. A real-source integral evaluated inside Omega must not be identified with
   the analytic continuation of its exterior germ.

## Reproduction

Apply the chain and Leibniz rules as displayed. The supplied finite symbolic
script was copied to computation/check_characteristic.py before execution;
the first system-python invocation returned exit code 1 without output.
No successful computational certificate is claimed for that invocation.
