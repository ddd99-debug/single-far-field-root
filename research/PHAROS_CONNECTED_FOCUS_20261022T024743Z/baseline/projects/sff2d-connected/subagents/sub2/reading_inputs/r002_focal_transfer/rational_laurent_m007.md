# M / R002 / global conformal-coordinate restriction forced by the actual source

RH_MODE=RETHLAS_ONLY. Scoped author theorem, not independently reviewed. This generalizes the mechanism behind M005 to finite Laurent exterior maps. It does not replace arbitrary smooth outer walls by that subclass and does not claim COMPLETE N2.

## Statement

Fix the original preselected k>0, d, and unit plane. Let closure(D_-) be strictly inside a legal outer material D_+, with equal complete complex far fields. Assume, explicitly for this scoped theorem, that the exterior conformal map of D_+ is

    f(zeta)=a zeta+b+sum_(j=1)^N c_j zeta^(-j),
    a>0, N>=1, c_N!=0,

and maps {|zeta|>1} conformally onto G_+, extending across the unit circle as an analytic regular Jordan parametrization. Then its inverse exterior coordinate f^(-1), originally defined on G_+, extends holomorphically and injectively to the entire actual G_-=C minus closure(D_-), and has its original simple pole at infinity. The extension takes values away from zero at every finite point.

This is an additional necessary constraint on the SAME two physical walls. An exterior conformal coordinate need not in general extend univalently through an arbitrary larger exterior G_-. No inner-wall analyticity, radiality, nonresonance or source freedom is introduced.

## Dependencies

Use only the actual source representation and strict nonzero source pairing from I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md and M004 sections 1 and 3. The exact one-variable quotient proof is restated below. No global determinant normalization, isolated-end theorem or 3D angular/radial formula is required. The rational-cover argument is supplied directly.

## 1. Actual complex wall and its zero-log obstruction

Put

    z(zeta)=f(zeta),
    w(zeta)=a/zeta+conjugate(b)+sum_(j=1)^N conjugate(c_j) zeta^j.

On |zeta|=1 these are the physical outer boundary and its conjugate. For |zeta|>1, z is in G_+ subset G_-; for 0<|zeta|<1, w is in G_+* subset G_-*. At infinity z has a simple pole and w has a pole of order N. At zero their pole orders are N and one, respectively.

Choose a0 in D_- and set O={zeta in C*: z(zeta) in G_-, w(zeta) in G_-*}. Let O0 be the connected component containing the unit circle. Strict nesting makes a whole collar of the circle available.

Composing the actual V,H with these maps gives holomorphic v,h on O0 and a nowhere-zero P0=(z-a0)(w-conjugate(a0)). The actual outer source pairing -||F||^2/(2pi) is strictly negative, so h is not identically zero on the circle. On a starting nonzero-h arc the physical field is zero and its actual logarithm gives v=h L/(4pi). Thus R=4pi v/h is meromorphic, exp R=P0 initially, and by the identity theorem the equality holds off its discrete possible poles throughout O0. The equation R'=P0'/P0 excludes every pole. Hence R is a global holomorphic logarithm of P0 on O0. The same determinant identity as in M005 retains the second physical phase as well.

In particular O0 cannot contain a full sufficiently large exterior disk: a large circle there would give winding 1+N for P0, whereas a global logarithm gives winding zero. This is an actual-source obstruction, not an inference from the parameter geometry alone.

## 2. The physical inverse sheet cannot reach the second pole

On the Riemann sphere consider the explicit rational map w and

    Hbase=G_-* union {infinity}, T=w^(-1)(Hbase).

Let T0 be the connected component containing zero. It contains the entire unit disk and circle: for nonzero |zeta|<1, w(zeta)=conjugate(f(1/conjugate(zeta))) is in the outer exterior, and zero maps to infinity. The collar of the unit circle lies in T by strict nesting.

If infinity were also in T0, choose a path in T0 minus {zero,infinity} from the unit circle to a point of sufficiently large modulus. Connected open Riemann surfaces remain path connected after deleting finitely many points. Take its last unit-circle crossing. Along the remaining part, |zeta|>1 makes z(zeta) lie in the actual exterior, while membership in T keeps w in the conjugate exterior. Thus this segment is in O0. For all sufficiently large |zeta|, both rational coordinates are outside the bounded inner material, so the entire exterior disk is in O and, by connectedness and this path, in O0. That contradicts section 1. Therefore infinity is not in T0.

## 3. Degree one gives the full univalent extension

The restriction w:T0->Hbase is a proper finite holomorphic map. Indeed w is a rational map on the compact sphere. For every compact K subset Hbase, w^(-1)(K) is compact and lies in T; intersection with the component T0 is closed in that preimage and therefore compact. Its image is open by the open mapping theorem and closed by properness, so it is all of connected Hbase.

The finite degree is constant on the base, counted with local multiplicities. To see this without an unstated projection theorem, over a small disk about any target point use its finitely many inverse neighborhoods and the elementary root-counting argument for the polynomial equation w(zeta)=value; the total count with multiplicity is unchanged as the value moves. Connectedness makes this integer global. Over infinity, the only points of the full rational fiber are zero (order one) and infinity (order N). Section 2 excludes the latter from T0. Therefore w:T0->Hbase has degree exactly one. Every fiber has one point of multiplicity one, so the map and its inverse g:Hbase->T0 are holomorphic and bijective.

For z in G_- define

    Psi(z)=1/conjugate(g(conjugate(z))).

The only zero of g is at the target infinity; no finite point of G_- gives a zero denominator. Hence Psi is holomorphic and nonzero at every finite exterior point, with a simple pole at infinity. It is injective because g, conjugation and inversion are injective. On G_+, the formula w(1/conjugate(zeta))=conjugate(f(zeta)) shows that g(conjugate(z))=1/conjugate(f^(-1)(z)), so Psi agrees with the original exterior coordinate. This proves the exact scoped theorem.

## 4. Relation to the ellipse and general scope

For a noncircular ellipse, N=1 and w is the degree-two map from M005. If either of its two branch values lies in G_-*, monodromy connects zero and infinity; section 2 forbids that. Thus both focus values must lie in closure(D_-), reproducing M005. For higher degree, it is the sheet containing zero which must have degree one over the entire inner exterior. A critical value belonging only to other sheets is not automatically excluded. No claim that every critical value must lie inside D_- is made.

The proof uses a rational global parameter map and its two poles. For a general analytic exterior conformal map with an infinite Laurent series, the reflected map may have finite continuation singularities or a natural boundary. The proper rational covering argument is then unavailable. For a general smooth wall even an analytic collar must first be supplied; the actual nested outer zero wall does supply such a collar, but not a rational map. Analytic approximation cannot replace that missing hypothesis while preserving the same data.

Even in the stated finite-Laurent class, univalent continuation of the exterior coordinate does not itself exclude a second actual zero wall. It supplies an additional geometric compatibility that a full-source proof would have to exploit. The first unpaid implication toward COMPLETE N2 remains an actual-source exclusion of the surviving finite characteristic boundary configurations.

## Reproducibility and status

Check the two pole orders, the physical reflection identity on and inside the unit circle, the last-crossing argument, the nonzero winding 1+N, and the proper degree-one inverse construction. Rebuild the actual source quotient before using the winding restriction. No formal/numerical certificate or literature novelty is claimed. Original target UNRESOLVED; whole-problem verifier NOT_COVERED.
