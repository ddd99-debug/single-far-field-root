# R014 coordinator 008 — two transverse core monopoles cannot realize a whole wall

2026-10-20 UTC. AUTHOR_CANDIDATE / diagnostic source-family exclusion.
Not a full original branch or independently accepted theorem. This develops
coordinator 007 after seeing P002's public global-family attack and reading
C001's complete Hankel-modulus proof. The dependency and this provenance
must remain visible.

## Statement and physical scope

Normalize the original fixed k,d by rotation and scaling to k=1,d=e₁.
Take a>0 and arbitrary nonzero complex c₊,c₋. Define the EXACT outgoing
common-core representation

    U(x,y)=e^{ix}
       +c₊ H₀¹(sqrt(x²+(y−a)²))
       +c₋ H₀¹(sqrt(x²+(y+a)²)).

Claim: no bounded connected open material Ω containing both (0,a),(0,−a)
strictly can have a complete C² zero boundary for U. In particular this
two-monopole family cannot produce even one original smooth Jordan material.
There is no midpoint-zero or equal-strength assumption.

The source segment is perpendicular to the ORIGINAL incident direction.
After restoring coordinates this restriction stays explicit. This proof
does not cover arbitrary orientations, three or more sources, or general
infinite outgoing fields. It is not N2/X2/CB2D uniqueness. The sources here
are a mathematical representation, not freely assignable physical q.

## Special-function dependency

Write H(r)=H₀¹(r), z(r)=H'(r)/H(r)=u(r)+i v(r).
C001 §7 gives the complete positive-integral proof of

    |H(r)|² strictly decreasing on r>0,    u(r)<0.

The exact real-axis Wronskian gives

    v(r)=2/(π r |H(r)|²)>0.

Thus H and H' are nonzero. These signs, plus the full ODE
H''+H'/r+H=0, are the only special-function facts needed below.
No finite Hankel tail approximation or numerical bound is used.

## 1. Both separating-line intersections are forced

Let S=c₊+c₋. On the complete line y=0,

    U(x,0)=e^{ix}+S H(sqrt(x²+a²)).

If S=0, this line contains no zero. If S≠0, the modulus condition for
a zero is

    |S| |H(sqrt(x²+a²))|=1.

Strict decrease of |H| shows that all line zeros lie either in an empty set,
at the single midpoint, or at two locations x=±t for one t>0.

Connectedness of the open Ω containing the sources on opposite sides of
the line makes Ω∩{y=0} nonempty. It is a bounded open subset of the line.
Every nonempty interval component has two DISTINCT endpoints on ∂Ω.
Complete zero boundary therefore forces the two-location case and forces
BOTH (t,0),(−t,0) to be zeros. Put

    r=sqrt(a²+t²),  c=t/r>0,  p_*=e^{it}=e^{-it}.

The equality of these phases follows from

    S H(r)=−e^{it}=−e^{-it}=−p_*.

In particular no claim that the midpoint initially belonged to Ω was
assumed; the interval argument supplies the needed line intersections.

## 2. The first tangent conditions force equal source strengths

At the two points let A=U_y/p_*. Because the incident plane has no y
derivative and the two radii agree, A is the SAME complex number at both:

    A=−(a/r)(c₊−c₋) H'(r)/p_*.

The x derivatives are

    U_x(t,0)/p_* = i−c z,
    U_x(−t,0)/p_* = i+c z.

A smooth real zero-boundary arc has a nonzero real tangent annihilated by
both gradients of Re U and Im U. Necessarily their determinant vanishes:

    Im[(i−c z) conjugate(A)]=0,
    Im[(i+c z) conjugate(A)]=0.                           (1)

The sum gives Re A=0; write A=iβ with β real. The difference gives
Im(z conjugate(A))=−βu=0. Since u<0, β=0. Hence A=0 and, since
a,H'(r) are nonzero,

    c₊=c₋.                                               (2)

This is a necessary consequence of the TWO complete-wall crossings, not
a symmetry imposed on Ω.

## 3. The second tangent conditions are incompatible

Under (2), U_y=0 at both points. Their U_x derivatives are nonzero: the real
part of i∓c z is ∓c u, which cannot vanish. Therefore each C² zero arc has
a local real graph x=f_±(y) with f_±(0)=±t and f_±'(0)=0.
Differentiating its exact complex zero condition twice gives

    f_±''(0) U_x(±t,0)+U_yy(±t,0)=0.

Since f_±''(0) is real, a necessary condition is
Im(U_yy conjugate(U_x))=0 at each point.

Set the real quantities

    A₀=a²/r²>0,     B₀=(a²−t²)/r³.

The full Hankel ODE and S H(r)=−p_* give, at BOTH points,

    U_yy/p_* = A₀+B₀ z.

The two necessary imaginary parts consequently are

    −A₀ + A₀ c v − B₀ u = 0,
    −A₀ − A₀ c v − B₀ u = 0.                            (3)

Subtracting them gives 2 A₀ c v=0, contrary to A₀,c,v>0.
Thus a complete C² zero boundary containing both forced intersections
cannot exist. This proves the stated family claim.

## Disposition

This is a global whole-wall argument for a precisely defined outgoing
representation: full source enclosure forces two distinct line crossings,
and their necessary tangent data conflict. It uses the original unit plane
and the complete Hankel functions, not a finite sampled trace or a residual.

It does not produce a physical counterpair or eliminate all possible
two-source placements. A proposed material leaving either nonzero source
in its exterior is not a legitimate original endpoint. The single-source
case can instead be handled by this round's frozen
`R_001/TARGETED_CHALLENGE_001.md` §10, a separately scoped monopole test.

The old C001 midpoint/quartic proof and P002 work must remain unchanged.
This new claim and the exact signs in (1)–(3) require a new actual challenge;
they have not inherited C001/R006 review or any verifier/Lean status.
