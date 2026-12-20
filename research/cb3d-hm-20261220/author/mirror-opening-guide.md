# Guide to the narrow-opening result

Author mathematics. The independent verification scope is determined only by the separate native receipt, if any. These arguments are not formalized in Lean. They do not solve unrestricted CB.

## Main claims and reading order

1. [The narrow-opening proof](mirror-opening.md) is self-contained. Read §§1–7 for the physical mirror theorem, which needs no bound on either graph height, its derivatives or any size of the back of the material. The complete projected inner graph must fit into a disk of absolute sufficiently small $kR$ and the plane outside the projected graph must be visible. The disk need not be a physical rim. The opening may be noncircular or disconnected, and the incident plane is parallel to the mirror. Section 8 extends the chamber geometry with a separate horizontal condition. Section 9 treats overhanging material by two explicit alternatives (V19) and (V20).
2. [The two-body theorem](mirror-two-graphs.md) removes the assumption that the materials are related by reflection. It uses two smooth true graph domains facing opposite ways on a common **planar footprint**, with the whole complementary plane in the unbounded common fluid. The graphs, hidden walls and remainders of the materials may differ. Its proof needs §§1–7 and the finite-shift argument (V21)–(V22) of §9 of the opening proof. Both real and complex pressure and value jumps of the possible hidden branches must be kept, as in (X2)–(X4).
3. [Inclined incidence](mirror-oblique-incidence.md) extends that two-body theorem to fixed directions away from the plane normal, without either height bound. It needs the preceding two proofs. Its §5 gives a different estimate for all directions, including normal incidence, with the height bound only on the material parts removed from the two assigned halves. The sections over the remaining hidden apertures can still have arbitrary depth in the graph class.
4. [The legal overhang countertest](mirror-opening-countertest.md) has true materials and an exact estimate for the **comparison** pressure. It disproves an unrestricted use of one separate oscillatory average. It is not a physical equality example.

The earlier files beginning with mirror-cylinder document the route through the odd sector, the separate zero-order estimate and the first depth-independent proof. They are not mathematical prerequisites of the standalone proof. The example in the last paragraph of the two-body theorem cites one of them only for a convenient completion of the geometry.

## Load-bearing checks

* Verify the sign of the compact source in (V4) with the physical fundamental solution $e^{i|X|}/(4\pi |X|)$ and the trace derivative convention of (V2). The plus sign in $I+A_\pm$ in (V17) is essential. The real comparison equation on the exterior cylinder does not change the incident or outgoing test.
* In (V9) the complete angular sum, including order zero, must have constants uniform as $\epsilon$ tends to zero. The artificial cylinder has a factor-two radial separation from all true compact sources. In (X3) the derivative of the test against the hidden value jump needs (X4), not merely the $H^1$ bound.
* The pressure estimate (V16) uses the same physical and comparison wall on each strip **away from the cut**. The local factor $m_I$ has to be retained when propagating to (V17). The error is a small function plus $A_\pm$ applied to another small function. An unrestricted small bound on each unit interval would accumulate over arbitrary heights.
* In (V18) both positive-resolvent bounds must be independent of $\int n$, which is finite for each candidate without a uniform upper bound. In the nonsymmetric pair the monotonicity proof using reflection at the midpoint does not apply. The actual proof uses (V21) on the two separate ordered rays.
* In the inclined proof, the jump at large $t$ has a rotating phase. The real part is not globally positive. Equations (Y4)–(Y8) concern a supporting plane and a local sphere in scaled coordinates. The two physical copies in the overlap are counted separately, and reflection into the free half-ball bounds their total contribution with multiplicity at most two.

The proof does not allow an unrestricted footprint, arbitrary unrelated projections, a hidden complementary plane, or general nested obstacles lacking the two prescribed graph domains. In particular no reduction of full CB to this geometry is claimed.

