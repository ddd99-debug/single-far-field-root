# C007 — actual source energy cost and a complete CB stalling test

AUTHOR_RESEARCH / CHECKPOINT. This is the cumulative-cost follow-through
requested for C006, not an exact endpoint or a universal impossibility theorem.

## A. A matching logarithmic LOWER bound in a true illuminated fluid box

Fix the actual detached background D union B_epsilon from C006, with its
entire original-p field u_0. Choose a rectangular cylindrical box Q in its
genuine exterior with |u_0|>=c_0>0. Such boxes exist arbitrarily far away
because u_0=p+O(r^-1), with |p|=1. Choose the connection arc to include a
fixed straight segment I of length ell>0 in Q, and let the finite added
material contain its entire circular delta tube. All other geometry is fixed
before delta is reduced. Let u_delta be the actual connected-material field,
and zero extend both fields through their OWN solids only. Put w=u_delta-u_0.

Then in Q, w=-u_0 on the new tube. Since u_0 is smooth and nonzero on Q,
choose a fixed smooth cutoff eta supported in Q, equal to one on I times a
fixed transverse disk. The H1 function psi=eta w/u_0 is exactly -1 on the
delta tube over I and zero for transverse radius r>=r_0, with r_0 fixed.
For almost every longitudinal s in I and polar angle theta, radial absolute
continuity and weighted Cauchy--Schwarz give

    1 <= log(r_0/delta) int_delta^r0 |partial_r psi|^2 r dr.

Integrating in s and theta yields

    int_Q |grad psi|^2 >= 2pi ell/log(r_0/delta).

Multiplication by eta/u_0 is bounded H1(Q)->H1(Q), with a constant depending
on c_0, the fixed C1 norm of u_0 and the cutoff. Consequently

    ||u_delta-u_0||_H1(Q)
                >= c_Q sqrt(ell/log(r_0/delta)).          (16)

The lower bound concerns ACTUAL physical solutions, not only an abstract
capacity or a trial function. The trace -u_0 on the tube follows from every
new real wall being zero and the original plane being nonzero there. No
field is continued through its own material. When combined with the fixed
geometry upper bound (13), this gives the same logarithmic order in energy
for this explicitly illuminated straight-neck segment.

This is NOT a lower bound on far-field error, nor on the objective change:
the far-field map can suppress near-field energy. It does not prove every
conceivable connected realization has this cost. It proves that replacing
the logarithmic H1 estimate of this actual family by a tube-volume O(delta)
error is false. A nodal-curve shortcut is unavailable in this box because
the true u_0 has no zeros there.

For a prescribed whole H1 error tolerance tau, (16) requires within this
family log(r_0/delta)>=c_Q^2 ell/tau^2. The resulting reach is at most delta
and its circular neck curvature is 1/delta. Unlike the sufficient bound in
C006, this is a necessary thickness cost for the stated fixed illuminated
segment and energy tolerance. It still cannot be transferred to far-field
error alone or to arbitrary alternative geometries.

## B. Strictly improving WHOLE CB fields can still stall

The finite step C006 can be chosen with arbitrarily small epsilon and then
delta. Therefore, after relabelling the actively modified obstacle as D,
fix its comparison obstacle B and a non-diagonal witness. There is a sequence
of actual finite lawful CB materials D_n, each diffeomorphic to D_0 and with
all physical walls imposed, such that

    0 < J_(n+1) < J_n,
    J_n=||F_Dn-F_B||^2,
    lim J_n >= J_0/2 >0.                                (17)

Construction: at stage n recompute the actual residual, its actual Z and a
positive sign point as in D002. Choose that point outside a ball containing
D_n and B, with radius greater than n. Then choose the positive ball radius
and finite connection thickness so that C006's strict decrease holds, while
the COMPLETE output increment is small enough to ensure

    0<J_n-J_(n+1)<J_0/2^(n+2).

This is possible because its nonzero signed change tends to zero with
epsilon. In the same choice impose added volume<2^-n eta and
||F_D(n+1)-F_Dn||_C^m<2^-n eta for each m<=n, using the full estimates and
then choosing delta. Preserve the same witness and choose delta<2^-n on an
exact cylindrical segment. All choices use current physical responses and
all nonlinear bounds; no old adjoint or shell projection is frozen.

The sum of the loss bounds proves (17). The far fields are Cauchy in every
fixed C^m norm and their residual has nonzero L2 limit. The added volumes are
summable. Nevertheless the support becomes unbounded by the chosen centers,
and the boundary reach tends to zero because of the selected necks. Thus
there is no finite smooth bounded CB limiting endpoint in this constructed
sequence. The materials at every FINITE stage remain CB and retain their
original material topology and protected distinctness.

This is an explicit permitted BAD continuation, not a theorem that every
continuation must fail. It refutes the insufficient implication 'strict
descent plus fixed whole-material topology and C-infinity far-field Cauchy
convergence gives an exact pair'. The old C068 stalling and thin-tree tests
are conceptual ancestors; this test uses the current full far-field objective
and an actual connected whole material rather than one disconnected added
component. No historical acceptance is inherited.

## C. The remaining carrying arrow

Neither strict one-step decrease nor the fixed-family energy cost proves
the existence or nonexistence of an exact CB pair. The first open arrow is
to choose enough TARGET-ALIGNED actual corrections with nonsummable gain
while controlling support, reach, full strong regularity and protected
distinctness for the recomputed two physical sources. C006-C007 have not
established such a choice, even at the level of a controlled near-root.

All estimates above are analytic; no symbolic/numerical computation was run.
