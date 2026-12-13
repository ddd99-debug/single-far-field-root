# Proposition 224. The ball is characterized among all original walls by finite centered quadratic-factorial angular type

## Statement

Center the single measured FF4 at any real point \(c\), meaning use coordinates \(x=c+y\) and incident normalization \(p(c)^{-1}\). Let \(f_\ell\) be the degree-\(\ell\) spherical harmonic projection of the resulting pattern, and set
\[
 L_c=\limsup_{\ell\to\infty}
          \big((\ell!)^2\|f_\ell\|_{L^\infty(S^2)}\big)^{1/\ell}.
\]
For every original body, \(L_c<\infty\) if and only if that body is a ball centered at \(c\). For that ball of radius \(a\), \(L_c=(ka)^2/4\). Thus this condition, if satisfied by the data, identifies the entire original body against arbitrary smooth competitors. A general physical match is not known to satisfy it at any center.

## Proof

Translate and normalize to \(c=0\). Suppose \(L_c<\infty\), so \(\|f_\ell\|_\infty\le M B^\ell/(\ell!)^2\) for some finite \(M,B>0\). Write \(\mathcal Q=\{n\in\mathbb C^3:n\cdot n=1\}\). Using the genuine outgoing Hankel series, the radial/angular representation of the total and its reflected conjugate on \(\mathbb C^*\times\mathcal Q\) is
\[
 V_+(r,n)=e^{ikr d\cdot n}+\frac{e^{ikr}}{r}A_+(1/r,n),\qquad
 V_-(r,n)=e^{-ikr d\cdot n}+\frac{e^{-ikr}}{r}A_-(1/r,n).
\]
Here \(A_-(z,n)=\overline{A_+(\bar z,\bar n)}\) and
\[
 A_+(z,n)=\frac1{4\pi}\sum_{\ell\ge0} f_\ell(n)
 \sum_{j=0}^{\ell}\frac{(\ell+j)!}{(\ell-j)!\,j!}
                     \left(\frac{iz}{2k}\right)^j .
\]
Both sums are holomorphic on the entire inverse radial plane times \(\mathcal Q\). In fact for \(E=1+|n|\), with constants depending on \(M,B,k\), both functions satisfy
\[
 \log^+|A_\pm(z,n)|\le C(1+\sqrt E+E|z|).
 \tag{224.1}
\]
The sphere reproducing kernel gives \(|f_\ell(n)|\le(2\ell+1)(C E)^\ell\|f_\ell\|_\infty\). The inner Hankel polynomial is bounded by \((1+\ell |z|/k)^\ell\), since its absolute coefficients are bounded by \(\binom{\ell}{j}(\ell/k)^j\). Split the resulting bound using \((1+s)^\ell\le 2^\ell(1+s^\ell)\). The first series grows at most as \(\exp(C\sqrt E)\) by \((2\ell)!/(\ell!)^2\le4^\ell\); for the second use \(\ell^\ell/\ell!\le e^\ell\) and sum an exponential in \(E|z|\). Constants absorb the factors polynomial in \(\ell\). For real \(r>0,n\in S^2\) the expansion agrees with the true outgoing solution in the remote exterior, hence on the complete own exterior with at most the center deleted, by connectedness and unique continuation. Thus \(V_+\) and \(V_-\) vanish on every true real wall patch away from the center. Both signed fields have been retained.

Fix an affine complex null ruling \(n(t)=b+t v\) of \(\mathcal Q\), with \(v\cdot v=b\cdot v=0,\ b\cdot b=1\), and \(\alpha=d\cdot v\ne0\). Shift its affine parameter so \(d\cdot n(t)-1=\alpha t\). At any simultaneous root \(r\ne0\) of the two fields put \(g=\alpha t r\). The exact equations \(e^{\pm i k g}=-A_\pm(1/r,n(t))/r\) give
\[
 k|\Im g|+\log|r|
       \le C_0(1+\sqrt{1+|t|}+(1+|t|)/|r|).
 \tag{224.2}
\]
Here the constant can depend on the fixed line. Also \(|r|\) at any simultaneous root is bounded on every compact \(t\)-disk, since \(r^2=A_+(1/r,n(t))A_-(1/r,n(t))\) there. In particular a fiber cannot be an entire radial component.

There is a fixed \(K>0\) for this line such that for \(T\ge1,\ |t|\le T\), the common-root values \(g\) miss the two imaginary rays \(i[KT,\infty)\) and \(-i[KT,\infty)\). Indeed on either ray \(|r|\ge K/|\alpha|\). Take \(K>|\alpha|\) first. The right side of (224.2) is then at most \(C_0(1+\sqrt{1+T}+(1+T)|\alpha|/K)\), and it is smaller than \(kKT\) for all \(T\ge1\) once \(K\) is increased.

Take any positive-dimensional irreducible component \(Y\) of the simultaneous zero set in \(\mathbb C_t\times\mathbb C^*_r\). These curves are closed in this space, since they are components of the common zero set of two holomorphic functions. No such component is vertical. The holomorphic disk map
\[
 \Phi(w)=\frac{w}{1+\sqrt{1+w^2}},\qquad \Phi(0)=0,\quad\Phi'(0)=1/2
\]
uses the square root positive at zero on the plane slit along \(i[1,\infty)\) and \(-i[1,\infty)\). Its modulus is less than one there, as follows also from \(|\Phi(w)|^2=|(\sqrt{1+w^2}-1)/(\sqrt{1+w^2}+1)|\). On \(Y\) over \(|t|\le T\), apply the maximum principle to \(\Phi(g/(KT))/t\), with the removable value at \(t=0\). It has modulus at most \(1/T\) at \(|t|=T\), and tends to zero at every missing radial end \(r\to0\), uniformly even as \(t\to0\), by the factor \(g/t=\alpha r\). No end with \(|r|\to\infty\) exists over this compact disk. Thus its modulus is at most \(1/T\) throughout. For clarity, a value exceeding \(1/T\) would give a positive interior maximum on the curve by compactness away from \(r=0\) and \(|t|=T\). The maximum principle on a local normalized branch and analytic continuation give a constant on the corresponding connected part. Such a superlevel component cannot be a compact complex curve in this affine space, since its nonconstant projection \(t\) has no interior modulus maximum. This also handles ramification. At each fixed point of \(Y\), let \(T\to\infty\); the expansion of \(\Phi\) at zero gives
\[
                      |\alpha r|\le 2K .
 \tag{224.3}
\]

This uniform bound holds on the whole component with no radial-valence assumption. Set \(m(t)=\sup\{|r|:(t,r)\in Y\}\), taking zero at empty fibers. Positive suprema are attained, and \(m\) is upper semicontinuous: a sequence of near-maximizing radii with positive limiting modulus has a nonzero convergent subsequence by (224.3) and closedness of \(Y\). The function is subharmonic. At a positive maximum in a fiber, a local normalized branch is finite over a small \(t\)-disk and can be parametrized by \(t=t_0+w^j\). The submean inequality for its \(|r(w)|\), then averaging the upper bound \(m(t_0+w^j)\), gives the submean inequality for \(m\) at \(t_0\). At a zero of \(m\) this inequality follows from nonnegativity. The bounded-above subharmonic function on the entire plane is constant. Its positive value is attained at a point of \(Y\); hence \(|r|\) attains its global maximum there and the holomorphic \(r\) is constant on the irreducible curve. Every carried common-root curve on the chosen ruling is therefore horizontal.

We transfer this statement to a real original wall without any assumption that the wall itself is analytic. At a wall point \(x_0=r_0n_0\) with \(r_0>0\), with nonradial tangent plane in the sense that the radial projection has rank two, and with \(n_0\ne\pm d\), a real open angular patch has a smooth positive radial root near \(r_0\). In a small complex radial disk about \(r_0\) take Weierstrass polynomials for both fields over a complex angular bidisk. Neither radial function vanishes identically; the same follows directly from their form at \(1/r=0\). Their resultant vanishes on a relatively open totally real angular patch and hence identically. A local common analytic hypersurface through \((n_0,r_0)\) follows: the monic polynomials have a common irreducible factor over the field of meromorphic angular germs, and a common monic holomorphic factor by Weierstrass factorization (equivalently the factoriality of the convergent power-series ring). The disk may be taken to contain only \(r_0\) as a root at the base point. This hypersurface is locally finite and surjective over the angular bidisk. Its restriction to either angular ruling through the point contains a nonvertical curve through that point; the global simultaneous zero set on the ruling contains this germ in a curve of the kind just proved horizontal.

Both transverse complex ruling directions at \(n_0\) have nonzero pairing with \(d\): up to scalars they are \(e_1\pm i e_2\) for a real orthonormal tangent frame, and \(n_0\ne\pm d\). Along a short arc of the first ruling the common hypersurface thus contains the constant radius \(r_0\). Through each point of that arc use the second ruling, whose pairing remains nonzero on a smaller arc. Its common curve also has radius \(r_0\). Consequently \(V_+(r_0,n)=0\) for \(n\) in a complex angular open set, and on all of \(\mathcal Q\) by analytic continuation. One may equivalently use local coordinates given by the two rulings and apply the one-variable identity theorem successively in these coordinates.

The transverse wall points used above are dense. The incident axis and center have no relative interior in a smooth wall. If the radial vector were tangent throughout any other open patch, its real integral curves would put a radial segment in the wall; the radial analytic total would then vanish on a whole positive ray, contrary to the unit plane plus \(O(1/r)\) there. Fix any one real direction. Its radial total is nonzero at sufficiently large real radii and has discrete positive zeros. By density, the continuous radial image of the whole connected wall lies in that discrete set together with its possible accumulation at zero. Its image is connected and must therefore be a single positive radius. A compact embedded surface of the same dimension contained in this sphere is open and closed in it, hence is the entire sphere. The bounded material with this complete one-sided boundary is its interior ball.

Finally, for a centered ball of radius \(a\) separation on the sphere gives a degree-\(\ell\) FF4 proportional, in modulus, to \((2\ell+1)|j_\ell(ka)/h_\ell^{(1)}(ka)|\), with the same nonzero proportionality constant for all degrees and the zonal polynomial normalized to have supremum one. The fixed-argument asymptotics are \(j_\ell(z)=z^\ell/(2\ell+1)!!\,(1+O_z(1/\ell))\) and \(h_\ell^{(1)}(z)=-i(2\ell-1)!!/z^{\ell+1}\,(1+O_z(1/\ell))\). The power series for \(j_\ell\) gives the first estimate; the recurrence for spherical Neumann functions, or their power series of negative half-integer order, gives the second. Substitution and \(\lim_\ell\binom{2\ell}{\ell}^{1/\ell}=4\) yield \(L_c=(ka)^2/4\). This includes the high-degree nonvanishing needed to distinguish any two radii.
