# Independent hostile review of C003-ATOMIC

RH_MODE=RETHLAS_ONLY. Reviewer did not author statement.md or blueprint.md.
No candidate edits, verifier calls, subagents or outside-workspace reads
were performed. Only this review file was written in the candidate
directory; the mandatory native memory record is append-only.

## Frozen inputs

Read the complete statement.md and blueprint.md, and reread the original
fixed-plane target in data/relay001/original.md. Reviewed candidate hashes:

    bfeffe38035f4e421f7e0a7a2850dfb3ec0201547a8ec749084cd342f411b58a  statement.md
    21106715042080e8f959983a7bf5c2a148a4b86a11de1649a610643653107847  blueprint.md

The independent reconstruction found no unsupported mathematical
implication in the scoped construction. The result does give actual
admissible sound-soft obstacles and a non-L2 common incident density.
It uses a finite standing-wave sum and does not establish original
single-plane-wave far-field equality. Native verification and final
adjudication are separate parent-controlled steps.

## 1. Rational cosine approximation

The normalized spherical integral is correct: after aligning y with an
axis, integral cos(nu dot y)dmu=(1/2)integral_-1^1 cos(|y|t)dt
=sin(|y|)/|y|, with its continuous value at zero. Differentiation under
the compact-sphere integral gives the displayed gradient identity.

The rational stereographic parametrization has exactly unit norm and
rational coordinates for rational parameters; continuity and the
omitted-pole limit give density on the full sphere. Thus a finite open
delta-net with rational centers exists. The first-center assignment
produces measurable cells. Discarding zero-measure cells changes no
integral and leaves positive cell masses summing to one.

The independent error calculation gives, for |y|<=4,

    |cos(nu dot y)-cos(nu_m dot y)| <= 4 delta,
    |nu sin(nu dot y)-nu_m sin(nu_m dot y)| <= 5 delta.

The second estimate is a Euclidean vector norm, not three unrelated
coordinate bounds; its use to control the radial derivative is valid.
For delta=1/2000 these errors are at most 2/1000 and 5/2000.
Positive rational weights in the probability simplex can approximate
the finite positive cell masses with total l1 error below 1/1000.
The resulting value and gradient errors are below or at the displayed
3/1000 and 7/2000, respectively, both strictly below 1/100.

The rational-weight normalization does not alter unit lengths of the
frequencies. Every summand still solves (Delta+1)C=0, and C(0)=1.
The proof fixes a finite sum after these choices; it does not use the
spherical integral itself as the final incidence. The lack of a
numerically enumerated net is no gap in this existential theorem:
compactness and density prove that at least one finite exact choice
satisfies all specified strict inequalities.

## 2. Exact nodal sphere and topology

All interval constants check with the correct inequality directions.
At r_-=5*pi/6 and r_+=7*pi/6,

    j(r_-)=3/(5*pi)>21/110>1/100,
    j(r_+)=-3/(7*pi)<-3/22<-1/100.

On this interval cos r<=-sqrt(3)/2<-4/5 and |sin r|<=1/2. Since
r>=5*pi/6>5/2, the numerator r cos r-sin r is strictly below -3/2.
Also r^2<(11/3)^2=121/9. Dividing a negative numerator by this
positive upper bound gives the claimed upper bound
j'(r)<-27/242. The interval lies inside the approximation ball.
Hence C has opposite strict endpoint signs and strictly negative
radial derivative throughout the shell, for every direction.

The intermediate value theorem gives exactly one root in this shell
on each ray. Its nonzero radial derivative satisfies every hypothesis
of the real-analytic implicit function theorem in sphere charts.
Uniqueness on overlapping charts makes these local graphs one global
analytic R. There is no unsupported passage from approximate values
to approximate boundary cancellation: the boundary is defined using
the exact root of the fixed finite field.

The radial graph is an analytic embedded sphere. Its differential has
tangential component R times the tangent vector, proving immersion;
radial projection gives its inverse. The strict radial subgraph is
an open nonempty bounded obstacle, contains B_(r_-), and has only this
one-sided smooth boundary. A point in its full exterior can move
radially outward without crossing the boundary, then along an outer
sphere; hence the full exterior is connected. Additional interior
zeros of C do not invalidate any obstacle or scattering condition.
The proof needs no claim that D_* is a nodal domain.

## 3. Exact periodic translation and physical realization

A common positive integer denominator L exists for the finite rational
coordinate list. For t=(4*pi*L/k)e_1, every phase increment is
4*pi*L*(nu_m)_1, an integer multiple of 2*pi. Thus P(x+t)=P(x)
exactly. The factor 4*pi is sufficient to place the containing balls
disjointly: their center separation is 4*pi*L/k, while twice their
radius is 7*pi/(3*k). L>=1 gives a strict separation.

Scaling D_* by k^-1 creates the field P(x)=C(kx) at the prescribed
unchanged k. Translation creates a second bounded nonempty analytic
obstacle with connected exterior. Both boundaries satisfy P=0
identically. The physical scattered field u^s=0 then satisfies the
Helmholtz equation, the entire sound-soft boundary condition, and
the Sommerfeld condition in each full exterior. Exterior Dirichlet
uniqueness identifies it as the actual scattered solution. No
exclusion of interior Dirichlet eigenfrequencies is needed; exterior
uniqueness is the relevant statement.

This construction supplies a complete boundary realization for its
chosen incidence. It is therefore stronger than an abstract angular
operator model. The realization remains tied to that incidence.

## 4. Exact distributional-kernel consequence

T=(1/2)sum q_m(delta_(nu_m)+delta_(-nu_m)) is a positive finite
measure of mass one. After combining repeated directions, at least
one atom has positive mass. Surface measure has no atoms, so T cannot
be represented by an L2 density. This conclusion is independent of
whether normalized dmu or unnormalized dS is used to identify L2
densities.

Finite linearity of the physical scattering problem gives H[T]=P
and F_(D_1)T=F_(D_2)T=0. Thus T belongs to the distributional kernel
of F_(D_1)-F_(D_2), while T is not in L2. In particular, the universal
claim

    for every pair of admissible physical obstacles,
    ker_(D')(F_(D_1)-F_(D_2)) is contained in L2

is false. No assertion concerning the size of the L2 kernel follows;
the construction neither proves nor requires it to be trivial.

The word 'generic' needs care. The counterexample refutes a general
universal regularity claim. It does not prove that non-L2 common inputs
occur for an open dense set or a Baire-generic set of obstacle pairs.
It also does not refute a conditional regularity theorem assuming
additional original single-plane equal-data hypotheses, since those
extra hypotheses are not established here.

## 5. Exact original-target boundary

The original admissibility conditions on the obstacles are met:
bounded open sets, C-infinity boundaries, and connected full exteriors.
Analyticity and star-shapedness are additional properties of this
particular construction, not restrictions imposed on the original
theorem. The original fixed k is also respected after explicit scaling.

The incident condition is not met. P is real-valued everywhere and
P(0)=1, whereas exp(i*k*x dot d)=i at x=pi*d/(2*k), for every unit d.
Thus P cannot be the prescribed coefficient-one plane wave. Equivalently
T contains antipodal atoms and is not a single delta_d. A vanishing
positive weighted sum of complex far-field columns does not imply
equality of any individual columns. In particular this construction
does not establish (F_(D_1)-F_(D_2))delta_d=0 for the prescribed d.

The candidate expressly preserves this distinction. No hypothesis
substitution or promotion to original alternative B was found.

## Grounding and reproducibility

The review uses the complete local proof and independently reconstructs
its elementary inequalities and PDE/topological implications. A native
theorem search for the finite rational cosine/nodal-obstacle mechanism
returned arXiv1905.07761 Theorem1 (hyperbolic pseudo-Laplacian quantum
ergodicity) and arXiv2207.10587 Lemma7.3 (hyperboloid Fourier restriction).
Neither applies and neither was imported. No new external source was
needed, and retrieval failure was not used as evidence for or against
the claim. No numerical or executable claim is made.

To reproduce the review, recheck the displayed finite-quadrature bounds,
the shell derivative inequality, the exact common-denominator period,
and the explicit zero scattered solution against the frozen hashes
above. These checks do not depend on approximate far-field equality.

## First remaining implication

No unsupported internal line was found in the scoped theorem. The
first unresolved original arrow is equality of the two full complex
far-field columns for the same prescribed single input delta_d implies
equality of the original admissible obstacles. The finite atomic
countertest neither proves that arrow nor constructs its counterexample.

Terminal verdict: CHECKPOINT
