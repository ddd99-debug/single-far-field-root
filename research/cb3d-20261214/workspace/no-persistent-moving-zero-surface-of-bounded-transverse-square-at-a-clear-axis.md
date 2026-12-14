# Moving zero surfaces of bounded transverse square at a clear axis

## Statement

Let \(k>0\), and fix a real unit vector \(d\). Use real orthonormal coordinates with third axis along \(d\), translated transversely so that the axis under consideration is the third axis. The material \(A\) is nonempty, bounded, open and path connected in three dimensions. It has a compact connected smooth embedded one-sided complete boundary and connected full exterior. Its total field for the incident plane \(e^{ikx_3}\) vanishes on that boundary. The scattered field is outgoing with leading term \(e^{ikr}F(\theta)/(4\pi r)\). There is no genus restriction.

Suppose \(q=y_1+i y_2\ne0\) on the closed solid, and there is a continuous square root of \(-q\) there. This permits the axis to be trapped in a bounded component of the complementary projection. Use the two literal complex continuations from the total and its physical conjugate,
\[
 V_\epsilon=e^{\epsilon ik w}-
    \int_{\partial A}\frac{e^{\epsilon ik r_y}}{r_y}\,d\mu_\epsilon(y),
 \qquad \epsilon=\pm 1,\qquad w=Z_3,\quad r_y^2=(Z-y)^2.
\]
Here \(\mu_+\) is the true conormal into the fluid times surface measure divided by \(4\pi\), and \(\mu_-=\overline{\mu_+}\). This is Green's formula for the zero extension, with the conjugate formula for the second sign. Complex squares are bilinear. Write
\[
 a=Z_1-iZ_2=t^2,\qquad c=Z_1+iZ_2,\qquad u=w/t,\qquad b=c+u^2 .
\]
For large complex \(t\) and small \(b,u\) the roots used here are
\[
 r_y=t\sqrt{b-q-2u y_3/t+(|y|^2-(b-u^2)\bar q)/t^2}
\]
with the indicated continuous determination at \(b=0,\,1/t=0\), extended by small perturbations. Either initial sign of the square root works.

There is **no** integer \(h\ge1\) and jointly holomorphic germ \(H(s,u)\) at \((0,0)\) such that on the graph
\[
       t=s^{-h},\qquad w=tu,\qquad
       c=t^{-2}H(s,u),                                               \tag{A}
\]
both totals vanish for all small \(s\ne0\) and all small complex \(u\). Equivalently, the transverse square \(Z_1^2+Z_2^2=ac\) cannot be a bounded jointly holomorphic function on such a punctured product on the finite cover, since boundedness removes the puncture.

The graph need not be invariant under changing the determination of \(t\). In particular one cannot assume that both root determinations of a given sign vanish at the same target. This result is conditional on the specified type of chart and graph. It does not produce this graph from a second physical wall, or handle arbitrary rates of approach to the characteristic plane. The original CB problem remains open.

## Proof

### Small exponential type on the central plane

Assume (A). Fix a sign, omit it from notation, and set \(T=\epsilon ikt\). In \((T,b,u)\) coordinates write
\[
 S=e^{Tu}-V=\sum_{\nu\in\mathbb Z} c_\nu(b,u)T^\nu,\qquad
 \mathcal F(\lambda,b,u)=\sum_{\nu\ge0}\nu!\,c_\nu(b,u)\lambda^{-\nu-1}.
\]
For \(|b|\) sufficiently small, including zero, the coefficients are holomorphic in \(b\) and entire in \(u\), by taking sufficiently large circles for each compact parameter set. The transform converges near infinity and is entire in \(u\) there, since on each compact \(u\)-set the same leading bound on the exponential type works.

Take a small circle \(|b|=\rho>0\). Near each point there choose a branch \(g(b)=\sqrt b\). The equation \(b=u^2+s^{2h}H(s,u)\) has a jointly holomorphic solution \(u=G(s,b)\) with \(G(0,b)=g(b)\), by \(2g\ne0\). Thus \(S=e^{Tu}\) there on this moving graph. We use the single-sign continuation argument supplied in the appendix. Its local graph is just \(G\), its center \(P\) is zero, and its variable \(F\) denotes \(\mathcal F\). It gives continuation from infinity at fixed \(b\) along all finite piecewise smooth paths avoiding \(0,\pm\sqrt b\), with locally holomorphic dependence on \(b\) and with all \(u\) available. Only paths in \(|\lambda|>\sqrt{|b|}\) are needed. The initial series at infinity is single valued there near infinity, so the determination is single valued in that exterior by monodromy. On \(|b|=\rho,\ |\lambda|=2\sqrt\rho,\ |u|\le1\) these values have a uniform bound depending on \(\rho\). Indeed locally the continuation is on neighborhoods of the parameters, agrees for fixed \(b\) by the preceding uniqueness, and finitely many neighborhoods suffice. Branches of \(g\) need not match in this argument.

Cauchy extraction on the \(\lambda\)-circle and the maximum principle for the original \(c_\nu\) as functions of \(b\) give
\[
       \nu! |c_\nu(b,u)|\le M_\rho (2\sqrt\rho)^\nu
          \qquad (|b|\le\rho,\ |u|\le1,\ \nu\ge0).
\]
The negative part is uniformly bounded for large \(|T|\) on these compact parameter sets, by a fixed large circle in \(T\). On \(c=0\) we have \(b=(w/t)^2\). Since \(\rho\) may be as small as desired, including the incident term gives for **each** \(\eta>0\)
\[
 |V(t,w,0)|\le D_\eta e^{\eta|t|}
   \qquad (|t|\ge R_\eta,\ |w|\le d_\eta |t|)                         \tag{B}
\]
for some \(d_\eta>0\), using \(2k\sqrt\rho<\eta\), \(d_\eta\le\sqrt\rho\). From now on the variables of \(V\) are \(t,w,c\).

### Exact coefficient equation at fixed physical height

Define \(f_n(w,c)=[t^n]V(t,w,c)\) and \(g_n(w)=f_n(w,0)\), \(n\in\mathbb Z\). The Laurent coefficients are entire in \(w\) and holomorphic on one small \(c\)-disk by using arbitrarily large circles for compact \(w\)-sets. Put \(Q=\partial_w^2+k^2\). Helmholtz reads
\[
           2t^{-1}\partial_t\partial_c V + Q V =0 .
\]
Consequently \(2(n+2)\partial_c f_{n+2}=-Q f_n\), and for \(N\ge1,\ j\ge0\)
\[
 [c^j]f_{N+2j}(w,c)
       =\frac{(-1)^j Q^j g_N(w)}{4^j j! (N/2+1)_j},                 \tag{C}
\]
where \((x)_j=x(x+1)\cdots(x+j-1)\), \((x)_0=1\).

For \(j\ge1,\ r\ge0\) put \(p_{j,r}(w)=[s^{hr}]H(s,ws^h)^j\). There is \(B\ge1\) independent of \(j,r,w\) such that
\[
                 |p_{j,r}(w)|\le B^{j+r}(1+|w|)^r .                 \tag{D}
\]
In fact the coefficient uses only the Taylor indices \((h(r-l),l)\), \(0\le l\le r\), of \(H(s,u)^j\). Apply Cauchy's bounds on a fixed bidisk and the binomial formula.

Fix any \(w\). Extract \([s^{-hn}]\), \(n\ge1\), in \(V(s^{-h},w,s^{2h}H(s,ws^h))=0\). The Laurent expansion in \(t\), Taylor expansion in \(c\), and expansion of \(H^j\) may be used termwise. On sufficiently small fixed \(s\)-circles at fixed \(w\) the first two converge normally with a margin, and the sum of absolute Taylor terms of \(H(s,ws^h)\) times \(|s|^{2h}\) is inside the \(c\)-disk. This also works on compact \(w\)-sets. Only integer shifts \(r\) enter because every power of \(t\) is integral. Equations (A) and (C) yield
\[
     g_n=-\sum_{j\ge1,\ r\ge0}p_{j,r}
       \frac{(-1)^j Q^j g_{n+r}}{4^j j! ((n+r)/2+1)_j}.              \tag{E}
\]
The crucial point is that every index on the right is at least \(n\). No term from the negative Laurent tail, or free data at the zero multiplier of the differential recurrence, enters.

### Contraction for large indices

Choose \(0<\delta<1/(2B)\). For a positive number \(M\) use
\[
  \|v\|_n=\sup_{w\in\mathbb C}
              (n+|w|)^n e^{-M|w|}|v(w)|,\qquad n\ge1.
\]
We can fix \(M\) so that \(\sup_{n\ge n_0}\delta^{-n}\|g_n\|_n<\infty\) for some \(n_0\). First take \(K\) with \(2/K\le\delta\), then \(\eta>0\) with \(e^{\eta K}\le2\). Choose \(K'\ge\max(K,1/d_\eta)\). For \(Kn\ge R_\eta\) use the circle
\[
                      |t|=Kn+K'|w|
\]
in (B) to calculate the Laurent coefficient, increasing \(K'\) and \(R_\eta\) if necessary so the full exterior annulus used at this height is available. Then \(M\ge\eta K'\) suffices. Using different constants for \(n\) and \(|w|\) avoids any quantitative assumption on \(d_\eta\).

For an entire \(v\) of finite norm, Cauchy's estimate on the circle of radius \(l\) around \(w\), \(l\ge1\) an integer, gives
\[
                \|\partial_w^l v\|_n\le e^{(M+1)l}\|v\|_n .
\]
Indeed the ratio of the two polynomial weights is at most \((1+l/n)^n\), and \(l!/l^l\le1\). Thus \(\|Q^j v\|_n\le D^j\|v\|_n\) with \(D=e^{2(M+1)}+k^2\). Also
\[
      (n+|w|)^n(1+|w|)^r\le(n+r+|w|)^{n+r}.
\]
For \(L\ge n_0\) set \(E_L=\sup_{n\ge L}\delta^{-n}\|g_n\|_n\). Taking norms in (E), with (D) and \(((n+r)/2+1)_j\ge(L/2)^j\), gives the convergent bound
\[
    E_L\le E_L\sum_{r\ge0}(B\delta)^r\sum_{j\ge1}
                       \frac{(BD/(2L))^j}{j!}
       =E_L\frac{\exp(BD/(2L))-1}{1-B\delta}.
\]
Hence for all sufficiently large \(L\) we have \(E_L=0\). The fixed-plane coefficients \(g_n\) vanish identically for all sufficiently large \(n\), for each physical sign separately.

### From the two tails to finite azimuthal spectrum

At fixed \(w,c=0\), taking \(t\) to \(-t\) leaves the target unchanged and reverses all roots. This is an identity for the fixed-plane values regardless of what happens to the moving graph. Thus
\[
 V_\epsilon(t,w,0)+V_\epsilon(-t,w,0)
   =2e^{\epsilon ik w}
       +\int_{S^2}f_\epsilon(\theta)
          e^{ik((\theta_1+i\theta_2)t^2/2+\theta_3 w)}\,d\sigma(\theta)
\]
where \(f_+=ikF/(8\pi^2)\), \(f_-(\theta)=\overline{f_+(-\theta)}\). Indeed the sum of the potential terms uses \(2\epsilon i\sin(kr_y)/r_y\), and spherical averaging of the plane gives \(\sin(kr)/(kr)\). Here \(F(\theta)=-4\pi\int e^{-ik\theta\cdot y}d\mu_+(y)\).

For all sufficiently large integers \(m\) the coefficient at \(t^{2m}\) vanishes. Thus for all real \(w\)
\[
      \int_{S^2} f_\epsilon(\theta)(\theta_1+i\theta_2)^m
                              e^{ik\theta_3 w}\,d\sigma(\theta)=0 .
\]
Writing \(\theta_3=z,\ \theta_1+i\theta_2=\sqrt{1-z^2}e^{i\phi}\), Fourier injectivity in \(w\) and continuity in \(z\) kill azimuthal order \(-m\) of \(f_\epsilon\) on each latitude \(-1<z<1\). The two signs therefore leave only finitely many azimuthal orders of \(F\).

### Consequence of a finite angular spectrum for a genuine material

We give the needed physical argument. Write \(s\) for the genuine outgoing scattered field. Rotation about the axis preserves the Helmholtz equation and outgoing expansions. Outside a large ball take the finite angular decomposition \(s=\sum_{j\in J}s_j\) from that of the far field by rotation and outgoing uniqueness, retaining only nonzero modes. The set \(J\) is nonempty since otherwise the nonvanishing incident plane would have zero wall trace. In the whole connected own exterior take the same components by applying the Lagrange polynomials for the eigenvalues \(ij,\ j\in J\), of the infinitesimal rotation operator to \(s\). The identities for their sum and their infinitesimal rotations continue by real analyticity. Thus on every exterior orbit segment the rotated scattered value is \(A_x(w)=\sum_{j\in J}s_j(x)w^j\), with \(w=e^{i\phi}\) for rotation angle \(\phi\). This remains true by limits at the wall, and the incident plane \(p\) is invariant.

If the rotation field is transverse to the wall somewhere, a small patch sweeps an open set of fluid from which some rotation along such a segment reaches the wall. If just one mode is present this makes \(|s|=1\) on an open set, impossible by real analyticity and decay. Otherwise put \(C_x(w)=\sum_{j\in J}\bar s_j(x)w^{-j}\) and \(l=\max J-\min J>0\). On the swept open set the polynomial \(w^l(A_x C_x-1)\) and the Laurent polynomial \(p(x)+A_x\) have a common nonzero root. Clear the latter's negative powers by a fixed power of \(w\), using a polynomial degree bound attained generically. Their polynomial resultant vanishes throughout the connected exterior by real analyticity. In taking the resultant the first polynomial has generic degree \(2l\) and generic nonzero constant term by the two extreme modes, so this technical restriction presents no problem on an open patch.

Choose a real direction \(\theta\) off the axis with both extreme far modes nonzero. This is possible by real analyticity. On \(x=\theta/v\) for small positive \(v\),
\[
               s_j(x)=v e^{ik/v} b_j(v)
\]
with all \(b_j\) holomorphic near zero and the extreme ones nonzero there by the compact source formula. In the first polynomial the phases cancel, using \(b_j^\sharp(v)=\overline{b_j(\bar v)}\) for the reflected factors. The leading and constant coefficients are \(v^2\) times analytic units. Divide the other polynomial by \(e^{ik/v}\), so its Laurent expression before clearing is
\[
                  e^{ik(\theta_3-1)/v}+v\sum b_j(v)w^j .
\]
The resultant identity extends to the punctured \(v\)-disk. Every root of the first polynomial is nonzero there and both the root and its reciprocal are \(O(|v|^{-2})\) by the polynomial root bound. Along a ray where the displayed exponential grows exponentially in \(1/|v|\), the second polynomial has no such root. This contradicts the zero resultant since the first polynomial retains its full degree.

The rotation field is therefore everywhere tangent. Its complete flow preserves the compact wall and the material side, and uniqueness of the exterior solution makes the true conormal rotation invariant.

This is impossible here. A full rotation orbit of any point of the material is a loop in the solid on which \(-q\) winds once around zero, contrary to its continuous square root. This proves the assertion.

### Supplement on the continuation used for (B)

We supply the local continuation proof in full below. Its symbols and equation numbers are local. Its graph hypothesis, referred to there as (2), means \(u=G(t^{-1/h},b)\) jointly holomorphic at zero parameter with \(g(b)=G(0,b)\ne0,\ g^2=b-P\) and \(S=e^{Tu}\) on it. Its \(S\) is the positive source integral above, i.e. minus the scattered term in the total. The independent variables here are \(T,b,u\), with \(c=b-u^2,\ w=tu\). Only one sign and one small offset disk at a time are used. The general parameter \(P\) below specializes to zero.

## Appendix. Continuation of the fixed-height transform from a graph

This part reproduces the needed local argument from the earlier work on one measured axis (R2324), with the projected center left at \(P\). Numbering and symbols in the appendix are local. Its \(F\) is \(\mathcal F\) above, not the measured pattern. Its \(p=b-\lambda^2\) is an offset, and the incident function on the graph is exactly \(\exp(T\gamma)\) in its rescaled variable. The determination used in this appendix has \(r_y^2/t^2=b-q-2u y_3/t+(|y|^2-(b-u^2)\bar q)/t^2\), in agreement with the main proof. The formula for \(G\) in the graph notation of the earlier proof means the original graph function in (2), unrelated to \(G_y\). The appendix is entirely about one sign.

Throughout this appendix work on one selected graph holomorphic jointly in the cover parameter and offset on a product neighborhood through zero, as proved in the main text. We denote this choice by \(G\) before rescaling.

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
In particular \(2\lambda^2g'(b_0)-g_0=(\lambda^2-b_0+P)/g_0\ne0\) on the whole path. Use the induced path \(p=b_0-\lambda^2\) and a small \(B\) about \(b_0\) as in the preceding paragraph, with \(\lambda=\sqrt{b-p}\) chosen throughout along the path. Take its initial modulus large enough for the initial data. The transformed trace surface is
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
