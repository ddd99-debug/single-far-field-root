# Independent check of the explicit thickening geometry

The child agent /root/finite_span_attack/green_geometry_check independently checked the F/q construction in SCREEN_THICKENING_BRIDGE.md. This is a mathematical cross-check, not a native verifier result.

With 0<alpha_i<pi and disjoint CLOSED geodesic disks, the construction passes. Compactness gives a regular collar |F|<=epsilon_0 and m>0 with |grad_(S^2) F|>=m there. Choose eta small enough that b eta<epsilon_0, eta<1/2, and both windows contain a point with F<-b eta.

On the boundary, r!=R gives the nonzero radial derivative. At an aperture cap r=R,F=-b eta the Euclidean angular gradient is

    -2R eta q'(b) grad_(S^2) F,

which is nonzero. The square root appearing in the radial endpoint formula therefore does not signal a singularity of the actual surface. At the original rims F=0, the boundary radii R plus or minus R eta have a nonzero radial derivative despite q being flat at zero.

Regularity of the zero level proves closure(D_eta)={H_eta<=0}. The gradient flow grad F/|grad F|^2 in the negative collar has length at most b eta/m before reaching F=0. Hence the physical distance to the screen is at most R eta(1+b/m).

For small eta the free angular sets F<-b eta are exactly two disks inside the original windows. In geodesic polar coordinates about a window center, the radial derivative of F on its rim is sin(alpha_i) f_j>0. The implicit function theorem uniformly around that circle gives the shrunken disk boundary as a smooth radial graph. The resulting twice-punctured shell is a rounded thickening of an annulus; its exterior connectivity follows directly from the radial interval argument.

The necessary qualification is strict separation of the CLOSED disks. Merely disjoint open disks may have tangent rims. At tangency grad F vanishes; for equal-radius tangent caps the product along an inward geodesic has the form

    F=-sin(alpha)^2 s^2+O(s^3).

The collar F>-b eta may then intrude a distance of order sqrt(eta), rather than eta. The hypotheses of the phase author's fixed separated windows and of the independent bridge explicitly exclude this case.

No geometry defect was identified under the stated separated-rim hypotheses.
