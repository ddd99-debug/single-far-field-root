# C002 nonleading challenge: the supplied local two-phase diagnostic

RH_MODE=RETHLAS_ONLY. C independently reconstructed the argument below from
the supplied coordinator text; C remains a participating author/challenger,
not a final auditor of a complete branch. No unseen A/B/main manuscript was
reviewed. This check is separate from the direct original-source mechanism.

## Object and exact claim tested

Input:
input/inbox/COORDINATOR_001/COORDINATOR_LOCAL_TWO_PHASE_DIAGNOSTIC_001.md.

The target implication is purely local: two real-linearly independent
Helmholtz solutions on one side of a smooth zero wall, sharing a transverse
smooth zero arc, must continue as Helmholtz solutions across the intersection.
The input does not impose the original incident plane, actual q_*, a complete
pair of closed zero walls, or outgoing scattering. Those missing hypotheses
must not be silently added to its tested implication.

## Reconstruction of existence

Fix the same arbitrary positive number k for this mathematical test. Choose
0<R<pi/(2k), let f(0)=0 and f(x)=(R/4)exp(-R^2/x^2) for x nonzero, and put

    D={-R<x<R, f(x)<y<R}.

The even function f is smooth and flat at zero, positive away from zero,
and less than R. D is a connected Lipschitz domain, with a smooth bottom
wall near the origin. Its distant corners do not enter local regularity at
the origin. Smooth odd top traces g_1,g_2 with disjoint positive supports
and their reflected negative supports are nonzero and independent. They
vanish near the top corners, and their extension by zero to the rest of
the boundary has an H^1 lifting: one may use a smooth vertical cutoff
supported close to the top times g_i(x).

For v in H^1_0(D), its zero extension to (-R,R)x(0,R) is H^1_0 there.
Apply the Dirichlet interval inequality on almost every vertical line and
then integrate in x:

    int_D |grad v|^2 >= (pi^2/R^2) int_D |v|^2.

Consequently

    int_D (|grad v|^2-k^2|v|^2)
      >= (1-k^2 R^2/pi^2) int_D |grad v|^2
      > (3/4) int_D |grad v|^2.

After subtracting the chosen lifting, this continuous coercive bilinear
form on H^1_0(D) gives a unique weak solution by Lax–Milgram. Real data
give real solutions. Constant-coefficient interior regularity gives real
analyticity in D; smooth local Dirichlet regularity gives smoothness up to
the bottom wall near zero. Neither result requires global smooth corners.

## Reconstruction of the two phases and the zero arcs

The reflected function -u_i(-x,y) has exactly the same equation and full
boundary trace as u_i. Uniqueness proves oddness. Thus both solutions vanish
on x=0, 0<y<R, and on y=f(x). The first arc has vertical tangent at zero;
the second has horizontal tangent. They are regular transverse arcs.

If alpha u_1+beta u_2 vanishes on any nonempty open subset of D, UCP extends
that equality throughout connected D. Taking the full top trace gives
alpha g_1+beta g_2=0. Disjoint nonzero supports give alpha=beta=0.
Thus the phases are independent even after restriction to any sufficiently
small interior neighborhood near the crossing. V=u_1+i u_2 is a single
complex local solution with those two independent real phases.

This independence is stronger than merely assigning unrelated local
solutions in disjoint patches. It still does not make V an original
coefficient-one scattering field.

## Reconstruction of the noncontinuation proof

Suppose a nonzero u_i extends as a Helmholtz solution to a full neighborhood
of the origin. Interior elliptic analyticity makes that extension F real
analytic, even if the extension was initially only a weak solution. Its
agreement with u_i and continuity give F(x,f(x))=0 for small real x.

Expand the convergent analytic series in y. If F is not the zero germ,
choose the least m whose coefficient a_m(x) is not the zero analytic germ:

    F(x,y)=y^m H(x,y),  h(x)=H(x,0)=a_m(x) not identically zero.

For small nonzero x, f(x)>0, so H(x,f(x))=0. Boundedness of H_y on a
smaller closed neighborhood yields |h(x)|<=C f(x). A nonzero analytic
one-variable germ has h(x)=x^ell(c+O(x)), c nonzero, hence
|h(x)|>=c_0 |x|^ell on a sufficiently small punctured real interval.
The flat positive f is smaller than every such power, a contradiction.
Thus F is the zero germ. UCP and the nonzero top trace rule that out.

Every nonzero linear combination is subject to the same argument.
No reflection theorem for a nonanalytic wall was assumed, and no vanishing
Taylor series of the solution at the boundary was inferred.

## Finding and scope

The construction and the stated local counterexample are correct under
the displayed elementary trace, coercivity, regularity, and UCP foundations.
No substantive repair is needed. In particular the two-phase improvement
over a scalar-only diagnostic is actually proved, not inherited from a label.

Keep it as an exact diagnostic against the quoted purely local inference.
Drop any attempted use of it as a physical CB2D counterexample, proof of
interface realizability, or rejection of a theorem using additional original
source information. Its small nonresonant Dirichlet domain has nonzero
remote traces; it is not a complete resonant comparison cell. No such scale
or nonresonance assumption is transferred to the original problem.

The first unsupported extension would be:

    this local example -> an original fixed-p, full-wall, outgoing
    same-far-field pair.

There is no proof of that extension here. The input itself does not claim
it. This check is not one of the two required fresh full reconstructions
of a mature complete branch. It also does not decide the keep/drop status
of author manuscripts that have not yet been supplied.

Reproduction requires the vertical interval estimate, odd-reflection
uniqueness, independence of the top traces, and the analytic factor argument
above. There is no numerical or executable mathematical claim.
