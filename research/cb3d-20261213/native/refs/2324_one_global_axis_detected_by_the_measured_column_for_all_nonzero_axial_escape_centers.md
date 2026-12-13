# One measured axis for every nonzero axial escape center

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
Suppose that on this determination, for all sufficiently large complex \(t\) on an \(h\)-fold cover, \(h\ge1\) and all \(b\) in an open subdisk, both signed totals vanish on
\[
               u=G(t^{-1/h},b),\qquad g(b)=G(0,b),                         \tag{3}
\]
where \(G\) is holomorphic through the zero parameter. Suppose
\[
                      g(b)^2=b-P,\qquad g(b)\ne0.                    \tag{4}
\]
The projected center means the axis \(o+\mathbb R d\) with \(o\cdot d=0,\ o_1+i o_2=P\). The coefficient \(g\), not the center coordinate, is required to be nonzero.

There is at most one such axis for the measured column, **over all** open patches of offsets, graph determinations, finite ramification degrees, choices of transverse axes, smooth continuation solids and original realizers. It has the following measured signature. Center the far pattern by \(f(\omega)=e^{ik\omega\cdot o}F_H(\omega;d)\), and take its orthonormal spherical harmonic coefficients \(f_{nm}\) with polar axis \(d\). Then for every \(\delta>0\)
\[
       |f_{nm}|\le C_\delta\,\delta^n
                    \frac{n!}{(n+|m|)!}\qquad(n\ge0,\ |m|\le n).     \tag{M}
\]
In particular every nonpolar real latitude of the centered pattern, complexified in its circle variable, has exponential type zero at both ends of the punctured plane. Here \(H\) can be any realizer of the prescribed attainable column. No separate experiments are used. This theorem does not assume that a general competitor issues any such graph, and does not treat a leading coefficient identically zero.

## Proof

We can translate the origin transversely to \(o\) before starting. Indeed let \(a'=a-\bar P,\ c'=c-P\), \(t'=\sqrt{a'}\sim t,\ u'=tu/t'\), \(b'=c'+(u')^2\). Along (3),
\[
        b'=b-P+O(t^{-2}),\qquad u'=u+O(t^{-2}).
\]
The coordinate change on the covered graph is regular and invertible through its end since \(t'^{-1/h}\sim t^{-1/h}\) by an analytic unit and the limiting offset derivative is one. The translated leading root and the determination in (2) agree after transport, and the incident wave is unchanged. The centered far pattern is then exactly \(f\). Thus take \(P=0\) and \(g^2=b\).

### Transformation of the equation

For either sign \(\epsilon\), put \(T=\epsilon ikt\), write \(\gamma(T^{-1/h},b)=G(t^{-1/h},b)\) by this constant rescaling, and let \(S(T,b,u)\) be the negative of its potential term. For every relatively compact smaller parameter disk and each bounded \(u\)-disk it is holomorphic for all sufficiently large \(|T|\). Formula (2) gives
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

Fix any \(b_0\) in the offset disk and write \(g_0=g(b_0)\). Take any finite piecewise smooth path of \(\lambda\) from a sufficiently large point, with
\[
                          \lambda\notin\{0,g_0,-g_0\}.               \tag{8}
\]
In particular \(2\lambda^2g'(b_0)-g_0=(\lambda^2-b_0)/g_0\ne0\) on the whole path. Use the induced path \(p=b_0-\lambda^2\) and a small \(B\) about \(b_0\) as in the preceding paragraph, with \(\lambda=\sqrt{b-p}\) chosen throughout along the path. Take its initial modulus large enough for the initial data. The transformed trace surface is
\[
             r=\frac{g(b)}{\sqrt{b-p}},\qquad b=B_*(p,r)
\]
locally near the path over \(b_0\). The inverse exists by the nonvanishing just imposed.

We show that \(H\) continues along the whole path, including its endpoint. Suppose the first obstruction is at such a point, where the vector of transformed traces continues locally at \(b_0\) by the path. On every compact prefix up to there, that vector is holomorphic for \(b\) in a fixed small neighborhood of \(b_0\), after shrinking for that compact portion including the alleged obstruction. By the two continuation facts we can restart (5) at \(p=p_0\) on the path arbitrarily close before the obstruction, with the full \(b\)-disk and entire \(r\). The shift calculus then also supplies all \(F^j\) with their primitives up to this restart point, locally uniformly on every compact \(u\)-set. The domains of all these known data can be kept fixed even if their norms grow.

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

On a smaller diamond the inverse shift now continues \(F\): for nearby endpoints keep \(b,u\) fixed along the last portion of (6), with the preceding margin estimate and then a fixed small \(u\)-disk for Cauchy bounds on compact subdiamonds. Earlier paths have entire \(u\) available. Thus the factorial estimates in the shift calculus apply. The equation for \(H\) in (5) is preserved by identity. Its continuation has all \(r\)-values by the first continuation fact, and the full disk \(B\) by the second. Taking \(p_0\) close enough before the putative obstruction crosses it, since \(r=g_0/\sqrt{b_0-p}\) varies continuously and the sizes of the diamonds are uniform. This contradiction proves continuation along the entire path.


### Passing through the projection with the entire part

The argument so far was local in the offset plane. The same exterior datum supplies an entire term, and for this term we can transfer the continuation to the center of the projection test regardless of its position in the solid.

For each sign let
\[
       \mathcal E_\epsilon(Z)=
             \int_{S^2} f_\epsilon(\omega)e^{\epsilon ik Z\cdot\omega}
                         \,d\omega,\quad f_+=f,\quad f_-=\bar f .
\]
The two values of \(S\) at \((T,b,u)\) and \((-T,b,-u)\) sum to a nonzero constant times \(\mathcal E_\epsilon\) in the coordinates (1). Indeed these arguments give the identical target with opposite root by (2); the summed kernels are a constant times \(\sin(kr_q)/r_q\). Use
\(\int_{S^2}e^{\epsilon ik(Z-q)\cdot\omega}\,d\omega=4\pi\sin(kr_q)/(kr_q)\), valid also at zero by the entire series, and the far-field representation of the fixed source. For the negative sign this gives precisely the conjugate pattern with the negative phase. Thus the transform \(F_{\mathcal E}\) of the entire term has the same path continuation just proved: the second summand uses \(-F(-\lambda,b,-u)\), and (8) is invariant under reversal. In particular its \(H_{\mathcal E}=\lambda F_{\mathcal E}\) continues with entire \(r\) at every step.

There is a separate initial chart at large \(\lambda\) for \(\mathcal E_\epsilon\), over **any** given bounded disk of offsets, with all finite \(u\). Indeed the source kernel \(\sin(kr_q)/r_q\) is entire with modulus at most \(C e^{k|r_q|}\); on this disk \(|r_q|\le C_0 |t|+C_R\) when \(|u|\le R\), by the squared formula (2) without any choice of root. Thus \(C_0\) can be independent of \(R\). Its Laurent series has no negative powers of \(T\) since the target (1) is polynomial in \(t\) at fixed \(b,u\). Therefore (5) holds with \(J=0\) over this whole initial chart.

We claim that at \(b=0\) the initial germ \(F_{\mathcal E}(\lambda,0,u)\) extends as a single-valued function to every \(\lambda\ne0\), with entire \(u\). To see this, take any radial segment down to a nonzero radius in the \(\lambda\)-plane at \(b=0\), starting sufficiently far out. Its induced \(p=-\lambda^2\) path is a radial segment missing zero. Choose \(b_0\) in a fixed smaller offset disk of the graph off the ray of this segment. Join \(b_0\) to zero by a path missing the segment, for example the straight segment. The initial \(p_i\) can be taken so large that \(H_{\mathcal E}\) is available over a disk containing this joining path with margin, using the square root \(\sqrt{b-p_i}\) fixed by the original starting value. At \(b=b_0\) lift the \(p\)-path by \(\lambda=\sqrt{b_0-p}\). The lift satisfies (8), since \(p\) is neither zero nor \(b_0\). Thus we have continuation at \(b_0\) along the whole \(p\)-path. Cover the joining path by finitely many successive overlapping offset disks missing the compact \(p\)-path, with their initial data at \(p_i\) in the initial chart just described. Apply the second continuation fact for (5) successively, starting each time at an available point of overlap. The roots used along this transfer agree on the path rectangle by continuous choice from its initial edge. This proves continuation at zero offset along the desired radial segment. One may use a fixed sufficiently large outer radius for all directions by using the same bounded initial offset disk.

These radial continuations glue. For any closed annulus inside the punctured plane up to that outer circle, each radial continuation works on an open angular interval around its ray by compactness of the segment and analytic neighborhoods. Shrink these intervals to obtain sectors over the whole radial range. On each component of any overlap the determinations agree by identity from the outer collar. This proves the claim, locally uniformly in \(u\), and no assumption about the monodromy of \(F\) for the original source is used.

Since the coefficient transform of the entire term is holomorphic off zero, Cauchy integration on any circle \(|\lambda|=\delta'>0\) gives \(|[T^j]\mathcal E_\epsilon|\le C_{R,\delta'}(\delta')^j/j!\) at \(b=0,\ |u|\le R\). Consequently for **both** signs
\[
     |\mathcal E_\epsilon(Z(t,u))|\le C_{R,\eta}e^{\eta |t|},
     \qquad Z(t,u)=\tfrac12(t^2-u^2,i(t^2+u^2),2tu),
     \quad |u|\le R,\quad \eta>0 .                                    \tag{10}
\]

### The measured coefficients and uniqueness of the axis

Let \(P_{nj}(\omega)\) be the coefficient of \(t^j u^{2n-j}\) in \((Z(t,u)\cdot\omega)^n\), for \(0\le j\le 2n\). Each is a homogeneous harmonic polynomial of degree \(n\) in the angular argument, since \(Z^2=0\). Its azimuthal weight is \(j-n\), directly from
\[
 Z(t,u)\cdot\omega=\tfrac12(t^2(\omega_1+i\omega_2)
                      -u^2(\omega_1-i\omega_2)+2tu\omega_3).
\]
Their squared sphere norms are
\[
    \|P_{nj}\|_2^2=\frac{4\pi n!}{2^n(2n+1)!!}\binom{2n}{j}.
\]
Indeed different weights are orthogonal, and integrating \(|Z\cdot\omega|^{2n}\) pairs only \(Z\) with \(\bar Z\) because \(Z^2=0\). The sphere moment of \(2n\) linear factors is \(4\pi/(2n+1)!!\) times the sum over pairings, by polarizing the elementary integral of a single linear form to power \(2n\). Use \(Z\cdot\bar Z=(|t|^2+|u|^2)^2/2\) and compare coefficients. Thus these give the normalized spherical harmonics up to scalar and phase, with reciprocal norms at most \(C^{n+1}\).

In the Taylor series of the field in (10) the coefficient at this bidegree is \((\epsilon ik)^n\int f_\epsilon P_{nj}/n!\). Take \(j=n+|m|\). The two signs give both required absolute harmonic coefficients after division by the norm, since the integrals test opposite weights upon conjugating \(f\). For \(n\ge1\), apply (10) with \(R=1\) on radii \(|t|=j/\eta,\ |u|=1\). This gives
\[
             |f_{nm}|\le C_\eta C^{n+1} n! (e\eta/j)^j
\]
with \(k\) absorbed into \(C\). Using \(n\le j\le 2n\) and choosing \(\eta\) sufficiently small proves (M) for every \(\delta\), absorbing \(n=0\) into the constant.

On any fixed real latitude \(\omega_3=s\), \(-1<s<1\), write \(\omega_1+i\omega_2=\sqrt{1-s^2}\,w\) and \(\omega_1-i\omega_2=\sqrt{1-s^2}/w\). Normalized harmonics of degree \(n\) have real magnitude bounded by \(\sqrt{(2n+1)/(4\pi)}\), since the sum of their squared magnitudes is invariant under rotations and has integral \(2n+1\). By (M), \(n!/(n+|m|)!\le1/|m|!\), and summing the series at fixed \(m\) starting at \(n=|m|\), the Laurent coefficients are bounded by \(C_\sigma \sigma^{|m|}/|m|!\) for every \(\sigma>0\). This proves the claimed type bound
\[
              |f(w)|\le C_\sigma e^{\sigma(|w|+1/|w|)}
\]
on the whole punctured plane. The angular summation is uniformly convergent on the real circle and gives the centered pattern there, hence everywhere by holomorphic continuation.

Choose one such latitude on which the measured amplitude is not identically zero. Otherwise by continuity it would vanish everywhere, impossible by exterior Rellich uniqueness and the nonvanishing incident trace. The type property is unchanged by rotating or reversing the transverse frame. Two different transverse centers would give two nonzero functions of this type whose ratio is \(e^{A w+B/w}\) with \(A\ne0\), by the centering formula. On an arc of fixed positive angular length at radius \(R\) with \(\Re(Aw)\ge |A|R/2\), the first function then has log modulus at most \(-|A|R/2+\sigma R+O_\sigma(1)\), while everywhere it is at most \(\sigma R+O_\sigma(1)\). With small \(\sigma\) its circular mean of log modulus is bounded above by \(-cR\) for large \(R\). This is impossible since that finite mean is convex in \(\log R\) by subharmonicity, hence bounded below there by an affine function of \(\log R\). This proves uniqueness of the axis.

