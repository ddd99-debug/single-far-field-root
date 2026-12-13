# Proposition 270. An entire circle of positive short roots at an actual nonorthogonal crossing

## statement

Let two original bodies \(A,B\) have equal full columns, and take an exposed transverse rim whose two tangent planes are not orthogonal. Choose a regular open subarc on which the first nonzero transverse degree \(m\) of the physical total is constant with nonvanishing coefficient. Such subarcs are relatively dense by the finite-order property and the argument of native 67-FP1. Parametrize the arc by arclength \(s\), point \(p(s)\), tangent \(e\). Put \(e_2=\nu_A\) and choose \(e_1\) tangent to \(A\), orthogonal to the rim, so the \(B\) tangent ray pointing into the \(A\) fluid is \(\cos\alpha\,e_1+\sin\alpha\,e_2\) with \(0<\alpha<\pi/2\). The angle is locally constant as recalled below. Write \(a=\cot\alpha\). On \(A\) in the normal section take
\[
             y_\delta=p+\delta e_1+O(\delta^2)e_2,\qquad \delta>0.
\]
For all sufficiently small \(\delta\), **every** unit tangent \(v\) to \(A\) at \(y_\delta\) has a simple regular common root
\[
 Z=y_\delta+\delta L_\delta(\nu_A(y_\delta)+iv),\qquad
 L_\delta=\frac1{a-i(v\cdot e_1)}+O(\delta).
\]
Its circle touches \(A\) only at that foot with strict quadratic clearance, and \(\Re L_\delta\) stays bounded below by a positive constant. The common graph arrives there from the actual zero sheet on the \(B\) wall in the local \(A\) fluid. All statements are uniform on compact regular subarcs. They apply also after exchanging \(A,B\). The contacts are local to the seam and need not be global supports.

## proof

The two fields agree on the unbounded exterior sector by Rellich. Their smooth jets agree on the rim from that sector. Near it the fluid side of \(B\) adjoining the part of its wall inside the \(A\) fluid belongs to this sector. Thus \(U_A\) vanishes on that part of the \(B\) wall. This uses only local transversality and exposure. In coordinates \(p(s)+t e_1(s)+X e_2(s)\) put
\[
        H_j(t,X)=\frac{(t+iX)^j-(t-iX)^j}{2i},\qquad
        C_j(t,X)=\frac{(t+iX)^j+(t-iX)^j}{2}.
\]
The degree \(m\) transverse polynomial is harmonic since the transverse Laplacian is the only part lowering degree by two. Its two ray zeros give \(A_0(s)H_m\) with \(A_0\ne0,\ \sin(m\alpha)=0\). Thus the angle is locally constant. In all three fixed coordinates at \(p\), the homogeneous degree \(m\) term is the same: all lower transverse coefficients vanish on the subarc. For the reflected component use \(\overline{A_0} H_m\). These are the finite real jets of native 67-FP1 and the normal-section framework of reference 154.

We describe carefully the uniform complex blow-up being used. At targets \(p+\delta Z'\) with \(Z'\) bounded and the entire characteristic circle in the own fluid of \(A\), the continuation on the short physical lift has the ordinary Taylor expansions from \(p\) in complex variables, to every fixed order, also after each fixed derivative. For the applications here the lifts arise by real approaches or paths of bounded \(Z'\) from them. Use the smooth extension with flat residual in Proposition 269. Outside the inner wall collar of width \(C\sqrt{\delta}\) the radicals stay on the near-positive choice throughout such paths by comparison with \(|p-y|^2\) at each source \(y\). In that collar every fixed jet of the integral is \(O(\delta^N)\) for every \(N\) by flatness and the circle distance estimate. Taylor expansion off the collar uses the same integrable bounds as in Proposition 269 on the straight interpolation to the base. This proves the stated expansions without assuming analytic wall coordinates. Limits also hold for the ordinary tangencies below, either by the flat densities or by integration by parts on the surface.

Write the scaled target in coordinates \(X,t,z\) along \(e_2,e_1,e\). Up to \(O(\delta)\), the scaled ruling has coordinates \(L,1+i v_1L,i v_3 L\), where \(v_1=v\cdot e_1,\ v_3=v\cdot e\). Its intersection with the leading \(B\) plane \(t=aX\) is \(L=(a-i v_1)^{-1}\). This is a simple zero of \(H_m\) along the ruling, with derivative bounded away from zero uniformly, since \(X=L\ne0\) and the different linear factors of \(H_m\) meet only at \(t=X=0\).

For \(L'\) on a small closed disk about \(L\), \(\Re L'>c>0\). The actual circles at \(y_\delta+\delta L'(\nu_A+iv)\) have their supporting point \(y_\delta\) in the tangent plane there. At every other point their outward normal height above that plane is bounded below by \(c'|y-y_\delta|^2/\delta\): on the circle \(2\delta\Re L'\) times the displacement along the normal projected into the circle plane, with the appropriate fixed normalization, gives a quadratic bound. More explicitly the vector from the foot to the center is \(\delta(\Re L'\nu_A-\Im L' v)\); the projection of \(\nu_A\) onto the circle plane equals \(\Re L'\) times this vector divided by \(\delta |L'|^2\). The displacement from the foot dotted with this vector is half its squared length. The wall departs from its tangent plane by at most a fixed multiple of that square, proving the assertion and nonfocality for small \(\delta\). Such circles are accessible by a small outward translation, then contraction of the imaginary displacement in the local fluid. Equivalently for fixed small positive translation use the short path keeping the scaled center fixed and shrinking the imaginary displacement, for which the planar clearance increases as the radius decreases. In the limiting planar contact chart the derivative of clearance along this contraction is strictly positive, and this persists near contact for the actual scaled wall.

On this complex \(L'\)-disk the field is holomorphic as a uniform limit of the translated germs. Its first component divided by \(\delta^m\) differs from \(A_0 H_m(1+i v_1L',L')\) by \(O(\delta)\) with derivatives. Thus the first root \(L_\delta\) exists with the stated expansion and is uniformly simple in scaled variables.

We verify the common-graph assertion, which does not follow from the two leading polynomials alone. Write \(Z_0=(L,aL,i v_3L)\) in scaled coordinates, allowing the \(O(\delta)\) variation of \(v\); along the limiting construction take its normalized tangent projection onto \(\operatorname{span}(e_1,e)\), changing coordinates by \(O(\delta)\). The segment
\[
                  \Re Z_0+i h\Im Z_0,\qquad 0\le h\le1
\]
lies on the leading \(B\) plane. Its circle has minimum normal height \((1-h)\Re L\) over the limiting \(A\) plane since \(\Im(t,z)=(v_1,v_3)\Re L\) there. Along the segment \(X\ne0\) and the derivative of the first polynomial in the ruling direction stays uniformly nonzero. For the true scaled problem start the segment at the real \(B\) point differing from \(\Re Z_0\) by \(O(\delta)\) (vary its \(t\) coordinate) and end it at the first root just found. The new straight interpolation differs in \(C^1\) by \(O(\delta)\), and has minimum clearance at least \(c(1-h)\) in scaled units for \(h<1\). Away from the end this follows by compactness, and near the end by the nondegenerate minimum defining the smooth clearance with negative \(h\)-derivative uniformly separated from zero, since the scaled real wall converges smoothly to its plane.

Along the interpolation the scaled first function has residual \(O(\delta)\) also in its first path derivative, hence \(O(\delta(1-h))\) by its end value. Correct along the fixed complex ruling direction by \(O(\delta(1-h))\) to solve the first equation, using the uniform simple derivative and bounded second derivatives on disks of radius \(c'(1-h)\) in the open chamber. This follows directly by the one-variable Taylor estimate and Rouché on disks of sufficiently large constant times \(\delta(1-h)\), using the initial simple zero when \(h=0\). The corrections stay on the open side and are unique near zero, so they join along the path. At its real start the first regular graph is common by the actual Dirichlet wall patch. The identity theorem follows along the regular graph to the end, and the local connected adjacent side is common by the transversality of the ruling derivative as in Proposition 268. Taking limits proves the result for both components.

# Proposition 271. The true phase separation of all short roots, including both end directions under twist

## statement

In Proposition 270 let \(\rho(s)=\overline{A_0(s)}/A_0(s)\), let \(\tau=e_1'\cdot e_2\), and put \(L=(a-i v_1)^{-1}\). Write \(\rho_A(\delta)\) for the true ratio \(\overline{q_A}/q_A\) at \(y_\delta\), and \(\rho_B(\delta,v)\) for the ratio of the second and first ruling derivatives on the arriving zero graph. Both are defined for small positive \(\delta\). Then
\[
          \rho_B(\delta,v)-\rho_A(\delta)
                     = i\delta\,v_3 L\,\rho'(s)+O(\delta^2).
\]
On each compact subarc with \(\tau\rho'\ne0\) there is a uniform \(c>0\) such that
\[
       |\rho_B(\delta,v)-\rho_A(\delta)|\ \ge\
                       c\delta (|v_3|+\delta)
\]
for the **whole** real unit tangent circle, at small \(\delta\).

On a whole subarc of constant \(\rho\), take a smaller regular subarc for \(U^--\rho U^+\) of transverse degree \(l>m\) with nonzero coefficient. Then on compact subarcs and for \(|v_3|\ge\eta>0\) the discrepancy is at least \(c_\eta\delta^{l-m}\). This last assertion does not include the two directions with vanishing limiting rim component.

## proof

Work at a fixed foot parameter \(s=s_0\). Use real tubular coordinates \(p(s)+t e_1(s)+X e_2(s)\) and their finite jets also for complex substitutions. Put \(A=A_0(s_0)\), \(V=U^- -\rho(s_0) U^+\). The transverse coefficients of \(V\) through degree \(m\) vanish at \(s_0\). Its degree \(m+1\) coefficient vanishes there as well. Indeed the transverse Laplacian of that coefficient is zero by the equation, since longitudinal terms have not yet entered and all lower transverse coefficients of \(V\) at the foot vanish. Both rays give zero values and \(\sin((m+1)\alpha)\ne0\). This is the first transverse phase cancellation in native 67-FP1. The degree \(m\) coefficient of \(V\) as a function of \(s\) is \(B(s) H_m\), with
\[
 B(s)=\overline{A_0(s)}-\rho(s_0) A_0(s),\qquad B'(s_0)=A\rho'(s_0)=C.
\]
Thus the first possibly nonzero full homogeneous polynomial of \(V\) at degree \(m+1\) is \(C z H_m(t,X)\) in fixed coordinates. At the scaled endpoint the leading \(z\)-coordinate is \(i v_3 L\). The ratio of derivatives uses the simple derivative of \(H_m\) there and \(H_m=0\) at leading order. Since \(\rho_A=\rho+O(\delta^2)\), the first display follows. All uses of Taylor expansion follow from the flat-source estimates of Proposition 270; the expansions do not require an analytic coordinate transformation across the rim.

For the second order let \(D=B''(s_0)\). The transverse degree \(m+2\) coefficient \(P\) of \(V\) at this foot satisfies
\[
           \Delta_{t,X} P=-D H_m+2m\tau C C_m .
\]
In detail, with curvature components \(\kappa_i=e'\cdot e_i\), \(h=1-\kappa_1 t-\kappa_2 X\) and \(J=-X\partial_t+t\partial_X\), the metric is
\[
 h^2 ds^2+(dt-\tau X ds)^2+(dX+\tau t ds)^2 .
\]
The Laplacian is \(\Delta_{t,X}-h^{-1}(\kappa_1\partial_t+\kappa_2\partial_X)+h^{-1}(\partial_s-\tau J)h^{-1}(\partial_s-\tau J)\), by substitution in divergence form as in reference 154, Section 2. At degree \(m\) at \(s_0\) the only surviving inhomogeneity is \(D H_m-2\tau C J H_m\), giving the displayed equation. Wall shifts of lower terms contribute zero at that foot. With \(r_\perp^2=t^2+X^2\) and \(b_0=m\tau C/(2(m+1))\) we get
\[
 P=-\frac{D}{4(m+1)}r_\perp^2 H_m+
           b_0\big(r_\perp^2 C_m-C_{m+2}-\tan\alpha\, H_{m+2}\big).
\]
Indeed \(\Delta(r_\perp^2 H_m)=4(m+1)H_m\), and likewise for \(C_m\). The bracket vanishes on the second ray because \(1-\cos(2\alpha)-\tan\alpha\sin(2\alpha)=0\). The two ray values fix the harmonic correction since \(\sin((m+2)\alpha)\ne0\) by the nonright angle.

Differentiate in the polar angle at each ray and divide by the angular derivative of \(A H_m\). The coefficients of squared transverse distance in the two derivative ratios at fixed \(s_0\) are
\[
 d_1=-\frac D{4(m+1)A}-\frac{(m+2)\tau\rho'}{2(m+1)}\tan\alpha,\qquad
 d_2=-\frac D{4(m+1)A}+\frac{(m+2)\tau\rho'}{2(m+1)}\tan\alpha .
\]
The wall shifts of order two or higher and the higher terms of the denominator do not contribute at this order to the ratio for \(V\), which starts two transverse orders later at \(s_0\). On a regular graph the ratio is the same for any transverse differentiation.

Now let \(|v_3|=O(\delta)\), \(v_3=\delta h_0\), and \(\sigma=\pm1\) the limiting sign of \(v_1\). Then \(v_1=\sigma+O(\delta^2)\) and \(L=\sin\alpha\,e^{i\sigma\alpha}+O(\delta^2)\). At the foot
\[
         e\cdot\nu_A(y_\delta)=-\tau\delta+O(\delta^2)
\]
by symmetry of the normal derivative on tangent vectors, since \(e_2'\cdot e_1=-\tau\). The varying \(s\)-coordinate of the complex endpoint is
\[
        s_0+\delta^2 \sin\alpha\,e^{i\sigma\alpha}
                        (-\tau+i h_0)+O(\delta^3).
\]
Indeed the displacement along the fixed rim tangent has just this leading term, and changing to tubular longitudinal coordinate introduces a relative \(O(\delta)\) correction. Its complex transverse distance along the second ray to first order is \(\delta e^{i\sigma\alpha}\), meaning the coefficient of the unit vector \((\cos\alpha,\sin\alpha)\). These are finite Taylor coordinate calculations at a nonzero scaled root. For clarity the angular derivative in the transverse plane can be used there because it is transverse to the scaled graph. The values of the angular derivatives of \(V\) through degree \(m+2\) under this scaling come only from \(B'(s_0)(s-s_0)H_m\) and \(P\); the degree \(m+1\) coefficient vanishes at \(s_0\), and its variation contributes \(O(\delta^{m+3})\). Thus no analytic continuation of the real conormal along the smooth seam is being assumed.

Consequently the discrepancy divided by \(\delta^2\) is
\[
 \rho'\sin\alpha\,e^{i\sigma\alpha}(-\tau+i h_0)
                  +d_2 e^{2i\sigma\alpha}-d_1+O(\delta)
\]
uniformly for bounded \(h_0\). If \(\rho'\ne0\), then \(D/(A\rho')\) is real: \(D=\overline{A_0''}-\rho A_0''\) and \(A\rho'=\overline{A_0'}-\rho A_0'\) belong to the same real line. After division by \(\rho'e^{i\sigma\alpha}\) the real part is
\[
                 \frac{\tau\sin\alpha}{m+1}+O(\delta).
\]
This is nonzero under the twist assumption. It gives the desired bound for bounded \(h_0\); for \(|v_3|\ge K\delta\) with \(K\) sufficiently large the first-order estimate gives the bound directly.

Finally suppose \(\rho\) is constant on an interval. The fixed combination \(V\) cannot vanish in an open set since its two incoming phases are independent on the real end. On a regular subarc as specified let its leading coefficient be \(A_l H_l\), so \(\sin(l\alpha)=0\). Differentiating the two homogeneous polynomials on each limiting ray gives
\[
 \delta^{m-l}(\rho_B-\rho_A)=
 \frac{l A_l}{m A}
  \left\{\frac{\cos(l\alpha)}{\cos(m\alpha)}
                   \left(\frac L{\sin\alpha}\right)^{l-m}-1\right\}
                   +O(\delta).
\]
For \(|v_3|\ge\eta\), \(|L|/\sin\alpha\) is uniformly greater than one since \(|v_1|^2\le1-\eta^2\) and \(1+a^2=1/\sin^2\alpha\). This proves the final assertion.

The estimates are projective independence of real and complex conormal data, not a derivation of a second positive complex root. The global strict-convexity and record hypotheses of reference 1752 are not supplied by this crossing calculation.

# Proposition 272. Ordinary positive contacts near a twisted right-angle rim

## statement

At an exposed orthogonal crossing arc put \(e_1=\nu_B,\ e_2=\nu_A\) along the seam, \(e\) its arclength tangent, and \(\tau=e_1'\cdot e_2\). Assume \(\tau\ne0\) on the arc. About a fixed foot write \(t,X,z\) for Cartesian coordinates along \(e_1,e_2,e\). Use the actual local graphs
\[
 \begin{split}
 A:\quad X&=\tfrac12(\alpha t^2+2\tau t z+\kappa z^2)+O(|(t,z)|^3),\\
 B:\quad t&=\tfrac12(\beta X^2-2\tau X z+\gamma z^2)+O(|(X,z)|^3).
 \end{split}
\]
Thus \(A\) and \(B\) here denote their walls in the graph notation, with fluid on the greater-coordinate side. Let \(K\) be the first graph Hessian. On \(A\) take the point \(y_\delta\) given by \(t=\delta,\ z=0\). For unit directions \((b,c)\) with \(b\ne0\) and
\[
                  \alpha+\tau c/b>\max(0,\lambda_{\max}(K)),            \tag{1}
\]
use the unit tangent \(v\) whose orthogonal projection to \((e_1,e)\) is positively proportional to \((b,c)\). There is an actual simple common root \(Z=y_\delta+\lambda(\nu_A(y_\delta)+iv)\) with
\[
       \lambda=\frac{i\delta}{b}+
         \delta^2\left(\frac{\alpha}{b^2}+\frac{\tau c}{b^3}
                    + i\,\frac{\beta-\gamma c^2}{2 b^3}\right)
                   +O(|\delta|^3).                                    \tag{2}
\]
Both signs of small nonzero \(\delta\) work. The root has positive real part in its ruling parameter, only the designated real touch and ordinary quadratic clearance. It belongs to a common graph arriving from the actual \(B\) wall on the \(A\)-fluid side. The two ruling derivatives have projective ratio different from the true conormal ratio at the anchor. More precisely, if \(m<l\) are the two successive independent real transverse orders on the twisted arc, the discrepancy has size comparable to \(|\delta|^{l-m}\). The statements are uniform on compact subarcs and closed direction sets inside (1). Such directions contain a nonempty open set. Interchanging \(A,B\) gives the corresponding assertion.

## proof

The mixed terms in the graphs follow by differentiating the two wall normals along the seam: \(e_2'\cdot e_1=-\tau\) and \(e_1'\cdot e_2=\tau\). We recall why the two real orders exist, as in references 151 and 156. With the notation \(H_j,C_j\) of Proposition 270 a leading transverse term is \(A_0(s)H_m\), \(m\) even. The coefficient of degree \(m+1\) is \(A_0\) times a real polynomial fixed by the geometry, because the transverse Laplacian and the two ray values fix it uniquely in odd degree. At degree \(m+2\), in polar angle \(\theta\) of \((t,X)\), the boundary ray values are again real multiples of \(A_0\). By the frame operator of Proposition 271 the derivative terms entering the equation at degree \(m\) are \(A_0''\sin(m\theta)-2m\tau A_0'\cos(m\theta)\). Test against \(\sin((m+2)\theta)\) on \([0,\pi/2]\). The unknown term is reduced to its endpoint values and the \(A_0''\) term drops out. The cosine pairing equals \((m+2)/(2(m+1))\ne0\). Thus \(A_0'\) is a real smooth multiple of \(A_0\); the leading coefficient nowhere vanishes and \(\rho=\bar A_0/A_0\) is constant. Starting with the least degree not identically zero is legitimate by finite Dirichlet order on either side. Apply the same reasoning to \(V=U^- -\rho U^+\), a nonzero constant multiple of an independent real quadrature by the incident asymptotics. Its first term is \(A_l H_l\) with \(l>m\) even and \(A_l\ne0\) throughout. These are the only phase transport conclusions used.

Write \(\lambda=i\delta/b+\delta^2 L\). Uniformly for bounded \(L\), substitution gives
\[
 t=i\delta^2(bL-\alpha/b)+O(|\delta|^3),\qquad
 X=i\delta/b+O(\delta^2),\qquad z=-\delta c/b+O(\delta^2).
\]
Indeed the normal to \(A\) is \((-\alpha\delta,1,-\tau\delta)+O(\delta^2)\), and the unit tangent is \((b,(\alpha b+\tau c)\delta,c)+O(\delta^2)\). Let \(g_B(X,z)\) be the second graph. Its formal evaluation to order two gives
\[
 t-g_B(X,z)=\delta^2\left(i(bL-\alpha/b)
                 -\frac{-\beta+2i\tau c+\gamma c^2}{2 b^2}\right)
                 +O(|\delta|^3).
\]
The indicated linear factor in \(L\) has the unique root \(L_0\) of (2).

On a small closed \(L\)-disk about \(L_0\), \(\Re(1/\lambda)=b^2\Re L+O(|\delta|)\) is strictly above both zero and \(\lambda_{\max}(K)\). Every displacement \(w\) on the circle from \(y_\delta\) satisfies exactly
\[
                \nu_A(y_\delta)\cdot w
                      =\tfrac12\Re(1/\lambda)|w|^2 .
\]
This follows by the center projection calculation of Proposition 270. Comparing to the moving real graph Hessian proves strict clearance away from the foot and positive second variation there. All these small circles can be translated a short distance in the \(e_2\) direction into the fluid and then joined to real points in the local chamber, taking a translation of order \(|\delta|\) before contracting the imaginary displacement if needed. The continued fields are holomorphic in \(L\) by taking the translated limits.

The Taylor estimates on this disk are those of Proposition 270. The Taylor series of \(U^+\) at the seam point is formally divisible by \(t-g_B(X,z)\): its restriction to the real \(B\) graph on the \(A\) fluid half vanishes, so every Taylor coefficient of that restriction vanishes. The leading quotient is \(A_0 H_m(t,X)/t\), whose value at \(t=0\) is \(m A_0(-1)^{(m-2)/2}X^{m-1}\), a nonzero signed multiple of \(X^{m-1}\). Therefore \(U^+/\delta^{m+1}\) on the disk is a nonzero constant times \(L-L_0\) plus \(O(|\delta|)\), and has one simple zero \(L_\delta=L_0+O(|\delta|)\). These calculations only substitute finite jets. The true first field is used in finding the zero.

Here the limiting scaled circle lies in a tangent plane, so gluing the graph requires a separate argument. At the zero just found hold \(z\) fixed and increase \(X\) by a real \(s\) from 0 to \(c_0|\delta|\), for a fixed small \(c_0>0\). On this uncorrected path the signed clearance for \(s>0\) is at least \(c_1 s\), since the local graph is a graph in \(X\) and every point of the initial circle was outside or on it. A small complex change of \(t\) of size \(c_2 s\) preserves the open side by the bounded motion of the circles under translation and tilt (the imaginary length is comparable to \(|\delta|\)). On the uncorrected path \(t=O(\delta^2)\) and \(|X|\asymp|\delta|\). The expansion gives \(|\partial_X U^+|\le C|\delta|^m\): the derivative of the degree \(m\) term has a factor \(t\). Also \(|\partial_t U^+|\ge c_3|\delta|^{m-1}\) and the second derivatives are bounded by \(C|\delta|^{m-2}\) on the small disks. Thus the residual is \(O(s|\delta|^m)\). The simple-root estimate in the \(t\) variable gives a correcting displacement \(O(s|\delta|)\), well within the available disk. The corrections join continuously to the marked endpoint.

At the far end of this short path \(\Re X\ge c_0|\delta|/2\) and \(\Im(t,z)=O(\delta^2)\). Holding the real parts of \(X,z\) fixed, shrink their imaginary parts to zero, solving the first equation for \(t=O(\delta^2)\). Throughout this interpolation \(|X|\asymp|\delta|\) and the circle's entire normal variation is \(O(\delta^2)\), since that variation has radius \(|\Im(t,z)|\). The linear leading \(t\) derivative and the \(O(|\delta|^{m+1})\) residual at \(t=0\) give a unique root in a sufficiently large fixed multiple of the \(\delta^2\)-disk. If \(\Im X=0\) the same clearance bound holds also for the real limiting singleton. At the real endpoint this root is the actual real \(B\) graph point. The first field is regular along the path; its zero graph is therefore common by propagation from that physical patch, giving the true two-component root and common adjacent side as before.

On the \(A\) foot the ratio for \(V\) relative to \(U^+\) is \((l A_l/(m A_0))\delta^{l-m}+O(|\delta|^{l-m+1})\). At the complex root the transverse derivatives along the ruling give the additional factor
\[
         \frac{(-1)^{(l-2)/2}}{(-1)^{(m-2)/2}}\,(i/b)^{l-m}
                     = b^{-(l-m)} .
\]
Indeed \(\partial_t H_j\) supplies the signed coefficient above and the \(\partial_X,\partial_z\) contributions are of higher order there. As \(\rho\) is constant, the discrepancy of the two original ratios is thus
\[
         \frac{l A_l}{m A_0}\delta^{l-m}
                        \big(b^{-(l-m)}-1\big)+O(|\delta|^{l-m+1}).
\]
Condition (1) excludes \(c=0\) and hence \(|b|=1\). This proves the bound. The assumption \(\tau\ne0\) allows the left side of (1) to become arbitrarily large by choice of \(c/b\). No conclusion for an untwisted orthogonal rim follows by this limit.

# Original target

## statement

# 三维固定单位平面波声软障碍的 CB 唯一性问题

任意预先固定实数 \(k>0\) 和方向 \(d\in S^2\)。唯一物理入射是系数严格为一的 \(p(x)=e^{ikd\cdot x}\)。

障碍 \(D\subset\mathbb R^3\) 是非空、有界、路径连通的开集。它的整个边界是一侧嵌入的紧致连通 \(C^\infty\) 曲面，自身的完整外域 \(G_D=\mathbb R^3\setminus\overline D\) 连通。允许一切符合这些条件的嵌入和拓扑。两个物体的共同流体可以有有界分支。

在整个 \(G_D\) 上取声软总场 \(U_D=p+s_D\)，满足 \((\Delta+k^2)U_D=0\) 和 \(U_D|_{\partial D}=0\)。散射场 \(s_D\) 满足出射 Sommerfeld 条件。固定远场约定
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}),\qquad \theta\in S^2 .
\]

解决以下数学问题。证明对于每对这样的障碍，在所有观察方向上 \(F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\) 推出 \(D_1=D_2\)，或构造满足上述全部条件、在同一预设入射下有完全相同复远场的两个不同障碍。若使用标准化频率和方向，须给出返回给定 \(k,d\) 的精确变换。两种结论都要求完整论证和独立的全链核验。

## proof

**OPEN.** C023 (references 25–26) gives finite fibers. For a distinct pair, e069ec44db95bf21 (reference 27) gives strict nesting or exposed transverse crossings. The conormal condition in 9c6765dbbdd8695f (reference 29) removes the crossing case at its stated scope. References 31–32 prove a residual singleton fiber after perturbation in any prescribed wall patch, including the rank-one case. References 33–34 use C054(B) and 788781(T1) to produce a same-genus singleton by a localized change. The fixed exceptional pair in the target has undergone no such change. The comparison zero modes of reference 20 and the mixed incidence of references 15 and 24 retain their printed scopes. References 35–36 give sectorwise energy divergence for the toroidal limits under their stated hypotheses.

For fixed equal-data bodies, (26) constrains their two actual continuations even on hidden fluid. If the materials are disjoint above a level below \(b_F(n)\), a connected piece of one differing chamber must reach both physical walls there. In the strictly nested case reference 14 reduces equality to a complete shell eigenfunction reproducing \(p_d\) throughout \(D_+\). Proposition 14 shows that even exact interior and exterior agreement for all four real incoming and outgoing layer components can be realized by two displaced sheets. A single physical inner sheet still requires a complete zero wall of the actual continued field.

The complex-zero and focal constraints apply to fixed measured fields. They force the convex carrier to contain the centerline hull for round tubes around arbitrary space curves. Corollary 13a gives singleton data with arbitrarily many distinct cap heights passing the full paired-zero test. Formula (23) bounds the angular order of an exceptional match and allows an isolated zero at the prescribed incidence. The finite azimuthal spectrum theorem excludes that construction for a nonaxial body, while general scattered fields can have infinitely many modes. For a regular planar section, (27)–(28) determine the difference of the physical Cauchy data from the capped conormal transform. A full far-field match does not give this split. Proposition 22 obstructs a small deformation of the original integration cycle, and Proposition 23 exhibits a single atomic term acquired by continuation of a true unit-plane response. The visible-planar-patch result in Proposition 24 requires a reflecting patch on both candidates. The relative kernel in Proposition 25 loses its common output immediately for the stated mixed illumination. Proposition 26 excludes a finite real multipole representation, including at multiple centers, while leaving arbitrary physical conormals admissible. In Proposition 27 a continuation of a matched mixed-incidence field recovers the exact unit plane and the same outgoing field but loses both real wall traces. Proposition 28 does carry the zero hypersurface through a contact when the actual field extends through every real wall point touched by its circle. An arbitrary fixed pair need not supply those extensions. Propositions 29–30 distinguish the two signs at a nonreal contact without producing a physical continuation through it. The boundary jet in (32) applies on the accessible contact line, and rank two in the fluid allows exceptional zero surfaces. The nonumbilic case in Proposition 36 gives actual source area for every strictly nested hypothetical pair. Under a different illumination Proposition 37 has two radiating legal walls and distinct source and target phase ratios on an open grazing family. Proposition 38 excludes some continuously distributed source phases. A small shared material forces a discrepancy in a hidden chamber by Proposition 39; the data alone do not give equality in that chamber. The energy in Proposition 34 vanishes on a repeated level. Neither an unconditional uniqueness chain nor an exact distinct pair at the prescribed pure plane is available. No candidate has been submitted to the original verifier.
