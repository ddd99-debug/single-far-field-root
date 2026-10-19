# Actual noncharacteristic projection tangency: paid zero component and division

AUTHOR_RESEARCH, outside frozen review_001. This proves a Q-zero/domain prerequisite at actual P_a=0, chi!=0 endpoints; it does not assert endpoint ambient extension.

## Statement and exact assumptions

Let Y0=(a0,0,0), Re a0>0, be an endpoint of the original physical lift. Assume P_a(Y0)=0 and chi(Y0)!=0. Since chi=4P_aP_b+P_s^2, one has P_s(Y0)!=0. The original Q is therefore locally a graph s=psi(a,b), with psi(a0,0)=0. The actual field is holomorphic on the same T, solves the same Helmholtz equation, and has the Q-open zero germs along the incoming physical lift from PHYSICAL_ROOT_LIFT.md.

Then a sufficiently small local Q intersect T is connected, its entire restriction of U_sigma is zero, and a small fixed a-root cluster has all its roots zero-labelled whenever its complete a disc lies in T. In that actual open region U is divisible by the local Weierstrass polynomial in a, with all multiplicities retained.

## Connectedness and physical identity

Write a=a0+u+iv, b=x+iy. Set

G(x,u,v,y)=Re(a0+u+iv) x-[Im psi(a0+u+iv,x+iy)]^2.

At the endpoint partial_x G=Re a0>0. On a small fixed rectangular box retain partial_x G>=c>0 and Re a>=c. Choose the x half-width e first and shrink the other three half-widths so G(-e)<0<G(e) uniformly. This is possible because psi tends to zero and G(0) is nonpositive. There is a unique continuous threshold theta(u,v,y)>=0 with G=0. The positive set theta<x<e is connected by its explicit product parametrization. This positive set is precisely the local graph in T.

The incoming lift has a=(1+tau)h(tau), b=(1-tau)h(tau), s=0 and lies in this box for tau close to one. Its Q-open zero germ, not just its center value, identifies the actual holomorphic restriction with zero throughout the connected graph portion. No choice of another root or field occurs.

## Fixed cluster and all-root constraint

Since the original restriction P(a,0,0) is a nonzero quartic in a with leading coefficient (1+t2^4+t3^4)/16, the endpoint has finite multiplicity m in {2,3,4}. Choose A>0 so |a-a0|=A encloses only this root and P has a positive minimum on that circle. For sufficiently small complex b,s, the circle remains root-free and encloses m roots counted with multiplicity. On this fixed product neighborhood write P=E W, where E is nonvanishing and W is the monic degree-m local root polynomial. W can equivalently be defined from contour power sums and Newton identities, so no single root branch is used.

For any b with Re b>0 and s for which the full closed a disc lies in T, all roots of W are points of the preceding connected Q portion after shrinking. Thus U vanishes on Q-open neighborhoods of all these roots. Since Q is smooth, the ordinary local holomorphic division by its defining function gives U=P V near each root. Consequently U/W is holomorphic across the complete cluster at this (b,s), including multiple roots. Away from the roots it is the actual quotient. This provides a holomorphic quotient throughout the disc and its actual tube-parameter neighborhood.

In particular a complete paid slice b=epsilon, |s|<=sqrt(c epsilon/2), is available for small epsilon, with a fixed a disc. No hypothetical contour outside T is involved in this assertion.

## Full finite remainder constraints, including multiple roots

For |z-a0|<A define

R(z;b,s)=(1/(2pi i)) integral_{|xi-a0|=A} [U(xi,b,s)/W(xi,b,s)] [W(xi,b,s)-W(z,b,s)]/(xi-z) dxi.

The bracket divided by xi-z is a polynomial of degree at most m-1 in z, so R is the complete Weierstrass remainder. The Cauchy formula rewrites it as U(z)-W(z) times the Cauchy integral of U/W. Since the latter quotient is holomorphic inside the circle, R=0 on the entire paid region. This gives m exact analytic linear constraints on U, stronger than a single symmetric mean of root values. It includes derivative divisibility at a multiple root.

Differentiating these identities in b is legitimate on the actual tube region. The Helmholtz equation determines U_b up to one a-independent function; the remaining m-1 differentiated remainder conditions are compatibility relations and must be retained in any convergence proof. Replacing all of them by the single mean condition (FC2) loses information and has not justified an analytic endpoint radius.

## Exact remaining step and scope

The actual all-root Q-zero/division premise is now paid for P_a=0,chi!=0, including P_b=0. What remains is a convergent full-dimensional continuation estimate using all of these constraints. Neither the remainder formula nor its formal b derivatives supply that estimate. The aligned P_a=chi=0 case has a different local Q/tube geometry and is not covered by this connectedness proof. Whole-M ambient coverage and original Xi transport remain unpaid.
