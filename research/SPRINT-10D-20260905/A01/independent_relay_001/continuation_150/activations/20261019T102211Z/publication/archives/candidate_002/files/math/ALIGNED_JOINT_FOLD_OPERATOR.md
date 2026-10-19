# Exact weighted operator for the joint aligned fold

AUTHOR_RESEARCH. This calculation concerns the quadratic leading model of the actual joint discriminant. It is not a source chart and is not covered by either frozen review.

## Coordinate map with the transverse critical value retained

For Q_model={b=(a-a0)^2+d s^2}, put

a=a0+alpha+zeta, b=zeta^2(1+d y^2), s=zeta y.

The Jacobian in (zeta,y) of (b,s) is 2zeta^2. The map is a local coordinate away from zeta=0 and is ramified there. Define the differential operators

E=zeta partial_zeta-y partial_y-zeta partial_alpha,

F=partial_y-d y E.

Direct inversion of the Jacobian gives the original derivatives

partial_a=partial_alpha,
partial_b=E/(2zeta^2),
partial_s=F/zeta.

Indeed partial_s zeta=-d y, partial_s y=(1+d y^2)/zeta and partial_s alpha=d y. The identities E(zeta)=zeta and F(zeta)=-d y zeta determine the derivative-of-coefficient terms.

Thus for V(alpha,zeta,y)=U(a,b,s), the complete pulled-back Helmholtz equation multiplied by zeta^2 is

[2 E partial_alpha+F^2+d y F+kappa^2 zeta^2]V=0.          (JF)

The zero Dirichlet branch is alpha=0. Equation (JF) retains every Euler, y and first-order term. There is no division by d, so d=0 is a special case, not an assumed case.

## The equation at the exceptional divisor

At zeta=0, E0=-y partial_y and F0=(1+d y^2)partial_y. Consequently the leading constraint is

-2y V_{alpha y}+(1+d y^2)^2 V_{yy}+3d y(1+d y^2)V_y=0.

If an actual smooth U descends, then V(alpha,0,y)=U(a0+alpha,0,0) is independent of y and satisfies this constraint. The constraint alone does not force convergence in zeta or establish descent.

## Exact descent condition once convergence is available

After replacing alpha by a-a0-zeta, write the analytic candidate as W(a,zeta,y). A genuine analytic function of original (a,b,s) becomes a convergent series in the invariants

s=zeta y, b-d s^2=zeta^2.

Therefore its coefficient of zeta^n is a polynomial in y of degree at most n, with only powers y^l for which n-l is nonnegative and even. Conversely, those conditions imply analytic descent: each monomial zeta^n y^l becomes (b-d s^2)^((n-l)/2)s^l. Cauchy coefficient bounds on a fixed zeta,y polydisc give convergence whenever

|b-d s^2|^(1/2)/r_zeta+|s|/(r_zeta r_y)<c

for a fixed c<1. The expression defines a genuine open neighborhood of b=s=0 after choosing sufficiently small ordinary radii.

For an actual C-infinity field, its Taylor expansion in b and s gives these polynomial/parity restrictions on any already convergent pullback. This observation does not create a convergent pullback. The required local matching is in a sector where Re b>0 and Re a Re b>(Im s)^2, and must hold on a complex open set.

## Why the word regular-singular is insufficient

A general regular-singular PDE in zeta with tangential derivatives can have nonzero smooth flat solutions. For example

zeta u_zeta=(1-y)u_y,

has u=exp[-(1-y)/zeta]. On a sufficiently small complex y disc and any sufficiently narrow closed right zeta sector, this u and every finite derivative tend to zero at zeta=0, yet u has no holomorphic extension. Thus no unproved blanket assertion that smooth regular-singular solutions are analytic may be imported into (JF).

This example is not a solution of (JF), has no zero alpha boundary and is not a physical counterexample. It identifies why the exact joint operator and Dirichlet constraint must be used in the convergence estimate.

## First unpaid implication and next calculation

The open implication is a convergent analytic pullback for the actual joint fold operator, from the actual one-sided field and zero alpha trace, with the complete transverse coupling. The next calculation is to expand (JF) coefficientwise in alpha,zeta,y, impose the smooth-descent polynomial/parity constraints, and determine whether they restore the factorial estimate lost by division in unweighted coordinates. Higher contact m=3,4 and actual analytic lower-order terms remain explicit subsequent obligations.
