# Removal along a complex characteristic line with a free third variable

## Statement

In complex Euclidean three-space use affine coordinates \((A,B,Z)\) with quadratic form \(dA\,dB+dZ^2\). Let \(L\) be a connected Riemann surface locally parametrized by \(B\) (no ramification); it marks the line \(A=Z=0\). All neighborhoods along it may be given by overlapping product charts in \((A,B,Z)\), retaining the marking. Let \(F\) be holomorphic near this marked line with
\[
        4 F_A F_B+ F_Z^2=0,\qquad F=0,\quad dF=dA
                    \quad\text{on the line}
\]
where only the last two conditions are restricted to the line. Thus the faces under consideration can curve. Let \(D\) be a smooth plane side at zero in the \(F\)-plane, tangent to the right half-plane with that inward side. Let \(Y\) be a two-component holomorphic field on the open side \(F\in D\) near the line, smooth from there to the edge, satisfying
\[
                  (4\partial_A\partial_B+\partial_Z^2+k^2)Y=0
\]
componentwise with constant \(k\). All conditions are local along \(L\), with agreement on chart overlaps on \(L\). We allow marked values at specific target charts to be replaced by \(cY+H\) with \(c\) a nonzero scalar constant and \(H\) holomorphic across the edge there, separately for each target. Denote the resulting local pairs by \(Y_i\).

Either of the following suffices for joint holomorphic extension of \(Y\) across the edge at **every** point of \(L\).

1. At two marked points there are common zero graphs of \(Y_i\), given in coordinates \((F,B,Z)\) by \(B=D_i(F,Z)\) on the open side, smooth up to the edge, through the marked points. The two vectors \(\partial_B Y_i\) along the line there are linearly independent over \(\mathbb C\).
2. At one marked point a graph of the indicated kind extends analytically, that is, \(D_1\) is holomorphic through \((0,0)\). No simplicity is required in this case.

The functions defining the graphs are holomorphic in the open side. The conclusion is about germs on the given marking, without a global single-valuedness assertion.

In particular one may use cylindrical meridian variables \(\alpha=r+iz,\ \beta=r-iz\) and the independent complex azimuth \(\phi\) about any axis. Here \(z\) is axial height, \(r\) is the local analytic radius, and \(r\ne0\). Take a smooth one-sided domain in \(\alpha\) at \(\alpha_0\), an open connected marked domain in \(\beta\) avoiding \(-\alpha_0\), and a neighborhood of \(\phi_0\). Only local products along the line \(\alpha=\alpha_0,\phi=\phi_0\) are needed. For a Helmholtz pair, e.g. a continued total and the continuation of its physical conjugate, either test with \(\beta\)-graphs over \((\alpha,\phi)\) gives extension there. The field need not have any rotational invariance. No avoidance by the associated real characteristic circles is required. These hypotheses on continuation and roots are not asserted for arbitrary sound-soft data.

## Proof

### 1. A local layer common to the roots and an arbitrary receiving point

The point of the construction is to put the auxiliary real cap at a complex point chosen **after** the paths of continuation are known. A solution at the physical end or a free real characteristic circle will not be used. First we record a propagation fact.

#### 1a. Propagation of an already regular germ

Suppose two fields for the same equation agree up to a holomorphic germ at one point of a connected marked line. Suppose along the line their difference is defined on a common wedge
\[
             \Re A>C\big((\Im A)^2+|Z|^2\big)
\]
locally uniformly in \(B\), in small charts with \(C\) allowed to vary. Then their difference extends through every point. Here agreement up to a holomorphic germ means exactly that the difference extends there. It is enough that the difference solve an analytic linear equation for which \(Z=0\) is noncharacteristic throughout, and that the wedge be available after any analytic coordinate changes in the application.

Indeed take its value and first \(Z\)-derivative at \(Z=0\). For a small positive \(\delta\), their Taylor coefficients of order \(j\) in \(A\) at \(\delta\) are holomorphic in \(B\), bounded on compact path charts by \(M_\delta(2/\delta)^j\). This follows by Cauchy on the circle of radius \(\delta/2\). Where extension is known they have a bound \(M R^{-j}\) on a smaller open \(B\)-disk, with \(R>0\) independent of small \(\delta\). The three-circles inequality in \(B\) propagates a bound
\[
              M'_\delta [ R^{-p}(2/\delta)^{1-p}]^j,\qquad p>0
\]
to a neighborhood of any specified endpoint. In detail take a finite chain of disks along a compact path. In each disk estimate on a strictly intermediate concentric disk from the estimate on a smaller concentric disk reached already and the crude outer bound, choosing the next small disk inside the intermediate one. Such a chain exists by subdivision using uniform chart margins along the path. Multiply the positive inner weights. All disks are fixed before decreasing \(\delta\). Now the radius \(R^p(\delta/2)^{1-p}\) exceeds \(2\delta\) for small \(\delta\). Both data extend. Analytic Cauchy existence and uniqueness on the noncharacteristic plane gives extension of the difference. The solution agrees first near small positive \(A\) by the same Cauchy data, and then on a smaller connected wedge. In particular these arguments apply to our original equation and side: \(F=A+O((|A|+|Z|)^2)\) locally uniformly on the marked line.

#### 1b. Selection of a real slice with the required second variation

Join the designated roots and an arbitrary receiving point by compact paths on \(L\). In the expansion \(F(0,B,Z)=h(B)Z^2+O(Z^3)\) the eikonal equation gives \(h'=-h^2\). Either \(h=0\) throughout or \(h=1/(B+B_0)\) for a single constant \(B_0\). This follows by analytic uniqueness and differentiation of \(1/h\). Accordingly use the developed coordinate \(q=B\) or \(q=-1/(B+B_0)\), respectively. It is locally univalent. Pick a point with maximal \(\Re q\) on the compact union. Append a short lift of the segment of increasing real part with constant imaginary part, ending at a new point \(B_s\) on the marking. Write \(q_s=q(B_s)\), using the mark just chosen. On the original paths and the added segment short of this new point one has \(\Re(q-q_s)<0\).

Use a complex similarity, with \(X,T_1,T_2\) initially real for the slice:
\[
  A=X+iT_1,\qquad B=B_s+c(X-iT_1),\qquad Z=\sqrt c\,T_2,\qquad
  c=-1/q'(B_s).
\]
Its pulled back quadratic form is \(c(dX^2+dT_1^2+dT_2^2)\), so the equation has squared frequency \(\kappa_{\rm eq}^2=ck^2\). Set \(n=e_X,\ v_0=e_{T_1},\ u_0=e_{T_2}\) with this orientation and \(w_0=n+i v_0\). The desired line points in slice coordinates are \(\lambda w_0\), \(\lambda=(B-B_s)/(2c)\). The slice of \(F\in D\) has equation \(X>f(T)\) with \(f(0)=df(0)=0\), and Hessian \(K\) satisfying \(K_{22}=-2\Re(c h(B_s))\). We have
\[
 \Re(1/\lambda)-K_{22}
    =2\Re\!\left[c\left(\frac1{B-B_s}+h(B_s)\right)\right]
    =2\Re\frac{-1}{q-q_s}>0 .
\]
The right side has positive infimum along these paths including the approach on the added segment. For convenience replace a short last part of that segment by a straight ray \(B=B_s+c b,\ b>0\) small, with a short connecting arc. In fact \(q=q_s-b+O(b^2)\) on this ray and the two nearby points with real displacement \(-b\) can be joined in the \(q\) chart keeping the real displacement \(-b\); the positive lower bound persists.

Choose \(a_0\) real and \(\delta_0>0\) so that
\[
              K_{22}+2\delta_0<2a_0<\inf\Re(1/\lambda).
\]
Use an analytic cap \(X=f_*(T)=K[T,T]/2+\delta_0 |T|^2\) in a small patch. It lies on the solution side except at zero and the pair is smooth up to it. In a small real neighborhood on the side \(X>f_*(T)\) we have a representation by a holomorphic remainder plus a single layer
\[
        -\int \frac{\cos\sqrt{\kappa_{\rm eq}^2(x-y)^2}}{4\pi\sqrt{(x-y)^2}}\,
                  g(y)\,dS_y                                           \tag{1}
\]
with a smooth compactly supported vector density on the patch. To see this, place a small smooth bounded domain on the lower side with a boundary patch equal to the cap. One can round a small lower half-ball away from its center patch and apply the smooth graph translation. Choose its diameter so small that the first Dirichlet eigenvalue exceeds \(|\kappa_{\rm eq}^2|\), by comparison with a ball. Solve the interior Dirichlet problem with the same trace on a smaller patch, cut smoothly off before the end of the patch. Glue continuously there. In a smaller ball the source is just a normal derivative jump, smooth by boundary regularity. Subtraction of its cut-off fundamental solution, with sign absorbed in \(g\), leaves a homogeneous solution in the distribution sense near zero, hence real analytic there by elliptic regularity with analytic coefficients. The cosine kernel has the required point singularity and solves the homogeneous equation elsewhere, also for complex \(\kappa_{\rm eq}^2\). The analytic remainder gives a holomorphic germ; equality at real interior points yields equality of holomorphic germs. This local construction does not impose any data on another physical scatterer.

#### 1c. A common representation along the paths

From here on denote the transformed target by \(Z'\) and later \(Z\); this vector notation replaces the transverse scalar coordinate of the statement. Set
\[
 C_*=(a_0+b_0)n+i b_0 v_0,\qquad
 Z'=\frac{x-C_* x^2}{1-2 C_*\cdot x+C_*^2 x^2},\quad
 x=\frac{Z'+C_* (Z')^2}{s(Z')},\quad
 s(Z')=1+2C_*\cdot Z'+C_*^2 (Z')^2 .
\]
Here \(b_0>0\) will be large. The inverse and the identity
\[
                 (x_1-x_2)^2=(Z'_1-Z'_2)^2/(s(Z'_1)s(Z'_2))
\]
follow by substitution. The ruling point \(\lambda w_0\) goes to \(\lambda' w_0\) with \(1/\lambda'=1/\lambda-2a_0\). Thus the whole selected path short of the source point is in \(\Re\lambda'>0\). The maps are nonsingular there and at the local source. On the transformed ruling \(w_0\cdot dx=w_0\cdot dZ'\), by differentiating the inverse.

Write \(\eta\) for the original real tangent parameter of the cap and \(Y=Y(\eta)=(X_Y,T_Y)\) for its transformed position, now using \(Y\) for a source point. Its complex graph is analytic, tangent to the real plane at zero, and \(Y=\eta+O(|\eta|^2)\) identifying the tangent plane with its inclusion. At the center direction direct expansion gives
\[
 \Re((n+i v_0)\cdot Y)
    =\tfrac12 K[\eta,\eta]+(\delta_0-a_0)|\eta|^2
             -2b_0(v_0\cdot\eta)^2+O(|\eta|^3).
\]
The \(u_0\)-coefficient is strictly negative. Choose \(b_0\) so the whole quadratic form is negative definite. For real unit tangent \(v\) in a small closed angular neighborhood \(I\) of \(v_0\), write \(w=n+i v,\ u=n\times v\). There is a positive constant \(c_1\) with
\[
                   \Re(w\cdot Y)\le -c_1|\eta|^2 .
\]

Dropping primes use \(a=X+i v\cdot T,\ b=X-i v\cdot T,\ z=u\cdot T\) at the transformed target, with subscripts for source values. First take \(v=v_0\). The line has \(a=z=0,\ b=2\lambda'\). Multiply the solution by \(s(Z)^{-1/2}\) locally. With the branch equal to one at zero, the transformed singular integral is
\[
 -\int_{\Gamma}\frac{\cos\sqrt{\kappa_{\rm eq}^2 (Z-Y)^2/(s(Z)s(Y))}}
                         {4\pi\sqrt{(Z-Y)^2}}\ q(Y)\,dS_Y .             \tag{2}
\]
Here \(q\,dS\) denotes the original vector density times the original real surface element, a local smooth cutoff and \(s(Y)^{1/2}\). This density notation replaces the developed coordinate \(q\). Integration is always in the original real parameters. The cutoff equals one near zero.

First take the support in (1) sufficiently small before introducing the final cutoff, absorbing changes in the analytic germ near zero. For sufficiently small \(a,b>0,\ z=0\) real in these transformed coordinates, the real part of \((Z-Y)^2\) is at least \(ab+|\eta|^2/2\). Indeed \(Y^2=|\eta|^2+O(|\eta|^3)\), and the terms of first order in \(\eta\) of \(-a b_Y-b a_Y\) are imaginary. The square root with positive real part agrees in the distance formula with the original choice, first at the transforms of real \(x=\epsilon n\), by continuity in the connected cap from \(\eta=0\). On this real positive rectangle in \(a,b\) the inverse target lies in the given open side: the pullback of \(F\) is zero at \(a=z=0\) for all such \(b\) and its differential there is \(da\). Take the rectangle within the chart of the holomorphic remainder. Consequently (2), initially without the extra cutoff, gives the representation by continuation from the real interior. For fixed small positive \(b=b_*\) on the transformed straight ray, the portion away from zero remains holomorphic through \(a=z=0\), also for \(b\) near \(b_*\), by the same strict estimate off zero. This holds for **any** further shrinking of the cutoff. We have obtained the desired representation modulo a holomorphic germ at the starting point \(b_*\) of the remaining compact paths.

Choose the final support small for these remaining paths. Along them \(\Re b\) has a positive lower bound. For \(A'=a-a_Y,\ B'=b-b_Y\), on small \(b\)-neighborhoods we have
\[
 \Re B'\ge c'>0,\qquad
 \Re(A'+(z-z_Y)^2/B')\ge\Re a+c_1|\eta|^2/2-C|\Im z|^2 .
\]
Indeed minimize the real quadratic in \(\Re(z-z_Y)\), use \(\Im z_Y=O(|\eta|^2)\), and shrink the patch. Use the product of the two right half-plane square roots of \(B'\) and \(A'+(z-z_Y)^2/B'\). It gives (2) holomorphic in a wedge as in Section 1a and matches at the starting point by the choice for positive real \(a\), initially at \(\eta=0\). Both the integral and the transformed solution solve the transformed homogeneous equation in the wedge. For the integral this follows locally from the distance identity away from the null cone of each source. The equation has analytic coefficients with \(z=0\) noncharacteristic because the transformation is conformal with nonsingular factor, by the same distance identity. The given side contains a common wedge by \(dF=da\) on the line in these coordinates. Apply Section 1a to the difference. Overlapping charts suffice, continuing the target square root of \(s\) along each path. We conclude that at each target the transformed field is given by (2) plus a holomorphic germ. A change by \(cY+H\) as allowed in the statement can be divided by its constant \(c\); the remaining correction after transformation is again holomorphic. Thus the singular layer is **identical** at the targets, with any marking and square root choices absorbed as above. No assertion about the continuation of the discarded remote layer by itself has been used.

#### 1d. The two integral identities

Use small target disks in \(b\), one about each sending point and one about the receiving point (repetition is harmless). Change the common constant component basis, if needed, to make the first component simple at both sending points in test 1. Its derivative lines remain independent since the line parameter changes nonsingularly and only nonzero scalar factors act at the zeros. Write \(Y_i\) for the resulting transformed pairs, with the density in (2) in the corresponding basis. Along \(a=z=0\) at \(v=v_0\), the layer has continuous limits holomorphic in \(b\) on the chosen disks, also obtained by approach in \(a>0\); this follows from the integrable bound \(C/|\eta|\) above and uniformity in \(b\). The same bound holds for \(\Re a\ge0,\ z\) real, \(a,z\) small, uniformly for all \(v\) close to \(v_0\), using the same target germs on smaller disks and the same strict source estimate for \(w\). For \(\Re a>0\) the layer is holomorphic even about each of these real \(z\)'s.

In test 1 choose small positively oriented circles \(\gamma_i\) in \(b\) about the simple roots excluding any other first-component root in their closed disks at the central parameters. We have
\[
       \frac{1}{2\pi i}\int_{\gamma_i} Y_{i,2}/Y_{i,1}\,db=0            \tag{3}
\]
for \(a=it,\ t,z\) real near zero, uniformly in a small arc about \(v_0\). Indeed the denominators on the circles stay uniformly away from zero by continuity. At \(v_0,\ z=0\) and small real \(a>0\) the whole disk is on the open side. The common graph gives the interior common zero there by implicit inversion: at the line the graph equation in \((F,B,Z_{\rm old})\) differentiated along the line has nonzero \(b\)-derivative, since both \(F\) and the original transverse coordinate are fixed on the line. One may use smooth extensions first, and the resulting nearby solution is on the open side by the disk property. The first-component root count stays one. Thus (3) holds by residues. Fix one such small positive \(a\). The same argument holds near it for all nearby \(v,t,z\) since the whole disk still lies in the open side and the graph persists. Continue the identity for each of these \(v\)'s by analyticity on the connected rectangle \(0<\Re a<\epsilon,\ |\Im a|,|z|<\epsilon\) with \(z\) real, using the layer representation, and take limits. This does not require the whole rectangle to be in the original side.

In test 2 the analytic graph in the new coordinates is \(b=d(a,z,v)\) by the same inversion, with uniform analytic bounds in \(a,z\) for nearby \(v\). Instead use the two identities
\[
        \frac{1}{2\pi i}\int_{\gamma} \frac{Y_{1,j}}{b-d(a,z,v)}\,db=0,
                         \qquad j=1,2.                               \tag{3'}
\]
A single small circle enclosing the graph value suffices. The same argument proves these identities. The linear version of the estimate for (3) will be specified below.

For the meridian application rotate the azimuth origin to \(\phi_0\) by a complex orthogonal rotation. At \(\phi=\phi_0\) the signed radial, axial and remaining transverse coordinates are affine Cartesian coordinates. Use \(A=(x+iz-\alpha_0)/n_0,\ B=n_0(x-iz)\), with \(x\) the first Cartesian coordinate and \(n_0\) the complex unit inward normal of the planar side. The last transverse Cartesian coordinate is the scalar \(Z\) of the statement. The holomorphic function \(F=(r+iz-\alpha_0)/n_0\) satisfies the eikonal identity and \(dF=dA\) along the line since \(r=x\) there, choosing this root locally. The product side and graphs have the required form after smooth implicit inversion, since the derivative of \(\beta\) along the line is \(1/n_0\) and \(d\phi\) vanishes along it. This proves the claimed specialization once the following estimates are established.

### 2. Analytic multipliers from derivatives of a single spectrum

At the fixed support write \(Y=(X,T)\) and
\[
 E_p(Y)=e^{r X+i p\cdot T},\quad r=|p|,\qquad
 C_A(p)=\int_\Gamma E_p(Y) A(Y) q(Y)\,dS_Y,\quad C=C_1.               \tag{4}
\]
In this proof \(A\) ranges over functions bounded by one and holomorphic on a fixed complex neighborhood of the small transformed source patch, taken within the nonsingular chart. Fix closed angular neighborhoods \(I_2\Subset I_1\Subset I\) of the center direction, with inclusion in relative interiors. The bound (5) below uses real directions \(p/r\in I\). The norm and constants can absorb any fixed change of field basis. We claim that for \(r\) sufficiently large and any fixed sufficiently small \(\delta>0\), \(N=\lfloor\delta r\rfloor\), there are coefficients with
\[
 C_A(p)=\sum_{|\gamma|\le N} c_\gamma(p,A)\partial_p^\gamma C(p)
                       +O(e^{-c_\delta r}),\qquad
 |c_\gamma|\le C_0^{|\gamma|+1} .                                    \tag{5}
\]
The constants except the exponential rate can be taken uniform as \(\delta\) decreases. This assertion is independent of the zero equations. We prove it since an absolute estimate of a differently weighted source integral need not transfer a directional exponential bound.

Let \(v=p/r\), \(\mathcal D=\partial_X+i v\cdot\partial_T\). The analytic wall has graph \(X=f(T)=O(T^2)\) at the support. In variables \(H=T-i v X,\ S=X-F(H)\), its equation is \(S=0\) by analytic inversion and \(\mathcal D=\partial_S\). Construct holomorphic amplitudes \(b_j\), \(j\ge0\), by
\[
            2\mathcal D b_j=-\Delta b_{j-1},\quad b_{-1}=0,\qquad
            b_0|_\Gamma=A,\quad b_j|_\Gamma=0\ (j>0).                \tag{6}
\]
Here and below the conditions on the graph are local. On a uniform small polydisk \(\|b_j\|\le C_1^{j+1}j!\). In detail use coefficientwise majorants in \(w=S+H_1+H_2\); the Laplacian in these coordinates has order two and coefficients majorized by \(K/(1-cw)\) for fixed large \(c,K\). The initial function is majorized by \(K/(1-cw)\). Induct with \(K D^j j!(1-cw)^{-1-2j}\). At the step to \(j\), two derivatives cost \(O(j^2)\) and add two to the exponent; the coefficient adds one, and the primitive in \(S\) removes one and costs \(O(1/j)\). Lower derivative orders fit the same bound. Enlarge \(D\) and shrink the polydisk, uniformly in \(v,A\); the analytic changes at the origin have uniformly bounded inverses on small polydisks. Thus in the original \(X,T\) coordinates the absolute sums of homogeneous coefficients of degree \(l\) are bounded by \(C_2^{j+l+1}j!\). Write \(b_j(0,T)=\sum_\gamma b_{j\gamma}(iT)^\gamma\), at the **plane** \(X=0\).

Set \(H_\gamma=E_p^{-1}\partial_p^\gamma E_p\). For \(a_0=|\gamma|\), this is a polynomial in \(r^{-1}\) with coefficient of \(r^{-h}\) homogeneous in \(Y\) of degree \(a_0-h\), \(0\le h\le a_0\), of absolute coefficient sum at most
\[
                C_3^{a_0+1} a_0!/(a_0-h)! .
\]
Indeed take the coefficient of \(\xi^\gamma\) times \(\gamma!\) in
\(\exp((|p+\xi|-r)X+i\xi\cdot T)\), using the holomorphic square root near \(p\). Scale \(\xi=r\eta\) and take the term of exponential order \(a_0-h\), using Cauchy on a fixed small \(\eta\)-polydisk. At \(X=0\) the polynomial is just \((iT)^\gamma\). Since each \(\partial_p^\gamma E_p\) is harmonic in \(Y\), its amplitude coefficients satisfy the recurrence in (6) with the corresponding plane data, by equating powers of \(r^{-1}\) at fixed \(v\).

Form the polynomial
\[
       \sum_{j+|\gamma|\le N} r^{-j} b_{j\gamma} H_\gamma
                          =\sum_{a=0}^N r^{-a} P_a(Y).
\]
Each \(P_a\) has degree at most \(N-a\). These coefficients obey the same recurrence and have plane values equal to the truncations of \(b_a(0,T)\) through that degree. In fact \(P_a\) equals the Taylor polynomial of \(b_a\) through degree \(N-a\). Induct in \(a\): for \(a=0\) use the constant transport equation, and at each next step the Laplacian lowers the previous available order by two and the transport primitive from the plane restores one. Uniqueness of the polynomial with those plane data and that \(\mathcal D\)-derivative follows from transversality to the plane.

On a small fixed patch of \(\Gamma\) the sum of the errors is therefore bounded by
\[
       C\sum_{a=0}^N (C_4/r)^a a!\,(C_4|Y|)^{N-a+1}
                           \le C e^{-c_\delta r},
\]
choosing the patch and then \(\delta\) sufficiently small. Here \(\sum r^{-a} b_a=A\) exactly on the patch. We choose the source cutoff supported within this patch, where \(|E_p|\le1\). Integrate after multiplying by \(E_p q\) and use \(c_\gamma=\sum_{j\le N-|\gamma|}r^{-j}b_{j\gamma}\); the geometric bound in (5) follows at once. This proves (5).

### 3. Passing a saturated exponential estimate to every multiplier

Let \(F\) be nonnegative, smooth on the unit circle and extended homogeneously of degree one, with \(F(0)=0\). Its support in angle will be small. For \(B>0\) put
\[
 G_B(p)=B F(p)/(B+F(p)),\qquad W(p)=\exp(\varepsilon G_B(p)).
\]
Fix \(d_0\ge 5\). For a small number \(0<A_*<1\) and a large integer \(N_0\), suppose
\[
           |C(p)|\le A_*(1+r)^{-d_0} W(p)^{-1},\qquad r\ge N_0/8.    \tag{7}
\]
The assumption (7) here and in the bootstrap is on \(p/r\in I_1\) only, and the conclusion (8) is used on \(p/r\in I_2\). All constants in the following bound are independent of \(A_*,N_0,B,\varepsilon\), provided \(N_0\) is sufficiently large depending on \(A_*\) and \(0\le\varepsilon\le\beta^2\) for sufficiently small \(\beta\):
\[
          |C_A(p)|\le C_6 A_* (1+r)^{-d_0} W(p)^{-1},\qquad r\ge N_0/4 .
                                                                         \tag{8}
\]
Uniformly for all \(A\) there is arbitrary real rapid decrease, also for each fixed number of derivatives, by the strict support gap and integration by parts in the real cap parameter along \(p/r\), for directions in \(I_1\) and a slightly larger arc within \(I\). For complex \(p'\) with \(|p'-p|\le c r\) the same argument gives
\[
    |C_A(p')|\le C_M(1+r)^{-M}\exp(C|\Im p'|^2/r).                   \tag{9}
\]
Indeed take \(r'=\sqrt{p'\cdot p'}\) on the branch near \(r\). Comparing to the real frequency \(\Re p'\), whose direction remains in \(I\), the real exponent is bounded above by \(-c' r|\eta|^2+C|\Im p'||\eta|\) since \(|r'-|\Re p'||\le C|\Im p'|\). Complete the square. The full phase derivative on the graph in the real frequency direction has modulus bounded below by \(c' r\), and higher derivatives cost \(O_j(r)\). The same bounds apply to \(C\).

For \(m\ge1,\ m\le\delta r\) put \(\alpha=\max(\beta,\sqrt{m/r})\). We may take \(\beta>0\). The estimate (7) implies
\[
       |\partial_p^\gamma C(p)|\le C A_* (1+r)^{-d_0}
                          W(p)^{-1}(C\alpha)^m,\qquad |\gamma|=m.     \tag{10}
\]
Here are details of the complex interpolation. We have \(|\nabla G_B|\le C\), \(|\nabla^2 G_B|\le C/r\) uniformly away from zero, by the chain rule and \(|\nabla F|^2\le C F/r\), the latter by the nonnegative smooth angular function and Taylor's inequality. At any real center near \(p\) restrict the spectrum to a complex line of real unit direction. Multiply by the exponential of the real affine tangent of \(\varepsilon G_B\) minus \(C\varepsilon\zeta^2/r\) in line displacement \(\zeta\). On the diameter of a disk of radius \(c\alpha r\) the result divided by \(C A_*(1+r)^{-d_0}\) is bounded by one by (7). On the semicircle the log modulus is at most \(C\alpha^2 r\) by (9), increasing the lower bound on \(N_0\) depending on \(A_*\). Both halves of the disk have harmonic measure of their circular arc bounded by \(C|\Im\zeta|/(\alpha r)\) in the inner half disk, by odd reflection from the diameter and scaling. The subharmonic bound at imaginary displacements at most \(c' m/\alpha\) is thus \(Cm\) for a small fixed \(c'\). At real shifts of this size the log weight costs \(O(\varepsilon m/\alpha)=O(m)\). Taking real centers at the real parts of the proposed complex displacements gives the bound on a complex polydisk of radii \(c''m/\alpha\). Cauchy's estimate gives (10). Choose the displacement fractions small enough for all real centers and diameters to remain within \(I_1\) when starting in \(I_2\). The diameter ranges stay above \(N_0/8\) by the choice of small constants.

Now take \(\delta\) in (5) small enough that the geometric factors in (10) and (5) are summable in \(m\), also taking \(\beta\) small. The constants in (10) can be fixed before these choices. Further decrease the upper bound on \(\beta\) so that \(\varepsilon G_B(p)\le c_\delta r/2\). The exponential error in (5) is absorbed for \(N_0\) large, proving (8). In particular the same interpolation procedure with (8) as the diameter bound applies to all these spectra above a slightly larger threshold.


### 4. The local Fourier series with analytic coefficients

From now on let \(\lambda\) denote a continuous Fourier variable. For real \(t,z\) near zero, \(a=it\), and \(b\) on a fixed compact part of \(\Re b>0\), the harmonic part of (2), meaning the cosine replaced by one, has symbol
\[
 D_{A,h}(\lambda,\xi;b)=
     -\frac{\lambda^{-h}}{8\pi^2\lambda}\, e^{-b\theta}
             C_A\big((\lambda-\theta)v-\xi u\big),\qquad
          \theta=\xi^2/(4\lambda),                                    \tag{11}
\]
with \(A=1,\ h=0\), integrated over \(\lambda\ge\lambda_0,\ \xi\in\mathbb R\) against \(e^{-i\lambda t+i\xi z}\,d\lambda\,d\xi\), modulo holomorphic functions. Take \(\lambda_0\) large and fixed. The full (2) is the same expression plus terms with \(h\ge1\) and normalized \(A\) as in Section 2, each multiplied outside its Fourier integral by a holomorphic coefficient. At order \(h\) their summed uniform coefficient bounds on a fixed complex target neighborhood are at most \(C^{h+1}/h!\), also allowing dependence on \(v,b\). Choose these neighborhoods on the three patches separately, always avoiding \(s(Z)=0\).

Indeed for independent squared wave number \(H\) the kernel representation with \(A'=a-a_Y,\ B'=b-b_Y,\ z'=z-z_Y,\ Q=A' B'+(z')^2\) uses
\[
 \frac1{8\pi^2}\int_{\lambda_0}^{\infty}\int_{\mathbb R}
       e^{-\lambda A'-B'(\xi^2-H)/(4\lambda)+i\xi z'}\,
                                  \frac{d\xi\,d\lambda}{\lambda}.
\]
For positive real parts of \(A',B'\) and \(\Re(Q/B')>0\), integrate first the Gaussian to obtain \(\sqrt\pi/(4\pi^2\sqrt{B'})\) times the integral of \(\lambda^{-1/2}\exp(-\lambda Q/B'+H B'/(4\lambda))\). On expanding the last exponential in \(H\) use, with \(s_0=Q/B'\),
\[
 \int_{\lambda_0}^\infty \lambda^{-1/2-j}e^{-\lambda s_0}\,d\lambda
 =\Gamma(1/2-j)s_0^{j-1/2}
   -\sum_{l\ge0}\frac{(-s_0)^l\lambda_0^{l+1/2-j}}{l!(l+1/2-j)} .
\]
This follows by integration by parts from the Gaussian integral at \(j=0\). The half-integer denominators give normally convergent remainder series, holomorphic for bounded \(H\), \(\Re B'>0\), all \(A',z'\). The identity \(\Gamma(1/2-j)=(-4)^j j!\sqrt\pi/(2j)!\) gives \(\cos\sqrt{HQ}/(4\pi\sqrt Q)\) for the other terms with the required branch. Substitute \(H=\kappa_{\rm eq}^2/(s(Z)s(Y))\). At order zero in \(\exp(B'H/(4\lambda))\) the source exponent is
\((\lambda+\theta)X_Y+i((\lambda-\theta)v-\xi u)\cdot T_Y\);
the real frequency has length \(\lambda+\theta\). At positive order \(h\) take the source multiplier \((b-b_Y)^h/s(Y)^h\), normalized in its fixed analytic neighborhood, and the target factor \(s(Z)^{-h}\) with the scalar constants. This proves (11) with the stated coefficients. For the complex source the Gaussian in real \(\xi\) before integration has additional real exponent bounded by \(C|\xi||\eta|^2\), absorbed with part of the Gaussian and the longitudinal strict support term \(c\lambda|\eta|^2\) by shrinking the cap patch. This justifies absolute convergence for \(\Re a>0\). For passage to the limit use the uniform real rapid decrease detailed below. The formulas on complex target neighborhoods used for remainders concern the analytic factors only, until decay of the main spectra is established.

Here are details of the sampling used below. For \(1\le\omega\le2\), large integer \(N_0\), and small fixed \(c_*>0\), replace each continuous integral modulo an analytic function near the origin by the smooth series
\[
 T_{A,h}=\omega\sum_{\substack{l\ge N_0,\ j\in\mathbb Z\\
                              |j|\le c_*\omega l}}
           D_{A,h}(\omega l,j;b)e^{-i\omega l t+i j z}.              \tag{12}
\]
Its real absolute coefficient sum tends uniformly to zero as \(N_0\to\infty\); it is analytic off the torus origin. The local remainders and the analytic bounds off any fixed neighborhood of the origin are uniform for fixed \(N_0\) in all these parameters including \(A,h\).

Choose \(c_*>0\) so small that for all output directions in a fixed small arc about \(v_0\), the directions in (11) for \(|\xi|\le 3c_*\lambda\) belong to a compact subarc of the interior of \(I_2\). The output arc for (3) may be further reduced without changing this choice. Off \(|\xi|\le 2c_*\lambda\), use the elementary bound
\[
           |C_A(p')|\le C\exp(\sigma(\lambda+\xi^2/\lambda))
\]
for the frequencies of (11), including small complex shifts of size at most a small fixed multiple of \(\lambda\) in \(\lambda,\xi\). This follows from the exact square root \(\lambda+\theta\), the same size bound for the frequency, and an arbitrarily small fixed \(\sigma>0\) by first choosing a sufficiently small source support. Choose it so that the Gaussian \(e^{-b\theta}\) absorbs this cost with a fixed strict margin on that complement, also for sufficiently small relative shifts. Thus the real rapid decrease needed above follows from (9) in the cone and Gaussian decay elsewhere. The choices require lower bounds for \(\Re b\) and upper bounds for \(|b|\) only on fixed compact disks and do not use the eventual angular radius of the exponential gain.

More precisely, on complex shifts of \(\lambda,\xi\) of size at most \(\eta\lambda\), with real initial \(\lambda\ge\lambda_0\), the symbol in (11) has bound
\[
                    C\exp(C\eta^2\lambda-c_2\xi^2/\lambda).            \tag{13}
\]
In fact the argument of \(C_A\) moves by \(O(\eta(\lambda+\xi^2/\lambda))\) and its analytic square root remains \(\lambda+\theta\) in the shifted variables. For \(|\xi|\le 2c_*\lambda\) use (9) and absorb the \(\eta^2\xi^2/\lambda\) loss and the change \(O(\eta(\xi^2/\lambda+|\xi|+\eta\lambda))\) of the Gaussian exponent into the displayed bounds. Elsewhere use the preceding small-support bound and the strict Gaussian margin. The factor \(\lambda^{-h}\) has modulus at most one on these complex neighborhoods. The same exponential estimate with polynomial prefactors holds for any fixed derivatives by Cauchy on small disks. At shifts of size at most \(M\log\lambda\) with any fixed \(M\) we still have arbitrary polynomial decrease for \(|\xi|\le C\lambda\) by (9) and the Gaussian, also for fixed derivatives.

For detail on localization, smooth the lower end of the \(\lambda\) cutoff on a fixed compact interval. This changes the integral by an analytic function because of Gaussian decay in \(\xi\). The resulting spectrum is Schwartz on the real plane. Its inverse integral is analytic off the origin and on \(|(t,z)|\ge r_0>0\) extends to complex balls of a fixed radius there with bound \(C_{r_0}(1+|(t,z)|)^{-4}\). To see this first multiply by \((1+t^2+z^2)^2\) by integrating by parts on the spectrum. The compact \(\lambda\)-transition is bounded on fixed small strips. Above that transition, for center \(w=(t,-z)\), deform the two frequency coordinates by the imaginary vector \(-i\eta\lambda w/|w|\). The damping from the phase is \(e^{-\eta\lambda|w|}\), which dominates (13) for \(\eta\) small depending on \(r_0\), even with small complex changes of \(w\), using the remaining Gaussian for the \(\xi\) term. The finite lower edge swept out by the deformation has bounded integral by the same Gaussian and nonpositive real phase at the center. The deformation is justified on truncated rectangles by Stokes for the holomorphic two-form. On the moving end at \(\lambda\to\infty\) for intermediate shift size \(\eta'\lambda\), the near-zero shift portion \(\eta'\lambda\le M\log\lambda\) admits arbitrary polynomial decay by the same integration by parts on the source chart for \(|\xi|\le C\lambda\), since the imaginary part of the phase derivative remains comparable with \(|p|\), and (13) away from this range is Gaussian. On the rest take \(M\) large and use the phase damping. The \(\xi\)-ends go to zero by the Gaussian at each fixed finite \(\lambda\) truncation. First prove equality at real centers, then use the deformed representation for the local holomorphic extension. Division by \((1+t^2+z^2)^2\) gives the asserted bound.

Periodize this inverse integral with periods \(2\pi/\omega,2\pi\). All noncentral copies sum analytically near zero by the bound just obtained. Fourier integration of the periodization gives the sampled coefficients with factor \(\omega\) in (12), by ordinary Fourier inversion. Removing any remaining finite lower band of longitudinal indices changes it by an analytic function. Removing the indicated off-cone terms changes it by another analytic function by the real Gaussian bound. This proves all assertions, including uniform smallness by real rapid decrease.

### 5. A torus product estimate

For clarity we give the nonlinear Fourier argument explicitly, adapting the supporting-plane calculation of the native investigation (Propositions 265–267). The labels S1–S4 below are local to this section. Temporarily write \(N=N_0\), \(A=A_*\), and \(n\) in Fourier indices for an integer, unrelated to the support normal. Use any of the scalar tails in (12), with either component, any normalized source multiplier and any \(h\ge0\). We write \(C_{\rm src}\) for the corresponding scalar spectrum in (11). Use the output arc and cone of Section 4, so all real frequencies being sampled are in a compact subarc of the interior of \(I_2\). Small difference rectangles and their small relative enlargements in the interior estimates below stay within \(I_2\), by decreasing the fixed fractions. On \(I_2\), by (8)
\[
         |C_{\rm src}(p)|\le C A(1+|p|)^{-d_0} W(p)^{-1},
                     \qquad |p|\ge N/4 .                                \tag{S1}
\]
Take \(0<\beta\) small, \(\beta N\le1\), \(0\le\varepsilon\le\beta^2\). Write \(Z_1=e^{-i\omega t}-1,\ Z_2=e^{iz}-1\), and let \(Z^s\) be any product of \(s\) such factors. For \(j\ge1,\ s\ge0,\ j+s\le c\beta^2 L\), with a small fixed \(c\), we have
\[
 |[Z^s T_1\cdots T_j]_{L,0}|
 \le (C A)^j(C\beta)^s(1+L)^{-d_0-1}\, W(Pv)^{-1},\qquad
      P=\omega L,\quad 1\le\omega\le2.                               \tag{S2}
\]
Brackets denote Fourier coefficients on this torus in the convention of (12). Uniformity includes \(b\) on the indicated compact sets, and all \(h\), since each extra factor \((\omega l)^{-h}\) is at most one in modulus even on the complex disks used below. The constants are independent of \(A,N,\beta,\varepsilon,B,\omega\) under our choices. We always test in the direction \(v\) chosen anew at the output.

For \(l\ge N\) set \(p_{ln}=(\omega l-(n^2)/(4\omega l))v-nu\).

Put \(D=(i/\omega)\partial_t\), so its eigenvalue on a series term is \(l\). For \(m\ge0\), the coefficient of \(Z^m D^m T\) at indices \((l,n)\) is a mixed backward difference of order \(m\) of \(l^m[T]_{l,n}\), up to sign. It vanishes for \(l<N\). We claim that for \(l\ge N\) its absolute value is bounded by
\[
 CA(1+l)^{-d_0-1}(C\beta)^m(l+m/\beta^2)^m
 \max_{\mathcal I}\left\{ W(p_{l'n'})^{-1}e^{-c_1(n')^2/l'}\right\},   \tag{S3}
\]
where \(\mathcal I\) uses lattice indices in the tail cone and cutoff with \(0\le l-l',n-n'\le m\) (both differences in this interval). An empty maximum means zero. The constants in the Gaussian can be decreased a fixed number of times. For \(m=0\) this follows immediately from (S1) and (11).

Here are details of the gain for \(m>0\). If \(m\ge c_0 l\) with a fixed small \(c_0>0\), the triangle estimate on differences suffices, since \((1+l)/(1+l')\le1+m\) and \(\beta(l+m/\beta^2)\ge m/\beta\). The same estimate works when \(l\le 2N\) since \(\beta l\le2\). For remaining indices with \(|n|\ge c_* \omega l/2\), take \(c_0\) small enough that all contributing \(|n'|\ge c_* \omega l/4\). Retain half the real Gaussian and use the other half \(e^{-c_2 l}\). This pays for \((C\sqrt{m/l})^m\) since \((m/2)\log(l/m)\le c_2 l+C_2 m\) with a fixed \(C_2\). In every case \(\sqrt{m/l}\le \beta+m/(\beta l)\). Thus the sharp cutoff causes no boundary loss. In the remaining case \(m<c_0l,\ |n|<c_*\omega l/2,\ l>2N\), the whole difference rectangle is in the uncut range.

To bound derivatives on this rectangle set \(\alpha=\max(\beta,\sqrt{m/l})\). Work at any real point of the rectangle in the two frequency variables, using the same formula for the symbol without the lattice sampling. Its frequency \(p_0\) has length comparable to \(l\). We first show that within complex displacements \(O(m/\alpha)\) in these variables the continued spectrum satisfies
\[
 |C_{\rm src}(p)|\le CA(1+l)^{-d_0}W(p_0)^{-1} e^{C m}.                      \tag{S4}
\]
For clarity, real rapid decay and (9) of Section 3 can be combined to the stronger bound
\[
 |C_{\rm src}(p)|\le CA(1+l)^{-d_0}\exp(C|\Im p|^2/l)
\]
for real part comparable to \(l\) and \(|\Im p|\) a sufficiently small fraction of \(l\), by increasing the lower bound on \(N\). Indeed integration by parts on the wall chart along the real tangential frequency still has denominator comparable to \(l\), the derivatives of the exponent are \(O_j(l)\), and the modulus has the completed-square bound. Use more than \(d_0\) integrations, with compact support in the chart. This avoids any interpolation loss in polynomial factors.

In these two frequency variables take any real center near the rectangle and restrict to a complex line through it with real unit direction, variable \(\zeta\). The log weight \(\varepsilon G_B(p)\) on the real interval has a real affine tangent with error at most \(C\varepsilon|\zeta|^2/l\), by the derivative bounds and the rational frequency parametrization. Multiply the spectrum by the exponential of that affine function minus \(C\varepsilon\zeta^2/l\), and divide by \(CA(1+l)^{-d_0}\). Its modulus on the real diameter is at most one by (S1). On the semicircle of radius \(c_3\alpha l\) it is bounded by \(\exp(C\alpha^2 l)\) using the preceding complex bound and \(\varepsilon\le\alpha^2\). In the inner half disk the harmonic measure of the circular arc is at most \(C|\Im\zeta|/(\alpha l)\), by scaling and odd reflection of the harmonic measure across the interior diameter. Apply the two-constants estimate in both halves. At imaginary displacements at most \(c_4 m/\alpha\) this gives the exponent \(Cm\). Real motions of the center of this size cost at most \(C\varepsilon m/\alpha\) in log weight. Taking the real center at the real part of any proposed complex argument gives (S4) for a fixed small radius factor, sufficient for bidisk Cauchy estimates.

On the same bidisk the Gaussian factor in the symbol has bound \(C\exp(-c n^2/l+Cm)\), by absorbing the mixed term and using \((m/\alpha)^2/l\le m\). The \(l^m\) multiplier costs at most \((Cl)^m\). Derivatives of total order \(m\) thus cost at most \(m!(C\alpha/m)^m\le (C\alpha)^m\) times these bounds. Express the differences as unit-step integrals of the derivatives. The weight at the rectangle and at a lattice corner differs by at most \(e^{Cm}\), and the Gaussian comparison costs at most \(e^{Cm}\) upon decreasing its constant. Since \(\alpha l\le\beta(l+m/\beta^2)\), (S3) follows.

We next distribute these gains without selecting a distinguished large internal frequency. Apply \(D^s\) to the whole expression on the left of (S2), then divide its target coefficient by \(L^s\). Say \(r\) derivatives hit the \(s\) factors of \(Z^s\). There are at most \(\binom{s}{r}s^r\) choices of these derivatives and their assigned factors, all differentiated nonconstant terms being unit monomials or zero. At least \(s-r\) undifferentiated factors remain. Distribute one of these to each derivative hitting a tail. Reserve any extra \(Z\)'s as ordinary trigonometric polynomials. The resulting monomial shifts have size at most \(s\) in each coordinate and total absolute coefficient cost at most \(2^s\). For the \(j\) tails the derivative counts \(m_i\) sum to \(s-r\), with multinomial coefficients, and (S3) applies individually.

In every convolution term \(\sum l_i\) is between \(L-s\) and \(L\), and the corresponding maximizing \(l'_i,n'_i\) of (S3) satisfy \(|\sum l'_i-L|+|\sum n'_i|\le 4s\). To compare weights use homogeneity **before saturation**. For those indices,
\[
 F(p_{l'_i n'_i})=\omega l'_i F(v)-n'_i\partial_u F(v)
                  +O((1+(n'_i)^2)/l'_i).
\]
Summing, and using subadditivity and monotonicity of saturation, gives
\[
 G_B(Pv)\le\sum_i G_B(p_{l'_i n'_i})
                   +C\left(s+j+\sum_i(n'_i)^2/l'_i\right).
\]
Consequently the weight factors can be replaced by \(W(Pv)^{-1}e^{C(s+j)}\) times a remaining Gaussian, for sufficiently small \(\beta\). The remaining Gaussian is treated below before summing the indices.

The factors in the derivative sum obey, with \(x^{\overline h}=x(x+1)\cdots(x+h-1)\),
\[
 (l_i+m_i/\beta^2)^{m_i}
        \le C^{m_i}\beta^{-2m_i}(1+\beta^2 l_i)^{\overline {m_i}}.
\]
This follows by comparing the \(j'\)-th factor to \((\beta^2 l_i+m_i)j'/m_i\). The multinomial sum of the rising factorial products is
\((j+\beta^2\sum l_i)^{\overline {s-r}}\), by expanding \((1-x)^{-\gamma}\). After the powers of \(\beta^{-2}\) this costs at most \((C L)^{s-r}\) under the size condition in the statement.

For the Fourier convolution estimate one may separate the Gaussian from this multinomial sum uniformly, even for \(m_i>l_i\). Indeed (S3) with \(n'_i\) in the cone implies \(|n_i|\le C l_i+m_i\). For \(|n_i|\le 2 C l_i\) the inequality \(n_i^2/l_i\le C'((n_i')^2/l'_i+m_i)\) follows by splitting \(m_i\ge l_i\) and its complement. For larger \(|n_i|\) the factor \(e^{-c_5|n_i|}\) can be inserted at cost \(e^{C' m_i}\). Thus independent summable factors can always be retained of the form
\[
                 (1+l_i)^{-d_0-1}
          \exp(-c_6\min(n_i^2/l_i,|n_i|)).
\]
Their convolution at the shifted target is bounded by \(C^j(1+L)^{-d_0-1}\): one longitudinal index is at least \((L-s)/j\), use its pointwise bound and sum the others in \(\ell^1(\mathbb Z^2)\), absorbing the polynomial in \(j\). This bound does not depend on the particular allocation of the order, and the rising-factorial sum above applies pointwise before summing the indices.

Combining and dividing by \(L^s\), the remaining factor is at most
\[
       C^s\sum_{r=0}^s\binom{s}{r}(s/L)^r\beta^{s-r}
                  \le(C'\beta)^s .
\]
This proves (S2).

### 6. Two residues and the uniform exponential bound

Keep \(N=N_0,\ A=A_*\), and use \(F\) supported on a sufficiently small angular interval about the given direction, positive on a smaller interval. For each of the two circles in (3) write the corresponding field as \(H+T\), dropping the patch index for this calculation. Here \(T\) is the sum of all tails in (12) with their analytic coefficients from Section 4; it includes the harmonic tail with multiplier one. Thus \(H\) is holomorphic near the real rectangle, uniformly in \(v,\omega,b\) for fixed \(N\), and \(T\) is uniformly small there on the real rectangle for large \(N\). The first entry \(H_1\) stays uniformly separated from zero on the circles, with bound independent of large \(N\). Shrink analytic neighborhoods depending on \(N\) to retain these bounds to a fixed factor. Expand the quotient on the real rectangle as
\[
 \frac{H_2}{H_1}
   +\frac{T_2}{H_1}-\frac{H_2T_1}{H_1^2}
   + \sum_{j\ge2}\left(
      \frac{H_2(-T_1)^j}{H_1^{j+1}}
       +\frac{T_2(-T_1)^{j-1}}{H_1^j}\right).
\]
Expand each \(T\) into its analytic coefficients times the individual periodic tails. Summed over all multiplier choices for a fixed \(j\), the suprema of the coefficients on the analytic neighborhood are bounded by \(K^{j+1}\), \(K\) independent of \(N\), because \(\sum_h C^{h+1}/h!\) is finite. Expand these analytic coefficients in \(Z_1,Z_2\) from Section 5. The sums of absolute Taylor coefficients at degree \(s\) are bounded by \(K^{j+1}D_N^s\), for \(D_N\) finite at each fixed \(N\). The coordinates are uniformly comparable for \(1\le\omega\le2\).

We justify passage from this **local** identity to estimates of global Fourier coefficients. Choose a small inner box and a larger box strictly inside the real patch, in torus coordinates \((\omega t,z)\), on which the Taylor tails of any such coefficient beyond order \(S\) are bounded by \(K^{j+1}2^{-S}\). Use a cutoff equal to one on the inner box supported on the larger, bounded between zero and one and with derivatives in the first coordinate of order \(h\le M\) bounded by \((C_N M)^h\). For instance convolve the indicator of an intermediate box with \(M\) normalized short intervals of width proportional to \(1/M\) in each variable and a smaller smooth mollifier, staying within the margins. Differentiating one interval per derivative proves the estimate. The cutoff is understood as a function on the real torus.

Take \(M=\lfloor c_N L\rfloor\) with \(c_N>0\) small. The analytic term with \(j=0\), times the cutoff, has coefficient at \((L,0)\) bounded by \(C_N e^{-\tau_N L}\) by integrating by parts \(M\) times and using Cauchy bounds. For \(j\ge1\) truncate the expansion at \(j\le J,\ s\le S\), with \(J=S=\lfloor\kappa L\rfloor\) and \(\kappa>0\) small. Since the tails have arbitrarily small real sup norm for large \(N\), the errors on the larger box are \(O(2^{-S}+2^{-J})\), after taking \(N\) sufficiently large independently of \(\kappa\). Now replace the cutoff by one on the truncated terms. The difference is supported away from the origin. There the periodic tails are analytic with fixed uniform bounds depending on \(N\), by Section 4. All estimates are taken after summing the absolute analytic coefficient bounds for the individual tails. Thus the coefficient error for each term of orders \(j,s\), including its Taylor coefficient, is bounded by
\[
         C_N^{1+j+s}(C_N M/L)^M.
\]
Indeed on a fixed smaller complex neighborhood away from the origin all its analytic factors together have sup norm at most \(C_N^{1+j+s}\); take derivatives by Cauchy and use the cutoff bounds. The order-zero estimate for the complement of the cutoff needs no differentiation at its inner zero region. Choose \(c_N\) sufficiently small and then \(\kappa\) sufficiently small. The sum of these errors is exponentially small in \(L\), uniformly in \(v,\omega,b\). This proves the replacement, with some positive rate depending on the choices. No global division by \(Y_1\) was used.

Assume (7) for one saturation parameter \(B\). Take \(\beta\) small enough with \(\beta N\le1\), \(C\beta D_N\) sufficiently small, and decrease \(\kappa\) so that \(J+S\le c\beta^2 L\). Use (S2) and integrate over either contour. The parts with \(j\ge2\) or \(j=1,\ s\ge1\) cost at most
\[
          C_7(A^2+A\beta D_N)(1+L)^{-d_0-1} W(Pv)^{-1},\qquad
                             P=\omega L .                             \tag{14}
\]
This follows by summing geometric series for small \(A\), with \(C_7\) independent of \(N,\beta,B,A\). For \(j=1,\ s=0\), only the chosen output frequency is tested, so each positive \(h\) contributes the further factor \(P^{-h}\) in (11). These terms together cost at most \(C_8 A P^{-1}(1+L)^{-d_0-1} W(Pv)^{-1}\) for \(L\ge N\) by (8) and the summable coefficient bounds. Thus only the harmonic part remains.

In test 1 specifically multiply (3) by the real cutoff, take coefficient \((L,0)\), and use the preceding estimates on its zero value. The two harmonic linear terms are the scalar \(-\omega/(8\pi^2 P)\) times the matrix with rows
\[
     \frac{1}{2\pi i}\int_{\gamma_i}
      \left(-\frac{H_2(0,0;b)}{H_1(0,0;b)^2},
                        \frac{1}{H_1(0,0;b)}\right)\,db
\]
acting on \(C(Pv)\). In fact \(\xi=0\) gives \(\theta=0\) exactly. At the initial direction, as \(N\to\infty\) these rows tend uniformly in \(\omega\) to
\[
                  \frac{1}{R_{i,1}}\left(-\frac{R_{i,2}}{R_{i,1}},1\right),
                  \qquad R_i=\partial_b Y_i
\]
at the corresponding roots, by uniform convergence on the contour and the residue formula for a common simple zero. They are independent by hypothesis. In a smaller fixed angular interval they therefore have a uniform inverse bound for all large \(N\), by continuity of the actual contour integrals and uniform smallness of the real tails. The support of \(F\) is chosen within this interval. The inverse bound can be fixed before the smallness choices below.

For (3') use the same estimate with only the linear term. In detail the analytic term is the low part \(H_j/(b-d)\), and the only tail coefficient in component \(j\) before expanding (12) is \(1/(b-d)\). The denominator is bounded away from zero on the circle in a fixed analytic neighborhood, independently of \(N\). Thus the coefficient bounds, Taylor truncation, cutoff replacement and (14) apply with no terms having two or more tails, retaining the \(s\ge1\) part for one tail. For \(s=0\) the positive orders \(h\) still cost the extra factor \(P^{-1}\), and the two harmonic signal rows in place of the displayed matrix are exactly the coordinate rows, since
\[
                \frac1{2\pi i}\int_{\gamma}\frac{db}{b-d(0,0,v)}=1.
\]
The uniform invertibility needed in the rest of the argument follows in either case.

Choose \(A>0\) sufficiently small that (14)'s quadratic cost after inversion and multiplication by \((1+P)^{d_0} W(Pv)\) is at most \(A/8\). Choose \(N\) sufficiently large for all the estimates above and so that the unweighted supremum \((1+r)^{d_0}|C(p)|\) on \(I_1\) at \(r\ge N/8\) is below \(A/8\). Choose \(\beta\) sufficiently small as above so the other part of (14) costs at most \(A/8\), then the truncation and localization constants. For each large \(r\) choose an integer \(L\) with \(r=P=\omega L,\ 1\le\omega\le2\). The positive-\(h\) cost is at most \(A/8\) for sufficiently large \(r\). The localization errors are exponentially small with constants now fixed independently of \(\varepsilon,B\); since \(G_B\le C r\), we can take \(0\le\varepsilon\le\varepsilon_0\le\beta^2\) so that these errors after inversion and weighting also cost at most \(A/8\) at all sufficiently large \(r\). On the remainder of \(I_1\) outside the output interval the weight is one. On the remaining bounded range decrease \(\varepsilon_0>0\) again so that the weighted supremum stays below \(A/2\) there, uniformly in \(B\).

We have improved the bound (7) to \(A/2\). At \(\varepsilon=0\) the strict starting bound holds. For each fixed \(B\) the weighted supremum is continuous in \(\varepsilon\) since \(G_B\le B\). It therefore stays below \(A\) up to \(\varepsilon_0\) for every \(B\). Let \(B\to\infty\); (7) and (8) now give exponential decay on a smaller angular interval of \(C\) and **all** the required \(C_{\rm src}\), uniformly in the unit multiplier class.

### 7. Continuation

Use (11) at the third transformed point, on compact \(b\)-neighborhoods in \(\Re b>0\). The third patch and its coefficient sizes were fixed before the estimates. For \(|\xi|\le c'\lambda\) with small \(c'>0\), the frequency direction stays in the interval of exponential decay. For \(|\xi|>c'\lambda\), the Gaussian together with (9) in the fixed cone and the small-support bound beyond it gives exponential decay in \(\lambda+|\xi|\). All the integrals therefore converge holomorphically on a full complex neighborhood of \(a=z=0\), using synthesis \(e^{-\lambda a+i\xi z}\); the analytic coefficients are summable there. The remainder is holomorphic there already. Equality with the true fields on the open side follows from their representation on the open part in Section 1 and holomorphic uniqueness on the local side. Invert the analytic coordinates and nonzero factors. The receiving point was arbitrary, so this proves both tests on the marked line.
