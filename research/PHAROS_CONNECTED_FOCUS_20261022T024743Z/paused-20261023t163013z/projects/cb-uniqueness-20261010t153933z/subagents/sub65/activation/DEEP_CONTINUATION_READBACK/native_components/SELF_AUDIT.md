# Whole-candidate self-audit

AUTHOR_UNVERIFIED. An author audit is not independent verification.
No computation, auxiliary agent or verifier was used.

1. Actual input: native be009's B has major radius 32/k and minor radius
   8/k, its plane is exp(ik x_3) with coefficient one, and its collar
   fixes the original normal derivative. No interior real-layer evaluation
   is used. Native edce's actual layer formula appears only in the exterior
   to explain its known complex regularity.
2. Gauge: differentiating rho^(-1/2)v leaves the positive term
   v/(4rho^2). The conformal log factor is 64e^(alpha+beta). Neither
   term is discarded. All first-order coefficients are exactly zero.
3. Domain: |64+8e^alpha+8e^beta|>36 on the product strips. The needed
   target has T<L because 1600<1659. Each reflected endpoint belongs to
   its convex rectangle, including every endpoint in later iterates.
4. Ordinary/reflected distinction: R has two characteristic data and a
   (n!)^-2 estimate. Each V_j also carries its full diagonal R trace.
   Equations (3.1) and (3.4), not the R estimate, pay their convergence.
5. Moving endpoint: a_c=-b_P is fixed throughout T_2 iteration. Although
   the lower tau endpoint changes from -a to -s, its length is always
   <=diam D. Integrating sigma^n over the retained ordered a segment
   gives 1/(n+1). T_1 retains the ordered b segment. This does not require
   an invalid ordering of both variables or a contraction constant <1.
6. PDE/data equivalence: for V_2 differentiate first in b, then a.
   For V_1 differentiate first in a, then b. This removes the moving
   endpoint before the second derivative. The characteristic corner
   compatibility equals 1 by the correct Riemann datum.
7. Source dependence: the series terms are jointly holomorphic in all
   four variables, and the uniform majorants include moving source
   endpoints. The derivative bounds are four-variable Cauchy bounds.
8. Local theorem only: SAV10 Theorem 3.1 is used on the straight algebraic
   line t=0 and with the exact zero-first-order operator. The complete
   reflected integral remains. The global sentence after (4.38), the
   book it cites and the inaccessible Yu theorem are not premises.
9. No circular continuation: the right side of (6.1) uses f at r>=0.
   Its analyticity is proved before applying identity to its PDE residual.
   Real-analytic identity propagates zero for that already constructed
   residual; it does not assume the unknown continuation exists.
10. Gluing: chart restrictions use identical segment series on their
    convex intersections. The simultaneous deck transformation changes
    both source and field arguments. Exterior f is actually periodic.
    No independent logarithmic winding is quotiented out.
11. Physical domain: only the toroidal layer uses the meridian formula;
    near the rotation axis the old complete exterior field is retained.
    The joining collar is an open equality region, so the PDE and
    original Cauchy data persist across the original wall.
12. Uniform housing bounds: distance to the fixed core circle is
    Lipschitz. The entire r_*=1/(400k) wall neighborhoods belong to one
    fixed compact set separated from the new inner boundary by 3/(400k).
    Constants depend on the actual fixed exterior analytic norm and can
    be very large. No useful small control price is asserted.

## Counterexample-oriented sign and variable-potential test

This is a hand calculation that tests (6.1); it is not an extra predecessor.
Take the scalar equation f''(t)+lambda t f(t)=0, f(0)=0, f'(0)=1, with
no theta dependence. Its analytic Taylor solution is

    f(t)=t-lambda t^4/12+O(lambda^2 t^7).

For P=(-x,-x) in characteristic coordinates, x>0, the test coefficient
is C(a,b)=lambda(a+b)/8. At the field point Z=(r,r), first-order iteration
of the displayed V_2 equation gives

    (V_2,a-V_2,b)(r,r)
       = integral_(-x)^x [C(s,-r)-C(s,r)]ds +O(lambda^2)
       =-lambda r x/2+O(lambda^2).

The first-kernel expression gives +lambda r x/2. Hence V=V_1-V_2
satisfies D_theta^Z V=i lambda r x+O(lambda^2), and V(r,r)=0 by the
interchange symmetry of the two displayed equations. Formula (6.1) then
has correction

    -(1/(2i)) integral_0^x r (i lambda r x)dr
                       =-lambda x^4/6.

Together with -f(x)=-x+lambda x^4/12+O(lambda^2 x^7), this yields
-x-lambda x^4/12+O(lambda^2 x^7)=f(-x), with the correct sign and factor.
The naive point-to-point odd reflection would already fail at this order.
For C=0 the same equations give R=V_1=V_2=1 and recover odd reflection.
These tests did not refute the candidate; they do not prove it.

## Remaining risk and release boundary

The substantial new step is a simple but global majorant. Its ordered
variable, its exact equivalence to the two Cauchy-Goursat problems, and
the use of the local formula are the priority independent-review points.
Nothing has been promoted to the fact graph in this round. Author status
is preserved throughout all publication and report files.
