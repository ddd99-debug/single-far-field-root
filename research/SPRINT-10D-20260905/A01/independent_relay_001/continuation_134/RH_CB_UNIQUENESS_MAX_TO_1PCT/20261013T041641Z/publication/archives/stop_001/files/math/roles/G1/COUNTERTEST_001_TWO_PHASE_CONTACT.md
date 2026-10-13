# G1: a minimal two-phase test of contact-implies-overlap

AUTHOR logical countertest only. This is NOT a physical same-data pair,
not a construction search, and not a counterexample to CB uniqueness.

## Exact tested inference

Test the local step: closure contact of differently colored zero-wall
sectors, with a common field on the exterior quadrant and two independent
real phases on every open wall face, gives open overlap of those sectors
or a noncritical, source-identifying graph edge.

## Exact local test and calculation

Set alpha=k/sqrt(3)>0 and

    u(x,y,z)=sin(alpha x)sin(alpha y)exp(i alpha z).

Direct differentiation gives (Delta+k^2)u=0 because the three squared
frequencies sum to k^2. Take the two LOCAL own-fluid half-spaces x>0 and
y>0. Their common exterior quadrant is x>0,y>0, and assign both local
fields the displayed u. Their zero walls are x=0 and y=0. The two
discrepancy quadrants are x>0,y<0 and x<0,y>0. Their closures meet along
the z-axis and have no open overlap.

On x=0 with normal +e_x the local source is

    q_1=alpha sin(alpha y)exp(i alpha z),
    Im(conj(q_1)grad_wall q_1)=alpha|q_1|^2 e_z.

On y=0 the analogous source is q_2=alpha sin(alpha x)exp(i alpha z),
with the same phase-current formula. On every open wall patch the real
and imaginary parts of q_j are independent: a real linear combination
would contain A cos(alpha z)+B sin(alpha z), which cannot vanish on an
open z interval unless A=B=0. Their currents are nonzero on dense open
wall sets. Nevertheless BOTH sources vanish on the contact line.

Thus the extra actual-source phase-rank condition established in
DERIVATION_001 does not repair the local graph edge inference. It can
coexist with an entirely boundary-nodal critical contact set.

## Scope boundary and failure record

The local domains are unbounded half-spaces, the field is a separated
Helmholtz solution, and no original incident-plus-outgoing condition or
bounded CB materials are claimed. This refutes ONLY the stated local
implication from the listed local assumptions. It neither refutes the
global actual-source theorem nor establishes a realizable global contact
graph, finite component spectrum, or physical nonuniqueness. It makes
no statement about all hidden intersections or handles.

Next input required to advance the global argument: an edge law derived
from the complete original two-wall sources, beyond closure contact and
phase rank, with its hidden and critical-locus hypotheses explicitly paid.

Reproduce by differentiating u and the displayed wall densities. All
quantities are exact; no floats, scans or executable computation are used.
