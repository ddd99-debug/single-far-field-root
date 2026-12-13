# A complex curve determined by one measured column constrains both signs of the physical Green roots

## Statement

Let \(k>0,\ d\in S^2,\ p(z)=e^{ikd\cdot z}\), with the bilinear dot product. For an original smooth sound-soft CB obstacle and its full complex scattered FF4 at this one prescribed coefficient-one plane, put
\[
 q_k=\frac{k}{8\pi^2},\qquad E(z)=2p(z)+i q_k\int_{S^2}F(\omega)e^{ik\omega\cdot z}\,dS,\qquad
 E^\sharp(z)=\overline{E(\bar z)}.
\]
The entire simultaneous zero set \(Z_F=\{E=E^\sharp=0\}\subset\mathbb C^3\) projects properly with finite fibers by \(z\mapsto b=z-(d\cdot z)d\) to a proper complex analytic subset of \(\mathbb C^2=d^\perp_{\mathbb C}\). In particular \(Z_F\) has complex dimension at most one and contains no local complex hypersurface, including those missing the real slice. Its projection over real \(b\) is compact, as is the full inverse image of that real projection.

Write \(V=|\operatorname{Im} b|\), \(t=\operatorname{Im}(d\cdot z)\), \(T=(V^2+t^2)^{1/2}\). Every point of \(Z_F\) satisfies
\[
    2e^{k|t|}\le \min\left\{q_k\|F\|_1 e^{k(|t|+V)},
       4\pi q_k\|F\|_\infty\,\frac{\sinh(kT)}{kT}\right\}.
\]
The ratio at zero is one. In particular \((T+|t|)\log((1+kT)/C_F)\le k V^2\), with a positive constant depending only on the measured column and \(k\). If the measured cross section \(\sigma=\|F\|_2^2/(16\pi^2)<4\pi/k^2\), then the whole inverse image of the open tube
\[
         V< k^{-1}\log\!\frac{2\sqrt{\pi}}{k\sqrt{\sigma}}
\]
misses \(Z_F\), with arbitrary complex longitudinal variable.

For any one original representative, continue its actual layer and its complex conjugate from the physical root along a path avoiding the characteristic cones of its entire connected source wall. On that local root sheet write them as \(U_+,U_-\), respectively. At every point where **both** are zero, their two fields on the sheet obtained by simultaneously reversing all roots can both be zero only on \(Z_F\). Thus on a smooth complex two-dimensional common zero sheet, at most a complex curve can consist of these double-sheet coincidences in the target; on each local biholomorphic chart this exception is measured independently of the representative. This applies to nonreal patches and does not ask for a return to a real wall. The low-cross-section tube removes even isolated such points there.

## Proof

More generally consider two entire functions
\[
 H_\pm(z)=a_\pm e^{\pm ikd\cdot z}
      +\int_{S^2} g_\pm(\theta)e^{ik\theta\cdot z}\,dS(\theta),
 \qquad a_\pm\ne0,\quad g_\pm\in L^1(S^2)
\]
with independent densities, including the case one density is zero. Holomorphy follows by compactness and dominated differentiation. Write \(z=b+(s+it)d\). For \(b\) in any fixed bounded imaginary strip, \(H_+\) cannot vanish for \(t\) sufficiently negative, uniformly in \(s,\operatorname{Re}b\). Indeed the ratio of the absolute diffuse term to the plane modulus is bounded by
\[
   |a_+|^{-1}e^{k|\operatorname{Im}b|}
        \int |g_+(\theta)|\,e^{-k|t|(1-d\cdot\theta)}\,dS(\theta)
              \longrightarrow0 .
\]
The exceptional direction has sphere measure zero. The same calculation with \(H_-\) rules out large positive \(t\). For bounded \(t\) and bounded \(\operatorname{Im}b\), the diffuse integrals tend uniformly to zero as \(|\operatorname{Re}b+s d|\to\infty\). For proof the weights \(g_\pm e^{-k\theta\cdot\operatorname{Im}z}\) form a precompact family in \(L^1\); a finite net suffices. For each member approximate in \(L^1\) by finitely many spherical harmonics, whose plane transforms decay uniformly at real infinity by the fixed-order spherical Bessel formula. Plane moduli stay bounded below. Consequently the joint zeros over every closed bounded imaginary transverse strip form a compact set in all six real coordinates. This implies properness of the transverse projection on joint zeros and proves the real-transverse compact claim. In each longitudinal complex line \(H_+\) is a nonzero entire function by the favorable imaginary end, so compact simultaneous root fibers are finite.

For precision about complex analyticity of the image, fix \(b_0\in\mathbb C^2\), choose a closed transverse neighborhood, and choose a large longitudinal disk containing all simultaneous roots there, whose boundary avoids all individual roots of \(H_+,H_-\) at \(b_0\). Both have nonzero entire slices. The boundary continues to avoid individual zeros on shrinking the neighborhood. For each sign, the finitely many enclosed roots have holomorphic power sums in \(b\) by the argument-principle contour integrals of \(\lambda^m(\partial_\lambda H_\pm)/H_\pm\), and hence define a monic polynomial of fixed degree with holomorphic coefficients, including degree zero. The resultant cuts out the simultaneous-root projection locally, with resultant one if a root polynomial is constant. It is a closed complex analytic subset. It misses all sufficiently distant real \(b\) by the proven real compactness, so it is a proper analytic subset of the connected \(\mathbb C^2\), of complex dimension at most one. The joint zero locus has at most that dimension: locally it lies over this subset and satisfies a monic equation in \(\lambda\) as above, giving a finite extension of local analytic algebras on the base (or use the finite holomorphic mapping dimension theorem). In particular even one local complex surface germ is excluded.

Take \(H_+=E,\ H_-=E^\sharp\); the second density is the conjugated first density reflected antipodally, with identical norms. At a joint zero choose the sign giving plane modulus \(2e^{k|t|}\). For the diffuse integral the triangle inequality gives the first norm estimate, while its other majorant uses
\(\int_{S^2}e^{-k\theta\cdot\operatorname{Im}z}dS
       =4\pi\sinh(kT)/(kT)\).
Since \(\sinh u/u\le C e^u/(1+u)\) for \(u\ge0\), taking logs and multiplying by \(T+|t|\) yields the displayed parabolic exclusion via \(T^2-t^2=V^2\). Finally \(q_k\|F\|_1\le q_k\sqrt{4\pi}\|F\|_2=k\sqrt{\sigma/\pi}\). The actual \(F\) is nonzero by Rellich and the nonzero boundary trace of the unit incident plane. This proves the quantitative tube claim.

To identify the two branches, use the whole true material wall \(\Gamma\) and its compact physical layer distribution \(\mu=-\partial_\nu U\,dS_\Gamma\), so \(s=\Phi^+*\mu\) outside, and \(F(\theta)=\int e^{-ik\theta\cdot y}\,d\mu(y)\) in the specified convention. These standard identities follow by extending the total by zero into the material and applying outgoing uniqueness. Write \(Q_y(z)=(z-y)\cdot(z-y)\) and let a continuous root choice \(r_y^2=Q_y\) on the connected compact wall be determined by physical continuation away from every cone. Both local choices are negatives of one another. Reversing all the roots sends \(e^{ikr_y}/(4\pi r_y)\) to \(-e^{-ikr_y}/(4\pi r_y)\). The sum of these two kernel branches equals \(i\sin(kr_y)/(2\pi r_y)\), which is entire in \(Q_y\) and equals \(i q_k\int_{S^2}e^{ik\theta\cdot(z-y)}dS\). With the two plane terms, the sum of the corresponding fields is precisely \(E\). For the conjugated physical field start on the same positive roots with \(e^{-ikr_y}\), the conjugate compact source and \(e^{-ikd\cdot z}\). The root sum now gives \(E^\sharp\), also by reflection of the just-proved entire identity. Hence simultaneous vanishing on both determinations implies \(E=E^\sharp=0\) at the target. In a base chart free of all cones the covering is locally biholomorphic by uniform compact separation of \(Q_y\) from zero. Pullback of the at-most-one-dimensional \(Z_F\) has at most that dimension in such a chart.

This statement gives a constraint at finite physical frequency on the analytic continuation of the original data and all their actual representatives. It imposes no symmetry on the wall or column and requires no complex continuation of the unknown wall itself.
