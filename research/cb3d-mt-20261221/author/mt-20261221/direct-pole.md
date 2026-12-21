# A harmonic Green test whose prescribed poles cost only the admissible logarithm

In this chapter $\xi=(a,u,s)=(t,x,s)$ in the two orthonormal frames related by $a=(t-x)/\sqrt2,u=(t+x)/\sqrt2$. Use the wedge
$$
            \mathcal W=\{a,u>-L\},\qquad L=20,
$$
and any target $X=(t_X,x_X,s_X)$ with $|X|\le5$. Reflection $M$ changes the sign of $x$. Keep $D=\Omega(\Omega^2+1)(\Omega^2+4)$ with $\Omega=t\partial_x-x\partial_t$ as in (D7)–(D9). Write
$$
               \Phi_l(r)=r^2/\log^l(e+r).
$$
Fix $0<\mu<l-1$ and $A>0$. We first construct a real even function $W_X$ whose distributional Laplacian in $\mathcal W$ is
$$
                 -2\pi(\delta_X+\delta_{MX}).                     \tag{P20}
$$
Uniformly in the target, the function and all fixed derivatives decay on the closed wedge at least as $C e^{-c\Phi_{1+\mu}(|\xi|)}$ at large radii. In addition, the integral of $|W_X|+|\nabla W_X|$ on both faces against $\exp(C_1\Phi_l(|\xi|))$ is bounded uniformly for every fixed $C_1$. Below we give its additional estimates along complex directions. All constants may depend on the fixed exponents.

## 1. Regular part and the location of the poles

Take a large constant $C_0>1$ to be fixed and use principal logarithms and powers. Define
$$
       H(Z)=Z/[\operatorname{Log}(C_0+Z)]^\mu,\qquad
       c_*=\left(\int_0^\infty e^{-A H(v^2)}\,dv\right)^{-1}>0,
       \qquad
       R_0(Z)=-c_*\int_0^1 e^{-A H(y^2 Z)}\,dy .
$$
This regular part is holomorphic wherever the scaled segments encounter no cut for $H$. In particular it is regular near zero. Put
$$
         Z_X(t,s)=(t-t_X)^2+(s-s_X)^2+x_X^2.
$$
The proposed function is
$$
 W_X(\xi)=\tfrac12\left(\frac1{|\xi-X|}+\frac1{|\xi-MX|}\right)
       +\partial_x\left[x\,\mathrm{avg}_{\omega\in S^2}
             R_0(Z_X(t+i x\omega_1,s+i x\omega_2))\right] .        \tag{P21}
$$
The average here is understood by the contour below. Near $x=0$ the ordinary average suffices. For a holomorphic input $G(t,s)$ the corresponding expression
$\partial_x[x\operatorname{avg}G(t+i x\omega_1,s+i x\omega_2)]$ is harmonic at small $x$, with trace $G$ and zero $x$ derivative. In fact its series is
$$
      \sum_{j\ge0}\frac{(-1)^j x^{2j}}{(2j)!}
                  (\partial_t^2+\partial_s^2)^jG(t,s),
$$
by integration of powers of a linear form against the normalized sphere measure, whose one-coordinate marginal is uniform on $[-1,1]$. The odd powers vanish. The computation applies locally by convergence of the Taylor series and also proves evenness.

For $x\ge0$, parametrize $(\omega_1,\omega_2)=h(\cos\varphi,\sin\varphi)$ with $0\le h\le1$; its radial measure is $h\,dh/\sqrt{1-h^2}$ times normalized angular measure. Use the complex contour $\varphi+i\chi(\varphi)$ with $\sinh\chi(\varphi)=\sin\varphi$ and the differential factor $1+i\chi'(\varphi)$. For $x<0$ use evenness. With $b=xh$, the two arguments $t',s'$ on the contour satisfy
$$
 \Re t'=t+b\sin^2\varphi,\qquad
 (\Re t')^2-(\Im t')^2-2(\Im s')^2
                         =t^2-b^2+2b(t-b)\sin^2\varphi .          \tag{P22}
$$
For the limiting wedge $t\ge|x|$ this implies $\Re(t'^2+s'^2)\ge |s'|^2$. Moreover $|t'^2+s'^2|\asymp(t+|s|)^2$ there: on the compact set $t+|s|=1$ a zero forces $s'=t'=0$, hence $t=0$ and $b=0$, a contradiction.

In the actual closed wedge $t\ge |x|-\sqrt2 L$, for large $r=|\xi|$ we therefore have
$$
            |Z_X(t',s')|\asymp r^2,\qquad
                       \Re Z_X(t',s')\ge-C r .                    \tag{P23}
$$
For example shift $t$ by $\sqrt2 L$ before applying the preceding comparison. The shifts and target change the quadratic by $O(r+1)$. These bounds apply also with small fixed complex perturbations of $t,x,s$ near their real values. On the remaining compact set all these arguments have bounded size. Take $C_0$ sufficiently large for this compact part. For large $r$ the rays of (P23) have arguments at most $\pi/2+O(1/r)$ in absolute value, and the entire segments from zero to them avoid both cuts in $H$ (increase $C_0$ if needed). Thus the deformed expression is analytic locally across the whole closed wedge. For small positive $x$ one may deform from the original angular circle by contour integration, since on each compact set of $t,s$ the arguments stay near the real nonnegative axis as $x$ goes to zero. Periodicity cancels the vertical ends. Harmonicity, reality and the even extension of the regular part now hold throughout the wedge by real analytic continuation. Consequently (P20) holds, including for coincident poles. No singular integral over a complex pole needs a boundary prescription.

## 2. The cancellation at infinity

On positive real $Z$ the full trace is
$$
       G_*(Z)=\frac1{\sqrt Z}+R_0(Z)
          =\frac{c_*}{2\sqrt Z}
             \int_0^\infty e^{-A H(Z+y)}(Z+y)^{-1/2}\,dy .       \tag{P24}
$$
This formula with a **horizontal** integral continues to the large arguments of (P23) by the identity theorem, using the open slit plane. In fact in this region
$$
    \Re H(Z)\ge \frac{c|Z|}{\log^{1+\mu}|Z|},\qquad
    \Re H'(Z+y)\ge\frac{c}{\log^\mu(e+|Z|+y)}\quad(y\ge0).
$$
For the first bound use the argument of $Z$ diminished in absolute value by $\mu|\arg\operatorname{Log}(C_0+Z)|$ near either imaginary ray. If $|\arg Z|\ge\pi/4$ this diminution is at least $c_\mu/\log |Z|$, exceeding the $O(|Z|^{-1/2})$ possible excess. On the remaining angles the cosine is bounded below. For the second bound differentiate $H$; the multiplier after removing the inverse logarithmic power is $1-\mu (Z+y)/[(C_0+Z+y)\operatorname{Log}(C_0+Z+y)]$, tending uniformly to one. Also $|Z+y|\asymp |Z|+y$. Equation (P24) thus gives
$$
              |G_*(Z)|\le C(1+|Z|)^C\exp[-A\Re H(Z)].            \tag{P25}
$$
Indeed the portion $0\le y\le |Z|$ costs at most a polynomial, and on $y\ge |Z|$ the additional decay in the exponent is at least $cy/\log^\mu(e+y)$.

For $|t|+|s|$ large in the shifted wedge, one may evaluate the **whole** expression (P21) using the same deformed average with $G_*(Z_X(t',s'))$ alone. At $x=0$ this gives the Newton trace plus its regular correction. The average of the first term $Z_X^{-1/2}$ gives the Newton pair for small $x$ by its Cauchy series, and the identity continues along the entire segment from $0$ to $x$ because (P23) holds there with large radius, and the poles are avoided. The large-radius estimate now follows from (P23)–(P25) by Cauchy on the fixed small complex neighborhoods, with polynomial losses absorbed into the indicated decay. On bounded portions of the faces the poles have distance at least $L-5$, so uniform bounds there follow directly from (P21). This proves the weighted face bound because $\mu+1<l$.

## 3. Input on each oblique ray

Take $c_m=\cos\lambda_m,\ d_m=\sin\lambda_m$ for $\lambda_m=\pi/[12(m+1)]$, $e_m=(c_m,0,d_m)$ and $\psi_m=\arcsin(c_m/\sqrt2)$. Then $\cos(2\psi_m)=d_m^2>0$. For any fixed translation $T_m>0$, along the complex parameter $\sigma$ with $|\arg\sigma|\le\psi_m$ and $|\sigma|$ sufficiently large,
$$
 \begin{split}
    F_X(\sigma-T_m,e_m)
       &=(\partial_x D W_X)((\sigma-T_m)e_m),\\
    |(\sigma\partial_\sigma)^j F_X(\sigma-T_m,e_m)|
       &\le C_{m,j,A'}\exp[-A'\Re H(\sigma^2)]\qquad(0<A'<A).
                                                                  \tag{P26}
 \end{split}
$$
This is a holomorphic continuation from positive real parameters. Indeed (P24) supplies the trace there with $Z_X=\sigma^2+O_m(|\sigma|+1)$, with the same error on fixed complex neighborhoods of the two tangential arguments. All derivatives in $x$ at zero are obtained by harmonic recursion, the odd ones vanishing. Thus every displayed derivative uses just finitely many tangential derivatives and polynomial factors. For large $\sigma$ we have $\Re H(\sigma^2)\ge c_m'\Phi_\mu(|\sigma|)$ and $|H(Z_X)-H(\sigma^2)|\le C_m(|\sigma|+1)$ by the formula for $H'$. This absorbs all these losses by (P25) and Cauchy. The constants are uniform over the target ball. The angular strictness used here is particular to each oblique direction. A uniform strictly positive lower bound for $d_m$ is not assumed.
