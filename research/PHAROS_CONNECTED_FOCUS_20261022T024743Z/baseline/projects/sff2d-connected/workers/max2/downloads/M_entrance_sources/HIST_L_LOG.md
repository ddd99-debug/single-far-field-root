# M / R002 / actual-source logarithmic lift of the full wall component

RH_MODE=RETHLAS_ONLY. Author theorem with an exact scope: legal continuation on the normalization of an entire irreducible component inside the actual source-separated product domain. This is not N2 or X2 exclusion. It strengthens a necessary determinant calculation by retaining and proving the original exponential compatibility.

## 1. Physical hypotheses and definitions

Fix the original k>0, d=(cos alpha,sin alpha), and p=exp(ik d·x) with coefficient one. Suppose, conditionally, that a strict nested original pair D_- compactly contained in D_+ has the same complete complex far field. Put G=C\cl(D_-), G*={conjugate(z):z in G}, Omega=G x G*, and choose a0 in D_-. The actual inner field U=p+s is zero on the complete outer wall Gamma_+. Its actual inner density is q_-=partial_nu- U, and its common far field is F.

Use independent characteristic variables z=x+iy,w=x-iy. Define

    P(z,w)=(z-a0)(w-conjugate(a0)).

P is nowhere zero on Omega. The complete source construction in I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md gives single-valued holomorphic V on Omega, entire H on C², and

    U=V-H L/(4pi),       exp L=P,                       (1)
    H=-integral_Gamma- J0(k sqrt((z-a)(w-conjugate(a))))q_-(a)ds.

Here the J0 expression means its entire power series, and L is the logarithm continued from L(z,conjugate(z))=log|z-a0|². In particular (1) uses the actual source and actual physical branch. It is not an arbitrary solution with a logarithmic term. The same source proof retains the full unit plane exponential inside V, all integer Hankel logarithms and both characteristic windings.

For any holomorphic f define

    f#(z,w)=conjugate(f(conjugate(w),conjugate(z))).

Then f# equals conjugate(f) on the physical slice, P#=P, and the actual conjugate phase has representation U#=V#-H#L/(4pi). It is not asserted outgoing. Set

    D=V H#-V# H.                                        (2)

The outer wall is analytic, including its critical zeros, by the full signed-radius argument in I/INTERFACE_CHECK.md. Its complexified arc is therefore an actual common zero germ of U and U# inside Omega.

## 2. The determinant is a proper holomorphic equation

### Lemma 1

D is not identically zero on connected Omega for the actual original source of any nonempty legal material.

### Proof

First F is nonzero. If F=0, Rellich and outgoing uniqueness give s=0 in G, while the original trace would require p=0 on the wall, contrary to |p|=1.

Suppose D=0 identically. On the physical slice L is real. Substituting (1) in (2) gives

    U conjugate(H)-conjugate(U)H=0                     (3)

at every physical exterior point.

We compute the physical large-radius behavior of H directly from its actual source. The exact fixed-order Bessel asymptotic needed here is

    J0(t)=sqrt(2/(pi t))cos(t-pi/4)+O(t^(-3/2)), t->+infinity.

This is DLMF 10.17.3 with nu=0, a0=1 and omega=t-pi/4; the real positive argument conditions and remainder bounds are recorded in DLMF 10.17(iii). Because the wall is compact, |r theta-y|=r-theta·y+O(1/r) uniformly in y. Inserting this formula into the source integral and using F(theta)=-integral exp(-ik theta·y)q_-(y)ds gives

    H(r theta)=[A(theta)exp(ikr)+B(theta)exp(-ikr)]/sqrt(2pi kr)
                   +O(r^(-3/2)),
    A(theta)=exp(-i pi/4)F(theta),
    B(theta)=exp(+i pi/4)F(-theta).                      (4)

The constants and phases in (4) are not three-dimensional radiation constants. Also U(r theta)=exp(ikrc)+O(r^(-1/2)), where c=d·theta.

Fix theta for which c is not -1,0,1. Multiply (3) by sqrt(2pi kr), and put t=kr. Equations (3)-(4) imply

    conjugate(A)exp(i(c-1)t)+conjugate(B)exp(i(c+1)t)
       -A exp(i(1-c)t)-B exp(-i(1+c)t)=O(t^(-1/2)).     (5)

The four real frequencies are distinct. To isolate any coefficient, multiply (5) by the negative of its frequency exponential and average over [T,2T]. The matching term remains that coefficient; each other exponential has average O(1/T), and the right side averages O(T^(-1/2)). Letting T tend to infinity proves A=B=0. Hence F(theta)=0 away from the four exceptional directions. Continuity of the actual source far field gives F=0 everywhere, contradicting the first paragraph. Thus D is proper. QED.

The same proof shows why the single original incoming atom matters: its frequency c is not replaced by an arbitrary superposition for which the four-frequency separation would fail.

## 3. A physical wall component on which H is not identically zero

The actual outer density q_+=partial_nu+ U has the same F. The identity

    H(x)=(1/(2pi))integral_S1 exp(ik omega·x)F(omega)domega

follows from the J0 angular formula and the original source representation. Therefore Fubini on the smooth compact wall gives the exact pairing

    integral_Gamma+ q_+ conjugate(H)ds
        =-(1/(2pi))integral_S1 |F|² domega <0.           (6)

In particular H cannot vanish on all Gamma_+. Choose an outer-wall arc on which H is nonzero. The actual complex zero germ along this arc lies in D=0 by (1)-(2). Since D is a proper holomorphic equation in a complex surface, choose the global irreducible analytic curve component C of D=0 carrying this germ. H is not identically zero on C.

We use its connected normalization nu:S->C. The precise local facts needed are finite Puiseux branch disks at every point, obtained by a transverse root-count polynomial, removal of repeated factors, a finite power substitution and removable bounded roots. Gluing the regular branches with these disks gives the normalization. Over a compact subset of the ambient Omega, only finitely many such local branches occur; the normalization map is finite and proper there. Irreducible continuation gives connected S. These are the dimension-independent local curve constructions fully read in C138 section 4 and C139 section 2.2, not their spherical field formulas. Equivalently this paragraph specifies the usual normalization construction for a reduced analytic curve. No global finite covering degree for either coordinate projection is assumed.

At a singular point the normalization distinguishes different branches. The theorem below concerns the component carrying the actual germ, not every determinant component and not arbitrary branch switches at a crossing.

## 4. Exact logarithmic lifting theorem

### Statement

On the connected normalization S of the above component C, the meromorphic function

    R=4pi (V o nu)/(H o nu)

extends to a holomorphic function everywhere and satisfies

    exp R=P o nu,
    V o nu=(H o nu)R/(4pi),
    V# o nu=(H# o nu)R/(4pi).                            (7)

Consequently s->(nu(s),R(s)) is a holomorphic lift into the logarithm cover {((z,w),ell):exp ell=P(z,w)} on which BOTH actual phase fields vanish. It agrees with the original physical branch on the starting wall arc. There is no loss of phase or amplitude and no substitution of D=0 for U=U#=0.

### Proof

The quotient defining R is meromorphic on the nonsingular Riemann surface S, because H o nu is holomorphic and not identically zero. Its zeros form a discrete set Z. On a starting open part of the lifted actual wall germ, H is nonzero and (1) gives R=L exactly. Thus exp R=P o nu there.

The complement S\Z is connected: a path in connected S can be locally detoured around the finitely many points of Z it meets on a compact subpath. On S\Z the two sides exp R and P o nu are holomorphic. The identity theorem therefore proves their equality throughout S\Z.

Fix any t0 in Z. In a local coordinate t at t0, R is meromorphic. On the punctured disk differentiate exp R=P o nu and divide by the nonzero right side:

    R'(t)=(P o nu)'(t)/(P o nu)(t).                     (8)

The right side is holomorphic through t0 because P has no zero anywhere in Omega. If R had a pole of order m>=1, its derivative would have a pole of order m+1 with nonzero leading coefficient, contradicting (8). Thus R has no pole and extends holomorphically. This argument works at every point of Z. The exponential identity extends by continuity.

The second identity in (7) holds where H is nonzero and extends holomorphically. The determinant equation D o nu=0 gives the third identity there, and it too extends across Z. Substituting these identities into (1) and its # companion with ell=R proves both zero equations on the lifted entire S. At the original arc R=L, so this is the actual lift, not a different deck chosen afterward. QED.

This is the additional step missing from a determinant-only argument. It uses an actual common-zero germ, properness of D, nonvanishing of H on that germ, the identity exp R=P, and pole removal on the normalization. Without those hypotheses a component of D=0 need not represent an actual zero field.

## 5. Consequences and exact end control

Every closed loop in S has zero winding of P o nu, since R is its global logarithm. Thus

    wind(z-a0)+wind(w-conjugate(a0))=0.                 (9)

This recovers the earlier homology restriction for a canonically constructed full curve component, rather than assuming an unspecified legal zero-continuation surface. The physical wall loop has winding (1,-1), which is allowed.

In addition, singularities of the determinant curve and zeros of H in the INTERIOR of Omega do not terminate the actual lift. The normalization is proper over compact ambient subsets, and R is holomorphic there, so no sequence can escape through infinitely many logarithmic decks while its base stays in a compact subset of Omega. This does not say that a coordinate projection is proper or has finitely many global sheets.

The meromorphic-end exclusion in M_ZERO_CURVE_HOMOLOGY_003.md now applies to S: a punctured-disk end wholly in Omega with meromorphic z,w and at least one pole would have negative winding sum. A removable coordinate cannot limit into the inner material or its boundary, by continuity and the open mapping theorem. Hence such an end contradicts (9).

No conclusion here permits passage across (Gamma_- x G*) union (G x Gamma_-*). P may remain nonzero there, but V is only proved holomorphic on Omega; the preceding pole argument is not a continuation theorem for V through its source boundary. Ends at characteristic infinity also need not be meromorphic punctures.

## 6. First unpaid implication toward complete N2

**The actual single-source two-wall geometry forces the now legally lifted full zero component to have a controlled end or a boundary constraint incompatible with (7)-(9).**

The circle domain model zw=R0² restricted to |z|>a,|w|>a has two finite characteristic boundary ends and satisfies (9). It demonstrates why the lifting theorem alone does not furnish this implication. It is a domain model, not a same-data construction. No claim about a full nonnested system is made.

## 7. Dependencies, source reading and reproduction

Bearing current proofs: I/INTERFACE_CHECK.md and I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md, both fully read; the original source/far-field normalization; the exact outer pairing (6), rederived here; the curve constructions from fully read C138/C139. DLMF primary source: https://dlmf.nist.gov/10.17.E3 and §10.17(iii), fixed nu=0, positive real argument. The real return is runtime/M_log_lift_DLMF_004.json. Native theorem search was performed for the curve/logarithm step; its normal-family results are not imported.

Reproduce (4) from the actual compact source and the displayed J0 asymptotic, isolate all four frequencies in (5), normalize only the component containing the original wall germ, and use the differentiated exponential identity (8) at each zero of H. No numerical certificate, arbitrary incidence, inner-wall analyticity, uniform spectral inverse, or omitted resonant mode is used.

Status: author derivation, independently unreviewed. Original CB2D and complete N2/X2 remain UNRESOLVED; whole-problem verification remains NOT_COVERED.
