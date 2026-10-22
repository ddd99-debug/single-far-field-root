# Author audit of the complete U1 interface

This is an AUTHOR self-audit, not an independent review or a native verdict.
It accompanies author_theorem.md as one complete proof attempt. No claim
in this audit is promoted to a fact. Direct native predecessors: none.

1. The statement fixes k and a nonzero epsilon, retains both entire local
   fluid halves and their actual overlap, and assumes zero values only
   on the two external negative halves. The internal positive zero
   conditions are never used in Sections 2-8. The conclusion is exactly
   the linear extension interface, with N=10 throughout.

2. Q in (2.1) is the genuine two-characteristic complexification of Re W,
   not W itself. Its second term uses H_m^*(Xi). On the physical slice
   it has the correct conjugation. Termwise mixed differentiation shifts
   m to m-1 with coefficient -K, retaining the complete Helmholtz PDE.

3. All four wall charts are included. The negative horizontal chart
   uses arg Z near pi and arg Xi near -pi; the negative vertical chart
   uses -pi/2 and pi/2. These directions are strictly within the original
   S and S^*. Their complex boxes have radius proportional to r, with
   a fixed positive exponent margin. The normal denominator is
   a sin(a tau), with modulus comparable to r, not an oscillating q.

4. Complex contraction proves both holomorphic charts and the scaled
   bound C|epsilon|r^-2 exp(-b_0/sqrt(r)). It also proves the normal
   denominator remains comparable to r on the actual graph. The
   constant b_0 is allowed to be smaller than the sharp axis exponent;
   no later sharp weighted conclusion is inferred from b_0.

5. The finite jet estimate on the curved domains is obtained from
   smooth extensions only for Taylor's theorem. Those arbitrary smooth
   extensions do not solve Helmholtz and are not used anywhere as
   solutions or as Volterra inputs. Actual analytic continuation is
   subsequently constructed from the PDE and boundary data.

6. The scaled operator was independently recomputed from
   partial_x=r^-1(partial_xi-G'partial_nu),
   partial_y=r^-1 partial_nu. It contains the mixed derivative,
   the full coefficient 1+(G')^2, the first-order term -G''partial_nu,
   and exactly (kr)^2. Its matrix has determinant one. The vertical
   chart gives the same operator by interchanging physical coordinates.

7. The boundary trace of w=v-A is b_r=-A on the true wall. Since
   A=xy A_1, b_r has an exponentially small analytic norm in the
   fixed scaled disk. The lift B_r=b_r(xi) pays this nonzero trace;
   Y_r=W_r-B_r has zero trace and exact source
   -b_r''-(kr)^2 b_r. No zero-trace estimate is misapplied to W_r.

8. The low scaled H1 norm is r^11: each physical derivative of w
   comes with a factor r under the chart, and the scaled integration
   domain is fixed. All derivatives of the analytic forcing have a
   common factorial bound with the same r^11 amplitude. Constants
   affecting radius do not depend on the amplitude or on the fields.

9. The CDN estimate is specialized to scalar Dirichlet, with fixed
   domains. A flat half-space Fourier estimate plus small principal
   perturbation proves the uniform low-order estimate. The lower
   terms are bounded in H1, not discarded. Tangential derivatives
   preserve the zero trace. The inverse normal coefficient and
   coefficient moduli are uniformly controlled. The cited continuous
   dependence therefore does not hide an r-dependent analytic radius.

10. H^(p+2) estimates and fixed H2 embedding give factorial pointwise
    estimates up to the regular boundary. Taylor's remainder along
    segments in the upper half-box identifies the extension with the
    original function. The equation extends as an analytic identity,
    so the new field solves the same physical Euclidean operator.

11. Ordinary balls can have overlaps requiring extra topology checks.
    The proof instead uses rectangles in the common physical graph
    coordinates. Every nonempty same-wall overlap is connected and
    contains a fluid strip. The two negative-wall rectangle families
    are disjoint. A negative horizontal rectangle cannot reach the
    other original fluid half; the corresponding vertical assertion
    is checked from flatness. This establishes one field across every
    scale, rather than a collection of locally chosen reflections.

12. The sector inclusion uses a fixed angle selected below the uniform
    rectangle width. It is paid with explicit graph-to-axis estimates.
    The construction includes an angular surplus S_(2delta), making
    the remainder uniform on all smaller closed subsectors of S_delta.

13. The complete radial inverse is proved on C([0,R_0]) for every
    closed ray segment. The kernels have removable endpoints, and
    boundedness justifies Fubini. The beta identity (5.4) and finite
    telescoping sum (5.5) cancel the exact kernels. No unknown
    function is replaced by a polynomial, and no formal-series
    injectivity is asserted. A bounded Volterra Neumann series gives
    the second inverse identity as well.

14. Harmonic reduction needs only the bounded endpoint values and
    controlled first two derivatives already supplied. The exceptional
    m=0 integration-by-parts endpoint is retained. The cancellation
    of the -4K term is exact. All radial segments are taken only after
    the physical sector extension has been obtained.

15. The potential is normalized using an actual common radial limit.
    D_x-iD_y=O(r^10) has a primitive; angular arcs have integral
    O(r^11), so the normalization is consistent across the sector.
    F_A(0)=0 is permitted because A(0)=0. This does not imply any
    convergence of the full Taylor series of F at the puncture.

16. Product-domain convergence uses both independent arguments and
    both radial primitives. On the physical slice the complete
    Volterra inverse proves equality to vtilde. Cauchy disks of radius
    proportional to r lie in slightly larger product subsectors;
    they give all pure and mixed derivative bounds through order two.
    The lower bounds |Z|,|Xi|>=r/2 prevent any unrecorded loss there.

17. For the positive wall branches, the sharp envelope is estimated
    directly from the known exponentials and full Q series on the
    exponentially narrow normal disk. The exponent shift is
    O(|epsilon|r^-5/2 E), tending uniformly to zero. This preserves
    the same b on the closed right half-disk. It is not an analytic
    continuation of a real-ray error estimate for the unknown field.

18. The points (i tau,-i tau) sweep [0,pi] x [-pi,0] in arguments,
    and the horizontal points (tau,tau) sweep the common right-half
    argument interval. The chosen S_delta and S_delta^* provide the
    required margin. Every |s|<=2 shifted point lies in the stated
    product domain for small r. Both actual negative physical axes
    and their own wall segments are explicitly included.

19. At tau=ir the vertical positive-branch characteristic pair is
    (-r,r), whereas the negative horizontal physical pair is
    (-r,-r). At tau=-ir the positive-branch pair is (r,-r).
    These are not substituted for one another. A later nonlinear
    identity must carry both kinds of values separately.

20. The flat rotated-mode countercheck and the k=0 example do not
    refute this collar theorem. They refute stronger conclusions
    that were not used: transporting arbitrary real-ray exponential
    errors, deleting unknown flat solutions, or asserting a full-disk
    analytic vertex. The nonlinear obstruction and original target
    remain open at the end of this bounded assignment.

Author result: no substantive gap identified in this complete unit
after the checks above. This is an unverified proof attempt. The next
action is an independent whole-result review and only a later expressly
assigned verifier gate; no gate was used or requested in this round.
