# Exact predecessor gate for the unchanged B004 sphere seam

AUTHOR_RESEARCH. No old verdict is a premise. This is a targeted comparison, not a claim of corpus or world novelty.

Put h=2 sqrt(2), R=4, gamma(phi)=(h cos(phi),h sin(phi),0). On a whole neighborhood of this circle, B004 is unchanged from the two spheres with centers c1=h e3 and c2=-h e3. Indeed h>5/2, the original radial shear is zero for r>=5/2, and the B004 perturbation is supported in 1/2<r^2<3/2.

The actual outward normals are n1=(e_r-e3)/sqrt(2) and n2=(e_r+e3)/sqrt(2). Their dot product is zero. With arclength s=h phi and tangent t=e_phi, n1'=t/(sqrt(2)h), so tau=<n1',n2>=0. In the actual normal tube gamma+X n1+Y n2 the first spherical wall is exactly

8X+X^2+Y^2=0,

and the second is 8Y+X^2+Y^2=0. Thus a2=b2=-1/8, a3=b3=0, delta=a3-b3=0. These are actual outward-frame coefficients, not a gauge-selected twist.

The exterior of both spheres near the seam is accessible from infinity: increase r at fixed z and azimuth. Starting with r>5/2 outside both spheres, both defining functions r^2+(z +/- h)^2-16 increase strictly along this path. No modified cap can be met because its horizontal radius is below 5/2. Thus a genuine open common quadrant along any sufficiently short seam arc belongs to E, the actual unbounded common fluid.

The checked scopes are:

| Source | Exact substitution and outcome |
| --- | --- |
| C033_COMPLETE, assertions 1–3 and complete proof | Transverse exposed circle, constant rational angle pi/2. No common exposed patch or exposed parallel contact. These necessary tests are satisfied, and are not a matching sufficiency statement. |
| C074 req2 statement, corpus d37d0fc8073f8cb95fac12877d0bbdbd2bb6eba9 | The period balance explicitly requires tau nowhere zero. Here tau=0 everywhere. Its torus application is a different geometry. No division by tau is licensed. |
| C075 base statement, corpus 6557708db96a1c401031710545dca2c5b8777e29 | The full formal recurrence applies as a METHOD. Its first orthogonal identity is 0=(n+1)delta A=0 here; its flat-twist requirement delta flat is satisfied. Its explicit nonorthogonal exclusions have sector pi/3 or 2pi/3 and different wall jets. |
| C075 req2 statement, corpus 7b1978766a279f083bd5edcaea89d39321ae6196 | All later forcing conditions must still be evaluated. The finite-order-twist-zero classification excludes identically flat twist; the explicit ninth-wall germ has tau=s, delta=1/6 and a straight edge, unlike this circle. |
| T027 candidate001 STATEMENT, GEOMETRY, PROOF, read FULL | T1 requires the precise inverse-parabolic faces |X|=1+/-mu under a similarity; these are NOT the spherical faces of B004. T2–T3 are not imported as a theorem for B004. The complete proof supplies an already used finite mixed-potential compatibility method, which is separately evaluated in B2_003. |

One invariant way to see the T027 mismatch: along its seam the meridional normal curvature is -3/(2 sqrt(2)R_c), whereas the circular tangent normal curvature is -1/(sqrt(2)R_c), as computed in its FULL-read C2/011 comparison. A spherical sheet is umbilic: both curvatures here equal -1/4. A Euclidean similarity cannot change equality of principal curvatures into a ratio 3/2. Passing to a different inversion is an additional calculation, not satisfaction of T027's stated hypotheses.

C075's complete recurrence and T027's finite mixed-potential proof therefore motivate a bounded evaluated sphere test; no directly stated old explicit exclusion has been found to cover B004 by substitution alone. The next file does not reprove T027 T1–T3 or change B004. It gives the new coordinate substitution and the finite compatibility calculation actually needed here. Its method is REUSE; novelty of this evaluated application beyond the named comparison remains UNKNOWN.

Read scope: the C074 and both C075 statements are FULL. C075 base proof a23a663e1d216f60a8adc766cde9b8597959a0d5 is PARTIAL as a file: lines 1–87 and 255–340, covering the full general recurrence module and undivided orthogonal calculation through (2.8). C075 req2 proof faa07874d753bd95eb41a198c0d55322fa62ebbc is PARTIAL as a file: lines 1–110, its new matching/obstruction proof portions. Unread appendices are not dependencies. The exact carrying C033 proof and the entire T027 candidate001 proof are FULL read.
