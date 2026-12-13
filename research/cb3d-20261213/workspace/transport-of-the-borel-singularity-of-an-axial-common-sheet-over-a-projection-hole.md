# Transport of the Borel singularity on a scaled axial sheet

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
Suppose that on this determination, for all sufficiently large complex \(t\) and all \(b\) in an open subdisk, one signed total vanishes on
\[
               u=G(1/t,b),\qquad g(b)=G(0,b),                         \tag{3}
\]
where \(G\) is holomorphic through the zero parameter. This hypothesis includes a common hypersurface graph on this scale, unramified after taking the square root of \(a\). Both transverse orientations can be used by choosing the first two axes accordingly. Then on the connected graph parameter disk
\[
           g\equiv0 \qquad\text{or}\qquad b-g(b)^2=\mathrm{constant}.   \tag{4}
\]
In the second case the constant is in the projection of the closed solid **if** the root values \(\sqrt{b-q_1-iq_2}\) on the given source have filled image equal to their image, at any one of the graph parameters. Without this extra assumption the proof gives (4). This result does not require a real analytic wall, axial symmetry, a joint exterior hypothesis, a cone through a fixed real point or a second incidence.

## Proof

### Transformation of the equation

For the vanishing sign \(\epsilon\), put \(T=\epsilon ikt\), write \(\gamma(1/T,b)=G(1/t,b)\) by this constant rescaling, and let \(S(T,b,u)\) be the negative of its potential term. For every relatively compact smaller parameter disk and each bounded \(u\)-disk it is holomorphic for all sufficiently large \(|T|\). Formula (2) gives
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

### The transformed trace

Write \(\mathcal B\) for the displayed coefficient transform and
\[
 F_m=\mathcal B[T^{-m} S],\quad m\ge0,\qquad
 \partial_\lambda F_m=-F_{m-1}+c_{m-1}/\lambda\quad(m\ge1).
\]
At a fixed starting \(\lambda\) sufficiently far out, on bounded \(u\)-sets these functions satisfy \(|F_m|\le C A^m\) with constants independent of \(m\), by the same coefficient estimate. The extra residue in this derivative comes from the constant power lost on dividing by \(T\). In the series for \(F_m\), its coefficients are \(n!c_{n+m}\), bounded after division by \(|\lambda|^{n+1}\) by \(C (M+1/2)^{n+m} n!/(n+m)!|\lambda|^{-n-1}\) on any fixed compact parameter block by enlarging \(C\). Thus all primitives are initialized by convergent series. After continuation to a new point \(\lambda_0\) on any finite piecewise smooth path where \(F\) continues locally uniformly, these bounds with changed constants persist on compact parameter subsets along the path. This follows from iterated integration, with a factor \(L^j/j!\) for path length \(L\) and \(j\) primitives. For subsequent short paths at fixed \(b,u\),
\[
 F_m(\lambda)=R_m(\lambda)+\sum_{j=0}^{m-1} F_{m-j}(\lambda_0)
                  \frac{(-1)^j(\lambda-\lambda_0)^j}{j!}
       +\frac{(-1)^m}{(m-1)!}\int_{\lambda_0}^\lambda
                        (\lambda-\mu)^{m-1}F(\mu)\,d\mu .           \tag{6}
\]

The known correction \(R_m\) is the sum, for \(l=1,\ldots,m\), of the \((m-l+1)\)-fold primitives from the same point of \(c_{l-1}/\lambda\) with signs \((-1)^{m-l}\). Since \(|c_{l-1}|\le C A^{l-1}/(l-1)!\), these terms together are bounded by \(C B^m/m!\) on finite paths staying off zero. We use (6) with the starting \(\lambda_0\) also allowed to vary holomorphically with \(b\), independently of \(u\).

Define \(A_{mj}(b)=[v^m](\gamma(v,b)-g(b))^j\), zero for \(j>m\), bounded by \(C^m\) on smaller disks for \(1\le j\le m\). On transforming the exact trace \(S(T,b,\gamma(1/T,b))=\exp(T\gamma(1/T,b))\) we get
\[
 F(\lambda,b,g(b))+
 \sum_{m\ge1}\sum_{j=1}^m\frac{A_{mj}(b)}{j!}
                       \partial_u^j F_m(\lambda,b,g(b))=D(\lambda,b).
                                                                        \tag{7}
\]
Here \(D=\mathcal B[\exp(T\gamma(1/T,b))]\). The identity first holds near infinity: expand on a fixed large \(T\)-circle and use the absolute normal convergence of the transformed sums for sufficiently large \(|\lambda|\). In fact \(n!/(n+m)!\le 1/m!\) in the estimate just given, and Cauchy on a fixed \(u\)-disk handles the divided derivatives. The same factorial tail in \(m\) persists after a finite path by the binomial theorem and the iterated-integral bound. In particular the known terms from (6) in (7) are holomorphic on short continuation charts with all required parameter derivatives.

The right side continues along any path avoiding zero and \(\lambda=g(b)\). When \(g(b)\ne0\), at that latter point it has a nonzero pole term with at most logarithmic remainder. Indeed
\[
 e^{T\gamma(1/T,b)}=e^{Tg(b)}\sum_{m\ge0} d_m(b)T^{-m},\quad
 d_0(b)\ne0,\qquad |d_m|\le C A^m .
\]
For \(m=0\) the transform of the corresponding exponential is \(1/(\lambda-g)\). For \(m\ge1\) use (6) with that function in place of \(F\), initialized with the same factorial tail. Along a straight final approach, the integral of its modulus is \(O(1+|\log|\lambda-g||)\) and the kernels are summable with these weights. These descriptions are local in \(b\) and use the branches along the chosen path.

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

We show that \(H\) continues up to each point **before** the endpoint. Suppose the first obstruction is at such a point, where \(D\) continues locally at \(b_0\) by the path. On every compact prefix up to there, \(D\) is holomorphic for \(b\) in a fixed small neighborhood of \(b_0\), after shrinking for that compact portion including the alleged obstruction. By the two continuation facts we can restart (5) at \(p=p_0\) on the path arbitrarily close before the obstruction, with the full \(b\)-disk and entire \(r\). The known data in (6) use the history up to \(p_0\) at the respective \(b\), with \(\lambda_0(b)=\sqrt{b-p_0}\). They therefore also have fixed domains even if their norms grow.

Here is the uniform local construction which permits crossing the alleged obstruction. Use
\[
       x=p-p_0,\qquad z=b-B_*(p,r),\qquad y=r-r_0,
       \qquad r_0=g_0/\sqrt{b_0-p_0}.
\]
In this chart denote \(H\) by \(h\). Since \(\partial_b\) at fixed \(p,r\) is \(\partial_z\), and the old \(\partial_p\) at fixed \(b,r\) is \(\partial_x-(\partial_p B_*)\partial_z\), (5) becomes
\[
                 h_{xz}=\mathcal A h+j_0
\]
where \(\mathcal A\) has bounded analytic coefficients, only \(z,y\) derivatives and order at most two. Integrate in \(x,z\) on straight segments from zero, using \(h(0,z,y)\) and \(h(x,0,y)\) minus their common corner. The latter trace is given by (7) after multiplication by \(\lambda\). For each \(F_m\) use (6). Its known part is holomorphic with normal convergence after summation, by the factorial estimate. Its unknown part is the displayed integral of \(F\). For fixed endpoint \(x,y\) on \(z=0\) the integration runs along \(p'=p_0+\theta x,\ 0\le\theta\le1\), keeping \(b,u\) fixed, with \(\mu=\sqrt{b-p'}\). The integrand uses \(F=H/\mu\) at \(r'=u/\mu,\ z'=b-B_*(p',r')\). Derivatives in \(u\) act at fixed \(b,p'\). At the trace \(u=g(b)\) we have
\[
           |z'|+|r'-r_0|\le |y|+C(1-\theta)|x|,
     \qquad |\lambda-\mu|\le C(1-\theta)|x|,\quad |d\mu|\le C|x|\,d\theta .
\]

For precision choose a small fixed \(\rho>0\) and the holomorphic Banach norm
\[
          \|h\|=\sup_{\delta>0}\delta|h|,\qquad
                 \delta=\rho-N|x|-|z|-|y|,
\]
with \(N\) large. Use charts slightly larger than needed for the coefficients, with \(\rho\le1\). For the double integral of \(\mathcal A h\), Cauchy bounds the integrand by \(C\|h\|\delta^{-3}\) at its own arguments. Along the two segments the gain in \(\delta\) is \(N\) times the remaining \(x\)-length plus the remaining \(z\)-length. Thus this operator has norm at most \(C'/N\), by integrating the reciprocal cube.

For the unknown part of (7) put \(\delta_0=\rho-N|x|-|y|\) and \(l=(1-\theta)|x|\). At \(u=g(b)\) the radius margin for the integrand is at least \(D_*=\delta_0+(N-C)l\). Vary \(u\) by at most \(c D_*\) for a sufficiently small uniform \(c>0\). The remaining margin is at least \(D_*/2\), by the bounded derivatives of the coordinate changes. Hence Cauchy bounds \(|\partial_u^j F|/j!\) there at the center by \(C_1^{j+1}\|h\|D_*^{-j-1}\). Summing the estimates for \(j\le m\), with the coefficients from (7), bounds the \(m\)-th unknown trace term by
\[
  \frac{C_2^m\|h\|}{(m-1)!}
       \int_0^{|x|}\frac{l^{m-1}\,dl}{(\delta_0+(N-C)l)^{m+1}}
  \ \le\ \frac{C_2^m\|h\|}{m!(N-C)^m\,\delta_0}.
\]
Since \(\delta\le\delta_0\), the sum is a contraction together with the double integral for large fixed \(N\). All known terms have finite norm by taking the chart closure in their domains. At \(x=0\) the unknown part of the trace is zero and compatibility follows from (7) on the old chart. The affine integral equation has a unique solution, agreeing with the available germ by the same contraction on smaller diamonds where both are bounded. The constants controlling the domain depend on coefficient bounds and the geometry of the charts, not on the size of the known data. Thus the newly obtained neighborhoods extend past the alleged obstruction when \(p_0\) is close enough. The entire dependence in \(r\) and continuation over \(B\) are recovered by the two preceding facts. This proves continuation up to every proper prefix.

### The final singularity

The terminal point is \(p_*=b_0-g_0^2\). By (8) the function \(P(b)=b-g(b)^2\) is locally invertible. Choose \(b_1\in B\) as close to \(b_0\) as necessary so that \(P(b_1)\) is off the **entire** piecewise smooth \(p\)-path. The construction of the local inverse \(B_*\) works along the whole path at \(b_1\) by compactness. The previous argument with \(b_1\) in place of \(b_0\) continues \(H\) through the terminal point, since now \(D\) has no singularity anywhere along the path. By the second continuation fact its continuation covers \(b_0\) there as well. The two determinations agree on all earlier prefixes by agreement at the start.

Consequently the left side of (7) continues holomorphically through \(\lambda=g_0\) at \(b_0\), by (6) and the factorial tail. The nonzero pole term on the right, with at most a logarithmic correction, makes this impossible along the final straight approach. This contradiction excludes (8) wherever \(g\ne0\). The identity theorem gives (4).

For the optional projection statement in the second case, choose the parameter in its hypothesis. Then \(g\ne0\) since \(g^2=b-\mathrm{constant}\) cannot have a simple zero on a holomorphic graph. At this fixed \(b\) substitute (3) directly in the potential. It is an integral over the compact source of terms \(e^{T\rho_q}\) times a holomorphic series in \(1/T\) starting at degree one, with uniform geometric coefficient bounds, by (2); here \(\rho_q\) denotes the actual leading root in (2). If \(g\) is outside their filled image there is a finite piecewise smooth path from a large \(\lambda\) to \(g\) missing zero and this entire compact image. Applying (6) to the individual exponentials as in the proof for \(D\), we get holomorphic continuation of the transformed integral through \(g\), uniformly on the source by compact separation and the same factorial estimates. This again contradicts the pole term. Thus \(g\) belongs to the filled root image; when that image needs no filling, squaring places \(b-g^2\) in the stated projection.

The argument uses the graph hypothesis (3) essentially. In particular a series in fractional powers of \(1/t\) can give \(j>m\) in (7), for which the contraction estimate used here does not follow.

