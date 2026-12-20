# Exact plane-driven rough double walls and the obstruction to localizing their edges

## Statement

The infinite reflecting slab has a nonlinear, nonflat continuation with the incident plane held fixed. At any \(k>0\) and any \(0<\alpha<1\) there are infinitely many disjoint, nonconstant, real analytic graphs
\[
     z=n\pi/k+h_n(x'),\qquad x'\in\mathbb R^2,\quad n=0,1,\ldots ,
\]
with all fixed derivatives \(O(\exp(-c|x'|^\alpha))\) as \(|x'|\to\infty\), for a suitable \(c>0\) for each derivative. For the one coefficient-one plane \(e^{-ikz}\) incident on each graph from above the actual Dirichlet totals agree in the common upper region. Their specular reflected plane is the same and their entire additional propagating far field is zero. They share a nonzero evanescent near field. The two first graphs already give an exact pair. The geometry and the field formula are explicit.

There is an obstruction at exponential lateral localization. Suppose \(b_0,b_1\) define two ordered smooth graphs \(z=b_0(x')\) and \(z=H+b_1(x')\), where \(H>0\), and suppose \(b_0,b_1\) and their derivatives through order four are \(O(e^{-a|x'|})\) for some \(a>0\). The incidence can be oblique, \(p=e^{i\eta\cdot x'-i\kappa z}\), with \(\kappa=\sqrt{k^2-|\eta|^2}>0\); take \(\kappa H\in\pi\mathbb Z\). If the actual total above the lower graph also vanishes on the upper graph, both graphs must be the corresponding flat planes. The physical class used here is the usual outgoing angular spectrum above the roughness, with the correction to the flat incident-plus-reflected solution of finite \(H^1\) energy on bounded-height strips (equivalently after the flattening below), and uniform smooth local bounds up to the lower graph. Polynomially growing bounds on the first two derivatives in such strips suffice. The explicit examples satisfy the finite-strip and stronger uniform bounds. In particular a compactly supported deformation cannot truncate these two exact nonflat reliefs even if both surfaces may change.

These are smooth unbounded reflecting surfaces. The specular plane wave is part of the outgoing half-space radiation model. In the unrestricted compact-obstacle CB problem there is a full free exterior and the scattered wave decays as \(O(1/|x|)\) in every direction.

## Proof

**The nonlinear construction at the exact single plane.** Fix a real nonzero even, nonnegative smooth function \(a(\xi)\) supported in the annulus \(k+\delta<|\xi|<K\), with \(\delta>0\). Put
\[
 V(x',z)=\int_{\mathbb R^2} a(\xi)e^{i\xi\cdot x'}e^{-\sqrt{|\xi|^2-k^2}\,z}\,d\xi,
 \qquad U=e^{-ikz}-e^{ikz}+i\epsilon V .
\]
The compact Fourier support gives an entire free-space Helmholtz function \(V\), real on the real slice. The excess above the reflected plane is purely upward evanescent. For \(z\ge0\) it and all fixed derivatives obey \(C_N e^{-c z}(1+|x'|)^{-N}\) for each \(N\), by integration by parts in \(\xi\) and the positive lower bound on the square root. In particular it is Sommerfeld outgoing with zero excess far field in the upper half-space. The uniform angular-spectrum representation holds on every upper plane.

For \(\epsilon\ne0\) small, each root near \(z=n\pi/k\) of
\[
                              -2\sin(kz)+\epsilon V(x',z)=0                 \tag{1}
\]
is a unique graph there. Indeed, in disjoint intervals of fixed small width about these levels, the unperturbed normal derivative has magnitude uniformly bounded below and both \(V,V_z\) are uniformly bounded, even near the lowest level on a thin negative-\(z\) strip. The endpoint values have opposite signs. The analytic implicit function theorem gives globally defined analytic heights. Their deviations tend to zero at infinity but are nonzero at \(x'=0\), since \(V(0,n\pi/k)>0\). Choose the fixed width below \(\pi/(3k)\) for uniform separation. The graph is the full boundary of its subgraph and (1) enforces true Dirichlet values everywhere.

Given \(0<\alpha<1\), choose the compact Fourier bump Gevrey of order \(s=1/\alpha>1\). Such a nonnegative bump can be made by translating and reflecting products of \(\exp[-(1-t^2)^{-1/(s-1)}]\) on \(|t|<1\), zero elsewhere, with a small rectangular support inside the annulus. Its order follows, for example, by the Cauchy derivative estimate on disks of radius a fixed small multiple of the distance to the endpoint, retaining a fixed fraction of the exponential decay and then maximizing over that distance. Multiplying by \(e^{-\sqrt{|\xi|^2-k^2}z}\) and fixed polynomial derivative factors preserves derivative bounds \(C^{m+1}(m!)^s\) on each bounded \(z\)-interval. Repeated integration by parts \(m\) times in the direction \(x'/|x'|\), optimized at \(m\) of order \(|x'|^{1/s}\), bounds \(V\) and each fixed derivative by \(C e^{-c|x'|^\alpha}\) there. Formula (1), its lower bound on the normal derivative, and implicit differentiation give the stated tail for every \(h_n\).

The construction uses exactly the prescribed plane. No incoming continuum is added. The reflected field referred to the level \(n\pi/k\) is always \(-e^{ikz}\), since \(e^{-2ikn\pi/k}=1\). Uniqueness of the outgoing rough-graph solution in the finite-strip energy class applies to differences of candidate fields, where the incident and specular terms cancel and the boundary and volume loads are zero. This is the homogeneous case of the sound-soft graph uniqueness theorem of [Chandler-Wilde and Monk](https://doi.org/10.1137/040615523). The explicit evanescent correction lies in that class on each graph. Rotation of the whole construction aligns the incidence with any prescribed \(d\).

**The exponential localization test.** Write the flat total as
\[
 U_0(x',z)=e^{i\eta\cdot x'}(e^{-i\kappa z}-e^{i\kappa z}).
\]
Flatten the lower graph by setting \(Z=z+\chi(z)b_0(x')\) for \(z\ge0\), with \(\chi(0)=1\), \(\chi=0\) for \(z>L\), and \(\|\chi'\|_\infty\|b_0\|_\infty<1/2\); increase \(L\) if necessary. Put \(v(x',z)=U(x',Z)-U_0(x',z)\). It has zero trace at \(z=0\). Extend \(v\) oddly to the entire real space. The odd extension has distributional equation
\[
                          (\Delta+k^2)v=f,
\]
where \(f\) is odd in \(z\), supported in \(|z|\le L\), and for some \(a'>0\) is integrable with the weight \(e^{a'|x'|}\). Indeed every chain-rule discrepancy from the Euclidean Helmholtz equation contains \(b_0\) or one of its first two derivatives, multiplied by bounded or polynomially bounded physical derivatives on the relevant strip. Reflection adds no surface mass because the value is zero on the reflecting plane and the reflected normal derivative is continuous. The upper outgoing spectrum and the lower reflected outgoing spectrum hold outside the strip.

The trace \(v(x',H)\) is also exponentially integrable horizontally after decreasing \(a'\). For all sufficiently large \(|x'|\), the lower graph is near zero and the intervening vertical segment near \(H\) is entirely physical. The original field vanishes at \(H+b_1(x')\) and \(U_0(x',H)=0\); the mean-value bound to \(H+\chi(H)b_0(x')\) proves the assertion. Its values over a compact disk are harmless. Consequently both this trace and the horizontal Fourier transform \(\widehat f(\xi,z)\), integrated over the bounded \(z\)-interval as necessary, admit holomorphic horizontal Fourier continuation to a strip around real \(\xi\in\mathbb R^2\).

Let \(\gamma^2=k^2-\xi_1^2-\xi_2^2\), with the positive outgoing root on the propagating disk and the positive imaginary root on the real evanescent region. Horizontal Fourier transform and the outgoing one-dimensional Green function give, almost everywhere away from grazing,
\[
              \widehat v(\xi,H)=
               \frac1{2i\gamma}\int_{-L}^L
                    e^{i\gamma|H-z|}\widehat f(\xi,z)\,dz .                 \tag{2}
\]
Indeed on almost every horizontal Fourier fiber the ODE is \(v_{zz}+\gamma^2v=\widehat f\). The above source convolution has the two required outgoing behaviors, and the homogeneous whole-line ODE has no nonzero such solution for \(\gamma\ne0\). Finite-strip \(H^1\) rules out any Fourier distribution supported solely on the grazing circle. The formula continues holomorphically on the two-sheeted local dispersion surface away from \(\gamma=0\).

Near a regular real grazing point use \(\gamma\) and one tangential coordinate as local complex variables, with the other component of \(\xi\) holomorphic in \(\gamma^2\) and the tangential coordinate. The analytic trace on the left is even in \(\gamma\). Equality on the real propagating open set provides the holomorphic identity and therefore equality of the right sides at \(\pm\gamma\). Subtraction gives
\[
            0=\frac1{i\gamma}\int_{-L}^L
                    \cos(\gamma(H-z))\,\widehat f(\xi,z)\,dz
             =\frac{\sin(\gamma H)}{i\gamma}
                    \int_{-L}^L\sin(\gamma z)\,\widehat f(\xi,z)\,dz .       \tag{3}
\]
We used the oddness of \(f\) to remove the cosine transform in \(z\). As \(H>0\), the sine transform in (3) vanishes on an open set with \(\gamma\ne0\). The function
\[
 E(\xi)=\int_{-L}^L\frac{\sin(\gamma z)}{\gamma}\,\widehat f(\xi,z)\,dz
\]
is single-valued and holomorphic in a connected horizontal strip about the entire real plane, because its first factor is entire in \(\gamma^2\). It vanishes identically there. For \(z_1>L\) equation (2) at \(z_1\) factors as \(e^{i\gamma z_1}/(2i\gamma)\) times \(\int e^{-i\gamma z}\widehat f(\xi,z)\,dz\). The cosine term is again zero by oddness and the sine term is zero by \(E=0\), including throughout the evanescent spectral region. Thus \(v=0\) above \(L\), and \(U=U_0\) in the entire connected physical region by unique continuation. Its real zero levels are precisely \(z\in(\pi/\kappa)\mathbb Z\). Each continuous graph lies on a single such level and its limit at infinity fixes that level. This proves the exclusion even for large local deformations of both graphs under the stated regularity assumptions.

For a compactly supported pair of reliefs there is a shorter check. Outside a large vertical cylinder the excess field vanishes on both planes \(z=0,H\). Oddly reflect the physical upper excess across its flat lower wall there. The resulting solution on the whole cylinder exterior is odd about \(0\); the zero trace at \(H\) and Helmholtz Cauchy uniqueness make it odd about \(H\) as well. It is then periodic with period \(2H\) on each exterior vertical line. For the ordinary spatially decaying excess of locally perturbed planes it must vanish there. Continuation again gives the flat total. The Fourier argument above treats exponential tails for which neither plane has an exactly flat open patch.

**Why the compact transfer fails for this construction.** At normal incidence the exact total above is \(i\) times a real function. Were it the field of a bounded original obstacle on any common physical open patch from which the two analytic branches could be identified throughout an exterior upper cone, the original field would have constant phase there and hence throughout its connected exterior. Its incident plane and \(O(1/r)\) scattered field exclude this by taking points with different incident phases at infinity. The nondecaying reflected plane also directly violates the full-space Sommerfeld condition. A sequence of finite plates growing in lateral extent has no fixed bounded housing. The example consequently provides an exact unbounded pure-plane endpoint and a quantitative localization threshold for its nonflat walls; it does not supply an original CB counterpair.
