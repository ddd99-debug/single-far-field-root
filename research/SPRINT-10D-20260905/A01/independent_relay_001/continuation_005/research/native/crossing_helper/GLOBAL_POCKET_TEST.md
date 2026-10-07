# Global common-exterior pockets: separation and an exact continuation countertest

RH_MODE = RETHLAS_ONLY. History-aware bounded helper, gpt-6-astra / ultra.
Source visibility: the root packet, AGENTS.md, data/relay001/original.md,
data/relay001/continuation_005.md, the staged complete
data/relay001/main.refs/continuation005/global_reduction_full_proof.md,
the explicitly allowed continuation004 flat-sector test, and authorized native
memory. No additional agent, verifier, Git action, installation or runtime
change was used.

This is a scoped mathematical result and an auxiliary countertest. It is not
a solution of the original fixed-incidence inverse obstacle problem.

# Hypotheses and dependency boundary

For the physical assertions, retain every original hypothesis. Fix the original
k>0 and d in S². Let D1,D2 be bounded one-sided C-infinity open obstacles with
connected individual exteriors Gj=R³\\closure(Dj). Let
Uj=exp(ik x·d)+uj^s be their physical sound-soft fields, with outgoing scattered
fields and equal full complex far fields. Write Γj=∂Dj,
C=G1∩G2, E for the unbounded connected component of C, and F=C\\E.
The components of F are called pockets.

The full staged prerequisite proof is the source for these two facts:

1. Rellich plus interior unique continuation gives U1=U2 on E.
2. If q∈Γ1∩Γ2∩∂E and the tangent planes agree, then the exterior normals
   agree and the obstacle germs coincide near q.

The second statement is exactly lem:physical_tangency of the staged proof,
not a general geometric fact. Its non-elementary SUCP dependency and complete
proof are recorded in that staged file. This helper does not independently
reverify that dependency. The rational-angle/closed-curve theorem is used only
to identify the allowed context, not to prove the new separation lemma.

Elementary facts used below are that a connected open subset of Euclidean
space is path connected, compact smooth hypersurfaces have local one-sided
coordinates, and a regular level set of a smooth function is a smooth
hypersurface. Their hypotheses are checked where used.

The auxiliary construction deliberately omits homogeneous Dirichlet data.
It retains all stated geometric assumptions, the fixed k,d, the coefficient-one
incident plane wave, Helmholtz equations, outgoing radiation and equal full
far fields. Its boundary values are explicitly bounded away from zero.

# lemma lem:uniform_pocket_separation

## statement

Under the physical hypotheses above, there is δ>0 such that

    dist(closure(F), closure(E)) >= δ

if F is nonempty. In particular, every bounded common-exterior pocket and its
boundary are separated from E by a uniform positive distance. No exposed
crossing or exposed tangency lies in the closure of a pocket.

## proof

First, ∂E⊂Γ1∪Γ2. Indeed a point outside those two boundaries has a small ball
which is either in C or disjoint from C. In the former case connectedness of
the ball puts it in one component of C, so it cannot contain a boundary point
of E.

Fix q∈∂E. We claim that q has an open neighborhood Wq such that

    Wq∩C ⊂ E.

If q lies on only Γ1, then q cannot lie in D2 because it is approached from E.
As q∉Γ2, it lies in G2. In a sufficiently small one-sided coordinate box,
the entire common exterior is the G1 half-box. It is connected and meets E,
hence lies in E. The argument for only Γ2 is identical.

If q lies on both boundaries and their normals are independent, use two
signed defining functions and a third coordinate as a local coordinate
system. In a sufficiently small coordinate box, C is the simultaneous
positive quadrant times an interval. This wedge is connected, meets E, and
therefore lies in E.

If the tangent planes agree, the exposed physical tangency theorem makes
the two obstacle germs and exterior sides identical. The common exterior is
again one connected half-box and lies in E.

This proves the claim in all cases. The boundary ∂E is compact: it is closed
and contained in the boundaries of bounded obstacles. A finite union W of
the neighborhoods Wq covers ∂E and satisfies W∩F=∅. Since ∂E is compact and
W is open, there is δ>0 such that its δ-neighborhood is contained in W
(decrease δ if necessary). Thus dist(F,∂E)≥δ.

Every point of F is outside E. For such a point x,
dist(x,E)=dist(x,∂E): the inequality in one direction follows by approximating
a boundary point from E; in the other direction a segment from x to any
point of E first meets ∂E. Therefore dist(F,E)≥δ. Taking closures preserves
this inequality. ∎

## scope limitation

The proof uses physical tangency rigidity only at ∂E. It does not classify
hidden tangencies on pocket boundaries, assert that there are finitely many
pockets, or establish equality of the fields in any pocket.

# lemma lem:two_boundary_colors

## statement

For any pair of bounded smooth obstacles with connected individual exteriors
(no equal-data or PDE hypothesis is needed), each bounded component P of
G1∩G2 has a nonempty relatively open boundary patch in Γ1∩G2 and another
nonempty relatively open boundary patch in Γ2∩G1.

For an actual physical pair, W=U1−U2 satisfies on these respective patches

    W=−U2 on Γ1∩G2,
    W= U1 on Γ2∩G1.

These are not known homogeneous Dirichlet conditions.

## proof

Take x∈P and a point z outside a ball containing both obstacles. A continuous
path γ in G1 joins x to z because G1 is connected and open. Let τ be its
first exit time from the open set P. Then q=γ(τ) lies in ∂P∩G1. It is
approached by points of G2 and is not in C, so q∈Γ2. A small boundary chart
at q is disjoint from closure(D1). Its G2 side is connected and meets P,
so it lies wholly in P. The associated Γ2 patch is in ∂P∩G1.

Interchanging the indices supplies the other patch. On the first obstacle's
patch U1=0 while U2 is an interior analytic field; on the second, U2=0
while U1 is interior analytic. Taking the one-sided limits of W proves the
displayed traces. Nothing here sets the other field to zero. ∎

# lemma lem:explicit_cap_shell_geometry

## statement

For the same fixed k,d, put

    R=π/k,  a=R/10,  b=11R²/50,
    r=|x|,  t=(x·d)/r  for r>0,
    D+={r>0 : (r−R)² < a²+b t},
    D−={r>0 : (r−R)² < a²−b t}.

Then D+,D− are distinct bounded connected one-sided C-infinity obstacles
with connected individual exteriors. Their common exterior has exactly two
components,

    P={0} ∪ {r>0 : r<R−sqrt(a²+b|t|)},
    E={r>R+sqrt(a²+b|t|)}.

Moreover dist(closure(P),closure(E))=2a. Their boundaries intersect exactly
along the two equatorial circles

    C_out={t=0, r=R+a},   C_in={t=0, r=R−a}.

Only C_out is exposed to E. Its acute crossing angle is exactly π/2 at every
point. There are no common tangencies.

## proof

The constants obey

    a²+b=23R²/100 < R²,   b>a²,   a²/b=1/22.

Every point of either closure has
R−sqrt(a²+b)≤r≤R+sqrt(a²+b), so the closures are compact and stay away
from the origin.

Let f±=(r−R)²−a²∓b t on r>0. Its radial and tangential gradient components
are perpendicular, and

    ∇f±=2(r−R)e_r ∓ (b/r)(d−t e_r).

For its gradient to vanish on its zero level, one would need r=R and t=±1.
But f± at those points is −a²∓b t, never zero because b≠a².
Thus each zero level is regular. This gives C-infinity boundaries and a
one-sided defining function.

For D+, the angular base is the connected spherical cap t>−1/22.
Each radial interval is connected and contains r=R. Moving radially to that
sphere and then within the cap proves connectedness of D+. Reflection gives
connectedness of D−.

For connectedness of G+, any point with r≥R can move radially outward
without decreasing f+, and any point with r≤R can move radially inward
without decreasing f+. The latter points reach the central ball disjoint
from the obstacle. They can then pass to infinity on the negative d-axis,
where t=−1 and f+=(r−R)²−a²+b>0 at all radii. The former points reach a
large outer sphere, on which they can move freely. Hence every point of G+
connects to infinity. The positive d-axis proves the same assertion for G−.

The simultaneous inequalities f+>0 and f−>0 are exactly

    (r−R)² > a²+b|t|.

Since the square root is less than R, these give precisely the displayed
P and E. The inner set is star shaped about the origin. In the outer set,
radial outward paths reach a large sphere, proving connectedness.
Both are nonempty and exhaust the common exterior.

Every x∈closure(P) has |x|≤R−a, and every y∈closure(E) has |y|≥R+a.
Consequently |x−y|≥2a. Equality is realized by the inner and outer equatorial
points on the same ray.

Subtracting f+=f−=0 gives t=0; then r=R±a. At either circle the two gradients
are independent. At C_out they are

    2a e_r − [b/(R+a)]d,
    2a e_r + [b/(R+a)]d.

The identity b/(R+a)=R/5=2a makes their dot product zero. At C_in, the
coefficient 2(r−R)=−2a is nonzero and the opposite d components are nonzero,
so the intersection there is also transverse. The formula for E shows that
C_out⊂∂E and C_in⊂∂P, with C_in disjoint from closure(E).
No other intersection exists. ∎

## additional global topology

The closed intersection of the two obstacles is topologically a closed
solid torus. To see this directly, use u=r−R, t and azimuth φ around d.
There are no points on the axis in the intersection, because |t|≤1/22.
In these coordinates the intersection is exactly

    {u²+b|t|≤a²} × S¹.

The first factor is a compact convex planar set with nonempty interior,
homeomorphic to a closed disk. The coordinate map is one-to-one for
−a≤u≤a and |t|≤1/22. Thus the solid-torus assertion requires no informal
picture of overlapping shells. This topology identifies where different
continuation paths can pass around the common excluded core.

# lemma lem:exact_global_helmholtz_continuation_test

## statement

On the two individual exteriors of lem:explicit_cap_shell_geometry there
exist fields V+,V− satisfying all of the following:

1. (Δ+k²)V±=0, with smoothness up to the complete individual boundaries;
2. V±=exp(ikx·d)+v±^s with outgoing scattered fields;
3. their full complex far fields are exactly equal, and V+=V− on E;
4. V+−V− is nonzero everywhere on P;
5. |V±|≥3/4 on ∂D±.

Thus conditions 1–4 exhibit an exact global failure of continuation from E
into P when homogeneous Dirichlet data are omitted. Condition 5 explicitly
proves that these are not physical sound-soft solutions or an original
counterexample.

## proof

Let S={|y|=R} and use the outgoing fundamental kernel

    Φk(x,y)=exp(ik|x−y|)/(4π|x−y|).

Direct radial differentiation gives (Δx+k²)Φk=0 when x≠y.
For a compactly supported integrable surface density, differentiating the
integral away from its support therefore gives a Helmholtz field there.
The expansion, uniform in y on S,

    Φk(rω,y)= [exp(ikr)/(4πr)] exp(−ikω·y) + O(r⁻²)

and its radial derivative give the outgoing Sommerfeld condition and the
far-field coefficient directly.

Set η=1/44. Define H(s)=0 for s≤0 and H(s)=exp(−1/s) for s>0, and

    χ(t)=H(t+η)/(H(t+η)+H(η−t)).

The denominator is positive. This is a C-infinity function with
0≤χ≤1, χ=0 for t≤−η, and χ=1 for t≥η.
Set λ=−1/R and define on S

    f+(y)=λ χ((y·d)/R),
    f−(y)=λ [1−χ((y·d)/R)].

The support of f+ has t≥−1/44>−1/22 and lies compactly in D+.
The support of f− lies compactly in D−. Define

    A+(x)=∫S Φk(x,y) f+(y) dS_y,
    A−(x)=−∫S Φk(x,y) f−(y) dS_y.

These fields are real analytic in their respective exterior neighborhoods,
including neighborhoods of their entire obstacle boundaries. The preceding
kernel calculation proves their Helmholtz equations and radiation condition.

Their difference is the single layer with constant density λ.
We compute it exactly, so no layer-potential representation theorem or
unstated sign convention is needed. For r=|x|>0, integration in the polar
angle about x yields

    ∫S Φk(x,y) dS_y
       = [R/(2r)] ∫_{|r−R|}^{r+R} exp(iks) ds
       = [R/(2ikr)] [exp(ik(r+R))−exp(ik|r−R|)].

Because kR=π, multiplication by λ=−1/R gives

    A+(x)−A−(x) =
        sin(kr)/(kr),  0<r<R,
        0,            r>R.

At r=0 the inside value is 1 by its power-series limit; the integral has
that same value. This also checks the normalization and the sign explicitly.

Choose

    δ*=min(dist(∂D+,supp(f+)), dist(∂D−,supp(f−)))>0,
    ε=δ*/(4R),

and finally put

    V±(x)=exp(ikx·d)+ε A±(x).

The incident wave is exactly the original coefficient-one exp(ikx·d).
All sources are hidden inside the relevant individual obstacle, so the
fields solve homogeneous Helmholtz in the full connected exteriors.

For x∈∂D±, the kernel bound and |f±|≤1/R give

    |A±(x)| ≤ [1/(4πδ*)] (1/R) area(S) = R/δ*.

It follows that |εA±|≤1/4 and therefore |V±|≥3/4 throughout their own
boundaries. This proves the explicit Dirichlet failure.

There is also a universal exact choice ε=1/1600, if a constant independent
of the distance definition is preferred. Write
g±(x)=(r−R)²−a²∓bt for the obstacle defining functions. At every point y
of the corresponding source support on S, g±(y)≤−R²/200. At a boundary
point x, g±(x)=0. If |x−y|≥R/2, then |x−y|≥R/400 immediately. Otherwise
the segment from x to y stays in R/2<r<3R/2, where

    |∇g±|≤2|r−R|+b/r < R+11R/25 < 2R.

The mean-value estimate therefore gives |x−y|≥R/400. Thus δ*≥R/400,
and |A±|≤400 on their own boundaries. Replacing ε by 1/1600 in the displayed
definition of V± gives exactly the same |V±|≥3/4 conclusion and all following
identities. Either stated choice of ε is an exact construction.

On E, r≥R+a>R, so V+=V−. Their far fields are consequently identical.
It can also be checked without unique continuation: the difference of
far-field coefficients is

    [ελ/(4π)] ∫S exp(−ikω·y) dS_y
       = ελ R² sin(kR)/(kR) = 0

for every ω∈S², in the stated common normalization.

On P, r≤R−a<R, and sin(kr)/(kr)>0, with value 1 at zero.
Thus V+−V−=ε sin(kr)/(kr) is nonzero everywhere in P. ∎

# What the countertest says about actual continuation paths

The two functions agree as analytic germs on E. A path from E through G+
to the origin continues that germ to V+(0), while a path through G−
continues it to V−(0). Their difference is the exact nonzero number ε.

These are genuine global paths in the connected individual exteriors,
not local wedges truncated by an artificial disk. They can be chosen through
the negative and positive d-axis openings, respectively, and joined along
a large sphere in E. The common excluded core is the solid torus described
above. This explicitly shows why a path argument in G1∪G2 cannot automatically
glue two functions merely because they agree in one component of G1∩G2.

The earlier flat-sector construction tested PDE extension through one
smooth nonanalytic crossing edge. This new construction is independent of
that issue: the sources are a positive distance from the obstacle boundaries,
so these auxiliary fields already possess analytic extensions through those
boundaries. The obstruction here is global incompatibility of two continuation
paths into a different component, even with those local extensions available.

# Failed proof attempts and first unsupported implication

The attempted physical proof route was:

    individual exterior connectedness
    + U1=U2 on E
    + exposed tangency rigidity and rational closed crossings
       => U1=U2 in every bounded common-exterior pocket.

The separation lemma establishes that the exposed boundary cannot provide
a direct contact point with a pocket. Connectedness supplies a path for
each field separately, but it does not supply a common continuation domain
on which their values have already been glued. The exact source-layer
countertest proves that replacing the missing step by generic Helmholtz
analyticity, outgoing radiation, the same coefficient-one plane wave, and
the stated geometric crossing classification is false.

For actual sound-soft fields, the corresponding full implication is still
unproved here, not refuted: the omitted zero boundary condition may impose
additional compatibility. The exact unknown is whether that condition forces
the two path continuations to agree. On pocket boundary patches the actual
difference has traces −U2 or U1, so a purported homogeneous Dirichlet
eigenfunction argument for U1−U2 already fails at its trace premise.

# Reproducibility

All constructions and calculations are displayed symbolically. Check the
regular-level gradient, radial connectivity paths, exact boundary intersection
and orthogonality identities, elementary spherical integral, support distances,
and boundary lower bound in that order. There are no numerical scattering
residuals, floating-point roots, computational certificates or source-code
premises. No verifier was called by this helper; the root coordinates any
fresh independent verification.

Two actual native theorem searches were performed and appended to native
memory. One returned partial-boundary inverse Schrodinger and Robin problems;
the other returned standard Helmholtz layer definitions/representations and
a Green identity. None was imported as a paper theorem: the needed spherical
layer identity and radiation asymptotic were calculated explicitly above.
No paper was downloaded or relied upon.

# theorem thm:global_pocket_diagnostic

## statement

For every actual physical equal-data pair in the original fixed-plane-wave
smooth-obstacle class, all bounded common-exterior pockets are uniformly
positively separated from the unbounded common exterior. Every such pocket
has boundary patches belonging to each obstacle while lying inside the other
obstacle's exterior, and the difference field has unspecified opposite-field
Dirichlet traces there.

Nevertheless, connected individual exteriors, the same coefficient-one
incident plane wave, outgoing radiation, equality of full far fields,
analyticity through the complete individual boundaries, and only an exposed
orthogonal closed crossing circle do not, by themselves, force equality in
the bounded common-exterior pocket. The explicit pair D+,D− and fields V+,V−
above satisfy all those conditions and have different fields throughout
their pocket. Their nonzero full Dirichlet traces exclude them from the
original physical class.

## proof

The first assertion is lem:uniform_pocket_separation. The second is
lem:two_boundary_colors. The complete exact geometric construction is
lem:explicit_cap_shell_geometry, and the field construction, all incident
and radiation checks, equality of far fields, failure in P, and explicitly
nonphysical Dirichlet traces are lem:exact_global_helmholtz_continuation_test.
The positive source-to-boundary distance in that lemma also proves the
stated analytic extensions. No physical counterexample follows. ∎

Terminal verdict: CHECKPOINT
