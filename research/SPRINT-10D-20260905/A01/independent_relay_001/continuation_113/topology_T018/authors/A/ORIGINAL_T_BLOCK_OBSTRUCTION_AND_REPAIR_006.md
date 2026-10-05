# Exact original-t obstruction to one anchor test, and its lawful repair

AUTHOR_RESEARCH. Same U002, original t, actual S*=S(t0). This is a
definite inequality for the COMPLETE joint block, not a scattering
counterexample, a finite-mode model, or rejection of valid old tools.

## 1. Exact lower bound independent of the difficult upper block

Suppose J(S) is the bounded full joint frozen correction operator
in fixed identified coordinates and J*=J(S*) is a lawful isomorphism,
with the required original-t lower rows

    J(S)=[[A(S),B(S)],[Pi_c/t,0]].

Let P_c extract the TWO actual control coordinates from its full
domain and L_c extract the two lower output coordinates. Then

    L_c J(S)=P_c/t,
    P_c J*^-1=t0 L_c.                               (50)

The second identity follows by multiplying L_c J*=P_c/t0 by
J*^-1. It retains all upper high/low/source/gauge interactions; no
assumption about them is involved. Therefore the exact relative
anchor defect D(S)=J*^-1[J(S)-J*] obeys

    P_c D(S)=(t0/t-1)P_c.                           (51)

In the natural product norm with unit control inclusions,

    ||D(S)|| >= |t0/t-1|.                           (52)

More generally any nonzero continuous control functional l P_c is
an eigenvector of the transpose defect with eigenvalue t0/t-1;
the operator norm in any fixed Banach norm is at least its modulus.
Thus this is not an artifact of selecting one Euclidean weight.

The shared U002 includes the TRUE candidate state

    Phi=Phi*, Q=Q*, u=u*, chi=chi*, c=0, t=t0/2.

Every geometric/source condition is unchanged; its incident is the
prescribed actual affine source at this new t and its complete
A-forward response exists. No exact zero state is assumed there.
At that point (52) gives

    ||J*^-1[J(S)-J*]|| >=1.                         (53)

Consequently the literal uniform strict-Neumann condition
sup_(S in U002)||J*^-1[J(S)-J*]||<1 CANNOT hold, regardless of
how small the geometry/u/chi/c radii become. If J at that point
were not bounded in the proposed spaces, the test would already
be undefined; either way it cannot be certified as written.

This refutes only that sufficient-test formulation on the WHOLE
specified time interval. It does not show singularity of J(S),
nonexistence of a state, or failure of an anchored method after
an appropriate equivalent row identification. It uses the actual
two original-t rows, not an abstract replacement physical system.

## 2. Lawful repair preserving the original normalization

Keep the nonlinear physical object Z=(mathfrak F,c/t). For each
fixed positive t use the bounded output isomorphism

    R_t=diag(I_upper,(t/t0) I_R2).

Apply R_t to BOTH its residual and its physical joint correction
equation. Then

    R_t J(S)=[[A(S),B(S)],[P_c/t0,0]],
    R_t Z=(mathfrak F,c/t0).                         (54)

The zero set and allowed controls are unchanged, and c/t remains
the original normalization before this explicitly recorded row
preconditioning. This is not c/(t-t0), resetting t, or assuming
a new exact base. At t=t0 the row map is the identity. The forced
defect (51) disappears for this row-identified family; all actual
upper-block, finite-feedback and nonlinear costs remain to be paid.
The rescaling depends only on the externally fixed t, so it adds
no derivative in the (x,c,lambda) joint solve. If differentiating
in t later, differentiate R_t as well.

## 3. Preferable finite completion for the right-normalized tail route

Order finite inputs as (dc,d_lambda) and finite outputs as (two
physical low rows, two zero-control rows). Given a PAID high
principal T_(Lambda_S), choose the finite reference completion

    P_fin(t)=[[0,-I_R2],[I_R2/t,0]],
    P_fin(t)^-1=[[0,t I_R2],[-I_R2,0]].              (55)

Its norm and inverse norm are exactly max(1,1/t) and max(1,t)
in the Euclidean direct sum. With
P(S)=diag(T_(Lambda_S),P_fin(t)), K=J-P, the two bottom rows of
K vanish IDENTICALLY, rather than leaving a large artificial
dc/t-I remainder. Every actual low/source/parameter/control entry
stays in the upper finite part of K and in the high finite columns.

Right normalization E=K P^-1 then has zero bottom rows, but its
upper finite columns include the actual factors t from (55).
All four finite coordinates still belong to Pi_N. In particular
Pi_N E Q_N remains and cannot be omitted; no input-tail smoothing
or quadratic return rate is inferred. The actual finite head
I_head+Pi_N E i_N still contains both physical compatibility
conditions and the full joint feedback. Formula (55) is a legal
reference automorphism, not evidence that that head is invertible.

This choice removes the definite coordinate defect at t0/2 before
attempting a physical finite-head or anchor bound. It is only a
normalization repair; it does not supply the unpaid critical
Phi,Q forward/coefficient estimate or a joint finite lower bound.

## 4. A related exact source-range check on the same full U

At the same frozen geometry and lambda*, c=0, but arbitrary original
t, exact actual-field linearity gives

    U_t=(1-t)/(1-t0) U*+(t-t0)/(1-t0) U_A*[p],
    F_t=(t-t0)/(1-t0) f_p*.                         (56)

At t1=(1+t0)/2, F_t1=f_p*/2. The actual f_p* is nonzero: otherwise
the exact chi source column in (40) would vanish at the old zero,
contradicting the nonsingular C111 two-parameter derivative after
the complete augmented solve. Thus the full candidate includes a
nonzero residual of fixed size at t1 even as all five radii shrink.
No geometric perturbation radius by itself turns this U into a
small-residual ball around S*. This is a concrete scale warning,
not a lower bound on the physical correction distance or an
impossibility theorem.

First open arrow AFTER the lawful repair: an actual critical-width
upper-block/source/normal estimate on the FULL U002, strong enough
to pay the complete finite feedback. No numerical cutoff, new
exact state, enlarged protected interval or vanished auxiliary
source is claimed. Reproduction of (50)--(56) is exact block
algebra and the actual affine source identity; no computational
or service claim is involved.
