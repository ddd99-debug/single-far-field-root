# C / R005 / the weighted defect in the presence of mixed arrivals

Status: AUTHOR_RESEARCH. This is a further calculation on the same actual S, R and disk-cover mu, following the complete corner-chain reconstruction in CORNER_CHAIN_RECONSTRUCTION_006.md. It does not prove M. The calculation identifies precisely where compact corner geometry was used and what survives without it.

## Statement and hypotheses

Retain the actual hypotheses and inherited dependencies of C006, but do not assume corner-only. The finite arrival base belongs almost surely to

    B=(Gamma x cl(G*)) union (cl(G) x Gamma*).

Set A=R-2log rho, a=A(s0)>0, A_b=x+iy, xi=e^{-A_b}=rho^2/P, and f_t(y)=t y^2/(t^2+y^2). Globally Re A>=delta>0. The boundary x is integrable, although it need not be bounded. R003 M006 gives

    integral f_t(y)dmu -> D=a-integral x dmu>=0.

Then the following three conclusions hold.

1. For every fixed positive integer m,

       integral f_t(y) xi^m dmu -> 0.                 (W1)

2. Every finite-base accumulation of unbounded actual good-arrival integers N lies in the entire discrete set

       Z={H=H#=0,H_zH_w=0}.

3. Let nu_t be the positive measure on the closed xi disk obtained by pushing f_t(y)dmu forward under xi. Then

       nu_t converges weakly to D delta_0.           (W2)

In particular for every epsilon>0,

       integral_{|xi|>=epsilon} f_t(y)dmu -> 0.       (W3)

Positive defect, when it exists, is therefore carried by arrival bases escaping to characteristic infinity, rather than by unbounded actual sheets over any bounded base region. Corner-only gives an immediate contradiction because |xi| has a positive lower bound there and D>0. With mixed arrivals this calculation does not prohibit escape and does not force D>0 or D=0.

## 1. Removing the bounded-x restriction from the weighted mean

For t>a+1, m>=1 use exactly

    Q_t(v)=t v^2/(v^2-t^2),
    G_(t,m)(v)=Q_t(v)(e^{-mv}-e^{-mt}).

Its +t pole is removable and it is bounded holomorphic on Re v>=delta, so the actual disk mean gives

    integral G_(t,m)(A_b)dmu=G_(t,m)(a)->0.

Define the single cancellation-preserving difference

    E_(t,m)(x,y)=G_(t,m)(x+iy)-f_t(y)e^{-m(x+iy)}.

We do not split the singular Q_t terms near x+iy=t. For each fixed finite x,y this difference tends to zero. A bound by C_m(1+x), uniform for t>=1, is sufficient because x is integrable.

If x<=t/2, the C006 derivative estimate applies on the horizontal segment from iy to x+iy:

    |Q_t(x+iy)-f_t(y)|<=16x, |Q_t(x+iy)|<=t+16x.

There is no pole on this segment. Consequently

    |E_(t,m)|<=16x e^{-mx}+e^{-mt}(t+16x)
             <=32x+C_m.                              (1)

Now let x>t/2. If |v-t|<=t/2, use the divided difference

    (e^{-mv}-e^{-mt})/(v-t)
      =-m integral_0^1 exp[-m(t+s(v-t))]ds.

The real part along the integration segment is at least t/2. Also |v|<=3t/2 and |v+t|>=3t/2. Hence

    |G_(t,m)(v)|<= (3m/2)t^2 e^{-mt/2}.               (2)

If |v-t|>t/2, the right-half-plane inequality |v+t|>=|v| gives

    |Q_t(v)|<=t |v|/|v-t|<=3t,
    |G_(t,m)(v)|<=6t e^{-mt/2}.                       (3)

Finally |f_t(y)e^{-mv}|<=t e^{-mt/2}. Equations (2)-(3) bound E_(t,m) by a constant depending only on m for all t>=1. Together with (1),

    |E_(t,m)(x,y)|<=C_m(1+x).

Dominated convergence therefore gives integral E_(t,m)dmu->0. The bounded mean proves (W1) for unbounded integrable x. The exponential cancellation was retained throughout the part of the boundary where x is comparable with t; no false uniform bound for Q_t itself is used there.

## 2. Finite mixed-base escape is also excluded at regular source points

Suppose good actual arrivals have |N_j|->infinity and finite base limit b. On one fixed reference chart n_j=N_j+O(1), and the complete two-phase reference equations force H(b)=H#(b)=0.

At a corner, C006 section 1 shows that H_z(b)H_w(b)!=0 contradicts actual normalization properness, using the compatible orientation and the common genuine-fluid strip.

At a z-source mixed point b=(b_z,b_w), where b_w is in G*, it is enough to assume H_w(b)!=0. Form the same fixed real extensions and perturbed first-phase graphs

    H+2i u0/n_j=0, w=phi_j(z), phi_j->phi0 in C1.

The target w stays a uniformly positive distance inside G* on a sufficiently small fixed z-neighborhood, for every large j. The genuine-fluid domain is simply the connected fixed z-fluid collar. It contains one fixed interior point. The actual arriving patch lies on that graph; the second phase continues by the identity theorem, and the graph belongs to the same C with its canonical lift and same n_j. Evaluating at the fixed interior point gives bases in one compact subset of Omega but |R|->infinity, contradicting M004.

Thus a z-source mixed high-sheet limit must have H_w=0; it belongs to Z regardless of H_z. The w-source mixed case interchanges z,w and requires H_z=0. This proves the finite-base accumulation assertion. No corner orientation is applied to a mixed limit.

The proof in C006 section 2 shows Z is locally discrete throughout C2, not just on the corner torus: any curve component would be characteristic by the lowest Helmholtz divisor term, and the # relation plus the crossing-axis recurrence would force H=0. The proof is unchanged here.

## 3. The critical xi-values have only the accumulation value zero

Let

    K={0} union {rho^2/P(b): b in Z intersect B}.

Both coordinate distances from a0 are bounded below by r_min=dist(a0,Gamma)>rho on the closure of the exterior. Thus |xi|<=r0=rho^2/r_min^2<1 for all actual finite arrivals and all points of Z intersect B.

For each epsilon>0, points of B with |xi|>=epsilon have bounded coordinates. Indeed at least one coordinate belongs to the fixed compact source wall, and |P|<=rho^2/epsilon bounds the other coordinate because the first factor has a positive lower bound. This subset of B is closed and bounded, hence compact. The discrete entire Z meets it in a finite set.

Consequently K is compact and countable, and its nonzero values are isolated with their only possible accumulation point zero. Multiple critical bases with the same xi-value are grouped together. This is not a claim that Z has finitely many points globally.

Fix a neighborhood O of K in the closed disk |xi|<=r0. Since O contains zero, its complement lies in |xi|>=epsilon for some epsilon>0. The corresponding boundary bases lie in a compact set. Their actual good N are uniformly bounded: otherwise a convergent high-sheet sequence has a limit in Z intersect B, whose xi-value belongs to K inside O, contradiction. The actual relation y=2pi N+Arg P then bounds y uniformly off O. Therefore

    nu_t(closed_disk\O)->0.                           (4)

The total masses converge to D. Every weak subsequential limit nu is consequently supported on K, has mass D, and has positive complex moments zero by (W1).

## 4. A positive measure on this discrete set with zero positive moments

This elementary step uses the isolated nonzero support values and does not invoke an approximation theorem. Write the distinct nonzero elements of K as c_j, tending to zero if infinite. Any finite positive measure supported on K has the form

    nu=b0 delta_0+sum_j b_j delta_(c_j), b_j>=0,
    b0+sum_j b_j=D.

For |s| sufficiently small the geometric series and the vanishing positive moments give

    M(s)=integral_K 1/(1-s xi)dnu(xi)=D.

On the whole s-plane, the series

    M(s)=b0+sum_j b_j/(1-s c_j)

converges locally uniformly away from the discrete possible poles s=1/c_j. For a fixed compact s set, all sufficiently late c_j have |s c_j|<1/2, so their terms are bounded by 2b_j and their sum converges uniformly. The finitely many remaining terms are meromorphic.

The plane minus this discrete set of poles is connected. Analytic continuation from the neighborhood of zero therefore gives M(s)=D throughout that complement. At s=1/c_j its residue is -b_j/c_j, since all other terms are holomorphic there. A constant function has zero residue, so b_j=0 for every nonzero c_j. Thus nu=D delta_0.

Every weak subsequential limit is the same; bounded mass on the compact xi disk gives full weak convergence (W2). The closed set |xi|>=epsilon misses zero, so (W3) follows. Equivalently one may use a continuous cutoff equal to one on that set.

## 5. What this adds and what it does not pay

This supplies a global form of the weighted defect mechanism: no finite critical common-source point, including a mixed one, can carry any limiting weighted defect mass. The possible mass is forced to infinity in the arrival base. This strengthens a mere finite-compact high-sheet concentration statement while using the same actual mu and N.

It does not prove mixed zero mass. Even D=0 would only remove the singular logarithmic loss; it would not exclude actual collars with bounded sheets. The old abstract model zw=constant has such mixed collars and D=0, so a source-specific global obstruction remains necessary.

When D>0, the exact remaining escape to test is:

    |N| comparable with t or larger, one actual boundary coordinate
    on Gamma, the other tending to infinity, and weighted mass f_t dmu
    remaining positive.

The original two-phase source estimate remains

    |Re(lambda z+eta w)|
      <= k sqrt((|z|+A0)(|w|+A0))
         +C+log(1+(|z|+A0)(|w|+A0))+log(1+|R|).

For a bounded source z and large w this constrains Re(eta w), but it does not presently bound N in terms of the integrable x=log(|P|/rho^2). The log(1+|R|) term cannot be discarded: if w has size comparable with log|N| it can absorb an incident-plane exponential. Conversely removing all such positive-defect escape would still leave the D=0 mixed regime. This is the first exact limitation of this extension, not an argument that M follows from (W2).

## Dependencies, search and reproduction

All inherited source, angular, properness and corner facts are exactly those fully read and listed in C006 and the C reading ledger. The complete A mixed-symbol draft and root M_ATOMIC_COORDINATE_BALANCE_001 were reread while selecting this next mechanism. SEARCH_004 supplies the native grounding attempt; no external theorem from its unrelated return is imported.

Reproduce the two-region divided-difference estimate, the fixed genuine-fluid collar at a mixed limit, compactness of B intersect {|xi|>=epsilon}, and the elementary meromorphic generating function. These are exact calculations, not numerical experiments or physical counterexamples. First open mathematical arrow for M remains exclusion of a positive-mu actual mixed collar using the full original source beyond these weighted defect restrictions.
