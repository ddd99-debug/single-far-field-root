# R013 R1_001: immutable first nonauthor report

Review date: 2026-10-20 UTC. RH_MODE=RETHLAS_ONLY.

Activation: CB2D-R013-20261020T074014Z-06ec3192.
Original problem_id: cb2d/CB2D-R001-20261016.
Original interval: 2026-10-20T07:40:14Z to 2026-10-20T13:40:14Z.
Requested native model/reasoning: Astra/ultra. Backend weights: UNKNOWN.

Frozen object: input/review/MAIN002_FROZEN.md, 28659 bytes,
SHA256 7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56.
The size and hash were checked against the actual local bytes.

This report is saved after my first complete reconstruction of sections 2–7,
the supplied boundary-order foundation, and the separate section 9 calculation.
It precedes the longer written reconstruction. No repair or replacement theorem
was needed or proposed during that reconstruction. This file is to remain
unchanged; subsequent qualifications, if any, belong in later files.

## Scoped finding

**correct within stated scope**

For each original fixed k>0 and d in S¹, with exactly
p(x)=exp(ik d·x), the collection of original smooth Jordan materials producing
one specified complete complex far field is finite, possibly empty. When the
fiber is nonempty, the argument obtains an actual inclusion-minimal member
D_min and the bound

\[
 \#\mathcal F(F)\leq 1+2e_{D_{\min}},
\]

where e is the finite number of regular exterior edges of the real part of
that member's actual field, cut off by the common enclosing circle and with
vertex-free loops marked. This is an object-dependent bound.

I found no first invalid implication in the reviewed chain. No extra
geometric, spectral, phase, incident-field, or hidden-fluid equality
assumption was required. In particular, no missing three-dimensional
ancestor is needed for the supplied self-contained boundary-order argument.
This finding is a mathematical review of a partial theorem, not a whole
CB2D proof, a formal verification, a literature novelty finding, or a root
acceptance decision.

## First full-chain reconstruction

1. **Original exterior comparison.** Equal complex far fields give equality
   of the outgoing scattered fields outside a large circle by the outgoing
   Fourier–Hankel expansion/Rellich principle. Interior unique continuation
   propagates this equality precisely through the unbounded component of
   the common fluid. It does not identify other components.

2. **One enclosing radius for the entire actual fiber.** Fix an actual
   member D_0. Choose R with its closed material inside B_R and
   |s_0|<1/2 for |x|>=R. Then |p+s_0|>1/2 there because |p|=1.
   If another closed material reached radius r_*>=R, its point of maximum
   radius would be on its original wall. The outward radial ray from that
   point lies outside both closed materials, is connected to infinity, and
   hence carries the equality of the two fields. The limiting Dirichlet
   trace at the endpoint would make U_0 zero there, a contradiction.
   Thus every closed material is strictly inside the same B_R.

3. **Boundary finite order, independently recalculated.** For a harmonic
   function v on a smooth one-sided graph with zero boundary trace, put
   w=s²-|x-y|² and
   H=integral(v²w), I=integral(|grad v|²w²),
   J=integral(((x-y)·grad v)²w). Integration by parts gives
   sH'=(n+2)H+I/2 and
   sI'=(n+2)I+8J+B, with
   B=integral_boundary(((x-y)·nu)|grad v|²w²).
   The boundary sign is positive in the latter identity.
   If the graph Hessian is bounded by M, an inward center shift
   y=Ar²e_n, A>M+1, makes B nonnegative for the relevant balls.
   Cauchy–Schwarz gives I²<=16HJ, so I/H is increasing for that
   fixed shifted center. Comparison of the weights for the two centers,
   at radii r/4-Ar², r/2+Ar², and r-Ar², gives the dyadic inequality
   F_{j+1}<=(1+CAr_j)F_j for the logarithmic increments of the
   unshifted weighted integral. Its product is bounded since
   sum r_j<infinity. The resulting polynomial lower bound contradicts
   infinite-order flatness. For planar Helmholtz h, the function
   exp(kt)h(x) is harmonic in three dimensions. This proves the needed
   one-sided finite order, with a nonzero harmonic first polynomial
   vanishing on the tangent line. No cross-wall PDE extension is used.

4. **Actual boundary branches, including angular endpoints.** In normal
   coordinates f(s,t)=u(Psi(s,t)), t>=0, first divide exactly:
   f=t g with g=integral_0^1 partial_t f(s,lambda t)d lambda.
   If the first term of f is c Im(s+it)^m, the first term of g is
   that polynomial divided by t. Taylor expansion of this smooth g,
   including its first derivatives, gives
   r^(1-m)g(r cos theta,r sin theta)
   =c sin(m theta)/sin theta+O(r) uniformly in angular C¹.
   The endpoint values are cm and (-1)^(m-1)cm. The m-1 interior
   roots are simple. Each therefore gives exactly one radial branch
   for every small positive radius, and the other angular sectors
   contain none. These branches are regular away from the center.
   This excludes additional thin branches, tiny loops, and accumulation
   of interior critical zeros at the wall. Also,
   partial_t f(s,0)=cm s^(m-1)+O(|s|^m), so real normal zeros are
   isolated and hence finite on the compact wall. Complex normal
   zeros have not been discarded.

5. **Finite compact graph.** Interior analytic nodal points have the
   corresponding finite radial stars. Critical zeros are isolated,
   including relative to the boundary charts just proved. On C_R the
   real field is analytic and is positive at the two points perpendicular
   to d; hence it has finitely many circle zeros. At each circle zero,
   the local analytic star is cut by the circle. On a sufficiently short
   punctured half-branch there is no other circle zero, so it stays on
   one side of the circle. Tangencies do not create extra components.
   Remove small finite-star neighborhoods whose cuts meet each branch
   finitely. The remainder is compact and locally one regular interval
   or half-interval. A finite cover by such connected charts bounds its
   component count. This includes closed components with no critical
   point: mark one point on each such loop. The resulting regular
   exterior edge set is finite. The original wall is not counted as
   an exterior competitor edge.

6. **Common germs, even in hidden common fluid.** At a limit of matching
   same-side wall germs, both smooth walls have the same tangent and
   normal. Write them as y=f_j(s), with fluid above. The small set
   y>max(f_1,f_2), below a fixed top, is connected and contains one of
   the already matching germs. Local unique continuation gives equality
   there. If f_2>f_1 on open intervals accumulating at the limit point,
   the first actual field is zero on those portions of the second wall.
   The smooth divided difference H(s) of the first field across the
   gap is zero on those intervals and therefore has all derivatives
   zero at the limit. Its first possible term is
   partial_y P_m(s,0), which cannot vanish together with P_m(s,0)
   for a nonzero harmonic polynomial. Exchange the two fields for
   the opposite inequality. Thus the walls locally agree at the limit.
   Matching-germ points are open and closed on the connected complete
   wall, giving the same Jordan curve and bounded material. All
   continuation was on actual local overlap domains, not through a
   wall or through an unidentified global hidden component.

7. **Touching weak containment.** Under closed-material containment,
   the larger material's connected exterior is a common fluid domain
   on which the fields agree. At a contact point the two normals and
   tangents agree. Any nearby positive gap produces exactly the
   tangential zero intervals excluded in step 6. Otherwise there is
   a common open wall arc, and the common-germ result makes the entire
   materials equal. Thus distinct weakly contained members are
   strictly separated: the smaller closed material lies inside the
   larger open material.

8. **Whole oriented edge assignment.** A member not weakly contained
   in a fixed reference has an interior point in the reference exterior.
   A path in that connected exterior from infinity to this point has
   a first contact with the rival's closed material. A small connected
   fluid-side neighborhood there belongs to the true unbounded common
   component. It yields a nonempty exposed zero arc of the full
   complex reference field. Choose a regular real nodal edge meeting
   that arc. On this edge, matching-wall points with an accessible
   fluid collar form a nonempty open and closed set: at a limit point,
   the rival's local fluid side meets the previous accessible collars,
   hence is accessible, and its zero trace must follow the unique
   regular real nodal arc. Consequently the rival occupies the WHOLE
   edge with one constant material side. If two rivals occupy that
   same oriented edge, their actual fields both equal the reference
   field in a common small fluid patch. The common-germ result makes
   them the same material, whether or not that patch is globally
   accessible for the pair of rivals. Selecting the first available
   oriented edge injects all noncontained rivals into 2e labels.

9. **Area cost with the full resonance kernel retained.** For strictly
   nested distinct members, the smaller member's actual field on the
   smooth intervening annulus is nonzero, lies in H¹_0, and solves
   (Delta+k²)v=0. Both original wall traces vanish. After L²
   normalization, its zero extension has gradient norm squared k².
   For the unitary planar Fourier transform,
   |v_hat|²<=|A|/(4pi²), total mass is 1, and second moment is k².
   At least half the mass lies in the frequency disk of radius
   sqrt(2)k, yielding |A|>=pi/k². This holds for the actual complex
   field in the entire Dirichlet eigenspace; no simple eigenvalue
   assumption or kernel inverse occurs.

10. **Minimal actual member and finite fiber.** Each step down a strictly
    nested chain spends at least pi/k² of the fixed finite area |D_0|.
    Disjoint annuli therefore allow only finitely many steps. If every
    currently selected member had a smaller one, finitely many choices
    beyond this bound would contradict that area budget. Hence an
    actual minimal member exists, without taking any geometric limit.
    Step 7 excludes different weakly contained members of this minimum.
    Step 8 bounds every other member by its finitely many oriented
    exterior edges, proving the stated bound.

## Separate reconstruction of the conditional source calculation

Assume, only conditionally, that a complete smooth zero loop Sigma for U_0
strictly encloses the original closed material. Restriction of U_0 to
the exterior of Sigma solves the original Dirichlet scattering problem
with the same coefficient-one p, so its outward derivative q_Sigma is
the actual density of that conditional member.

For A=D_Sigma minus closed D_0,

\[
\begin{split}
 W_0-W_\Sigma&=U_0\,1_A,\\
 L(U_0\,1_A)&=q_0\delta_{\Gamma_0}-q_\Sigma\delta_\Sigma,\\
 S_\Sigma q_\Sigma-S_{\Gamma_0}q_0&=U_0\,1_A.
\end{split}
\]

The inner annular outward normal is -nu_0 and the outer one is nu_Sigma;
these give exactly the displayed signs. The annular field is nonzero by
unique continuation in the original exterior. It cannot be removed
from the full source identity.

For every smooth test near the closed annulus, Green's formula gives

\[
 \int_{\Gamma_0}q_0\phi-\int_\Sigma q_\Sigma\phi
       =\int_A U_0L\phi .
\]

The original Hankel normalization gives the scattered cross flux
i/(4pi) times the far-field inner product. Taking the actual scattered
field in the complete boundary identity yields
Im F(d)=||F||²/(8pi)>0. Thus the two moments against bar p both
equal the same nonzero number -F(d). For phi=bar p h the body forcing
is bar p(Delta h-2ik d·grad h); for phi=p h its sign is plus.
Neither the annular field nor these regular source/body terms vanish
by the graph argument. Section 9 correctly records the failure of
this source re-expression to exclude a second enclosing member.

## Scope limits and first open arrow

The entire supplied candidate and the four fixed foundations were read.
This review does not validate the historical author summaries in section 1,
the external literature/priority claims in section 8, other unsupplied
manuscripts, or unrelated results in the radiation foundation. The source
normalization, nonzero far field, and optical identity needed for section 9
were recalculated directly. The historical accessible-wall foundation was
distinguished from, rather than substituted for, the new local-germ lemma.

The one remaining original-target arrow is:

**finite actual fiber and unique completion of each oriented wall germ
imply no second distinct complete original material realization.**

That arrow is unproved here and is not a claim of the partial theorem.
No whole-problem verifier, extra model, memory/search API, Git operation,
Goal operation, or shared-control edit was used.
