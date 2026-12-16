# NHC56-7. An exact finite-test failure retaining the whole equation and the same compact source

This is a countertest of finite inference, **not** a double-wall counterexample. Here the full exterior equation, compact-source relation, prescribed plane and outgoing condition all hold exactly. The missing requirement is the zero on each **entire** wall.

Fix any $k>0$, take the prescribed axis in the $z$ direction, and let the two geometric reference walls be concentric spheres of radii $1<R_A<R_B$. We use $x=z+i\rho$, $y=z-i\rho$, $X=1/x$, $Y=1/y$. Take any finite families as follows.

* Distinct unordered pairs $(x_i,y_i)$ of nonzero foci, $|x_i|,|y_i|\ge1$, $x_i\ne y_i$, and one specified determination at each. At each pair prescribe the value and finitely many derivatives purely in $x$ and purely in $y$ of the total. Mixed derivatives through those orders may also be prescribed if compatible with the three-dimensional meridian equation. Interior real axis points outside the unit ball may separately have any finite axial jets on their physical determinations.
* At any finite list of nonzero low positions $x_j$ with $|x_j|\ge1$, prescribe any finitely many distinct nonpositive Laurent coefficients $b_{-n}$ of the plus **cosine** of NHC56-2, on one determination at each. The paired positive modes then have the values in (1) there.
* Prescribe any finitely many derivatives of the far coefficient at finitely many angular parameters $\mu$. Use the coefficient of $e^{ikr}/r$.

All of these can be realized simultaneously by one axisymmetric field $e^{ikz}+V$ on $r>1$ with $V$ a true homogeneous outgoing Helmholtz solution there, with nontrivial smooth far field and the true sine and cosine of the same analytic source. For a prescription involving both signs use reflected conjugate nodes as well and respect symmetry and repeated determinations. The omitted axial disk is genuine: the outgoing axial trace and the fixed remote cosine have the whole unit circle as a natural boundary. For separated low and fixed remote arguments the short values are even bounded.

Thus, for example, one can prescribe arbitrary finite collections of full zero-wall jets at any finite points of the two spheres by taking there the jets of $\sin(k(r-R_D))/r$ on the corresponding sphere. These have nonzero normal derivative. This also covers the axial poles via the regular axial recurrence. One can include any finite list of additional common-zero tests at distinct off-diagonal ordinary or angular positions by adding the appropriate nodes to the first list. Prescribe additionally a nonzero value at one other real point of each sphere. These extra prescriptions explicitly ensure that the field fails the full boundary condition, so this construction does not decide the problem.

## 1. A background with a genuine missing disk

Use the axial source formula (2),(3) of NHC56-1 in the reverse direction, with
\[
           F^\circ(s)=\sum_{j\ge2}
                           e^{-\sqrt{j!}} s^{-j!},\qquad |s|>1 .
\]
This is smooth up to the circle since any fixed derivative order is dominated by a summable numerical series. It does not extend across a single boundary point. Indeed in the reciprocal variable at a root of unity $\zeta$ all sufficiently late powers take value 1. Apply the $l$th logarithmic derivative $(Z\partial_Z)^l$ at $\zeta$, with $l=\lfloor\sqrt{j!}\rfloor$. Its late terms add positively, including a term of size $e^{-\sqrt{j!}}(j!)^l$. The finitely many early terms are $O(C^l)$ at that fixed root. If analytic extension held there, the derivatives of the function in $\zeta e^u$ at $u=0$ would be bounded by $C^{l+1}l!$, contradicting this subsequence. Density of roots of unity suffices.

In detail take the analytic source
\[
         Q^\circ[g]=\frac1{2\pi i}
                \oint_{|t|=1} e^{ikt} F^\circ(t)g(t)\,dt
\]
and set $V^\circ=Q^\circ[e^{ikR_t}/R_t]$ with $R_t^2=(x-t)(y-t)$ and $R_0=r$ on the real axisymmetric exterior. Outside the real unit ball this is a smooth solution with the outgoing expansion by the uniformly convergent compact-source kernel, and its positive axial value is $e^{iks}F^\circ(s)$. The unweighted cosine and sine are the true two parts of this kernel, not separately fitted functions. The angular limits required in the tests exist. With $x$ approaching the unit circle and the opposite argument separated, the cosine costs an integrable $|x-t|^{-1/2}$ on that circle. The same is true at two distinct angular foci by separating neighborhoods. Higher derivatives are handled by a smooth partition on the source circle: next to $t=x$ use $\partial_x=-\partial_t-\partial_y$ on the kernel and integrate the holomorphic $t$ derivatives by parts in the circle parameter against the smooth coefficient. The separated $y$ derivatives retain only the $|x-t|^{-1/2}$ singularity. Do the converse at $t=y$. This argument first works for strictly exterior foci and passes to the boundary using the integrable angular bounds. The fixed Laurent coefficient tests also use a remote compact circle and have these limits. In particular no rough low chart distribution has been evaluated on the boundary here.

The same natural boundary holds for a fixed separated opposite cosine at any remote argument $y_0$ of sufficiently large modulus. To verify this assertion, choose a putative continuation point on the circle. In a small chart about that point move the source contour to a slightly larger physical circle through a slit ending at $x$, with the same square-root calculation as in NHC56-3. The slit may start at a fixed exterior point $a$ near the suspected continuation point and run to $x$ in a small disk, with the earlier part of the cut and the outer integral contributing a function holomorphic through the suspected point. Indeed keep those fixed earlier pieces a positive distance from the endpoint chart. Locally one obtains, apart from a nonzero constant and the holomorphic contribution,
\[
      h(x)=\int_a^x
          \frac{ e^{ikt} F^\circ(t)}{\sqrt{y_0-t}}\,
          \frac{\cos(k\sqrt{(x-t)(y_0-t)})}{\sqrt{x-t}}\,dt .       \tag{1}
\]
The formula is needed initially only in a thin exterior approach along the outward normal, where the segment avoids the unit disk. A branch is followed continuously. If $h$ extends through the suspected point, so does the Abel primitive $\int_a^z h(x)/\sqrt{z-x}\,dx$ along that approach. To justify this, retain an initial integration interval exterior with $x$ separated from $z$, and integrate the remaining part in the continued small disk by its straight-segment formula. Interchanging the two integrals on the exterior segment gives
\[
       \int_a^z f(t) K(z,t)\,dt,\quad
       f(t)=e^{ikt}F^\circ(t)/\sqrt{y_0-t},\quad
       K(z,t)=\int_0^1 \frac{\cos(k\sqrt{u(z-t)(y_0-t)})}
                                {\sqrt{u(1-u)}}\,du ,
\]
up to a consistent nonzero sign. The kernel is analytic with $K(t,t)=\pi$. Differentiation gives a Volterra equation of the second kind for $f$. An initial part away from the proposed endpoint is holomorphic forcing; from a nearby exterior point to the continuation point the iterated integral estimate $C^n l^n/n!$ gives the analytic extension of $f$, impossible. This proves the assertion. Adding a finite multipole at the origin below cannot remove either natural boundary, since its axial subtraction and fixed remote profiles extend locally across every point on this circle.

## 2. Independence of the finite tests on a true point multipole

Add the actual outgoing multipole $V^D=D(\partial_z)e^{ikr}/r$ with $D$ a complex polynomial to be selected. Its source action on any analytic kernel in $t$ is $D(-\partial_t)|_{t=0}$. Thus it suffices to show linear independence of the following finite list of analytic germs in $t$ at zero. Indeed any annihilating linear relation on all polynomials $D$ would make every Taylor coefficient of that same combination vanish.

For an off-diagonal pair the functions are
\[
     K(t;x,y)=\frac{e^{ik\sqrt{(x-t)(y-t)}}}{\sqrt{(x-t)(y-t)}},
         \quad \partial_x^j K,\quad \partial_y^j K
\]
for the specified pure derivatives. The choice of a sign for the range is retained. For a single low focus and a nonnegative $n$ the Laurent test kernel is a nonzero multiple of
\[
              (x-t)^{-1/2}J_n(k(x-t))
\]
by (3) of NHC56-4. For the far-field derivatives the kernels are $(-ikt)^j e^{-ik\mu t}$. A real axial focus $x=y=z$ has value kernel $e^{\pm ik(z-t)}/(\pm(z-t))$ and its derivatives in $z$, with the appropriate real determination.

Continue a putative relation along loops about the finitely many distinct foci in the $t$ plane. Each off-diagonal cosine component has the character changing sign just on loops about either of its **two** foci. Each Laurent kernel changes sign on the loop about its **one** focus. The sine part of $K$, the far-field kernels and the axial-pole kernels are unchanged. These characters are separated by averaging over the products of the single turns with the chosen character as multiplier. Explicitly two different characters cancel in this average by toggling one turn where they differ. The derivatives of the cosine have the same character, since local continuation of the kernel commutes with taking its derivative germs.

For one prescribed unordered pair the resulting combination of cosine derivatives must vanish. At $t=x$ the highest $x$ derivative of order $j\ge1$ has a nonzero leading power $(x-t)^{-j-1/2}$, whereas every pure $y$ derivative has order at most $(x-t)^{-1/2}$. Descending removes all $x$ derivatives. At $t=y$ remove all $y$ derivatives. The value kernel itself has nonzero cosine part, so it too has zero coefficient. For a single Laurent focus the distinct indices have different first powers $(x-t)^{n-1/2}$ by the Bessel series, giving independence. In the remaining relation the distinct axial poles and successive leading pole orders first remove all their coefficients. The remaining exponential polynomials are independent: applying the product of annihilating operators $\partial_t+ik\mu$ to sufficiently high powers for the other exponents isolates any selected polynomial, on which those other operators conjugate to invertible constant-plus-derivative maps. Thus there is no annihilating relation.

The map from complex polynomials to this finite list of values and derivatives is consequently onto. Specify the desired data after subtracting the plane and the fixed background. Mixed derivatives away from the diagonal are already determined by the pure ones through the mixed equation and its derivatives, since its coefficients are holomorphic there. On the real axis the even axial recursion supplies the full regular jets. The outgoing field $V^\circ+V^D$ is nontrivial because its demodulated axial value still has the natural boundary proved in Section 1. In particular its smooth far coefficient cannot vanish identically, by exterior uniqueness for a radiating field with zero far coefficient, or directly by the triangular axial moment identity in NHC56-1.

## 3. Scope

The model supplies no two complete zero walls, no finite expanding zero correspondence, and no claim of a prescribed marked law for any graph. It shows that the same-source PDE and the precise far-end normalization, even with a nondegenerate missing continuum and arbitrarily many exact pointwise pressures and Laurent and angular measurements, do not give the desired contradiction through **finite sampling alone**. The entire common-zero constraint remains essential.
