# Incoming-spectrum construction attempt and its exact scope

RH_MODE=RETHLAS_ONLY. History visibility: current input; selected complete
references exposed only after the timestamped native preliminary judgment;
public primary literature; fresh work in this lane. Requested mathematical
roles: gpt-6-astra / ultra. Effective backend identity: UNVERIFIED.

This is an author research checkpoint, not a proof of either original
alternative. The main target is reproduced verbatim at the end of blueprint.md.
The controller owns separate fresh verification; no verifier acceptance is
asserted here. Priority is not claimed for the spectral observations.

# Definitions and foundational dependencies

Throughout, k and d are precisely the prescribed positive real number and
unit direction. Write p(x)=exp(ik d·x), U_D=p+s_D, and normalize
s_D(r theta)=exp(ikr)F_D(theta)/r+O(r^-2). The error is uniform in real theta.
An obstacle always has the original smooth one-sided boundary and connected
individual exterior; it and its boundary need not be connected.

The following standard foundations are used with these exact scopes.

* Exterior Rellich uniqueness: an outgoing Helmholtz solution outside a ball
  with zero far field vanishes outside that ball. Unique continuation then
  gives equality on the connected component under consideration, and only
  on that component. A direct proof projects onto orthonormal spherical
  harmonics: radiation selects h_l^(1)(kr); its nonzero leading coefficient
  makes every radial coefficient zero. The full statement and this proof
  were read in David Colton, *Inverse Acoustic and Electromagnetic Scattering
  Theory*, MSRI Publications 47 (2003), Theorem 3.1,
  paper_id=Colton-MSRI47-2003, arXiv id=not applicable. Its connected-exterior
  conclusion is instantiated separately on the unbounded common component.
* A distributional solution of Delta+k^2 on an open set is analytic; on a
  connected open set, vanishing on a nonempty open subset implies vanishing
  everywhere. The assertions apply to real and imaginary components.
* Smooth exterior Dirichlet solutions have continuous zero trace and smooth
  Cauchy data on each original smooth boundary. Zero extension across that
  boundary lies in H1 locally. We use the Sobolev chain rule, approximation
  in H1_0, Plancherel, Bessel's inequality, and the variational min-max
  definition of Dirichlet eigenvalues on bounded open sets. No smooth trace
  theorem on a possibly irregular mismatch boundary is assumed.

The selected local_fiber and data_radius proofs supplied a useful complete
restriction argument; it is restated below. Their verdicts and their proposed
compactness conclusions are not premises. The spatial_boundary package
disclosed that the independently chosen stress approach was duplicate work.
That route was closed rather than promoted or reaudited.

# Lemma 1: a plane-wave total field cannot have constant complex phase locally

## statement

Let G be a connected exterior open set containing the complement of a ball.
Suppose U solves Helmholtz in G and
U(x)=c exp(ik d·x)+O(1/|x|), uniformly at infinity, where c is a nonzero
complex constant. Then Re U and Im U are linearly independent over R on
every nonempty open subset of G.

## proof

A nontrivial real linear relation would say Im(z U)=0 on that subset for
some nonzero complex z. This real Helmholtz solution vanishes throughout G
by unique continuation. But along x=r d it equals
Im(z c exp(ikr))+O(1/r). There is a sequence r tending to infinity along
which the first term equals |zc|, a contradiction. In particular no
constant-phase interior eigenfunction can agree with a physical total field
on an exterior open set. This argument also applies to an incident field
c p plus any fixed finite spherical standing-wave sum, since the latter
is O(1/r). It does not say that that modified incidence is the original one.

# Lemma 2: two independent eigenfunctions on every nonempty filled mismatch

## statement

For an original equal-data pair, let E be the unbounded component of
G_1 intersect G_2 and set C_j=G_j\closure(E). Every nonempty connected
component Q of either C_j is bounded and carries at least two linearly
independent real H1_0(Q) eigenfunctions of -Delta at eigenvalue k^2.
For a distinct pair at least one such Q exists. No regularity of partial Q
is asserted.

## proof

Outside a ball containing both obstacles, the common exterior is connected
and its scattered fields agree by Rellich. Continuation gives U_1=U_2 on E.
The boundary of E is contained in the union of the two original boundaries:
away from that union, a small ball is either within an obstacle or within
one common-exterior component, so cannot cross partial E.

Extend U_j by zero into closure(D_j), obtaining continuous local H1 V_j.
On partial E its value is zero: on its own boundary this is the prescribed
trace; at a point on the other boundary in G_j, take limits from E and
use U_1=U_2. Hence V_j vanishes on partial C_j and on partial Q.
Also Q is bounded since all sufficiently distant points belong to E.

Here is the full restriction justification. For epsilon>0 the set
{x in Q: |V_j(x)|>=epsilon} is compactly contained in Q, by boundedness,
continuity and the zero boundary value. The truncation
(1-epsilon/|V_j|)_+ V_j on Q, extended by zero, can be multiplied by a
smooth cutoff in Q equal to one on that set. It is therefore in H1_0(Q).
Its gradients converge to those of V_j on Q, by the Lipschitz chain rule
and dominated convergence; the gradient of each real component of an H1
function is zero almost everywhere on its zero level set. Thus these
truncations converge in H1 to U_j on Q extended by zero. This establishes
H1_0 membership without a trace theorem for Q.

Both real components satisfy the weak Helmholtz equation on Q. They are
independent there by Lemma 1 applied in the original connected G_j. They
are therefore two independent real Dirichlet eigenfunctions. Finally,
D_other\closure(D_j) is contained in C_j. Distinct smooth one-sided
obstacles, being regular open, have at least one nonempty such difference.
This proves the last assertion. Bounded common-exterior cavities may be
part of Q; Q is not silently replaced by a symmetric difference.

