# NPN. Exact absorption criterion and finite exceptional foci of the oblique problem

This note uses the weighted three-dimensional axial equations throughout. It does not conclude that matching a prescribed plane forces matching a finite point source.

Work on the positive meridian. Let \(c\) be an axial point strictly below the body (below both bodies when comparing). Translate the axial coordinate so \(z=0\) at \(c\), take \(d=e_3\), and write \(r^2=\rho^2+z^2,\ \mu=z/r,\ x=r+z,\ y=r-z,\ p=e^{ikz}\). Multiplication of the physical plane and its total by the same unit phase accounts for this coordinate choice. For each comparison the original prescribed plane is unchanged in physical space. The symbol \(U\) below can also stand for an auxiliary axial solution; only the last application assumes a true plane-wave match.

Use \(\tau=(\nu_z,-\nu_\rho)\), \(J(v_\rho,v_z)=(v_z,-v_\rho)\), \(a=\rho/x\), and set
\[
 w=\bar p U,\quad dC=\rho(w_z+2ik w)d\rho-\rho w_\rho dz,\quad
 H=C-xw,\quad D=r e^{-ikr}U,\quad
 A=e^{-iky}(aI-J).
\]
The letter \(A\) inside differential operators denotes this coefficient matrix. In obstacle names \(A\) is the inner body. The form defining \(C\) is closed. On non-simply-connected meridians take local primitives whose differences on overlaps are constants. Use gradients globally, and where values are needed take finite compact slits with both faces kept. In an exterior normalize on the lower free axis by \(C=0\), reaching the upper side via the remote meridian half-circles. As in N78 a toroidal obstacle may require a slit joining its section to the axis above the focus. No slit on the far end is necessary.

## NPN-01. An exact primal and transpose pair

The identities for the forward transformation are
\[
     \nabla D=-\tfrac12 JA\nabla H,\qquad
     \operatorname{div}(A\nabla H)=0,\qquad
     \nu\cdot A\nabla H=e^{-iky}(a H_\nu+H_\tau)=-2D_\tau .              \tag{1}
\]
For the last sign, \(D_\tau=-\tfrac12 (J\nu)\cdot JA\nabla H\). For the first equality insert \(\nabla H=\rho J\nabla w-x\nabla w+(2ik\rho e_\rho-\nabla x)w\) and \(D=r e^{-iky}w\); use \(\rho^2=xy,\ x+y=2r\). Taking the curl proves the divergence equation. In ordinary meridian coordinates it is
\[
   \Delta_2 H+\nabla\log a\cdot\nabla H+2ik H_z=0.
\]
Indeed \(J\nabla y/a=-\nabla r-e_z\), so expanding the divergence gives this drift. It is the equation underlying N78, in which the absorbing variable is \(p H/\sqrt x\). Conversely, local inversion of the first formula in (1) gives the original equation: \(D\) has
\[
 \operatorname{div}\big(A^{-1}\nabla D\big)=0,\qquad
 A^{-1}=\frac{e^{iky}}{2r}(\rho I+xJ).
\]
Divide by its scalar part to get
\(\Delta_{\rm ax}D+(2ik-2/r)\partial_r D=0\), with
\(\Delta_{\rm ax}=\partial_\rho^2+\rho^{-1}\partial_\rho+\partial_z^2\). This is exactly the Helmholtz equation for \(U=e^{ikr}D/r\) off the focus. Reversing the first algebraic identity shows that \(H\) is the transform of this \(U\) up to an additive constant. Shifting \(D\) by a constant adds an outgoing monopole to \(U\) without changing \(\nabla H\).

The bilinear transpose also has a simple physical meaning. Write
\[
 B=(A^T)^{-1}=\frac{e^{iky}}{2r}(\rho I-xJ),\qquad
 E=pV,\qquad \nabla G=JB\nabla E
        =\frac{e^{iky}}{2r}(xI+\rho J)\nabla E .
\]
Then \(\operatorname{div}(B\nabla E)=0\) is
\(\Delta_{\rm ax}E-2ikE_z=0\), precisely the Helmholtz equation for \(V\). To see the opposite drift, the two meridian first-order coefficients for \(A^{-1}\) and \(B\) add to twice \(\nabla\log(e^{iky}\rho/(2r))\); the skew terms cancel. Hence \(\nabla G\) has a local potential and \(A^T\nabla G=J\nabla E\). It follows that
\[
 \operatorname{div}(A^T\nabla G)=0,\qquad
 \nu\cdot A^T\nabla G=-E_\tau .
\]
On a zero wall of \(V\), this is the homogeneous opposite oblique condition \(aG_\nu-G_\tau=0\). Neither statement requires a single-valued \(G\).

## NPN-02. The finite norm implies Sommerfeld without a growth assumption

Let \(U\) be any axial classical Helmholtz solution outside some ball, regular on both free axes, with no radiation condition or a priori growth restriction. Use the above transform on the whole far quadrant with its south-axis normalization. Then
\[
 \int_{R_0}^\infty\int_{-1}^1 \frac{|H(r,\mu)|^2}{1+\mu}\,d\mu\,dr
               <\infty
       \quad\Longleftrightarrow\quad U\ \text{is outgoing}.             \tag{2}
\]
The integral equals the N78 tail \(\int\rho |H|^2/(rx)\,d\rho dz\). The reverse implication follows from the N78 compact-source expansion; in detail \(U=e^{ikr}f(r,\mu)/r\) with \(f_\mu=O(1),\ f_r=O(r^{-2})\), including angular derivatives. The identity
\[
 (\partial_\mu-ikr)(pH)
       =-r\big[(\partial_r-ik)(rU)+(1+\mu)U_\mu\big]                      \tag{3}
\]
follows from \(C_\mu=-r^2(w_r+2ik\mu w)\). Thus \(H_\mu=-e^{ikr(1-\mu)}(r f_r+(1+\mu) f_\mu)\). Integrate from \(-1\), estimating the first term directly and the second by integration by parts in \(\mu\), to get \(H=O((1+\mu)/r)\).

For the forward implication let \(\eta(\mu)\) be any polynomial with \(\eta(1)=0\). Integrating (3) by parts gives
\[
 (\partial_r-ik)\left(r\int_{-1}^1 \eta U\,d\mu\right)
 =\int_{-1}^1 (r^{-1}\eta'+ik\eta)pH\,d\mu
     +\int_{-1}^1 \big[(1+\mu)\eta\big]'U\,d\mu .
\]
There is no endpoint error: \(H(-1)=0,\ \eta(1)=0\), and \((1+\mu)\eta\) vanishes at both ends. The first integral lies in \(L^2(dr)\) by (2). The second is a finite linear combination of Legendre coefficients of \(U\). Each coefficient separately satisfies its scalar spherical Helmholtz equation, by the polar equation and regularity at the poles, and hence is a fixed linear combination of the two spherical Hankel solutions. Thus each is \(O(r^{-1})\), with no uniform-in-order estimate needed. The right side is in \(L^2(dr)\).

For every polynomial \(\eta\), define \(b(\eta)\) by the incoming constant in
\[
     r\int_{-1}^1\eta U\,d\mu
       =e^{ikr}a(\eta)+e^{-ikr}b(\eta)+O(r^{-1})
\]
with differentiated remainders. The preceding identity gives \(b(\eta)=0\) whenever \(\eta(1)=0\). Therefore \(b(\eta)=b(1)\eta(1)\), with \(b(1)\) denoting the constant-polynomial value. One integration by parts, and a second on the residual, show
\[
   r\int_{-1}^1\eta e^{-ikr\mu}\,d\mu
    =\frac{\eta(-1)e^{ikr}-\eta(1)e^{-ikr}}{ik}+O(r^{-1}).
\]
Thus for a suitable \(\beta\), every spherical coefficient of \(U-\beta e^{-ikz}\) is outgoing. This implies the full Sommerfeld condition: take the ordinary outgoing Dirichlet solution on a fixed enclosing sphere with that trace. Each spherical coefficient of the difference is an outgoing radial mode zero at the sphere, hence zero since the real and imaginary radial solutions have nonzero Wronskian. Completeness on every sphere gives equality.

Finally the transform of \(U=e^{-ikz}\) is \(H=-x e^{-2ikz}\), since \(w=e^{-2ikz}\) makes \(dC=0\). This cannot have finite norm. The outgoing remainder has finite norm by the already proved direction, so \(\beta=0\). This last step removes the entire exceptional incoming atom; the polynomial tests alone would not do so.

## NPN-03. The full exterior kernel of the homogeneous oblique problem

We specify the physical regularity class. Use a smooth solution \(H\) of (1) with single-valued gradient and local branches differing by constants, satisfying \(aH_\nu+H_\tau=0\) for \(\rho>0\) on the complete wall. At ordinary upper-axis pieces require smooth radial-even local branches. Below the focus take \(H=O(\rho^2)\) smooth radial-even on the normalized branch. Near the free focus require \(H=x T\) with \(T,\nabla T\) bounded away from the point and uniformly as it is approached. Impose (2)'s finite tail. These conditions are necessary for a transform of a smooth physical outgoing exterior field: near the focus \(C=\rho^2 b\) with smooth even \(b\), so \(T=yb-w\). Slits, if used, are as above, with matching gradients and additive jumps. The requirements concern this exterior auxiliary problem and introduce no hypothesis on an obstacle.

The kernel is exactly one complex dimension. In fact (1) defines a globally single-valued \(D\) up to a constant on the positive exterior meridian. The only possible interior hole is the toroidal section, and the period of \(dD\) around it is zero since \(D_\tau=0\) on that wall. The meridian topology follows from the regular connected rotational wall and connected material and exterior, as in the meridian disk and annulus descriptions of R1747. The inverse gradient is bounded near the focus: \((I+aJ)\nabla x=2\nabla r\) and \(x(I+aJ)=xI+\rho J\). It follows that \(D\) has a limit at that point, and after subtracting it \(D=O(r)\). On the axis away from the focus the inverse gradient has radial component odd smooth and vertical component even smooth by (1); on the south axis use \(H=\rho^2 b\) and \(a=y/\rho\). Thus \(U=e^{ikr}D/r\) is a regular axisymmetric Helmholtz solution across all free axis segments and bounded at the deleted focus. Its isolated singularity is removable, for instance by spherical expansion about the focus where boundedness excludes the singular radial modes.

The reconstructed \(U\) is outgoing by (2). The transform from this \(U\) and the original \(H\) have equal gradients by (1) and equal southern normalization. Its trace is \(\alpha e^{ikr}/r\) on the complete connected wall since \(D\) is constant there. The outgoing exterior Dirichlet problem with that trace has exactly one solution for each \(\alpha\). Conversely its transform satisfies all the stated conditions, and it can vanish identically only when \(D\) is constant, which with regularity at the focus gives \(U=0\), hence \(\alpha=0\). This proves the dimension claim.

## NPN-04. Generic exact recovery of shell modes and finite exceptional foci

Assume now the actual prescribed pure-plane nested match, with \(u\) the inner total field and \(s=u-p\) the physical scattered field. The shell \(E_k\) below denotes the full axial Dirichlet eigenspace, of finite complex dimension \(m\). This section varies only auxiliary axial foci below the bodies.

On the shell a smooth solution of (1) with single-valued gradient, local additive branches and regular radial-even axis behavior, homogeneous on both banks, has a single-valued inverse \(D\). Indeed any hole in the positive meridian is generated by the inner section and the tangential derivative is zero there. The focus is outside the shell, so the inverse \(U\) has traces \(\alpha_A e^{ikr}/r,\alpha_B e^{ikr}/r\). Subtracting \(\alpha_A e^{ikr}/r\) yields a shell solution zero on \(A\). Green's identity against the actual shell eigenfunction \(u\) implies
\[
       (\alpha_B-\alpha_A)\int_{\Gamma_B}
                   \frac{e^{ikr}}r\,\partial_{\nu_B}u\,dS=0.              \tag{4}
\]
The integral equals \(-4\pi s(c)\) by the actual outgoing pressure representation (after the same harmless phase choice). Thus if \(s(c)\ne0\) the two constants agree, and subtraction of this one global monopole recovers an exact shell mode. Conversely each shell mode supplies such a gradient. Modulo additive constants in \(H\), this is a bijection: the inverse \(D\) was unique up to a constant, and a pole wave which vanishes on a complete wall has zero coefficient. No artificial regularity through the inner wall is required.

There are at most finitely many lower-axis foci with \(s(c)=0\). The scattered field is analytic on the free ray. If it vanished on an interval, axial regularity and the Helmholtz recursion in even powers of \(\rho\) would give zero on an open set, impossible by unique continuation and the hard wall. Use a fixed physical origin for this argument. At negative infinity the compact-layer formula gives \(s(c)=e^{ikL}L^{-1}b(1/L)\), \(L\) the positive axial distance from that origin and \(b\) holomorphic near zero: expand the distance to each compact source as \(L\) times a square root analytic at \(1/L=0\) with value one. It cannot be identically zero, so there are no zeros sufficiently far down the ray. At its upper endpoint (the lowest height of the outer body), either the axis remains free or the point is on the outer wall where \(s=-p\ne0\). This excludes accumulation at that endpoint.

For every other focus a nonzero element of the exterior homogeneous oblique kernel for the inner obstacle which satisfies the same homogeneous condition on the outer wall forces a genuine common point-source experiment at \(c\). Indeed NPN-03 gives its regular outgoing inverse \(U\), the inner trace coefficient is nonzero, and (4) gives equality of the two coefficients. Subtracting the incident monopole with that coefficient and normalizing gives the actual point-source total with both zero walls. The converse follows by transforming its regular outgoing scattered part. These statements concern auxiliary sources only.

There can be at most \(m-2\) distinct foci producing such common point-source experiments. Each supplies a shell eigenfunction. A finite linear relation between those functions and \(u,\bar u\) extends from the shell throughout the connected inner fluid minus the finitely many source points, by unique continuation. At each source its unique pole coefficient must be zero. The two remaining functions \(u,\bar u\) are independent since their plane terms at infinity are \(e^{ikz}\) and \(e^{-ikz}\) modulo decaying terms. Thus all functions in the relation are independent. In particular, except at finitely many lower foci the simultaneous homogeneous exterior oblique kernel is zero.

The finite exceptional set is conditional on a true plane-wave match. The original solution furnishes an **inhomogeneous** problem after subtraction of the plane. Injectivity for a finite focus does not exclude solvability of that inhomogeneous problem. Nor does a common plane at the limiting direction require any common finite pole. The dimensional argument would also work for a mixed pair with two independent real parts and the appropriate genuine shell poles. It is not an exclusion of the physical plane.

## NPN-05. Angular transfer of the transpose and saturation at the physical outgoing end

Use the transpose field of NPN-01 with \(V=\bar U,\ E=\bar w\) for a genuine total \(U\), or one with a smooth additional axial Herglotz illumination as a test. Work first on complete far meridian half-circles about \(c\), setting \(G=0\) at their south end. On the south free axis \(G\) is constant by its prescribed gradient. Write \(\rho=r\sin\theta,\ z=r\cos\theta,\ \mu=\cos\theta,\ t=\log r\). Then
\[
  G_{tt}+a^{-1}(aG_\theta)_\theta-2ikr G_t=0,\quad
  a=\tan(\theta/2),\qquad G_t=e^{iky}x\partial_x\bar w.                  \tag{6}
\]
Here the last partial derivative holds \(y\) fixed. For the equation, expand the transpose divergence to obtain \(\Delta_2 G+\nabla\log a\cdot\nabla G-2ik\partial_rG=0\), using the opposite skew sign in NPN-01. Expressing the gradient from that note in the frame \((\hat r,J\hat r)\) proves the last identity by the chain rule.

The angular Hilbert space has measure \(a\,d\theta=d\mu/(1+\mu)\) after reversing limits. A real orthonormal basis is given by normalizing
\[
   (1+\mu)P_{n-1}^{(0,1)}(\mu),\qquad n\ge1.
\]
Indeed writing \(g=(1+\mu)v\) conjugates \(a^{-1}(a\partial_\theta)_\theta\) to \((1-\mu^2)v''+(1-3\mu)v'-v\) with measure \((1+\mu)d\mu\). It is symmetric on polynomials by integration by parts and triangular by degree, so the orthogonal polynomials obtained by degree have eigenvalues \(-n^2\) and span by polynomial density. This also proves the claim without any normalization convention for Jacobi polynomials. Projection of (6) is legitimate: the south trace is zero with \(G=O(1+\mu)\); at the north pole \(G\) is smooth in \(\mu\) and the angular integration factor \(1-\mu\) vanishes. The fixed-circle pole behavior follows from the smooth axial \(E\) in the gradient formula, including the \(x=0\) endpoint.

Each scalar coefficient \(g_n(t)\) satisfies \(g_{n,tt}-2ikr g_{n,t}-n^2g_n=0\). Its general solution is
\[
  g_n=A_n L_n+B_n e^{2ikr}\overline{\partial_t L_n},\qquad
  L_n=\sum_{j=0}^n b_j(2ikr)^{-j},
  \quad b_0=1,\qquad b_{j+1}=\frac{n^2-j^2}{j+1}b_j .
\]
Substitution gives the recurrence. The second solution has derivative \(n^2e^{2ikr}\bar L_n\) by the equation; differentiating again proves it is a solution. Its value tends to zero whereas \(L_n\to1\), and it is nonzero because \(n\ge1\). In particular
\[
       |g_{n,t}|^2-n^2|g_n|^2
               =-n^2|A_n|^2+n^4|B_n|^2 .                            \tag{7}
\]
The left side is constant by the equation and the right side is its far limit.

In the notation of N78, write the two angular coefficients of \(w-1\) as \(a_+(\mu),a_-(\mu)\), including the translation phase of the chosen origin. The polar gradient formula gives, in the angular Hilbert space,
\[
  G_t=ik(1+\mu)e^{2ikr}\overline{a_-}+O(r^{-1}),\qquad
  G_\theta=-ik\sin\theta\,\overline{a_+}+O(r^{-1}).
\]
Indeed \(E-1=e^{-iky}\bar a_+/r+e^{ikx}\bar a_-/r+O(r^{-2})\) with the symbol bounds of N78. The matrix \((xI+\rho J)/(2r)\) sends \(\nabla y\) to \(\sin\theta\,J\hat r\), and \(\nabla x\) to \((1+\mu)\hat r\). Its operator norm is \(\sqrt{x/(2r)}\), making the remainder estimates square integrable also at the south pole. Integrating the angular derivative from the south end gives convergence of \(G\) in the same space, for instance by the angular Poincaré inequality proved by the eigenvalues above or by direct Cauchy–Schwarz from the south pole. Therefore \(B_n=0\) for every \(n\) exactly in the pure-end case within this mixed test class. More quantitatively
\[
          \sum_{n\ge1} n^4 |B_n|^2
                    =k^2\int_{-1}^1(1+\mu)|a_-(\mu)|^2\,d\mu .
\]
This is Parseval applied to the strong limit of \(e^{-2ikr}G_t\). A nonzero smooth incoming correction cannot hide at one pole.

For a pure field every nonzero squared mode is strictly completely monotone as a function of \(r>0\) on its complete exterior range. More precisely \( |g_n|^2=|A_n|^2 F_n,\ F_n=1+\sum_{j=1}^n c_j (kr)^{-2j}\) with
\[
 c_1=n^2/4,\qquad
 c_{j+1}=\frac{(2j+1)(n^2-j^2)}{2(j+1)}\,c_j\quad(1\le j<n).
\]
The polynomial form follows by parity of \(L_n\bar L_n\). For the coefficients put \(J_n=\Im(\bar L_n\partial_tL_n)\). The differential equation and (7) yield
\[
 \partial_t^2 F_n=4n^2 F_n-2n^2-4kr J_n,\qquad
 \partial_t J_n=kr\,\partial_t F_n .
\]
Applying \(\partial_t-1\) to the first equality gives the stated recurrence, including the constant equation. The same complete monotonicity holds for the squared norm of any nonzero projection onto a subset of these modes. The positive series with powers of \(r^{-1}\) converges at every smaller radius still in the complete exterior, allowing termwise differentiation on compact interior intervals.

There is an exact physical flux for the sum of (7), but this sum alone is a momentum identity. With \(X=(\rho,z)\) the meridian stress
\[
        a\big(2\Re((X\cdot\nabla\bar G)\nabla G)-X|\nabla G|^2\big)
\]
is divergence-free. This follows from the degree-zero homogeneity of \(a\), two-dimensional dilation, and \(\operatorname{div}(a\nabla G)=2ik a G_r\). On a physical wall \(\nabla G=e^{ikr}(x\nu+\rho\tau)\bar q/(2r)\). The normal stress is exactly \(\rho\nu_z|q|^2/2\) by \(z(X\cdot\nu)+\rho(X\cdot\tau)=r^2\nu_z\). The stress uses gradients only, so the slit contributions cancel. At the axis and the free focus there is no lost term: \(a|\nabla G|^2=\rho|\nabla E|^2/(2r)\), and the extra factor \(X\) bounds the stress by a constant times \(\rho|\nabla E|^2\). Consequently
\[
  \frac12\int_{\Gamma_D^{\rm mer}}\rho\nu_z |q_D|^2\,d\ell
   = k^2\int_{-1}^1
      \big((1+\mu)|a_-|^2-(1-\mu)|a_+|^2\big)\,d\mu .
\]
The left side is the same at both walls of a match. Angular projections are available on enclosing half-circles; applying them directly on a wall-truncated angular slice would discard moving endpoints. Neither the all-mode saturation nor the finite-foci result currently rules out the inhomogeneous joint oblique trace.

## NPN-06. The exact order of failure at the plane limit, including the oblique trace

Assume a genuine strict match. Use one fixed origin on the common axis, restore \(p=e^{ikz}\) at that origin and let \(c=-Ld\), \(t=1/L>0\) near zero. Denote by \(\mathscr S_A[P]\) the ordinary outgoing Dirichlet solution with trace \(-P\) on the inner wall. Put
\[
 P_t(X)=L e^{-ikL}\frac{e^{ik|X+Ld|}}{|X+Ld|},\quad
 V_t=P_t+\mathscr S_A[P_t],\qquad
 Z(t)=V_t|_{\Gamma_B},\qquad Z^\circ(t)=\partial_\tau(V_t/P_t)|_{\Gamma_B}.
\]
The latter is exactly the homogeneous oblique residual up to its known normalization: for the transform \(H\) of the scattered part \(\mathscr S_A[P_t]\) with focus \(c\), the monopole \(P_t\) has zero transformed gradient, and (1) gives
\[
   \nu_B\cdot A\nabla H=-2L e^{-ikL} Z^\circ(t)
\]
with the same constant phase choice as in (1). A constant change of the axial origin in the physical plane in the definition of the transform can equivalently be incorporated in \(H\).

The trace \(Z\) extends analytically to \(t=0\) and has an exact finite order \(r_\infty\ge1\) there. Its order equals that of \(Z^\circ\) and that of the entire complex far-field difference for the normalized source. For any finite lower-axis location \(c_j\) at which the two point-source responses agree, let \(r_j\) be the order of the trace failure with respect to the scalar axial source position near \(c_j\), using an unnormalized monopole there. Then
\[
                  2 r_\infty+\sum_j r_j\ \le\ \dim_{\mathbb C} E_k .    \tag{8}
\]
The sum counts distinct finite matching locations, not the exceptional zeros of \(s(c)\) without a genuine match.

Here is a proof. In a fixed neighborhood of the obstacles one has a convergent analytic expansion
\[
 P_t=\frac{\exp\big(ik(\sqrt{1+2tz+t^2|X|^2}-1)/t\big)}
                 {\sqrt{1+2tz+t^2|X|^2}}=\sum_{n\ge0} t^n p\,b_n(X)
\]
whose coefficients are polynomials of degree \(2n\), with top homogeneous part \((ik\rho^2/2)^n/n!\). In fact the square root in the exponent after subtraction and division starts with \(z+t\rho^2/2\); the coefficient of \(t^j\) there has degree \(j+1\), so only \(n\) copies of its first correction contribute at degree \(2n\). The initial coefficient is \(b_0=1\). Each \(p b_n\) solves the free equation globally by coefficient comparison on an open set and analyticity. Convergence near the walls holds in every fixed smooth norm by the compact formula. The ordinary continuous outgoing Dirichlet solution operator at the fixed frequency, followed by trace at the strictly separated outer wall, preserves analyticity. At finite exterior source positions the same statement follows locally from the smooth monopole formula. The far-field difference in the common exterior is the far pattern of the outgoing solution with trace \(Z(t)\) at the outer wall. Coefficientwise uniqueness and Rellich therefore preserve its vanishing order.

If the first \(r\) coefficients at infinity vanish, their corresponding inner totals and their complex conjugates restrict to \(2r\) independent shell modes. A relation extends by unique continuation into the inner exterior. On a horizontal ray at any fixed height, each scattered part is \(O(1/\rho)\), whereas the highest power \(\rho^{2n}\) in the free terms has coefficient a linear combination of \(e^{ikz}\) and \(e^{-ikz}\) with nonzero constant factors. Varying the height forces both coefficients to be zero. Descent removes every coefficient. At each finite matched pole one may add the first \(r_j\) source derivatives of its total to this family. A relation now extends throughout the inner fluid off those points. Each pole's highest derivative has a nonzero singularity of order \(r_j\), from the derivative of \(1/|X-c_j|\) in the axial source position; this can also be seen by approaching on the axis from one side. No other term has that singularity. Descending at each pole proves independence. This argument applies to every finite subfamily and to arbitrarily many vanishing jets were an order infinite, proving finiteness and (8).

Finally all these fields vanish at the inner wall. For \(t\) close to zero, Green in the shell with the conjugate of the actual matched plane total gives
\[
                 \int_{\Gamma_B} Z(t)\,\bar q_B\,dS=0.
\]
Crucially \(\int_{\Gamma_B}P_t\bar q_B\,dS\) is bounded away from zero near \(t=0\). At zero this is the conjugate of \(\int\bar p q_B\), whose imaginary part is nonzero by the pure optical flux of the nontransparent body. Consequently the derivative in \(Z^\circ\) cannot hide a constant. More quantitatively, for any meridian reference point the oscillation of \(Z/P_t\) from its value there is at most the full meridian length times \(\|Z^\circ\|_\infty\). The last integral identity bounds that reference value by the same oscillation multiplied by \(\int |P_t q_B|/|\int P_t\bar q_B|\), uniformly bounded. This proves \(\|Z/P_t\|_\infty\le C\|Z^\circ\|_\infty\), and analyticity in fixed smooth norms gives equality of orders. In particular the normalized failure is bounded below by a positive constant times \(t^{r_\infty}\) for small positive \(t\).

This removes flatness of the auxiliary source family at infinity. It permits an isolated zero of positive finite order at \(t=0\). Neither (8) nor the nonzero optical pairing has proved that this zero is impossible.

## NPN-08. Positive optical Gram on every finite plane-jet space

For the Taylor polynomials of NPN-06, no nonzero linear combination of the free coefficients \(p b_j\) vanishes on a complete axial wall. Put \(s=\rho^2\) and count \(s,z\) each with weight one. The generating formula for the top-degree terms is
\[
 (1+tz)^{-1}\exp\!\left(\frac{ikts}{2(1+tz)}\right),
 \qquad b_n^{\rm top}(s,z)=(-z)^n L_n(ik s/(2z)),
\]
where \(L_n\) is the ordinary Laguerre polynomial. Indeed factor the square root as \((1+tz)(1+t^2s/(1+tz)^2)^{1/2}\) in NPN-06. Every power \(s^m\) from the reciprocal prefactor with \(m\ge1\) costs at least \(2m\) powers of \(t\), and each term with \(m\ge2\) in the exponent costs at least \(2m-1\), so only the indicated terms can contribute at top degree. Expanding the last generating formula gives the displayed polynomial.

All \(n\) zeros of \(L_n\) are positive: the Rodrigues formula \(L_n=e^x(d/dx)^n(e^{-x}x^n)/n!\) gives orthogonality to all polynomials of lower degree for the weight \(e^{-x}\) on the positive half-line by integration by parts. If there were fewer than \(n\) sign changes there, multiplying by the polynomial formed from the sign changes would contradict that orthogonality. Consequently the leading homogeneous part of any combination \(b\) of highest index \(n>0\) and its coefficientwise conjugate have no common projective zero. For \(z\ne0\) they would require opposite real positive roots, and at \(z=0\) the nonzero leading \(s^n\) coefficient excludes a projective zero. Thus the two polynomials have no common nonconstant factor, since such a factor would supply a common top factor. Their common affine zero set is finite by polynomial elimination (or the plane Bézout theorem). The constant case is immediate. A real wall gives infinitely many \((s,z)\), proving the claim.

For any such finite space the pressure matrix with entries \(M_{ij}=\int_{\Gamma_D}\overline{p b_i}\,q_{D,j}\,dS\), using the genuine pressure for each auxiliary free coefficient, has strictly negative Hermitian imaginary part. For coefficients \(a_j\), set \(P=\sum a_j p b_j\) and let \(S\) be its scattered field. The imaginary flux for the entire \(P\) is zero through the body; the exterior scattered flux with \(S=-P\) on the wall is \(k\|S_\infty\|^2=-\Im(a^*Ma)\). This is strictly positive for nonzero coefficients by Rellich and the polynomial claim. It gives a nonsingular pairing for all finite jets, without implying that matching the first coefficient matches the second.
