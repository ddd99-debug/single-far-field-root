# All the isolated singularities of a physical plane column are square-distance centers of every algebraic candidate

## Statement

Let \(k>0\), \(d\in S^2\), \(p(x)=e^{ikd\cdot x}\), and let \(F\) be the complete FF4 of an original smooth sound-soft CB obstacle. Assume its outgoing scattered germ has a single-valued classical continuation to \(\mathbb R^3\setminus E\), where \(E\) is a finite set of actual nonremovable singular points. Arbitrary essential isolated singularities are allowed. Let \(A\) be **any** original realization of the same pure-plane datum and let \(Y\subset\mathbb C^3\) be any real irreducible algebraic hypersurface that contains a regular open patch of \(\partial A\).

Then
\[
       \varnothing\ne E\ \subset\
       \mathcal S(Y)=\{y\in\mathbb R^3 : (z-y)\cdot(z-y)
                                  \text{ is a square in }\mathbb C(Y)\}.
\]
In particular, every one of the measured singular points belongs to the intersection of the finite square-center sets of **all** algebraic-patch candidates for that column. Disjoint square-center sets rule out equality of such complete data at every positive frequency and every unit incident direction, with no condition on the forward amplitude, the multiplicity of \(-1\) in a scattering matrix, or the number or orders of the punctures. The algebraic patch may be just part of a complete original smooth wall. The finite-point continuation hypothesis is retained.

## Proof

Write \(Q_q(z)=(z-q)\cdot(z-q)\) with the bilinear dot product. We recall three facts with their verified sources. The outgoing field uniquely splits as \(\sum_{q\in E}s_q\), where \(s_q\) is outgoing, carries exactly its puncture \(q\) and continues at every real point different from \(q\). This follows by cutting off the field near the finitely many points, splitting the resulting smooth annular sources and continuing each summand through the other centers by subtraction. Uniqueness follows since an entire outgoing solution vanishes. The puncture set is nonempty; otherwise the outgoing field would vanish and the plane would have a zero wall. Rellich and unique continuation on the connected exterior of \(A\) show that all punctures belong to \(\bar A\). These facts and the spherical expansion at all positive radii are proved in a-genuine-plane-wave-obstacle-needs-two-independent-infinite-singular-tails-at-one-of-any-finite-set-of-centers-v2.md (20261203T144743Z_80bd138592f8).

Put \(b=k/(16\pi^2)\), \(H_h(z)=\int_{S^2}e^{ik\omega\cdot z}h(\omega)\,d\omega\). Let \(F_q\) be the FF4 of \(s_q=s_q^+\). The incoming germ of the same local compact source, \(s_q^-=s_q^+-2ib H_{F_q}\), is also a single-valued classical incoming solution off \(q\). The kernels \(\Phi^\pm=e^{\pm ikR}/(4\pi R)\) differ by the entire even-in-\(R\) kernel \(2i\sin(kR)/(4\pi R)\). Define \(C_q=(s_q^++s_q^-)/2\). On the positive-root physical sheet this has the odd cosine kernel. On the square-root cover of a regular part of \(Y\), partition \(E\) by \([Q_q]\in\mathbb C(Y)^*/\mathbb C(Y)^{*2}\), and write \(E_0\) for its trivial class. The real wall identity has the separate character projections
\[
          p+ibH_F+\sum_{q\in E_0} C_q=0,\qquad
                              \sum_{q\in T} C_q=0                       \tag{1}
\]
for every nontrivial class \(T\). Indeed, cut each \(s_q\) off in an arbitrarily small real ball around \(q\), and continue the cosine kernels around finitely many loops in the regular locus of \(Y\) off the cones. The entire local ball acquires the sign of \(Q_q^{1/2}\) on each starting and returned germ. The characters agree precisely for equal square classes, by connectedness of the quadratic cover for a nonsquare rational function on the smooth locus. Finite character averaging gives (1), as proved in square-roots-of-focal-distances-select-minus-one-eigenfunctions-of-the-physical-scattering-matrix.md (20261203T164148Z_ad1228996462).

Finally, existence of even one real quadrature with finite-point continuation forces the projective infinity of \(Y\) to be the whole null conic as a set. A prime divisor above this conic in the projective normalization maps onto it. Along any such divisor \(D\) there is a fixed \(q_0\in E\) with \(Q_{q_0}(z)/t\to0\) at a general point, where \(t=L(z)\) for a generic real linear form and \(z/t\to n\), \(L(n)=1,\ n\cdot n=0\). This is precisely the divisor assignment in one-spherical-real-phase-determines-every-physical-obstacle-with-an-algebraic-wall-patch.md, formula (5) and general finite-set assertion (20261203T144644Z_781813e455fa). The finite-point hypothesis for that result holds here for \(\Re(p+\sum s_q)\). The outgoing branch differs from it by an entire regular incident field.

We sharpen the large-complex-argument bound at a nonassigned center. For \(q\) fixed take real spherical harmonics, with solid homogeneous extensions denoted \(H_{\ell m}^{\rm sol}\), and use
\[
 s_q^+(z)=\sum_{\ell,m}a_{\ell m}\,
               h_\ell^{(1)}(kR)\,H_{\ell m}^{\rm sol}((z-q)/R),
                    \qquad R^2=Q_q(z)\ne0 .
\]
There is the same incoming expansion using \(h_\ell^{(2)}\) and generally different coefficients. In either case projection on every small real sphere and \(|h_\ell^{(j)}(kr)|\sim (2\ell-1)!!/(kr)^{\ell+1}\) at fixed \(r>0\) give
\(\big((2\ell-1)!!\,\|a_\ell\|_2\big)^{1/\ell}\to0\). The expressions converge normally on compact subsets of the indicated cover by the solid-harmonic bounds and the finite Hankel formula. For every fixed \(M<\infty\) and every \(\epsilon>0\) they satisfy the more precise bounds
\[
 \left| R e^{\mp ikR}s_q^\pm(z)\right|
     \ \le C_{M,\epsilon}\,e^{\epsilon |R|}
          \quad\hbox{if } |(z-q)/Q_q(z)|\le M .                         \tag{2}
\]
Here \(s_q^\pm(z)\) are the respective exterior Hankel expressions using the selected \(R\); changing the sign interchanges them up to a sign. To prove (2), write \(w=(z-q)/R^2\) so the solid harmonic in the expansion is \(R^\ell H_{\ell m}^{\rm sol}(w)\). For \(|w|\le M\) its coefficient vector has norm at most \(C_M^{\ell+1}(1+\ell)^C\), by polarization and the spherical addition theorem. For an outgoing Hankel the polynomial multiplying \(e^{ikR}/(kR)\) has coefficient magnitudes \(c_{\ell j}=(\ell+j)!/(2^j j!(\ell-j)!)\) at \((kR)^{-j}\); the incoming magnitudes agree. In particular \(c_{\ell\ell}=(2\ell-1)!!\) and \(c_{\ell,\ell-h}/c_{\ell\ell}\le 2^h/h!\). Thus the left side in (2) is at most
\[
       C\sum_{h=0}^\infty \frac{(2k|R|)^h}{h!}
                             \sum_{\ell\ge h}B_\ell,\qquad
       B_\ell=C_M^{\ell+1}(1+\ell)^C k^{-\ell}
                                  (2\ell-1)!!\,\|a_\ell\|_2 .
\]
For each \(0<\rho<1\), \(\sum_{\ell\ge h}B_\ell\le C_\rho\rho^h\), including \(h=0\), by zero root limit. Choose \(2k\rho\le\epsilon\). This yields minimal exponential type in \(|R|\) after the actual radial exponential is factored out. [Finite Hankel formulas](https://dlmf.nist.gov/10.49) [Large-order asymptotics](https://dlmf.nist.gov/10.19)

Choose a generic point of \(D\). For \(q\ne q_0\),
\[
              Q_q(z)/t\ \longrightarrow\ \beta_q=2(q_0-q)\cdot n .
\]
Take all the \(\beta_q\) nonzero, pairwise distinct, and \(d\cdot n\ne0\). This removes only finitely many proper hyperplane sections of the nondegenerate complex null conic, and the conditions persist on a complex parameter disk in \(D\). If \(q_0\notin E_0\), all summands in the first equation of (1) have \(|Q_q|\asymp |t|\) there, hence are bounded by \(\exp(O(\sqrt{|t|}))\) by (2), up to bounded factors. The entire term \(H_F\) is bounded by \(\exp(o(|t|))\), since it is the compact physical source integrated against \(4\pi j_0(k\sqrt{Q_y(z)})\) and \(Q_y=o(|t|^2)\) uniformly for real \(y\) in a bounded set. A smooth obstacle has a finite surface pressure measure; alternatively finitely many source derivatives obey the same bound by Cauchy estimates in \(y\). On a suitable transverse complex ray \(|p|=\exp(-k\Im(d\cdot z))\ge\exp(c|t|)\), a contradiction. Thus \(q_0\in E_0\).

Suppose a nontrivial class \(T\) exists. Every \(q\in T\) differs from this \(q_0\). At a generic smooth point of \(D\) take local coordinates \((u,\lambda)\) on the normal projective surface, \(D=\{u=0\}\), with \(t=u^{-m}\), \(m\ge1\). Such a choice absorbs the nonvanishing leading unit by a local root; the coordinate ratios \(z/t\) extend holomorphically across \(u=0\). Choose a finite root cover of this punctured bidisk joined to the physical germ. For the nonassigned \(R_q\) the substitution \(u=v^2,\ W=1/v\), suffices locally:
\[
       t=W^{2m},\qquad
       R_q=c_q(\lambda) W^m+O(|W|^{m-1}),
       \qquad c_q(\lambda)^2=\beta_q(\lambda),\qquad
       |(z-q)/Q_q|\le C .                                              \tag{3}
\]
Indeed \(Q_q u^m\) is holomorphic and nonzero at the divisor. If other centers require further finite ramification to trace the starting sheet, repeat the substitution by a finite power; then (3) has the same form with a larger integer in place of \(m\). One can equivalently restrict throughout to the roots in \(T\). At each \(\lambda\) in a smaller disk the \(2|T|\) complex coefficients \(\pm ikc_q(\lambda)\) are distinct.

The second identity in (1) becomes on the exterior annulus \(|W|>R_0\)
\[
           \sum_{q\in T,\,\eta=\pm1}
                  e^{\,\eta ik c_q W^m}\,A_{q,\eta}(W,\lambda)=0 .
\]
The amplitudes are single-valued holomorphic there and for every \(\delta>0\) satisfy \(|A_{q,\eta}|\le C_\delta e^{\delta |W|^m}\). To see this, use the respective factorizations (2), divide by \(2R_q\), and absorb \(\exp(\eta ik(R_q-c_q W^m))\) with (3). This argument bounds the amplitudes on the full circle of directions at infinity, not just on the selected physical sign or ray.

Fix \(\lambda\). Among any nonempty collection of distinct remaining exponential coefficients, a vertex of their finite convex hull has a strictly exposing real linear functional (with the one-term case immediate). On a fixed open arc of \(\arg W\) it follows that its real exponent exceeds every other by \(c|W|^m\). The identity forces its amplitude to be at most \(C e^{-c|W|^m/2}\) on that arc at every sufficiently large radius. A nonzero holomorphic function \(a\) on an exterior annulus with the stated minimal-type bounds cannot have this behavior. Its circular mean of \(\log|a(Re^{i\theta})|\) is convex in \(\log R\), by subharmonicity or the annular Jensen formula, hence bounded below by an affine function of \(\log R\) at large \(R\). The arc gives an upper bound \(-c'R^m\) for the mean after choosing the arbitrary growth coefficient on its complement sufficiently small. The contradiction removes this amplitude. Repeating with the finite remaining list shows every amplitude is identically zero. The conclusion holds for every \(\lambda\) in the disk, so the two separate Hankel expressions of every \(q\in T\) vanish on a nonempty complex open surface piece of this cover.

Continue back through the regular wall cover to the physical real disk. Both signs have vanished, so in particular the actual outgoing \(s_q\) vanishes on the real disk for each \(q\in T\). The entire true wall minus \(E\) is real analytic: the true analytic field extends through every such point, and a smooth hypersurface on which a nonzero real analytic germ vanishes is real analytic by the Malgrange analytic-root theorem. This wall with finitely many omitted points is connected. Thus the real analytic trace of \(s_q\) vanishes on it. At any omitted boundary point the actual exterior trace is continuous: near its own center subtract the other regular summands and the plane from the true smooth exterior field, and away from its own center \(s_q\) is regular. The outgoing \(s_q\) alone is consequently an exterior homogeneous zero-Dirichlet radiation solution on the connected own exterior of \(A\), so it vanishes there. Unique continuation on \(\mathbb R^3\setminus\{q\}\) contradicts nonremovability. No nontrivial class exists.

Finiteness of \(\mathcal S(Y)\) was proved in finite-real-square-distance-centers-and-a-positive-length-test-for-measure-sources.md (20261203T161552Z_a7b9b3aa081e). The square classes and centers are properties of the candidate wall, while \(E\) is intrinsic to the measured germ. This yields the asserted simultaneous restriction for any number of candidate bodies. It does not imply that general original data have a finite real singular set.

