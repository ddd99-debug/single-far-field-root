# C004 — actual-source Newton cost for a complementary two-wall trial

AUTHOR_RESEARCH. This tests the SAME J037 residual, not worst-direction conditioning. It is a deliberately restricted four-real-control diagnostic: P0 and P1 on BOTH walls. It is not a lower bound for the full two-wall P0..P3 or arbitrary smooth control spaces.

## Exact finite problem

Use dimensionless heights g=k h and normalized outputs f=k F/(4pi); C001's two columns c0,c1 are then unchanged. Let delta=b-a=pi, a=n*pi. The actual Newton forcing is

 dot f0=0, dot f1=R=-3delta/[(a+i)(b+i)].

Solving the TWO real degree-zero equations eliminates two controls exactly:

 v_a=(a+1/a)s, v_b=(b+1/b)s, u_b=u_a+delta*s,

where u_j,v_j are the dimensionless coefficients of P0,P1. The remaining exact equation is C*u_a+D*s=R, with

 A(x)=3x^2/(x+i)^2,
 B(x)=-3x(x^2+i*x-1)/[(x+i)(x^2+3i*x-3)],
 C=A(a)-A(b),
 D=(a+1/a)B(a)-(b+1/b)B(b)-delta*A(b).

For real u_a,s the determinant is Delta=Re(C)Im(D)-Im(C)Re(D), and Cramer's formulas use

 u_a=[Re(R)Im(D)-Im(R)Re(D)]/Delta,
 s=[Re(C)Im(R)-Im(C)Re(R)]/Delta.

All these functions are explicit rational expressions for the actual source/derivative, and every nonaxial mode remains physically zero by symmetry. The whole derivative still has its higher axial outputs; none is asserted matched.

## Analytic asymptotics at the fixed source and fixed gap

Put t=1/a with delta fixed. Expanding the rational denominators at t=0 is a convergent analytic calculation on a sufficiently small disk, so each remainder below is justified for fixed delta, not merely a formal numerical fit. Direct multiplication gives

 A(x)=3-6i/x-9/x^2+12i/x^3+15/x^4+O(x^-5),
 (x+1/x)B(x)=-3x+9i+18/x-30i/x^2-36/x^3+O(x^-4).

Substitute 1/b=t/(1+delta*t):

 C=-6i*delta*t^2+(-18delta+6i*delta^2)t^3+O(t^4),
 D=6i*delta*t+(27delta-6i*delta^2)t^2+O(t^3),
 R=-3delta*t^2+(3delta^2+6i*delta)t^3+O(t^4).

Therefore the real determinant and the two numerators satisfy

 Delta=54delta^2*t^4+O(t^5),
 numerator(u_a)=-18delta^2*t^3+O(t^4),
 numerator(s)=-18delta^2*t^4+O(t^5).

For every sufficiently large fixed n, this selected real four-column system is invertible and its UNIQUE actual-source Newton vector obeys

 u_a=-a/3+O(1), s=-1/3+O(1/a),
 v_a=-a/3+O(1), u_b=-a/3+O(1), v_b=-a/3+O(1).

The physical speeds are these quantities divided by k. In particular h_a(mu)=[u_a+v_a*mu]/k has ||h_a||_infty=(|u_a|+|v_a|)/k=2a/(3k)+O(1/k). The exact low residual of size O(a^-2/k) does NOT give a small Newton step in this trial. The leading deformation moves the forward cap on the scale of the whole radius. It exceeds C002's excluded/protected small collar, whose scale is O(a^-2/k), by O(a^3). It is not a lawful established finite step, and no nonlinear remainder is estimated.

No n->infinity family is offered for compact realization: the asymptotics diagnose cost only. This calculation also makes no claim about a particular small n without evaluating its exact rational formulas. Constants hidden in O(.) are finite analytic expansion constants, not paid inverse or nonlinear-radius constants.

## Both-wall freedom and unresolved comparison

The lead's exact inner P0..P3 rank calculation was read in full along with its source. Its nonzero determinant defeats an unconditional rank-deficiency claim but does not bound the source-specific inverse or nonlinear radius. C004 uses a DIFFERENT, complementary four-column real subspace; it is not inferred from the lead's determinant and it does not exclude cheaper solutions in larger two-wall spaces. In particular extra controls may cancel the expensive component found here. No generic bad-direction vector is used.

## Exact computation receipt and reproducibility

The saved exact_two_wall_asymptotic.mjs is an intended tiny BigInt series check for this specified calculation. Its direct module import was rejected with EPERM during realpath resolution before execution. It was NOT run, and there is NO successful computational return. No alternate file-access mechanism, installation or permission change was attempted. The mathematical conclusions here rest on the displayed rational formulas and direct analytic coefficient multiplication, not on a fictitious computer check.

Independent reproduction: expand A and (x+1/x)B through the displayed orders; insert b=a+delta; compute the three 2x2 determinants; divide their nonzero leading coefficients. For the finite problem, use the exact rational expressions, retaining all real/imaginary parts. A successful future computation must be separately authorized and recorded; this document does not claim it has happened.

First open arrow: determine whether the actual residual has an affordable REAL correction in the complete permitted two-wall control class, with a nonlinear estimate sufficient to reach exact degrees0 and1 while maintaining one fixed non-diagonal smooth protection.
