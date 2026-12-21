# Exclusion of a smooth rotational buried collar, including a flat error in the confocal parabola

## FB1. Result and the two uses of the physical field

Use the setup and notation of CP1–CP5. Assume only that the **buried** arm of \(A\) is rotational on a whole collar of the circle. There is no corresponding assumption on the exposed arm, on any distant wall, or on the angular variation of the actual field. Then the two full physical far fields cannot agree.

Here are the inputs. Under a match CP2 supplies the glued symmetric physical total, its uniform one-sided Taylor estimates, and the nontriviality in every cosine order, for both phases in the strong form proved there. CP3–CP5 give the flatness of the actual two-sided wall in the coordinates of (CP1). The local proof below makes this flat error vanish identically on a buried collar. The last paragraph of CP5, with DA and L1, then rules out the match. In particular the use of the plane and the two radiation conditions in CP2 is essential in the argument. One cannot substitute an arbitrary nonzero local solution with an isolated angular dependence.

We give the details because three distinctions matter here. The exact exposed arm gives two common zeros of the complexified physical phases. Its angular dependence is retained. The buried arm supplies a *scalar* radial displacement common to all angles. Finally the multiplier that transfers a buried trace to real exposed radii is exponentially small at large Mellin frequencies. We use the two limiting **complex** radii of the exposed identity to avoid any division by this small multiplier.

Use \(Y=\sqrt{\rho/b}\,U\) for the weighted glued total and take its real components, allowing a constant real invertible change of those components. All complexifications of real components are holomorphic continuations. Put
\[
 \xi=s+it,\quad \eta=s-it,\quad L=V_0,\quad T=V_1=4b^2-2L,
 \qquad V(s)=b^2(1+s)^2+\frac{1/4+\partial_\theta^2}{(1+s)^2}.
\]
Here \(V_k=[s^k]V(s)\). Equation (CP5) gives
\[
 Y_{\xi\eta}=-K Y,\qquad
 K(\xi,\eta)=\tfrac14\big[V((\xi+\eta)/2)+V((\xi-\eta)/(2i))\big].
 \tag{FB1}
\]
The same letter \(Y\) denotes the field in characteristic coordinates. The reflection is \((\xi,\eta)\mapsto(i\eta,-i\xi)\). Write \(\pi(s)=Y_t(s,0)\) in real meridian notation for the **formal** pressure on the axis \(t=0\), with coefficients depending on \(\theta\). The formal trace there is zero. This follows at every order from the actual smooth wall and CP5, and includes the corresponding formal complex directions.

Parametrize the negative arm by the modulus \(r=|\xi|\). Its two characteristic coordinates are
\[
                \xi=-r e^{-i\delta(r)},\quad \eta=-r e^{i\delta(r)},
                 \qquad h(r)=r\delta(r).
\]
The change of parameter is smooth and nonsingular at zero. Both \(\delta\) and \(h\) are real, flat and independent of \(\theta\). Locally the open rotational sector of the glued field is
\[
             D=\{0<r<r_*,\ -\pi/2+\delta(r)<\arg\xi<\pi-\delta(r)\}.
\]
In particular \(D=i\overline D\), with the bar here denoting conjugation of a set. We suppose for contradiction that \(h\) is nonzero arbitrarily close to zero.

## FB2. Characteristic data up to the varying rims

The following estimates are all local. We may decrease \(r_*\) finitely many times. We use Fourier order \(n\in\mathbb Z\) in \(\theta\). Bounds called exponential below mean \(C e^{-c|n|}\) for some \(c>0\). A fixed number of derivatives or any specified finite Taylor order is allowed, with changed constants.

First the field and its fixed meridian derivatives have exponential bounds on the closed small sector. For the field in the energy norm this follows by differentiating along \(\theta\), which commutes with the physical operator and preserves the zero trace. More explicitly the local gradient estimate by testing with a squared radial cutoff times the solution bounds the gradient norm on the inner tube by \(C(1+d^{-1})\) times the value norm on the larger tube for cutoff gap \(d\). The metric is uniformly comparable to the product metric since \(\rho\) is bounded away from zero. Apply this estimate to successive angular derivatives, with \(m\) equal gaps across a fixed annulus of radii, using that the next angular derivative is controlled by the gradient. This gives \(C(C_0m)^m\) for the value norm of the derivative of order \(m\). Choosing \(m\) a sufficiently small multiple of \(|n|\) gives the assertion in \(L^2\). All fixed derivatives of the individual modes are bounded without the exponential by the smooth physical bounds in CP2. To pass to a fixed pointwise derivative of order \(k\), use sectors with a uniform interior cone at every point on a smaller tube, including at the vertex. Such cones exist by the two smooth transverse sides, for instance by moving in the outward radial direction of the physical circle. On a cone of size \(d\), Taylor's inequality through degree \(2k+3\) and norm equivalence for these polynomials bound the derivative by \(C_k(d^{-k-1}\|Y_n\|_2+d^{k+4})\). Choosing \(d\) exponentially small gives the result. Taylor remainders to every fixed order have the same bounds times their indicated powers of \(r\), by integration on paths from zero consisting of a ray in the sector and an arc of length \(O(r)\). The jets at zero are the common jets of CP2.

We record the characteristic construction for this domain. For each order construct the scalar kernel \(R(\xi,\eta;\alpha,\beta)\) solving (FB1) in its first pair, equal to one on \(\xi=\alpha\) and \(\eta=\beta\). Double integration and iteration on a full small bidisk give bounds \(e^{C(1+|n|)r_*}\) by the series with terms \((C(1+|n|)r_*)^{2j}/(j!)^2\). Derivatives of fixed orders allow the same type of bound on a smaller disk. For \(\alpha\in D,\ \beta\in\overline D\), put \(P=(\bar\beta,\beta), Q=(\alpha,\bar\alpha)\) and use
\[
 \frac{Y_n(P)+Y_n(Q)}2+
 \frac12\int_P^Q
     (R Y_{n,\xi}-Y_n R_\xi)d\xi-(R Y_{n,\eta}-Y_n R_\eta)d\eta .
 \tag{FB2}
\]
The integral is on the real meridian slice. Its form is closed by (FB1). The sector is simply connected. The two antiholomorphic endpoint derivatives cancel by the prescribed values of \(R\) and its tangential derivatives there. Thus this gives the holomorphic extension, agreeing on the real slice and satisfying (FB1) by the identity theorem. One may use arcs to a fixed interior ray and the segment on that ray, also allowing limiting endpoints zero. In particular the extension with second argument zero, denoted by \(f_n(\xi)\), is smooth to the sides away from zero. Its fixed derivatives are bounded exponentially by the preceding estimates and (FB2), differentiating the endpoint and kernel. These derivatives have common limits at zero from those formulas, since the paths have length \(O(r)\) for this restriction. Integration along the same paths gives the differentiated power expansions. Their coefficients are the restrictions of the complexified jets. Indeed the double integral equation with data \(f_n(\xi),f_n(i\eta)\) recovers the extension by iteration, using symmetry for the second trace and zero constant term. The two-variable series through any finite order follows by substitution along the paths, with the double-iteration bound above. Restriction to the real slice identifies the coefficients uniquely. The same reasoning gives the joint expansions up to both rims. All these arguments keep an exponential bound by reducing the radius. They therefore apply to the full sum, even on some complex angular strip.

## FB3. Straight radii and the endpoint identities

To use the straight sector \(-\pi/2\le\arg\xi\le\pi\), extend \(f_n\) where necessary by its order-three Taylor polynomial in the polar angle from the actual rim at the same radius. We use the extension only in the missing portion. Denote the extended function also by \(f_n\). It is \(C^1\) away from the vertex, retains all the power estimates there through fixed first derivatives, and
\[
          |\partial_{\bar\xi} f_n|\le C_M e^{-c|n|}r^M |h(r)|
                        \qquad(M\ge0).
 \tag{FB3}
\]
Indeed the angular distance is at most \(|\delta(r)|\), the Cauchy–Riemann residual vanishes through at least first order there from the inside, and any fixed powers of \(r^{-1}\) are absorbed by a spare flat factor. Derivatives of \(\delta\) are bounded. These arguments work also when \(\delta\) changes sign.

On straight radii define \(Y^*(\xi,\eta)\) using the two characteristic data and double integration along straight radial segments, whether or not these segments lie in the true sector. Define
\[
                       W_\omega(r)=Y^*(\omega r,\omega r)
                  \quad(\omega=1,i,-i,-1).
\]
For \(\omega=-1\), use \(f(-r)\) with mark \(\pi\) and \(f(-ir)\) with mark \(-\pi/2\). This construction does not assume a holomorphic extension through either negative rim.

Here is a useful error convention. At each desired order \(M\) we may incur terms bounded by
\[
           C_M\left[r^M |h(r)|+\int_0^r x^M |h(x)|\,dx\right].
 \tag{FB4}
\]
Any fixed negative power of \(r\) in front is absorbed by increasing \(M\). For the negative identity the bounds hold with an exponential factor in the Fourier coefficients. To see the accuracy of the radial construction at points in both the true and the straight sectors, use the usual iteration of (FB1) with two characteristic data. The contribution of the first datum is \(f_n(\xi)\) plus a single integral against a holomorphic kernel along the path to \(\xi\). It follows by collecting the innermost first variable in the iterated integrals. Equivalently a point at \(x\) in that variable is followed by \(j-1\) ordered integrations from \(x\) to \(\xi\) and \(j\) in the second variable. The resulting kernel is holomorphic on the full small disk in \(x\) with bound \(C(1+|n|)^2 e^{C(1+|n|)r_*}\), by the two factorials. The second datum has the identical construction. For true endpoints, deform the paths by Green's formula to the straight radii. One can use the arcs to a fixed interior ray and that ray, enclosing only points of radius at most \(r\). The nonholomorphic error is (FB4) by (FB3). A tiny circle at zero has vanishing contribution. This also proves directly that the radial construction has the formal joint expansion through fixed first derivatives on its whole angular range by integration of the data and their expansions. In particular the derivative with respect to the angle of \(Y^*(\zeta,\zeta)\) is flat uniformly, since every formal diagonal trace is zero. We only require the radial construction at arguments in the straight sector.

We obtain, in the sense of expansion through any finite order,
\[
                W_{-1}(r)=-\pi(-r) h(r)+\text{error (FB4)}.
 \tag{FB5}
\]
Indeed at the true negative pair the field is zero. If \(\delta(r)\ge0\), this pair is in the straight sectors. Rotate both coordinates to \((-r,-r)\) at fixed radius and integrate the angular derivatives of the radial construction. The first variation of \((s,t)\) at \((-r,0)\) toward the true pair is \((0,h)\), with higher terms bounded by \(C r\delta^2\). Substitution of the jets and flat remainders gives (FB5), taking enough terms of \(\pi\) for the order claimed. If \(\delta(r)<0\), the straight pair is in the true sectors. In that case integrate the **true** field on the real arc from the negative wall to that pair and apply the radial construction estimate only at the straight pair. Thus a ray to a point beyond the straight rim is never required.

There is also a necessary collinearity test. Choose an open angular subarc where the first nonzero coefficient of one component's formal pressure is nonzero. Work on a smaller compact subarc of its interior. At either endpoint \(\omega=\pm i\), the two components of \(W_\omega\) are proportional to the two entries of a vector with expansion \(\pi(\omega r)\), up to errors (FB4). More precisely, after taking a polynomial truncation \(p_*\) of \(\pi\) sufficiently far,
\[
       |\det(p_*(\omega r),W_\omega(r))|
          \le C_M r^M |W_\omega(r)|+\text{error (FB4)}.           \tag{FB6}
\]
For \(\omega=i\) hold \(\eta\) fixed and solve the first chosen component for the zero \(\xi\) near \(\eta\), starting at the positive ray and continuing toward the upper endpoint \(\eta=i r e^{-i\max(0,\delta(r))}\). Here \(i\eta\) remains in the closed sector. The other coordinate \(\xi\) stays strictly inside its sector with a fixed angular margin. The leading term is a multiple of \(\Im(s+it)^j\) on the real slice for some \(j=2\bmod4\), by harmonicity, symmetry and the two formal zero traces. In the two complex variables this means a multiple of \((\xi^j-\eta^j)/(2i)\). Divide by \(\eta^j\) and use the variable \(\xi/\eta\). The root near one is uniformly simple by the expansions. It differs from one by a flat error, since the formal diagonal trace is zero. The other component vanishes on this graph by the holomorphic identity theorem for each fixed real angle. Indeed the graph starts on the actual exposed zero wall near the positive ray, where \(\eta=s-iH(s,\theta)\) and \(\xi=s+iH(s,\theta)\) for the true flat wall \(H\). Thus the assertion holds on the connected domain from that small arc to the endpoint and by limits at the endpoint. Integrating \(Y_\xi\) in the interior coordinate from the zero to \(\xi=\eta\) gives a proportionality vector whose expansion after multiplication by \(2i\) is \(\pi(\eta)\), since the formal tangential trace derivative vanishes. At the lower end hold \(\xi\) fixed and solve for \(\eta\), now using \(-2iY_\eta\). This proves the proportionality on the limiting radii in both sectors. The straight diagonal values differ by (FB4) by the path estimate and flatness of the diagonal angular derivative of the construction. The small angular change in the polynomial pressure costs (FB4) when multiplied by the flat diagonal value. This proves (FB6). In particular **no** rotationality of the positive zero graph has been used.

## FB4. A finite change of characteristic data

We work first in a single Fourier order. For \(|\omega|=1\), let \(\mathcal A_\omega,\mathcal B_\omega\) send one datum on a radial segment to the diagonal \((\omega r,\omega r)\), the first and second datum respectively. They include the identity. They are defined by double integration in (FB1) for arbitrary continuous data zero at zero. Thus for the diagonal construction
\[
             W_\omega=\mathcal A_\omega f_\omega+
                        \mathcal B_\omega f_{i\omega},\qquad
                        f_\omega(r)=f(\omega r),
\]
with the prescribed marks. The operators themselves use \(\omega\) only through \(\omega r\) and have no marks. Coefficients homogeneous of degree \(l\) in the radius carry the factor \(\omega^l\).

We detail a bound used when summing in angle. These operators, \(\mathcal B_\omega^{-1}\), and any fixed finite products and sums have the form of a constant multiple of the identity plus an integral on \([0,r]\) with bounded kernel of size at most \(C(1+|n|)^C e^{C(1+|n|)r_*}\). For the inverse, prescribe first datum \(f\) and diagonal value \(F\), suppressing rotations of the coefficients in the notation. Reconstruct in \(0\le y\le x\) by
\[
 Y(x,y)=F(y)+f(x)-f(y)-\int_y^x\int_0^y K(u,v)Y(u,v)\,dv\,du .
\]
In \(0\le x\le y\) use
\[
 Y(x,y)=F(y)-f(y)+f(x)
    +\int_x^y\int_0^u K(u,v)Y(u,v)\,dv\,du
    +\int_x^y\int_u^y K(u,v)Y(u,v)\,dv\,du .
\]
These formulas follow by subtraction in the two-axis equation. The first solves the upper-in-\(x\) triangle, the first integral in the second formula then being known. In the remaining iterations the \(x\) limits increase and the \(y\) limits decrease. In the first triangle both upper bounds decrease. The \(j\) integrations in either coordinate are thus ordered. With \(C(1+|n|)^2\) per pair, one obtains the double factorial estimate, and if one input evaluation variable is kept as integration variable the factorials become \((j-1)!,j!\). This proves the kernel bound, including when the already solved triangle is inserted. The value at \(x=0\) gives the second datum. To check invertibility directly the map with first datum zero is identity plus a continuous Volterra kernel, hence invertible for each \(n\) by the ordinary iterated-simplex estimate. The formulas therefore compute its inverse with the stated improved bound. Finite products preserve this type of bound.

After putting \(x=r\sigma\), \(0\le\sigma\le1\), the integral parts have densities analytic in \(\omega r\) near zero with the same bound up to fixed constants. This follows from those same iterations in scaled coordinates and holomorphy of \(K\). For any fixed truncation order the coefficients are polynomials in \(n^2\) with bounded piecewise polynomial densities in \(\sigma\). Indeed only finitely many iterations enter and all integrations are of polynomials over ordered intervals after scaling. Remainders after degree \(m\) have the kernel bound in this scaled representation times \(C_m r^{m+1}\) by using a slightly larger disk. All integral terms start at degree two. On an input power \(r^z\) with \(\Re z\) large, the coefficient of \(r^{z+l}\), \(l\ge2\), is consequently \(O_l(1/|z|)\) times a polynomial bound in \(n\), by one integration in \(\sigma\). The homogeneous coefficients here may in fact be integrated on the entire interval, with rational dependence on \(z\) and Laurent expansions at infinity. One way to see this even for the inverse is to use just the direct two-axis integrations and invert its series through the desired finite order. Integrating monomials from zero gives denominators \(z+\text{positive integer}\) in the active variable. Finite triangular inversion preserves this property.

Set \(\mathcal T_\omega=\mathcal B_\omega^{-1}\mathcal A_\omega\). The special property needed here is
\[
 \mathcal T_{-i\omega}\mathcal T_{-\omega}
                 \mathcal T_{i\omega}\mathcal T_\omega=1.          \tag{FB7}
\]
We prove it from separation. For this Fourier mode put \(D_s=\partial_s^2+V(s)\), and solve \((D_s-\lambda)u_\lambda=0,\ u_\lambda(0)=0,\ u_\lambda'(0)=1\). The symmetric solutions
\[
            u_\lambda(s)u_{-\lambda}(t)+u_{-\lambda}(s)u_\lambda(t)
\]
vanish on both axes. Their coefficients of \(\lambda^{2m}\), \(m\ge0\), have leading degree \(j=4m+2\) and are nonzero. Indeed the coefficient of \(\lambda^l\) in \(u_\lambda\) starts with \(s^{2l+1}/(2l+1)!\) by the ODE, giving a nonzero \(s^{4m+1}t\) term. The leading polynomial is harmonic and its restriction at \(\eta=0\) is a nonzero multiple of \(\xi^j\). For the characteristic data of each such solution the diagonal identity is \(f_{i\omega}=-\mathcal T_\omega f_\omega\) on all four rays by analyticity. Thus the difference of the two sides of (FB7) annihilates these data. Its constant part is zero. Induct in homogeneous degree \(l\) of its scaled kernel. Once all earlier degrees vanish, the coefficient at \(r^{j+l}\) gives zero integral of the degree-\(l\) density against \(\sigma^{4m+2}\) for every \(m\). This implies the density is zero almost everywhere, since polynomials in \(\sigma^4\) are dense in continuous functions on \([0,1]\), and multiplication by \(\sigma^2\) loses no mass except possibly at zero where there is no atom. Convergence of the kernel expansion proves (FB7). This use of separated solutions is an operator calculation. No separated form is required of the physical field.

For \(a=1,i,-1,-i\), let
\[
 \mathcal L_{a,\omega}=\tfrac14\sum_{j=0}^3 a^j
     \mathcal T_{i^{j-1}\omega}\cdots\mathcal T_\omega ,
\]
with the length-zero word equal to one. Then \(\mathcal L_{a,i\omega}\mathcal T_\omega=a^{-1}\mathcal L_{a,\omega}\) by (FB7). Define functions of the marked argument in the sector by
\[
 F_a(\omega r)=(\mathcal L_{a,\omega} f_\omega)(r),\qquad
 d_a(\zeta)=F_a(\zeta)+a F_a(i\zeta),
                   \quad -\pi/2\le\arg\zeta\le\pi/2 .
\]
They obey
\[
 \begin{split}
 d_a(\omega r)&=a\mathcal L_{a,i\omega}\mathcal B_\omega^{-1}W_\omega(r),
 \\
 d_a(-r)&=a^{-1}d_a(ir)+a d_a(-ir)-a^2 d_a(r),\\
 W_\omega&=\mathcal B_\omega\sum_a a^{-1}d_a(\omega\,\cdot).
 \end{split}                                                     \tag{FB8}
\]
The first formula also defines the negative value via \(F_a(-r)+a F_a(-ir)\), with the lower mark for the second term. The middle equation is cancellation of the two intermediate arguments. For the last one use \(\sum_a\mathcal L_{a,i\omega}=1\).

All \(d_a\) in the closed right half-sector are flat, by the first identity and vanishing formal trace. Their \(\bar\partial\) errors satisfy (FB4) with exponential bounds by (FB3), analyticity of the scaled kernels and differentiation at \(\sigma\zeta\). We have used only finitely many operations with the exponential kernel bound and may take the common initial radius small enough. The four choices of \(a\) allow the last identity of (FB8) without an angular estimate on the inverse of an averaged operator.

## FB5. Weighted transfer of the full endpoint test

We give a precise rule for finite expansions, including the estimates used later. Use \(t_0=\log r\) as the Mellin coordinate, keeping \(t\) for the second meridian coordinate. Cut off \(h\) by a real smooth cutoff equal to one close to zero and supported on a small radius interval, still writing \(h\) for the result. Write
\[
 H_N(\lambda)=\widehat{e^{-N t_0} h(e^{t_0})}(\lambda),\qquad
 F_N=\|H_N\|_{L^2_\lambda},\qquad z=N+i\lambda ,
\]
with the unitary Fourier transform using \(e^{-i\lambda t_0}\). Here the real number \(N\) runs through large integers plus \(1/8\), also allowing fixed integer shifts. This is independent of the earlier subscript \(a\) on \(F_a(\zeta)\), which will no longer be needed. The assumption on \(h\) implies that \(F_N\) grows faster than every fixed exponential in \(N\), and
\[
                   F_{N-1}=o(F_N).
 \tag{FB9}
\]
Indeed the weighted mass concentrates in every neighborhood of zero by comparing fixed intervals of nonzero mass with any larger radii.

We use the same cutoffs for the flat functions of (FB8), in estimates and identities up to terms \(O(C_0^N)\) in the weighted value norm. Cutoff changes supported away from zero have precisely this bound. For a Volterra term \(r^l\int_0^1 k(\sigma)u(\sigma r)\,d\sigma\) with bounded density the norm at weight \(N\) is bounded by \(C\|u\|_{N-l}\int_0^1\sigma^{N-l}\,d\sigma\) by scaling, writing \(\|u\|_N\) for the weighted norm. This also applies to bounded kernel remainders after factoring out \(r^l\). For homogeneous terms the Mellin product rule is exact for the uncut integral on the full half-line. Reinstating a cutoff away from zero changes the norm only by \(O(C_0^N)\), since the output there grows at most polynomially at infinity and \(N\) is large. These statements apply to (FB4) with any prescribed weight shift. Exponential bounds in \(n\) will be kept at the level of the individual modes and then summed.

For a fixed \(a\), put \(u(\varphi,t_0)=d_a(e^{t_0+i\varphi})\) with cutoff. The difference \(\partial_\varphi u-i\partial_{t_0}u\) has norm at weight \(N\), uniformly in \(\varphi\), at most
\[
           C_M e^{-c|n|}(F_{N-M}+C_0^N)
\]
for any fixed \(M\), by (FB4). Fourier transformation with this weight gives the equation \((\partial_\varphi-iz)\widehat u_N=\text{error}\). For \(\lambda\ge0\) integrate from \(-\pi/2\), for \(\lambda<0\) from \(\pi/2\), so the propagating exponentials have modulus at most one. Solve the middle relation in (FB8) for the starting value. Its scalar denominator after the corresponding exponential normalization is bounded away from zero. In fact before normalization it is
\[
        a^{-1} e^{i\pi z/2}+a e^{-i\pi z/2}-a^2 .
\]
Writing \(a=i^k\) gives \(2\cos(\pi(z-k)/2)-(-1)^k\), nonzero on the chosen lines and of modulus comparable to \(e^{\pi|\lambda|/2}\). The integrated errors have the same \(L^2\) bound as above by the finite length of the interval. Thus, to these errors, each endpoint transform is obtained from that of \(d_a(-r)\) by the multiplier
\[
              \frac{e^{\epsilon i\pi z/2}}
                   {a^{-1}e^{i\pi z/2}+a e^{-i\pi z/2}-a^2},
                    \qquad\omega=\epsilon i,\quad\epsilon=\pm1 .
 \tag{FB10}
\]
This uses only the controlled \(\bar\partial\) error. No contour for \(h\) has been moved.

In particular, if component \(i\) has first nonzero pressure degree \(\ell_i=j_i-1\), then
\[
         \|(W_\omega)_{i,n}\|_N\le
          C e^{-c|n|}(F_{N-\ell_i}+C_0^N),\qquad\omega=\pm i .
 \tag{FB11}
\]
Apply (FB5), (FB8), (FB10), then the last identity of (FB8), using the kernel bounds. These arguments use \(a\) as an index and \(i\) in \(\ell_i\) as a component label. When it occurs as a factor in a rotation, \(i\) always denotes the imaginary unit.

Hereafter we need only \(a=1\) and the finite expansion of
\[
           S_\omega=\mathcal L_{1,i\omega}\mathcal B_\omega^{-1},
                 \qquad S_\omega=1+O(r^2).
\]
Specifically \(S_\omega W_\omega=d_1(\omega r)\). We may invert the homogeneous expansion of \(S_\omega\) **formally through any fixed degree** for this identity. The error after degree \(m\) in the resulting formula for component \(i\) has weighted norm at most \(C_m(F_{N-\ell_i-m-1}+C_0^N)\). Indeed multiply by the finite triangular inverse. Its composition with \(S_\omega\) differs from the identity by a remainder starting at degree \(m+1\), with the kernel estimate in FB4 and at most a polynomial factor in \(n\) from the finite inverse. Use (FB11), reducing the exponential constant if needed. This reasoning does not take an inverse on a space of functions analytic in angle.

We spell out how to read the coefficient calculations below. Write \(\pi_i(r)=r^{\ell_i}\sum P_{i,l}r^l\), with \(\ell_i=1\bmod4\). For the moment let \(z\) be a formal exponent and apply the following rule to one input \(r^z\).

1. Use \(W_{-1,i}=-\pi_i(-r)r^z\), and act by \(S_{-1}\).
2. Multiply each power \(r^w\) by
\[
          C_\epsilon(w)=e^{\epsilon i\pi w/2} M(w),\qquad
          M(w)=(2\cos(\pi w/2)-1)^{-1}.                          \tag{FB12}
\]
3. Apply the series inverse of \(S_{\epsilon i}\) to obtain \(W_{\epsilon i,i}\).

All subsequent products with the pressure polynomials and their divided versions with nonzero leading coefficient are ordinary products. If a resulting normalized expression for the true test is zero and its expansion on the input power is \(\sum_{l=0}^m b_l(z)r^{z+l}\), the rigorous equation at weight \(N+q\) is
\[
  \left\|\sum_{l=0}^m b_l(z+q-l)\,H_{N+q-l}(\lambda)\right\|_2
                   \le C(F_{N+q-m-1}+C_0^N).                    \tag{FB13}
\]
Here \(q\) is any fixed integer and \(z=N+i\lambda\) on the left. This follows successively by the weighted rules above, since multiplication by a power shifts the input line, and (FB10) acts on the resulting line. The estimates for a fixed number of homogeneous Volterra terms and remainders were proved before (FB10). The factor \(r^M |W_\omega|\) in (FB6) is harmless by (FB11) when \(M\) is chosen sufficiently large. Thus (FB13) holds for the determinant after dividing out leading powers, or for the difference of the two component ratios \(W_{\epsilon i,i}/\pi_i(\epsilon i r)\) when both leading coefficients are nonzero. In the latter notation use the pressure truncations of (FB6), taking enough terms to cover any fixed computation. One may evaluate on the indicated angular subarcs and take fixed finite linear combinations of such evaluations. All errors are summable in Fourier order by the exponential bounds, and divisions on these subarcs are just bounded scalar operations after factoring the leading powers.

Two consequences will simplify the finite algebra.

* A nonzero leading coefficient \(b_q\) bounded away from zero on one endpoint for \(\lambda\ge0\), and on its conjugate for \(\lambda\le0\), up to \(O(1/|z|)\), contradicts (FB13) and (FB9). We use \(\epsilon=-1\) for \(\lambda\ge0\). We may ignore the other endpoint by reality of \(h\).
* On \(\lambda\ge1\), the multiplier \(C_-(z+l)\) equals \(1+O(e^{-\pi\lambda/2})\) for any fixed integer \(l\). Consequently in this range replacing step 2 by the identity costs an exponentially small multiple of each individual coefficient bound. The resulting operation on \(W_{-1}\) in steps 1–3 is exactly the finite series of
\[
                S_{-i}^{-1}S_{-1}=\mathcal A_{-i}\mathcal B_{-1}^{-1}
                              =:\mathcal V,                    \tag{FB14}
\]
by (FB7) and the identity for \(\mathcal L\). More precisely the error for a coefficient with a vanishing constant term in the rational \(1/z\) expansion before the replacement is \(O(e^{-\pi\lambda/2}/|z|)\) if its constant terms cancel identically in the trigonometric multipliers. We use this refinement only for such identical cancellations.

## FB6. Adjacent weights, large Mellin frequencies and a sign test

The cases where the leading coefficient is small will give a pair of successive orders in (FB13). At the first, \(q\), the coefficient has the form \(a_0(\lambda)/z+O(1/|z|^2)\). At the next, \(q+1\), on the line \(z-1\), it is \(a_1(\lambda)+O(1/|z|)\). The two leading factors are bounded above and away from zero, using the indicated endpoint on each half-line. These estimates are uniform on our shifted weight lines. Terms below \(q\) are zero. Then
\[
                \|H_N/z\|_2\asymp F_{N-1},\qquad
                F_{N-1}\le C F_N/N.                             \tag{FB15}
\]
Indeed either leading norm bounds the other up to errors \(O(N^{-1})\) times the two norms and \(O(F_{N-2}+C_0^N)=o(F_{N-1})\). In particular, for all the shifted lines,
\[
 \left\|H_{N-1}-m(\lambda)H_N/z\right\|_2
       \le C\left(\|H_N/z^2\|_2+F_{N-2}\right),\qquad m=-a_0/a_1 ,
 \tag{FB16}
\]
where dependence on \(N\bmod4\) is allowed. We used (FB15) shifted one step to bound the error on \(H_{N-1}\). Dividing (FB16) by \(z\) now shows
\[
                   \|H_N/z^2\|_2\asymp F_{N-2}                   \tag{FB17}
\]
since \(\|H_{N-1}/z\|_2\asymp F_{N-2}\), and the right side after division is bounded by \(C/N\) times the sum of the two norms under comparison.

We need a large-frequency observation. For any \(0<\delta_0<1/2\), there are arbitrarily large \(N\) on the chosen grid with
\[
             \|1_{\{\lambda>N^{\delta_0}\}} H_N\|_2\ge c F_N .    \tag{FB18}
\]
The same statement holds when \(N\) in \(H_N,F_N\) is replaced by \(N-1\) or \(N-2\), by reindexing and, if necessary, increasing \(\delta_0\) slightly first. Suppose otherwise. Since \(h\) is real, a fixed positive fraction of the norm must then be in \(|\lambda|\le N^{\delta_0}\) for all large \(N\). By (FB15), \(F_{N-1}/F_N\asymp1/N\). The function \(\log F_N\) is convex in the weight by Hölder. Summing its nonnegative unit second differences over a dyadic block gives \(O(1)\) from these ratios. Hence along a subsequence
\[
                 F_{N-1}F_{N+1}/F_N^2=1+O(1/N).
\]
Under the probability measure with density \(|e^{-Nt_0}h(e^{t_0})|^2/F_N^2\), the expectation of \(\cosh(2(t_0-t'_0))\) for two independent samples is the square of this ratio. The variance is \(O(1/N)\). By Cauchy–Schwarz with weight \(1+N(t_0-\mathbb E t_0)^2\), the \(L^1\) norm before Fourier transformation is at most \(C F_N N^{-1/4}\). Thus the norm in the indicated low frequencies is \(O(F_N N^{\delta_0/2-1/4})\), a contradiction.

The following sign test rules out a particular large-frequency relation. Suppose (FB15)–(FB16) hold and on \(\lambda\ge1\)
\[
                   m(\lambda)=\gamma+O(e^{-c\lambda}),\qquad
                   \gamma\in(1-i)(\mathbb R\setminus\{0\}).       \tag{FB19}
\]
Then \(h\) cannot be nonzero arbitrarily close to zero.

To prove this, choose the subsequence in (FB18) for \(H_{N-1}\), and put \(D=N^{\delta_0}\). Use the entire function
\[
               P_N(\lambda)=\pi^{-1/2}
                       \int_{-\infty}^{(\lambda-D/2)/\sqrt D} e^{-u^2}\,du .
\]
On the real line it lies in \([0,1]\), is exponentially small on \(\lambda\le D/4\), and is bounded below by \(1/2\) on \(\lambda\ge D\). It is uniformly bounded on \(|\Im\lambda|\le1\) and its derivative is \(O(1/\sqrt D)\) there. Thus
\[
   \int_{\mathbb R} e^{i\alpha}P_N(\lambda)
      (H_{N-1}-\gamma H_N/z)\overline{H_{N-1}}\,d\lambda
                       =o(F_{N-1}^2)                            \tag{FB20}
\]
by (FB15)–(FB17) and (FB19). We can choose \(\alpha\) with \(\cos\alpha>0\) and
\[
             \Re\frac{-e^{i\alpha}\gamma}{x+i\lambda}\ge0
                            \quad(x>0,\ \lambda\ge0).
\]
Indeed for \(\gamma=c_*(1-i)\) take \(-3\pi/8\) if \(c_*>0\) and \(3\pi/8\) if \(c_*<0\). The argument of \(-e^{i\alpha}\gamma\) is then in \((0,\pi/2)\).

In the second term of (FB20) shift \(\lambda\) to \(\lambda+i/2\), extending the conjugate as the conjugate of its value at the conjugate argument. The two transforms now give \(|H_{N-1/2}|^2\). This shift is legitimate by smooth cutoff and flatness, which give arbitrary polynomial decrease on each fixed closed strip for the transforms. A second application of this contour shift gives
\[
 \begin{split}
 \int \frac{|H_{N-1/2}|^2}{|N-1/2+i\lambda|}\,d\lambda
   &=\int \frac{H_N(\lambda)\overline{H_{N-1}(\lambda)}}
    {\big((N-1/2)^2+(\lambda-i/2)^2\big)^{1/2}}\,d\lambda\\
   &\le \sqrt{N/(N-1)}\,\|H_N/z\|_2 F_{N-1}.
 \end{split}                                                     \tag{FB21}
\]
The analytic square root is positive on the real line before shifting. Its modulus in this last integral is \(\sqrt{|N+i\lambda|\,|N-1+i\lambda|}\). 

By this bound the shifted \(P_N(\lambda+i/2)\) may be replaced by \(P_N(\lambda)\) with cost \(o(F_{N-1}^2)\). Its negative-frequency part is likewise negligible. The real part of the shifted second term, with its minus sign, is therefore nonnegative up to \(o(F_{N-1}^2)\). The first term has real part at least \(c' F_{N-1}^2\) by (FB18). This contradicts (FB20), proving the sign test.

## FB7. The finite pressure test and the first alternatives

For component \(i\), suppose the leading pressure is \(r^{j_i-1} C_i(\theta)\), with \(j_i=2\bmod4\). Both orders are finite by CP2. Indeed an identically flat component would give flat projections, and the leading transverse polynomial is harmonic with the two zero axes and symmetry. Its derivative on the first axis is nonzero as a function of angle. The coefficients are analytic in the angle by FB2. Initially take the two orders equal if the leading real angular functions are independent. Otherwise cancel the common leading order in one component and use distinct orders. We work on subarcs where both \(C_i\) are nonzero. The first pressure coefficients are, by CP7 with flat wall,
\[
 P_{i,1}=0,\qquad P_{i,2}=-\frac{L C_i}{2(j_i+1)},\qquad
 P_{i,3}=-\frac{T C_i}{4(j_i+1)}.                                \tag{FB22}
\]
These identities and the higher ones below act on full angular functions by the polynomial operators from each Fourier mode.

Here is the component ratio version of the transfer rule. Factor out \(r^z\) from the action of \(S_1\) on \(r^z\) times a formal amplitude, denoting the resulting triangular operator by \(S_z^\circ\). Let \(\mathcal M_z\) multiply the coefficient at degree \(\ell_i+l\) by \((-1)^l M(z+\ell_i+l)\). On the component ratio \(W_{\epsilon i,i}/\pi_i(\epsilon i r)\) the coefficients on the input power \(r^z\), after taking out \(r^z e^{\epsilon i\pi z/2}\) and using powers of \(\epsilon i r\), are
\[
            \pi_i^{-1}(S_z^\circ)^{-1}\mathcal M_z S_z^\circ\pi_i .
 \tag{FB23}
\]
This follows from the homogeneity factors in FB5 since \(-(-1)^{\ell_i+l}=(-1)^l\). In particular the multiplier \(\mathcal M_z\) is common to both components for each relative degree \(l\), since the \(\ell_i\) differ by multiples of four. The degree-two part of \(S_z^\circ\) on an input \(r^{\ell_i}\) is \(L/(2(z+j_i))\) times the shift by two. In fact the degree-two terms of \(\mathcal A,\mathcal B\) are both from the constant \(K=L/2\), giving \(-L/(2(z+j_i))\). Thus \(\mathcal T\) and the length averages for \(a=1\) have zero correction at degree two.

Write \(w=z+\ell_i\), suppressing shifts of four. For \(q=2\bmod4\), \(p=3\bmod4\), the two differences of multipliers that occur repeatedly are
\[
        M(w+2)-M(w),\qquad -M(w+3)-M(w).                         \tag{FB24}
\]
After multiplying by \(e^{-i\pi z/2}\) each is bounded above and away from zero on \(\lambda\ge0\) on our lines. The same holds for \(-M(w+1)-M(w)\). Indeed the numerators reduce to a multiple of \(\cos(\pi w/2)\) or \(\cos(\pi w/2)\pm\sin(\pi w/2)-1\). Their zeros are at real integral \(w\), as follows also by squaring the last equality, and the large-frequency bounds follow directly from the exponentials.

We will use the following immediate case of FB6. Suppose the difference of ratios (FB23), with the indicated common factors restored, first has at degree \(q=2\bmod4\) the coefficient
\[
   e^{\epsilon i\pi z/2}(\epsilon i)^q
     [M(w+2)-M(w)](A_0+A_1/z+O(|z|^{-2})),
 \tag{FB25}
\]
and at the next degree \(p=q+1\) the coefficient
\[
   e^{\epsilon i\pi z/2}(\epsilon i)^p
     [-M(w+3)-M(w)](B_0+O(|z|^{-1})),
 \tag{FB26}
\]
with real constants \(A_0,A_1,B_0\) after evaluation. If \(A_0\ne0\) there is a contradiction by (FB13). If \(A_0=0,\ B_0\ne0,\ A_1=0\) we will use this conclusion when the entire degree \(q\) vanishes. Then (FB13) at weight \(N+p\) immediately gives the contradiction. If \(A_0=0,\ B_0 A_1\ne0\), apply (FB15)–(FB19). In the limit \(\lambda\to+\infty\) the leading multiplier factors at \(q,p\) including the exponentials and the \((-i)^q,(-i)^p\) approach \(2e^{i\pi\ell_i/2}\) and \(-(1+i)e^{i\pi\ell_i/2}\), respectively. This follows by \(M(w)\sim e^{i\pi w/2}\), also on the input line shifted by one. Thus (FB19) holds with \(\gamma=(1-i)A_1/B_0\), with exponential convergence, and again a contradiction follows.

Suppose first that \(j_1\ne j_2\). At degree two the component coefficient inside the multiplier difference of (FB25) is
\[
                \left(-\frac1{2(j_i+1)}+\frac1{2(z+j_i)}\right)
                                     \frac{L C_i}{C_i} .         \tag{FB27}
\]
At degree three the leading such coefficient in (FB26) is \(-T C_i/(4(j_i+1)C_i)\). There is no cross product since degree one is zero. If the difference of the constant terms in (FB27) vanishes then \((L C_i)/((j_i+1)C_i)\) has a common value at the evaluation point. By \(T=4b^2-2L\) and \(b>0\) the degree-three difference is nonzero. For a nonzero common value the \(1/z\) difference in (FB27) is nonzero, and for zero common value (FB27) vanishes exactly. The preceding alternatives apply. This rules out distinct orders.

For equal \(j=j_1=j_2\), put \(C=(C_1,C_2)\). Formula (FB27) forces \(\det(C,LC)=0\). Consequently \(W=\det(C,C')\) is constant, where prime denotes angular differentiation. The constant is nonzero, since otherwise the two leading real functions would be proportional on an arc and hence identically, contrary to the choice of components. In particular \(C\) is nowhere zero as a vector and
\[
                      LC=v(\theta) C                             \tag{FB28}
\]
with real analytic \(v\).

## FB8. Constant \(v\)

First let \(v\) be constant. Each scalar polynomial in \(L\) now takes \(C\) to a constant multiple of \(C\). In the pressure at relative degrees not divisible by four all coefficients are determined by earlier ones and polynomial operations in \(L\). Indeed use the homogeneous recursion for (FB1) in \(s,t\). The only undetermined harmonic polynomials with the two zero axes and symmetry have degree \(2\bmod4\), and their derivative on the first axis fixes them uniquely. Thus, after the leading term, the free pressure degrees are \(4,8,\ldots\). The linear response of a free vector \(D\) at relative degree \(m\), \(4\mid m\), in the next two nonzero shifts is given by (FB22) with \(j\) replaced by \(k=j+m\). This follows also by subtracting the formal solutions with and without that free datum.

There must be a first \(m\ge4\) at which the coefficient \(D\) is not a **constant** multiple of \(C\). Otherwise all angular coefficients of all pressure jets are supported on a single eigenvalue of \(\partial_\theta^2\) by (FB28). A cosine order outside this support would have flat pressure, and hence flat solution by the zero trace and recurrence in \(t\), contrary to CP2.

Consider the difference of the component ratios (FB23). Through degree \(m-1\) it is zero because every coefficient is parallel with constant multiplier. The new \(D\) at \(m\) cancels by the periodicity of \(\mathcal M_z\). Degree \(m+1\) has no new contribution. At degree \(q=m+2\) the difference inside (FB25) is the difference over the two components of
\[
 \left(-\frac1{2(k+1)}+\frac1{2(z+k)}\right)\frac{L D_i}{C_i}
  -\left(-\frac1{2(j+1)}+\frac1{2(z+j)}\right)v\,\frac{D_i}{C_i}.
 \tag{FB29}
\]
At \(p=m+3\) the constant terms inside (FB26) are obtained from
\[
                  -\frac{T D_i}{4(k+1) C_i}
                   +\frac{(4b^2-2v)D_i}{4(j+1) C_i}.            \tag{FB30}
\]
For example the first term in (FB29) is the shift of the new input by two, just as in (FB27). Division by the pressure subtracts \(D_i/C_i\) times (FB27). Earlier coefficients parallel with constant multipliers cancel. This computation uses no truncation of the angular operator.

If the constant difference in (FB29) is nonzero anywhere, we are done. If \(D\) is pointwise parallel to \(C\), write \(D=\alpha C\). That constant difference can then vanish identically only when \(\alpha'=0\), by the term \(2\alpha'C'\) in \(L D\) and \(W\ne0\). This is contrary to the choice of \(m\). Thus we may use a point where the two ratios \(D_i/C_i\) differ. As before \(T=4b^2-2L\) implies the difference in (FB30) is nonzero when the constant difference in (FB29) vanishes. If \(v=0\), (FB29) then has zero difference identically in \(z\). Otherwise the \(1/z\) difference is nonzero by \(k\ne j\). This completes the constant case by (FB25)–(FB26).

## FB9. The remaining angular equation

Suppose \(v\) in (FB28) is nonconstant. This case needs a separate calculation because the two lowest distinct orders in the transfer of the determinant need not have the sign (FB19). Use the real alternating bracket
\[
                   [X,Y]=\det(X,Y)/W,\qquad \langle X\rangle=[C,X] .
\]
Thus \(\langle C'\rangle=1\). In particular
\[
       \langle L^2 C\rangle=2v',\qquad
       X:=\langle L^3 C\rangle=4v'''+6v v'.                     \tag{FB31}
\]
For the second formula, \(L^2 C=(v''+v^2)C+2v'C'\) and \(L C'=v' C+v C'\).

For this calculation write
\[
 \begin{split}
 Q(r)&=r^{1-j}\pi(r)
       =C+A r^2+B r^3+D r^4+E r^5+F r^6+G r^7+\cdots,\\
 a&=-\frac1{2(j+1)},\quad d=-\frac1{2(j+5)},\quad
 e=-\frac1{2(j+1)(j+3)}=\frac a{j+3},\quad
 \rho_*=\frac1{24(j+1)(j+3)(j+5)},\\
 A&=a v C,\qquad B=\beta C,\qquad \beta=2b^2 a-a v,\\
 E&=\tfrac e2 L^2 C+\text{a polynomial of degree at most one in }L
                             \text{ applied to }C,\\
 F&=d L D+\rho_* L^3 C+\text{a polynomial of degree at most two in }L
                             \text{ applied to }C .
 \end{split}                                                     \tag{FB32}
\]
The letters \(A,B\) in this calculation denote coefficients only. Formula (FB22) gives \(A,B\), and CP7 gives \(E\), using \(T=4b^2-2L\). To check \(F\), the new \(D\) contributes \(d L D\) by (FB22). With all other free data at positive shifts set to zero, degree three in \(L\) at shift six can only come from the constant part \(2L\) of the potential. Each potential insertion costs at least two degrees, and the coefficients \(V_m\) are all affine in \(L\). For the constant potential, the solution beginning with its leading harmonic times a radial series has pressure multipliers
\[
          \frac{(-L/2)^m}{m!(j+1)\cdots(j+m)}
                       \quad\hbox{at shift }2m .
\]
These follow by applying the two-dimensional Laplacian to a harmonic of degree \(j\) times \((s^2+t^2)^m\). To set its shift-four pressure to zero, subtract the solution beginning at that shift with the same shift-four input. The resulting cubic coefficient at shift six is
\[
          -\frac1{48(j+1)(j+2)(j+3)}
                    -\frac d{8(j+1)(j+2)}=\rho_* .
\]
This also accounts for the choice of free pressure rather than free harmonic data. We will not need a formula for \(G\).

Use the determinant test (FB6), dividing the pressure by \((\epsilon i r)^{j-1}\) and the field by \(r^{j-1}\), with bracket as above. Its finite expansion uses steps 1–3 of FB5. Put \(\ell=j-1\). At the endpoint \(\epsilon=-1\) for \(\lambda\to+\infty\), (FB14) gives the coefficients by the simpler expression
\[
       \left[Q(-ir),\ r^{-z-\ell}\mathcal V
                              \big(r^{z+\ell} Q(-r)\big)\right].
 \tag{FB33}
\]
There is no sign in front since \(\ell\) is odd. For the exact multipliers at all frequencies the terms below shift four are identically zero. At shift four the constant term in the expansion in \(1/z\) vanishes, and the leading \(1/z\) term and the shift-five constant term are respectively
\[
 \begin{split}
 & e^{\epsilon i\pi(z+\ell)/2}
       \frac{a v'}{z}\,[M(z+\ell)-M(z+\ell+2)],\\
 & e^{\epsilon i\pi(z+\ell)/2}(\epsilon i)^5 e v'
                         [-M(z+\ell+1)-M(z+\ell)] .
 \end{split}                                                     \tag{FB34}
\]
We justify this with the exact algebra as it will be important to project out both shifts completely. At shift four the terms involving \(D\) cancel by period four. The pressure corrections at two and three are parallel to \(C\). The direct degree-four single-side terms from \(S_z^\circ\) cancel by the same period four when acting on the leading input. To first order in \(1/z\) the commutator with \(\mathcal M_z\) comes from the degree-two action \(L/(2z)\) on \(A\), hence its bracket with \(C\) is \(a v'/z\). The sign in the first line is degree four minus degree two in \(\mathcal M_z\), using the period four. The cross product with the first pressure correction vanishes because the leading angular vectors there are parallel. At shift five the order-one part comes only from \(E\), with \(\langle E\rangle=e v'\). The errors to these orders are \(O(|z|^{-2})\) and \(O(|z|^{-1})\) respectively on the half-lines being used. In fact the **entire** coefficients at shifts four and five are scalar multiples of \(v'\). Indeed all remaining terms are brackets of parallel degree-zero and degree-one polynomials in \(L\) applied to \(C\), or involve \(L^2C\) paired with \(C\). At these orders no derivative of \(D\) can enter. These facts can be seen directly in (FB23) before division by the pressure, using that the number of appearances of \(L\) is at most half the total degree shift.

At a point with \(v'\ne0\), the two lines in (FB34) have leading factors bounded above and away from zero after the \(1/z\) in the first line is removed, by the nonvanishing statements after (FB24). Thus (FB15)–(FB18) apply with \(q=4\). On the positive high frequencies the coefficients of \(1/z\) and one in these two terms tend to \(2a v'\) and \((-1+i)e v'\), respectively. Thus the \(\gamma\) in the relation (FB16) has the limit
\[
                        \gamma=(j+3)(1+i).                       \tag{FB35}
\]
We cannot apply the sign test (FB19) to this number. We will instead use the remaining angular dependence. With fixed \(0<\delta_0<1/2\), the high-frequency form of (FB16)–(FB17) here is
\[
 \left\|1_{\{\lambda>N^{\delta_0}\}}\left(H_{N-1}-\gamma H_N/z\right)\right\|_2
      \le C F_{N-2}+ C e^{-c N^{\delta_0}} F_{N-1}.              \tag{FB36}
\]

## FB10. Angular projection at the next three orders

We use \(\equiv\) for equality of angular functions modulo constant multiples of \(v'\). This is only a vector-space quotient. We will not multiply a congruence by a nonconstant function. Each assertion of vanishing in this quotient follows by taking arbitrary fixed finite linear combinations of evaluations that annihilate \(v'\). In fact, taking an evaluation at any point and subtracting the appropriate multiple of one evaluation where \(v'\ne0\) suffices. The identities on subarcs extend by analyticity. We may use complex coefficients in these combinations after applying the real identities.

Denote the coefficient at \(r^l z^{-d_0}\) in (FB33) by \(D_{l,d_0}\), using the Laurent expansion for large \(z\). We claim that
\[
 \begin{split}
           D_{6,0}&\equiv0,\\
           D_{6,1}+\gamma D_{7,0}&\equiv0,\\
           D_{6,2}+\gamma D_{7,1}+\gamma^2 D_{8,0}&\equiv0,
 \end{split}                                                     \tag{FB37}
\]
where in using the last line we will have separately \(D_{6,1}\equiv D_{7,0}\equiv0\).

Here are the norm details of the extraction. Work at weight \(N+6\) in (FB13), now projected off \(v'\). Every shift below six vanishes identically by FB9. Restrict to \(\lambda>N^{\delta_0}\), using the subsequences of FB6 with the required shifted indices. Equation (FB13) through degree six gives the first line by (FB9), since its coefficient is \(D_{6,0}+O(1/|z|)+O(e^{-c\lambda})\). The degree-six constant term of the **exact** transfer after this projection vanishes as well. Indeed the pairs are \(C,F\) and \(A,D\), with \(B,B\) contributing zero. The period four gives the same multiplier difference between shifts six and zero as between shifts two and four, with the opposite sign when the order is reversed. Thus the constant term is proportional to \(\langle F\rangle-[A,D]=D_{6,0}/2\). This also follows by expanding the bracket with \(\mathcal M_z\) directly. On the high range the error of the replacement (FB14) at degree six can therefore be bounded by \(C e^{-c\lambda}/|z|\) after projection.

Through shift seven the terms that remain to within \(o(F_{N-1})\) have the form
\[
                  D_{6,1} H_N/z+D_{7,0}H_{N-1}.
\]
Use (FB16)–(FB17) and the exponential convergence in (FB35). On this range \(H_{N-1}=\gamma H_N/z+o(F_{N-1})\) in norm. On a subsequence the restricted \(H_{N-1}\) has norm at least \(c F_{N-1}\) by (FB18), which gives the second line. After separate vanishing as specified in (FB37), the shift-eight calculation to within \(o(F_{N-2})\) is
\[
            D_{6,2}H_N/z^2 + D_{7,1}H_{N-1}/(z-1)+D_{8,0}H_{N-2}.
\]
In fact the discarded rational remainders have norms bounded by \(C/N\) times the estimates in (FB15), (FB17) at the appropriate shifts, or by \(O(F_{N-3})\). For the exponentially small errors from the two preceding coefficients use
\[
              \sup_{\lambda>N^{\delta_0}}e^{-c\lambda}|N+i\lambda|=o(1).
\]
This permits comparison of \(e^{-c\lambda}H_N/z\) with \(H_N/z^2\), and of \(e^{-c\lambda}H_{N-1}\) with \(H_{N-1}/(z-1)\). On the same high range (FB16) divided by \(z-1\), then (FB16) shifted by one, give
\[
       H_{N-1}/(z-1)=\gamma H_N/z^2+o(F_{N-2}),\qquad
       H_{N-2}=\gamma^2 H_N/z^2+o(F_{N-2})
\]
in norm. The limiting multiplier (FB35) is independent of the integer shift. Apply (FB18) to \(H_{N-2}\). This proves the last line of (FB37).

We provide all the coefficient calculations. In addition to the symbols in (FB32) put
\[
         u=\langle D\rangle,\qquad w_*=\langle L D\rangle,\qquad
                   f_*=\langle F\rangle,\quad g_*=\langle G\rangle .
\]
For the action of \(\mathcal V\) on a term with exponent \(z+\ell+q\), let \(J_l(q)\) be its multiplier at degree shift \(l\). The entries needed are
\[
 \begin{split}
 J_0&=1,\quad J_1=0,\quad J_2(q)=L/(z+j+q),\\
 J_3(q)&=-\frac{(1+i)T}{4z}+O(z^{-2}),\qquad
 J_4(q)=\frac{L^2}{2z^2}+O(z^{-3}).
 \end{split}                                                     \tag{FB38}
\]
At each shift \(l\ge2\) the coefficient of \(1/z\) is affine in \(L\), that of \(1/z^2\) has degree at most two in \(L\). The error at \(J_3\) is affine as well. These assertions refer to each finite polynomial angular calculation on fixed inputs. To verify them, a term with \(m\) kernel insertions in \(\mathcal A\) or \(\mathcal B\) has at least \(m\) large-exponent denominators, because the active coordinate of the initial datum is integrated at every insertion. This holds also under triangular inversion and composition. The constant kernel gives \(J_2\) directly. For \(J_3\) the linear kernel is \(T((1-i)\xi+(1+i)\eta)/8\). Its two integrals with the active variable fixed at one are \(T(3-i)/16\) and \(T(3+i)/16\). With the rotation factors in \(\mathcal A_{-i}\mathcal B_{-1}^{-1}\) their signed combination is \((-i(3-i)-(3+i))T/16\). At shift four the quadratic kernel \(V_2\xi\eta/4\) is symmetric and cancels by the equal fourth powers of the two rotations. The double insertion of \(L/2\) has factor \(L^2/(8(z+j+q)(z+j+q+1))\) in either unrotated map. Those two direct terms cancel as well. The cross terms of inversion and composition give \(L^2/(2z^2)\) to the displayed order.

In (FB33) the contribution of left degree \(p\), right degree \(q\), and shift \(l\) is
\[
                 (-i)^p(-1)^q [Q_p,J_l(q)Q_q],
                  \qquad Q_p=[r^p]Q(r).                         \tag{FB39}
\]
Thus
\[
 \begin{split}
   D_{6,0}&=2(f_*-a v u),\\
   D_{6,1}&\equiv w_*-v u-2a^2 v v',\\
   D_{7,0}&=-(1+i)(g_*-\beta u-a e v v').
 \end{split}                                                     \tag{FB40}
\]
For \(D_{6,1}\), shift two supplies \([C,L D]+[D,L C]-[A,L A]\), shift three paired with \(B\) gives at most a multiple of \(v'\), shift four has no \(1/z\) coefficient, and the shift-six action on \(C\) is parallel to \(C\). Formula (FB39) with \(l=0\) gives the other two entries. Since \(\gamma=(j+3)(1+i)\), the real and imaginary parts of the second line in (FB37) separate. Hence both \(D_{6,1}\) and \(D_{7,0}\) vanish in the quotient, and
\[
           f_*\equiv a v u,\qquad w_*\equiv v u+2a^2 v v'.       \tag{FB41}
\]

For the final line we find
\[
 \begin{split}
       D_{6,2}&\equiv -4 v u-4a^2 v v'+aX/2-a v v',\\
       D_{7,1}&\equiv -eX/2+i e v v'-2(1+i)a^2 v v',\\
       D_{8,0}&=-2i\beta e v'.
 \end{split}                                                     \tag{FB42}
\]
Here is the accounting of all terms. For \(D_{6,2}\) the next term in \(J_2\) contributes
\[
      -(j+4)w_*+j v u+2(j+2)a^2 v v'
                         \equiv -4 v u-4a^2 v v'.
\]
The term \(J_4\) gives \(([C,L^2 A]-[A,L^2 C])/2=aX/2-a v v'\). The remaining shifts three and six give only multiples of \(v'\), by the degree bounds after (FB38) and (FB31). For \(D_{7,1}\) the second shift gives
\[
    -[C,L E]-i[E,L C]+[A,L B]+i[B,L A]
                 \equiv -eX/2+i e v v'-2(1+i)a^2 v v'.
\]
The third shift gives
\[
   -\tfrac{1+i}{4}\big([C,T D]+[D,T C]-[A,T A]\big)
       =-\tfrac{1+i}{4}\big(-2(w_*-v u)+4a^2 v v'\big)\equiv0.
\]
The fourth shift is absent to this order. The fifth shift paired with \(A\) and the seventh with \(C\) give at most a multiple of \(v'\). For \(D_{8,0}\) the pairs of even degrees cancel, leaving only the two orders of \(B,E\). This proves (FB42).

Using \((j+3)e=a\), the imaginary and real parts of the last line of (FB37) give, respectively,
\[
 \begin{split}
       -a X/2+a v v'-4(j+3)a^2 v v'&\equiv0,\\
       -4 v u-\big(4(j+4)a^2+2a\big)v v'&\equiv0 .
 \end{split}
\]
Equivalently
\[
       X\equiv (6+8/(j+1))v v',\qquad v u\equiv-3a^2 v v'.       \tag{FB43}
\]
But the formula for \(F\) in (FB32) and (FB41) require
\[
                 (d-a)v u+2d a^2 v v'+\rho_* X\equiv0 .
\]
Substitution of (FB43) gives zero in the quotient for the product of \(v v'\) with
\[
 a^2(3a-d)+\rho_*(6+8/(j+1))
      =\frac{-20j-56}{12(j+1)^3(j+3)(j+5)}\ne0 .
\]
Thus \(v v'\) is a constant multiple of \(v'\), impossible for a nonconstant real analytic function. This excludes the remaining case.

## FB11. Consequence

The contradiction proves that the real displacement \(h\) is identically zero on a buried collar. A compact smooth wall with this exact buried paraboloid and a physical match was excluded in CP5 using DA and L1. The proof did not require the actual collar away from the seam to coincide with any formal approximation, any nonvanishing pressure along the full circle, or a single-valued analytic extension of a phase around the corner. It excludes every completion satisfying the one-room assumptions with just the indicated rotational buried collar. It gives no exclusion here of a general buried collar with angular variation.

