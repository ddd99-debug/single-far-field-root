# Root 19:21 heartbeat: the full two-wall forward constraint and phase-averaged positive parts

Recorded 2026-10-11T19:32:03.534134+00:00. AUTHOR DERIVATION, UNVERIFIED.
Advice for the original main and its existing N23 assignment. No new actor,
submission, physical source, incident direction, geometry or frequency.
This is a conditional consumer of N23's complete measure construction;
that construction has not passed native acceptance. No novelty relative
to the full historical corpus is asserted. General N/X/CB/SC remain OPEN.

## 1. Fixed physical pair and forward equality

Use accepted ccec61f8b1a236b2 and the signs checked in accepted
d3f5f9ce49d040a2, as restated in N23:
U=p-L_-q=L_+r-L_-q on the full shell Omega, p=exp(ik d.x).
Both original traces of U vanish; q=partial_nu- U, r=partial_nu+ U.
The original scattered fields are -L_-q and -L_+r outside their walls.
Their identical complete FF4 far fields imply, at the SAME original d,

    integral_Gamma- q/p = integral_Gamma+ r/p.                 (1)

All integrals are over complete walls. This is a necessary source
identity from the fixed pair, not a density-realization assertion.
Write Q=q/p and R=r/p; on real space |p|=1.

For N23's phase-zero test f=-Re(U/p), its proposed full measure has
wall mass integral(-Re Q)_+ + integral(Re R)_+. By t_+=(|t|+t)/2
and the real part of (1), this becomes exactly

    mu_0(walls)
      = ( ||Re Q||_L1(Gamma-) + ||Re R||_L1(Gamma+) )/2.       (2)

Together with N23's interior regular-level formula this sharpens its
mass identity to

    -2k integral_{f>0} D b
      = integral_{Z_reg(f)} |grad f|
        + ( ||Re Q||_1 + ||Re R||_1 )/2,                     (3)

where b=-Im(U/p) and D=d.grad. No q or r term has been discarded.
It still gives the SAME nonpositive source drift; it supplies no
independent opposite inequality. In particular it does not by itself
prove mu_0 has positive mass, since both projected wall traces might
vanish. Their complex traces, rather than their real projections, are
known to be nontrivial.

## 2. Test-phase rotation, not a new physical incident

For each real phi use the fixed field w=U/p to define real mathematical
tests

    f_phi=-Re(exp(-i phi) w),   b_phi=-Im(exp(-i phi) w),
    E_phi={f_phi>0},           T_phi=(f_phi)_+.

The physical U,p,q,r are unchanged. These are test projections only.
Both f_phi,b_phi vanish on both walls and obey

    Delta f_phi=2k D b_phi,    Delta b_phi=-2k D f_phi.

Consequently every step of the proposed N23 convex regularization
applies, with the same complete-domain regularity assumptions:

    Delta T_phi=2k 1_Ephi D b_phi + mu_phi,   mu_phi>=0.        (4)

Its total mass is bounded uniformly in phi by
2k integral_Omega |D w|. Its complete wall restriction is

    (-Re(exp(-i phi)Q))_+ dS_Gamma-
       +(Re(exp(-i phi)R))_+ dS_Gamma+.

Multiplying (1) by exp(-i phi), taking real parts and using t_+
gives for EVERY phi

    mu_phi(walls)
     = (||Re(exp(-i phi)Q)||_1
                   +||Re(exp(-i phi)R)||_1)/2.              (5)

Thus retaining both wall signs has a useful exact consequence; treating
the outer trace as an arbitrary source or deleting the inner wall
would lose the equality.

## 3. Phase average with all nodal contributions retained

Let a bar denote (2pi)^-1 integral_0^{2pi} dphi. Positive uniformly finite
measures in (4) have a finite positive average mu_bar: the regularized
integrands are measurable, and their distributional limits against
smooth tests are measurable by (4). Uniform mass and density extend
this definition to continuous tests.

Pointwise scalar integration gives

    average(T_phi)=|w|/pi=|U|/pi,
    average(mu_phi(walls))=(||q||_1+||r||_1)/pi.              (6)

For w!=0, choose a LOCAL phase w=rho exp(i psi). No global phase or
topological simplification is assumed. With theta=psi-phi,
E_phi means cos theta<0 and
D b_phi=-D rho sin theta-rho D psi cos theta. Integrating over that
half-circle gives

    average(1_Ephi D b_phi)
       = rho D psi/pi
       = Im(conj(w) D w)/(pi |w|).                         (7)

At w=0 the indicator is zero for every phi; define (7)'s right side
as zero there. Its modulus is bounded by |D w|, so dominated
convergence/Fubini are valid without a nodal-set measure hypothesis.
Averaging (4) therefore gives the GLOBAL distribution identity

    Delta(1_Omega |U|)
       = 2k 1_Omega Im(conj(w) D w)/|w| + pi mu_bar.        (8)

Inside Omega away from U=0 the smooth demodulated equation yields

    Delta rho=2k rho D psi+rho |grad psi|^2.

Comparing with (8) on that open set proves that pi mu_bar has density
rho |grad psi|^2 there. This density is globally integrable because
mu_bar is finite. Its remaining interior restriction is a nonnegative
measure nu_0 supported on {U=0} intersect Omega. The complete wall
restriction in (6), including wall-critical points, gives

    pi mu_bar
      = 1_{Omega minus {U=0}} rho |grad psi|^2 dx
          +nu_0 + |q| dS_Gamma- + |r| dS_Gamma+.            (9)

We neither set nu_0 to zero nor identify it with a regular nodal
surface; multiple/degenerate nodal strata and R empty remain allowed.
No mass outside the closed shell is possible in (4).

Taking a test identically one near the closed shell in (8), and then
using grad arg U=grad psi+k d LOCALLY away from its zeros, gives

    k^2 integral_Omega |U|
       = integral_{Omega minus {U=0}} |U| |grad arg U|^2
            +nu_0(Omega)+||q||_1+||r||_1.                 (10)

All terms are well defined: rho|grad psi|^2 is integrable by (9);
rho D psi is bounded by |D w|; rho is bounded on the finite shell.
Completing the square is therefore legal. Formula (10) does not
require a global argument of U and preserves the actual phase periods.

In particular, conditional on (4),

    ||q||_1+||r||_1 <= k^2 integral_Omega |U|.              (11)

The sources cannot both vanish for the physical pair: the zero
Dirichlet and zero conormal data would extend U by zero across a
physical wall as a Helmholtz solution, and constant-coefficient
unique continuation would make it zero in the connected exterior,
incompatible with its nonzero unit incident plane and outgoing
scattered field. Equivalently use ccec's actual nontrivial source.
Thus the wall contribution to the phase average is strictly positive.
This establishes positivity for some test phase, NOT automatically
for N23's original phase-zero mu.

## 4. Exact remaining physical gap

Equations (3) and (10) are necessary full-wall identities. They are
compatible with nonzero Dirichlet Helmholtz shell fields and are not
a contradiction or a uniqueness theorem. The derivation of (10)
itself uses no outgoing source estimate beyond the original field
equation and physical wall traces. Accordingly it cannot be sold
as a new coercive outgoing-source theorem.

A useful continuation would need a bound for these SAME actual
q,r,U reversing (11) strictly, or an independently incompatible
estimate for the signed drift in (3)/(8), with fixed unit incidence,
full shell modes, both walls and any nonregular nodal contribution
preserved. A size/spectral-gap assumption, a freely chosen density,
or treating a mixed radiation pairing as a norm would not pay it.

This note gives the original main a concrete check of the source
constraint and an additional exact diagnostic for N23. It does not
authorize another worker or an additional fact_submit; the X21 whole
angular submission retains the original main's sole review slot.
