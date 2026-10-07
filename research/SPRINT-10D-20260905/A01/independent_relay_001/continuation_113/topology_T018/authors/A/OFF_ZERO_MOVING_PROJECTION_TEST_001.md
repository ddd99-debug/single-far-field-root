# Actual moving-projection obstruction on the shared U

Author derivation; no acceptance or service verdict. Same C111 positive
S*=S(t0), t0=tau/4, and literal shared U(rho). This completes the test
marked provisional in FIRST_NONAUTOMATIC_TEST.md. It concerns a specific
nonlinear coordinate choice, NOT physical nonexistence or all alternatives.

## 1. Definitions, hypotheses and scope

Use uncentered normalized coordinates. Let U=I+P_A[-I|A] be the actual
complete response and F=e^(-i chi)U|B. Let a,b be its phase-normalized
inner and outer outward normal derivatives. Write v=1/10,
R f=Re f-(u/v)Im f, S f=Im f/v, bR=Rb, m=Sb/bR,
J=S-mR, c0=v alpha/gamma. Reflection extends these real-slice formulas
to the same analytic slots as C112. Only bR is inverted.

On any actual reciprocal chart define the MOVING residual coordinate

    G(S)=c0 J_b(S) F(S).

This alone is not a full equivalent system: the other real component,
both low rows, weighted constant, source controls and geometry gauge
still have to be retained or lawfully eliminated. The result below
tests the derivative of this coordinate wherever it is used.

For arbitrary real velocities in a normal-graph coordinate at the
CURRENT state, with explicit phase-normalized source rate f0,

    W=U_A[f0]+P_A[-e^(i chi)a H_A],
    dF=e^(-i chi)W|B+b H_B-i dchi F,
    db=e^(-i chi)partial_nB W
       -H_B[Hcurv b+(Delta_B+1)F]
       -grad_B H_B . grad_B F-i dchi b.                 (1)

Here f0 includes all dc_j Q_j+c_j D_lambda Q_j and explicit dt/source
terms, with no independent center rate in this uncentered convention.
For a conformal chart add its material tangential derivative in both
lines; for centering add the actual transport and once-recovered phase.
These are equalities of the complete exterior solution, not mode tests.

## 2. Exact moving real projection derivative

Because dR=-du S and S is fixed,

    dm=(J db)/bR+du m^2,
    dG=c0[J dF-(RF/bR)J db+du m JF].                 (2)

This follows by differentiating the quotient Sb/Rb and then JF; there
is no use of F=0. In particular, at fixed u,chi and A/source, the exact
outer-normal derivative is

    D_B G[H]=C_F . grad_B H+V_F H,
    C_F=c0 (RF/bR) J(grad_B F),
    V_F=c0 (RF/bR) J((Delta_B+1)F).                  (3)

The curvature term vanishes in (3) only because Jb=0; the displayed
residual/Laplace and derivative-of-normal terms do NOT vanish. Formula
(3) is a convenient isolation test, not the full joint derivative.

## 3. An exact same-U family on which C_F is not zero

Let the anchor map be Phi*,Q*. Choose sufficiently small real e and set

    Phi_e(w)=Phi*(exp(e)w), Q_e=Q*exp(-e),
    t=t0, lambda=lambda*, c=0.                         (4)

The inner embedding is exactly unchanged: its two arguments in Phi_e
are Q_e exp(+-i theta), which become Q* exp(+-i theta).
The outer embedding is the actual anchor fluid level r=exp(e). Thus
the A-forward field U* is unchanged, and only its evaluation wall moves.
The actual barycenter/source center is also unchanged. No field of B
is evaluated inside B, and B_e is not declared a zero wall.

For sufficiently small |e| this is a path in the SHARED U(rho): the
anchor has the stipulated holomorphic neighborhood of its closed
H_infinity annulus, so dilation converges in the twelve-derivative norm;
Q* is an interior admissible modulus; the real gap, reach, radialness,
support and volume conditions have their anchor reserves. Both source
parameters are unchanged. These are actual small old-anchor candidates,
not new exact states or a claim of enlarged protected coverage.

At e=0 conformal orthogonality gives normal speed ell=sqrt(J_1*)>0,
with zero tangential speed. Since F*=0, the Helmholtz decomposition and
the normal derivative formula give

    F_e=e ell b*+O(e^2),
    b_e=b*-e ell Hcurv* b*+O(e^2),
    m_e=m*+O(e^2).                                    (5)

The third identity is essential: J*(-ell Hcurv* b*)=0. Thus the
possible first-order change of J queried in the early record is ZERO
on this actual family. Differentiation of the pulled-back gradient
metric only affects the O(e^2) term in grad F_e, since F*=0.
Applying J* to grad(ell b*) removes (grad ell)b*, and

    J* grad b*=bR* grad m*.

Substitution in (3) therefore proves the precise coefficient expansion

    C_(F_e)=c0 e^2 ell^2 bR* grad m*+O(e^3).          (6)

Every remainder here is a genuine local Taylor remainder on a fixed
smaller real/analytic collar of the SAME actual field; no numerical
constant or outside-old exact state is claimed.

The actual m* is nonconstant. Here is the complete physical reason,
independent of any old verdict. If it were constant, b*=bR*(1+zeta*m*)
would have one constant complex phase on the whole real B*. The whole
exterior Green representation for the actual sound-soft total field
then expresses the regular incident coefficients as

    G_l0=i integral_(boundary B*) H_l(|y|)Y_l0(yhat)b_phys(y)dS.

The actual incident has G_l0=4pi i^l[t0 c_l+(1-t0)eta_l0],
c_l=sqrt((2l+1)/(4pi)), where eta is the finite-L2 Herglotz density
of the degree-zero/three regular auxiliary source (translation adds
only its bounded phase). Rotate by the putative constant normal phase.
The imaginary part of the Green expression is bounded, after division
by c_l, by sqrt(area B*)||b_phys||_2 sup_(r<=R)|j_l(r)|, which tends
to zero factorially. In each adjacent even/odd pair the plane part of
the incident imaginary coefficient has absolute value at least
4pi t0/sqrt(2), while the auxiliary error is at most
4pi(1-t0)||eta||_2/c_l, tending to zero. This is a contradiction.
The representation uses only the actual exterior and the incident's
entire regular expansion; it requires no shell eigenvalue simplicity.

Consequently there is an interior point q with grad m*(q)!=0. On
the corresponding pulled-back point, (6) gives the actual inequality

    |C_(F_e)(q)| >= |c0| ell(q)^2 |bR*(q)|
                              |grad m*(q)| e^2/2 >0        (7)

for all sufficiently small nonzero real e. This is a nonautomatic
source-specific coefficient bound, with all factors actual. It is a
mechanism obstruction, not a quantified useful continuation radius.

## 4. What is obstructed, and what is not

At these true trial states the moving-projection derivative contains a
nonzero FIRST-ORDER differential operator in the independent outer
normal variable. In axial coordinates its principal part is

    A_e(mu)(1-mu^2) partial_mu H,

where A_e is analytic and not identically zero; the metric factor is
actual and nonzero away from the poles. This is not a bounded order-zero
multiplier, and it is not a one-polynomial-order smoothing remainder
on the same A_H^p normal input/output scale. Section 5 gives the direct
coefficient test. Adding finitely many source, low, center or gauge
rows cannot change that principal derivative order.

Therefore the blanket extension

    D(J_b F) = the old zero-state order-zero operator with new
               coefficients + an H0-to-H1 remainder

is false on all of U for this moving-projection map. Its failure is
not evidence that J_b applied as a FROZEN row operation to the physical
linearized equations fails: that is a different operation and is
exactly how the old C095 projected correction works. Nor does (7)
exclude eliminating the other real residual first on a submanifold
RF=0, using fixed anchor output coordinates, or using a derivative-
paying scale. Each alternative needs its own equivalent recovery and
actual flux beta/domain bounds. This result deliberately does not
claim an obstruction to every possible mathfrak F in the task.

## 5. Same-width coefficient test (all degrees, no scan)

Let T=(1-mu^2)partial_mu. In normalized Legendre coefficients,

    T Y_n = n(n+1)/sqrt((2n-1)(2n+1)) Y_(n-1)
          -n(n+1)/sqrt((2n+1)(2n+3)) Y_(n+1).        (8)

Hence after W_H conjugation, T/n has limiting lower/upper coefficients
exp(-H)/2 and -exp(H)/2. For an analytic nonzero A, multiplication by
A has limiting diagonals equal to the Laurent coefficients of
A((z+z^-1)/2); this follows by the exact Jacobi recurrence for
polynomials and norm-convergent analytic polynomial approximation.
After the exponential weights, the limiting symbol of W_H M_A T
W_H^-1/n is

    A(mu_H(z)) [exp(-H)z^-1-exp(H)z]/2.             (9)

It is not the zero Laurent function. At least one fixed diagonal
therefore has a nonzero limiting coefficient. Applied to the real
unit vectors exp(-H n)(n+1)^(-p)Y_n, the corresponding weighted output
coordinate of M_A T has magnitude >=c n for all sufficiently large n.
A bounded zero-order addition contributes at most a uniform constant.
This proves the unboundedness asserted in section 4 directly. It also
excludes an H0-to-H1 remainder. The sequence can be scaled separately
to enter any actual geometry neighborhood without changing the norm
ratio; every test direction is analytic. Laurent reconstruction may
cost width/derivatives; this countertest makes no false no-loss
identification with the strong twelve-derivative meridian norm.

## Dependencies, reproduction and first open arrow

Read in full: mandatory C112 A001--004, B001--004, C001--005;
the exact C111 statement/proof/collar and center repair007. The
nonconstant-phase argument is reconstructed from C108 H003, with
its actual source and all-mode Green identity. C095
an:projected-correction/an:conformal-correction/an:complex-Q were
read at their full proof scopes: they already distinguish frozen
projection correction from differentiating the moving projection.

Reproduce (1)--(9) by normal differentiation of the actual field,
quotient differentiation, the exact dilation (4), shell Helmholtz,
and the Legendre recurrence. No executable numerical claim, external
retrieval, service request or independent acceptance is involved.

First open arrow: build and quantitatively bound an equivalent complete
off-zero joint derivative on U in fixed/frozen output coordinates (or
a paid scale), including source u/t, all finite feedback and flux beta.
No new exact state, enlarged region, or disappearance of (1-t)q is proved.
