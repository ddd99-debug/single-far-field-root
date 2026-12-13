# Proposition 485. At the same exposed point the positive residual reverses its ordering in two line directions

## statement

In a distinct original match take a regular open exposed face contained in \(G_j\). At a point \(x_0\) with nonzero common conormal let \(\nu\) point into \(E\). Near the point let \(u\) be the smooth signed modulus of \(U_j\), positive on \(E\), negative on the continued side. Alternatively take \(u=PU_j\) for a real unit projection with positive projected conormal. In the first case take \(h=|U_j^0|,\,h_0=|f|\) globally; in the second take \(h=|P U_j^0|,\,h_0=|P f|\).

For a unit vector \(e\) transverse to the face, let
\[
 \mathcal R_e(h)=(\Delta_x+k^2(1+t\partial_t)) C_t^{\mathbb R e} h .
\]
Both residuals are nonnegative in distributions, and smooth at \((x_0,t)\) for sufficiently small \(t>0\). But
\[
 \mathcal R_e(h)(x_0,t)-\mathcal R_e(h_0)(x_0,t)
            =\frac{D^2u(x_0)[e,e]}{2(\nu\cdot e)^2}+O(t).            \tag{485.1}
\]
Every distinct original match has an open exposed patch and a label \(j\) on which the leading difference takes **both strict signs** as the direction changes, already for the full modulus. In particular even the finite positive averages of Proposition 482 cannot have ordered right sides for all parameters, despite the strict ordering of the averages on all slices seeing an omitted field.

There is also an unconditional test on a **single** actual original body at the prescribed plane. Some real projection \(v=P U_D^0\) has an interior regular zero at which \(h=|v|,\ h_0=v_+\) give both strict signs in (485.1). This latter test uses a scalar cut, without asserting a second physical wall.

## proof

At the face the actual continuation factors locally as a real defining function positive into \(E\) times a smooth nonzero complex factor. This follows by integration in the normal coordinate. Thus \(u\) is smooth in either case and \(\Delta u(x_0)=0\). For the signed modulus, rotate the field by minus the smooth argument of the factor and take the real part. The terms differentiating the rotation in the Laplacian vanish in real part at the wall, since \(U_j=0\) and its rotated first derivatives are real there. Locally \(h=|u|\), \(h_0=u_+\).

Orient \(e\) so \(e\cdot\nu>0\). Use \(x=b+ze\), and the graph \(z=\psi(b)\) of the face. Put \(w=z-\psi(b)\), \(c(b)=u_z(b,\psi(b))>0\). The upper transforms near the interface depend only on these local functions by (483.3). For each \(b\) and each of \(|u|,u_+\), the transform in a neighborhood of \(w=0\) has form
\[
                A_t(b)+B_t(b)w+w^2/(2t).
\]
Indeed subtract \(w^2/(2t)\) and rescale \(w=t r\) and values by \(1/t\). On bounded \(r\)-intervals the two smooth branches converge smoothly, from each side, to
\[
                    a_\pm(b)r-r^2/2,\qquad
        a_+=c,\qquad a_-=-c\ \text{or}\ 0 .
\]
They extend smoothly in \(t\) to zero on the separate branches. A common affine majorant tangent at two points \(r_-<0<r_+\) is determined by equality of derivatives to its slope and equality of the two tangent intercepts. At \(t=0\) the points are \(\pm(a_+-a_-)/2\) and the slope is \((a_++a_-)/2\). The Jacobian is invertible: after equating derivatives, the difference of intercepts has slope derivative \(r_+-r_-\ne0\), and both second derivatives are \(-1\). The implicit function theorem gives smooth endpoints, intercept and slope in \(b,t\). Strict concavity on either branch makes the affine line dominate both on every fixed sufficiently large rescaled interval for small \(t\). Between the endpoints the linear interpolation is attained by a two-point probability; no more distant points can improve it by the locality bound in Proposition 483. Hence the form above holds, with
\[
 A_t=O(t),\qquad
 B_t=0+O(t)\ \text{for }h,\quad B_t=c/2+O(t)\ \text{for }h_0 ,
\]
including two \(b\) derivatives and with \(t\partial_t\) of the errors of order \(O(t)\).

At \(w=0\) the Laplacian of this expression is
\[
       (1+|\nabla\psi|^2)/t+\Delta_b A_t
                       -2\nabla B_t\cdot\nabla\psi-B_t\Delta_b\psi.
\]
The common leading singularity cancels. The difference tends to \(\nabla c\cdot\nabla\psi+(c/2)\Delta_b\psi\). Expanding \(u=cw+u_{zz}(b,\psi)w^2/2+O(w^3)\) and using \(\Delta u=0\) on the face gives (485.1), since \(1+|\nabla\psi|^2=(\nu\cdot e)^{-2}\).

A farthest point of the union from any fixed interior center is a contact with an enclosing sphere, and every wall there has the same supporting normal. No two walls can meet there by the exposed transverse alternative of reference 27. A small exposed patch therefore lies in the other fluid. Its second fundamental form with normal into \(E\) is positive definite on a smaller patch by comparison to the enclosing sphere, using \(D\nu\) for the sign. The conormal cannot vanish on the whole patch by Cauchy continuation. At a nonzero point the tangential part of \(D^2u\) is the positive normal slope times that second fundamental form. Its trace in three dimensions is zero, so there are strict signs in the normal and in near-tangential transverse directions. The signs persist on smaller open sets of \(x,t\) about the chosen wall points for fixed sufficiently small \(t>0\).

An ordering of the right sides of (482.1) for all parameters would pass to the same ordering of the limiting residuals by the log-scale average in Proposition 483, applied to their difference. Both signs therefore occur already before passage to the limit, in the sense of failure of each putative universal distributional order.

For the single-body test, near infinity \(U_D\ne0\) and \(J=\Im(\overline U_D\nabla U_D)\to kd\ne0\). On no full outer neighborhood can \(\Im(\overline U_D D^2 U_D)\) vanish identically: that tensor is the symmetric gradient of \(J\). Its vanishing would give a rigid velocity there, by differentiating the skew derivative relations and cyclically permuting indices to get all second derivatives zero. The limit makes it constant \(kd\), hence constant throughout the connected fluid by real analyticity, contrary to zero on the wall. Take a far point with both tensors nonzero and project onto the imaginary component after rotating the value to the positive real axis by a **constant** phase. The resulting \(v\) is zero with nonzero gradient and nonzero trace-free Hessian. The same local calculation applies with \(u=v\), proving both signs. The positive-part form of Proposition 483 applies also to this cut.

# Proposition 486. Uniform independence of arbitrarily many translated omitted fields in a slab

## statement

Suppose the original pair is distinct with the same FF4. Use \(E,f,W_j\) of Proposition 473 and write
\[
 K=\mathbb R^3\setminus E,\quad h(e)=\max_K e\cdot x,\quad
 Z_j=(\Re W_j,\Im W_j),\quad Z=Z_1-Z_2 .
\]
Both entries in each row are extended functions on all of space. A label \(j\) is present at \(e\in S^2\) if a support point at height \(h(e)\) belongs to the **other** closed material. At least one label is present at every \(e\).

Fix \(s>0\) and \(L<\infty\), \(L\ge0\). For every finite set \(A\subset\mathbb R^3\) of points at mutual distances at least \(s\) in any slab \(a\le e\cdot t\le a+L\),
\[
 c\sum_{t\in A}|v_t|^2
 \le\int_{\mathbb R^3}\left|\sum_{t\in A}Z(x-t)v_t\right|^2 dx
 \le C\sum_{t\in A}|v_t|^2,\qquad v_t\in\mathbb C^2 .                 \tag{486.1}
\]
The constants \(0<c\le C\) need only the pair, \(s,L\). The same bounds hold using \(Z_j\) alone at every \(e\) where \(j\) is present. For a fixed \(e\) one may even assign independent two-component coefficients to **all present labels** at each site, with a positive lower bound depending also on \(e\). In this last assertion the sum of squared norms uses all assigned coefficients.

For \(L=0\) in each lower estimate one may integrate just over \(e\cdot x>a+h(e)-\epsilon\), for any fixed \(\epsilon>0\), allowing dependence on \(\epsilon\).

## proof

At any supporting height \(h(e)\) every point of \(K\) there belongs to a closed material. Otherwise it has an open fluid ball meeting the open free halfspace above and so belongs to \(E\). Both bodies cannot contain the point in their closures, since the two walls would have the same supporting tangent plane on \(\partial E\), excluded by the exposed contact theorem in local reference 27, Pharos e069ec44db95bf21 as used in Proposition 473. Consequently there are \(\delta,r>0\), independent of \(e\), with the following properties in \(h(e)-\delta< e\cdot x\le h(e)\).
At any point of \(K\) off the two walls in this strip the point is interior to exactly one material. The other total is in its own fluid at distance \(>r\) from its closed material. Its omitted field is precisely that total there. To see the uniformity, a sequence approaching supporting heights has a subsequence converging to a supporting point for a limiting normal. In a small ball there the other material is absent and the local fluid side of the supporting wall is connected to the free halfspace of the limiting support by an open subball. This whole local side belongs to \(E\). The conclusions follow by compactness. Shrink \(\delta\) to be less than \(r/3\). From every such active point the ray along \(e\) remains in the own exterior of that field, since a displacement of \(2\delta\) reaches the free halfspace.

Consider one site \(t\) and translate the coordinates to that site. Work inside a fixed ball \(B_R(0)\) containing \(K\) in its interior. Test only on its shallow strip \(e\cdot x>h(e)-\eta\), where \(0<\eta<\delta/4\). Suppose all other sites satisfy \(e\cdot(t'-t)\le\delta/4\), allowing arbitrarily deep negative displacements. On this strip the squared integral of the row sum controls the squared norm of the coefficients at the central site by a positive constant independent of all other coefficients and sites. For a fixed \(e\) this includes the independent present labels.

Indeed, only neighbors in \(\bar B_{2R}\) in these coordinates can contribute and their number is bounded by separation. If the assertion failed, take a sequence with central squared norm one and strip integral tending to zero. Extract a fixed number of neighbors with limiting separated positions and a limiting normal. For the single-label version presence is closed under this limit, by compactness of the supporting points. Choose a present label with nonzero limiting central coefficient, passing to a subsequence. In the difference version take any present label. Near a corresponding support point choose a small open ball in the limiting strip inside the opposite material with that central field active. Further shrink to a ball with closure missing every limiting translated wall and strictly in the strip. There is such a ball since finitely many smooth walls have empty interior. For all large indices the same active pattern holds there. In fact all translated arguments are above \(h(e)-\delta\) for their current normal and hence the alternatives off the walls are determined by material membership and the free side just proved. At each site there is at most one active field. The relevant real and imaginary functions converge uniformly on this ball to their corresponding translates.

These limiting functions are linearly independent even over \(\mathbb C\). Replace each real pair by \(U_j,\bar U_j\) in its own fluid, with the indicated shift. Any identity there continues to a full exterior neighborhood of infinity. Indeed all active arguments can simultaneously move along the limiting normal to the common free halfspace by the ray property. At infinity the finite plane sum must vanish, by the \(O(1/|x|)\) bound on the remainder and independence of the two opposite plane phases. Then the outgoing and incoming coefficients vanish separately by their radial oscillations. The outgoing coefficient is the common nonzero \(F\) times a finite exponential sum \(\sum_t b_t e^{-ik\theta\cdot t}\); the incoming one uses \(\bar F\) and the opposite sign. Here \(F\) cannot be identically zero by exterior uniqueness and the nonvanishing plane trace. Each exponential sum vanishes everywhere on the sphere by analyticity. The outgoing point-source sum with this pattern vanishes off the finite set of centers by Rellich uniqueness and continuation. Its pole at each distinct center forces that coefficient to vanish. This is the finite-site argument of native record 71-EP1 with the common far port now supplied by the cap. It makes the limiting Gram matrix on the small ball positive definite, hence gives a uniform lower bound there for all the active coefficients in the sequence, including the selected central one. This contradicts the assumed convergence even when other coefficients are unbounded.

For coplanar sites sum the estimates over their balls using bounded overlap, with \(\eta<\epsilon\). For the slab divide the sites by height into a bounded number of layers of width at most \(\delta/4\), starting at the highest. The same central estimate applies to all sites of the highest layer simultaneously. Subtract that layer and repeat. The upper bound in (486.1) follows from compact support and bounded overlap on the whole space, so each subtraction increases the residual norm by at most a fixed factor. There are at most \(1+\lceil 4L/\delta\rceil\) layers. This proves the lower and upper bounds. No field agreement in a hidden component and no connectedness of the complement of a large family of translated bodies was required.

# Proposition 487. Signed work of the actual wall against all its lattice displacements in a plane

## statement

Keep Proposition 486 and a present \(j\) at \(e\). Let \(Z_j\) be its two real entries, \(S_j=(\Delta+k^2) Z_j\) the row of true signed measures. Let \(\Lambda\subset e^\perp\) be any lattice of rank one or two of minimum spacing at least \(s>0\), \(V\) its span, \(\Lambda^*=\{\xi\in V:\xi\cdot t\in2\pi\mathbb Z\ (t\in\Lambda)\}\) and
\[
 H=h(e)+h(-e),\qquad
 b(\alpha)=\operatorname{dist}(\alpha,\Lambda^*),\qquad
 M(t)=\int S_j(dx)^t Z_j(x-t),\quad \alpha\in V .
\]
The superscript on the measure denotes transpose. The following finite trigonometric matrix has zero mean, is Hermitian and obeys
\[
 P(\alpha)=-\sum_{0\ne t\in\Lambda} e^{i\alpha\cdot t}M(t)
 \ \succeq\ c\left(b(\alpha)^2+\pi^2/H^2-k^2\right) I_2
 \quad\text{when } b(\alpha)^2+\pi^2/H^2\ge k^2.                   \tag{487.1}
\]
Here \(c>0\) needs only the fixed pair and \(s\). In fact use a rank two lattice and set
\[
 N(\alpha)=\#\{(\xi,m)\in\Lambda^*\times\mathbb N_{>0}:
            |\alpha+\xi|^2+m^2\pi^2/H^2\le k^2\}.
\]
When \(N(\alpha)<2\) at least \(2-N(\alpha)\) eigenvalues of \(P(\alpha)\) are strictly positive, even if \(\alpha\) admits a propagating mode.

In particular at each \(e\), for **every** unit \(n\perp e\) and \(0<a\le\pi/k\), writing \(u=Z_jv,\ \rho=S_jv\),
\[
 -\sum_{m\ne0}(-1)^m\int\overline{\rho(dx)}\,u(x-ma n)
 \ \ge\ c\,(\pi^2/a^2+\pi^2/H^2-k^2)|v|^2,\qquad v\in\mathbb C^2.  \tag{487.2}
\]
The constant is uniform for \(a\) bounded away from zero. In particular every such comb has a noncentral actual wall-to-room hit of nonzero pairing in each nonzero polarization. This uses signed work, not merely possible distances in the chamber.

## proof

In the notation of Proposition 473 the complex measure underlying \(S_j\) is \(LU_j^0-Lf\). It is supported on the true wall and \(\partial E\), where \(W_j=0\) on both. Thus \(M(0)=0\). The translated integrations by parts are legitimate by compact Lipschitz approximation in \(H^1\) and uniformly against the measures, for instance by convolution with a smooth approximate identity. They give \(M(-t)=M(t)^t\).

Periodize in the lattice directions with multiplier \(\exp(i\alpha\cdot t)\),
\[
 Y(x)=\sum_{t\in\Lambda}e^{i\alpha\cdot t}Z_j(x-t)v .
\]
Its norm on a fundamental region in \(V\) times \(V^\perp\) is at least \(\sqrt c|v|\). Indeed apply (486.1) to successively larger lattice boxes with coefficients \(e^{i\alpha\cdot t}v\) and divide by their numbers of sites. For each fixed displacement in the finite correlation sum the proportion retained tends to one, and unfolding gives exactly the squared cell norm. The same unfolding of the gradient form gives
\[
 \int_{\rm cell}(|\nabla Y|^2-k^2|Y|^2)=v^*P(\alpha)v .
\]
In the lattice span the Fourier modes have squared frequencies \(|\alpha+\xi|^2\). In the orthogonal direction \(e\) the support interval has length \(H\), with zero endpoint trace by extension, so its Dirichlet cost is at least \(\pi^2/H^2\). This proves (487.1), including the mean assertion since the constant coefficient vanishes. For rank two also expand in the sine series on that interval. Suppressing the indicated \(N\) complex coefficients costs at most \(N\) dimensions of \(v\), and every surviving nonzero \(v\) then has strictly positive energy by the norm bound. This proves the inertia assertion. Use \(\Lambda=\mathbb Za n,\alpha=\pi n/a\) for (487.2).

The zero constant term belongs to the individual omitted row. For \(Z_1-Z_2\) the translated norm assertion still holds but a mixed constant term cannot simply be deleted in hidden fluid.

# Proposition 488. A uniform lower bound on every sufficiently distant real Fourier plane, in both quadratures at once

## statement

For \(Z\) of Proposition 486, write
\[
 {\cal R}_{n,\lambda}Z(b)=\int_{\mathbb R}e^{-i\lambda t} Z(b+tn)\,dt,
 \qquad n\in S^2,\ b\in n^\perp .
\]
For some constants \(c,C,T>0\) depending on the actual original distinct equal pair,
\[
 c|v|^2\le \lambda^4\int_{n^\perp}|{\cal R}_{n,\lambda}Z(b)v|^2\,db
       \le C|v|^2\qquad (|\lambda|\ge T,\ v\in\mathbb C^2).           \tag{488.1}
\]
Equivalently the integral is the squared Fourier norm of \(Zv\) on \(\xi\cdot n=\lambda\) divided by \((2\pi)^2\), with negative sign in the Fourier exponential. This is a bound on individual planes with freely changing normal and polarization. No angular or radial averaging or removal of a wall patch in the definition of the transform is needed.

## proof

**The upper estimate.** Here \(Z\) is the real pair of \(U_1^0-U_2^0\), compact by exterior agreement. On almost every line the two individual walls have only finitely many transverse hits, by smooth projection and compactness. In the second derivative along this line the atom at each hit has coefficient
\[
          \pm|\nu\cdot n|\,(\Re q,\Im q)
\]
for the corresponding own conormal \(q=\partial_\nu U\), with signs \(+,-\) according to body. Indeed passage out of and into material gives the same derivative jump sign for a single zero extension. The regular second derivative is uniformly bounded and compactly supported for the difference. The sum of \(|\nu\cdot n|\) over all hits on a single wall is bounded uniformly. Take a smooth defining function agreeing with signed distance near that wall and constant of the appropriate sign away from a fixed tube on either side. Between consecutive zeros on a line its derivative has a zero by Rolle's theorem. The sum of the absolute slopes is thus bounded by the total variation of that derivative in a fixed enclosing ball plus twice its uniform bound. Bounded second derivatives suffice. Two distributional integrations by parts and bounded projected area prove the upper estimate.

**Supporting lines.** Fix a unit \(n\) and a unit \(e\perp n\). Use coordinates \((s,z,t)\) in an orthonormal frame with \(t\) along \(n\), \(z\) along \(e\), and let \(h=h(e)\). On the whole plane \(z=h\) the common field from above has a real analytic germ across the plane. At free points this follows immediately and at contacts it is the other true field by the supporting-point argument of Proposition 486. These germs agree on overlaps by agreement above. Its restriction to every line in the plane is nonzero as a function, since the unit incident modulus remains one and the scattered wave tends to zero at either end. In particular fix a supporting line \(s=s_0,z=h\) meeting \(K\). It meets \(K\) at finitely many points, because all such contacts are zeros of this analytic restriction and form a bounded set.

Near each contact the only wall present is a smooth graph \(z=H(s,t)\), with material below and \(H\le h\). The true analytic field of the absent body vanishes on the graph, by agreement on the outer side. Each \(H(s,\cdot)\) is real analytic in \(t\) on a small common interval around the contact coordinate, for all \(s\) near \(s_0\). Indeed one real component of the analytic field is nontrivial on the two-dimensional slice at \(s_0\) by the line observation, and the same holds for all nearby \(s\) by a fixed nonzero value. We give the elementary smooth-root justification.

If \(F(t,y)\) is a nonzero analytic germ with smooth root \(y=f(t)\) near \(t=0\), some \(\partial_y^l F(t,f(t))\) has finite vanishing order, since otherwise the full Taylor series after the smooth shear \(y\mapsto y+f(t)\) vanishes. Take the least such \(l\ge1\), \(G=\partial_y^{l-1}F\), and \(m\) the order of \(G_y(t,f(t))\). Let \(p\) be the Taylor polynomial of \(f\) through degree \(N>m\). The analytic expression \(G(t,p(t)+t^N u)\) is divisible by \(t^{N+m}\). After division its value at \(t=0\) is a nonzero multiple of \(u\), by flatness of \(G(t,f(t))\) and the order of \(G_y\). The analytic implicit function theorem gives an analytic \(u(t)\) with \(u(0)=0\), with the same Taylor series as \((f-p)/t^N\) by formal uniqueness. Thus \(\tilde f=p+t^N u\) is analytic with the jets of \(f\), and \(F(t,\tilde f(t))=0\) by analyticity. Divide \(F\) by the largest power of \(y-\tilde f(t)\) common to it. The quotient evaluated at \(\tilde f\) has finite order and hence is nonzero at \(f(t)\) for sufficiently small \(t\ne0\) by equality of jets. This proves \(f=\tilde f\).

The function \(H(s_0,\cdot)\) has a strict maximum of finite even order at its contact. On each side it has nonvanishing first and second derivatives close to but off that point. For \(z<h\) sufficiently close to \(h\) at \(s=s_0\) there are exactly two transverse hits per contact, and no others by compactness. Keep a small open rectangle \(B\) about this base \((s_0,z)\) on which the complete list of \(n\)-hits is smooth, \(t=T_a(b),\ b=(s,z)\), with \(\partial_z^2 T_a\ne0\) for every hit. Shrink inside so each difference \(T_a-T_b\) of distinct hit functions is either constant or has nowhere vanishing gradient, by successively taking smaller open sets for finitely many pairs. We use indices \(a,b\) for hits only in such differences. Constant differences partition the hits into groups. All balls, contact intervals and rectangles can be taken arbitrarily near the initial contacts. In particular each translated graph within a group can be evaluated in the ball of analyticity of its corresponding absent-body field even when \(t\) on a chosen representative graph is moved up to the nearest critical point of \(H(s,\cdot)\) on its rising-height side. To check this last choice, first choose the finite contact balls. Choose shorter \(t\)-intervals about each contact with endpoints strictly below \(h\), of lengths much smaller than the radii of every ball. Take the level so close to \(h\) and the \(s\)-range so small that the endpoints stay below the level and all hits are in the shorter intervals. Moving in the rising direction reaches a first critical point inside that interval. The shifts within a group at the starting hits carry one such neighborhood into the prescribed larger balls by the length margin.

**Changing directions.** If the lower bound fails take \(\lambda_i\to+\infty\), \(n_i\to n\) and unit \(v_i\to v\) making the scaled norms tend to zero. Negative frequencies can be treated by reversal. Write \(n_i=(n+w_i)/|n+w_i|\) with \(w_i\perp n\), and \(\ell_i=\lambda_i |n+w_i|\). When \(w_i\ne0\) pass to a subsequence so \(w_i/|w_i|\to e\) and \(\ell_i|w_i|\to B_*\in[0,\infty]\). If \(w_i=0\) throughout, use any \(e\perp n\) and \(B_*=0\). Use precisely this \(e\) for the preceding supporting line construction.

Parametrize the new lines by \(b+t(n+w_i)\) starting on \(n^\perp\). Projection to \(n_i^\perp\) has area Jacobian approaching one, and changing the longitudinal origin only multiplies the line transform by a unit phase. The new times \(T_{a,i}\) solve \(T_{a,i}=T_a(b+w_i T_{a,i})\). On a smaller rectangle all hits are retained, and smoothly with all fixed derivatives
\[
 T_{a,i}=T_a+T_a\,w_i\cdot\nabla T_a+O(|w_i|^2).
\]
Two integrations by parts as above now imply
\[
             \sum_a A_{a,i}(b)e^{-i\ell_i T_{a,i}(b)}
                      \ \longrightarrow\ 0\quad\text{in }L^2(B).   \tag{488.2}
\]
Here the amplitudes converge smoothly on compact subrectangles to
\(A_a=\pm|\nu_a\cdot n|\,(\Re q_a,\Im q_a)v\).
The extra length factors tend to one. The regular second derivative contributes \(O(1/\ell_i)\) by one more interval integration, since on this rectangle there are uniformly finitely many hits and bounded one-sided third derivatives. Integrating squared modulus against smooth compactly supported nonnegative cutoffs, the cross terms between different groups tend to zero by integration by parts in the direction of the nonzero phase gradient.

Within a group write \(T_a=T+c_a\) for distinct constants \(c_a\), one of which is zero. The difference from its representative becomes
\[
           T_{a,i}-T_{\mathrm{rep},i}
                    =c_a+c_a w_i\cdot\nabla T+O(|w_i|^2).
\]
If \(B_*=\infty\) all cross terms in this group tend to zero as well, since the phase difference after removing its constant and dividing by \(\ell_i|w_i|\) tends smoothly to a nonzero constant times \(\partial_z T\), whose \(z\)-derivative does not vanish. No individual \(A_a\) vanishes identically on an open rectangle. In fact the true absent-body field on this wall gives the same normal derivative as the own field from the exterior. If the selected combination vanished, it would have zero Cauchy data, hence vanish in its connected exterior, inconsistent with the two independent real phases of the plane at infinity. This contradicts (488.2).

For \(B_*<\infty\) take limits \(d_a\) of \(e^{-i\ell_i c_a}\) of modulus one. Each group separately must satisfy
\[
                \sum_a d_a A_a(b)\exp(-iB_* c_a\partial_z T(b))=0
                           \quad\text{on }B.                       \tag{488.3}
\]
For \(B_*=0\) all the translated wall germs coincide, with normals cooriented by their positive \(e\)-component. Removing the common nonzero absolute normal factor gives zero normal derivative of a combination of translated true absent-body fields in the real pair basis, with nonzero coefficients. Its Dirichlet data also vanish. The simultaneous outward ray and the far independence in Proposition 486 prohibit this identity.

Finally if \(0<B_*<\infty\), remove from each group the common factor \(|\nu\cdot n|/(\nu\cdot e)>0\), leaving signed \(e\)-derivatives of the absent-body fields. Parametrize the representative by \(z=H(s,t)\). Now \(\partial_zT=1/H_t(s,t)\). Fix an \(s\) for which at least one coefficient function in (488.3) is nonzero somewhere. These new coefficient functions are real analytic in \(t\) up to and across the indicated first critical point of \(H\), being evaluations of analytic fields on that graph translated by \(c_a n\). Equation (488.3) continues along the interval to the critical point from one side. The reciprocal derivative has a pole of finite positive order there. Exponentials of distinct constant multiples \(-iB_* c_a\) of this pole are independent over analytic germs. Indeed complexify \(t\) locally and approach along a ray on which the leading real parts are strictly ordered. Among nonzero coefficient germs the largest exponential dominates all the others, since each nonzero germ has only finite order. This is impossible. All cases have led to contradiction, proving (488.1).

The estimate uses the full signed discrepancy in the volume, with both true fields in every hidden fluid. The frequencies \(\lambda\) are transform parameters of that single compact difference, not new physical frequencies.

# Proposition 489. Only finitely many affine Fourier planes can lose a quadrature, even with independent choices of complex polarization

## statement

Continue with the compact row \(Z\) of Proposition 488. The following list of **unoriented affine planes in all of real frequency space** is finite:
\[
 \{\Pi:\text{ for some }v_\Pi\in\mathbb C^2\setminus0,\ 
                  \widehat Z(\xi)v_\Pi=0\text{ on }\Pi\}.
\]
The list is unchanged for the row of signed physical source differences \((\Delta+k^2)Z\). Thus except for finitely many axes \(n\) one has a true norm equivalence
\[
 \left\|\int Z(\cdot-tn)g(t)\,dt\right\|_{L^2(\mathbb R^3)}
                \asymp \|g\|_{H^{-2}(\mathbb R;\mathbb C^2)}         \tag{489.1}
\]
for the full complex pair of filters, defined by completion from smooth rapidly decreasing filters. The constants are uniform on closed sets of axes avoiding the finite list of normals. For filters confined to intervals of given finite length, (489.1) is uniform in **all** axes and all interval positions.

## proof

Write \(A,B\) for the two entire entries of \(\widehat Z\). Multiplication by \(k^2-|\xi|^2\) does not change the list because no plane is contained in the mass sphere. By Proposition 488 all listed offsets are bounded.

We use the elementary fact that if an entire function on complexified Euclidean space vanishes on infinitely many distinct real affine hyperplanes with bounded offsets, then it is identically zero. Pass to converging unit normals and offsets. Fix a vector not perpendicular to the limiting normal. Lines through a dense set of base points in that direction meet the hyperplanes in infinitely many distinct points with bounded parameter. Indeed one need only avoid the countably many proper affine conditions for equality of two intersection parameters and discard finitely many initially parallel planes. The one-variable identity theorem and continuity prove the fact. This is the bounded-offset argument in 71-YF5.

No fixed polarization works on infinitely many planes by this fact and Proposition 488. Suppose there are infinitely many listed planes and choose a sequence with pairwise distinct projective polarizations and normals converging after orientation. Suppose first infinitely many are parallel. Then for every fixed tangential derivative \(D\), \(A\,DB-B\,DA\) vanishes on those planes and hence everywhere. On every parallel real plane where \(A\) does not vanish identically, \(B/A\) is locally constant where defined, so one polarization annihilates the pair on the whole plane by continuation. If \(A\) vanishes identically the conclusion is immediate. This contradicts Proposition 488 at large offsets.

Otherwise take distinct normal lines and select one member \(\Pi_0\) with normal not parallel to the limit and with at least one of \(A,B\) nontrivial on it. The exceptional identically zero restrictions can only occur finitely often. Intersection lines with the tail planes have bounded offsets in \(\Pi_0\), as the angles stay separated from zero. Both functions vanish on all the lines since the polarizations are distinct. By the elementary fact applied within \(\Pi_0\) there are finitely many such lines. Infinitely many of the planes therefore contain the same line.

Choose coordinates \(y_1,y_2,z\) in frequency space centered on that line with the line the \(z\)-axis. Expand both functions in Taylor series at the origin in these coordinates. Choose a power of \(z\) and a homogeneous degree in \((y_1,y_2)\) for which the resulting polynomial row \((P,Q)\) is nonzero. On each of the pencil planes write \(y=t u\) with a fixed real unit two-vector \(u\) for that plane. Comparing coefficients of the two variables \(t,z\) gives \((P(u),Q(u))v_\Pi=0\). Consequently \(A Q-B P=0\) on each plane and hence identically by the elementary fact. Both polynomials here are independent of the axial frequency \(z\).

This polynomial identity is impossible at the true supplied end. In physical space it is a constant-coefficient differential row on \(Z\), with symbols \(Q,-P\) in the original frequency variables. On an open ball just inside a supporting face, \(Z\) agrees up to sign with the real pair of one true exterior solution, by Proposition 486. Thus the row annihilates that solution in the real pair basis throughout its connected own exterior by analytic continuation. In the basis \(U,\bar U\) the two resulting polynomial symbols are independent of the axial frequency as before. The plane part must vanish by decay of the differentiated scattered terms. The outgoing and incoming \(1/r\) coefficients then vanish separately. They are respectively the first symbol at \(k\theta\) times \(F(\theta)\) and the second at \(-k\theta\) times \(\bar F(\theta)\), with the common FF4 normalization. The expansion after finitely many derivatives follows by differentiation of the compact layer kernel. Since \(F\) is nontrivial the two symbols vanish on the sphere, hence on its projection disk and identically. This contradicts the chosen nonzero Taylor row and proves finiteness.

For (489.1) use the Fourier transform of the convolution and integrate over parallel planes. The matrix in (488.1) before multiplication by \(\lambda^4\) is continuous in \((n,\lambda)\), by the line formula, compact support and continuity of \(Z\) in rotating coordinate frames. This gives the claims for all filters away from the finite set of axes. For all axes one has the same upper bound and a lower bound on the part of the weighted Fourier norm in \(|\lambda|>T\). On a fixed compact support interval that part controls the full \(H^{-2}\) norm. Otherwise take unit filters with this tail tending to zero and extract a weak limit. On the low band their Fourier transforms converge uniformly along a subsequence by pairing with smoothly cut off exponentials on the interval and using the same bounded \(H^2\) tests for the first frequency derivative. Hence the weak limit has full norm there and vanishes off the band. Its compact support implies an entire Fourier transform, a contradiction. Translating the interval changes only a unit Fourier phase.

The signed pressure filters here would need spatial line information. FF4 fixes only values on the mass sphere.
