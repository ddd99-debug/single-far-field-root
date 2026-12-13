# Native author buffer 222–224

Author statements and proofs follow. The original problem remains open.

# Proposition 222. A nonhorizontal spherical zero curve gives a sharp restriction on the angular decay of the measured field

## statement

Use coordinates centered at a real point, take the incident direction as the third axis and a perpendicular direction as the first. A translation only multiplies the centered incident wave by its known unit phase. Write \(F_\ell\) for the degree-\(\ell\) part of the centered FF4. Suppose its outgoing continuation at a sphere of radius \(R>0\), added to the prescribed plane, vanishes on an open arc of
\[
 n_1=c n_3^N,\qquad n\cdot n=1,\qquad x=Rn,\qquad c\in\mathbb R\setminus\{0\},\quad N\ge2 .
\]
Then \(\|F_\ell\|_\infty\le C^{\ell+1}/(\ell!)^\sigma\) is impossible for \(\sigma>N+1\). At \(\sigma=N+1\) cancellation on the entire real closed curve is attainable by a genuine outgoing Helmholtz solution on punctured space with the exact incident plane. Its far field can satisfy the original forward optical identity. The existence assertion here concerns fields. Proposition 223 addresses their hard-wall realizability.

## proof

At \(\sigma>1\) the spherical outgoing series converges on every compact annulus of positive real radii, normally also on compact complex angular sets. Its radial multiplier taking the far coefficient to the trace is \(k i^{\ell+1}h_\ell^{(1)}(kR)/(4\pi)\); equivalently one may use its modulus since the phase is unimodular. Indeed \(h_\ell^{(1)}(t)\sim(-i)^{\ell+1}e^{it}/t\) at radial infinity. At fixed positive radius the multiplier has modulus bounded above by \(C_R^{\ell+1}\ell!\). This follows directly from the finite Hankel sum, or from the fixed-argument leading term \(-i(2\ell-1)!!/(kR)^{\ell+1}(1+O_R(1/\ell))\). The spherical polynomial reproducing kernel bounds the degree-\(\ell\) angular extension by \((2\ell+1)[C(1+|n|)]^\ell\|F_\ell\|_\infty\) on the complex unit quadric. Summing gives a bound \(C\exp(C(1+|n|)^{1/(\sigma-1)})\) for the continued scatter on that sphere, including its conjugate reflection.

Put \(h=n_3\). The complex curve is \(n_1=ch^N,\ n_2^2=1-h^2-c^2h^{2N}\). The right side has simple finite zeros: a common zero with its derivative would give \(h^2=N/(N-1)\) and \(Nc^2h^{2N-2}=-1\), impossible. It follows directly by continuation about one of the simple roots that the two sheets over the punctured \(h\)-plane belong to the same connected curve. A real arc thus gives the continued field identity on its two sheets. At \(h=-it,\ t\to+\infty\), \(|n|=O(t^N)\) and the plane has modulus \(e^{kRt}\). This is impossible if \(N/(\sigma-1)<1\). More generally on a normalized algebraic spherical section, a pole of order \(m>0\) of \(d\cdot n\) and largest spatial pole order \(j\) give the necessary inequality \(m(\sigma-1)\le j\), by choosing a ray with negative imaginary leading height. Analytic continuation from a real section must reach the stated branch for this test.

For sharpness, set
\[
 E_j(w)=\sum_{v\ge0}\frac{(ikR)^{Nv+j}w^v}{(Nv+j)!},\qquad
 H_0(n)=-\sum_{j=0}^{N-1} n_3^j E_j(n_1/c).
\]
The true sphere Dirichlet trace \(H_0\) prescribed for the scattered part equals \(-p(Rn)\) on the curve. The terms of index \(v,j\) have polynomial degree at most \(v+j\), so projection to degree \(\ell\) requires \(v\ge\ell-j\). Taking the factorial tail and the \(2\ell+1\) projection norm gives \(\|(H_0)_\ell\|_\infty\le C^{\ell+1}/(\ell!)^N\). Solve the genuine outgoing scalar Dirichlet problem on the reference sphere with this trace by division by \(h_\ell^{(1)}(kR)\), which has no positive real zero and whose inverse is bounded by \(C_R^{\ell+1}/\ell!\). This produces the claimed far bound and the punctured-space continuation. The real curve is a smooth closed oval: \(h\) runs between the two real roots of \(1-h^2-c^2h^{2N}\) and the two square roots join smoothly there. Proposition 223 supplies the optical adjustment even near an independently specified physical far field.

# Proposition 223. Exact optical fields with the entire prescribed zero oval can approach any given physical column while admitting no hard wall anywhere

## statement

In Proposition 222 fix \(k,R,c,N\). Within every \(C^\infty(S^2)\) neighborhood of any original one-plane FF4 there is a nonzero FF4 having the sharp factorial bound at \(N+1\), satisfying \(\Im F(d)=k\|F\|_2^2/(16\pi^2)\), and having the entire indicated closed real oval as zeros of the total field. Its punctured-space outgoing continuation has only regular simultaneous zeros away from the oval and the center. No original body of any topology anywhere produces this FF4.

## proof

Let \(P(n)=n_1-c n_3^N\), let \(\Pi\) denote restrictions of complex polynomials to the sphere, and let \(T_R\) map scattered Dirichlet trace to outgoing FF4 on the reference sphere. Use the affine traces \(H=H_0+P h\) with \(H_0\) from Proposition 222. Take \(h\) in the complex Hilbert space with squared norm \(\sum_{\ell\ge0} e^{2\ell^2}\|h_\ell\|_2^2\). It contains all polynomials, and its true scattered solution and all spatial derivatives depend continuously on \(h\) on every compact subset of punctured real space. Multiplying by \(P\) changes spherical degree by at most \(N\) in either direction. The sharp upper bound from Proposition 222 therefore persists, as does the exact oval. The far variations \(T_R(P\Pi)\) are dense in \(C^\infty(S^2)\): \(P\Pi\) is dense in \(L^2(S^2)\), since any vector orthogonal to it has product with \(P\) zero a.e. Each finite harmonic sum has a finite trace preimage, and \(T_R:L^2\to C^j\) is bounded for every \(j\).

Set \(\gamma=k/(16\pi^2)\) and \(Q(F)=\Im F(d)-\gamma\|F\|_2^2\). At any \(F\) its derivative on trace variations is the real part of
\[
 K_F(v)=-i(T_Rv)(d)-2\gamma\int_{S^2}(T_Rv)\bar F .
\]
Its restriction to \(P\Pi\) is nonzero. Otherwise the forward point evaluation would be a smooth angular density, by far variation density. Hence the level \(Q(T_R H)=0\) is a closed, regular real hypersurface in the Hilbert parameter. It reaches arbitrarily close in far topology to every specified physical \(F_*\). Choose a fixed polynomial direction giving nonzero real derivative at \(F_*\). For any sufficiently small interval about zero on this line the two ends have opposite signs at \(F_*\). Approximate \(F_*\) by the affine far fields and apply the intermediate value theorem along that same direction. This gives exact optical equality in any requested neighborhood.

For \(x=rn\), write \(L_x(v)\) for the punctured-space scattered value from a polynomial trace \(v\). We show that \(L_x,K_F\) are complex-linearly independent on \(P\Pi\) whenever \(r>0\) and \(x\) is outside the imposed oval. The kernel representing \(K_F\) on traces is entire on the complex angular quadric, with spherical coefficients bounded by \(C^{\ell+1}/\ell!\), directly from the multiplier of \(T_R\). At \(r=R,\ P(n)\ne0\), the point evaluation on traces multiplied by \(P\) cannot equal such a density.

At \(r\ne R\), \(L_x\) is invariant under rotations about \(n\), and on the zonal Legendre polynomial \(P_\ell(X)\), \(X=\omega\cdot n\), it has the value
\[
 t_\ell=h_\ell^{(1)}(kr)/h_\ell^{(1)}(kR),\qquad
 t_\ell=(R/r)^{\ell+1}(1+O_{r,R}(1/\ell)).
\]
Suppose \(L_x(v)=bK_F(v)\) for all \(v\in P\Pi\). For every rotation of \(P\) about \(n\), the action of \(L_x\) on its polynomial multiples is then integration against a rotated entire density. Put \(a=R/r\) and \(X_0=(a+a^{-1})/2>1\). Use complex angular coordinates \(u,v,X\) about \(n\), with \(uv=1-X^2\). The polynomial \(P\) cannot vanish identically on the entire complex circle \(X=X_0\). Indeed its whole zero curve is the irreducible double cover proved in Proposition 222, and is not contained in an affine plane: a linear relation in \(h,ch^N,n_2\) first loses its \(n_2\) coefficient by the two signs, then all remaining coefficients vanish. Equivalently the intersection with any plane not containing this curve is finite, by substituting \(n_1=ch^N,\ n_2^2=1-h^2-c^2h^{2N}\) and eliminating the square root.

Take a nonzero azimuthal coefficient of \(P\) on \(X=X_0\). As a polynomial on the quadric this coefficient is \(u^m b_m(X)\) or \(v^m b_m(X)\), \(m\ge0\). It is a finite linear combination of rotated copies of \(P\), by discrete Fourier projection for its finite angular degree. Multiplication by the opposite monomial gives the zonal polynomial \(J(X)=(1-X^2)^m b_m(X)\) with \(J(X_0)\ne0\). Our assumed linear dependence thus represents \(L_x(J(X)\,\cdot)\) by an entire density whose harmonic coefficients decay faster than every geometric sequence: rotation and fixed polynomial multiplication preserve this decay. But the Legendre recurrence
\[
 XP_\ell=\tfrac{\ell+1}{2\ell+1}P_{\ell+1}+
          \tfrac{\ell}{2\ell+1}P_{\ell-1}
\]
and the displayed ratio asymptotics give
\(L_x(JP_\ell)=(J(X_0)+o(1))t_\ell\). For each fixed polynomial degree this follows by iteration, using \(t_{\ell+j}/t_\ell\to a^j\). This sequence fails the asserted decay even for \(r>R\), proving independence.

It follows that the real tangent space of the optical level contains polynomial parameters giving both real directions of variation of the complex total at every indicated spatial point: one can set the complex functional \(K_F\) to zero and prescribe \(L_x\) arbitrarily. We give the transversality argument explicitly. On a compact spatial set outside the center and oval, choose finitely many such parameter directions whose evaluations span \(\mathbb C\) at each point of an open neighborhood, by continuity and compactness. Take a further direction with nonzero real optical derivative. The ordinary implicit function theorem restores exact optical equality with a scalar correction in this last direction, with correction differential zero at the parameter origin. On a sufficiently small finite-dimensional parameter ball the joint space-parameter evaluation remains a submersion near the chosen compact set. Its zero locus is a smooth submanifold. All these finite-dimensional maps and manifolds are real analytic, including the scalar correction since the optical equation is quadratic. Projection of the zero locus onto the parameter ball has arbitrarily small regular values. Here is a local proof of the critical-value assertion used in this step. On a connected analytic chart choose a nonidentically zero minor of the maximum differential rank. Where the minor is nonzero, the constant rank theorem gives either regular points or a lower-dimensional image of measure zero. The rank-zero case is constant on the chart. The zero set of the chosen minor is covered by countably many regular analytic hypersurface charts: at each zero take a vanishing partial derivative of the minor with a nonzero first derivative there, using the finite order of an analytic zero. A critical point of the original projection is critical for its restriction to any such hypersurface that contains it, since restriction cannot increase rank. Induction on source dimension gives measure zero for the remaining critical values. A countable chart cover proves the assertion. At each such parameter every spatial zero on the compact set has real differential of rank two. This equivalence follows by solving the tangent equation for the joint zero locus, since the joint evaluation has rank two. The property is open on each compact set by \(C^1\) continuity. Exhaust the punctured space minus the oval by compact sets. The Baire theorem for the closed optical level now gives a dense set of parameters having this property everywhere at once.

The selected total has only one-dimensional zero submanifolds locally off the oval and center. These two excluded sets cannot contain a smooth closed two-dimensional wall. If any original body produced the same far field, Rellich uniqueness on the remote exterior and real unique continuation on its connected own exterior with at most the center deleted would give this very total on its whole exterior away from the center. Its continuous exterior trace must vanish on its entire wall. Any wall patch avoiding the oval and center contradicts the rank-two zero property. Finally \(F\ne0\), since the outgoing solution with zero far would vanish on all punctured space and the incident plane itself has no zero on the imposed oval. This is a nonrealizability result for the constructed columns. It does not exclude two hard walls for other, actually realized columns.

# Proposition 224. The ball is characterized among all original walls by finite centered quadratic-factorial angular type

## statement

Center the single measured FF4 at any real point \(c\), meaning use coordinates \(x=c+y\) and incident normalization \(p(c)^{-1}\). Let \(f_\ell\) be the degree-\(\ell\) spherical harmonic projection of the resulting pattern, and set
\[
 L_c=\limsup_{\ell\to\infty}
          \big((\ell!)^2\|f_\ell\|_{L^\infty(S^2)}\big)^{1/\ell}.
\]
For every original body, \(L_c<\infty\) if and only if that body is a ball centered at \(c\). For that ball of radius \(a\), \(L_c=(ka)^2/4\). Thus this condition, if satisfied by the data, identifies the entire original body against arbitrary smooth competitors. A general physical match is not known to satisfy it at any center.

## proof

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
