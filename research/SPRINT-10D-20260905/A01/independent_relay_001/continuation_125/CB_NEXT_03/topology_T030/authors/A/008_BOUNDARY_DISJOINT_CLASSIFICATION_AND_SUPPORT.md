# A008 — boundary-disjoint classification with arbitrary handles

Evidence: AUTHOR_RESEARCH. This independently completes ROOT's requested geometry test. It does not assert uniqueness in the remaining nested case. A separate source proof A009 does not need this classification.

## Statement and exact hypotheses

Let D1,D2 be nonempty bounded connected open materials in R3, with one-sided compact smooth connected boundaries Gamma1,Gamma2 and connected own exteriors Gj=R3\closure(Dj). If Gamma1 and Gamma2 are disjoint, precisely one of the following holds:

1. closure(D1) is contained in D2;
2. closure(D2) is contained in D1;
3. closure(D1) and closure(D2) are disjoint.

Arbitrary handles and nonconvex geometry are retained. No spherical topology, genus, knot type, Alexander duality, ambient isotopy or general-position perturbation is used.

For the actual same-coefficient-one-plane, same-far-field scattering pair, case3 is impossible. In case1, Omega=D2\closure(D1) is connected and

    support(W1-W2)=closure(Omega)=closure(D2)\D1.        (A8.1)

Case2 has the symmetric assertion. These are support/geometry conclusions; they do not exclude a hypothetical matched nested shell.

## Lemma1: classification

For either j, R3\Gammaj is exactly the disjoint union Dj union Gj. Both are connected by hypothesis, so they are its two connected components. This is enough for the argument; no separate genus-zero separation theorem is needed.

Since Gamma2 is connected and avoids Gamma1, it lies wholly in D1 or wholly in G1.

If Gamma2 lies in D1, the unbounded connected G1 avoids Gamma2. Hence G1 is contained in the unbounded component G2 of its complement. Thus D2 cannot meet G1. It also cannot contain a point of Gamma1, because D2 is open and any ball about that point meets G1, contrary to G1 subset G2. Therefore D2 is contained in D1. Together with Gamma2 subset D1 this gives closure(D2) subset D1.

If Gamma2 lies in G1, use connectedness of Gamma1 to place it wholly in D2 or wholly in G2. The former gives the reverse strict nesting by the same argument. In the latter case, Gamma2 avoids D1, so connected D1 lies wholly in D2 or wholly in G2. A point of Gamma1 belongs to the open G2; a sufficiently small ball about it meets D1 while remaining in G2. Therefore D1 meets G2 and must be wholly in G2. Adding Gamma1 subset G2 gives closure(D1) subset G2, namely disjoint material closures.

The alternatives are mutually exclusive for nonempty bounded materials. Their compact boundaries and the strict containments provide the positive gaps used below. No narrowing to ball-like objects occurred.

## Lemma2: connected common exterior for disjoint material closures

Assume case3. A sufficiently small outward normal collar of the compact smooth Gamma2 is disjoint from closure(D1). Its outer parallel surface Sigma_epsilon is connected and lies in G1 intersect G2. The collar map (y,t)->y+t nu2(y) is a diffeomorphism for sufficiently small |t|: the inverse-function theorem gives local invertibility, and compactness/embeddedness rule out distinct normal fibers meeting at arbitrarily small t. Choose epsilon smaller also than the positive material gap.

Any common-fluid point in this outer collar can first follow its own normal fiber outward to Sigma_epsilon. For a point outside the enlarged D2-plus-collar neighborhood, take a path to a common far point in connected G1. If the path enters the closed enlarged neighborhood, retain its segment before first contact and its segment after last contact, and replace the intervening part by a path on connected Sigma_epsilon. The first and last contacts lie on that outer parallel surface. The retained portions avoid D2, and the replacement lies in both true exteriors. If the path does not enter, no replacement is necessary.

Thus every point of G1 intersect G2 reaches a common far point inside that intersection. The common exterior is connected. This alters a path only, not either material or field, and does not presume a finite/transverse intersection arrangement.

## Lemma3: disjoint materials cannot be an actual same-plane pair

Equality of full far fields and the all-mode outgoing Rellich argument give U1=U2 on the connected common exterior of Lemma2. Because the material closures are disjoint, G1 union G2=R3. The two actual fields therefore glue on this open cover to an entire smooth Helmholtz field U, with U-p outgoing outside a containing ball. No field is evaluated in its own solid; at points excluded from G1 the true U2 is used, and conversely.

An entire homogeneous outgoing field is zero. One proof integrates its Helmholtz identity over a ball: the imaginary boundary flux is zero, while radiation gives k times the nonnegative full far-field L2 norm in the limit. Rellich and interior continuation then give zero. Hence U=p.

On Gamma1, the actual trace from G1 was zero. Continuity of the glued entire U forces p=0 there, impossible since |p|=1. This excludes case3. No freely chosen layer source or partial modal vanishing is used.

## Lemma4: the true shell is connected in strict nesting

Assume closure(D1) subset D2 and set Omega=D2\closure(D1). Take a sufficiently small INNER normal collar C of Gamma2; the strict gap puts all of C in G1. Since Gamma2 is connected, this collar is connected and contained in Omega.

For any x in Omega, choose a path in connected G1 from x to a point outside closure(D2). Before its first exit from D2 it stays in Omega. To reach Gamma2 it must first meet the inner collar C. The corresponding initial path segment connects x to C entirely in Omega. Thus every point of Omega joins the same connected collar, and Omega is connected. This proof uses the connected OWN exterior of the inner material and the connected ENTIRE outer boundary. It permits arbitrary handles in either material.

## Proof of the actual support identity

In strict nesting, the common exterior is G2, so the actual fields agree there. Inside D1 both mathematical zero extensions vanish. In the complete true shell Omega, V=W1-W2=U1. Actual-plane nontriviality and analyticity in connected G1 imply that U1 is not identically zero in any nonempty open subset of Omega. Therefore its support fills closure(Omega), while V is zero in G2 and D1. The positive nested gap supplies an inner and an outer shell collar, so closure(Omega)=closure(D2)\D1. This proves A8.1 and its connectedness by Lemma4.

The two actual normal sources q1 delta_Gamma1-q2 delta_Gamma2 remain. On the outer wall U1=0 follows from its smooth true-fluid trace and exterior equality with U2. No shell kernel is deleted and no claim of eigenvalue simplicity or uniform small-trace stability is made.

## Minimal dependencies and scope

Used: component definitions; path connectedness of connected open subsets of R3 and connected smooth surfaces; compact smooth normal collars; full outgoing uniqueness/Rellich; interior Helmholtz analyticity; actual nonzero plane; and the own-material zero-extension definition. A004/C033 are NOT needed for this boundary-disjoint proof. All of these elementary dependencies have their needed scopes/proofs stated above. No public theorem is imported.

This completes the boundary-disjoint part of the support classification independently of M004's shorter general source argument. It does not promote support connectedness to connectedness of its interior in the intersecting case, or to a physical regrouping. First unproved terminal arrow remains the full fixed-p compatibility of a nonzero compact defect, not the geometry classification proved here.
