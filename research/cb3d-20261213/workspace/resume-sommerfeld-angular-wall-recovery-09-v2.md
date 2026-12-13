# Recovering the whole wall from one angular spectrum under an explicit multipole bound

Fix the original frequency \(k>0\), direction \(d\), and unit incident plane \(p(x)=e^{ikd\cdot x}\). Write \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\) for the scattered field. Assume that at least one original sound-soft CB material realizes \(F\). Its position, topology and size can be unknown.

Choose any trial center \(c\in\mathbb R^3\). Project the single measured column in centered coordinates onto its individual spherical harmonic degrees. Explicitly, set
\[
 b_\ell(n)=\frac{2\ell+1}{4\pi}\int_{S^2} e^{ik\theta\cdot c} F(\theta)P_\ell(n\cdot\theta)\,d\theta,
 \qquad B_\ell=\max_{n\in S^2}|b_\ell(n)| .                         \tag{1}
\]
The degree-zero term \(b_0\) is a complex scalar. For \(b_0\ne0\) define the observable radius and dimensionless sum
\[
 R=\min\{(4k)^{-1},\ |b_0|/(24\pi)\},\qquad
 L(c,t)=\frac1{4\pi t}\sum_{\ell=1}^\infty B_\ell
       \sum_{m=1}^\ell \frac{m(\ell+m)!}{m!(\ell-m)!(2kt)^m},\quad t>0 . \tag{2}
\]

**Theorem.** If \(L(c,R)<1\), the single datum \(F\) determines its original wall against all original competitors. In each direction \(n\), its radius about \(c\) is the unique \(r>R\) satisfying
\[
   r=\left|\frac1{4\pi}\sum_{\ell=0}^\infty b_\ell(n)
                     \sum_{m=0}^\ell \frac{i^m(\ell+m)!}{m!(\ell-m)!(2kr)^m}\right| . \tag{3}
\]
The resulting wall is a connected real-analytic radial graph. Every ray from this wall radially outwards has \(|s|<1\), so lies in the unbounded nonzero component of the true total field. The criterion tests the far-field harmonics without using an additional illumination, frequency, candidate boundary, or the conormal of an unknown body. For each prescribed \(k,d\), all centered balls of radius \(a\) with \(ka\le 1/100\) supply exact physical data satisfying the test when the trial center is the ball center.

There is also a less restrictive wall-access conclusion. If a known reference has centered outer radius \(a\) and \(L(c,a)<1\), every farthest point of its wall admits the same outward escape. The reference can be nonconvex and can have arbitrary topology. More generally one may use a lower bound \(t\le a\) certified for every realization and test \(L(c,t)<1\) to exclude all strictly nested pairs in that fiber. The modulus reconstruction (3) uses the additional inner-sphere amplitude proved below at the specific radius (2).

## An observable lower bound on the radius of every realization

Let a realization have centered outer radius \(a\) and suppose \(\kappa=ka\le1/4\). Translate by \(c\), rescale lengths by \(a\), and divide both fields by the incident unit phase at \(c\). The scaled scatterer lies in the closed unit ball. Its centered mean far field is \(e^{-ikd\cdot c}b_0/a\). Truncate the scaled exterior by the sphere \(S_2\) of radius two. Extend its total field \(v\) by zero through the sound-soft material. The outgoing spherical Dirichlet-to-Neumann operator is \(T_\kappa\), and the outer load for the total is \(f=\partial_\nu p_\kappa-T_\kappa p_\kappa\), \(p_\kappa(x)=e^{i\kappa d\cdot x}\).

On harmonic degree \(\ell\), \(T_\kappa\) has eigenvalue \(\kappa h_\ell'(2\kappa)/h_\ell(2\kappa)\), where \(h_\ell=h_\ell^{(1)}\). For \(x>0\),
\[
 x^2|h_\ell(x)|^2=\sum_{m=0}^\ell \frac{(\ell+m)!}{(\ell-m)!}
              \binom{2m}{m}(2x)^{-2m}.
\]
This gives \(\Re T_\kappa\le-1/2\) and \(|h_\ell(x)|\ge(2\ell-1)!!\,x^{-\ell-1}\), with \((-1)!!=1\). Both the finite outgoing expansion and its sum of squares are recorded in [NIST DLMF, §10.49](https://dlmf.nist.gov/10.49).

Put \(E=\int_{B_2}|\nabla v|^2+\frac12\int_{S_2}|v|^2\). Integrating \(\operatorname{div}(x|v|^2)\) on the full ball and applying Young's inequality gives
\[
 \|v\|_{L^2(B_2)}^2\le \tfrac43\|v\|_{L^2(S_2)}^2+
                 \tfrac{16}{9}\|\nabla v\|_{L^2(B_2)}^2\le\tfrac83 E .
\]
The real part of the truncated variational equation applied to \(v\) therefore gives \((5/6)E\le\|f\|_{L^2(S_2)}\|v\|_{L^2(S_2)}\). This bound uses the zero extension on the unit-scale hard material and holds irrespective of its inner geometry.

Expand the plane in spherical Bessel functions about the origin. After removing its factor \((2\ell+1)i^\ell P_\ell(d\cdot n)\), the absolute degree-\(\ell\) coefficient of \(f\) equals \(1/(4\kappa|h_\ell(2\kappa)|)\), by the spherical Wronskian. It is at most \((2\kappa)^\ell/[2(2\ell-1)!!]\). Orthogonality on \(S_2\) gives
\[
 \|f\|_{L^2(S_2)}^2\le 4\pi\sum_{\ell\ge0}(2\ell+1)4^{-\ell}=80\pi/9,
 \qquad \|v\|_{L^2(S_2)}\le(12/5)\|f\|_{L^2(S_2)} .
\]
The mean scattered pressure on \(S_2\) has modulus \(|b_0|/(8\pi a)\) by the degree-zero outgoing radial solution. The mean of the incident wave has modulus at most one. Consequently
\[
          |b_0|/a\le8\pi(1+4\sqrt5/5)<24\pi .                    \tag{4}
\]
If \(ka>1/4\), the first bound in (2) gives \(a>R\). In the other case (4) gives \(a>R\) as well. The argument allows \(c\) to lie anywhere.

## Reconstruction and exposure of the true wall

In the exterior of a ball containing the material, separation on concentric spheres selects exactly the outgoing radial functions. Define \(H(r,n)=r e^{-ikr}s(c+rn)\). The finite half-integer Hankel expansion gives the complex expression on the right of (3) before taking its modulus. In detail the degree-\(\ell\) scattered field is \((k/(4\pi)) i^{\ell+1}h_\ell(kr)b_\ell(n)\). The monopole contribution to \(H\) is constant in both variables. Termwise differentiation of all subsequent radial polynomials yields
\[
          |\partial_r H(r,n)|\le L(c,t)\qquad (r\ge t).             \tag{5}
\]
Whenever \(L(c,t)<\infty\), the series and its first radial derivative converge uniformly for \(r\ge t\). Indeed the terms with \(m\ge1\) in \(H\) have absolute sum at most \(tL(c,t)\), and the \(m=0\) terms are summable by smoothness of the measured column. The partial-wave solutions thus give a Helmholtz solution on \(r>t\) in distributions and hence a real-analytic one. It agrees with the actual far-exterior germ by the separated outgoing expansion. These conclusions do not assume continuation through an unknown wall.

Set \(t=R\) for full recovery. The term \(m=1\) of the weight at degree \(\ell\ge1\) is \(\ell(\ell+1)/(2kR)\ge 1/(kR)\). The \(m=0\) contribution of positive degrees is therefore bounded by \(kR^2 L(c,R)\) in \(H\). It follows that
\[
 |H(R,n)|\ge |b_0|/(4\pi)-R(1+kR)L(c,R)>R                      \tag{6}
\]
for every \(n\), by \(|b_0|/(4\pi)\ge6R\) and \(kR\le1/4\). As a function of \(r\ge R\), \(r-|H(r,n)|\) increases at least as fast as \((1-L(c,R))r\) in the difference-quotient sense. It tends to infinity since \(H\) is bounded. It has exactly one zero \(r=\rho(n)>R\). At that zero \(H\ne0\) and the radial derivative of \(r-|H|\) is strictly positive. The analytic implicit function theorem gives a compact connected real-analytic radial graph \(S\), with bounded radial interior \(D_S\). At every point strictly outside \(\overline {D_S}\), \(|s|<1\) for the continued scattered field.

For any realizing \(A\), its closure is contained in \(\overline {D_S}\). Otherwise follow a radial half-line from a point of \(\bar A\) strictly outside the graph. Its last encounter with \(\bar A\) is a boundary point still outside the graph. Beyond that point, the true wave of \(A\) and the continued outgoing field agree by continuation back from infinity in the true fluid along the ray. At the encounter the Dirichlet trace gives \(|s|=|p|=1\), contradicting \(|s|<1\). Compactness gives a true wall point at maximal centered radius \(a>R\) by (4). Its outgoing ray is in the true fluid, and its boundary trace yields \(|s|=1\). Thus \(S\cap\partial A\ne\varnothing\).

At every such contact the true fluid in a sufficiently small smooth wall coordinate neighborhood is connected, lies at radii greater than \(R\), and meets the outside of \(\overline {D_S}\), where the measured and true fields agree. Interior continuation in this coordinate neighborhood and physical continuity to the wall imply that the entire local wall lies in the regular surface \(|s|=1\), namely \(S\). Their embedded surface germs coincide. The contact set is open and closed in both connected complete walls, so \(\partial A=S\). The bounded material side determines \(A=D_S\). This also locates a nonzero escape ray at every wall point. Hidden components of the common fluid of hypothetical competitors play no role.

For the simpler wall-access statement take a true farthest point \(y=c+an\) with \(a\ge t\). Its open radial ray belongs to the true exterior and is connected to infinity. Starting from \(|H(a,n)|=a\), (5) gives \(|H(r,n)|\le a+L(c,t)(r-a)<r\) for every \(r>a\). A strictly enclosing equal-data wall would have to meet this ray. Continuing back to its outermost such meeting from infinity contradicts its zero Dirichlet trace. This proof does not require (6).

## Evaluation of the sum and physical data that pass it

The quantities in (1) use only real observation directions. The following tail estimate permits finite arithmetic once a majorant of the remaining coefficients of the specified exact datum is available. With \(a_{\ell m}=(\ell+m)!/[2^m m!(\ell-m)!]\) and \(x>0\),
\[
 \sum_{m=1}^{\ell}m\,a_{\ell m}x^{-m}
 \le\ell e^x(2\ell-1)!!\,x^{-\ell}.                               \tag{7}
\]
Indeed the ratio of the \(m=\ell-j\) term to the \(m=\ell\) term, before weighting by \(m\), is at most \(x^j/j!\), using \((\ell-h)/(2\ell-h)\le1/2\) for \(0\le h<j\). If \(B_\ell\le M(kt_0)^\ell/(2\ell-1)!!\) for \(\ell>N\) with \(t_0<t\), the tail of (2) at \(t\) is at most
\[
  \frac{Me^{kt}}{4\pi t}\frac{q^{N+1}((N+1)-Nq)}{(1-q)^2},\qquad q=t_0/t .
\]
An unbounded unmeasured tail cannot be discarded when using finite noisy angular samples.

For a true ball of radius \(a\) centered at \(c\), the exact single-plane coefficients are the spherical Dirichlet coefficients, up to the constant incident phase at \(c\). They give, with \(z=ka\),
\[
 |b_0|=4\pi a\,\frac{|\sin z|}{z},\qquad
 B_\ell=\frac{4\pi}k(2\ell+1)\left|\frac{j_\ell(z)}{h_\ell(z)}\right|
 \le\frac{4\pi a z^{2\ell}}{[(2\ell-1)!!]^2} .                    \tag{8}
\]
Here \(|j_\ell(z)|\le z^\ell/(2\ell+1)!!\) follows by the Poisson integral for \(j_\ell\), and the lower bound for \(h_\ell\) was given above. For \(0<z\le1/100\), (2) gives \(a/7\le R\le a\). Equations (7) and (8), with \((2\ell-1)!!\ge\ell!\), give
\[
 L(c,R)\le\frac aR e^{kR}\sum_{\ell\ge1}
        \frac{\ell (za/R)^\ell}{(2\ell-1)!!}\le49z e^{8z}<1 .
\]
This explicit family passes the test at the original incident plane. Keeping the same \(k,d\) and making \(a\) small suffices. Nothing in (1)–(6) assumes symmetry of the unknown body.

**Nonspherical physical examples.** Fix \(ka\le1/100\) and any real polynomial \(P\) on the unit sphere, the restriction of a polynomial in its three coordinates. The genuine obstacles with radial wall
\[
                 x=c+a[1+\varepsilon P(n)]n,\qquad n\in S^2 ,
\]
all pass (2) for sufficiently small real \(|\varepsilon|\), with the allowable size depending on \(P,k,a\). The incidence can have any orientation. In particular one can choose nonsymmetric deformations with higher spherical harmonic degrees.

Translate to \(c=0\) and absorb its constant incident phase. Denote by \(f_\varepsilon(n)=s_\varepsilon(2a n)\) the physical scattered trace on a fixed sphere outside all these surfaces. For every specified finite \(\sigma>0\), every \(n\in S^2\), and all sufficiently small \(|\varepsilon|\), the latitude average of \(f_\varepsilon-f_0\) at \(\cos\beta\) about \(n\) is an even \(2\pi\)-periodic holomorphic function in \(|\operatorname{Im}\beta|<\sigma+1\), bounded by \(C_\sigma|\varepsilon|\) on \(|\operatorname{Im}\beta|\le\sigma\), uniformly in \(n\). Here the latitude average is the normalized integral over the directions \(\cos\beta\,n+\sin\beta\,e_\phi\) for real \(\beta\).

To prove the bound, rotate each meridian observation back to the point \(2an\). Let \(Q_\beta\) be the rotation sending \(n\) to \(\cos\beta\,n+\sin\beta\,e_\phi\) about their fixed perpendicular axis. For real \(\beta\), covariance gives the rotated incident direction \(Q_\beta^{-1}d\) and radial deformation \(P(Q_\beta\omega)\). Its analytic continuation as a polynomial in the matrix entries is uniformly bounded in any fixed \(C^j(S^2)\) norm on \(|\operatorname{Im}\beta|\le\sigma+1\), for all \(n,\phi\). On the fixed annulus \(a<|x|<3a\) pull the real problem back using
\[
 x\longmapsto x+\varepsilon a\,\chi(|x|)P(Q_\beta\widehat x)\widehat x ,
\]
with a smooth radial cutoff equal to one near \(a\) and zero above \(3a/2\). Use the zero Dirichlet trace at \(a\), the outgoing spherical operator at \(3a\), and the standard incident load there with direction \(Q_\beta^{-1}d\). The transformed coefficients for real \(\beta\) are products of the Jacobian determinant and inverse Jacobian matrices. Their same rational expressions extend holomorphically to complex \(\beta\) and remain \(O_\sigma(|\varepsilon|)\) from the undeformed coefficients in \(L^\infty\). For the total-field variational operator the undeformed inverse is bounded by ordinary outgoing uniqueness and the Fredholm estimate on the fixed annulus. The norm perturbation and Neumann series give bounded holomorphic solutions throughout the strip for sufficiently small \(|\varepsilon|\). The incident load is holomorphic and uniformly bounded there because the exponential plane is entire on the compact outer sphere. It is identical for the \(\varepsilon\) and zero operators at each complex \(\beta\). Subtraction gives an \(O_\sigma(|\varepsilon|)\) difference in \(H^1\). In a fixed neighborhood of radius \(2a\) the coefficients are the constant physical coefficients, so interior estimates give the same bound after evaluation at \(2an\), also preserving holomorphy. The incident fields cancel in the difference there. Averaging over \(\phi\) gives the assertion. Periodicity and evenness follow on the real interval by the full-circle average and persist by the identity theorem. No complex rotation is used as a new physical illumination.

Shifting the contour for the ordinary cosine coefficients to \(\operatorname{Im}\beta=\pm\sigma\), the latitude difference has a polynomial approximant of degree \(\ell-1\) in \(\cos\beta\) with uniform real-interval error at most \(C_\sigma|\varepsilon|e^{-\sigma\ell}\). The polynomials are the partial Chebyshev sums. Orthogonality to \(P_\ell\) and \(|P_\ell|\le1\) on the interval give
\[
 \|\operatorname{proj}_\ell(f_\varepsilon-f_0)\|_\infty
       \le C_\sigma(2\ell+1)|\varepsilon|e^{-\sigma\ell}.
\]
The projection is precisely the real-latitude integral at each \(n\) with weight \((2\ell+1)P_\ell(u)/2\), \(u=\cos\beta\). On the sphere \(2a\) it equals the degree-\(\ell\) centered far-field difference times \((k/(4\pi))i^{\ell+1}h_\ell(2ka)\). The lower Hankel bound then gives
\[
 \|b_{\ell,\varepsilon}-b_{\ell,0}\|_\infty
 \le 8\pi a C_\sigma(2\ell+1)|\varepsilon|e^{-\sigma\ell}
                             (2ka)^\ell/(2\ell-1)!! .
\]
Take \(\sigma>\log16\). By (7) the change in \(L(c,a/8)\) is \(O(|\varepsilon|)\), since the resulting weighted summands are bounded by a constant times \(\ell(2\ell+1)(16e^{-\sigma})^\ell|\varepsilon|\). At the ball, the same calculation as (8) gives \(L(c,a/8)\le64ka\,e^{9ka}<1\). Its observable radius is greater than \(a/7\) for the stated frequency range. Continuity of \(b_0\) keeps the observable \(R_\varepsilon>a/8\), and \(L(c,t)\) decreases with \(t\). This proves the claimed full reconstruction for the deformed physical data.

## A planar angular-spectrum condition at a known support point

For a different test, fix any supporting point \(y\in\partial A\) and unit normal \(n\) with \((x-y)\cdot n\le0\) on the actual material. Choose any \(a>0\) and put \(c=y-an\), \(F_c(\theta)=e^{ik\theta\cdot c}F(\theta)\). Write \(B(u)\) for the average of \(F_c\) over the latitude \(\theta\cdot n=u\). Initially \(-1<u<1\). Its entire extension is obtained by averaging \(F_c(u n+\sqrt{1-u^2}\,e_\phi)\) over the transverse unit circle. In fact the compact actual conormal source produces an entire Fourier transform in three variables, and averaging selects the even powers of the square root. Different entire representatives agree on the connected characteristic quadric by real-sphere holomorphic uniqueness. All required latitude values are fixed by this one real angular column.

Define
\[
 D_p(g)=\frac{i e^{iag}}{4\pi}\big[B(g/k)+4\pi a p(y)e^{-ika}\big],\quad 0\le g\le k,
 \qquad D_e(v)=\frac{e^{-av}}{4\pi}\big[B(iv/k)+4\pi a p(y)e^{-ika}\big],\quad v\ge0 .
\]
Use the two nonnegative numbers
\[
 M_0=\int_0^k |D_p(g)|\,dg+\int_0^\infty |D_e(v)|\,dv,\qquad
 M_1=\int_0^k(k-g)|D_p(g)|\,dg+\int_0^\infty|iv-k|\,|D_e(v)|\,dv .
\]
If \(M_0+aM_1<1\), the open support ray has \(|s|<1\) everywhere. There is a phase-sensitive version that only requires
\[
 \sup_{t>0}\frac{\min(M_0,tM_1)}{\sqrt{[t/(a+t)]^2+
       4a\sin^2(k(1-d\cdot n)t/2)/(a+t)}}<1 .                    \tag{9}
\]
Under (9) the true total wave is nonzero on the whole open ray. If \(M_0<1\), the test is strict automatically beyond any \(T>aM_0/(1-M_0)\), with a uniform margin for \(t\ge T\). If \(M_1<\infty\), the one-sided limit of the ratio as \(t\downarrow0\) is
\[
 \frac{M_1}{\sqrt{a^{-2}+k^2(1-d\cdot n)^2}} .
\]
Indeed, the denominator divided by \(t\) tends to the displayed positive square root. For \(M_0>0\) and finite \(M_1\) the numerator equals \(tM_1\) for all sufficiently small \(t\). If \(M_0=0\), both spectral densities vanish almost everywhere, so \(M_1=0\) and the ratio is identically zero. For \(M_0>0\) and \(M_1=\infty\), (9) fails at the small-\(t\) endpoint.

To see this, compare the actual scattered field with the outgoing monopole centered at \(c\) with strength \(-4\pi a p(y)e^{-ika}\). Its value on the ray is \(s_0(y+tn)=-p(y)e^{ikt}a/(a+t)\). Taking the transverse Fourier transform of the outgoing fundamental solution in the physical half-space gives \(i e^{i\gamma z}/(2\gamma)\), where \(\gamma=\sqrt{k^2-|\xi|^2}\) is positive in the propagating disk and positive imaginary outside. This follows directly from the one-dimensional outgoing Green equation and its derivative jump. For \(t>0\), the true compact wall-source representation and the radial Fourier substitution \(|\xi|\,d|\xi|=-g\,dg\) on the disk and \(|\xi|\,d|\xi|=v\,dv\) outside give exactly
\[
 e^{-ikt}(s-s_0)(y+tn)
   =\int_0^k D_p(g)e^{i(g-k)t}\,dg+\int_0^\infty D_e(v)e^{-(v+ik)t}\,dv .
\]
The monopole is a comparison function and its source need not lie in the actual material. If both moments are finite, dominated convergence and the actual trace at \(y\) give zero for the last display at \(t=0\). The formula and its derivative bound its absolute value by \(\min(M_0,tM_1)\). Dividing by \(t/(a+t)\) gives supremum at most \(M_0+aM_1\). Using the exact value of \(|p+s_0|\) gives (9). Outgoingness fixes both the propagating and evanescent signs here. The plane contributes just its specified atom. Replacing outgoingness with \(s=O(1/r)\) permits an incoming spherical spectrum and invalidates the formula.

The historical C136 §8A retains a two-wall second-order source remainder in arbitrary geometry. C142 uses separated radial and angular modes on ellipsoids and analytic continuation on their rulings. Neither reduction enters (1)–(9), which use concentric spheres and a physical source-free supporting half-space. These sufficient conditions leave general original data open.
