# N08 — explicit inference tests and the remaining physical gap

AUTHOR_UNVERIFIED. These are logical checks of proposed proof steps.
They are not constructions of physical matching obstacles, additional
measurements, material continuations, or claims that uniqueness is false.
No mathematical computation was used.

## 1. A pointwise Taylor expansion of a bounded phase function

The proposed rule phi(theta+O(R))=phi(theta)+O(R) is false under
boundedness alone. On the circle take phi to be the indicator of a
semicircle and compare theta with theta+R. On an interval of length R
at either endpoint the difference has absolute value one. Thus its
sup norm does not decrease with R; a source with prefactor 1/R need
not have a pointwise bounded remainder. This test concerns the asserted
functional rule, not an asserted actual canonical phase.

The repaired proof uses exact coordinates z=(Re U,Im U), where the
rough phase is fixed, before comparing kernels. It obtains (2.3) with
an integrable geometric error. In original normal coordinates it claims
only finite-Lp convergence and the O(R) WEAK first-moment error.
The ACTUAL response and gradient expansions are then proved separately.

Status: the naive functional inference is REFUTED; (A3)--(A4) do not
use it. No physical regularity stronger than bounded phi_a was inserted.

## 2. Do the positive gap and full canonical normal equations force b_phi?

Here is a minimal algebraic test of those equations, including constant
mu phase density and a unit-modulus input. It is explicitly NOT a
Helmholtz or scattering example.

Take the product of the circle with R in {1,2,3,4}, with measure
dnu=(1/4)sum_R delta_R dtheta. Let rho=R, U=R exp(i theta), T be all
phase functions, and let the complete toy E be the complex span of
R cos theta and R sin theta. Thus E cap T={0}. Weight mu dnu is
R dnu; its phase pushforward is kappa dtheta, kappa=5/2.

Set z_1=z_4=A and z_2=z_3=B with |A|=|B|=1, A!=B, and use the
unit-modulus input p_toy(R,theta)=z_R exp(i theta). Put m=(A+B)/2.
Conditional expectation is phi=m exp(i theta), and
psi=(z_R-m)exp(i theta). Direct sums give

    E_R(z_R-m)=0,
    E_R[R(z_R-m)]=(5A+5B)/4-(5/2)(A+B)/2=0.

The first relation is P psi=0. The second, together with the zero
circle integral of exp(2i theta), proves orthogonality to BOTH U and
conjugate(U), hence to the entire toy E. Therefore e_a=0 is the unique
canonical minimizer for this algebraic problem. Its gap is
2pi E_R|z_R-m|²>0. Nevertheless

    b_phi=pi m(1,i)^T.

For A=1,B=-1 this is zero and the gap is 2pi. For A=1,B=i it is
nonzero and the gap is pi. Both cases satisfy the actual algebraic
a-versus-mu first-moment identity in (B2), since E_R[Rz_R]=kappa m.

Status: neither zero nor nonzero b_phi follows from these Hilbert-space
normal equations, a positive gap, unit modulus, and the current phase
pushforward ALONE. This does not settle b_phi for an actual plane
exp(ikd·x), an actual Helmholtz zero set, or the original q/r pair.
Those missing physical structures are not attributed to this test.

## 3. Could both original wall sources supply the missing value?

The complete comparison was actually performed, not reduced to one
wall. For b_phi the two versions of (B3) differ by
integral mu u_l(S_+r-S_-q-U)=0. For every curve test h the two versions
of (D1) differ by (U,Q_a k_h)_a=0. Both cancellations use the SAME
original U and the whole E. They leave no second equation setting the
common value to zero or giving it a sign.

Status: this attempt is DEPENDENT. This is a calculation about the
full actual sources, not an algebraic example with prescribed q,r.
It does not rule out a different spatial source estimate.

## 4. A nonzero r log r coefficient does not cause infinite quotient energy

For a local analytic diagnostic take rho=|y| and
w(y)=(c·y)log|y| with nonzero constant c in C². Its curve value is
zero. In polar coordinates w/rho=(c·v(alpha))log R, and

    rho²|grad(w/rho)|²
       =|c·v(alpha)|²+|c·v'(alpha)|²log²R.

This is integrable against R dR dalpha at R=0. It is a function-level
test, not a physical scattering pair or a claim of realizability.
For the actual source the stronger bound is proved in PROOF §7:
after a fixed E vector cancels the curve value, its tube energy is
at most C delta²(1+|log delta|²), even when b_phi!=0.

Status: the proposed energy contradiction from a logarithmic derivative
alone is REFUTED. The real local obstruction is the complete value
distance d_C, not the coefficient c.

## 5. Nonzero projected Green representer versus actual correlation

The projected averaged representer zeta_h=Q_a k_h is well defined.
The actual observable is (Q_a p,zeta_h)_a. A nonzero norm of zeta_h
only asserts that this functional is nonzero on SOME input, not on
the unchanged p. Neither a positive residual norm delta_a nor
Cauchy--Schwarz reverses this implication. The latter yields the
proved same-direction bound d_C²<=C delta_a².

For the actual h_*=Pi_(H_C^perp)v_C the pairing has been evaluated as
d_C². Its incoming/outgoing difference is then the explicit radiation
correlation in (10.1). Declaring that correlation zero would be a new
unproved physical premise. A cross correlation also supplies no upper
bound on the original diagonal radiation norm without another estimate.

Status: nonzero actual correlation is UNPROVED. We do not claim it is
false, or that a physical zero/nonzero example has been constructed.

## 6. Local minimizers versus the global resonance family

The local trace-invisible block is positive and its minimizing
coefficients are bounded; the proof pays the entire finite matrix.
The global comparison in ddd197 has different wall and sheet costs
and allows O(epsilon^(-1/2)) growth in its globally invisible sector.
Nothing in the local argument transfers the local minimizing vector
to that global optimization. A fixed or bounded E addition preserves
the r log r coefficient; no uniform fixed-vector remainder is asserted
for arbitrary unbounded global E families.

The global nonnegative energy does dominate the local minimum. This
is a lower bound. Since log(1/epsilon)=o(1/epsilon), a positive d_C
does not contradict the accepted leading global law.

Status: a global bounded-energy producer is UNPROVED, not refuted.

## 7. No regular arc, no applicability; no general curve trace shortcut

No argument here forces an actual regular rank-two arc to exist in
every hypothetical matching pair. Regular interior sheets, rank-one
or critical interior zeros, and all original wall configurations remain
unexcluded. Also the point Green pole at a regular curve point has
infinite H_a norm; the proof uses a bounded averaged kernel operator.
The H¹ eigenfunction series is never traced termwise on a curve.

Status: the statement is CONDITIONAL on the specified actual arc.
The smooth trace is a special consequence of this actual source's
phase-coordinate form, not a theorem about arbitrary H¹ functions.

## Exact next physical target

Either prove a new original-q/r estimate controlling
(p,Q_a k_(h_*))_a=d_C², or produce a new implication controlling the
whole t_a and its original-plane return. The present coefficient and
all fully computed comparisons leave these values unpaid. General
N/X/CB/SC remain OPEN. No physical counterexample search is recommended.
