# M / R002 / an actual-source focal restriction for a nested ellipse

RH_MODE=RETHLAS_ONLY. Complete scoped author theorem; independently unreviewed. This is a global necessary restriction for a subclass of the original nested problem, not COMPLETE N2 and not the general target. No claimed novelty against the full literature. It uses the original unit plane wave, both actual phases, all original walls and all resonant modes.

## Statement and hypotheses

Fix any preselected k>0 and d in S1, with p(x)=exp(ik d.x) of coefficient exactly one. Let D_- be any legal smooth Jordan material with closure strictly inside D_+. Suppose D_+ is the interior of a noncircular ellipse, and the two obstacles have the same complete complex far field for this p and k. Then BOTH foci of the ellipse belong to closure(D_-).

Equivalently, the entire class of such strictly nested pairs for which at least one ellipse focus lies in the open exterior of D_- cannot have equal data. No regularity of the inner wall beyond the original C-infinity assumptions is added. A focus on the inner boundary is not excluded by the theorem.

All positions and orientations are allowed. Rigidly rotate and translate coordinates with the incident wave transformed exactly; the source then has the same unit amplitude and an overall unit complex phase from translation. The proof below uses only that nonzero fixed unit incoming plane wave. Alternatively retain that phase explicitly in V. Write the ellipse in these coordinates as x^2/a^2+y^2/b^2=1, a>b>0, and let

    A=(a+b)/2, B=(a-b)/2, c=2 sqrt(A B)=sqrt(a^2-b^2).

The foci are c and -c on the real axis. Put G=C\closure(D_-), G*={conjugate(z):z in G}, Omega=G x G*. Choose any a0 in D_- and use the actual inner field and actual density as in M_GLOBAL_LOG_LIFT_004.md.

## Dependencies and exact use

1. The original Rellich/source interface: equal data implies U_-=U_+ in the exterior of D_+, and therefore U_- vanishes on the complete ellipse, by smooth traces from its neighborhood. All of this neighborhood is in G because of strict nesting.
2. I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md, fully read: on the logarithm cover of Omega the ACTUAL field has U=V-H L/(4 pi), exp L=P=(z-a0)(w-conjugate(a0)); V is single-valued holomorphic on Omega and H is entire. Its conjugate physical phase has the same L and V#,H#. This is the complete source representation, not a logarithm-eliminated necessary condition.
3. The actual pairing integral_Gamma+ q_+ conjugate(H) ds=-||F||_2^2/(2 pi)<0. The proof is the J0 angular integral and Fubini, displayed in M004 section 3. F is nonzero because otherwise outgoing uniqueness gives s=0 and p cannot vanish on the wall.
4. Elementary identity theorem, meromorphic pole differentiation, path lifting for the explicit rational degree-two map below. The needed covering assertion is proved below. No global normalization theorem, properness of a coordinate projection, or the determinant-properness lemma of M004 is needed for this special parametrized curve.

## 1. The explicit complex ellipse and the actual zero lift

Its parametrization is

    z(zet)=A zet+B/zet,  w(zet)=B zet+A/zet,  zet in C*.

For |zet|=1, w=conjugate(z) and this is precisely the physical ellipse. Let

    O={zet in C*: z(zet) in G, w(zet) in G*},

and let O0 be its connected component containing the unit circle. Such a component contains the entire circle: the circle is connected, and strict nesting gives a neighborhood of it in O.

On O0 the compositions v=V(z,w), h=H(z,w), v#=V#(z,w), h#=H#(z,w) are holomorphic and P0=(z-a0)(w-conjugate(a0)) is nowhere zero. By dependency 3, h is not identically zero on the unit circle. Choose a small arc on which h is nonzero. The actual physical zero condition and its complex conjugate extend holomorphically from this arc to its complex neighborhood with the physical logarithm L. There,

    v=h L/(4 pi), v#=h# L/(4 pi).

It follows by the identity theorem on connected O0 that v h#-v# h=0 identically. Define the meromorphic function R=4 pi v/h. Near the starting arc exp R=P0. The complement of the discrete zeros of h in connected O0 is connected; detour a compact path around the finitely many zeros it meets. The identity theorem gives exp R=P0 on that complement. Near each zero of h,

    R'=P0'/P0.

The right side is holomorphic; a pole of R would give a pole of its derivative. Thus R has no poles, is holomorphic throughout O0, and exp R=P0 everywhere. The determinant identity also gives v#=h# R/(4 pi), including all zeros of h by continuity. Consequently both ACTUAL phases vanish on this lift and

    (1/(2 pi i)) integral_loop dP0/P0=0                (1)

for every closed loop in O0. This step retains the original exponential relation and source amplitude; it does not assert that every determinant zero is an actual field zero.

## 2. A focus in G forces a forbidden end into O0

Assume at least one focus, say c or -c, is outside closure(D_-). Since the foci are real, it also lies in G*. Consider the rational map on the Riemann sphere

    f(zet)=B zet+A/zet.

It has degree two, distinct simple poles at 0 and infinity, critical points zet=+/-sqrt(A/B), and corresponding critical values +/-c. Let Hbase=G* union {infinity}, an open connected domain of the sphere. At least one critical value belongs to Hbase.

We prove that T=f^-1(Hbase) is connected. Remove from Hbase the critical values which it contains. The remaining base is path connected. Every component of its preimage is an unbranched covering of it: a path lifts by the locally invertible quadratic roots, and the lift cannot terminate over a compact base subpath because the sphere map is proper. Thus each component contains some preimage of a chosen regular base point. A small circle around an included critical value has the two roots interchanged: explicitly the roots of B zet^2-w zet+A=0 contain sqrt(w^2-4 A B), which changes sign once around that simple zero. Join this small circle to the chosen regular base point by a path avoiding the critical values. Its monodromy interchanges the two points of the fiber. They therefore belong to the same component; every component meets that fiber, so there is only one. Adding the removed critical preimages preserves connectedness. This proves the assertion without an unproved global covering hypothesis on an arbitrary curve.

T contains the entire unit circle (its image is the physical ellipse outside the inner wall), as well as 0 and infinity. Removing these two isolated points leaves a connected open surface. Therefore choose a finite path in T\{0,infinity} from the unit circle to a point of arbitrarily large modulus. A compact path can be chosen piecewise smooth. Take the last parameter on this path at which its modulus is one. Its remaining part has modulus greater than one and still lies in T.

For |zet|>1, z(zet)=A zet+B/zet belongs to the exterior of the physical ellipse. Here is a direct verification: z maps the exterior unit disk conformally onto that exterior. Its derivative A-B/zet^2 is nonzero there. If z(zet1)=z(zet2), then either zet1=zet2 or zet1 zet2=B/A<1; the second option is impossible when both moduli exceed one. Its boundary image is the ellipse and it tends to infinity at infinity, so its image is the exterior component, by this injectivity and the quadratic inverse (equivalently the winding number of the boundary). Since closure(D_-) is strictly inside the ellipse, this image is contained in G.

On the final segment of the path, w=f(zet) is in G* by its construction and z is in G by the preceding paragraph. Thus this final segment is in O and starts on the unit circle; it is in O0. For some Rlarge, every |zet|>Rlarge is in O, because both z and w tend to infinity there and the inner material is bounded. Choose the path endpoint in this connected exterior disk. Hence the ENTIRE punctured neighborhood |zet|>Rlarge is contained in O0.

## 3. Contradiction from the actual logarithm

For a sufficiently large circle |zet|=R in O0, each of z(zet)-a0 and w(zet)-conjugate(a0) winds once about zero. Indeed their leading terms are respectively A zet and B zet; the remaining terms are smaller on a large circle, so a straight-line homotopy through nonzero values gives these winding numbers. Therefore

    (1/(2 pi i)) integral_|zet|=R dP0/P0=1+1=2.

This contradicts (1). Thus neither focus can lie in the open exterior G, and both belong to closure(D_-). QED for the stated subclass restriction.

## 4. Scope and exact method boundary

If both foci lie in closure(D_-), the branch values used in section 2 are absent from Hbase; the monodromy interchange argument is unavailable. The preimage can split into two components. The physical-wall component can have only finite characteristic source-boundary ends, for which the actual representation is not proved to continue across the inner source. This is not a defect patched by assuming the inner wall analytic: that is not an original hypothesis and would not by itself identify the branches across source jumps.

For illustration of the geometric obstruction only, if c<b one can choose a circular inner material with radius r satisfying c<r<b. The annular physical portion of the complex ellipse can be separated from infinity by the forbidden set w^-1(closure(D_-)). This illustrates the continuation-domain blockage, not same far fields or a physical counterexample. No parameter search or alternative physical illumination is used.

The proof does not exclude all strictly nested ellipses, arbitrary analytic outer walls, general smooth outer walls, or any full nonnested switching graph. It introduces no outer-wall analytic reduction beyond the exactly stated ellipse class. It uses the actual source, not an invented holomorphic physical U(z), and no radial deck loop is identified with the physical Jordan loop.

First unpaid implication toward the original target: the complete actual single-plane-source comparison geometry must still exclude a two-wall component that terminates only at the characteristic inner-source boundary, and its full nonnested analogue. This result closes only the focus-outside-inner-material subclass of that implication.

## 5. Reproduction and status

Reproduce the two rational maps, differentiate to get the branch values, verify the explicit quadratic-root interchange, use the last unit-circle crossing to keep z in the actual exterior, and compute the two winding numbers. Independently reproduce the actual-source exponential lift in section 1 from the listed full source proof. No computation, numerical residual, finite Fourier truncation, nonresonance or spectral simplicity is used.

Status: complete scoped author proof, awaiting independent checking. Original CB2D target UNRESOLVED. Whole-problem verify_proof_service NOT_COVERED. No claim of RETHLAS_VERIFIED or HORIZON_LEAN_VERIFIED.
