# Physical continuation to the inner circle of a meridian collar

**Independent audit, 2 December 2026.** The second step of the meridian route in the pause record works under the embedded-collar assumptions below. The physical object continued is the angular period of the inner body's *actual* outgoing single layer, with its original root and cycle transported together. The conclusion is that a strictly nested equal-data inner body contains the open core bounded by the natural-boundary circle. This note does not use a Dirichlet spectral estimate or an exterior nonzero-set assertion. [Pause record, step 2](./pause-20261202-1912.md)

## Setting

Use the signed meridian plane with coordinate \(u=r+iz\). Reflection in the axis is \(\sigma u=-\overline u\); physical positive radii have \(r>0\). A collar of the reference outer wall is described by a holomorphic \(f\) on \(r_0<|w|<r_0^{-1}+\delta\), \(0<r_0<1,\ \delta>0\), continuous to \(|w|=r_0\). On the closed annulus from \(r_0\) to \(r_0^{-1}\) it is an embedding, with its inner circle bounding a Jordan core inside the physical wall circle \(f(|w|=1)\), and each circle \(1<|w|\le r_0^{-1}\) exterior to that wall. The derivative at \(|w|=r_0^{-1}\) is nonzero. At \(|w|=r_0\), \(f\) has no holomorphic continuation across an open subarc. Higher differentiability on that circle is not used in the continuation proof.

For a meridian torus, take the entire closed collar in \(r>0\), disjoint from the negative signed copy of the solid. For a meridian through the axis, use the doubled Jordan curve, with the circle, outer/inner regions, and collar invariant under \(\sigma\); the relation \(f(-\overline w)=-\overline{f(w)}\) suffices. The positive-radius half of the core is the part rotated to make the physical core. These conditions specify which side of the real wall the reflected parameter represents. Mere univalence on an unspecified one-sided ring is insufficient.

Suppose an original \(A\) satisfies \(\overline A\Subset D\), where \(D\) is the outer rotational material with this meridian, and the two obstacles have the same full far field for the coefficient-one axial plane at \(k>0\). Its actual total \(U_A\) vanishes on the outer wall since the physical solutions agree in the whole exterior of \(D\). The strict nesting puts that wall inside \(G_A=\mathbb R^3\setminus\overline A\). Moreover \(U_A\) and \(A\) are axially invariant: the angular Killing derivative vanishes in the far region, commutes with Helmholtz, and hence vanishes throughout its connected own fluid. On the wall its one-sided value is \((X\cdot\nu_A)\partial_\nu U_A=0\). Vanishing of the conormal on an open patch would give zero Cauchy data and contradict the incidence. Thus \(X\) is tangent to the whole wall and its flow preserves the material. This argument is also supplied by the verified axial symmetry transfer in the horizontal-ring proof. [Horizontal elliptic rings, symmetry and angular periods](./horizontally-elliptic-ring-tori-all-incidences.md)

## A paired path with clearance from both signed source meridians

Assume the open core has a point of \(G_A\). It then has one at positive radius, by openness. Connect a far exterior point to such a point in the connected open \(G_A\), perturbing the compact path off the axis. Such a perturbation is available by elementary polygonal approximation in an open subset of three-space. Rotation invariance makes its positive-radius meridian projection a path in the true meridian fluid. Stop at its first contact with the inner collar circle. Between its last contact with the outer wall before that stop and the stop itself, the Jordan nesting places the path in the closed collar, with its open segment in the open collar. Let \(u(t)\), \(0\le t\le1\), be this restricted path, and \(w(t)=f^{-1}(u(t))\). Compactness and the closed-annulus embedding give a continuous inverse up to the last point. In particular \(|w(0)|=1,\ |w(1)|=r_0\).

Set \(f^\#(\zeta)=\overline{f(\overline\zeta)}\) and
\[
     \alpha(t)=f(w(t)),\qquad
     \beta(t)=h(w(t)),\qquad h(w)=f^\#(1/w),\qquad
     b(t)=\overline{\beta(t)}=f(1/\overline{w(t)}).
\]
At the start \(b(0)=\alpha(0)\) is a physical positive-radius point. For \(t>0\), \(b(t)\) is exterior to the outer wall, whereas \(\alpha(t)\) lies inside it. Write \(M_A^\pm=\{\pm r'+iz':(r',z')\text{ on the actual nonnegative source meridian}\}\). The first coordinate \(\alpha(t)\) avoids \(M_A^\pm\) because it is in the true positive-radius fluid. The point \(b(t)\) avoids the same set by outer-wall nesting and the collar convention, including in the doubled profile. Both avoidances have a positive uniform clearance on this compact path. Also \(\alpha+\beta\ne0\): a zero would mean \(\alpha=\sigma b\). In the positive-radius torus collar this is impossible by the signs of the real parts. In the doubled case \(\sigma b\) is exterior for \(t>0\), whereas \(\alpha\) is interior. At \(t=0\) the projected path has positive radius. Thus every point including the end has a neighborhood where the two coordinate clearances and the nonzero complex observation radius persist.

## Continuation of the physical angular period

Write \(\varrho=(\alpha+\beta)/2,\ Z=(\alpha-\beta)/(2i)\). For a source meridian point \(s=(r',z')\) and angular parameter \(\eta=e^{i\phi}\), its squared distance to the complex observation meridian is
\[
 Q_s(\alpha,\beta,\eta)
   =\varrho^2+r'^2+(Z-z')^2-\varrho r'(\eta+\eta^{-1}).
\]
For \(r'>0,\ \varrho\ne0\) there are two finite nonzero zeros in \(\eta\). The discriminant, up to a nonzero scalar, factors as
\[
    (\alpha-r'-iz')(\alpha+r'-iz')
    (\beta-r'+iz')(\beta+r'+iz').
\]
The paired path avoids all four factors. At its start \(Q_s>0\) on the physical unit circle for every real source point, uniformly since the starting observation is off \(\overline A\). Start the lifted unit circle with the positive physical root. Its integral of
\[
        \frac{e^{ik\sqrt{Q_s}}}{\sqrt{Q_s}}\,\frac{d\eta}{i\eta}
\]
is the angular part of the actual outgoing single layer, up to the usual constant. The complex physical conormal is smooth on the real source and invariant under the source azimuth. Only the target variables require analyticity.

For source radii bounded below, fix \(s\) first. Along the compact target path, transport the unit circle by an isotopy of \(\mathbb C^*\) moving the two separated moving zeros and fixing neighborhoods of \(0,\infty\). For an explicit construction, subdivide the path until each zero moves in a small disk disjoint from the other disk and from \(0,\infty\), and move each by translations with smooth cutoffs on the disks. Continuous paths suffice. At each stage the transported loop has positive clearance from both zeros. The square root along that loop is continued from its initial one. Its winding obstruction stays zero because the original loop has \(Q_s>0\); equivalently, lift its homotopy to the two-sheeted cover away from the zeros and poles. The transported loop remains closed on the cover. Local contour deformations there preserve the holomorphic one-form integral. Near any selected target the current contour can be fixed and the root varied by a local binomial series, giving holomorphic dependence on both independent target variables.

For each selected \(s\), its full compact family of contours has positive clearance. On a small fixed meridian neighborhood of \(s\) the same contour family works for all nearby source points, by uniform continuity. The initial physical roots and the local binomial lifts also vary continuously in the source there. A finite source cover and a partition of unity in the real meridian yield an actual continuation of the integrated layer along the whole path. This only uses the standard angular-period argument for toroidal sources previously verified in native run 20261129T114259Z_ddc4eae9afef. [Toroidal contour transport](./round-torus-axial-rigidity.md)

There is an extra endpoint issue when the source meets its axis. Uniform positive coordinate clearances imply, for all sufficiently small \(r'\),
\[
     |(\alpha-i z')(\beta+i z')|\ge c>0
\]
on the complete path. On the original angular unit circle,
\[
 Q_s=(\alpha-i z')(\beta+i z')+O(r')
\]
uniformly in \(t,\eta,s\). Hence the original circle is usable throughout for the whole small-radius portion of the source, with the root continued from the physical one. A common thin target neighborhood at each path point still works. The surface measure in a positive-radius meridian chart is \(r'\,ds\,d\phi\); the pole itself has surface measure zero and creates no division by \(r'\). This accounts for a genuine axis-reaching original source, which the toroidal statement alone did not cover. The same near-axis estimate is used in the vertical focal-circle proof. [Vertical-ring continuation with small source radii](./elliptic-ring-tori-all-aspects-vertical-focal-circle-recovery.md)

Adding the entire prescribed plane and the usual source constants now provides a chain of holomorphic two-variable germs continuing the actual \(U_A\). At the endpoint \((u_*,h(w_*))\), \(w_*=w(1)\), denote the resulting holomorphic germ by \(\Psi(\alpha,\beta)\). It is a nonzero germ, since an identically zero germ at the end would be identically zero along the reverse chain. At the start its restriction to a real open meridian is the actual nonzero fluid solution (by axial symmetry and unique continuation). No claim about uniqueness of its periods along a different path, or about using the undeformed physical contour at the terminal point, is necessary.

## One-sided identity and extension across a subarc

On a start arc of \(|w|=1\) the point \((f(w),h(w))\) is the complex-coordinate encoding of a real outer-wall point. Hence the starting germ composed with \((f,h)\) vanishes on that arc and, by the one-variable identity theorem, in a complex neighborhood of its midpoint. Continue this identity along \(w(t)\) for \(t<1\). The functions \(f,h\) are holomorphic there, and the holomorphic target germs have already been continued along the paired path. The terminal germ is defined in a bidisk. After shrinking a disk about \(w_*\), continuity of \(f\) from outside its inner circle and regularity of \(h\) place the entire one-sided cap of that disk inside the terminal bidisk under \((f,h)\). On an open subset of that cap sufficiently far along the path the composition with the terminal germ is zero. The cap is connected after shrinking, so
\[
             \Psi(f(w),h(w))=0
\]
throughout it. This use of a full cap follows from an identity in one complex variable; arrival at a single boundary value by itself would give no extension.

Now \(G(w,u)=\Psi(u,h(w))\) is holomorphic across \((w_*,u_*)\) and is a nonzero germ: \(h'(w_*)\ne0\), so the change in its second target variable is locally biholomorphic. If \(G(w_*,\cdot)\) is identically zero, divide out the largest power of \(w-w_*\) common to all its Taylor terms. That power is finite because \(G\ne0\). The resulting germ has a nonzero fiber at \(w_*\), still vanishes on the one-sided graph, and vanishes at \((w_*,u_*)\) by continuity. Weierstrass preparation in \(u\) gives a monic polynomial with holomorphic \(w\)-coefficients there, vanishing at \(f(w)\) on the cap. Over the meromorphic germs in \(w\), remove repeated factors by dividing by the gcd with its \(u\)-derivative. Away from the discrete poles of the resulting coefficients and the discrete zeros of its discriminant, the new polynomial has the same roots as the old one and has simple roots. These exceptional parameters cannot fill a neighboring arc of \(|w|=r_0\). Pick a nearby nonexceptional point in the same disk. The continuity of \(f\) on that inner circle selects one simple root at the point. The holomorphic implicit function theorem and separation of the roots identify \(f\) on the exterior cap with that branch and extend it across an open subarc of the inner circle. This contradicts its natural boundary.

It follows that an equal-data strictly inner body cannot leave any point of the open solid core in its own fluid. Since \(\overline A\) is closed it contains the closure of that open core as well. This proves the proposed analytic continuation step for the stated collars. It does not assert that every analytic meridian has a natural boundary, that different bodies must be strictly nested, or that the general fixed-plane uniqueness question has been settled. No Lean formalization is included.
