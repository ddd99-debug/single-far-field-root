# A sparse azimuthal expansion propagates along any connected physical exterior

Use cylindrical coordinates \((x,\rho,y)\) about a fixed axis, with azimuth \(y\in\mathbb R/(2\pi\mathbb Z)\). Let \(G\subset\mathbb R^3\) be open, connected, containing the exterior of some ball. Let \(U\) solve \((\Delta+K^2)U=0\) in \(G\) for \(K>0\). It can be complex or real. Suppose that on a nonempty open piece away from the axis, \(U\) agrees with a local Helmholtz solution defined on a product of a meridian neighborhood with a **whole** azimuthal circle, whose Fourier support there is contained in a set \(S\subset\mathbb Z\) with
\[
                \#(S\cap[-T,T])\le C(1+T)^\sigma,\qquad
                           0<\sigma<1.                           \tag{A1}
\]
The initial whole-circle solution need not itself be physical at all angles. Then every full circle sufficiently far out has its true Fourier support in \(S\).

Consequently such an agreement is impossible for the genuine unit incident plane with a nonzero transverse wave vector plus an outgoing scattered field, or for any fixed nonzero real phase projection of that total. The body need have no rotational symmetry. In particular the propagation below does not require the unbounded component of the set of meridian locations with entire circles in \(G\) to reach the initial neighborhood.

## 1. Tests supported in an arbitrarily short angular interval

For every nonempty angular interval \(I\), chosen of length less than \(2\pi\), and each \(j\in S\) there is \(\psi_j\in C^\infty_c(I;\mathbb C)\) such that
\[
       \int_I\psi_j(y)e^{ily}\,dy=\delta_{jl}\qquad(l\in S),
   \qquad \|\psi_j\|_{L^1}\le C_\delta e^{\delta |j|}
                       \quad\text{for every }\delta>0 .          \tag{A2}
\]
The constants may depend on \(I,S,\delta\).

Use a real interval lift of \(I\), and choose \(\sigma<\beta<1\). There is a smooth function \(\eta\) of integral one with compact support inside \(I\) satisfying
\[
    |\widehat\eta(\xi)|\le C e^{-c|\xi|^\beta}\quad(\xi\in\mathbb R),
    \qquad \widehat\eta(\xi)=\int\eta(y)e^{i\xi y}\,dy .
\]
Indeed take the law of a sum of independent uniform variables on \([-a_k,a_k]\) with \(a_k=c_0 k^{-1/\beta}\), translated into the interval. The sum converges absolutely with support in an interval of arbitrarily small length for small \(c_0\). Up to translation its transform is the product of the sinc factors. For all \(k\le(c_0|\xi|/2)^\beta\) the individual absolute factors are at most \(1/2\), and the rest at most one. The bound follows and Fourier inversion gives a smooth density since the transform has all polynomial moments absolutely integrable.

Apply to \(\eta\) the differential operators
\[
        \prod_{l\in E}\left(1+\frac{\partial_y^2}{(l-j)^2}\right),
                 \quad E\subset S\setminus\{j\} \text{ finite}.
\]
These preserve the support, have transform multiplier \(\prod_{l\in E}(1-\xi^2/(l-j)^2)\), and converge as \(E\) exhausts the indices. We justify the convergence and the bound uniform in \(j\). Put \(A=1+|j|\) and \(T=|\xi|\). The logarithm of the absolute multiplier is bounded above by
\[
 \begin{split}
 \sum_{l\in S\setminus\{j\}}\log(1+T^2/(l-j)^2)
  &=\int_1^\infty \frac{2T^2}{u(u^2+T^2)}
                \#\{l\in S:0<|l-j|\le u\}\,du\\
  &\le C_1(A^\sigma\log(2+T)+(1+T)^\sigma).                      \tag{A3}
 \end{split}
\]
The equality follows by integrating each logarithm from \(|l-j|\) to infinity. The shifted count is at most \(C'(A^\sigma+u^\sigma)\), giving the inequality by scaling the integral. For any \(\delta_1>0\),
\(\log(2+T)\le\log(2+A)+C_{\delta_1}+\delta_1 (T/A)^\beta\).
Since \(\beta>\sigma\), multiplication by \(\widehat\eta\) now gives the uniform majorant
\[
       C_2\exp(C_3 A^\sigma\log(2+A)-c' T^\beta),\qquad c'>0 ,
\]
choosing \(\delta_1\) sufficiently small. For fixed \(j\) the multiplier product converges pointwise by summability of \(|l-j|^{-2}\). The majorant with any power of \(T\) is integrable in \(\xi\), so the transformed functions converge back in all derivatives uniformly, with common compact support. Call the limit \(g_j\). Its transform equals one at zero and vanishes at the nonzero \(l-j\) for \(l\in S\). Its sup norm is bounded by a constant times \(\exp(C_3 A^\sigma\log(2+A))\). Taking \(\psi_j=e^{-ijy}g_j\) proves (A2).

## 2. Transport through one small product in the exterior

Let \(\mathcal C=B\times I\) be any product of a bounded open meridian rectangle \(B\) with an angular interval of length less than \(2\pi\), with closure in \(G\) away from the axis. Assume that on some subproduct \(B_0\times I_0\) the physical field already agrees with a whole-circle solution on \(B_0\) of Fourier support in \(S\). This local agreement suffices.

Use (A2) on a smaller interval inside \(I_0\). Define throughout \(B\)
\[
                        a_j(x,\rho)=\int_{I_0}\psi_j(y)
                                            U(x,\rho,y)\,dy.     \tag{A4}
\]
These are analytic functions of the two real variables because \(U\) is analytic and the integration support is compact in the chart; one can use uniform Taylor bounds on smaller rectangles. On \(B_0\) they are precisely the Fourier coefficients of the previous solution by (A2) and the smooth periodic Fourier series. Thus they satisfy on \(B_0\), and by analytic continuation on **all** of \(B\),
\[
          (\partial_x^2+\partial_\rho^2+\rho^{-1}\partial_\rho
                            +K^2-j^2/\rho^2)a_j=0 .               \tag{A5}
\]
The use of continuation here is important: integrating by parts against an interval-supported test in (A4) alone would not give (A5).

On \(B\), \(v_j=\sqrt\rho\,a_j\) has norm bounded by \(M_j=C_\delta' e^{\delta |j|}\) by (A2) and the bounded physical field on the compact closure. It satisfies
\[
      \left(-\partial_x^2-\partial_\rho^2+
                \frac{j^2-1/4}{\rho^2}-K^2\right)v_j=0 .
\]
The zeroth order coefficient is at least \(c_1^2 j^2\) for all sufficiently large \(|j|\), since \(B\) is bounded and away from the axis. Fix \(B'\Subset B\) and \(h>0\) small enough that the closed square of half-side \(h\) centered at any \((x_0,\rho_0)\in B'\) lies in \(B\). A positive supersolution on this square is
\[
    M_j\frac{\cosh(c_1|j|(x-x_0))+\cosh(c_1|j|(\rho-\rho_0))}
                    {\cosh(c_1|j|h)}.
\]
It is at least \(M_j\) on the square boundary. Comparison with both signs of the real and imaginary parts of \(v_j\) gives a bound \(2\sqrt2 M_j/\cosh(c_1|j|h)\) at the center. Taking \(\delta<c_1h/2\) yields
\[
                \sup_{B'} |a_j|\le C_{B'} e^{-c_{B'}|j|}.        \tag{A6}
\]

Therefore \(\sum_{j\in S}a_j(x,\rho)e^{ijy}\) converges locally uniformly on \(B\) times the full circle. It solves Helmholtz distributionally by (A5) and uniform convergence on compact sets, and is analytic by elliptic regularity. On \(B_0\times I_0\) it is the previous periodic solution, hence agrees there with the physical field. By uniqueness of analytic continuation the agreement holds on all of the connected product \(B\times I\). This proves transport through the chart. There is no need to identify a possible continuation on angular sectors outside \(G\) with a physical wave.

## 3. A chain of charts and the pure incident field

The part of \(G\) off the axis is connected by paths. Indeed a polygonal path in \(G\) between two off-axis points can be adjusted away from the axis: insert interior vertices as needed and perturb them by arbitrarily small amounts inside the positive-clearance path neighborhood. Each requirement that an edge meet the axis is avoided if its two endpoint projections on the transverse plane are not collinear with the origin, which can be enforced simultaneously for the finitely many edges. Thus a path from the initial agreement to any prescribed far point off the axis is covered by a finite chain of the products in §2 with successive nonempty open overlaps. One can take subproducts inside those overlaps; angular coordinates on different lifts differ by multiples of \(2\pi\), consistent with the integer modes. Applying §2 inductively propagates agreement with a whole-circle solution of the same spectral support. The constants of the tests and the exponential estimates may change at every step, since at each step (A4) uses the actual bounded solution on the new product.

At any point with a small full circular meridian neighborhood entirely in \(G\), the transported solution and the physical one agree on a nonempty open subset there. They agree on the whole such product by analyticity, after shrinking the meridian rectangle. In particular all sufficiently far circles have actual Fourier support in \(S\). Even if continuing along different paths gives different germs inside material, the far-circle conclusion always follows from agreement with the unique actual solution.

For a unit incident plane \(e^{iK d\cdot X}\) plus an outgoing wave with the usual \(O(1/|X|)\) far decay, fix a positive radius \(\rho_*\) and take \(x\to+\infty\). For the complex field remove its common longitudinal phase. Uniform convergence on the circle gives the limiting angular function \(e^{i c\cos(y-y_0)}\) up to a constant nonzero phase, where \(c=K\rho_* |d_\perp|>0\). For a nonzero real phase projection take a sequence preserving the incident longitudinal phase modulo \(2\pi\). The limit is then a nonzero real multiple of \(\cos(\beta_0+c\cos(y-y_0))\) for some \(\beta_0\). Each missing Fourier coefficient of the physical circles remains zero in the uniform limit.

For the complex exponential the Fourier coefficient at a positive integer \(l\), with the rotation phase removed, is
\[
       \frac{i^l(c/2)^l}{l!}
        \left(\sum_{a\ge0}
         \frac{(-c^2/4)^a l!}{a!(l+a)!}\right).
\]
This follows by multiplying the two exponential series with arguments \(ic e^{\pm i(y-y_0)}/2\). The parenthesis is real and differs from one by at most \(e^{c^2/(4(l+1))}-1\). Thus every sufficiently large positive \(l\) has nonzero coefficient. For the real projection replace \(i^l\) by \(\cos(\beta_0+l\pi/2)\); at least one full parity of sufficiently large positive indices remains nonzero. Neither support satisfies (A1). This proves the physical contradiction.

The hypothesis (A1) concerns the angular spectrum on an initial complete cyclic germ. It is not an estimate on finitely many measured coefficients. The proof uses the connected true exterior, and does not require that the union of finitely many rotated bodies have connected complement.
