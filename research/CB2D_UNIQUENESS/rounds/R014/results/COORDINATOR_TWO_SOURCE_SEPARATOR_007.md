# R014 coordinator 007 — complete source enclosure fails on a separating line

2026-10-20 UTC. AUTHOR_DIAGNOSTIC, not independently accepted.
This argument was written after the public P002 progress announced a global
optical/ray attack on C001's two-source family. It uses C001's already read
Hankel modulus proof. It is not claimed to be an independent invention of
the family or of that special-function lemma.

The exact family, with unchanged original p=e^{ix}, is

    V_a(x,y)=e^{ix}
      −[H₀¹(sqrt(x²+(y−a)²))+H₀¹(sqrt(x²+(y+a)²))]
        /(2 H₀¹(a)),      a>0.

The two nonzero source coefficients are fixed by this formula, at
z₊=(0,a), z₋=(0,−a). Any original physical obstacle realizing this field
must enclose BOTH sources strictly. They cannot be left in its fluid.

Claim, within this family only: there is no bounded connected open material
D containing both z₊,z₋ whose COMPLETE boundary is a zero set of V_a.
In particular, there is no first admissible Jordan material and no pair.

Proof. C001 §7 proves for every r>0 that

    M(r)=|H₀¹(r)|²
        =(8/π²)∫₀∞ K(t)/sqrt(r²+t²) dt,
    K(t)=∫₀∞ exp(−2t cosh s) ds>0.

Differentiation of this positive integral gives M'(r)<0. Its equality
with the exact Hankel modulus and the endpoint/differentiation
justifications are the full C001 §7 dependency, not an unvalidated
numerical monotonicity assumption.

On the complete separating line y=0,

    V_a(x,0)=e^{ix}−H₀¹(sqrt(x²+a²))/H₀¹(a).

For x≠0, strict monotonicity implies

    |H₀¹(sqrt(x²+a²))/H₀¹(a)| < 1 = |e^{ix}|,

so V_a(x,0)≠0. At x=0 it is exactly zero. Thus this full line contains
exactly one zero, (0,0).

If D is open and connected and contains z₊ and z₋, it contains a continuous
path between them (open connected subsets of the plane are path connected).
The path crosses y=0 at some point of D. The set

    I={x∈R:(x,0)∈D}

is therefore a nonempty bounded open subset of R. Pick any interval
component (l,r) of I. Its two distinct finite endpoints lie on ∂D:
they are limits of interior points; an endpoint lying in the open D would
extend the same interval, a contradiction. The complete zero-boundary
condition would give V_a(l,0)=V_a(r,0)=0. Both l and r would have to equal
zero, contradicting l<r. This proves the claim.

No assumption that the midpoint itself lies inside D, no convexity,
no symmetry of D, no nonzero normal derivative and no optical-theorem
parameter restriction are needed. A nonconvex Jordan wall avoiding the
midpoint still has to bound an open line interval if its material connects
the sources on opposite sides. This is why the complete material/source
conditions are essential.

The same proof has a useful exact scope extension. Let k,d be the original
arbitrary fixed pair, z₊=z₀+a n, z₋=z₀−a n, with |n|=1, and let

    V(x)=p(x)+c₊H₀¹(k|x−z₊|)+c₋H₀¹(k|x−z₋|),
    c₊c₋≠0,       V(z₀)=0.

The last equality forces

    c₊+c₋=−p(z₀)/H₀¹(ka).

On the perpendicular bisector x=z₀+t Jn both distances equal
sqrt(a²+t²), so the modulus of the entire scattered term is
|H₀¹(k sqrt(a²+t²))|/|H₀¹(ka)|<1 for t≠0. The plane still has modulus
exactly one. This bisector consequently has only the midpoint zero, and
separates the two nonzero sources. The identical open-interval argument
excludes any bounded connected complete zero-boundary material enclosing
both sources. Equal strengths, perpendicular incidence and k=1 were not
necessary. In particular, merely changing the two strengths while retaining
this midpoint zero cannot repair the family.

Scope. The proof excludes the stated two-monopole class with the exact
midpoint-zero condition, for every original fixed k,d and positive a.
Removing that condition or adding sources changes the argument and is not
excluded. It proves no general N2/X2/U result and constructs no B/N. A zero
curve enclosing only one nonzero source would not be a valid original
endpoint and is not the claim.

Suggested confluence use: this short global argument can replace an
unnecessary parameter split when deciding to drop this already analyzed
family. Preserve C001's local quartic calculation and any P002 proof as
historical author work; do not rewrite them or inherit their review.
The new topology step still needs an actual nonauthor challenge before
its acceptance is claimed.
