# Main04 — an explicit finite dominance test and relative geometric compatibility

Stage10 main derivation, 2026-10-13 around13:05UTC. AUTHOR/UNVERIFIED. Conditional on the complete row and degree bound audited in Main03; no accepted second-obstruction fact yet. This is an additional consumer of that SAME row, not a new route or physical counterpair construction.

## 1. A coefficient test that does not presume monotonic coefficients

Let d(n)=product_(r=1)^5(n+r), and let

    Q(t)=d(2+t) B_(2+t)^(2)=sum_(j=0)^10 q_j t^j.

This polynomial is determined EXACTLY by the complete lower-wall formula using eleven even nodes2,...,22 and Lagrange interpolation, as in Main03. The definition is through that proven polynomial, not an assumed continuous family of physical origins. Its coefficients involve only wall jets through6, the curve, k and the accepted periodic primitives. In particular Q is independent of BOTH seventh-wall coefficients.

If Q is nonzero let M be its degree, sigma=sign(q_M),

    S=sum_(j<M)|q_j|,
    R=1+S/|q_M|,
    C=sum_(j=0)^M |q_j| R^j.

For M=0 the empty S is0 and R=1. If Q=0 set sigma=1,R=1,C=0. These are finite scalar operations on explicitly prescribed coefficients. Define the geometric condition

    H2_dom: sigma J7 > C/d(2) = C/2520.             (1.1)

It implies the full normalized second obstruction has NO real zero for n>=2. Indeed for t in[0,R], d(2+t)>=d(2) because every positive factor increases, and |Q(t)|<=C. Consequently

    sigma[d(2+t)J7+Q(t)]
       >=sigma J7*d(2)-C >0.

For t>=R>=1 and M>=1,

    sigma Q(t)>=|q_M|t^M-S t^(M-1)>0,

because |q_M|R=|q_M|+S. For a nonzero constant Q its signed value is already positive; for Q=0 it is zero. The signed J7 term is positive in all cases. Since d(2+t)>0, no second period can vanish.

Thus(1.1) is a concrete FINITE coefficient inequality, independent of unknown U. It is stronger than the at-most-one-zero condition and is not a definition by root count. It can supplement the shifted-coefficient monotonicity H2 from Main03. The accepted two-actual-origin mechanism gives a contradiction under either test (under H2_dom even one nonzero actual projection already contradicts the necessary period).

## 2. D0 and the seventh coefficient are independent interfaces

The accepted D0 uses only the frame, k and wall coefficients through5. The new lower polynomial Q uses coefficients through6, with the full nonlocal periodic primitives from that lower data. The seventh coefficients enter ONLY through

    J7=int_0^L (w^2/tau)(f17+f27).

At the coefficient level, changing f17 by lambda chi(s) for any smooth periodic chi changes J7 by lambda c_chi, where c_chi=int(w^2/tau)chi, without changing D0 or Q. Since tau is continuous and nowhere zero on the connected circle, it has a constant sign. Taking chi>=0, chi not identically0, gives c_chi!=0. Hence either sign and arbitrarily large finite J7 can be reached without changing the lower data. This makes H2_dom algebraically compatible with EVERY fixed lower D0 datum, rather than relying on accidental signs of the uncomputed top coefficient of Q.

## 3. Relative local perturbation on an ALREADY admissible geometric pair

The following is a precise relative statement, not a claim that an admissible closed-loop D0 pair has already been exhibited. Suppose such a pair of actual smooth CB geometries is given. Its fixed k,d are unchanged. In its existing transverse chart replace only the first wall graph by

    f1_lambda(s,t)=f1(s,t)+lambda chi(s)t^7 b(t/epsilon),

where b is smooth, compactly supported in(-1,1), and identically1 near0. Patch this graph change into the complete first wall using a collar supported in the same small tube. The second wall is unchanged. At t=0 all jets through6 and all their s derivatives are unchanged; the seventh coefficient changes by precisely lambda chi. The curve, both normal vectors there, their adapted frame, x,y,tau and all D0 data are unchanged. Q is unchanged as well.

For each fixed finite lambda, take epsilon sufficiently small. The graph displacement is O(|lambda|epsilon^7) and its first derivatives are O(|lambda|epsilon^6)+O(|lambda|epsilon^7||chi'||). It can therefore be made as small in C1 as desired despite the prescribed seventh jet. In a smooth collar a displacement a(s,t) extends to the map r -> r+a(s,t)b0(r), with b0 equal1 at r0 and compactly supported. Choose ||a b0'||<1; its r derivative is positive. This gives an explicit diffeomorphism, equal to the identity outside the collar, carrying the entire old first obstacle to the perturbed one. Thus embeddedness, one-sided smoothness, material/boundary connectedness and connectedness of its own exterior are preserved. No additional measurement or scattering field is supplied.

The exposed original common-fluid quadrant also persists. Cover the compact gamma by finitely many transverse chart neighborhoods. In each choose a fluid anchor on the diagonal X=Y>0 and a path within the old unbounded E to a common exterior point. These finitely many compact path pieces have positive distance from gamma and from the walls. Choose the perturbation support smaller than their positive distance from gamma. They remain unmodified. For sufficiently small C1 displacement the local graph slopes remain small; the common-own-fluid region near gamma is the quadrant bounded by the two transverse graphs, and connects to the corresponding untouched diagonal anchor. This can also be checked along diagonal rays, since f_i=O(t^2) and the added term has small first derivative. Hence every point of gamma is still on the boundary of the unbounded common exterior. The orthogonal intersection and nowhere-zero tau persist exactly along gamma, not approximately.

It follows that, RELATIVE TO ANY ALREADY ADMISSIBLE D0 PAIR, one may prescribe J7 far enough in the sign sigma to satisfy(1.1), while preserving all lower data used by D0 and Q and all required geometric conditions. This is a proof of local jet freedom conditional on an admissible starting geometry. It does not construct an equal-far-field pair, solve an inverse problem, search roots, assert existence of any global D0 example, or prove genericity/density. No assertion is made that the original given pair already satisfies H2_dom.

An exact chart extension avoids any ambiguity between normal and vertical displacement: on a sufficiently small accepted tube use

    (s,X,Y) -> (s,X,Y+lambda chi(s)X^7 b(X/epsilon)
                                      b0((Y-f1(s,X))/epsilon)).

Choose b0=1 near0 and compactly supported. Its Y derivative is1+O(|lambda|epsilon^6), hence positive for small epsilon. It is the identity near the chart's outer boundary, and is globally bijective on each Y line. Extending it by the identity defines a diffeomorphism of physical space through Phi and changes the graph by exactly the displayed f1_lambda. This explicit map gives the geometry preservation used above without importing a separate extension theorem. It is a compatibility lemma for the class of hypotheses; it is NOT a step replacing the given original pair or its actual sources inside the exclusion proof.

## 4. Scope to carry into the whole theorem

An accurately stated whole result may contain: the exact all-even second obstruction, complete constant/representative invariance, the finite degree bound, explicit H2 monotonicity or H2_dom sufficient conditions, and the unchanged physical two-origin consumer. Relative seventh-jet freedom explains compatibility without inventing unconditional geometric existence. NEW_SCOPED_EXCLUSION can mean the proven conditional implication for an original pair satisfying the explicit H2; ACTUAL_NONEMPTY_D0_FAMILY remains UNPROVED unless separately supplied. General N/X/CB/SC remain OPEN.

Here 'finite coefficient test' means finitely many explicitly specified derivatives, integrals and real scalar comparisons of the given smooth geometry. No algorithmic decidability claim for arbitrary black-box C-infinity input is made.
