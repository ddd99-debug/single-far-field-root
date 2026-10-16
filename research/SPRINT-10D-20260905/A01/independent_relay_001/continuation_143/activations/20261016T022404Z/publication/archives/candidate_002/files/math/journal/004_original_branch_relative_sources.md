# Original-branch investigation after packet 001

Author research, CHECKPOINT. This journal is not a new uniqueness claim.
Packet 001 and journals 001-003 remain unchanged.

## Exact relative-source calculation

Assume an actual equal-data pair K,D at the original kappa,delta. For X=K,D
let u_X^0 denote its total field in its own exterior, extended by zero in
the material. Smooth zero Dirichlet data imply u_X^0 belongs locally to H1.
With normals pointing from material into fluid, distributional integration
by parts gives

    (Delta+kappa^2)u_X^0=gamma_X delta_(partial X).

Thus w=u_K^0-u_D^0 has compact support, because Rellich identifies the fields
outside a large ball. Its actual directed source is

    mu=gamma_K delta_(partial K)-gamma_D delta_(partial D),
    (Delta+kappa^2)w=mu,  w=-S_+mu.

The last identity follows on each real complement component from the actual
piecewise source formulas, or distributionally by outgoing uniqueness.
The far-field transform of mu vanishes. Consequently

    <mu,exp(-i kappa theta.v)>=0  (theta in S2),
    H_mu(y)=<mu,J_kappa((y-v).(y-v))>=0  (every complex y).

The second equality follows directly from the sphere representation of J,
not from an unproved continuation of w. In particular the entire return
observable cannot distinguish this actual relative nonradiating source.
Its vanishing is necessary for any equal pair. It does not force mu=0.

An infinity germ of w is zero. Continuing that zero germ stays zero. The
nonzero values the fixed real integral may have in bounded complement
components are piecewise physical values, not continuation of that zero
germ. The normal jumps across original walls are precisely what the
distributional equation retains. This is the same obstruction to treating
an interior real-source evaluation as an exterior continuation.

## A legitimate bounded-fluid eigenfunction reduction

Let G_inf be the unbounded component of G_K intersect G_D. For X=K or D,
consider a connected component H of G_X minus closure(G_inf). It is bounded.
At every boundary point still in G_X, continuity from G_inf and the zero
trace on the OTHER obstacle show u_X=0. At a boundary point on partial X,
the actual boundary condition gives the same conclusion. Thus u_X=0 on the
entire boundary of H, including boundaries of hidden fluid.

There is no reason for H to be a smooth set or to equal a simple material
difference. Nevertheless u_X|H is in H1_0(H). To see this, u_X and its
gradient are bounded on the relevant bounded part of closure(G_X). Its
zero extension across the smooth wall of X is locally Lipschitz. Truncate
u_X by the radial map T_eps(w)=w max(1-eps/|w|,0), and set the result to
zero outside H. Its nonzero support is compactly contained in H, because
u_X vanishes continuously on the entire boundary. The Lipschitz bound
makes this truncation an H1 function. As eps decreases to zero it converges
in H1 to the zero extension of u_X|H; the gradient of a Sobolev function
vanishes almost everywhere on its zero level set. Approximation on compact
subsets proves membership in H1_0(H). The equation then gives a Dirichlet
eigenfunction at kappa^2 without assuming smoothness of H.

Its real and imaginary parts are linearly independent over R on H. Otherwise
some constant phase makes u_X real on H, and real analyticity propagates
u_X=alpha u_X^sharp, |alpha|=1, throughout connected G_X. On real infinity,
this would give

    exp(i kappa delta.y)-alpha exp(-i kappa delta.y)=O(1/|y|).

Taking y=t delta along sequences with different exp(2i kappa t) contradicts
that identity. Thus an actual nonempty H requires an eigenspace of real
dimension at least two. If K differs from D, at least one such H exists:
an open material difference lies outside one material and outside
closure(G_inf).

This is an exact original-fluid reduction, not a general uniqueness proof.
In particular H may include a large hidden pocket. Neither connected CB
boundary nor convexity of K bounds H by K or permits replacing H by K\D.
Interior spectral simplicity, or a size estimate for H, has not been proved
for the admissible class. No generic thin-slab corollary is promoted here.

## Failed closing arrows and next actual input

The entire E does not eliminate these cells: its boundary data automatically
satisfy the eigenfunction compatibility identity, since E is entire and
solves the same Helmholtz equation. Rewriting that identity as a Fredholm
solvability condition therefore adds no exclusion. Likewise H_mu=0 does
not prove the relative source cycle is absent.

The coordinator's primary-source screen 002 was read after packet 001 froze.
No theorem was imported. Its weak-kernel determinant and common-cycle-bound
gaps remain. No download or denied native retrieval was retried.

The subsequent central-competitor proposal supplies a different, concrete
input: an actual competitor source cycle separated from the escape path's
kernel divisor on full transverse balls. Its verification and a necessary
first-contact law are developed in journal 005 and the separate packet 002.
