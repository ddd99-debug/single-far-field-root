# Explicit full-principal-form obstruction for the same tangent flow

COORDINATOR AUTHOR CANDIDATE. No independent verdict. This tests the concrete flow034, not every possible contour, not actual scattering singularity, and not T_Q1. The small exact certificate035 actually ran with exit0/all19 Fraction comparisons true. No floating search or scattering computation was used.

## Statement under test

For the SAME polynomial P, take the local complex flow F_s of
V=2(P_x partial_zeta-P_zeta partial_x)
starting at R=(rho,0,0) in (x,eta,zeta) coordinates from034.
The flow carries R along the exact escape curve eta=0,
x=x(zeta)>0, x^2+x^4=1+zeta^4/8.
There is a finite s_c before zeta reaches2 such that the FULL pullback
Euclidean Laplacian is not elliptic at R on a nonzero REAL covector.
Nevertheless det DF_s=1 and chi(F_s(R))>0 there.
This is a specific failure of using that flow as an everywhere elliptic
coordinate-family realization of the desired continuation.

## Flow and variational equations

Write n(x)=2x+4x^3, n0=n(rho)>0. Along eta=0,
dx/ds=zeta^3, dzeta/ds=2n(x),
s(zeta)=integral_0^zeta dt/(2n(x(t))).
This solution and its complete local holomorphic flow exist for
0<=zeta<=2, by the polynomial ODE and compactness of this finite trajectory.
The local derivative is invertible, with determinant1, because div V=0.

Define the ACTUAL geometric integrals
I0(zeta)=integral_0^zeta n'(x(t))/n(x(t))^3 dt,
I1(zeta)=integral_0^zeta t n'(x(t))/n(x(t))^3 dt.
All quantities below refer to this one flow, not a proposed arbitrary
matrix or freely selected transport.

In (x,eta,zeta), put
J=DF_s(R)=[[E,B,A],[0,1,0],[F,D,C]].
Conservation of P and eta, and differentiating the flight-time integral,
give
A=zeta^3/(2n0), C=n/n0,
F=n0*n*I0, E=n0/n+zeta^3*n0*I0/2,
D=-n*I1, B=-zeta^3*I1/2-zeta/n.
Here:
- varying initial zeta is the time-shift direction V(R)/(2n0);
- varying initial x changes the conserved P by n0 dx;
- varying initial eta changes P initially by0, and P_eta at eta=0
  is zeta, so x_eta at fixed zeta equals -zeta/n.
Differentiating1/(2n) with these two conserved-parameter changes gives
the displayed I0/I1 signs. No transverse derivative is discarded.

Consequently EC-AF=1, and the inverse matrix is
J^-1=[[C,l,-A],[0,1,0],[-F,m,E]],
l=AD-BC=zeta/n0,
m=BF-ED=n0(I1-zeta I0).

## Exact complete principal symbol

Use the real Wick variables (x,q,T), eta=q-T, zeta=q+T.
The variational matrix of the flow in these variables is a real matrix R_s;
the original complex Cartesian Jacobian is S R_s S^-1 with
S=diag(1,1,i). Put
h=R_s^-1 diag(1,1,-1) R_s^-T.
The pullback Euclidean principal matrix on REAL original Cartesian
covectors is S h S, not just the normal coefficient chi.

The inverse-flow third Wick coordinate is
T_initial=(-F x+(m-1)eta+E zeta)/2.
Its Lorentz gradient square therefore is exactly
h33=F^2/4+E(m-1).
At s=0 this equals -1. At any zero of h33 the REAL original covector
e3=(0,0,1) has complete principal symbol
e3^T S h S e3=-h33=0.
Thus proving h33>0 at a finite point proves a preceding loss of ellipticity.
There is no inference from a determinant or from index0.

## Paid finite sign at zeta=2

At zeta=2,
x_*^2=(sqrt(13)-1)/2,
n_*^2=26(sqrt(13)-1), chi_*=n_*^2-32.
Also n0^2=10(sqrt(5)-1).
Elementary positive rational bounds give
7/2<n0<18/5, n_*>8, chi_*>178/5.

The integrand f(t)=n'(x(t))/n(x(t))^3 is decreasing:
in u=x^2 it is
(1+6u)/(4u^(3/2)(1+2u)^3),
whose logarithmic derivative has numerator
-3(1+8u+28u^2) over the positive denominator
2u(1+6u)(1+2u).
Since x(t) increases, f decreases.

At t=1/2,1,3/2,2 respectively, positive upper bounds for x(t) are
79/100,821/1000,937/1000,23/20.
They follow by substituting in x^2+x^4>1+t^4/8.
Direct positive-rational evaluation gives respectively
f(t)>21/100,7/40,9/100,3/100.
The four right-endpoint lower rectangles therefore yield
I0(2)>(21/100+7/40+9/100+3/100)/2=101/400>1/4.
Every displayed rational inequality was checked exactly in035.

Since I1>=0 and E>0,
h33>= n0^2 chi_* I0^2/4
      -n0(4+2n0/n_*)I0-n0/n_*.
The paid bounds imply this is strictly greater than
109 I0^2-18 I0-1/2.
That polynomial is increasing for I0>=1/4, and its value at1/4 is29/16.
Hence h33(2)>29/16>0. By continuity h33 vanishes at some
0<zeta_c<2, while chi along this very curve remains at least12.
The corresponding s_c is positive and finite.

## Physical and methodological boundary

This proves, if the displayed complete Jacobian derivation survives review,
a concrete obstruction to ONE natural parameter-holomorphic elliptic
pullback route, even though its wall and volume Jacobian remain regular.
It does not prove failure of the original field's analytic continuation,
nor of hyperbolic/mixed methods, nor of another coordinate deformation,
nor of any actual competitor. A PDE may be solvable beyond loss of this
elliptic formulation; no contrary claim is made.

A strict-nested actual-field realization using a cutoff equal1 near K
would retain this local principal form at R. Its cutoff may not be freely
chosen for arbitrary intersecting D, and no competitor hypothesis is
silently imposed on T_Q1.

This is not an upgrade of the normal-symbol identity to a global fact.
It is an explicit full-symbol countertest which distinguishes those two.
The original kappa term is zeroth order and does not alter the tested
principal symbol. No choice of input, new geometry, or omitted angle
mode enters the calculation.

Next relevance is a choice, not an assertion: either obtain an actually
controlled alternative contour/actual-source mechanism, or retain this
as a failed method. Do not produce a new round solely for this algebra.

