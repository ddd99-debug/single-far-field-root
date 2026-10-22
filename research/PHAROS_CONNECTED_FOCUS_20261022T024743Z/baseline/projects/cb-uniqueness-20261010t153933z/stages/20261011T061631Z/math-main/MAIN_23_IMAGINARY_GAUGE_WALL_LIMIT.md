# The imaginary quotient has a different wall cost

Main derivation, 2026-10-11, same stage. UNVERIFIED exposed advice for
the existing N12 gauge investigation; not part of its frozen submission.
Native fact_search for regularized quotient/current returned the existing
ccec/9777 controls and no accepted version of this calculation. MAIN21/22,
the operator's GLOBAL_REGULARIZATION note (including its comparison), and
the actual N12 working gauge were read. No external theorem is used.

## Actual sources and exact global equation

Use the same smooth real h in ker A, actual U and v=v_h, full original
shell and both original walls. Accepted ccec61f8b1a236b2 supplies the
actual source and boundary phase; 9777c4cd61c4e2fd does not supply any
automatic divisor annihilation. Put S=|U|^2, J=Im(bar U grad U),
D=S+t^2, F_t=v bar U/D=a_t+i b_t. For every t>0 this is smooth
on the WHOLE shell and zero on both walls. The exact identity checked
in the operator note is

 div(D grad F_t)+2i J.grad F_t=R_t,
 R_t=2t^2[grad bar U.grad(v/D)-k^2 F_t].                 (1)

In particular

 div(D grad b_t)+2J.grad a_t=Im R_t.                    (2)

This is not a homogeneous equation. The complete actual numerator is

 Im(v(x)bar U(x))=-integral_Gamma- h(y)
                          Im[q(y)P(x,y)bar U(x)]dS_y.   (3)

For separated x, its derivatives are the full differentiated qP source;
at the inner wall use the actual smooth traces, not an unlicensed
absolutely convergent differentiated kernel integral.

## A noncritical original-wall patch

Let n>=0 point INTO the shell and let y be wall coordinates. On a fixed
compact patch where the inward derivative a(y) of U is nonzero, smooth
Helmholtz/Dirichlet data have

 U=n a+n^2 a_2+O(n^3),  a_2=-(H_in/2)a,
 v=w+n zeta+O(n^2),

where H_in is real. On the inner wall w=-h q and a=q; on the outer
wall a=-r and Im(w bar r)=0. Thus on EITHER wall
Im(w bar a)=0. The term Im(w bar a_2) also vanishes. It follows that

 S=n^2 alpha(y,n),  Im(v bar U)=n^2 beta(y,n),
 alpha>=c>0,

with smooth real alpha,beta on a sufficiently small closed collar.
All these statements concern the actual phase-compatible response.
Define the smooth real B=beta/alpha. For n>0 it equals Im(v/U), and

 B(y,0)=Im(zeta/a),
 b_t=(1-theta_t)B,  theta_t=t^2/(n^2 alpha+t^2).         (4)

This is unlike the real quotient, whose leading term is (w/a)/n.
There is no assertion that B(y,0)=0. For an actual translation by b,

 B(y,0)=k d.b-b_T.grad_Gamma arg a,                    (5)

because the normal derivative of arg U tends to zero at a regular
Dirichlet wall. This agrees with the actual normal trace in N11.

## Weighted convergence, with the boundary layer retained

On any such fixed collar, uniformly for t in (0,1),

 ||b_t-B||_L2^2 <= C t,
 integral D |grad(b_t-B)|^2 <= C t.                    (6)

Proof: theta<=Ct^2/(n^2+t^2),
|partial_n theta|<=Ct^2 n/(n^2+t^2)^2 and
|grad_y theta|<=Ct^2 n^2/(n^2+t^2)^2. Smooth B and metric bounds
reduce the largest derivative integral to

 C integral_0^a t^4 n^2/(n^2+t^2)^3 dn <= C t.

The zero-derivative and remaining derivative terms have smaller or equal
orders (the term D theta^2 is integrable of order t^3).
For every fixed smooth collar weight psi, (6) implies

 integral psi^2 D |grad b_t|^2
      -> integral psi^2 S |grad B|^2 < infinity.        (7)

The unweighted H1 norm need NOT be bounded: when B at the wall is
nonzero the transition to the zero trace of b_t costs order t^-1
in its unweighted squared normal derivative. A weighted limit does not
preserve an ordinary Dirichlet trace. This is therefore not an H^m
estimate for the real divisor error E_epsilon.

## The current survives; the imaginary regularizer source is locally small

On the same noncritical patch write A=Re(v/U) for n>0. It has
A=A_-1(y)/n+A_0(y,n) with smooth real coefficients. Directly from
U=n a-(H_in/2)n^2 a+O(n^3),

 J_tan=O(n^2), J_n=O(n^3).                             (8)

The second bound uses that the n^2 coefficient of U/a is real;
it is not obtained by merely bounding |U||grad U|. Consequently
J.grad A=O(n) and the apparently singular real quotient is integrable
in the imaginary equation. Also a_t=(1-theta_t)A and
|J.grad a_t|<=C n, uniformly in t. These bounds follow term by term:
normal derivatives of a_t are O((n^2+t^2)^-1), tangential derivatives
O(n/(n^2+t^2)), and (8) supplies the stated factors.

The unregularized imaginary equation holds for n>0:
div(S grad B)+2J.grad A=0. Substituting (4) in (2) gives the EXACT
local residual identity

 Im R_t=t^2 div(B grad S/D)-2J.grad(theta_t A).         (9)

The t^2 Delta B terms cancel since D theta_t=t^2. Smooth coefficient
estimates and (8) bound its absolute value by
C t^2/(n^2+t^2) on the fixed collar (after decreasing its width to <=1).
In particular ||Im R_t||_L1<=C t. For the second term use
J_n=O(n^3), A=O(1/n) and the explicit derivative of theta; it is bounded
by C t^2 n/(n^2+t^2), including arbitrarily small n. No residual was
discarded before these estimates. Since b_t is bounded, its imaginary
weighted-source pairing tends to zero here.

Take psi supported tangentially in this patch and zero near the inner
edge of the collar; it may meet the original wall. Testing (2), with
b_t zero on that wall, and then using (6)--(9) yields

 integral psi^2 S |grad B|^2
   =-2 integral psi S B grad B.grad psi
       +2 integral psi^2 B J.grad A.                  (10)

The current term has no known favorable sign and need not vanish.
This local conclusion removes the 1/t REAL wall cost from the imaginary
test; it does not make the remaining identity coercive.

## Exact unpaid scope

Critical wall points (r=0 or q=0) and all interior zeros remain in
the full global regularization (1). Constants in (6)--(9) depend on
the noncritical lower bound for |a|. They CANNOT be taken uniformly
toward a divisor curve or a singular zero. Those are precisely where
N's real source moments remain to be controlled. No exhaustion argument
removing them without an error estimate is given.

This distinguishes a potentially more relevant phase-energy probe
from the already falsified unrenormalized full quotient estimate.
It neither proves M_j perpendicular to H0 nor H=H0, smooth lifting,
a same-data deformation, fixed-pair exclusion or N/CB uniqueness.
No new submission, author task, physical data or stage is requested.
