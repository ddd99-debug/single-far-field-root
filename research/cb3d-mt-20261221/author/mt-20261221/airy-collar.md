# The two complete families of actual wall derivatives along a circle

Work at physical model frequency one, with incident $\exp(iz)$, $M(x,y,z)=(-x,y,z)$. The walls will be complete legal connected obstacles; all comparisons below are local until they are returned to the actual single-incident scattering equation. Fix any integer $N\ge1$ for the highest transverse order of pressure, independently of the finite sample count.

## 1. Analytic reference matching both sheets to unrestricted order

Use the central body of **receiver** with the exact isolated doublet and three distant controls. Keep its circle $\Gamma$ of radius $b$ and use angle $\theta$ measured from $e_z$ towards $e_y$, $\rho=\sqrt{y^2+z^2}$ and $t=\rho-b$. In a fixed tube put
$$
  \mathcal T=e^{i\theta}V(x,t)/\sqrt{\rho},\qquad
   (\partial_x^2+\partial_t^2+1-3/(4\rho^2))V=0,\qquad
   V(0,t)=\sqrt b\,t^2/2,\quad V_x(0,t)=0 .                    \tag{AR3a}
$$
This is an analytic comparison solution of Helmholtz, even in $x$, by the analytic Cauchy theorem and uniqueness. It is not the incident field. Its quadratic part is $\sqrt b(t^2-x^2)/2$, and its cubic part is zero by the equation. Thus one analytic zero sheet is $t=x+O(x^3)$, by dividing $V(x,xv)$ by $x^2$ and taking the simple root $v=1$. Replace the central wall in a narrow band by this one sheet, joining back smoothly. The two curves have the same tangent, so the cost in $C^1$ tends to zero with the band width. As in **cost10-zone** §1, the right angle, complete configuration, accessibility and topology persist. Restore the doublet by the three spectral coordinates away from the band. Fix this tube and body. The analytic even reference meets all finite compatibility tests of an even local solution, independent of the admissibility of a global continuation.

Use isothermal transverse coordinates $U,A$ in the meridian:
$$
        \rho+i x=g(U-iA),\qquad |g'(U)|=\Re g(U),\quad
        g(0)=b,\quad g'(0)=b(1+i)/\sqrt2.                         \tag{AR4}
$$
Here $g$ is the analytic parametrization of the chosen wall by arclength divided infinitesimally by $\rho$, extended holomorphically. $A$ points into the fluid. For a physical field $\mathcal U$ write $Y=\sqrt{\rho}\mathcal U$ in this tube. The equation there is
$$
 (\partial_A^2+\partial_U^2+v(A,U)\partial_\theta^2+w(A,U))Y=0,\quad
 v=|g'|^2/\rho^2,\qquad w=|g'|^2(1+1/(4\rho^2)).                  \tag{AR5}
$$
In particular $v(0,U)=1$, and $c=\partial_A v(0,0)=-\sqrt2\ne0$. Indeed the plane curvature at the marked point is zero, so the normal derivative of $\log |g'|$ vanishes there by the Cauchy–Riemann equations, and $\partial_A\rho=b/\sqrt2$. With $T=\sqrt{\rho}\mathcal T=e^{i\theta}V$ in this chart let
$$
        P(U)=V_A(0,U),\qquad P(U)= b^{5/2} U+O(U^2).
$$
Hence the comparison physical pressure has transverse derivative $e^{i\theta}$ in physical arclength on the wall. It has zero value at every point of the seam.

## 2. Local high-frequency rows

Use real displacements in the chart $A\mapsto A+H$. Consider one angular Fourier frequency $n>1$, put $h=1/n$ (the scalar $h$ is not the displacement) and use the wall profile
$$
         H(0,U,\theta)=\frac{U}{P(U)}\,\varphi(nU)e^{in\theta} .  \tag{AR6}
$$
The quotient extends analytically. Take $\varphi$ smooth real with compact support in $\mathbb R\setminus\{0\}$. Negative frequencies use $|n|$ and conjugate coefficients. Computations of a real-linear map at a positive frequency use its complexification. On the boundary the differentiated term in the Euler equation for $Y$ has datum $-e^{i\theta}U\varphi(nU)e^{in\theta}$. The rows are the real and imaginary parts after multiplication of the answer by $e^{-i\theta}$; they also use the conjugate datum with the shift $-1$ and conjugate reservoir (incoming conjugate of the outgoing problem). Thus at frequency $n$ take half the sum and $1/(2i)$ times the difference of scalar answers for modes $n+1,n-1$. The local operator is real in both cases. The material derivative adds $H T_A$ in the volume, which is zero to all orders at the seam for this single profile. The overall sign can be taken either way when testing invertibility.

The use of the modal equation is local only. No rotational symmetry of the outer Green operator, of the reservoir outside the tube, or of its data is assumed. In §4 we estimate the error of the local Poisson approximation on the actual exterior.

Use dual variable $\xi$ for the Fourier transform in $U/h$, and $y=A/h$. Put $d=(1+\xi^2)^{1/2}$. Denote the sign of the shift by $\epsilon=\pm1$. For boundary wave $e^{i\xi U/h}$ at mode $n+\epsilon$, remove both exponential factors and set
$$
 L_0=\partial_y^2-d^2,\qquad
 L(h)= L_0+2i h\xi\,\partial_U+h^2\partial_U^2
                   -[(1+\epsilon h)^2 v(hy,U)-1]+h^2 w(hy,U).
                                                                    \tag{AR7}
$$
Expand the coefficients in powers of $h$ and construct the decaying profiles $a_0=e^{-dy},a_j(0)=0$ for $j>0$, by killing successively the coefficients of $L(h)\sum h^j a_j$. Each $a_j$ is $e^{-dy}$ times a polynomial in $dy$, with coefficients Laurent polynomials in $d$, polynomials in $\xi$ and smooth functions of $U$. Indeed $L_0^{-1}$ with zero boundary and decay acts on such a profile by $d^{-2}$ times the polynomial solution of $P''-2P'=Q$, $P(0)=0$, in the variable $dy$. This gives both existence and uniqueness.

For the normalized pressure derivatives at $U=A=0$, take
$$
    (h\partial_U)^j (-h\partial_A)
$$
of the solution with the amplitude of the datum $U\varphi(U/h)=h[(U/h)\varphi(U/h)]$ divided by $h$. The normalization is just $-h^j$ on $\partial_U^j\partial_A$ of the original solution. The multipliers on the Fourier transform of $t\varphi(t)$ are the coefficients from $-\partial_y$ at zero followed by $(i\xi+h\partial_U)^j$ at $U=0$. The normalized rows span the equivalent basis
$$
    (i\xi+h\partial_U)^a\,[1-(i\xi+h\partial_U)^2]^l ,
       \quad a=0,1,\qquad 0\le l\le q_a=\lfloor(N-a)/2\rfloor . \tag{AR8}
$$
The triangular change is independent of $n$. Use this basis for both phases.

## 3. First coefficients after elimination of the common degeneracies

Always reduce the polynomials in $\xi$ using $\xi^2=d^2-1$, to the unique form with basis $d^p,(i\xi)d^p$, $p\in\mathbb Z$. Assign a term $h^j d^p$ weight $3j+p$; $i\xi$ in the reduced basis has weight zero. This gives lower bounds on products by adding weights. Derivatives of the smooth coefficients in $U$ preserve the bounds, since $v(0,U)$ is constant. We count powers of $y$ in the polynomial amplitude using $y=(dy)/d$.

Before the final normal derivative, the coefficients of the unshifted, leading-weight solution have weight at least zero, those odd in $\epsilon$ at least one. To check the count, an insertion in the recursion, including $L_0^{-1}$, has the following minimum weights.

* The $r$th Taylor term of $v$, $r\ge1$, contributes $3r-r-2=2r-2$, with equality at zero only for $r=1$.
* An insertion $2\epsilon h$ from the shift in the potential has weight one from $3-2$ for the constant part of $v$, and weight at least three from the nonconstant part. The $h^2$ terms of the shift and of $w$ have weight at least four.
* A slow derivative $2 i h\xi\partial_U$ has weight at least one, an $h^2\partial_U^2$ term at least four. They are independent of $\epsilon$.

Multiplying by $\partial_y$ at zero adds one, and (AR8) adds $2l$, since the principal factor in the brackets is $d^2$, the others of weight at least three. Thus for the real (respectively imaginary) rows the weight is at least $2l+1$ (respectively $2l+2$), and the terms of equality come only from the linear potential $hcy$, with, for the imaginary row, exactly one constant shift $2\epsilon h$. The extra $(i\xi)^a$ in (AR8) is unchanged in these terms.

More explicitly let $F(d,h)$ be the decaying formal normal impedance for $\partial_y^2-d^2-hcy$, with minus sign on $\partial_y$ at zero. It satisfies
$$
      hc\,\partial_{d^2}F=F^2-d^2,\qquad
      F=d+\sum_{j\ge1} a_j (hc)^j d^{1-3j}.                     \tag{AR9}
$$
To see this, translate $y$ by a constant and divide the formal solution by its translated boundary value. The translated series solves the same recursion with $d^2$ replaced by $d^2+hc$ times the translation increment (that is, $d^2+hc\,y_0$ for translation by $y_0$). Uniqueness holds termwise among the exponential times polynomials. Its negative logarithmic derivative solves the displayed Riccati equation. The single constant shift is obtained by differentiating in $d^2$. The minimum-weight terms in our two rows are consequently
$$
       (i\xi)^a d^{2l} F,\qquad
       (i\xi)^a d^{2l} (2h/i)\partial_{d^2}F .                    \tag{AR10}
$$

We now turn the symbolic separation into a finite matrix. Truncate the recursion at some fixed order $J$ sufficiently large, for example $J=4N+20$. Terms $(i\xi)^a d^p$ with $p\ge0$ even are local polynomials and give zero on our inputs at the origin. The other terms occurring through $J$ (together with the desired terms (AR2) if necessary) define independent functionals
$$
       \varphi\longmapsto (2\pi)^{-1}
                \int_{\mathbb R}(i\xi)^a d^p\,
                                   \widehat{t\varphi(t)}(\xi)\,d\xi
$$
on real smooth compactly supported profiles off zero. Indeed any dependence would give an inverse Fourier distribution supported at the origin, hence a polynomial in frequency. Separate even and odd parts in $\xi$, dividing the odd by $i\xi$. A Laurent polynomial in $d$ equal on $d>1$ to a polynomial in $d^2$ cannot contain any selected powers. Each functional is real on real inputs. Choose real profiles dual to the selected terms (AR2) for each $a$ with $q=q_a$, killing all other nonpolynomial terms through $J$. Existence follows from independence on the indicated vector space. There are $2(N+1)$ profiles, all supported in a common compact subset of the punctured line. Their support is fixed before choosing the high-frequency threshold.

With these profiles as input columns, write $\mathbf L_n$ for the matrix from this truncation in the normalized rows. Multiply each row by $h^{-w/3}$ for its minimum weight $w$ and each selected column by $h^{p/3}$. For $h\to0$ the matrix has a limit consisting of the two diagonal blocks of the Airy coefficient lemma, with $c=-\sqrt2$ and the harmless factor $2/i$ in the second family. Indeed every surviving monomial has exponent $(3j+p-w)/3\ge0$; all contributions of equality are retained, since $3j=w-p$ is at most $3(\lfloor N/2\rfloor+1)$. The two blocks are invertible. In particular, with $d_N=\lfloor N/2\rfloor+1\le N$,
$$
             \|\mathbf L_n^{-1}\|\le C_N h^{-d_N}.               \tag{AR11}
$$
This follows from the worst row $w\le2\lfloor N/2\rfloor+2$ and worst column $p\ge-\lfloor N/2\rfloor-1$. The inverse entries are rational functions of $h$ with poles at zero of order at most $d_N$ and so have all corresponding symbol bounds. Use conjugate matrices for negative $n$. Real displacement coefficients are preserved under this rule.

## 4. Error estimate on the entire exterior

Choose a fixed closed collar strictly inside the chart, and the supports of all boundary profiles (AR6) inside a still smaller one for $n$ large. For a single unit Fourier coefficient and one profile, construct the approximate Euler solution with the actual boundary datum as follows. In the formula of §2 superpose
$$
  -h e^{i(n+\epsilon)\theta}e^{i\xi U/h}
                \sum_{j=0}^J h^j a_j(A/h,\xi,U,\epsilon)
$$
against $\widehat{t\varphi(t)}(\xi)d\xi/(2\pi)$, cut off smoothly inside the chart with a function of $(A,U)$ equal to one on the smaller collar, and convert back from $Y$ by dividing by $\sqrt{\rho}$. The datum is exact. The negative sign is for the Euler datum. The cutoff gives zero exterior data at infinity. For any fixed integer $l\ge0$ the residual of the physical equation is supported in the chart and satisfies
$$
                     \|\mathrm{residual}\|_{C^l}
                                 \le C_{l,J} h^{J-l}.             \tag{AR12}
$$
Indeed the formal cancellation to order $J$ leaves $h^{J+1}$ in (AR7). The physical equation costs $h^{-2}$, and the original datum contributed $h$. Each additional derivative costs at most $h^{-1}$. All remaining factors of $y$ are absorbed by the exponential with $d\ge1$. Taylor remainders have the same bound, by the integral formula applied to each smooth coefficient, also after fixed differentiation. The Fourier transform of the profile is rapidly decreasing against every polynomial in $\xi$. On the cutoff transitions with $A$ separated from zero one has exponential decay, and where $|U|$ is separated from zero, repeated integration by parts in $\xi$ yields all powers of $h$ uniformly up to $A=0$; the differentiated profiles satisfy the same polynomial bounds with exponential in $y$. These operations justify (AR12) before appeal to any global inverse.

The exact Euler solution and this approximation differ by the physical outgoing zero-boundary resolvent on the residual (or its conjugate). The fixed exterior inverse on a truncated ball and local estimates up to the smooth wall give on a slightly smaller collar an error at most $C_l h^{J-l-1}$ in $C^l$, using (AR12) through $l+1$ (a deliberately relaxed bound). This includes all angular derivatives and allows mixing of Fourier modes in the error. Smooth fixed coefficients, including conversion to and from $Y$ and rotation after observation, cause no change. The estimate is uniform for small variations supported away from this collar with a uniformly bounded inverse. Any fixed number of derivatives in smooth far parameters have the same bounds by differentiating the pulled-back resolvent, since the local residual and chart are unchanged.

Consequently the matrix on Fourier modes computed through $J$ gives the exact linearized seam operator modulo a remainder which, for any fixed large integer $m$, maps profiles with input coefficients in $C^{m,\beta}$ on the circle to seam rows in $C^{m+N+2}$ (before row normalization), $\beta=1/4,1/2$. Indeed the scalar Fourier coefficients are bounded by $C|n|^{-m}$, and one can use $l=m+2N+3$ in the last error bound to include all transverse derivatives. The resulting series converges absolutely since $J=4N+20$. Uniform convergence justifies taking the limit from Fourier sums, first in a slightly lower input regularity. The local material correction $H T_A$ is absent from these jets as verified below. This proves (AR11) with the actual finite-dimensional low-mode obstruction treated in the next chapter. In particular the preceding Fourier diagonal calculation does not ignore backscatter from distant parts of the wall.
