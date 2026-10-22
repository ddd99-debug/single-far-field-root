# Complete angular logarithms: a coefficientwise large-origin test

Same stage04, main derivation2026-10-11 18:58UTC. UNVERIFIED advice.
No submission or reassignment. This follows the FULL X20 angular body,
sections1--8c, read in full; it is not an independent fresh reconstruction.
Targeted fact/global-memory search found the accepted d4 scalar finite test
and old operator-log work, not an accepted version of the argument below.

## The narrower question

The exact X20 two-branch log PDE has no visibly singular coefficient as
q tends to infinity AFTER division by q. Can this explain all fixed-degree
large-q cancellations, without pretending to bound growth in the degree?
I think the following induction is a viable precise intermediate statement.
The outstanding point for an author to scrutinize is the delayed triangular
elimination in section3; this note is not a verified theorem.

Fix the original exact circular model and existing-origin set A_n, both
signs, all wall parameters and strict slope as in accepted652aba/c3b/11da/d4.
No new origin or physical parameter is selected. Put t=1/q and

    nu(t)=sqrt(b(1+3t+2t^2)+t^2/4),   nu(0)=sqrt(b).

For ACTUAL q, nu(1/q)=mu(q)/q. Auxiliary interpolation in t labels
coefficient formulae only: it asserts no new periodic Helmholtz field or
origin at nonintegral q, and no infinitude of A_n.

Proposed conclusion: for each fixed excess degree s, the COMPLETE normalized
axis-log coefficient f_(q,sigma),s is the restriction to t=1/q of a finite
trigonometric polynomial whose coefficient functions are continuous on
[0,1/n] and analytic locally near each point of that interval. In particular

    sup_(q in A_n, sigma) ||[z^s]f_(q,sigma)||_tau < infinity

for each FIXED s,tau. The constant may grow faster than exponentially in s.
There is no uniform transverse radius, convergence or general X conclusion.

## 1. The mixed-branch equations have no negative t powers

Use exactly X20's general-a gauge A(x,y),B(x,y), full g(theta) second wall
and two separate logs chi_+,chi_-. Its plus equation becomes

  4 chi_y+4x chi_x chi_y+4t x chi_xy
  +kappa^2 x B[chi_theta^2+2i sigma nu(t)chi_theta
               +t chi_thetatheta-b(1+3t+2t^2)]
  +t^2 x A=0.                                            (1)

The minus equation interchanges the derivative roles of x,y, keeping the
SAME A,B arguments. The complete two wall log equations have no q left.
All their wall units/inverse maps are fixed analytic germs independent of t.

Given the pure plus/minus axes, the coefficient of x^i y^(j+1) in the
plus log is determined by division by

                     4(j+1)(1+i t).                     (2)

The products use already lower total-degree coefficients: chi has no
constant term and the x factor compensates one transverse derivative.
There is no lost negative q power in this coefficient equation. The minus
branch has the analogous denominator. For each finite total degree all
these denominators are nonzero on t>=0, including t=0. Angular derivatives
are finite multipliers on each finite Fourier support. This is a finite
algebraic recursion, not an analytic-scale boundedness assertion.

## 2. The delayed resonant diagonal remains nonzero at t=0

The full first-wall relation determines the minus axis; retain both
nonresonant second-wall characters. As derived in X20 section7, for s=3j>0,
p=q+s, the delayed diagonal on the plus-log coefficient is

  -i exp(i s alpha) kappa zeta p/[4(p+1)(p+2)]
   *kappa^2[partial_theta^2+2i sigma mu(q)partial_theta
                         +b s(2q+s+3)].                 (3)

Rewrite the WHOLE product before sending q to infinity. It equals

  D_s(t)=-i exp(i s alpha) kappa^3 zeta/4
     *(1+s t)/[(1+(s+1)t)(1+(s+2)t)]
     *[t partial_theta^2+2i sigma nu(t)partial_theta
                              +b s(2+(s+3)t)].          (4)

Thus at t=0,

  D_s(0)=-i exp(i s alpha) kappa^3 zeta/2
                      *(i sigma sqrt(b)partial_theta+b s). (5)

The exact offset cone is |ell|<=rj=rs/3. Products used in taking a scalar
log preserve that cone because the floors of excess degrees are subadditive.
On its Fourier mode exp(i ell theta), the last factor of(5) is

              b s-sigma sqrt(b)ell
       >=sqrt(b)(sqrt(b)-r/3)s >=sqrt(b)delta s>0.       (6)

The last inequality follows by taking x to infinity in the EXISTING strict
slope hypothesis mu'(x)>=r/3+delta for every real x>=n. For positive t with
q=1/t>=n, the same real-variable cone estimate used for the accepted origin
recursion bounds the symbol away from zero; it does not require mu(q) to
be integral. At t=0 the explicit expression(6) supplies the missing endpoint.
For each fixed s the finite-dimensional inverse is therefore analytic near
each point of the compact interval[0,1/n]. No common complex t-neighborhood
for ALL s is asserted.

For s not divisible by3, the first wall-eliminated diagonal is simply
2i sin(s alpha), a nonzero constant for BOTH nonresonant characters.

## 3. The induction that needs checking

Induct in excess degree with the same three-degree delayed bookkeeping as
the complete accepted Schur recurrence. Use(1),(2) for mixed branch terms;
the first wall solves the minus pure coefficient; the second wall solves
both nonresonant coefficients. At s=3j, solve the two intervening
nonresonant rows before the delayed degree s+3 row, and divide by(4).
Do not evaluate L at the clean input frequency in any older source term.

Why higher coefficients should not contaminate this step: the log variation
delta h=q h delta f has leading degree q+s, and its later products with
the complete unit have strictly higher degree. The complete wall map has
zero diagonal in the resonant character; after elimination of the two
nonresonant rows, its first resonant diagonal occurs three degrees later.
Changing an independent coefficient at s+3 therefore does not enter the
current delayed equation. Products with the previously known f_3 cannot
change that diagonal: they first create resonant axis degree q+s+3, whose
own residual starts a further three degrees later. The full log trace
denominator multiplies a residual with all earlier solved coefficients
zero, so it does not change its first surviving coefficient either.

This is the same reason the exact derivative(3) has no dependence on the
already constructed f. It should be checked directly against the complete
nonlinear coefficient elimination, including the s=3 starting case. A
formal derivative identity alone is not an excuse to skip that bookkeeping.
Subject to this triangular check, each new coefficient is a finite rational/
analytic expression in t,nu(t), fixed wall parameters and earlier coefficients,
with only the nonzero divisions above. Induction gives the proposed conclusion.

The resulting t=0 equations are the full two-wall angular Hamilton–Jacobi
equations obtained by setting t=0 in(1), with their complete wall compositions.
They are only a FORMAL coefficientwise limit. No analytic eikonal solution,
uniform passage through all degrees, or q-independent phase at finite q is
asserted. If A_n is finite the interpolation remains an algebraic device.

## 4. What this would and would not buy

It would explain O(q) growth of every FIXED coefficient of Log(h/(F z^q)),
including both nonresonant characters, rather than only degrees8/9. That is
an all-degree statement about q dependence, distinct from a finite table.
It still permits the constants in degree s to grow like s! or worse.
To obtain the desired fixed-radius full-column bound one needs exponential
control in s, or a different direct signed-column mechanism.

The term t partial_theta^2 is harmless in a fixed finite coefficient space
and unbounded on the full same-radius cone algebra. These are compatible
statements, not competing proofs. Recursion denominators 1+i t have complex
zeros approaching t=0 as i grows, so coefficientwise analyticity cannot be
promoted to a joint complex neighborhood automatically. The main obstacle
is still the whole-degree analytic estimate. No extra review call is requested.
