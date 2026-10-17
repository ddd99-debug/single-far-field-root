# R004 A: a fixed-source symmetry can force zero component constant

RH_MODE=RETHLAS_ONLY. Exact conditional diagnostic within the original
legal class, not a new obstacle experiment and not a uniqueness theorem.
The main target is not restricted to symmetric obstacles.

## Statement

Suppose an original legal D happens to be invariant under reflection
sigma across a real affine line parallel to the original incident
direction d. The ORIGINAL coefficient-one plane satisfies p(sigma x)=p(x).
Then its actual H,H# are even under the complexified reflection and
the actual coefficient K is odd:

    H(sigma X)=H(X), H#(sigma X)=H#(X), K(sigma X)=-K(X).  (S1)

Consequently, if a connected common analytic component of H=H#=0
is carried to itself by that reflection, its actual constant K is zero.
This statement does not assert that such a common component exists or
is reachable by the actual S.

## Proof

Reflection of the ORIGINAL U solves the same exterior Dirichlet problem
with the same p because both D and p are invariant. Outgoing uniqueness
therefore gives U composed with sigma=U, hence the corresponding exact
affine parity of F and the even parity of H. Reflection commutes with
physical conjugation, so the H# assertion follows too.

For K, use real coordinates centered at any point of the fixed line and
rotate its direction to the x axis. The change of origin multiplies
the original far field by exp(ik theta dot a); this is just the exact
coordinate covariance proved in SIGNED_FORM_001. In these coordinates
the same angular far field has F(t)=F(-t). Thus F_m=F_-m and the fixed
origin value K(0)=-sum sign(m)|F_m|^2 is zero.

Swapping z,w is the complexified reflection. It reverses d_minus.
As both H,H# are invariant, sigma^*alpha(H,H#)=-alpha(H,H#).
Therefore K composed with sigma+K is constant. At the fixed origin
it equals 2K(0)=0, giving (S1). This uses the ACTUAL offset, not an
arbitrary renormalization of a primitive.

Let the reflection carry a connected common component to itself.
The exact differential dK vanishes there, so its constant kappa is
also its value at a reflected point. Equation (S1) gives kappa=-kappa,
and therefore kappa=0.

## What this settles and what it does not

The original target includes reflection-symmetric obstacles with the
fixed plane parallel to their axis; no new hypothesis may exclude them.
Thus in that permitted subcase any reflection-invariant common source
component would automatically have zero K. The signed offset alone
cannot distinguish it from a forbidden hypothetical component.

This is not a counterexample to a nonzero-K claim: existence and actual
reachability of the common component have not been proved. It instead
identifies the exact missing no-access obligation in an allowed source
subcase. No obstacle parameters, densities or physical solutions were
searched or optimized. The first unpaid line is that the same S cannot
reach such a zero-constant curved component (or that it cannot exist).
