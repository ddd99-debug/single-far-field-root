# S4/003: check of the intact concentric-shell endpoint screen

AUTHOR reconstruction of the M proposal sent in the current user steer.
This is an elementary/classical screen applied to the actual finite object,
not a new global uniqueness theorem, independent acceptance, or a lower
bound on a residual. Both scope qualifications from the steer are retained.

## Exact hypotheses

The old bounded smooth materials D_1,D_2 lie inside a fixed enclosing ball
K. Their own exteriors are connected. For each j add finitely many balls
B(x_i,b_ji), with the SAME centers x_i for j=1,2. The closed maximal balls
B(x_i,max_j b_ji) are mutually disjoint with positive separation, and are
disjoint with positive separation from K. Every added wall is a complete
intact sphere. There are no connecting roots or other materials in their
collars or in the shells between paired spheres.

The new fields U_j solve the actual sound-soft problem in their own full
exteriors with the same fixed original p=exp(ik d.x); only U_j-p is outgoing.
Suppose their complete complex far fields agree. Fix i with
a=min(b_1i,b_2i)<b=max(b_1i,b_2i), and assume b-a<pi/k.

## 1. Why the complete larger wall is accessible

Outside K, the union of the two added materials is exactly the union of the
finitely many maximal balls. The open set outside K and these maximal balls
is connected to infinity. One explicit path proof begins with a finite path
to infinity outside K and detours each intersection with a ball along its
positively separated exterior collar. There are finitely many obstacles and
disjoint collars, so the detours terminate. Every point on the larger sphere
has an exterior half-collar in this same unbounded open set. This holds for
the entire sphere, not merely an exposed cap.

The difference of the scattered fields has zero far field and is outgoing.
The complete exterior spherical expansion beyond an enclosing sphere then
vanishes, and unique continuation identifies U_1=U_2 on the unbounded common
fluid component. Therefore they agree on the full exterior half-collar of
the larger sphere. The field with the larger ball has zero trace there.
The field with the smaller ball is smooth across the larger sphere, because
that sphere and both of its sufficiently small collars are its own true
fluid. It consequently has zero trace on the ENTIRE larger sphere.

## 2. Why the shell is genuine own fluid

After interchanging the labels if necessary, U_1 is the smaller-ball field.
The full annulus A={a<|x-x_i|<b} is contained in its actual exterior: K lies
outside the maximal ball, all other maximal balls are disjoint, and there
are no connecting roots. U_1 solves (Delta+k^2)U_1=0 on this full annulus.
It has zero trace on r=a by its own sound-soft wall and on r=b by section 1.
Smoothness up to these separated spheres makes U_1 an H^1_0(A) function.
Every evaluation is in the evaluated field's OWN true fluid. In particular,
the smaller-ball field is evaluated in the annulus, which is inside the
opponent's larger ball but outside its own smaller ball. The larger-ball
field is never evaluated there; no extension of that field through its
solid is made.

## 3. Exact radial energy argument for a complex field

Write r=|x-x_i| and w(r,omega)=r U_1(x_i+r omega). Then

    int_A |U_1|^2 dx = int_S2 int_a^b |w|^2 dr dS,
    int_A |grad U_1|^2 dx
      =int_S2 int_a^b (|partial_r w|^2+r^(-2)|grad_S2 w|^2) dr dS.

For the radial term, expand |w'-w/r|^2 and integrate its cross term.
The difference from int|w'|^2 is -[|w|^2/r]_a^b, which vanishes at both
Dirichlet walls. This verifies the identity without losing a curvature term.

The one-dimensional Dirichlet inequality on (a,b) is

    int_a^b |w'|^2 dr >= (pi/(b-a))^2 int_a^b |w|^2 dr.

For completeness, expand a smooth zero-endpoint function in the orthogonal
sine basis sin(n pi(r-a)/(b-a)); differentiating the finite expansions gives
the inequality term by term, and H^1_0 density gives it for w. Apply it to
real and imaginary parts and integrate in omega. The nonnegative angular
term has not been omitted from the actual energy. Consequently

    int_A |grad U_1|^2 >= (pi/(b-a))^2 int_A |U_1|^2.

Testing Helmholtz against conjugate(U_1), with both full Dirichlet traces,
gives int_A |grad U_1|^2=k^2 int_A |U_1|^2. Since b-a<pi/k, the only
possibility is U_1=0 throughout A. Own-exterior connectedness and unique
continuation give U_1=0 throughout its exterior. This contradicts the fixed
unit plane: U_1-p=-p does not satisfy the outgoing radiation condition.

## Scoped conclusion and precise exceptions

For these actual DISCONNECTED finite-ball realizations, equality of full
far fields forces b_1i=b_2i for every i for which the paired gap is less than
pi/k. In the S2/S4 regime k b_ji<=1/4 this gap condition is automatic.
Thus radius/density profiles on the same finite centers cannot produce an
exact equal-data endpoint with any unequal intact paired radius.

This does NOT give any finite-step lower bound, no-descent theorem, or
uniform separation of far fields. It does not say that equal radii force
the old backgrounds to be identical. No global CB or SC conclusion follows.

For CONNECTED arrays, a positive root crossing the putative annulus can
destroy either its complete-fluid premise or its full outer Dirichlet wall.
Sections 2 and 3 then cannot be applied. We do NOT extend this theorem to
independently profiled connected arrays. Nonidentical caps with roots are
not covered merely by this argument. The separately cited old C033 screen
concerns a retained common EXPOSED cap on a lawful whole-CB pair; it has
different hypotheses and is not proved by the shell energy calculation.

## Concrete boundary after the check

No concrete nonspherical whole-wall correction, including actual new-root
response and strong/multiscale cost, has been supplied or constructed in
this role. The exact finite derivative in S4/001 moves complete spherical
walls only. S4/002 realizes its continuum counterpart by those same walls.
Neither calculation grants an independent new root load or a new incident
field. The possible coupling between nonidentical profiled caps and roots
is UNPAID, not excluded by the present screen and not established by a lack
of an exclusion.

The unique first remaining terminal arrow is a concrete real nonspherical
whole-wall/root correction with its own complete source response, all-angle
error control and legal strong geometry budget. No such input is currently
available here; no new device or long extension is launched.

## Dependencies, evidence and reproduction

Inputs: the full T033 task, S2's exact finite geometry/source representation,
and the two user endpoint steers. Proof dependencies: ordinary exterior
outgoing uniqueness and connected-fluid UCP (same fixed-forward foundations
as D2/001 section 6), the explicitly proved radial energy identity, and the
one-dimensional sine-series inequality above. The common-cap M note was
read only to distinguish its old C033 scope; its conclusion is not a premise
of this proof. No C033 source proof or review is claimed read by S4.

Reproduction requires checking geometric separation, the gap b-a<pi/k,
accessibility of the whole larger wall, and then following sections 1-3.
No floating computation, harmonic truncation, or arbitrary mathematical load
substitutes for either actual field. Independent review NOT_RUN; verifier
NOT_SUBMITTED; formalization NOT_FORMALIZED. Terminal role status CHECKPOINT.
