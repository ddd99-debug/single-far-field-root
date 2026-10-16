# M / R002 / rational exterior maps: remove the finite-Laurent restriction

RH_MODE=RETHLAS_ONLY. Exact scoped author theorem, not COMPLETE N2. This strengthens M007 by allowing an arbitrary rational exterior conformal map with any finite collection of interior poles. The earlier proof is preserved unchanged.

## Statement

Assume an original strict nested equal-data pair, with the same preselected k,d and coefficient-one plane wave. Suppose explicitly that the exterior conformal map f from {|zeta|>1} onto G_+ is rational on the sphere, normalized f(zeta)=a zeta+b+O(1/zeta), a>0, and extends regularly and injectively across the unit circle. Then the inverse exterior coordinate f^(-1) extends holomorphically, injectively and without zeros to all finite points of G_-, and has its original simple pole at infinity.

No rationality assumption is made on the inner wall. Rationality of the OUTER exterior map is an added scope hypothesis, not inferred from smoothness or from the analytic outer-wall reduction. For an affine f the conclusion is automatic; the theorem does not claim a contradiction in that case.

## Complete proof

Put z(zeta)=f(zeta) and w(zeta)=conjugate(f(1/conjugate(zeta))). These are rational maps. Every pole of f except infinity lies strictly inside the unit circle. Therefore w has a simple pole at zero, and all its other poles, if any, lie outside the closed unit disk, possibly at infinity. On |zeta|=1 the two coordinates are the actual physical outer wall and its conjugate. For |zeta|>1, z is finite and in G_+; for 0<|zeta|<1, w is finite and in G_+*.

Let O consist of parameter points where both coordinates are finite and belong to G_- and G_-*, and let O0 be its component containing the unit circle. Strict nesting supplies a whole collar of that circle. Composing the SAME actual source functions V,H of M004 with (z,w), the nonzero physical source pairing ensures that h=H(z,w) is not identically zero on O0. The actual zero-wall identity initially gives

    exp(4pi v/h)=(z-a0)(w-conjugate(a0))=:P0.

The quotient is meromorphic on O0. The identity theorem off its discrete poles, followed by R'=P0'/P0 at each candidate pole, gives a global holomorphic logarithm R of P0 on O0. Thus every parameter loop in O0 has winding zero for P0. This is the paid actual-source step; rational geometry alone would not supply it.

Now set Hbase=G_-* union {infinity} on the sphere, T=w^(-1)(Hbase), and let T0 be the component containing zero. It contains the closed unit disk and a collar, since w is the reflected exterior conformal map there.

We claim T0 contains neither infinity nor any pole of w other than zero. Suppose first it contains a finite pole xi of w with |xi|>1. Choose a path in T0 from the unit circle to near xi, avoiding the finitely many poles and infinity. Take the last unit-circle crossing. On the remaining segment z is in G_+ subset G_-, and w is in G_-*. Thus the segment belongs to O0. A sufficiently small punctured disk about xi is entirely in O: w tends to infinity and z tends to the finite value f(xi) in G_+. It therefore belongs to O0. Around a small positive circle, P0 has winding minus the pole order of w, since f(xi)-a0 is nonzero. This contradicts the logarithm.

If infinity belongs to T0, use the same last-crossing path to large modulus. Since w(infinity) belongs to Hbase, either it is a pole or it is a finite point of G_-*. In the first case, w has some pole order N>=1 at infinity and P0 has growth order 1+N. In the second, w tends to a finite value different from conjugate(a0), and P0 has growth order one. In either case an entire sufficiently large exterior disk belongs to O0, and a large positive circle gives nonzero winding, again impossible. This proves the claim.

The rational restriction w:T0->Hbase is proper. For compact K in Hbase its full inverse image in the sphere is compact and lies in T; intersection with the component T0 is closed in that compact set. The map is open and its proper image is closed, hence it is onto connected Hbase. Its finite degree, counted with local multiplicity, is constant by the local polynomial root-counting argument. Above the target infinity, the only point of T0 is zero, which is a simple pole. The degree is therefore one. Thus w:T0->Hbase is biholomorphic, with inverse g.

For finite z in G_-, define

    Psi(z)=1/conjugate(g(conjugate(z))).

The inverse g never takes the value zero at a finite target, and never takes infinity anywhere because infinity is not in T0. Hence Psi is finite, holomorphic and nonzero on all finite G_-. It is injective. The reflection identity shows that Psi=f^(-1) on G_+, and the simple pole at infinity follows from the simple pole of w at zero. QED.

## Scope, dependencies and first unpaid line

The source representation, strict actual pairing and quotient pole removal are the same proved steps as M004/M007. The remaining argument is a finite rational covering calculation supplied in full. This result removes the finite-Laurent assumption from M007; it does not remove rationality. It does not claim that all critical values on all rational sheets lie inside the inner material. Only the sheet containing zero has been shown to have degree one over the inner exterior.

For a general analytic exterior map, reflected continuation may have nonisolated singularities or a natural boundary. The finite proper covering argument is unavailable. Even in this rational class, a univalent extension of the exterior coordinate through G_- is consistent with many strictly nested geometries. The first unpaid step remains an exclusion of their actual full fixed-source compatibility, not a missing pole count.

This is a necessary restriction on the same physical objects, not an auxiliary illumination or a counterexample search. No literature novelty is asserted. Native retrieval for the rational-cover claim was already recorded in M_rational_native_search_007.json and supplied no theorem imported here. Independent review remains pending; original target UNRESOLVED, whole-problem verifier NOT_COVERED.

