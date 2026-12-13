# Proposition 340. A line count and real area inequality on every inverted physical continuation

## statement

Take the regular physical common hypersurface set \(\mathcal S\) of Proposition 282, retaining the markings reached from the real end. Use
\[
       s=\operatorname{dist}(\mathcal C_Z,\bar A),\qquad
       p=-s/(\delta+s)
\]
for a small rolling radius \(\delta>0\) as there. Choose any \(c\in A\), and write
\[
    \zeta=\frac{Z-c}{(Z-c)^2}=X+iV,\qquad
    R=|V|,\quad R_*=\operatorname{dist}(c,\partial A)^{-1},
    \qquad \Omega=dd^cR .
\]
Use \(d^c f=-df\circ i\). Let \(H\) be any smooth pluriharmonic or plurisuperharmonic function on this surface with \(H\ge R\). Examples include the constant \(R_*\) and
\[
                     H=\sqrt{R_*^2-|X|^2}.
\]
Write \(B\) for the regular real part of the surface in the inverted coordinates, with separate markings counted separately. For \(w\in S^2,\ b\in w^\perp\) count the marked surface points in the inverted coordinates
\[
                    \zeta=b+\lambda w,\qquad \Im\lambda>0 .
\]
Use the sum over transverse intersections, denoted by \(\sum_{w,b}\) inside the integral below. No algebraic or finite-degree surface hypothesis is made. One has
\[
\begin{split}
 &2\pi\int_B (-p)\,dS_\zeta
  +2\int_{S^2}\int_{w^\perp}\sum_{w,b}(-p)\,d^2b\,d\omega(w)
  +\int_{\mathcal S}(-p)(-dd^c H)\wedge\Omega\\
 &\hspace{15mm}\le \int_{\mathcal S}(H-R)\,dd^cp\wedge\Omega .           \tag{340.1}
\end{split}
\]
Quantities on marked points are evaluated by the inverse change of variables. All terms are nonnegative, possibly infinite. For example \(dS_\zeta=|x-c|^{-4}dS_x\) on an original real wall patch \(x\).

In particular the first two terms together are bounded by
\[
 R_*\,\liminf_{j\to\infty}
       \int_{\mathcal S}\psi_j(p)\,dp\wedge d^c p\wedge\Omega,          \tag{340.2}
\]
for any smooth nonnegative tests of mass one supported compactly in \((-1,0)\) with supports tending to zero. On nonreal smooth surface charts the integrands in (340.2) are locally bounded densities for fixed \(j\), even at distance ties. The limit is not replaced by an ordinary contact integral.

## proof

**Inversion.** The squared distance \(Q_c=(Z-c)^2\) is nonzero since the real characteristic circle misses \(\bar A\). The inversion is holomorphic with holomorphic inverse \(Z=c+\zeta/\zeta^2\). The circle of \(\zeta\) is exactly the real inversion of the circle of \(Z\), by
\[
 \left(\zeta-\frac{x-c}{|x-c|^2}\right)^2
              =\frac{(Z-x)^2}{Q_c |x-c|^2}.
\]
Neither circle passes through the corresponding inversion center. Thus the new circle lies strictly inside the real ball of radius \(R_*\). The mean squared distance from the origin on it is \(|X|^2+R^2<R_*^2\), including the singleton case. Concavity of the displayed square root function of \(X\) proves the superharmonicity on complex lines, hence its plurisuperharmonicity. The real differential of inversion is a reflection times the inverse squared distance, proving the area conversion.

**The two parts of the measure.** The function \(p\) is bounded negative plurisubharmonic by composing the potential in Proposition 282 with \(t\mapsto e^t-1\). Also \(R\) is continuous plurisubharmonic by convexity in the imaginary part. Use the local positive measure convention, approximation and integration by parts of Proposition 282, with \(R_\eta=(R^2+\eta^2)^{1/2}\) as smooth decreasing approximants. In particular \(\Omega^2\) denotes the limit of \((dd^c R_\eta)^2\). 

Off \(R=0\) let \(w=V/R,\ \ell=w\cdot X,\ b=X-\ell w\). Then
\[
            d^c R=-w\cdot dX=-d\ell+b\cdot dw,\qquad
            \Omega=\sum_j db_j\wedge dw_j .
\]
Its square on \(\mathcal S\) is twice the absolute pullback of the ordinary measure \(d^2b\,d\omega(w)\) on oriented lines. Indeed at a point rotate axes to make \(w=e_3\), so \(dw_3=0\) and the two remaining components give orthonormal base coordinates. The two horizontal components of \(db\) give Euclidean fiber coordinates up to base terms, which disappear in the full product. Positivity of the square fixes the sign. The fibers are exactly the indicated upper complex half-lines, and the critical set contributes zero to this pulled-back density. Change of variables on countably many disjointified regular charts gives the second term of (340.1). Every nonreal point occurs over just one such oriented line.

At any real point on the marked regular common hypersurface the two components are conjugate-reflected germs, including for the reversed square-root marking since each real source distance has real root there. Their first gradients are nonzero, and the two regular zero germs coincide. Hence this single hypersurface is conjugation invariant locally and is a graph real on its real parameters, by choosing a nonzero coordinate derivative for the implicit equation. In holomorphic graph coordinates \(z=x+it\) on it, \(R=|D\zeta_x t|+O(|t|^2)\) with smooth polar remainder. The tube calculation in Proposition 282 now has \(A_x=D\zeta_x\) with image the real tangent plane and coefficient one. Explicitly \(d^cR\) on \(t=\epsilon\theta\) tends with first derivatives to \(-P\cdot dx\), where
\[
         P=\frac{(D\zeta_x)^T D\zeta_x\theta}{|D\zeta_x\theta|}.
\]
As the unit \(\theta\) turns this describes the ellipse of area \(\pi\sqrt{\det((D\zeta_x)^T D\zeta_x)}\). Stokes on the small tube gives twice this area as density against \(d^2 x\), with positive sign in complex orientation. The term from differentiating a smooth test function tends to zero: the gradients of the smooth approximants are bounded on a compact chart and the trace mass of their Levi forms on the tube is \(O(\epsilon)\) by integrating once against a cutoff on the doubled tube. This proves that \(\Omega^2\) on the real locus is precisely \(2\pi\,dS_\zeta\).

**Weighted integration.** Put \(F=H-R\ge0\). The following exhaustion makes the comparison independent of all behavior at infinity and near singular points of the common hypersurface. Use
\[
       L=\log\big(|Q_c| R_*^2\big)\ge0,\qquad D=e\cdot\nabla U^+
\]
in the original coordinates. The product of the maximum and minimum distances to \(c\) on the real circle is \(|Q_c|\). The minimum is at least \(1/R_*\) and the maximum at least \(|Z-c|\), so \(L\to\infty\) uniformly on escape. Choose a real vector \(e\) such that \(D=0\) has zero measure for the positive locally finite measure \((\Omega-dd^cH)\wedge\Omega\). This follows by Fubini on a countable exhaustion since \(\nabla U^+\ne0\) everywhere on \(\mathcal S\).

Fix \(-1<h<0\), \(N>1\). On \(L<2N,\ p<h/2\) choose \(C_N\ge1\) bounding \(|D|\), possible by bounded targets with positive clearance, and the at most two choices of root markings on the connected material. Off \(D=0\) put
\[
                 f=p+L/N+\eta\log(C_N/|D|),\qquad \eta>0 .
\]
The part \(f\le h\) is compactly contained in this regular chart region of the surface. Indeed it stays in \(p\le h,\ L<N\), with \(|D|\) bounded away from zero. At any finite limit the simple graph chart and the common graph identity persist by the implicit function theorem and holomorphic uniqueness, passing to a marking subsequence. Local path access is preserved by joining to a nearby free point in the same chart. This proves compactness. Both terms added to \(p\) are pluriharmonic there.

Let \(\varphi\) be smooth convex, zero on \((-\infty,0]\), with \(0\le\varphi'\le1\), approximating positive part from below. Moving \(dd^c\) by parts with the compact weight \(\varphi(h-f)\) gives
\[
 \begin{split}
  \int\varphi(h-f)(\Omega-dd^cH)\wedge\Omega
      &=-\int F\,dd^c\big(\varphi(h-f)\big)\wedge\Omega\\
      &\le\int F\,\varphi'(h-f)\,dd^cp\wedge\Omega .
 \end{split}
\]
For smooth approximants one drops the term with negative coefficient \(-F\varphi''(h-f)\) times \(df\wedge d^cf\wedge\Omega\). To maintain that sign take \(R_\epsilon\) and \(H+\epsilon\) in \(F\), since \(R_\epsilon-R\le\epsilon\). Approximate \(p\) by the smooth plurisubharmonic functions from Proposition 282 on a compact neighborhood with margin, where the added pluriharmonic terms are smooth. All integrations have compact support for close approximants, using a cutoff identically one there if needed. Weak convergence of the positive mixed measures and uniform convergence of the multiplying functions prove the inequality.

Bound the right side by the full right side of (340.1). On the left take the positive-part limit, then \(\eta\downarrow0,\ N\uparrow\infty,\ h\uparrow0\), extending the weights by zero off their domain. Fatou's lemma gives (340.1), with the null set \(D=0\) harmless. No assertion about the area of a singular complex zero set at the cuts was needed.

Finally, with \(H=R_*\) bound \(F\le R_*\). For \(\psi=\psi_j\) put \(J(t)=\int_t^0\psi(a)\,da,\ P(t)=\int_t^0(a-t)\psi(a)\,da\). As in (5) of Proposition 282 use a nonnegative plurisubharmonic cutoff \(\chi\le1\) supported away from the singular set and infinity on the range needed for \(P(p)\). Integration by parts gives
\[
 \int\chi\psi(p)\,dp\wedge d^cp\wedge\Omega
     =\int\chi J(p)\,dd^cp\wedge\Omega+
                                \int P(p)\,dd^c\chi\wedge\Omega.
\]
The same regularizations apply, using \(dp\wedge d^cp=dd^c(Cp+p^2/2)-(C+p)dd^cp\) with \(C>1\) for convergence. The cutoff can be the smooth convex nonincreasing function of \(L/N+\eta\log(C_N/|D|)\) used in that proposition, since \(P(p)\) stays away from zero clearance on its support. Choose \(e\) also generic for \(dd^cp\wedge\Omega\), drop the last nonnegative term and exhaust as before. Then \(J(p)\to1\) pointwise as \(j\to\infty\), giving (340.2) by Fatou. Off real points \(\Omega\) is smooth and \(p\) locally Lipschitz. In these charts the first-derivative product agrees with the ordinary almost everywhere product, by local convolution and the same mixed-measure identity. Hence no separate singular measure on a transverse tie occurs at fixed test. Neither a uniform integral estimate as the support shrinks nor absence of concentration at a degeneration is implicit here.

# Proposition 341. The exact ordinary density of the inverted line test

## statement

On an actual regular ordinary contact chart \(Z=y+\lambda(n+i v)\) as in Proposition 291, simple on the ruling, put \(m=n+i v,\ e=\partial_\theta v,\ L=\Re(1/\lambda)+e\cdot d\nu[e]>0\), and \(C=i\lambda_\theta/\lambda\). In the original coordinates put
\[
       D=|y-c|^2,\quad h=m\cdot(y-c),\quad Q=D+2\lambda h .
\]
Then the local limiting measure of the integrals on the right of (340.2), **before** the multiplier \(R_*\), is
\[
 \frac{|\lambda| L}{\delta |Q|}
       \left(1+\frac{|D C+2\lambda\,e\cdot(y-c)|^2}{|Q|^2}\right)
                            dS_y\,d\theta .                         \tag{341.1}
\]
This conclusion tests against compactly supported functions in a regular chart up to its ordinary boundary. The angular derivative term is a square, and a single fixed inversion cannot be assumed to cancel it.

## proof

Let \(J=I-2(y-c)\otimes(y-c)/D\), the real reflection at the inversion point on the wall, so the real inversion has differential \(J/D\). In inverted coordinates,
\[
 y'=(y-c)/D,\quad n'=Jn,\quad v'=Jv,\quad e'=Je,\quad
              \zeta=y'+\lambda'(n'+i v'),\qquad \lambda'=\lambda/Q .
\]
Indeed this follows by subtracting \(y'\) from \(\zeta\) using \(Q=(Z-c)^2\). Take the normal pointing into the inverted fluid. The new clearance second derivative along the circle in arclength is \(L'=D L\): signed distance to the new surface, pulled back to the original neighborhood, is the old signed distance times a smooth factor with value \(1/D\) at the point by the normal derivative. The first circle derivative is zero, and arclength is scaled by \(1/D\). The transformed area element is \(D^{-2}dS_y\), and the tangent-circle angle has the same absolute differential at fixed \(y\). Direct differentiation gives
\[
         C'=i\partial_\theta\log\lambda'
                       =(D C+2\lambda\, e\cdot(y-c))/Q .
\]

Put \(\alpha'=v'\cdot dy'\). On the terminal the one-form \(d^cp\) equals \(-D\alpha'/\delta\). Let \(X_0\) be the angular vector on the new frame bundle, \(Y_0\) the horizontal lift of \(e'\) under the surface connection. These span \(\ker\alpha'\). Their images by the inverted contact map are the complex multiples \(i\lambda'\) and \(1+\lambda' e'\cdot d\nu'[e']\) of the same vector \(E'=e'-C'(n'+i v')\). This follows by differentiating the target graph as in Proposition 291: the images lie in its complex tangent plane and are annihilated by \(n'+iv'\); the intersection is a complex line by simplicity on the ruling. The area of the two scalar multiples in the coefficient plane is \(|\lambda'|^2 L'\).

On the complex line spanned by \(E'\), the value of \(dd^cR\) on \(E',iE'\) is
\[
             \frac{|\operatorname{proj}_{w^\perp}E'|^2}{R}
                 =\frac{1+|C'|^2}{|\lambda'|},\qquad w=V/R .
\]
Use the ordinary real Hessian of the Euclidean norm in \(V\) and the Hermitian norm of the projected vector. Here \(w\) is a real unit vector in \(\operatorname{span}(n',v')\), so projection leaves one unit of squared length from \(n'+i v'\), orthogonal to \(e'\). Wedging with \(d^cp\) thus gives the absolute terminal density
\[
              (D/\delta)|\lambda'| L'(1+|C'|^2)\,dS_{y'}\,d\theta .
\]
As the regular common hypersurface meets the clearance level transversely, ordinary integration in \(p\) from its free side proves convergence against test functions. Substitution yields (341.1).

In particular the potential removes a singular tie measure at each fixed tested level, while retaining a true angular derivative on the ordinary part. The formula supplies no universal upper bound from the number of ordinary roots alone.
