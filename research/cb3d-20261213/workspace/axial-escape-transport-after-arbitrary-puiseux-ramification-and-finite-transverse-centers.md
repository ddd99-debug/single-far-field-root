# Finite projected centers for arbitrarily ramified axial escape

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0\), a real unit \(d\) and the coefficient-one incidence. Let \(C\) be any such solid and suppose the outgoing correction has an exterior continuation smooth to it. This includes an arbitrary original reference, whether convex or not. Write the correction using a compact smooth volume density on \(\bar C\) or the ordinary physical single layer for a realizer. In the first case use a smooth extension of the correction into the solid and apply \(-\Delta-k^2\), so the free outgoing potential is the extension by uniqueness. In either case let the signed pair be the unit incident planes and these potential integrals with conjugate densities and opposite exponential signs, using a common continuous root on the source. In particular the positive sign uses \(e^{ik r_q}/(4\pi r_q)\) and its incident plane is \(e^{ikd\cdot Z}\), \(r_q^2=(Z-q)^2\) with bilinear squares.

Choose orthonormal real axes with third axis \(d\), and set
\[
 a=Z_1-i Z_2,\quad c=Z_1+i Z_2,\quad
             a=t^2,\quad c=b-u^2,\quad Z_3=t u .                       \tag{1}
\]
In particular \(Z^2=t^2 b\). Let \(b\) vary in an open disk missing the projection \(q_1+iq_2\) of \(\bar C\). Use either continuous leading square root on the source wherever it exists, with the determination
\[
  r_q=t\sqrt{b-q_1-iq_2-2u q_3/t+
                   (q^2-(b-u^2)(q_1-iq_2))/t^2}.                   \tag{2}
\]
Suppose that on this determination, for all sufficiently large complex \(t\) on an \(h\)-fold cover, \(h\ge1\) and all \(b\) in an open subdisk, one signed total vanishes on
\[
               u=G(t^{-1/h},b),\qquad g(b)=G(0,b),                         \tag{3}
\]
where \(G\) is holomorphic through the zero parameter. This hypothesis includes a common hypersurface graph on this scale, after any finite ramification of the square root of \(a\). Both transverse orientations can be used by choosing the first two axes accordingly. Then on the connected graph parameter disk
\[
           g\equiv0 \qquad\text{or}\qquad b-g(b)^2=\mathrm{constant}.   \tag{4}
\]
The filled image means the compact image with all its bounded complementary components adjoined. In the second case of (4) the constant is in the projection of the closed solid **if** the root values \(\sqrt{b-q_1-iq_2}\) on the given source have filled image equal to their image, at any one of the graph parameters. Without this extra assumption the proof gives (4). This result does not require a real analytic wall, axial symmetry, a joint exterior hypothesis, a cone through a fixed real point or a second incidence.

Here is the geometric consequence. Take a connected open region of offsets \(b\) missing the projection, with both available root determinations included whenever they exist. In the chart \(a=t^2,\ Z_3=t^2\zeta,\ c=b-t^2\zeta^2\), assume that locally in this region a small disk of tilts \(\zeta\) about zero has **no nonzero limiting tilt** as \(|t|\to\infty\) of points on genuine common hypersurfaces of the two signed totals. The disk size can depend on the local offset patch. This is the case, for example, on clear axial lines in an avoiding line component where nonaxial escape has been excluded. We only assume the stated absence, not a bound on escape at zero tilt. If there is any such escape at zero tilt, then there is a nonempty finite list of alternatives, constant throughout the region, for the limiting squared values of \(Z_3/t\) over each offset:
\[
                        0\qquad\text{or}\qquad b-P_j                  \tag{A}
\]
where the zero option need not occur and the \(P_j\) are fixed complex numbers. Every listed value occurs over every offset, allowing coincidence. This part concerns positive-dimensional common **divisors**, not accidental simultaneous roots of higher codimension. It does not exclude these alternatives or prove unrestricted CB uniqueness.

## Proof

### Transformation of the equation

For the vanishing sign \(\epsilon\), put \(T=\epsilon ikt\), write \(\gamma(T^{-1/h},b)=G(t^{-1/h},b)\) by this constant rescaling, and let \(S(T,b,u)\) be the negative of its potential term. For every relatively compact smaller parameter disk and each bounded \(u\)-disk it is holomorphic for all sufficiently large \(|T|\). Formula (2) gives
\[
                     |S|\le C_R e^{M|T|}\quad (|u|\le R)
\]
there with the **same** \(M\) for all finite \(R\) since the leading root does not depend on \(u\). All expansions below are at complex infinity in a full annulus. Write
\[
 S=\sum_{n\in\mathbb Z} c_n(b,u)T^n,\qquad
 F(\lambda,b,u)=\sum_{n\ge0} n!\,c_n(b,u)\lambda^{-n-1}.
\]
The coefficients are entire in \(u\) by the contour formula using successively larger circles, and \(F\) is holomorphic for \(|\lambda|>M+1\), entire in \(u\) there. Indeed choose radii \(n/M\) at large \(n\) with \(M>0\), and use Stirling's bound. Negative coefficients satisfy \(|c_{-n}|\le C_R A_R^n\) on compact sets by one fixed circle.

The equation \(4\partial_a\partial_c+\partial_{Z_3}^2+k^2=0\), applied to the potential, gives
\[
             2(T\partial_T+1+u\partial_u)\partial_b S
                    +\partial_u^2 S-T^2 S=0 .
\]
For example \(2t^2\partial_a=t\partial_t-u\partial_u-2u^2\partial_b\) at fixed \(c,Z_3\) and \(t\partial_{Z_3}=\partial_u+2u\partial_b\) at fixed \(a,c\). On transforming this equation the operator on \(F\) is
\[
           -2\lambda\partial_\lambda\partial_b
            +2u\partial_u\partial_b+\partial_u^2-\partial_\lambda^2 .
\]
Its right side is \(c_{-1}/\lambda^2+c_{-2}/\lambda\), since these two terms also enter the nonnegative powers of \(T^2 S\). Set
\[
       p=b-\lambda^2,\qquad r=u/\lambda,\qquad
       H(p,b,r)=\lambda F(\lambda,b,u),\quad E=r\partial_r .
\]
All continuations use the continuously chosen \(\lambda\ne0\). Direct differentiation gives
\[
 4(b-p)H_{pb}+(2+4E)H_b+
        \frac{\partial_r^2-(E+1)(E+2)}{b-p}H=J,                        \tag{5}
\]
with \(J=\lambda(c_{-1}/\lambda^2+c_{-2}/\lambda)\) evaluated at \(u=\lambda r\). For example before multiplication by \(\lambda\), in \((\lambda,p,r)\) coordinates the operator is \((2\lambda\partial_\lambda+2)\partial_p-(\partial_\lambda-r\partial_r/\lambda)^2+\lambda^{-2}\partial_r^2\). In particular (5) has only the mixed second derivative in the two variables \(p,b\), and has polynomial coefficients of degree at most the order of differentiation in \(r\).


### A calculus on finite covers

For any Laurent germ \(L\) with the same type of bounds as \(S\) write \(L_m^*=\mathcal B[T^{-m}L]\), \(m\ge0\), where \(\mathcal B\) is the nonnegative coefficient transform above. With \(\ell_n=[T^n]L\), we have
\[
    \partial_\lambda L_m^*=-L_{m-1}^*+\ell_{m-1}/\lambda\quad (m\ge1).
\]
The last term accounts for the deleted constant coefficient. From a sufficiently large starting value of \(\lambda\), all \(L_m^*\) continue along every finite piecewise smooth continuation path for \(L_0^*\) off zero. On compact charts along the path with the corresponding parameter neighborhoods they satisfy
\[
                            |L_m^*|\le C A^m/m!.
\]
Indeed at the start use \(|\ell_j|\le C D^j/j!\) for \(j\ge0\), \(|\lambda|>D\), and \(n!/(n+m)!\le1/m!\) in the series. On the path, integrate the recurrence and sum using the binomial theorem, since \(j\) ordered integrations cost at most length to the power \(j\) divided by \(j!\). This also applies to the residues since \(|\ell_{l-1}|\le C D^{l-1}/(l-1)!\) and their contributions use \(m-l+1\) integrations for \(1\le l\le m\). In particular, restarting at \(\lambda_0\) anywhere on the path, the only part depending on the new values of \(L_0^*\) for \(m\ge1\) is
\[
       \frac{(-1)^m}{(m-1)!}\int_{\lambda_0}^\lambda
                          (\lambda-\mu)^{m-1} L_0^*(\mu)\,d\mu.       \tag{6}
\]
Here \(b,u\) are fixed and the starting point can depend holomorphically on \(b\). The known terms use only residues and earlier initial values multiplied by the corresponding divided powers. These estimates are locally uniform, also for any fixed finite number of derivatives on smaller charts.

Split any germ on the \(h\)-fold cover into
\[
                       \sum_{j=0}^{h-1} T^{-j/h} L_j(T)
\]
with integer Laurent germs \(L_j\), using the finite root-of-unity projection. For \(S\) only component zero is needed. Set
\[
 \eta(T,b)=\gamma(T^{-1/h},b)-g(b),\quad
 W(T,b,u)=S(T,b,u+\eta(T,b)).
\]
Both \(W\) and its components have the required bounds on every fixed \(u\)-disk, with a possible fixed increase of \(M\). Write \(F^j=\mathcal B[W_j]\). A continuation of \(F\) gives one of all \(F^j\), and conversely a continuation of the full vector gives one of \(F\), locally along paths off \(\lambda=0\) on common parameter neighborhoods. Indeed expand the shift in divided \(u\)-derivatives. In a given component each term uses
\[
                \frac{a(b)}{l!}\partial_u^l L_m^* ,
    \qquad l\le hm+h-1,\qquad |a|\le C^{m+1},
\]
because \(\eta\) starts at degree one in \(T^{-1/h}\), its powers have geometric coefficient bounds, and the input index lies in \(0,\ldots,h-1\). The transformation can be done termwise first at large \(\lambda\) by expanding at large \(T\) on circles and using the factorial estimates just proved for the resulting series. On continuation use the same factorial estimates, with Cauchy's bound for the divided derivatives on a **fixed** smaller \(u\)-disk. The inverse is given by replacing \(\eta\) with \(-\eta\) and retaining component zero. These assertions use ordinary analytic identity along the paths. They do not estimate a variable number of derivatives as a bounded operator on a disk without shrinking it. When a path and its small base neighborhoods have all \(u\)-values available, the statements hold on every compact \(u\)-set. For local continuation the inverse construction is needed only with the paths at fixed \(b,u\) for (6), including a small open margin around them.

### Singularity of the known trace

The value of \(W\) at \(u=g(b)\) is exactly
\[
                   e^{Tg(b)}\,e^{T\eta(T,b)}.                                      \tag{7}
\]
The components of the second factor have subexponential growth, since \(T\eta=O(|T|^{1-1/h})\) (bounded when \(h=1\)). Write one component as \(L^++L^-\) in nonnegative and negative powers of \(T\). The nonnegative part is entire of exponential type zero by Laurent splitting at a large circle. Thus
\[
          \mathcal B[e^{Tg}L^+](\lambda)
                   =(\mathcal B L^+)(\lambda-g).
\]
This follows directly from the binomial series at infinity. The right side is holomorphic off \(g\) and cannot be holomorphic through \(g\) unless \(L^+\) is identically zero. The transform of \(e^{Tg} L^-\) is a sum with geometrically bounded coefficients of the primitives (6) and known terms for \(L=e^{Tg}\), \(m\ge1\), \(L_0^*=1/(\lambda-g)\). It continues along every path off \(0,g\). When \(g\ne0\) it grows at most logarithmically on a full slit neighborhood of \(g\) on any such branch. In fact use paths ending by one radial approach and a bounded angular turn there. The integral of \(1/|\mu-g|\) along these paths is \(O(1+|\log|\lambda-g||)\); bounded lengths give summability by the factorial kernels, and the initial and residue terms are regular there. These assertions hold with locally holomorphic dependence on \(b\) along paths avoiding the two exceptional values.

For each fixed \(b\) at least one component has nonzero \(L^+\). Otherwise \(e^{T\eta}\) tends to zero on the whole cover, impossible since the average of \(\Re(T\eta)\) on each full lifted circle is its fixed real constant coefficient. Consequently, at \(g\ne0\) the vector of transformed traces cannot all extend through \(g\) on any continued branch. Indeed a single-valued \((\mathcal B L^+)(\lambda-g)\) bounded by a constant times \(1+|\log|\lambda-g||\) on that slit neighborhood has the bound on every small circle by continuity, and its isolated singularity is removable.


### Continuing all transverse values

We give two continuation facts for (5) to make the size of the domains in the proof precise.

First, whenever we have continued \(H\) locally along a path with a connected open set of \(r\)-values in successive overlapping charts, we still have an entire function of \(r\) on each resulting base neighborhood, shrinking it if needed. Here we start with an entire function of \(r\) on a nonempty open base. To see this on a new polydisk take the Taylor coefficients in \(r\) at a fixed point of the \(r\)-disk. On compact base subsets their moduli are bounded by \(C^{n+1}\), and on an initial smaller base ball the \(n\)-th roots tend uniformly to zero by Cauchy on arbitrarily large circles. This property propagates through overlapping base balls by the three-circles inequality on complex rays from a center, then taking the supremum. The series thus gives a joint entire extension in the \(r\)-variable. Identity on overlaps and (5) persist. This argument is for continuations in charts, with possible monodromy along paths retained.

Second, suppose \(p\) moves along a finite piecewise smooth path disjoint from the closure of a small disk \(B\) in the \(b\)-plane, the initial datum along \(p=p_i\) is known throughout this disk, and continuation has taken place along a prefix of the path at one \(b=b_0\in B\) with entire dependence in \(r\). Then it is available on that prefix throughout \(B\), with the same dependence. To prove this it suffices to work over compact subpaths with analytic neighborhoods and smaller concentric disks containing \(b_0\). Solve (5) by integrating in \(p\) from \(p_i\) and in \(b\) from \(b_0\), prescribing the two known traces, which agree at their intersection. Use a thin chain of parameter neighborhoods with the chosen path history if the path self-intersects. After division by \(4(b-p)\), the term involving \(H_b\) is integrated by parts in \(b\), leaving a single integral in \(p\) with an operator of degree at most one in \(E\) evaluated at the current \(b\), known terms from \(b_0\), and double integrals having \(r\)-order at most two. There is no unknown \(b\)- or \(p\)-derivative left.

Here are convergence details. Use coefficient norm \(\sum |a_j|R^j\) in \(r\) at any fixed \(R\ge1\). Each integral operator preserves the space of polynomials of degree at most \(n\). On these polynomials the respective norm bounds on the integrands are \(C(n+1)\) and \(C(n+1)^2\). For \(l\) single and \(m\) double integrations, the nested simplices contribute at most
\[
                 \frac{L^{l+m} D_B^m}{(l+m)!\,m!},
\]
where \(L\) bounds lengths along the path including small neighborhoods and \(D_B\) bounds the straight segments from \(b_0\). There are at most \(2^{l+m}\) orders. The sum of these estimates with the operator bounds is at most \(C'\exp(C'(n+1))\), using \((l+m)!\ge l!\,m!\). Expand the known data including integrated \(J\) and traces by monomials. Their coefficient norms decrease faster than each geometric rate on compact base sets. Thus the iterations converge normally with all finite \(R\), giving the asserted solution by holomorphic integration. This solution agrees with the old germs by uniqueness near the initial corner: the equation and the two traces prescribe the Taylor coefficients recursively in total \(p,b\) order, as functions of \(r\). Equality continues along the prefix. In particular the radius in \(b\) does not have to shrink when the available prefix increases toward a possible obstruction.

### Continuing in the \(p\)-direction from the trace

Fix \(b_0\) with \(g_0=g(b_0)\ne0\), and suppose
\[
                              2g_0g'(b_0)\ne1.                          \tag{8}
\]
Choose a finite path of \(\lambda\) from a sufficiently large point to \(g_0\), avoiding zero and avoiding \(g_0\) until the endpoint, straight near the endpoint. We can and do avoid the finitely many zeros of
\[
                         2\lambda^2g'(b_0)-g_0
\]
on the whole path, by (8). Use the induced path \(p=b_0-\lambda^2\) and a small \(B\) about \(b_0\) as in the preceding paragraph, with \(\lambda=\sqrt{b-p}\) chosen throughout along the path. Take its initial modulus large enough for the initial data. The transformed trace surface is
\[
             r=\frac{g(b)}{\sqrt{b-p}},\qquad b=B_*(p,r)
\]
locally near the path over \(b_0\). The inverse exists by the nonvanishing just imposed.

We show that \(H\) continues up to each point **before** the endpoint. Suppose the first obstruction is at such a point, where the vector of transformed traces continues locally at \(b_0\) by the path. On every compact prefix up to there, that vector is holomorphic for \(b\) in a fixed small neighborhood of \(b_0\), after shrinking for that compact portion including the alleged obstruction. By the two continuation facts we can restart (5) at \(p=p_0\) on the path arbitrarily close before the obstruction, with the full \(b\)-disk and entire \(r\). The shift calculus then also supplies all \(F^j\) with their primitives up to this restart point, locally uniformly on every compact \(u\)-set. The domains of all these known data can be kept fixed even if their norms grow.

### Local crossing with the shifted equation

Write \(D_T=T\partial_T\). Instead of applying a possibly high order trace operator to the unknown in a shrinking neighborhood, use the shifted equation itself. It reads
\[
 2(D_T+1+u\partial_u+B_1\partial_u)
                      (\partial_b-\eta_b\partial_u)W
        +\partial_u^2W-T^2W=0,\qquad B_1=\eta-D_T\eta .                \tag{9}
\]
Relative to the original operator, the new terms are
\[
 2 B_1 W_{ub}-2\eta_b D_T W_u
      -2(D_T\eta_b+\eta_b)W_u-2\eta_b(u+B_1)W_{uu}.
\]
Their coefficients start in strictly positive degree in \(T^{-1/h}\) and are holomorphic there with geometric bounds. In the component equations for \(W_j\) the original operator contributes also \(-2(j/h)\partial_b W_j\) from \(D_T\). This is only first order.

Use the transforms \(F^j\) and \(H^j=\lambda F^j\), with \(p,b,r\) as before. In a new term of positive degree \(l\), input component \(i\) gives output \(j\) with \(i+l=hm+j\). Use the \(m\)-th primitive of \(F^i\) including residues, as in (6). The transformations of the derivatives \(\partial_b,\partial_u\) at fixed \(\lambda\) are by differentiation, and that of \(T^{-m}D_T W_i\) is \((-\lambda\partial_\lambda-1+m)(W_i)_m^*\). A factor \(T^{-i/h}\) differentiated in \(D_T W_u\) gives an additional scalar \(-i/h\) in this formula, with \(i\) here the integer index. Consequently:

* For \(m=0\) all additional second derivatives outside the original operator involve **strictly lower** input index \(i<j\). They use at most one \(p\)-derivative since the pairs are \(\partial_u\partial_b,\partial_u\partial_\lambda,\partial_u^2\).
* For \(m\ge1\) the corresponding terms are operators of order at most two on (6) plus known terms. In coordinates \(p,b,r\) they involve at most one \(p\)-derivative. All coefficients on fixed local charts are bounded by \(C^{m+1}\), absorbing the factor \(m\), and there are boundedly many terms per \(m\) for fixed \(h\).

The original principal part is (5) componentwise, including known Laurent residues computed from each \(W_j\). All the transformation identities hold at large \(\lambda\) and then on the available prefix by the factorial bound and analytic identity.

To cross the putative obstruction, use
\[
 x=p-p_0,\quad z=b-B_*(p,r),\quad y=r-r_0,\qquad
 r_0=g_0/\sqrt{b_0-p_0}.
\]
Write \(h_j(x,z,y)=H^j(p,b,r)\), reserving \(h\) without an index for the ramification degree. We have \(\partial_b=\partial_z\) at fixed \(p,r\), \(\partial_p=\partial_x-(\partial_pB_*)\partial_z\) at fixed \(b,r\), and the old \(\partial_r\) uses only \(\partial_z,\partial_y\). After division by \(4(b-p)\), the left side to solve for is \(\partial_x\partial_z h_j\). Its right side has the following terms:

1. known functions, and order at most two operators in \(z,y\) on \(h_j\), together with possible first derivatives in \(x\) from the component shift \(-2(j/h)\partial_b\) in the old \(\lambda,b,u\) variables;
2. order at most two operators with at most one \(x\)-derivative on lower indices;
3. the preceding \(m\ge1\) terms with (6), again with at most one \(x\)-derivative.

The data on \(x=0\) are known by the restart, and those on \(z=0\) are exactly \(\lambda\) times the transformed traces of the exponential, since \(u=g(b)\) there. They agree at the corner. Integrate this equation on straight segments in \(x,z\) from zero, adding the two data and subtracting their corner.

For details of convergence, use
\[
        \delta=\rho-N|x|-|z|-|y|,\qquad
        \|f\|=\sup_{\delta>0}\delta|f(x,z,y)|
\]
on the holomorphic functions of finite norm, a Banach space. Take small fixed \(\rho\le1\) with a margin in all known charts, then large \(N\). Cauchy's estimates give \(C\|f\|\delta^{-3}\) for up to two \(z,y\) derivatives, \(CN\|f\|\delta^{-2}\) for one \(x\)-derivative alone and \(CN\|f\|\delta^{-3}\) for one \(x\)-derivative with one \(z,y\) derivative. Double integration of a bound \(\delta^{-3}\) costs at most \(1/(2N\delta)\), since the margin at earlier points increases by \(N\) times the remaining \(x\)-length plus the remaining \(z\)-length. Since \(\delta^{-2}\le\rho\delta^{-3}\), the terms of type 1 on the unknown have norm at most \(C/N+C\rho\), and type 2 has norm bounded independently of \(N\). The constants do not increase on shrinking \(\rho\) in a fixed larger coefficient chart.

For type 3 consider the unknown primitive (6) itself as a function on the diamond. At fixed \(b,u\) integrate over \(p'=p_0+\theta x\), \(0\le\theta\le1\), using \(\mu=\sqrt{b-p'}\). Then \(r'=u/\mu,\ z'=b-B_*(p',r')\) satisfy
\[
       |z'-z|+|r'-r|\le C l,\qquad
       |\lambda-\mu|\le C l,\quad |d\mu|\le C |x|\,d\theta,\qquad
       l=(1-\theta)|x| .
\]
Thus the earlier margin is at least \(\delta+(N-C)l\). The primitive, including the factor \(1/\mu\) for \(F^i\), has norm at most
\[
                  C^{m+1}(\rho/N)^m\|h_i\|/m!.
\]
It is holomorphic there by path integration. Cauchy's bounds applied **to this primitive** and the same double integration therefore make the sum of all type 3 operator norms \(O(\rho/N)\). The known parts and their derivatives converge normally on the chart with margin by the estimates for the history in (6).

Use the vector norm \(\max_j \sigma^j\|h_j\|\), with fixed \(0<\sigma<1\) small so that all type 2 terms together have norm below \(1/4\) by strict triangularity. Then shrink \(\rho\) and increase \(N\) so types 1 and 3 together have norm below \(1/2\), allowing the fixed factor \(\sigma^{1-h}\) for the latter. The integral equation is a contraction with known part of finite norm. The solution agrees with the old germs on a smaller diamond by the same uniqueness there. All chosen domain sizes depend on coefficient bounds and available domains, independently of the sizes of the known data.

On a smaller diamond the inverse shift now continues \(F\): for nearby endpoints keep \(b,u\) fixed along the last portion of (6), with the preceding margin estimate and then a fixed small \(u\)-disk for Cauchy bounds on compact subdiamonds. Earlier paths have entire \(u\) available. Thus the factorial estimates in the shift calculus apply. The equation for \(H\) in (5) is preserved by identity. Its continuation has all \(r\)-values by the first continuation fact, and the full disk \(B\) by the second. Taking \(p_0\) close enough before the putative obstruction crosses it, since \(r=g_0/\sqrt{b_0-p}\) varies continuously and the sizes of the diamonds are uniform. This contradiction proves continuation up to every proper prefix.

### The terminal point

Put \(p_*=b_0-g_0^2\). By (8), \(P(b)=b-g(b)^2\) is locally invertible. Choose \(b_1\) as close to \(b_0\) as needed in \(B\) with \(P(b_1)\) off the entire piecewise smooth \(p\)-path. The inversions giving \(B_*\) still work along the whole path at \(b_1\) by compactness. Using the preceding proof with \(b_1\) as the trace center continues \(H\) through the terminal point since the transformed traces are now regular throughout. By the second continuation fact we have the continuation there also at \(b_0\); it agrees on all earlier prefixes by identity at the start.

The shift calculus thus continues **all** \(F^j\) through \(\lambda=g_0\) at \(b_0\) with \(u=g_0\). This contradicts the singularity of at least one transformed trace. We have excluded (8) wherever \(g\ne0\), proving (4) by the identity theorem.

For the optional projection assertion in the second alternative, \(g\ne0\) at the chosen parameter since a holomorphic square cannot have a simple zero. Substitute (3) in (2) at that \(b\). The potential integrand is \(e^{T\rho_q}\) times a series in \(T^{-1/h}\) starting at degree \(h\), with uniformly geometric bounds. Here \(\rho_q\) is the actual leading root and the exponent after subtracting \(T\rho_q\) is regular in \(T^{-1/h}\). If \(g\) is outside the filled image there is a finite path from large \(\lambda\) to \(g\) missing zero and this compact image. The transformed components then continue through \(g\) by (6) for the individual exponentials, with uniform bounds by compact separation and factorial summability. Integration on the compact source contradicts the proved trace singularity. Thus \(g\) belongs to the filled image, which suffices for the indicated projection assertion.

### From a limiting line to graphs

Take the geometric hypotheses of (A). In the tilt chart,
\[
 r_q^2/t^2=b-q_1-iq_2-2\zeta q_3+\zeta^2(q_1-iq_2)
                         +(q^2-b(q_1-iq_2))/t^2.
\]
On a sufficiently small compact offset disk and a small closed tilt disk this stays separated from zero for large \(|t|\). Existence of the continuous root at the limiting line is necessary for any limiting point by uniform comparison; when present, both leading choices extend uniformly to the disks by the same comparison. At simultaneous zeros the two potentials have modulus at most \(C e^{C|t|}\). The larger incident plane therefore gives
\[
                            |\Im(t^2\zeta)|\le C |t|.                \tag{10}
\]
Use \(s=1/t\). The union of common hypersurface components, retaining either root choice, is locally a closed analytic hypersurface or empty for \(0<|s|\) small, by local irreducible decomposition of each joint zero set. By absence of nonzero limiting tilt we can arrange a fixed boundary circle in \(\zeta\) free of this union, for all such \(s\) and the smaller offset disk. All its roots in this cylinder tend uniformly to zero as \(s\to0\), by the same compactness argument. Projection to \((s,b)\) in this cylinder is proper with finite fibers: no fiber can contain a disk, since it would extend to the boundary circle. By local Weierstrass preparation of reduced hypersurface equations it is open if nonempty. Thus near any escaping limit it fills the whole punctured base; the escape property is both open and closed in the given connected region. The same argument works if one works on the smaller chart where both root labels are fixed, taking their union as just described.

The projected roots are given by one monic polynomial in \(\zeta\) with holomorphic coefficients on the punctured base. Indeed take the product of the local monic preparations at all finite fiber points. These glue by their generically distinct roots since the equations are reduced and the projection finite. The degree is fixed locally on the base. The coefficients are bounded and hence extend through \(s=0\), by the one-variable removable singularity theorem and the Cauchy formula with parameters. The limiting polynomial is a power of \(\zeta\). The discriminant is not identically zero. Outside the discrete exceptional offsets where the first nonidentically zero Taylor coefficient in \(s\) of the discriminant vanishes, the roots are simple over a small punctured \(s\)-disk times a neighborhood of the offset. A finite cyclic covering in \(s\) makes them single valued there by monodromy, and they extend holomorphically to the center by boundedness. Each graph uses at least one fixed root label on this cover: the two analytic simultaneous zero subsets cover the graph, so one is the whole graph.

By (10) the vanishing order of \(\zeta\) in \(s^{1/h}\) on any such cover of degree \(h\) is at least \(h\). Otherwise at a fixed offset where the leading coefficient is nonzero, rotating the covering parameter makes the leading imaginary part of \(s^{-2}\zeta\) of order strictly larger than \(|s|^{-1}\). Thus \(u=\zeta/s\) is regular there. In fact the polynomial for \(u\), obtained by dividing the \(j\)-th elementary symmetric coefficient by \(s^j\), is holomorphic across zero for **all** offsets of the chart: each forbidden lower Taylor coefficient vanishes on an open offset set and hence identically. The limiting polynomial for \(u^2\), taking the squares of the roots with multiplicity, also has holomorphic coefficients in \(b\). Every root at \(s=0\) is attained as a limit over the fixed offset by continuity of roots; conversely the bounded coefficients exclude other and unbounded limits.

Apply (4) on one generic offset neighborhood. The limiting polynomial for \(u^2\) is a product of factors \(X\) and \(X-b+P_j\) with constant \(P_j\), by (3). Identity of coefficients extends this factorization throughout the chart. On overlaps the limiting squared multisets agree: for small \(s\ne0\) both tilt cutoffs include exactly the same germs near zero, with reduced projection multiplicities, and both root labels are used. Equivalently for the list without multiplicities, equality over an open set identifies all the affine functions by choosing generic offsets. Connectedness propagates the list and proves (A).

